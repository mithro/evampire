# Build and test the evampire RTL. Needs uv, Verilator, and the libevent,
# json-c and zlib development headers for LiteX's simulation modules. The
# RISC-V GCC, picolibc, the OSS CAD Suite and the gf180mcu PDK libraries are
# downloaded into build/ (see evampire_rtl/deps.py and evampire_rtl/pdk.py).

CPU ?= vexriscv

.PHONY: test sim resources clean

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

clean:
	rm -rf build
