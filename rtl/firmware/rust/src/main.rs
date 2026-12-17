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
    }
}

#[panic_handler]
fn panic(_: &PanicInfo) -> ! {
    puts("\npanic\n");
    loop {}
}
