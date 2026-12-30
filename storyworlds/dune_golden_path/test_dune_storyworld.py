#!/usr/bin/env python3
"""Regression & integrity test suite for The Golden Path: Dune Quartet (4 x 300 = 1,200 Encounters)
plus the compact 142-encounter Tetralogy Preview."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[1]

sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO_ROOT / "codex-skills" / "storyworld-building" / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "gemini-skills" / "scripts"))

import audit_dune_storyworld as legacy_audit
import preflight_first_pass as pfp
import storyworld_quality_gate as qg
import sweepweave_validator as sv
from quartet import audit_quartet as qaudit
from quartet.quartet_bible import BOOK_META
from quartet.quartet_topology import verify_book_topology
from topology_contract import verify_topology


class TestDuneQuartet1200(unittest.TestCase):
    """Full 4 x 300 = 1,200-encounter Dune Quartet regression suite."""

    @classmethod
    def setUpClass(cls):
        cls.books_dir = HERE / "books"
        cls.book_paths = {
            b: cls.books_dir / f"{BOOK_META[b]['key']}.json" for b in (1, 2, 3, 4)
        }
        cls.book_data = {
            b: json.loads(p.read_text(encoding="utf-8")) for b, p in cls.book_paths.items()
        }

    def test_quartet_topology_all_four_books_acyclic_318(self):
        for b in (1, 2, 3, 4):
            info = verify_book_topology(b)
            self.assertEqual(info["total"], 318, f"Book {b} encounter count")
            self.assertEqual(info["story"], 300, f"Book {b} story count")
            self.assertEqual(info["endings"], 18, f"Book {b} endings")
            self.assertEqual(info["reachable"], 318, f"Book {b} reachability")
            self.assertEqual(info["acyclic"], 1, f"Book {b} DAG acyclicity")

    def test_quartet_sweepweave_validator_and_quality_gate_28(self):
        seg_script = REPO_ROOT / "codex-skills" / "storyworld-building" / "scripts" / "secret_endings_gates.py"
        for b, path in self.book_paths.items():
            errs = sv.validate_storyworld(str(path))
            self.assertEqual(errs, [], f"Book {b} validator errors: {errs[:3]}")
            rep = qg.evaluate_storyworld(self.book_data[b], errs)
            self.assertTrue(rep["pass"], f"Book {b} quality gate failures: {rep['failures']}")
            seg = subprocess.run([sys.executable, str(seg_script), str(path)], capture_output=True, text=True, check=False)
            self.assertEqual(seg.returncode, 0, f"Book {b} secret_endings_gates failed: {seg.stdout} {seg.stderr}")
            self.assertIn("score=1.000", seg.stdout, f"Book {b} gate score below 1.000: {seg.stdout}")

    def test_quartet_preflight_zero_warnings_and_swmd_artifacts(self):
        for b, path in self.book_paths.items():
            res = pfp.preflight(path, runs=120)
            self.assertTrue(res["ok"], f"Book {b} preflight errors: {res['errors']}")
            self.assertEqual(res["warnings"], [], f"Book {b} preflight warnings: {res['warnings']}")
            self.assertEqual(res["rehearsal"]["dead_ends"], 0)
            self.assertEqual(res["rehearsal"]["timeouts"], 0)
            swmd = path.with_suffix(".swmd.md")
            swmd_min = path.with_suffix(".swmd.min.md")
            self.assertTrue(swmd.exists() and swmd.stat().st_size > 1_000_000, f"Missing SWMD-0 for Book {b}")
            self.assertTrue(swmd_min.exists() and swmd_min.stat().st_size > 1_000_000, f"Missing SWMD-0-MIN for Book {b}")

    def test_quartet_prose_originality_and_power_gates(self):
        total_enc = 0
        total_gated = 0
        for b, data in self.book_data.items():
            prose = qaudit.audit_prose(data)
            total_enc += prose["encounters"]
            total_gated += sum(prose["power_gated_badges"].values())
            self.assertEqual(prose["encounters"], 318)
            self.assertEqual(prose["dup_encounters"], 0, f"Book {b} duplicate encounters")
            self.assertEqual(prose["dup_reactions"], 0, f"Book {b} duplicate reactions")
            self.assertFalse(prose["mojibake"], f"Book {b} mojibake detected")
            self.assertEqual(prose["template_leaks"], 0, f"Book {b} template leaks")
            self.assertGreaterEqual(prose["avg_enc_words"], 70.0)
            self.assertGreaterEqual(prose["avg_rxn_words"], 25.0)
            for badge in ("[VOICE]", "[WEIRDING]", "[MENTAT]", "[PRESCIENCE]", "[OTHER MEMORY]", "[SANDRIDER]"):
                self.assertGreaterEqual(prose["power_gated_badges"].get(badge, 0), 20, f"Book {b} missing {badge} gates")
        self.assertEqual(total_enc, 1272)
        self.assertGreaterEqual(total_gated, 960)

    def test_quartet_monte_carlo_reachability_and_balance(self):
        for b, data in self.book_data.items():
            mc = qaudit.simulate_world(data, start_id=f"b{b}_a01_e01", runs=2000, seed=10191)
            self.assertEqual(mc["dead_ends"], 0, f"Book {b} dead ends")
            self.assertEqual(mc["timeouts"], 0, f"Book {b} timeouts")
            self.assertEqual(mc["encounters_visited"], 318, f"Book {b} unreached: {mc['unreached_encounters']}")
            self.assertEqual(mc["endings_reached"], 18, f"Book {b} unreached endings: {mc['unreached_endings']}")
            self.assertLessEqual(mc["max_ending"]["pct"], 15.0, f"Book {b} dominant ending: {mc['max_ending']}")
            self.assertGreaterEqual(mc["secret_total_pct"], 5.0, f"Book {b} secret band too low")
            self.assertLessEqual(mc["secret_total_pct"], 20.0, f"Book {b} secret band too high")
            self.assertGreaterEqual(mc["alt_governance_total_pct"], 20.0, f"Book {b} AI-legislation branch share too low")
            self.assertLessEqual(mc["alt_governance_total_pct"], 45.0, f"Book {b} AI-legislation branch share too high")
            self.assertGreaterEqual(mc["shannon_entropy_bits"], 3.85, f"Book {b} entropy too low")
            self.assertGreaterEqual(mc["reaction_sensitivity"]["multi_winner_pct"], 82.0, f"Book {b} low flip rate")

    def test_scene_atlas_100pct_coverage_and_unique_seeds(self):
        atlas_path = HERE / "scene_atlas.json"
        self.assertTrue(atlas_path.exists(), "scene_atlas.json missing")
        atlas = json.loads(atlas_path.read_text(encoding="utf-8"))
        scenes = atlas.get("scenes", {})
        self.assertGreaterEqual(len(scenes), 1272)
        seeds = [v["seed"] for v in scenes.values()]
        self.assertEqual(len(seeds), len(set(seeds)), "Duplicate visual seeds in scene_atlas.json")
        biomes = {v["biome"] for v in scenes.values()}
        props = {v["prop"] for v in scenes.values()}
        self.assertGreaterEqual(len(biomes), 22)
        self.assertGreaterEqual(len(props), 22)
        for b, data in self.book_data.items():
            missing = [e["id"] for e in data["encounters"] if e["id"] not in scenes]
            self.assertEqual(missing, [], f"Book {b} encounters missing from scene_atlas.json: {missing[:5]}")
        # Spot-check iconic Book I, Book IV & AI-Legislation Charter scenes
        self.assertEqual(scenes["b1_a01_e01"]["biome"], "caladan_storm")
        self.assertEqual(scenes["b1_a01_e02"]["prop"], "gom_jabbar_box")
        self.assertEqual(scenes["b4_a01_e01"]["biome"], "sareer_citadel")
        self.assertEqual(scenes["b4_a01_e01"]["protag"], "leto_god_emperor")
        self.assertEqual(scenes["b4_a13_e12"]["biome"], "landsraad_charter_chamber")
        self.assertIn("page_alt_b4_ixian_human_coevolution", scenes)


class TestDuneCompactPreview142(unittest.TestCase):
    """Legacy 142-encounter single-file Tetralogy Preview regression checks."""

    @classmethod
    def setUpClass(cls):
        cls.sw_path = HERE / "storyworld.json"
        cls.data = json.loads(cls.sw_path.read_text(encoding="utf-8"))

    def test_compact_preview_integrity(self):
        info = verify_topology()
        self.assertEqual(info["total_encounters"], 142)
        self.assertEqual(info["reachable"], 142)
        self.assertEqual(info["acyclic"], 1)
        errs = sv.validate_storyworld(str(self.sw_path))
        self.assertEqual(errs, [])
        rep = qg.evaluate_storyworld(self.data, errs)
        self.assertTrue(rep["pass"], rep["failures"])
        prose = legacy_audit.audit_prose_quality(self.data)
        self.assertEqual(prose["duplicate_encounters"], 0)
        self.assertEqual(prose["duplicate_reactions"], 0)


if __name__ == "__main__":
    unittest.main()
