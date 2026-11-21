# Pre-registration: did AT2018fyk come back on schedule in 2025?

Fixed on 2026-11-21, before any 2024-2026 X-ray or UV flux of AT2018fyk was measured by us.
Code version 0.1.0 (this commit). Any later change to the rule below will be listed under
"Deviations" with its date and reason, and the original rule will still be reported.

## The prediction being tested

AT2018fyk (ASASSN-18ul, z = 0.059) is the best-observed candidate **repeating partial
tidal disruption event**: a star on a ~3.5-year orbit around a ~10^7.7 solar-mass black
hole that loses part of its envelope at each close passage.

- Wevers et al. 2023, ApJL 942, L33 (arXiv:2209.07538) explained the 2020 X-ray/UV
  collapse and the 2021-22 return this way. They predicted a second shutoff around August
  2023 and a third brightening around day ~2400 after discovery (about March 2025).
- Pasham et al. 2024, ApJL 971, L31 (arXiv:2406.18124) saw the second shutoff starting on
  14 August 2023 and updated the ephemeris (period 1306 +/- 47 d). Their prediction: **the
  next rise in flux begins at MJD 60864 +/- 54 (2025 May 15 - 2025 August 31)**. In their
  words, "the future detection or nondetection thereof would provide strong evidence in
  support of or against this model."
- A competing picture (Wen et al. 2024, arXiv:2405.00894) explains the light curve as a
  single disruption in a massive black hole binary.

As of 2026-11-21 we found no paper, ATel or GCN reporting whether the 2025 return
happened (arXiv full-text search for AT2018fyk / ASASSN-18ul; ATel search; the 2026
papers arXiv:2602.18698 and arXiv:2609.29787 still describe the source only up to the
2023 shutoff, and arXiv:2606.06578, June 2026, lists it among candidates that "have only
exhibited two flares to date" without analysing 2025 data). Swift observed AT2018fyk 15 times in 2025 and once in 2026, and those data
are public in the HEASARC archive.

## Data

All Swift observations within 0.2 deg of the Chandra position (RA 22:50:16.17,
Dec -44:51:53.00), listed live from the HEASARC `swiftmastr` table. Observations with the
source more than 8 arcmin off-axis are excluded.

## Measurement (primary: Swift-XRT)

Following Pasham et al. 2024: cleaned photon-counting event lists, 0.3-10 keV (PI 30-1000),
source circle 47", background annulus 70"-235", net rate corrected for the 90.1% of the PSF
inside 47" (King profile). No exposure-map or vignetting correction. Detection: Poisson
probability of the source counts given the scaled background (at least one background
count assumed) below 0.135% (3 sigma) **and** at least 4 source counts. Non-detections get a
99.73% Bayesian upper limit (flat prior on the source, Kraft, Burrows & Nousek 1991). The
"level" of a measurement is its rate if detected, else its upper limit. Rates are converted to
luminosity only for display, with Pasham et al.'s 3.1e-11 erg/s/cm^2 per count/s and
D_L = 264.3 Mpc.

## Validation gates (must pass before anything is graded)

The pipeline must first reproduce the published history from the same data:

| Gate | Stack (MJD) | Pass if |
|---|---|---|
| G1 first outburst | 58369-58800 | detected at >= 10 sigma and rate >= 0.01 count/s |
| G2 first shutoff | 58930-59560 | level <= G1 rate / 10 (skipped if no data) |
| G3 second outburst | 59580-59945 | detected at >= 5 sigma and rate >= 5 x G2 level |
| G4 second shutoff | 60200-60310 | level <= 0.5 x G3 rate (skipped if no data) |

G1 and G3 must pass and no gate may fail; otherwise the outcome is
`UNGRADED_GATE_FAILURE` and no claim about 2025 is made.

## Primary grading rule

1. Baseline = stack of all observations in calendar 2024 (MJD 60310-60676), after the
   second shutoff. Threshold = max(0.005 count/s, 5 x baseline level).
   (0.005 count/s is about 1.3e42 erg/s, roughly 40% of the 2022 return's XRT level implied
   by Pasham et al.'s XMM fluxes and conversion factor, and more than 2x the 2023 pre-shutoff level.)
2. Candidates: every single observation from MJD 60310 on, and every run of 2 or 3
   consecutive observations spanning at most 30 days.
3. A candidate qualifies if it is detected and its rate is >= the threshold.
4. The return date is the earliest date by which a qualifying candidate is complete
   (its last observation). The previous observation gives the onset bracket.
5. Outcome:
   - `ON_TIME_1SIGMA`: return date in MJD 60810-60918
   - `WITHIN_2SIGMA`: in MJD 60756-60972 but outside the 1-sigma window
   - `EARLY`: MJD 60676-60756; `DURING_BASELINE`: before MJD 60676
   - `LATE`: after MJD 60972
   - `NO_RETURN`: nothing qualifies in the data available.

## Interpretation fixed in advance

- `ON_TIME_1SIGMA` or `WITHIN_2SIGMA`: the third return arrived as the repeating partial
  TDE ephemeris predicted, the first successful forward prediction of a third flare from
  this source.
- `LATE` or `EARLY`: a return, but the period or fallback time changed; we report by how much.
- `NO_RETURN`: we report the 2-sigma-window stack's level as a fraction of our own measured
  2022 (G3) rate. If that fraction is below 0.2, we say the data rule out a third return as
  bright as 20% of the second one in the predicted window. That would mean the star did not
  survive, the return was much fainter, or the model is wrong. If it is not below 0.2, we say the data
  are not deep enough to decide.
- Sampling gaps are reported as they are: a rise that began and ended between two
  observations cannot be excluded.

## Secondary (descriptive, does not change the primary outcome)

Swift-UVOT 5" aperture photometry (host + transient, no host subtraction) from 2022 on, in
UVW2, UVM2 and UVW1. A UV rise is flagged if the brightest 2-sigma-window measurement in a
filter is >= 0.3 mag brighter than that filter's 2024 median and >= 3 sigma above it.

## Before any public write-up

Check arXiv, ATel, GCN, Google Scholar and the authors' pages again for a report of the
2025 outcome; credit Wevers et al. 2023, Pasham et al. 2024 and Wen et al. 2024.

## Deviations

None yet.
