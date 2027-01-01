"""Run with python -IB test_review.py in the checkout or extracted kit."""
import io
import json
import subprocess
import sys
import unittest
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE))

import review


class Examples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw = subprocess.check_output(
            [sys.executable, "-IB", str(HERE / "review.py"), "--json"], timeout=180)
        cls.report = json.loads(raw)

    def test_two_different_cutoffs(self):
        v = self.report["veritas"]
        self.assertEqual((v["layouts"], v["items"]), (945, 1000))
        self.assertEqual((v["directed"], v["same_slots"], v["fixed"]), (264600, 88200, 39676))
        self.assertEqual((v["one_sided"], v["two_sided"], v["both"]), (49, 54, 0))
        self.assertEqual((v["starts_one"], v["starts_two"]), (18, 23))
        first, second = v["biology"]
        self.assertEqual(first["change"], [150, 123])
        self.assertEqual(first["correct"], [159, 134])
        self.assertEqual(first["discordant"], [[120, 95], [119, 94]])
        self.assertEqual([round(x, 8) for x in first["one_sided"]], [0.05072616, 0.04992811])
        self.assertGreater(min(first["two_sided"]), .05)
        self.assertEqual(second["change"], [284, 277])
        self.assertEqual(second["correct"], [159, 129])
        self.assertEqual(second["discordant"], [[125, 95], [124, 94]])
        self.assertEqual([round(x, 8) for x in second["two_sided"]], [0.05031456, 0.04926582])
        self.assertLess(max(second["one_sided"]), .05)

    def test_exact_ties_and_direction(self):
        self.assertEqual(review.tails(0, 0), (1, 1))
        self.assertEqual(review.tails(5, 0), (Fraction(1, 32), Fraction(1, 16)))
        self.assertEqual(review.tails(0, 5), (1, Fraction(1, 16)))
        self.assertEqual(review.tails(2, 2), (Fraction(11, 16), 1))

    def test_rounding_boundary(self):
        # A count of one lands at 0.005%, a count of three at 0.015%.
        self.assertEqual(review.counts(20000, "0.01"), [1, 2])
        self.assertEqual(review.counts(20000, "0.01", inclusive=True), [1, 2, 3])
        self.assertEqual(review.counts(20000, "0.00"), [0])
        self.assertEqual(review.counts(20000, "100.00"), [19999, 20000])

    def test_table_6_and_missing_tasks(self):
        for key in ("half_up", "inclusive"):
            table = self.report["bylinescope"][key]
            self.assertEqual(len(table), 21)
            self.assertEqual([r["items"] for r in table if r["table"] == 7], [20282] * 5)
            (row,) = [r for r in table if r["gap"]]
            self.assertEqual((row["table"], row["name"], row["gap"]), (6, "transformers", 6))
            self.assertEqual(row["items"], 25282)
            self.assertEqual(row["task_sums"], [10754, 10755])
            self.assertEqual(row["pooled"], [10747, 10748])
            self.assertEqual(row["hypothetical_42_54"], [10754, 10755, 10756])

    def test_payload_bytes_and_metadata(self):
        lm = self.report["lanmend"]
        self.assertEqual((lm["targets"], lm["masks"], lm["cases"]), (3, 70, 420))
        self.assertEqual((lm["lanmend_bytes"], lm["zsync_1k_bytes"]), (0, 0))
        self.assertEqual((lm["zsync_4k_cases"], lm["zsync_4k_bytes"]), (360, 3932160))
        self.assertEqual((lm["zsync_4k_0123_bytes"], lm["zsync_4k_0246_bytes"]), (0, 28672))
        self.assertEqual(lm["lanmend_map_bytes"], (1724 + 2620 + 2652) * 140)
        self.assertEqual(lm["zsync_1k_control_bytes"], 24787 * 420)
        self.assertEqual(lm["zsync_4k_control_bytes"], 6355 * 420)

    def test_receipt_corruption(self):
        tables, count = review.inputs(HERE)
        self.assertEqual(count, 8 if (HERE / "demo").exists() else 5)
        files = {k: tables[k] for k in ("windows.json", "macos.json", "linux.json")}
        with self.assertRaises(ValueError):
            review.payload.replay({**files, "linux.json": files["linux.json"] + b" "})
        files.pop("macos.json")
        with self.assertRaises(ValueError):
            review.payload.replay(files)

    def test_zip_requires_original_demos(self):
        with ZipFile(io.BytesIO(), "w") as z:
            z.write(HERE / "sources.json", "sources.json")
            for name in (HERE / "data").glob("*.json"):
                z.write(name, "data/" + name.name)
            with self.assertRaises(KeyError):
                review.inputs(z)
            z.writestr("demo/BylineScope.html", b"<html></html>")
            with self.assertRaises(ValueError):
                review.inputs(z)

    def test_manifest_corruption(self):
        with ZipFile(io.BytesIO(), "w") as z:
            z.writestr("sources.json", b"{}")
            with self.assertRaises(ValueError):
                review.inputs(z)


if __name__ == "__main__":
    unittest.main()
