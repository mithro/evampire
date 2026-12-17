# Build and test the evampire RTL. Needs uv, Verilator, and the libevent,
# json-c and zlib development headers for LiteX's simulation modules. The
# RISC-V GCC, picolibc, the OSS CAD Suite and the gf180mcu PDK libraries are
# downloaded into build/ (see evampire_rtl/deps.py and evampire_rtl/pdk.py).
# The SRAM test needs Icarus Verilog, make asic needs Docker, and
# make fpga-boards needs the fpgas.online ssh set-up (evampire_rtl/acorn.py).

CPU ?= vexriscv

.PHONY: test sim resources asic fpga fpga-boards fpga-firmware clean

# Every test, including a BIOS boot in Verilator for each candidate CPU.
test:
	uv run pytest -v

# Build the SoC for one CPU and run it until the BIOS prompt.
sim:
	uv run python -m evampire_rtl.sim --cpu-type $(CPU)

# Measure every CPU on gf180mcu, fail if one is over its budget in
# budgets.toml, and rewrite the tables in docs/rtl/resources. Downloads
# about 2 GB of PDK libraries into build/pdk the first time.
resources:
	uv run python -m evampire_rtl.resources --check --docs ../docs/rtl/resources

# Place and route every CPU with LibreLane in wafer.space's precheck image
# (Docker; about 11 GB the first time), and rewrite the results in
# docs/rtl/asic. Each CPU takes half an hour to an hour.
asic:
	for cpu in vexriscv serv picorv32; do \
		uv run python -m evampire_rtl.asic --cpu-type $$cpu || exit 1; \
	done
	uv run python -m evampire_rtl.asic_report ../docs/rtl/asic

# Build the bitstream of every CPU for the SQRL Acorn CLE-215+ with openXC7
# (downloaded into build/deps the first time, with its chip database).
fpga:
	for cpu in vexriscv serv picorv32; do \
		uv run python -m evampire_rtl.fpga --cpu-type $$cpu || exit 1; \
	done

# Run each bitstream on an Acorn at fpgas.online, keep the BIOS's UART text
# in docs/rtl/fpga, and rewrite the results there.
fpga-boards: fpga
	for cpu in vexriscv serv picorv32; do \
		uv run python -m evampire_rtl.acorn build/fpga/$$cpu/gateware/sqrl_acorn.bit \
			--transcript ../docs/rtl/fpga/uart-$$cpu.txt || exit 1; \
	done
	uv run python -m evampire_rtl.fpga_report ../docs/rtl/fpga

# Both firmwares on the default core, with the Ethernet ports wired inside
# the FPGA, built and run on an Acorn.
fpga-firmware:
	for fw in c rust; do \
		uv run python -m evampire_rtl.fpga --cpu-type vexriscv --firmware $$fw || exit 1; \
		uv run python -m evampire_rtl.acorn build/fpga/vexriscv-$$fw/gateware/sqrl_acorn.bit \
			--commands --transcript ../docs/rtl/fpga/firmware-$$fw.txt || exit 1; \
	done

clean:
	rm -rf build
