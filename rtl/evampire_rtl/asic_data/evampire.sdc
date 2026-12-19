# Timing constraints of the evampire block: LibreLane's base.sdc, for five
# clocks instead of one.
#
#   clk          the processor's clock, CLOCK_PERIOD (50 MHz)
#   eth_clk125   the 125 MHz transmit clock of both RGMII ports
#   eth0_rx_clk  port A's RXC, 125 MHz at 1000 Mbit/s
#   eth1_rx_clk  port B's RXC
#   usb_clk48    the USB serial port's 48 MHz clock
#
# The clocks are unrelated: every crossing between them goes through
# two-flip-flop synchronisers or a buffer with Gray-coded pointers
# (docs/rtl/ethernet.rst), so they are asynchronous groups. The falling-edge
# domains are each clock inverted in logic, which timing follows through the
# inverter.
#
# The block has no pads yet, so each of the processor's inputs and outputs
# is given IO_DELAY_CONSTRAINT per cent of its clock's period, as base.sdc
# does. The RGMII pins are left out, below. The pins of the CC lines, the
# power ports and the USB serial port are not timed: their inputs come
# through two-flip-flop synchronisers and their outputs drive analogue
# circuits that are not designed yet.
#
# SPDX-License-Identifier: Apache-2.0

set eth_period 8.0
set usb_period 20.833

create_clock [get_ports clk] -name clk -period $::env(CLOCK_PERIOD)
create_clock [get_ports eth_clk125] -name eth_clk125 -period $eth_period
create_clock [get_ports eth0_rx_clk] -name eth0_rx_clk -period $eth_period
create_clock [get_ports eth1_rx_clk] -name eth1_rx_clk -period $eth_period
create_clock [get_ports usb_clk48] -name usb_clk48 -period $usb_period
set clocks [get_clocks {clk eth_clk125 eth0_rx_clk eth1_rx_clk usb_clk48}]

set_clock_groups -asynchronous \
    -group [get_clocks clk] \
    -group [get_clocks eth_clk125] \
    -group [get_clocks eth0_rx_clk] \
    -group [get_clocks eth1_rx_clk] \
    -group [get_clocks usb_clk48]

set clock_ports [get_ports {clk eth_clk125 eth0_rx_clk eth1_rx_clk usb_clk48}]
set_driving_cell \
    -lib_cell [lindex [split $::env(SYNTH_CLK_DRIVING_CELL) "/"] 0] \
    -pin [lindex [split $::env(SYNTH_CLK_DRIVING_CELL) "/"] 1] \
    $clock_ports

set_max_fanout $::env(MAX_FANOUT_CONSTRAINT) [current_design]
if { [info exists ::env(MAX_TRANSITION_CONSTRAINT)] } {
    set_max_transition $::env(MAX_TRANSITION_CONSTRAINT) [current_design]
}
if { [info exists ::env(MAX_CAPACITANCE_CONSTRAINT)] } {
    set_max_capacitance $::env(MAX_CAPACITANCE_CONSTRAINT) [current_design]
}

proc io_delay {period} {
    return [expr $period * $::env(IO_DELAY_CONSTRAINT) / 100.0]
}

# The processor's pins.
set sys_in [get_ports {rst serial_rx spiflash_miso mdio_mdio_i}]
set sys_out [get_ports {serial_tx spiflash_clk spiflash_cs_n spiflash_mosi
                        mdio_mdc mdio_mdio_o mdio_mdio_oe}]
set_input_delay [io_delay $::env(CLOCK_PERIOD)] -clock clk $sys_in
set_output_delay [io_delay $::env(CLOCK_PERIOD)] -clock clk $sys_out

# The RGMII pins are not timed here. What RGMII asks of them is the skew
# between each port's clock and its data at the chip's pins (TskewT for the
# transmit side, the receive window for the other), which the I/O cells and
# their wiring set, and the block has no pads yet (docs/rtl/ethernet.rst).
# The logic behind them is timed at 125 MHz.
foreach port {eth0 eth1} {
    set_false_path -from [get_ports [list ${port}_rx_ctl ${port}_rx_data*]]
    set_false_path -to [get_ports [list ${port}_tx_clk ${port}_tx_ctl ${port}_tx_data*]]
}

set_driving_cell \
    -lib_cell [lindex [split $::env(SYNTH_DRIVING_CELL) "/"] 0] \
    -pin [lindex [split $::env(SYNTH_DRIVING_CELL) "/"] 1] \
    [all_inputs -no_clocks]

set_load [expr $::env(OUTPUT_CAP_LOAD) / 1000.0] [all_outputs]
set_clock_uncertainty $::env(CLOCK_UNCERTAINTY_CONSTRAINT) $clocks
set_clock_transition $::env(CLOCK_TRANSITION_CONSTRAINT) $clocks
set_timing_derate -early [expr 1 - $::env(TIME_DERATING_CONSTRAINT) / 100.0]
set_timing_derate -late [expr 1 + $::env(TIME_DERATING_CONSTRAINT) / 100.0]
