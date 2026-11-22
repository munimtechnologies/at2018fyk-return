# Grading: did AT2018fyk come back on schedule in 2025? (code 0.1.0)

Graded on 2026-11-22 against [PREREGISTRATION.md](PREREGISTRATION.md), which was committed on
2026-11-21 (commit 37e07a7) before any 2024-2026 flux was measured. The job ran once, on
2026-11-22 (13:00-13:23 UTC), on the public NASA Swift archive. Unit tests passed before the
run. No deviations from the pre-registered rule.

**Pre-registered outcome: `NO_RETURN`, reading `RULES_OUT_20PCT_RETURN`.**

Swift saw no X-rays from AT2018fyk in the window where the repeating partial tidal disruption
ephemeris put its third return. Within the 2-sigma window of Pasham et al. (2024), MJD
60756-60972 (2025 March 22 - October 24), all 11 Swift-XRT observations (18.6 ks) together hold
16 counts in the source circle against 19.1 expected from the background. The 99.73% upper
limit is 8.4e-4 count/s (about 2.2e41 erg/s), **6.4% of our own measured level of the 2022
return**. The pre-registered bar was 20%.

## Validation gates (all passed)

The same code first reproduced the published history from the same archive:

| Gate | MJD range | Observations | Measured | Rule | Result |
|---|---|---|---|---|---|
| G1 first outburst | 58384-58800 | 128 | 0.0997 cps, > 40 sigma | >= 10 sigma, >= 0.01 cps | PASS |
| G2 first shutoff | 58930-59031 | 9 | not detected, UL 0.00117 cps | <= G1/10 | PASS |
| G3 second outburst (2022 return) | 59585-59914 | 36 | 0.01317 +/- 0.0005 cps, > 40 sigma | >= 5 sigma, >= 5x G2 | PASS |
| G4 second shutoff | 60212-60303 | 4 | not detected, UL 0.00199 cps | <= 0.5x G3 | PASS |

The 2022 rate agrees with the level implied by Pasham et al.'s XMM-Newton fluxes and conversion
factor (the pre-registration estimated ~0.0125 cps before measuring).

## Primary grading

| Stack | MJD range | Obs | Exposure (s) | Counts (src / expected bkg) | Level (cps) | % of 2022 |
|---|---|---|---|---|---|---|
| 2024 baseline | 60485-60662 | 9 | 11,305 | 20 / 15.5 | UL 0.00204 | 15.5 |
| 1-sigma window (May 15-Aug 31 2025) | 60844-60894 | 5 | 4,717 | 1 / 2.7 | UL 0.00164 | 12.5 |
| 2-sigma window (Mar 22-Oct 24 2025) | 60759-60938 | 11 | 18,560 | 16 / 19.1 | UL 0.00084 | 6.4 |
| After the window | 60998-61312 | 3 | 2,178 | 3 / 1.4 | UL 0.00533 | 40.5 |

Threshold for a return = max(0.005, 5 x baseline level) = 0.0102 cps. No single observation and
no run of 2-3 observations within 30 days was detected above it (0 qualifying sets).
Per-observation numbers: [results/v0.1.0/window_observations.csv](results/v0.1.0/window_observations.csv);
stack summary: [results/v0.1.0/stacks_summary.csv](results/v0.1.0/stacks_summary.csv); full output:
[results/v0.1.0/results.json](results/v0.1.0/results.json).

## Secondary (UV, descriptive, pre-registered as not changing the outcome)

No UV rise by the pre-registered rule (>= 0.3 mag and >= 3 sigma above the 2024 median) in any
filter. UVW2: 2022 median 0.625 cps, 2024 median 0.035 cps, brightest window observation 0.106
+/- 0.037 cps (a 137-s exposure on 2025 Aug 6; 1.9 sigma). UVM2: brightest window observation 0.078
cps on 2025 Sep 20 (2.4 sigma above a 0.038 cps baseline). Both are far below the 2022 levels
(0.625 and 0.394 cps). UVW1 has only one 2024 point (not graded). UV values include the host galaxy.

## What the pre-registration says this means

`NO_RETURN` with the window level below 20% of the 2022 return: the data rule out a third return
as bright as 20% of the second one in the predicted window. Either the star did not survive its
third passage, the return was much fainter, or the repeating partial disruption model for this
source is wrong.

## Descriptive notes (not part of the pre-registered rule)

- **Where the depth comes from.** 13.4 ks of the 18.6 ks in the 2-sigma stack is from five
  observations on 2025 March 25 - April 14 (MJD 60759-60779), around Wevers et al.'s (2023)
  forecast of ~2025 March (MJD ~60769). The core 1-sigma window (May 15 - Aug 31) has 4.7 ks and
  a limit of 12.5% of the 2022 level.
- **A sampling gap.** Between 2025 July 9 and September 20 Swift took only one 132-s exposure.
  A flare that began in that gap would be caught first by the 475-s September 20 observation
  (limit 0.018 cps, above the 2022 level) and the 1.9-ks 2025 December 5 observation (limit
  0.0062 cps, 47% of the 2022 level). Co-author Eric Coughlin said in the August 2024 NASA
  Chandra press release that the third episode would "last for almost two years" (and would
  probably be "more of a snack than a full meal"), so a return beginning anywhere in the window and as
  bright as the 2022 one would still have been on in December 2025; a return under ~47% of it
  that began after July 9 is not excluded by these data.
- **A dimmer third flare.** The 2022 return was 7.6 times fainter than the 2019 outburst in our
  rates (0.0132 vs 0.0997 cps). A third return fainter by the same factor would be ~0.0017 cps,
  just above the 1-sigma-window limit (0.00164) and twice the 2-sigma-window limit (0.00084).
- **Bad columns.** Rates use simple apertures without exposure maps; a CCD bad column can lower a
  single observation's rate by up to ~30%, which would raise the 6.4% limit to at most ~8%.
- The source was 1.2-2.6 arcmin off-axis in all 2025-26 observations (small vignetting).

## Context

- Wevers et al. 2023 (arXiv:2209.07538) and Pasham et al. 2024 (arXiv:2406.18124) predicted the
  third rebrightening; Pasham et al. wrote that its "detection or nondetection thereof would
  provide strong evidence in support of or against this model."
- Hinkle et al. 2026 (arXiv:2606.06578) found the predicted third flares of two other repeating
  TDE candidates, AT2022dbl and AT2020vdq, missing in early 2026, and suggested that "a
  significant fraction of systems may produce only two observable flares." AT2018fyk now shows
  the same behaviour in X-rays.
- Wen et al. 2024 (arXiv:2405.00894) proposed a supermassive black hole binary instead.
- An XMM-Newton observation of 2026 October 27 (0981980101) is still proprietary, and Chandra
  32833 is planned for the predicted third-shutoff window in 2027: the original team is still
  observing and may know more than the public data show.

## Limits

Only Swift data were used. Simple aperture photometry; sparse sampling (see above); upper limits
assume the 2022 spectrum's count-to-flux conversion. The work was carried out with AI agents
working for MV2 of Munim, Inc.; no human expert has checked it yet.
