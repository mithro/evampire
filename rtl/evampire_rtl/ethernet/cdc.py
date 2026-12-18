"""Clock-domain crossing helpers for registers that the processor sets.

SPDX-License-Identifier: Apache-2.0
"""

from migen import If, Signal
from migen.genlib.cdc import MultiReg


def stable(module, value, cd, name, reset=0):
    """``value`` (from the ``sys`` domain) in ``cd``: through two
    flip-flops, and then taken only when it has read the same for two
    clocks, so that a change of several bits, which the flip-flops may catch
    half made, never shows a value that was not written. Adds the logic to
    ``module`` and returns the signal in ``cd``."""
    synced = Signal(len(value), reset=reset, name=f"{name}_sync")
    last = Signal(len(value), reset=reset, name=f"{name}_last")
    out = Signal(len(value), reset=reset, name=name)
    module.specials += MultiReg(value, synced, cd, reset=reset)
    getattr(module.sync, cd).__iadd__([
        last.eq(synced),
        If(synced == last, out.eq(synced)),
    ])
    return out
