"""Search space (protocol pr-0.3 §3), reference configuration (§3.12) and run budget (§3.11).

Nothing here is a default or a recommendation. Values and blocks are exactly those in the protocol;
adding a value needs a protocol version bump. `all_specs()` must produce <= 800 runs (budget rule)."""
from __future__ import annotations

import itertools
from copy import deepcopy

REFERENCE = dict(
    # P1 (research proxy)
    hist_years=10, p1_move=50, p1_dur=12, p1_dd=35, p1_r2=None,
    # P2
    base_n=6, base_width=35,
    # B
    basis="close", buffer=0.0, closes=1, vol_mult=None, ath=False, strength=None, invalid="base_high",
    # C
    definition="B", sig_count=1, offset=0.0, fill="stop", expiry=10,
    # F
    pole_len=10, pole_gain=10, retr=50, flag_dur=10, flag_vol=None,
    # S
    atr_period=7, atr_mult=4, atr_method="wilder", cadence="daily", trail_ref="close", trigger="close",
    # X
    exit_model=1, sma_closes=1, donch_breaks=1,
    # R
    leg_risk=1.0, camp_risk=2.0, port_risk=20.0, daily_risk=4.0, addon="none",
    # G
    regime="none", breadth_x=50, pyhl=False,
    # D, K
    mode="split+dividend", cost_mult=1.0,
)

PRESETS = [(5, 2), (5, 3), (5, 4), (7, 4), (15, 4)]  # S-1a, S-1b, S-1c, S-2, S-3
RUN_BUDGET = 800


def _spec(block, label, **over):
    p = deepcopy(REFERENCE)
    unknown = set(over) - set(p)
    assert not unknown, unknown
    p.update(over)
    return {"block": block, "label": label, "params": p}


def block_P():
    p1 = [("ref", {})]
    p1 += [("hist5", dict(hist_years=5))]
    p1 += [(f"move{v}", dict(p1_move=v)) for v in (25, 100)]
    p1 += [(f"dur{v}", dict(p1_dur=v)) for v in (6, 24)]
    p1 += [(f"dd{v}", dict(p1_dd=v)) for v in (20, 50)]
    p1 += [(f"r2_{v}", dict(p1_r2=v)) for v in (0.6, 0.8)]
    return [_spec("P", f"P1[{a}]xP2[n{n}w{w}]", base_n=n, base_width=w, **o)
            for n, w in itertools.product((3, 6, 12), (20, 35, 50)) for a, o in p1]


def block_B():
    filters = [("ref", {})] + [(f"vol{v}", dict(vol_mult=v)) for v in (1.0, 1.5)] + [("ath", dict(ath=True))]
    filters += [(f"str{v}", dict(strength=v)) for v in (0.5, 0.75)] + [("invmid", dict(invalid="midpoint"))]
    out = []
    for basis, buf, cl in itertools.product(("close", "high"), (0.0, 1.0, 3.0), (1, 2, 3)):
        for fname, o in filters:
            out.append(_spec("B", f"{basis}/buf{buf}/cl{cl}/{fname}", basis=basis, buffer=buf, closes=cl, **o))
    return out


def block_C():
    return [_spec("C", f"def{d}/sig{n}/off{o}/{f}/exp{e}", definition=d, sig_count=n, offset=o, fill=f, expiry=e)
            for d, n, o, f, e in itertools.product(("A", "B"), (1, 2, 3), (0.0, 0.1, 0.25), ("stop", "next_open"),
                                                   (5, 10, 20))]


def block_F():
    return [_spec("F", f"L{a}/g{b}/r{c}/d{d}/v{e}", pole_len=a, pole_gain=b, retr=c, flag_dur=d, flag_vol=e)
            for a, b, c, d, e in itertools.product((5, 10, 20), (5, 10, 20), (25, 50, 75), (5, 10, 20),
                                                   (None, 1.0, 0.8))]


def block_S():
    out = [_spec("S", f"atr{p}x{m}/{meth}", atr_period=p, atr_mult=m, atr_method=meth)
           for p, m, meth in itertools.product((5, 7, 15), (2, 3, 4, 5, 6), ("wilder", "simple"))]
    for p, m in PRESETS:
        out += [_spec("S", f"atr{p}x{m}/weekly", atr_period=p, atr_mult=m, cadence="weekly"),
                _spec("S", f"atr{p}x{m}/trail_high", atr_period=p, atr_mult=m, trail_ref="high"),
                _spec("S", f"atr{p}x{m}/intraday", atr_period=p, atr_mult=m, trigger="intraday")]
    return out


def block_X():
    out = [_spec("X", f"m1/atr{p}x{m}", exit_model=1, atr_period=p, atr_mult=m) for p, m in PRESETS]
    out += [_spec("X", f"m2/sma{k}", exit_model=2, sma_closes=k) for k in (1, 2, 3)]
    out += [_spec("X", f"m3/donch{k}", exit_model=3, donch_breaks=k) for k in (1, 2)]
    out += [_spec("X", f"m4/atr{p}x{m}/sma{k}", exit_model=4, atr_period=p, atr_mult=m, sma_closes=k)
            for (p, m), k in itertools.product(PRESETS, (1, 2, 3))]
    out += [_spec("X", f"m5/atr{p}x{m}/donch{k}", exit_model=5, atr_period=p, atr_mult=m, donch_breaks=k)
            for (p, m), k in itertools.product(PRESETS, (1, 2))]
    return out


def block_R():
    return [_spec("R", f"leg{a}/camp{b}/port{c}/day{d}/{e}", leg_risk=a, camp_risk=b, port_risk=c, daily_risk=d, addon=e)
            for a, b, c, d, e in itertools.product((0.5, 1.0, 2.0), (1.0, 2.0), (10.0, 20.0), (2.0, 4.0, 6.0),
                                                   ("none", "target", "flag")) if a <= b]


def block_G():
    methods = [("none", 50), ("wk200", 50), ("d200", 50), ("tf3", 50)] + [("breadth", x) for x in (50, 60, 70)]
    return [_spec("G", f"{m}{'' if m != 'breadth' else x}/pyhl{int(py)}", regime=m, breadth_x=x, pyhl=py)
            for (m, x), py in itertools.product(methods, (False, True))]


def block_D():
    return [_spec("D", "ref/split-only", mode="split")]


def block_K():
    return [_spec("K", f"ref/cost{m}x", cost_mult=m) for m in (0.0, 2.0)]


def block_H():
    return [_spec("H", "ref/second-run")]


def block_ref():
    return [_spec("REF", "reference")]


BLOCKS = {"P": block_P, "B": block_B, "C": block_C, "F": block_F, "S": block_S, "X": block_X, "R": block_R,
          "G": block_G, "D": block_D, "K": block_K, "H": block_H, "REF": block_ref}
EXPECTED = {"P": 90, "B": 126, "C": 108, "F": 243, "S": 45, "X": 35, "R": 90, "G": 14, "D": 1, "K": 2, "H": 1}


def all_specs() -> list[dict]:
    """Runs of the pre-shortlist batch: blocks P B C F S X R G + D (reference only) + K (reference only) + H.
    The shortlist re-runs of D / K (<= 10 each) happen only after the PO freezes a shortlist."""
    out = []
    for b in ("P", "B", "C", "F", "S", "X", "R", "G", "D", "K", "H"):
        out += BLOCKS[b]()
    for i, s in enumerate(out):
        s["run_no"] = i + 1
    assert len(out) <= RUN_BUDGET, len(out)
    return out


def kind(block: str) -> str:
    return {"P": "event_p", "B": "event_b", "F": "event_f"}.get(block, "portfolio")
