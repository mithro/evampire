"""The sizes that the SRAM of macros accepts.

SPDX-License-Identifier: Apache-2.0
"""

import pytest

from evampire_rtl.sram import Gf180Sram


@pytest.mark.parametrize("size, macros", [(2048, 4), (4096, 8), (8192, 16)])
def test_whole_power_of_two_rows(size, macros):
    assert Gf180Sram(size).macros == macros


@pytest.mark.parametrize("size", [0, 1024, 6144, 8193, 3000])
def test_other_sizes_are_refused(size):
    with pytest.raises(ValueError):
        Gf180Sram(size)
