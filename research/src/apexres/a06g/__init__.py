"""THROWAWAY research sandbox for issue #25 (A0.6g), protocol pr-0.6 (extends pr-0.3 / pr-0.4 / pr-0.5), D-017.

Never import from domain/ or production code; nothing in production imports this. All results are
RESEARCH ONLY: optimistic, survivorship-biased; not product data. No hold-out access: nothing in this
package opens or passes `open_holdout`; the development period ends 2017-12-31."""
from __future__ import annotations

PROTOCOL_VERSION = "pr-0.6"
PO_APPROVAL_REF = "https://github.com/vadimvvlasov/apex-investment-hub-app/issues/25#issuecomment-7305083062"
REFERENCE_HASH = "7e94ca28e474bb42458b3a07c37219914dafb49f9a038909caac66af73882e5c"
SNAPSHOT_ID = "snap-20261201-aaa4b532"

# reused runs (pr-0.6 §6). key -> (source, run_no or a0.6f key, label). Source "9" = #9 run_index.csv, "23" = a0.6f run_index.csv
REUSED = {
    "R-ref": ("9", 705, "leg1.0/camp2.0/port10.0/day4.0/none"),  # protocol §6: run 705, output hash identical to run 616 (m1/atr7x4)
    "R-ref-2x": ("9", 754, "ref/cost2.0x"),
    "G-1x-H-G1": ("9", 669, "leg0.5/camp2.0/port10.0/day4.0/none"),
    "G-1x-H-G2": ("9", 723, "leg2.0/camp2.0/port10.0/day4.0/none"),
    "D-relaxed": ("23", "D-relaxed", "#23 relaxed-cash run"),
}
# hypothesis -> (arm label in block R, risk_per_leg_pct, arm index for seeds)
ARMS = {"H-G1": ("leg0.5/camp2.0/port10.0/day4.0/none", 0.5, 1), "H-G2": ("leg2.0/camp2.0/port10.0/day4.0/none", 2.0, 2)}
HYPS = list(ARMS)
N_DRAWS = 100
Q_FDR = 0.10
SEED_BASE = 20261201        # base seed of the subset draws (recorded in every manifest)
SAMPLE_SEED = 20261206
MIN_N = 30
CAP = 209
N_HYPOTHESES = 2
N_PRIMARY_TESTS = 4
N_TRIALS = 3
HOLDOUT_START = "2018-01-01"
UPPER_BOUND = "UPPER-BOUND-NOT-A-RULE"
U0_LABEL = ("RESEARCH — optimistic, survivorship-biased; not product data. U0 = current S&P 500 and S&P MidCap 400 constituents on the "
            "snapshot date; results likely too favourable (direction of the bias only, no magnitude, no correction).")
DAILY_WINDOWS = [("2008-01-01", "2009-12-31"), ("2010-01-01", "2011-12-31"), ("2012-01-01", "2013-12-31"),
                 ("2014-01-01", "2015-12-31"), ("2016-01-01", "2017-12-31")]
