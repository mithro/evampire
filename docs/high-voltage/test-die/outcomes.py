"""The table of process outcomes and what each means for the design.

hvt-tab-outcomes.csv (method.rst, table tab-hvt-outcomes): one row per
family of processes that the decision can select, and one for a result
that no simulated family holds. Every voltage is taken from
predictions.json and p5.json through pred_data.py and rules.py, so the
table follows the predictions. WORKING is the voltage the chip's
high-voltage parts must hold (requirements.rst).

figures.py calls tables(). Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

import deeplayer
import pred_data as pd
import rules
import tables as tb

WORKING = 57.0         # V
OXIDE = (":ref:`oxide-isolated <hv-dielectric>` or external routes "
         "(:numref:`tab-hv-routes`), with the oxide field of P6")


def wells(fam, kind="nw"):
    """Nominal predictions of every structure of a kind under a family."""
    vals = [pd.nominal(n, fam) for n, p in pd.STRUCTS.items()
            if p["kind"] == kind]
    return [v for v in vals if v is not None]


def designs(fam):
    """(lowest, highest) nominal prediction of the capped designs."""
    vals = [pd.nominal(k, fam) for k in deeplayer.voters(pd.parse(fam)[1])]
    return min(vals), max(vals)


def spacing(fam, names):
    """Text on the contacted gaps `names`, by gap, from p5.json."""
    out = []
    for n in names:
        e = rules.p5_entry(n, fam)
        gap = pd.STRUCTS[n]["rings"][0][0]
        out.append(f"{e['punch_through_v']:.1f} V at {gap:g} µm"
                   if e["punch_through_v"] is not None else
                   f"none before breakdown at {gap:g} µm")
    return ", ".join(out)


def cap(pw):
    """Highest prediction of an N-well clear of P-well under D."""
    return max(v for v in wells(pw + "D") if v >= pd.REGIME)


def rest(fam, where):
    """Under An, what the N-wells without NAT show."""
    return f"; the N-wells without NAT near {pd.nominal('NT20', fam):.0f} V" \
        if where else ""


def clear_l(fam, plain, where, gaps):
    lo, hi = designs(fam)
    return [fam, f"The plain well{where} near {pd.nominal(plain, fam):.0f} V"
            f", and plates and rings{where} from {lo:.0f} V to {hi:.0f} V, by "
            "different amounts" + rest(fam, where),
            "Junction terminations add to the plain well. The measured "
            "structures give the "
            f"termination that holds {WORKING:g} V with margin, and the "
            f"spacing to a neighbouring well: punch-through at "
            f"{spacing(fam, gaps)} (:numref:`tab-hvt-p5`)",
            "The termination and the spacing rule come from the measured "
            "structures" + (", each drawn with NAT round the well"
                            if where else "")
            + ": rings and plates of :numref:`tab-hv-routes`"]


def clear_d(fam, where):
    top = cap(pd.parse(fam)[1])
    return [fam, f"Every N-well{where} stops at {top:.0f} V or less, plates "
            "and rings included, at the bottom of the well"
            + rest(fam, where),
            f"No junction termination adds to it: {top - WORKING:.0f} V "
            f"above {WORKING:g} V at most, with no margin for the spread",
            "The " + OXIDE]


def table():
    rows = [["Outcome", "The measurements show", "The designers conclude",
             "Next step and route"]]
    for fam in ("AL", "AD"):
        nw, dn = wells(fam), wells(fam, "dnw")
        rows.append([
            fam, f"Every N-well from {min(nw):.0f} V to {max(nw):.0f} V, "
            f"and every deep N-well near {min(dn):.0f} V; the capacitance "
            f"alone tells L from D",
            f"No junction of an N-well or a deep N-well to the substrate "
            f"holds {WORKING:g} V in the process as it stands, whatever its "
            "termination. " + (
                "The surface P-well alone limits the N-wells" if fam == "AL"
                else "The surface P-well limits the N-wells first, and the "
                f"deep layer would cap a cleared edge at {cap('B'):.0f} V"),
            "The " + OXIDE])
    rows.append(clear_l("AnL", "NA0p6", " under NAT",
                        ("NAR1S4", "NAR1S5", "NAR1S6p5")))
    rows.append(clear_d("AnD", " under NAT"))
    rows.append(clear_l("BL", "NT20", "", ("NR1S4", "NR1S5", "NR1S6p5")))
    rows.append(clear_d("BD", ""))
    rows.append([
        "No simulated family", "A pattern that no row of "
        ":numref:`tab-hvt-decision` holds, or a deep layer left undecided",
        "The measured voltages stand on their own: a termination that "
        f"holds {WORKING:g} V with margin on every die is usable, without "
        "a model behind it",
        "The doping from P2 and P4 goes into a new simulated process "
        "(:ref:`hv-test-predictions`). Without a usable termination, the "
        + OXIDE])
    return tb.write(rows)


def tables():
    return {"hvt-tab-outcomes.csv": table()}
