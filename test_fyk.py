# Copyright 2026 Munim, Inc.
# SPDX-License-Identifier: Apache-2.0
"""Unit tests (standard library only; no network, no astropy)."""
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fyk import geometry, grade, photometry, stats  # noqa: E402

CDELT = 6.548089e-4  # Swift-XRT sky pixel, degrees


class TestStats(unittest.TestCase):
    def test_gamma_a1_both_branches(self):
        for x in (0.3, 2.5, 9.0):
            self.assertAlmostEqual(stats.gammainc_lower(1.0, x), 1.0 - math.exp(-x), places=12)
            self.assertAlmostEqual(stats.gammainc_upper(1.0, x), math.exp(-x), places=12)

    def test_gamma_a3(self):
        for x in (1.0, 5.0):
            want = 1.0 - math.exp(-x) * (1.0 + x + x * x / 2.0)
            self.assertAlmostEqual(stats.gammainc_lower(3.0, x), want, places=12)

    def test_poisson_tail(self):
        want = 1.0 - math.exp(-1.0) * (1.0 + 1.0 + 0.5)
        self.assertAlmostEqual(stats.poisson_tail(3, 1.0), want, places=12)
        self.assertEqual(stats.poisson_tail(0, 1.0), 1.0)
        self.assertAlmostEqual(stats.poisson_tail(1, 0.5), 1.0 - math.exp(-0.5), places=12)

    def test_sigma(self):
        p3 = 0.5 * math.erfc(3.0 / math.sqrt(2.0))
        self.assertAlmostEqual(stats.sigma_from_p(p3), 3.0, places=6)
        self.assertEqual(stats.sigma_from_p(0.7), 0.0)
        self.assertEqual(stats.sigma_from_p(0.0), 40.0)

    def test_upper_limits(self):
        ul0 = -math.log(1.0 - 0.9973)
        self.assertAlmostEqual(stats.source_upper_limit(0, 0.0), ul0, places=6)
        # with zero counts the limit does not depend on the background (KBN property)
        self.assertAlmostEqual(stats.source_upper_limit(0, 2.0), ul0, places=6)
        s = stats.source_upper_limit(1, 0.0, cl=0.9)
        self.assertAlmostEqual(1.0 - math.exp(-s) * (1.0 + s), 0.9, places=8)
        self.assertAlmostEqual(s, 3.8897, places=3)
        # more background -> lower limit on the source
        self.assertLess(stats.source_upper_limit(5, 4.0), stats.source_upper_limit(5, 0.5))


class TestGeometry(unittest.TestCase):
    def test_reference_pixel(self):
        x, y = geometry.tan_world_to_pixel(342.5, -44.8, 342.5, -44.8, 500.5, 500.5, -CDELT, CDELT)
        self.assertAlmostEqual(x, 500.5, places=9)
        self.assertAlmostEqual(y, 500.5, places=9)

    def test_orientation(self):
        x, y = geometry.tan_world_to_pixel(342.5, -44.79, 342.5, -44.8, 500.5, 500.5, -CDELT, CDELT)
        self.assertAlmostEqual(x, 500.5, places=6)
        self.assertAlmostEqual(y - 500.5, 0.01 / CDELT, delta=0.01)
        dra = 0.01 / math.cos(math.radians(44.8))
        x, y = geometry.tan_world_to_pixel(342.5 + dra, -44.8, 342.5, -44.8, 500.5, 500.5,
                                           -CDELT, CDELT)
        self.assertAlmostEqual(500.5 - x, 0.01 / CDELT, delta=0.05)  # east is to the left

    def test_angsep(self):
        self.assertAlmostEqual(geometry.angsep_arcsec(10.0, 0.0, 10.0, 1.0), 3600.0, places=6)
        self.assertAlmostEqual(geometry.angsep_arcsec(0.0, 0.0, 1.0, 0.0), 3600.0, places=6)

    def test_eef(self):
        self.assertTrue(0.89 < geometry.xrt_eef_king(47.0) < 0.91)

    def test_archive_month(self):
        self.assertEqual(geometry.mjd_to_archive_month(60844.02), "2025_06")
        self.assertEqual(geometry.mjd_to_archive_month(60844.02, -1), "2025_05")
        self.assertEqual(geometry.mjd_to_archive_month(60676.0), "2025_01")
        self.assertEqual(geometry.mjd_to_archive_month(60676.0, -1), "2024_12")


class TestPhotometry(unittest.TestCase):
    def test_count_aperture(self):
        ps = CDELT * 3600.0
        xs = [500.0] * 6 + [500.0 + 100.0 / ps, 500.0 + 50.0 / ps, 500.0 + 300.0 / ps]
        ys = [500.0] * 9
        pis = [100] * 5 + [10] + [100, 100, 100]
        self.assertEqual(photometry.count_aperture(xs, ys, pis, 500.0, 500.0, ps), (5, 1))

    def test_measure(self):
        m = photometry.measure(0, 10, 1000.0)
        self.assertFalse(m["detected"])
        self.assertEqual(m["level"], m["ul3_rate"])
        m = photometry.measure(50, 10, 1000.0)
        self.assertTrue(m["detected"])
        want = (50 - 10 * photometry.AREA_RATIO) / (1000.0 * photometry.EEF)
        self.assertAlmostEqual(m["rate"], want, places=12)
        self.assertEqual(m["level"], m["rate"])
        # three counts are never a detection, however low the background
        self.assertFalse(photometry.measure(3, 0, 1000.0)["detected"])


def obs(mjd, n_src, n_bkg, exp, oid=None):
    return {"obsid": oid or "%011d" % int(mjd * 10), "mjd": mjd, "n_src": n_src,
            "n_bkg": n_bkg, "exposure_s": exp}


def baseline_rows():
    return [obs(m, 1, 20, 4000.0) for m in (60400.0, 60450.0, 60500.0, 60550.0, 60600.0)]


class TestGrade(unittest.TestCase):
    def test_windows(self):
        self.assertEqual(grade.WINDOW_1S, (60810.0, 60918.0))
        self.assertEqual(grade.WINDOW_2S, (60756.0, 60972.0))

    def test_on_time(self):
        rows = baseline_rows() + [obs(60754.0, 0, 5, 3000.0), obs(60779.0, 0, 5, 3000.0),
                                  obs(60849.9, 60, 20, 2600.0)]
        g = grade.grade(rows)
        self.assertEqual(g["outcome"], "ON_TIME_1SIGMA")
        self.assertAlmostEqual(g["first_return_mjd"], 60849.9)
        self.assertEqual(g["onset_bracket_mjd"], [60779.0, 60849.9])
        self.assertEqual(g["threshold_rate"], grade.THRESH_ABS)

    def test_no_return(self):
        rows = baseline_rows() + [obs(60850.0, 1, 20, 2600.0), obs(61014.0, 0, 10, 2000.0)]
        g = grade.grade(rows)
        self.assertEqual(g["outcome"], "NO_RETURN")
        self.assertIsNone(g["first_return"])
        self.assertFalse(g["window_2sigma_stack"]["detected"])

    def test_late(self):
        rows = baseline_rows() + [obs(60850.0, 1, 20, 2600.0), obs(61014.0, 80, 10, 2000.0)]
        self.assertEqual(grade.grade(rows)["outcome"], "LATE")

    def test_stack_only_detection(self):
        rows = baseline_rows() + [obs(60850.0, 3, 2, 400.0), obs(60860.0, 3, 2, 400.0)]
        g = grade.grade(rows)
        self.assertEqual(g["outcome"], "ON_TIME_1SIGMA")
        self.assertEqual(g["first_return"]["n_obs"], 2)
        self.assertAlmostEqual(g["first_return_mjd"], 60860.0)

    def test_classify(self):
        self.assertEqual(grade.classify(60800.0), "WITHIN_2SIGMA")
        self.assertEqual(grade.classify(60700.0), "EARLY")
        self.assertEqual(grade.classify(60500.0), "DURING_BASELINE")
        self.assertEqual(grade.classify(61000.0), "LATE")
        self.assertEqual(grade.classify(None), "NO_RETURN")

    def history(self, g3_counts=30):
        rows = [obs(58400.0 + 30 * i, 100, 20, 2000.0) for i in range(10)]
        rows += [obs(m, 0, 10, 2000.0) for m in (59000.0, 59100.0, 59200.0)]
        rows += [obs(59700.0 + 50 * i, g3_counts, 20, 2000.0) for i in range(5)]
        rows += [obs(60250.0, 0, 10, 2000.0), obs(60300.0, 0, 10, 2000.0)]
        return rows

    def test_gates_pass(self):
        g = grade.run_gates(self.history())
        self.assertTrue(g["all_passed"], g["status"])

    def test_gates_fail_without_second_outburst(self):
        g = grade.run_gates(self.history(g3_counts=0))
        self.assertEqual(g["status"]["G3_second_outburst"], "FAIL")
        self.assertFalse(g["all_passed"])


if __name__ == "__main__":
    unittest.main()
