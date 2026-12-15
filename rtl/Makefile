# Build and test the evampire RTL. Needs uv, Verilator, a riscv64-unknown-elf
# GCC, and the libevent, json-c and zlib development headers for LiteX's
# simulation modules.

CPU ?= vexriscv

.PHONY: test sim clean

# Every test, including a BIOS boot in Verilator for each candidate CPU.
test:
	uv run pytest -v

# Build the SoC for one CPU and run it until the BIOS prompt.
sim:
	uv run python -m evampire_rtl.sim --cpu-type $(CPU)

clean:
	rm -rf build
