"""The arithmetic of the resource report, without building anything.

SPDX-License-Identifier: Apache-2.0
"""

import pytest

from evampire_rtl.resources import check_budgets, sram_tiling

# The gf180mcu_fd_ip_sram macros as (depth, width um, height um), from their
# LEF files at the pinned PDK commit.
MACROS = {
    "sram64x8m8wm1": (64, 431.86, 232.88),
    "sram128x8m8wm1": (128, 431.86, 268.88),
    "sram256x8m8wm1": (256, 431.86, 340.88),
    "sram512x8m8wm1": (512, 431.86, 484.88),
}


def area(name, count=1):
    _, w, h = MACROS[name]
    return count * w * h


@pytest.mark.parametrize("depth, width, counts", [
    # One macro exactly.
    (512, 8, {"sram512x8m8wm1": 1}),
    # Width in columns of 8 bits: 32 bits is four columns.
    (1024, 32, {"sram512x8m8wm1": 8}),
    # A remainder goes in the smallest macro that holds it.
    (600, 8, {"sram512x8m8wm1": 1, "sram128x8m8wm1": 1}),
    # A width that is not a multiple of 8 rounds up to whole columns.
    (128, 22, {"sram128x8m8wm1": 3}),
    # A small memory still takes a whole macro.
    (16, 10, {"sram64x8m8wm1": 2}),
])
def test_sram_tiling(depth, width, counts):
    got, got_area = sram_tiling(depth, width, MACROS)
    assert got == counts
    assert got_area == pytest.approx(sum(area(n, c) for n, c in counts.items()))


def _report(cpu, ram=10, rom=20, flops=30, area_um2=40):
    return {"cpu_type": cpu, "ram_bits": ram, "rom_bits": rom,
            "logic": {"flops": flops, "area_um2": area_um2}}


def test_budgets_pass_at_the_limit(tmp_path):
    budgets = tmp_path / "budgets.toml"
    budgets.write_text("[serv]\nram_bits = 10\nrom_bits = 20\n"
                       "logic_flops = 30\nlogic_area_um2 = 40\n")
    assert check_budgets([_report("serv")], budgets) == []


def test_budgets_fail_when_exceeded(tmp_path):
    budgets = tmp_path / "budgets.toml"
    budgets.write_text("[serv]\nram_bits = 10\nrom_bits = 20\n"
                       "logic_flops = 30\nlogic_area_um2 = 40\n")
    failures = check_budgets([_report("serv", ram=11, area_um2=41)], budgets)
    assert len(failures) == 2
    assert "ram_bits is 11" in failures[0]
    assert "logic_area_um2 is 41" in failures[1]


def test_macro_groups_by_instance_name():
    """The data SRAM's macros (sram_r<row>_b<lane>) and the frame slots'
    (<name>_b<lane>) are counted as separate memories."""
    from evampire_rtl.resources import macro_groups
    from evampire_rtl.sram import MACRO
    verilog = "\n".join(f"{MACRO} {name} (" for name in
                        [f"sram_r{r}_b{b}" for r in range(2) for b in range(4)]
                        + [f"rx_buffer_b{b}" for b in range(3)]
                        + [f"tx_buffer_b{b}" for b in range(3)])
    assert macro_groups(verilog) == {"rx_buffer": (1, 3), "sram": (2, 4), "tx_buffer": (1, 3)}
