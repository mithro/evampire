//! evampire's firmware, in Rust: the port speed policy over MDIO, bit by
//! bit, as the C firmware (`../c/main.c`) does it, with the same output.
//!
//! The BIOS boots it from the SPI flash, where it runs in place. Its
//! start-up code below sets the stack, copies the initial data into the SRAM
//! and clears the rest. The register addresses come from the LiteX build
//! (`csr.rs`, written by evampire_rtl/firmware.py from its `csr.json`).
//!
//! SPDX-License-Identifier: Apache-2.0

#![no_std]
#![no_main]

use core::panic::PanicInfo;
use core::ptr::{read_volatile, write_volatile};

use evampire_firmware::{
    resolve, step, Action, PolicyOut, PortRegs, PortStatus, ADVERTISE_10, ADVERTISE_10_100,
    BMCR_RESTART_AN, GBCR_1000,
};

mod csr {
    include!(env!("EVAMPIRE_CSR_RS"));
}

core::arch::global_asm!(
    ".section .text.start, \"ax\"",
    ".global _start",
    "_start:",
    "    la sp, _fstack",
    "    la t0, _fdata_rom",
    "    la t1, _fdata",
    "    la t2, _edata",
    "1:  bgeu t1, t2, 2f",
    "    lw t3, 0(t0)",
    "    sw t3, 0(t1)",
    "    addi t0, t0, 4",
    "    addi t1, t1, 4",
    "    j 1b",
    "2:  la t0, _fbss",
    "    la t1, _ebss",
    "3:  bgeu t0, t1, 4f",
    "    sw zero, 0(t0)",
    "    addi t0, t0, 4",
    "    j 3b",
    "4:  call firmware_main",
    "5:  j 5b",
);

fn csr_read(addr: usize) -> u32 {
    // SAFETY: a register address of this SoC, from its LiteX build.
    unsafe { read_volatile(addr as *const u32) }
}

fn csr_write(addr: usize, value: u32) {
    // SAFETY: as above.
    unsafe { write_volatile(addr as *mut u32, value) }
}

fn putc(c: u8) {
    while csr_read(csr::UART_TXFULL) & 1 != 0 {}
    csr_write(csr::UART_RXTX, c as u32);
}

fn puts(s: &str) {
    for c in s.bytes() {
        if c == b'\n' {
            putc(b'\r');
        }
        putc(c);
    }
}

// The bits of ethphy_mdio_w.
const MDC: u32 = 1;
const OE: u32 = 2;
const DO: u32 = 4;

fn mdio_bits(word: u32, count: u32) {
    for i in (0..count).rev() {
        let d = if (word >> i) & 1 != 0 { DO } else { 0 };
        csr_write(csr::ETHPHY_MDIO_W, d | OE);
        csr_write(csr::ETHPHY_MDIO_W, d | OE | MDC);
        csr_write(csr::ETHPHY_MDIO_W, d | OE);
    }
}

fn mdio_clock(count: u32) {
    for _ in 0..count {
        csr_write(csr::ETHPHY_MDIO_W, MDC);
        csr_write(csr::ETHPHY_MDIO_W, 0);
    }
}

/// A clause 22 frame: preamble, start, operation, addresses.
fn mdio_header(op: u32, phy: u32, reg: u32) {
    csr_write(csr::ETHPHY_MDIO_W, OE);
    mdio_bits(0xffff_ffff, 32);
    mdio_bits(1, 2);
    mdio_bits(op, 2);
    mdio_bits(phy, 5);
    mdio_bits(reg, 5);
}

fn mdio_read(phy: u32, reg: u32) -> u16 {
    mdio_header(2, phy, reg);
    mdio_clock(2); // turnaround: the transceiver takes the line
    let mut value: u16 = 0;
    for _ in 0..16 {
        value = (value << 1) | (csr_read(csr::ETHPHY_MDIO_R) & 1) as u16;
        mdio_clock(1);
    }
    mdio_clock(2);
    value
}

fn mdio_write(phy: u32, reg: u32, value: u16) {
    mdio_header(1, phy, reg);
    mdio_bits(2, 2); // turnaround: 1, 0
    mdio_bits(value as u32, 16);
    mdio_clock(2);
}

fn read_port(phy: u32) -> PortRegs {
    mdio_read(phy, 1); // the link bit latches low: read it twice
    PortRegs {
        bmsr: mdio_read(phy, 1),
        advertise: mdio_read(phy, 4),
        partner: mdio_read(phy, 5),
        gbcr: mdio_read(phy, 9),
        gbsr: mdio_read(phy, 10),
    }
}

fn advertise(phy: u32, advertise: u16, gbcr: u16) {
    mdio_write(phy, 4, advertise);
    mdio_write(phy, 9, gbcr);
    mdio_write(phy, 0, BMCR_RESTART_AN);
}

/// The forwarding register: forward (bit 0), speed (bits 1-2), and each
/// port's hold bit (bits 3, 4), set while its link is down so that its
/// buffer stays empty. A new speed is written first with forwarding off,
/// and forwarding turned on in a second write, so that no frame is
/// forwarded at the old speed.
fn set_control(out: &PolicyOut, status: &[PortStatus; 2], written_speed: &mut u8) {
    let value = (out.speed as u32) << 1
        | (!status[0].link as u32) << 3
        | (!status[1].link as u32) << 4;
    if out.forward && out.speed != *written_speed {
        csr_write(csr::ETHERNET_CONTROL, value);
    }
    csr_write(csr::ETHERNET_CONTROL, value | out.forward as u32);
    *written_speed = out.speed;
}

/// A register of more than 32 bits: its high word first (LiteX's big
/// ordering), then the low word.
fn csr_write_48(addr: usize, value: u64) {
    csr_write(addr, (value >> 32) as u32);
    csr_write(addr + 4, value as u32);
}

/// An LLDP frame (IEEE 802.1AB): to the nearest-bridge group address, which
/// the forwarding path never forwards, with a chassis ID, a port ID (the
/// port it goes out of, patched in), a time to live and the end. The
/// hardware pads it to 60 bytes and adds the checksum.
const LLDP: [u8; 33] = [
    0x01, 0x80, 0xc2, 0x00, 0x00, 0x0e, // destination
    0x02, 0x00, 0x00, 0x00, 0x00, 0x01, // source
    0x88, 0xcc, // type: LLDP
    0x02, 0x07, 0x04, 0x02, 0x00, 0x00, 0x00, 0x00, 0x01, // chassis ID: MAC
    0x04, 0x02, 0x07, b'A', // port ID: local
    0x06, 0x02, 0x00, 0x78, // time to live: 120 s
    0x00, 0x00, // end
];
const LLDP_PORT_BYTE: usize = 26;
const FRAME_MIN: usize = 60;
/// The LLDP address, its first byte in bits 7-0.
const LLDP_ADDRESS: u64 = 0x0e00_00c2_8001;

fn send_frame(frame: &[u8], ports: u32) {
    for chunk in frame.chunks(4) {
        let mut word = 0u32;
        for (j, b) in chunk.iter().enumerate() {
            word |= (*b as u32) << (8 * j);
        }
        csr_write(csr::ETHERNET_CPU_TX_DATA, word);
    }
    csr_write(csr::ETHERNET_CPU_TX_CONTROL, frame.len() as u32 | ports << 11);
    csr_write(csr::ETHERNET_CPU_TX_START, 1);
    while csr_read(csr::ETHERNET_CPU_TX_STATUS) & 1 != 0 {}
}

/// A frame from the receive slot into `frame`, with the port it came in on,
/// or `None` if none comes in `tries` polls.
fn receive_frame(frame: &mut [u8], tries: u32) -> Option<(usize, u32)> {
    let mut status = 0;
    for _ in 0..tries {
        status = csr_read(csr::ETHERNET_CPU_RX_STATUS);
        if status & 1 != 0 {
            break;
        }
    }
    if status & 1 == 0 {
        return None;
    }
    let port = (status >> 1) & 1;
    let length = ((status >> 2) & 0x7ff) as usize;
    let mut i = 0;
    while i < length {
        let word = csr_read(csr::ETHERNET_CPU_RX_DATA);
        for j in 0..4 {
            if i + j < length && i + j < frame.len() {
                frame[i + j] = (word >> (8 * j)) as u8;
            }
        }
        i += 4;
    }
    csr_write(csr::ETHERNET_CPU_RX_RELEASE, 1);
    Some((length, port))
}

fn put_number(mut n: usize) {
    let mut digits = [0u8; 10];
    let mut k = 0;
    loop {
        digits[k] = b'0' + (n % 10) as u8;
        k += 1;
        n /= 10;
        if n == 0 {
            break;
        }
    }
    while k > 0 {
        k -= 1;
        putc(digits[k]);
    }
}

/// Each port's output is the other's input on the test benches (the
/// simulation and the FPGA build), so an LLDP frame sent out of one port
/// comes back on the other, and the processor receives it there.
fn lldp_self_test() {
    csr_write_48(csr::ETHERNET_CPU_RX_ADDRESS, LLDP_ADDRESS);
    csr_write_48(csr::ETHERNET_CPU_RX_MASK, 0xffff_ffff_ffff);
    let mut frame = LLDP;
    for from in 0..2usize {
        frame[LLDP_PORT_BYTE] = b'A' + from as u8;
        send_frame(&frame, 1 << from);
        let mut got = [0u8; FRAME_MIN];
        puts("LLDP out of ");
        puts(PORT_NAME[from]);
        match receive_frame(&mut got, 1000) {
            None => puts(": nothing received\n"),
            Some((length, port)) => {
                let same = length == FRAME_MIN
                    && got.iter().enumerate().all(|(i, b)| *b == *frame.get(i).unwrap_or(&0));
                puts(": ");
                put_number(length);
                puts(" bytes received on ");
                puts(PORT_NAME[port as usize]);
                puts(if same { ", as sent\n" } else { ", different\n" });
            }
        }
    }
    puts("LLDP self-test done\n");
}

/// The transceivers' addresses on the MDIO bus, of ports A and B.
const PHY_ADDRESS: [u32; 2] = [1, 2];
const SPEED_NAME: [&str; 3] = ["10", "100", "1000"];
const PORT_NAME: [&str; 2] = ["A", "B"];

fn print_port(name: &str, s: &PortStatus) {
    puts(name);
    if s.link {
        puts(" up ");
        puts(SPEED_NAME[s.speed as usize]);
        puts(if s.full { " full" } else { " half" });
    } else {
        puts(" down");
    }
}

#[unsafe(no_mangle)]
pub extern "C" fn firmware_main() -> ! {
    puts("\nevampire firmware (Rust)\n");
    for phy in PHY_ADDRESS {
        advertise(phy, ADVERTISE_10_100, GBCR_1000);
    }
    let mut restricted = [false; 2];
    let mut last: [Option<PortStatus>; 2] = [None; 2];
    let mut last_out: Option<(bool, u8)> = None;
    let mut written_speed = evampire_firmware::SPEED_1000; // the register's speed at reset
    let mut tested = false;
    loop {
        let mut status = [PortStatus::default(); 2];
        let mut changed = false;
        for i in 0..2 {
            status[i] = resolve(&read_port(PHY_ADDRESS[i]));
            changed |= last[i] != Some(status[i]);
            last[i] = Some(status[i]);
        }
        let out = step(&mut restricted, &status);
        set_control(&out, &status, &mut written_speed);
        for i in 0..2 {
            match out.action[i] {
                Action::None => {}
                Action::Restore => {
                    advertise(PHY_ADDRESS[i], ADVERTISE_10_100, GBCR_1000);
                    puts(PORT_NAME[i]);
                    puts(": every speed advertised again\n");
                }
                Action::Restrict100 | Action::Restrict10 => {
                    let to_10 = out.action[i] == Action::Restrict10;
                    advertise(PHY_ADDRESS[i], if to_10 { ADVERTISE_10 } else { ADVERTISE_10_100 }, 0);
                    puts(PORT_NAME[i]);
                    puts(": restricted to ");
                    puts(if to_10 { "10" } else { "100" });
                    puts(" Mbit/s\n");
                }
            }
        }
        if changed || last_out != Some((out.forward, out.speed)) {
            print_port("A", &status[0]);
            puts(", ");
            print_port("B", &status[1]);
            puts("; forwarding ");
            puts(if out.forward { "on" } else { "off" });
            puts(", ");
            puts(SPEED_NAME[out.speed as usize]);
            puts(" Mbit/s\n");
            last_out = Some((out.forward, out.speed));
        }
        if out.forward && !tested {
            lldp_self_test();
            tested = true;
        }
    }
}

#[panic_handler]
fn panic(_: &PanicInfo) -> ! {
    puts("\npanic\n");
    loop {}
}
