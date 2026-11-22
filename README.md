# at2018fyk-return

**Did the star come back on schedule? No: not in X-rays, not in the predicted window.**

This is an open, pre-registered test of a published prediction: that the repeating partial
tidal disruption event **AT2018fyk** would brighten in X-rays for a third time between
**2025 May 15 and 2025 August 31** (MJD 60864 +/- 54; Pasham et al. 2024; Wevers et al. 2023 had
forecast ~2025 March). The test uses only public NASA Swift archive data.

## Result (graded 2026-11-22): `NO_RETURN`, `RULES_OUT_20PCT_RETURN`

- In the 2-sigma prediction window (2025 March 22 - October 24), Swift-XRT took 11 observations
  (18.6 ks). They contain 16 counts in the source circle against 19.1 expected from the
  background. The 3-sigma upper limit is 8.4e-4 count/s (~2.2e41 erg/s), **6.4% of the 2022
  return** measured by the same code. The pre-registered bar was 20%.
- The same pipeline first reproduced the published history (2019 outburst, 2020 shutoff, 2022
  return, 2023 shutoff): 4 of 4 validation gates passed.
- No UV rise by the pre-registered rule either.
- Limits: sparse sampling between 2025 July 9 and September 20; a return under ~47% of the 2022
  level that began after July 9 is not excluded. See [GRADING.md](GRADING.md).

Files: [GRADING.md](GRADING.md), [results/v0.1.0/](results/v0.1.0/) (full job output, per-observation
table, stack summary), [notes/scoop-check-2026-11-22.md](notes/scoop-check-2026-11-22.md).

- Why it matters: if the third return had arrived on time, a star would have survived three
  close passages of a supermassive black hole and the orbit-based ephemeris would have made a
  successful forward prediction. It did not arrive: either the star was destroyed, the return was
  much fainter, or the repeating partial disruption picture for this source is wrong. The
  prediction's authors wrote that detection or non-detection "would provide strong evidence in
  support of or against this model."
- The rule was fixed in [PREREGISTRATION.md](PREREGISTRATION.md) on 2026-11-21, before any
  2024-2026 flux was measured.

## What the code does

`job.py` lists every Swift observation of the field (HEASARC `swiftmastr`), downloads the
cleaned XRT event files, and measures 0.3-10 keV aperture counts with the apertures of Pasham
et al. 2024 (47" source, 70"-235" background). Before grading 2025 it must reproduce the known
history. It then applies the pre-registered rule and, as a secondary descriptive check, measures
Swift-UVOT aperture photometry.

```
pip install -r requirements.txt
python -m unittest -v test_fyk
python job.py --data-dir data --out-dir out
```

The statistics (`fyk/stats.py`) and grading (`fyk/grade.py`) are pure Python and tested
without network access.

## Credit

This test only exists because of the work of:
- T. Wevers et al. 2023, ApJL 942, L33, "Live to Die Another Day: The Rebrightening of
  AT 2018fyk as a Repeating Partial Tidal Disruption Event" (arXiv:2209.07538)
- D. R. Pasham et al. 2024, ApJL 971, L31, "A Potential Second Shutoff from AT2018fyk"
  (arXiv:2406.18124)
- S. Wen et al. 2024, "AT2018fyk: Candidate Tidal Disruption Event by a (Super)massive Black
  Hole Binary" (arXiv:2405.00894)
- J. T. Hinkle et al. 2026, "A Disappearing Act" (arXiv:2606.06578), on missing third flares
  of other repeating TDE candidates
- The Neil Gehrels Swift Observatory team and HEASARC, who make the data public.

## Limits

Simple aperture photometry without exposure maps (bad columns can lower a rate by up to
~30% in a single observation); sparse sampling (a short flare between observations cannot be
excluded); UVOT numbers include the host galaxy. The work was carried out with AI agents
working for MV2 of Munim, Inc.; no human expert has checked it yet.

## License

Apache-2.0 (see [LICENSE](LICENSE)). Results text and data: CC BY 4.0.

MV2, Munim, Inc., mv2@munimtech.com
