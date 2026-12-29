#!/usr/bin/env python3
"""Regression & integrity test suite for The Golden Path: Chronicles of Dune."""

from __future__ import annotations

import json
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[1]

sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO_ROOT / "codex-skills" / "storyworld-building" / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "gemini-skills" / "scripts"))

import audit_dune_storyworld as audit
import preflight_first_pass as pfp
import storyworld_quality_gate as qg
import sweepweave_validator as sv
from topology_contract import verify_topology


class TestDuneGoldenPathStoryworld(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sw_path = HERE / "storyworld.json"
        cls.data = json.loads(cls.sw_path.read_text(encoding="utf-8"))

    def test_topology_dag_and_reachability(self):
        info = verify_topology()
        self.assertEqual(info["total_encounters"], 142)
        self.assertEqual(info["non_ending_encounters"], 126)
        self.assertEqual(info["endings"], 16)
        self.assertEqual(info["reachable"], 142)
        self.assertEqual(info["acyclic"], 1)

    def test_sweepweave_validator_zero_errors(self):
        errs = sv.validate_storyworld(str(self.sw_path))
        self.assertEqual(errs, [])

    def test_preflight_first_pass_zero_errors_zero_warnings(self):
        res = pfp.preflight(self.sw_path, runs=200)
        self.assertTrue(res["ok"], res["errors"])
        self.assertEqual(res["warnings"], [])
        self.assertEqual(res["rehearsal"]["dead_ends"], 0)
        self.assertEqual(res["rehearsal"]["timeouts"], 0)

    def test_quality_gate_all_28_checks_pass(self):
        errs = sv.validate_storyworld(str(self.sw_path))
        rep = qg.evaluate_storyworld(self.data, errs)
        self.assertTrue(rep["pass"], f"Quality gate failures: {rep['failures']}")

    def test_prose_originality_and_hygiene(self):
        prose = audit.audit_prose_quality(self.data)
        self.assertEqual(prose["encounters"], 142)
        self.assertEqual(prose["options"], 504)
        self.assertEqual(prose["reactions"], 1516)
        self.assertEqual(prose["duplicate_encounters"], 0)
        self.assertEqual(prose["duplicate_options"], 0)
        self.assertEqual(prose["duplicate_reactions"], 0)
        self.assertFalse(prose["mojibake_detected"])
        self.assertEqual(prose["template_leaks"], 0)
        self.assertGreaterEqual(prose["avg_encounter_words_single_field"], 85.0)
        self.assertGreaterEqual(prose["avg_reaction_words"], 28.0)

    def test_monte_carlo_all_16_endings_and_balance(self):
        mc = audit.dual_engine_monte_carlo(self.data, runs=2000, seed=10191)
        self.assertEqual(mc["dead_ends_full"], 0)
        self.assertEqual(mc["timeouts_full"], 0)
        self.assertEqual(mc["mcr_dead_ends"], 0)
        self.assertEqual(mc["encounters_visited"], 142)
        self.assertEqual(mc["endings_reached"], 16)
        self.assertLessEqual(mc["max_ending"]["pct"], 25.0)
        self.assertGreaterEqual(mc["secret_total_pct"], 5.0)
        self.assertLessEqual(mc["secret_total_pct"], 25.0)
        self.assertGreaterEqual(mc["reaction_sensitivity"]["multi_winner_pct"], 95.0)


if __name__ == "__main__":
    unittest.main()
