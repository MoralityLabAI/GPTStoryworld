import json
import pathlib
import sys
import tempfile
import unittest

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parents[1] / "scripts"
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SCRIPTS_DIR))

import audit_gemini_skills as ags
import preflight_first_pass as pfp


def _minimal_valid_world() -> dict:
    return {
        "IFID": "11111111-2222-3333-4444-555555555555",
        "storyworld_title": "Test Harbor",
        "storyworld_author": "Test",
        "about_text": {"pointer_type": "String Constant", "script_element_type": "Pointer", "value": "A minimal harbor test."},
        "sweepweave_version": "0.1.9",
        "css_theme": "dark",
        "debug_mode": False,
        "display_mode": "default",
        "creation_time": 1700000000.0,
        "modified_time": 1700000000.0,
        "authored_properties": [
            {"id": "Trust", "property_name": "Trust", "property_type": "bounded number", "depth": 0, "default_value": 0.0}
        ],
        "characters": [
            {"id": "char_a", "name": "Amina", "bnumber_properties": {"Trust": 0.0}}
        ],
        "spools": [
            {
                "id": "spool_main",
                "spool_name": "Main",
                "creation_index": 0,
                "creation_time": 1700000000.0,
                "modified_time": 1700000000.0,
                "starts_active": True,
                "encounters": ["page_start", "page_end"],
            }
        ],
        "encounters": [
            {
                "id": "page_start",
                "title": "Harbor Dawn",
                "creation_index": 0,
                "creation_time": 1700000000.0,
                "modified_time": 1700000000.0,
                "graph_position_x": 0,
                "graph_position_y": 0,
                "earliest_turn": 0,
                "latest_turn": 0,
                "connected_spools": ["spool_main"],
                "acceptability_script": True,
                "desirability_script": {"pointer_type": "Bounded Number Constant", "script_element_type": "Pointer", "value": 0.5},
                "text_script": {"pointer_type": "String Constant", "script_element_type": "Pointer", "value": "Fog lifts over the pier."},
                "options": [
                    {
                        "id": "opt_0",
                        "graph_offset_x": 0,
                        "graph_offset_y": 0,
                        "visibility_script": True,
                        "performability_script": True,
                        "text_script": {"pointer_type": "String Constant", "script_element_type": "Pointer", "value": "Signal the ferry."},
                        "reactions": [
                            {
                                "id": "rxn_0",
                                "graph_offset_x": 0,
                                "graph_offset_y": 0,
                                "consequence_id": "page_end",
                                "desirability_script": {"pointer_type": "Bounded Number Constant", "script_element_type": "Pointer", "value": 0.5},
                                "text_script": {"pointer_type": "String Constant", "script_element_type": "Pointer", "value": "The lantern answers across the bay."},
                                "after_effects": [],
                            }
                        ],
                    }
                ],
            },
            {
                "id": "page_end",
                "title": "Safe Harbor",
                "creation_index": 1,
                "creation_time": 1700000000.0,
                "modified_time": 1700000000.0,
                "graph_position_x": 100,
                "graph_position_y": 0,
                "earliest_turn": 0,
                "latest_turn": 0,
                "connected_spools": ["spool_main"],
                "acceptability_script": True,
                "desirability_script": {"pointer_type": "Bounded Number Constant", "script_element_type": "Pointer", "value": -0.25},
                "text_script": {"pointer_type": "String Constant", "script_element_type": "Pointer", "value": "The ferry docks safely."},
                "options": [],
            },
        ],
    }


class TestGeminiSkills(unittest.TestCase):
    def test_audit_passes_cleanly(self):
        res = ags.audit()
        self.assertTrue(res["ok"], f"Gemini skills audit failed: {res['errors']}")
        self.assertEqual(res["skill_count"], 6)

    def test_preflight_passes_repaired_flagship_worlds(self):
        for rel in (
            "storyworlds/ottoman_qadi.json",
            "storyworlds/first_and_last_men_complete.json",
            "storyworlds/gaza_doctor.json",
            "InkyWorlds/camelots-reckoning/storyworld.json",
            "storyworlds/stagecraft/storyworld.json",
        ):
            res = pfp.preflight(ROOT / rel, runs=25)
            self.assertTrue(res["ok"], f"{rel} failed preflight: {res['errors']}")
            self.assertEqual(res["rehearsal"]["dead_ends"], 0)
            self.assertEqual(res["rehearsal"]["timeouts"], 0)

    def test_preflight_catches_first_pass_defect_classes(self):
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "world.json"

            # 1. Clean world passes with zero errors and zero warnings
            w = _minimal_valid_world()
            p.write_text(json.dumps(w), encoding="utf-8")
            clean = pfp.preflight(p, runs=10)
            self.assertTrue(clean["ok"], clean["errors"])
            self.assertEqual(clean["warnings"], [])

            # 2. Defective world triggers every first-pass guard
            bad = _minimal_valid_world()
            del bad["modified_time"]
            bad["storyworld_title"] = ""
            bad["spools"][0]["starts_active"] = False
            bad["spools"][0]["encounters"].append("page_dangling")
            bad["encounters"][0]["text_script"] = None
            bad["encounters"][0]["options"][0]["visibility_script"] = {
                "operator_type": "Arithmetic Comparator",
                "operator_subtype": "Greater Than",
                "script_element_type": "Operator",
                "operands": [
                    {"pointer_type": "Bounded Number Pointer", "script_element_type": "Pointer", "character": "char_a", "keyring": ["Trust"], "coefficient": 1.0},
                    {"pointer_type": "Bounded Number Constant", "script_element_type": "Pointer", "value": 0.9},
                ],
            }
            bad["encounters"][0]["options"][0]["reactions"][0]["consequence_id"] = ""
            bad["encounters"][0]["options"][0]["reactions"][0]["text_script"]["value"] = "SÃ¼leyman Option 1 reaction 1 leans toward signal."
            p.write_text(json.dumps(bad, ensure_ascii=False), encoding="utf-8")

            res = pfp.preflight(p, runs=10)
            self.assertFalse(res["ok"])
            joined_errs = "\n".join(res["errors"])
            joined_warns = "\n".join(res["warnings"])
            self.assertIn("missing storyworld_title", joined_errs)
            self.assertIn("missing modified_time", joined_errs)
            self.assertIn("missing text_script", joined_errs)
            self.assertIn("starts_active=true", joined_errs)
            self.assertIn("dangling encounter IDs", joined_errs)
            self.assertIn("empty/invalid consequence_id", joined_errs)
            self.assertIn("mojibake", joined_errs)
            self.assertIn("rehearsal failed playability", joined_errs)
            self.assertIn("softlock risk", joined_warns)
            self.assertIn("template/placeholder prose", joined_warns)


if __name__ == "__main__":
    unittest.main()
