# Copyright 2026 Munim, Inc.
# SPDX-License-Identifier: Apache-2.0
"""Validation gates and the pre-registered grading rule (see PREREGISTRATION.md).

Every number here is fixed in PREREGISTRATION.md before any 2024-2026 flux was measured.
"""
from . import photometry

# Pasham et al. 2024: next rise at MJD 60864 +/- 54 (observer frame).
PRED_MJD = 60864.0
PRED_SIG = 54.0
WINDOW_1S = (PRED_MJD - PRED_SIG, PRED_MJD + PRED_SIG)          # 60810 - 60918
WINDOW_2S = (PRED_MJD - 2 * PRED_SIG, PRED_MJD + 2 * PRED_SIG)  # 60756 - 60972
# Wevers et al. 2023 earlier prediction: day ~2400 after t0 = MJD 58369.2 -> MJD ~60769.
WEVERS_MJD = 58369.2 + 2400.0

BASELINE = (60310.0, 60676.0)  # calendar 2024, after the second shutoff
SEARCH_START = 60310.0
THRESH_ABS = 0.005  # count/s, 0.3-10 keV, PSF corrected
THRESH_REL = 5.0    # times the baseline level (rate if detected, else 3-sigma upper limit)
MAX_STACK_LEN = 3
MAX_STACK_SPAN = 30.0  # days

GATES = {
    "G1_first_outburst": (58369.0, 58800.0),
    "G2_first_shutoff": (58930.0, 59560.0),
    "G3_second_outburst": (59580.0, 59945.0),
    "G4_second_shutoff": (60200.0, 60310.0),
}


def _in(r, lo, hi):
    return lo <= r["mjd"] < hi


def run_gates(rows):
    """Reproduce the published history before grading anything new."""
    st = {k: photometry.stack(r for r in rows if _in(r, lo, hi)) for k, (lo, hi) in GATES.items()}
    out = {}
    g1, g2, g3, g4 = (st[k] for k in GATES)

    if g1 is None:
        out["G1_first_outburst"] = "NO_DATA"
    else:
        ok = g1["detected"] and g1["sigma"] >= 10.0 and g1["rate"] >= 0.01
        out["G1_first_outburst"] = "PASS" if ok else "FAIL"

    if g2 is None or g1 is None:
        out["G2_first_shutoff"] = "NO_DATA"
    else:
        out["G2_first_shutoff"] = "PASS" if g2["level"] <= g1["rate"] / 10.0 else "FAIL"

    if g3 is None:
        out["G3_second_outburst"] = "NO_DATA"
    else:
        ok = g3["detected"] and g3["sigma"] >= 5.0
        if g2 is not None:
            ok = ok and g3["rate"] >= 5.0 * g2["level"]
        out["G3_second_outburst"] = "PASS" if ok else "FAIL"

    if g4 is None or g3 is None:
        out["G4_second_shutoff"] = "NO_DATA"
    else:
        out["G4_second_shutoff"] = "PASS" if g4["level"] <= 0.5 * g3["rate"] else "FAIL"

    passed = (
        out["G1_first_outburst"] == "PASS"
        and out["G3_second_outburst"] == "PASS"
        and "FAIL" not in out.values()
    )
    return {"status": out, "all_passed": passed, "stacks": st}


def candidates(rows):
    """Single observations and runs of up to 3 consecutive observations spanning <= 30 days."""
    rs = sorted((r for r in rows if r["mjd"] >= SEARCH_START), key=lambda r: r["mjd"])
    for i in range(len(rs)):
        for k in range(1, MAX_STACK_LEN + 1):
            grp = rs[i:i + k]
            if len(grp) < k:
                break
            if grp[-1]["mjd"] - grp[0]["mjd"] > MAX_STACK_SPAN:
                break
            yield grp


def classify(mjd):
    if mjd is None:
        return "NO_RETURN"
    if WINDOW_1S[0] <= mjd <= WINDOW_1S[1]:
        return "ON_TIME_1SIGMA"
    if WINDOW_2S[0] <= mjd <= WINDOW_2S[1]:
        return "WITHIN_2SIGMA"
    if mjd < BASELINE[1]:
        return "DURING_BASELINE"
    if mjd < WINDOW_2S[0]:
        return "EARLY"
    return "LATE"


def grade(rows):
    """Apply the pre-registered rule to per-observation measurements (dicts with mjd, counts)."""
    base = photometry.stack(r for r in rows if _in(r, *BASELINE))
    if base is None:
        return {"outcome": "UNGRADABLE_NO_BASELINE"}
    thr = max(THRESH_ABS, THRESH_REL * base["level"])
    qualifying = []
    for grp in candidates(rows):
        m = photometry.stack(grp)
        if m["detected"] and m["rate"] >= thr:
            qualifying.append(m)
    first = min(qualifying, key=lambda m: (m["mjd_last"], m["n_obs"])) if qualifying else None
    first_mjd = first["mjd_last"] if first else None

    srt = sorted((r for r in rows if r["mjd"] >= SEARCH_START), key=lambda r: r["mjd"])
    bracket = None
    if first is not None:
        before = [r for r in srt if r["mjd"] < first["mjd_first"]]
        bracket = [before[-1]["mjd"] if before else None, first_mjd]

    in2 = photometry.stack(r for r in rows if WINDOW_2S[0] <= r["mjd"] <= WINDOW_2S[1])
    in1 = photometry.stack(r for r in rows if WINDOW_1S[0] <= r["mjd"] <= WINDOW_1S[1])
    post = photometry.stack(r for r in rows if r["mjd"] > WINDOW_2S[1])
    return {
        "outcome": classify(first_mjd),
        "threshold_rate": thr,
        "baseline": base,
        "first_return": first,
        "first_return_mjd": first_mjd,
        "onset_bracket_mjd": bracket,
        "n_qualifying_sets": len(qualifying),
        "window_1sigma_stack": in1,
        "window_2sigma_stack": in2,
        "post_window_stack": post,
        "window_1sigma_obs": [r["obsid"] for r in srt if WINDOW_1S[0] <= r["mjd"] <= WINDOW_1S[1]],
        "window_2sigma_obs": [r["obsid"] for r in srt if WINDOW_2S[0] <= r["mjd"] <= WINDOW_2S[1]],
    }
