#!/usr/bin/env python3
"""Publicly runnable verification suite for playstealanegg.com calculator math & dataset parity.

Run: python3 -m unittest tests/test_calc_income.py -v
"""
from __future__ import annotations

import csv
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import calc_income  # noqa: E402


def inverse_weight_ratio(income_factor: float) -> float:
    boundary = 125.0 ** (37.0 / 60.0)
    if income_factor <= boundary:
        return income_factor ** (60.0 / 37.0)
    soft_const = 125.0 ** (13.0 / 60.0)
    return (income_factor / soft_const) ** (5.0 / 2.0)


class TestStealAnEggMath(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.vectors = json.loads((ROOT / "tests" / "expected_vectors.json").read_text(encoding="utf-8"))
        cls.muts = calc_income.load_mutations()

    def test_csv_json_parity_24_mutations(self) -> None:
        j = json.loads((ROOT / "data" / "mutations.json").read_text(encoding="utf-8"))
        with (ROOT / "data" / "mutations.csv").open(encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual(j["count"], 24)
        self.assertEqual(len(j["mutations"]), 24)
        self.assertEqual(len(rows), 24)
        keys = {m["key"] for m in j["mutations"]}
        for required in ("jolly", "rainbow", "copper", "dark-matter", "enchanted", "aurora", "frostbite", "arctic"):
            self.assertIn(required, keys)

    def test_piecewise_weight_vectors(self) -> None:
        for v in self.vectors["weight_vectors"]:
            got = calc_income.calc_weight_mult(v["actual_kg"], v["base_kg"])
            self.assertEqual(f"{got:.2f}", v["expected_mult_2dp"], msg=f"Failed {v['regime']}")
        # Boundary continuity at exactly 125x
        below = 125.0 ** (37.0 / 60.0)
        above = (125.0 ** (2.0 / 5.0)) * (125.0 ** (13.0 / 60.0))
        self.assertAlmostEqual(below, above, places=9)

    def test_stacking_vectors(self) -> None:
        for v in self.vectors["stacking_vectors"]:
            mults = [self.muts[k]["multiplier"] for k in v["mutations"]]
            got = calc_income.calc_stacked_mutations(mults, v["mode"])
            self.assertAlmostEqual(got, v["expected"], places=6)

    def test_fuse_inverse_weight_vectors(self) -> None:
        for v in self.vectors["fuse_inverse_weight_vectors"]:
            min_factor = (v["sacrificed"] - v["freed_two_slots"]) / v["output_base"]
            kg_pct = round(inverse_weight_ratio(min_factor) * 100)
            self.assertEqual(f"{min_factor:.2f}", v["expected_min_factor_2dp"])
            self.assertEqual(kg_pct, v["expected_base_kg_pct"])

    def test_speed_raid_vectors(self) -> None:
        for v in self.vectors["speed_raid_vectors"]:
            cur_loop = v["travel_sec"] + v["fixed_sec"]
            new_loop = v["travel_sec"] * (v["cur_speed"] / v["new_speed"]) + v["fixed_sec"]
            extra_hr = (3600.0 / new_loop) * (v["new_succ"] / 100.0) - (3600.0 / cur_loop) * (v["cur_succ"] / 100.0)
            gain_sec = (v["egg_val"] * (v["new_succ"] / 100.0)) / new_loop - (v["egg_val"] * (v["cur_succ"] / 100.0)) / cur_loop
            self.assertAlmostEqual(new_loop, v["expected_new_loop_sec"], places=6)
            self.assertEqual(f"{extra_hr:.1f}", v["expected_extra_raids_hr_1dp"])
            self.assertEqual(f"{gain_sec:.2f}", v["expected_gain_sec_2dp"])


if __name__ == "__main__":
    unittest.main()
