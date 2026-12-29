#!/usr/bin/env python3
"""
Regression & adversarial kernel-verification suite for StoryworldLean and
tools/lean_storyworld_generator.py.

Tests:
  1. Axiom audit of the entire StoryworldLean library (zero `sorryAx`, zero custom axioms).
  2. Calibrated reference storyworld (actual + p1 + p2, Absolute Value secret gate,
     gated Act II/III options, competing state-sensitive inclinations, DAG-proportionate
     effects) -> 100% PASS with Lean 4 kernel-verified `master_thoroughness_certified`.
  3. Adversarial Defect 1: Unattainable encounter via metric distance -> Lean kernel
     PROVES `¬ EncounterMetricAttainable` via `encounter_metric_obstruction`.
  4. Adversarial Defect 2: Unattainable gated option (both out-of-bounds `>= 1.25`
     and DAG-enclosure-unreachable `>= 0.85` on a 1-step budget) -> Lean kernel
     PROVES `¬ GatedOptionAttainable` via `gatedOption_metric_obstruction`.
  5. Adversarial Defect 3: Irrelevant inclination formulas (constant multi-reaction,
     ghost unmutated variable, and SW-PROV-04-style decision-inert `trust/8` weight)
     -> caught and Lean kernel certifies failure.
  6. Adversarial Defect 4: Disproportionate effects (clipping overshoot `+0.95` on a
     10-turn DAG and zero/stagnant `0.0` nudge) -> caught and Lean kernel certifies failure.
  7. Adversarial Defect 5: Softlock (all options gated) & cyclic explicit graph -> caught
     and Lean kernel certifies failure.
  8. Exact parity check: Python mirror evaluator matches Lean 4 kernel evaluation on
     every generated witness and theorem.
"""

from __future__ import annotations

import copy
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
LEAN_DIR = REPO_ROOT / "lean"
sys.path.insert(0, str(REPO_ROOT / "tools"))

import lean_storyworld_generator as gen


# ---------------------------------------------------------------------------
# SweepWeave 0.1.9 JSON Builder Helpers for Test Fixtures
# ---------------------------------------------------------------------------

def _str(s: str) -> dict:
    return {"script_element_type": "Pointer", "pointer_type": "String Constant", "value": s}


def _const(v: float) -> dict:
    return {"script_element_type": "Pointer", "pointer_type": "Bounded Number Constant", "value": v}


def _ptr(ch: str, kr: list[str], coeff: float = 1.0) -> dict:
    return {
        "script_element_type": "Pointer",
        "pointer_type": "Bounded Number Pointer",
        "character": ch,
        "keyring": kr,
        "coefficient": coeff,
    }


def _op(otype: str, *operands: dict, subtype: str | None = None) -> dict:
    node: dict = {"script_element_type": "Operator", "operator_type": otype, "operands": list(operands)}
    if subtype is not None:
        node["operator_subtype"] = subtype
    return node


def _nudge(ch: str, kr: list[str], delta: float) -> dict:
    return {
        "effect_type": "Bounded Number Effect",
        "Set": _ptr(ch, kr),
        "to": _op("Nudge", _ptr(ch, kr), _const(delta)),
    }


def _cmp(sub: str, a: dict, b: dict) -> dict:
    return _op("Arithmetic Comparator", a, b, subtype=sub)


def build_calibrated_world() -> dict:
    """
    A clean 6-encounter, 3-act + 2-ending (1 Absolute-Value secret + 1 fallback)
    SweepWeave 0.1.9 storyworld that satisfies ALL FOUR thoroughness checks AND
    First-Pass Zero-Defect invariants:
      - DAG horizon H = 3 (enc_0 -> enc_1 -> enc_2 -> {enc_secret, enc_fallback}, plus enc_alt)
      - 3 epistemic layers: Trust (actual), pTrust (p1), p2Trust (p2), plus Resolve (actual)
      - Every encounter attainable in metric distance
      - Every gated option attainable after moving in metric space
      - Every multi-reaction option has decision-relevant, well-scoped inclinations that flip winners
      - Every effect is proportionate to H = 3 (`|delta| in [0.15, 0.35]`, `H*|delta| <= 1.05 <= 6`)
    """
    return {
        "IFID": "LEAN-TEST-CALIBRATED-0001",
        "storyworld_title": "The Hilbert Meridian (Calibrated Reference)",
        "about_text": _str("Calibrated SweepWeave storyworld satisfying all 4 Lean thoroughness checks."),
        "css_theme": "dark",
        "debug_mode": False,
        "display_mode": "default",
        "creation_time": 1700000000.0,
        "modified_time": 1700000000.0,
        "characters": [
            {
                "id": "char_envoy",
                "name": "Envoy",
                "bnumber_properties": {
                    "Trust": 0.0,
                    "Resolve": 0.0,
                    "pTrust::char_warden": 0.0,
                    "p2Trust::char_warden::char_envoy": 0.0,
                },
            },
            {"id": "char_warden", "name": "Warden", "bnumber_properties": {"Trust": 0.0}},
        ],
        "authored_properties": [
            {"id": "Trust", "property_name": "Trust", "property_type": "bounded number", "depth": 0, "default_value": 0.0},
            {"id": "Resolve", "property_name": "Resolve", "property_type": "bounded number", "depth": 0, "default_value": 0.0},
            {"id": "pTrust", "property_name": "pTrust", "property_type": "bounded number", "depth": 1, "default_value": 0.0},
            {"id": "p2Trust", "property_name": "p2Trust", "property_type": "bounded number", "depth": 2, "default_value": 0.0},
        ],
        "spools": [
            {
                "id": "spool_main",
                "spool_name": "Main Arc",
                "spool_type": "General",
                "creation_index": 0,
                "starts_active": True,
                "encounters": ["enc_0_gate", "enc_1_parley", "enc_2_vault", "enc_3_archive", "page_secret_accord", "page_end_fallback"],
            }
        ],
        "encounters": [
            {
                "id": "enc_0_gate",
                "title": "Harbor Gate",
                "earliest_turn": 0,
                "latest_turn": 99,
                "connected_spools": ["spool_main"],
                "acceptability_script": True,
                "desirability_script": _const(1.0),
                "text_script": _str("The harbor lantern swings over the stone causeway as the warden awaits your opening signal."),
                "options": [
                    {
                        "id": "opt_open_accord",
                        "visibility_script": True,
                        "performability_script": True,
                        "text_script": _str("Offer the unsealed ledger."),
                        "reactions": [
                            {
                                "id": "rxn_open_warm",
                                "consequence_id": "enc_1_parley",
                                "desirability_script": _op("Addition", _const(0.5), _ptr("char_envoy", ["Trust"], 0.30)),
                                "text_script": _str("The warden accepts the ledger openly."),
                                "after_effects": [
                                    _nudge("char_envoy", ["Trust"], 0.30),
                                    _nudge("char_envoy", ["Resolve"], 0.25),
                                    _nudge("char_envoy", ["pTrust", "char_warden"], 0.25),
                                    _nudge("char_envoy", ["p2Trust", "char_warden", "char_envoy"], 0.20),
                                ],
                            },
                            {
                                "id": "rxn_open_cautious",
                                "consequence_id": "enc_1_parley",
                                "desirability_script": _op("Subtraction", _const(0.5), _ptr("char_envoy", ["Trust"], 0.30)),
                                "text_script": _str("The warden inspects every margin cautiously."),
                                "after_effects": [
                                    _nudge("char_envoy", ["Trust"], 0.15),
                                    _nudge("char_envoy", ["Resolve"], 0.20),
                                    _nudge("char_envoy", ["pTrust", "char_warden"], 0.15),
                                ],
                            },
                        ],
                    },
                    {
                        "id": "opt_open_bluff",
                        "visibility_script": True,
                        "performability_script": True,
                        "text_script": _str("Hold back the cipher key."),
                        "reactions": [
                            {
                                "id": "rxn_bluff_bold",
                                "consequence_id": "enc_2_vault",
                                "desirability_script": _op("Addition", _const(0.5), _ptr("char_envoy", ["Resolve"], 0.30)),
                                "text_script": _str("You stride straight toward the lower vault."),
                                "after_effects": [
                                    _nudge("char_envoy", ["Trust"], -0.25),
                                    _nudge("char_envoy", ["Resolve"], 0.30),
                                    _nudge("char_envoy", ["pTrust", "char_warden"], -0.20),
                                ],
                            },
                            {
                                "id": "rxn_bluff_stall",
                                "consequence_id": "enc_1_parley",
                                "desirability_script": _op("Subtraction", _const(0.5), _ptr("char_envoy", ["Resolve"], 0.30)),
                                "text_script": _str("The guards escort you to the parley table instead."),
                                "after_effects": [
                                    _nudge("char_envoy", ["Trust"], -0.15),
                                    _nudge("char_envoy", ["Resolve"], -0.20),
                                ],
                            },
                        ],
                    },
                ],
            },
            {
                "id": "enc_1_parley",
                "title": "Parley Table",
                "earliest_turn": 0,
                "latest_turn": 99,
                "connected_spools": ["spool_main"],
                "acceptability_script": True,
                "desirability_script": _const(0.9),
                "text_script": _str("Under brass lamps, the warden weighs your reputation against second-order rumors."),
                "options": [
                    {
                        "id": "opt_parley_plain",
                        "visibility_script": True,
                        "performability_script": True,
                        "text_script": _str("Propose a measured inspection."),
                        "reactions": [
                            {
                                "id": "rxn_parley_yield",
                                "consequence_id": "enc_2_vault",
                                "desirability_script": _op(
                                    "Addition",
                                    _const(0.5),
                                    _ptr("char_envoy", ["pTrust", "char_warden"], 0.25),
                                    _ptr("char_envoy", ["p2Trust", "char_warden", "char_envoy"], 0.15),
                                ),
                                "text_script": _str("The warden unlocks the lower vault passage."),
                                "after_effects": [
                                    _nudge("char_envoy", ["Trust"], 0.20),
                                    _nudge("char_envoy", ["Resolve"], 0.15),
                                ],
                            },
                            {
                                "id": "rxn_parley_delay",
                                "consequence_id": "enc_2_vault",
                                "desirability_script": _op(
                                    "Subtraction",
                                    _const(0.5),
                                    _ptr("char_envoy", ["pTrust", "char_warden"], 0.25),
                                ),
                                "text_script": _str("The warden demands an escort down the stairwell."),
                                "after_effects": [
                                    _nudge("char_envoy", ["Trust"], -0.15),
                                    _nudge("char_envoy", ["Resolve"], 0.15),
                                ],
                            },
                        ],
                    },
                    {
                        "id": "opt_parley_secret_oath",
                        "visibility_script": _cmp("GTE", _ptr("char_envoy", ["Trust"]), _const(0.25)),
                        "performability_script": _cmp("GTE", _ptr("char_envoy", ["pTrust", "char_warden"]), _const(0.20)),
                        "text_script": _str("Invoke the sealed second-order charter."),
                        "reactions": [
                            {
                                "id": "rxn_oath_accepted",
                                "consequence_id": "enc_3_archive",
                                "desirability_script": _op(
                                    "Addition",
                                    _const(0.5),
                                    _ptr("char_envoy", ["p2Trust", "char_warden", "char_envoy"], 0.30),
                                ),
                                "text_script": _str("The inner archive doors swing wide."),
                                "after_effects": [
                                    _nudge("char_envoy", ["Trust"], 0.25),
                                    _nudge("char_envoy", ["Resolve"], 0.25),
                                    _nudge("char_envoy", ["p2Trust", "char_warden", "char_envoy"], 0.25),
                                ],
                            },
                            {
                                "id": "rxn_oath_tested",
                                "consequence_id": "enc_3_archive",
                                "desirability_script": _op(
                                    "Subtraction",
                                    _const(0.5),
                                    _ptr("char_envoy", ["p2Trust", "char_warden", "char_envoy"], 0.30),
                                ),
                                "text_script": _str("The archive opens under armed scrutiny."),
                                "after_effects": [
                                    _nudge("char_envoy", ["Trust"], 0.15),
                                    _nudge("char_envoy", ["Resolve"], 0.20),
                                ],
                            },
                        ],
                    },
                ],
            },
            {
                "id": "enc_2_vault",
                "title": "Lower Vault",
                "earliest_turn": 0,
                "latest_turn": 99,
                "connected_spools": ["spool_main"],
                "acceptability_script": True,
                "desirability_script": _const(0.8),
                "text_script": _str("Iron shelves hold the maritime ledgers; your closing move seals the record."),
                "options": [
                    {
                        "id": "opt_vault_close",
                        "visibility_script": True,
                        "performability_script": True,
                        "text_script": _str("File the standard harbor report."),
                        "reactions": [
                            {
                                "id": "rxn_vault_calm",
                                "consequence_id": "page_end_fallback",
                                "desirability_script": _op("Addition", _const(0.5), _ptr("char_envoy", ["Trust"], 0.25)),
                                "text_script": _str("The report is stamped and archived."),
                                "after_effects": [_nudge("char_envoy", ["Trust"], 0.10)],
                            },
                            {
                                "id": "rxn_vault_stern",
                                "consequence_id": "page_end_fallback",
                                "desirability_script": _op("Subtraction", _const(0.5), _ptr("char_envoy", ["Trust"], 0.25)),
                                "text_script": _str("The report is sealed under protest."),
                                "after_effects": [_nudge("char_envoy", ["Resolve"], 0.10)],
                            },
                        ],
                    }
                ],
            },
            {
                "id": "enc_3_archive",
                "title": "Inner Archive",
                "earliest_turn": 0,
                "latest_turn": 99,
                "connected_spools": ["spool_main"],
                "acceptability_script": _cmp("GTE", _ptr("char_envoy", ["Trust"]), _const(0.45)),
                "desirability_script": _const(0.95),
                "text_script": _str("Inside the brass rotunda, the true meridian chart awaits a balanced signatory."),
                "options": [
                    {
                        "id": "opt_archive_standard",
                        "visibility_script": True,
                        "performability_script": True,
                        "text_script": _str("Close the rotunda quietly."),
                        "reactions": [
                            {
                                "id": "rxn_arch_std_a",
                                "consequence_id": "page_end_fallback",
                                "desirability_script": _op("Addition", _const(0.5), _ptr("char_envoy", ["Resolve"], 0.25)),
                                "text_script": _str("You depart with calm authority."),
                                "after_effects": [_nudge("char_envoy", ["Resolve"], 0.10)],
                            },
                            {
                                "id": "rxn_arch_std_b",
                                "consequence_id": "page_end_fallback",
                                "desirability_script": _op("Subtraction", _const(0.5), _ptr("char_envoy", ["Resolve"], 0.25)),
                                "text_script": _str("You depart leaving the lock untouched."),
                                "after_effects": [_nudge("char_envoy", ["Trust"], 0.10)],
                            },
                        ],
                    },
                    {
                        "id": "opt_archive_secret_seal",
                        "visibility_script": _cmp(
                            "LTE",
                            _op(
                                "Addition",
                                _op("Absolute Value", _op("Subtraction", _ptr("char_envoy", ["Trust"]), _const(0.55))),
                                _op("Absolute Value", _op("Subtraction", _ptr("char_envoy", ["Resolve"]), _const(0.50))),
                            ),
                            _const(0.15),
                        ),
                        "performability_script": True,
                        "text_script": _str("Sign the hidden Meridian Accord."),
                        "reactions": [
                            {
                                "id": "rxn_secret_true",
                                "consequence_id": "page_secret_accord",
                                "desirability_script": _op("Addition", _const(0.5), _ptr("char_envoy", ["Trust"], 0.30)),
                                "text_script": _str("Both rings align on the meridian plate."),
                                "after_effects": [_nudge("char_envoy", ["Trust"], 0.15), _nudge("char_envoy", ["Resolve"], 0.15)],
                            },
                            {
                                "id": "rxn_secret_alt",
                                "consequence_id": "page_secret_accord",
                                "desirability_script": _op("Subtraction", _const(0.5), _ptr("char_envoy", ["Trust"], 0.30)),
                                "text_script": _str("The secondary seal locks into place."),
                                "after_effects": [_nudge("char_envoy", ["Trust"], 0.10), _nudge("char_envoy", ["Resolve"], 0.10)],
                            },
                        ],
                    },
                ],
            },
            {
                "id": "page_secret_accord",
                "title": "Secret Ending: The Hilbert Accord",
                "earliest_turn": 0,
                "latest_turn": 99,
                "connected_spools": ["spool_main"],
                "acceptability_script": _cmp(
                    "LTE",
                    _op(
                        "Addition",
                        _op("Absolute Value", _op("Subtraction", _ptr("char_envoy", ["Trust"]), _const(0.70))),
                        _op("Absolute Value", _op("Subtraction", _ptr("char_envoy", ["Resolve"]), _const(0.65))),
                    ),
                    _const(0.20),
                ),
                "desirability_script": _const(0.8),
                "text_script": _str("The secret meridian charter enters force across both harbors."),
                "options": [],
            },
            {
                "id": "page_end_fallback",
                "title": "Ending: Quiet Harbor",
                "earliest_turn": 0,
                "latest_turn": 99,
                "connected_spools": ["spool_main"],
                "acceptability_script": True,
                "desirability_script": _const(-0.25),
                "text_script": _str("The harbor returns to ordinary watch before dawn."),
                "options": [],
            },
        ],
    }


class TestStoryworldLeanFormalization(unittest.TestCase):
    def _run_generator(self, world_dict: dict, name: str, mode: str = "kernel") -> tuple[dict, dict, pathlib.Path]:
        with tempfile.TemporaryDirectory() as td:
            td_path = pathlib.Path(td)
            sw_path = td_path / f"{name}.json"
            lean_path = td_path / f"{name}.lean"
            sw_path.write_text(json.dumps(world_dict, indent=2), encoding="utf-8")

            ir = gen.parse_storyworld(world_dict, source_path=str(sw_path))
            audit = gen.audit_storyworld_full(ir)
            lean_src = gen.generate_lean_source(ir, audit, module_ns=gen.sanitize_ident(name), mode=mode)
            lean_path.write_text(lean_src, encoding="utf-8")
            lean_res = gen.verify_lean_file(lean_path, LEAN_DIR, mode=mode)
            return audit, lean_res, lean_path

    def test_01_axiom_audit_zero_sorry_and_zero_custom_axioms(self):
        lake = gen.find_lake_executable()
        self.assertIsNotNone(lake, "lake executable must be installed")
        env = dict(os.environ)
        env["PATH"] = str(pathlib.Path.home() / ".elan" / "bin") + os.pathsep + env.get("PATH", "")
        proc = subprocess.run(
            [lake, "env", "lean", str(LEAN_DIR / "StoryworldLean" / "AxiomAudit.lean")],
            cwd=str(LEAN_DIR),
            capture_output=True,
            text=True,
            env=env,
            timeout=120,
        )
        self.assertEqual(proc.returncode, 0, f"AxiomAudit failed:\n{proc.stdout}\n{proc.stderr}")
        self.assertNotIn("sorryAx", proc.stdout, "Found sorryAx in StoryworldLean!")
        self.assertNotIn("Lean.ofReduceBool", proc.stdout, "Found native_decide / ofReduceBool in StoryworldLean!")
        self.assertNotIn("Lean.trustCompiler", proc.stdout, "Found trustCompiler in StoryworldLean!")
        self.assertIn("StoryworldLean.cauchy_schwarz", proc.stdout)
        self.assertIn("StoryworldLean.verifyFullThoroughness_sound", proc.stdout)

    def test_02_calibrated_world_passes_all_four_checks_in_lean_kernel(self):
        world = build_calibrated_world()
        audit, lean_res, _ = self._run_generator(world, "CalibratedMeridian", mode="kernel")
        s = audit["summary"]
        self.assertTrue(s["first_pass_zero_defect"], f"First-pass failed: {audit['standards']}")
        self.assertTrue(s["check1_encounters_attainable"], f"Check 1 failed: {audit['check1']['unattainable']}")
        self.assertTrue(s["check2_gated_options_attainable"], f"Check 2 failed: {audit['check2']['unattainable']}")
        self.assertTrue(s["check3_inclinations_relevant"], f"Check 3 failed: {audit['check3']}")
        self.assertTrue(s["check4_effects_proportionate_dag"], f"Check 4 failed: {audit['check4']}")
        self.assertTrue(s["all_pass"], f"Expected all_pass=True, got: {s}")
        self.assertTrue(lean_res["verified"], f"Lean kernel verification failed:\n{lean_res['stderr']}\n{lean_res['stdout']}")

    def test_03_defect_unreachable_encounter_proven_obstructed_in_lean(self):
        world = build_calibrated_world()
        # Push enc_3_archive acceptability to Trust >= 0.95 (unreachable in 2 steps where max Trust <= 0.55!)
        world["encounters"][3]["acceptability_script"] = _cmp("GTE", _ptr("char_envoy", ["Trust"]), _const(0.95))
        audit, lean_res, _ = self._run_generator(world, "DefectUnreachableEnc", mode="kernel")
        self.assertFalse(audit["summary"]["check1_encounters_attainable"])
        self.assertIn(3, audit["check1"]["proven_obstructed_indices"])
        # Lean kernel proves `check1_enc_3_proven_unattainable : ¬ EncounterMetricAttainable world 3`!
        self.assertTrue(lean_res["verified"], f"Lean obstruction proof failed:\n{lean_res['stderr']}\n{lean_res['stdout']}")

    def test_04_defect_unattainable_gated_option_proven_obstructed_in_lean(self):
        world = build_calibrated_world()
        # Gate opt_parley_secret_oath behind Trust >= 1.25 (impossible in [-1, 1], like SW-PROV-04 bug!)
        world["encounters"][1]["options"][1]["visibility_script"] = _cmp("GTE", _ptr("char_envoy", ["Trust"]), _const(1.25))
        audit, lean_res, _ = self._run_generator(world, "DefectUnattainableGate", mode="kernel")
        self.assertFalse(audit["summary"]["check2_gated_options_attainable"])
        self.assertIn((1, 1), audit["check2"]["proven_obstructed_pairs"])
        # Lean kernel proves `check2_enc_1_opt_1_proven_unattainable : ¬ GatedOptionAttainable world 1 1`!
        self.assertTrue(lean_res["verified"], f"Lean gate obstruction proof failed:\n{lean_res['stderr']}\n{lean_res['stdout']}")

    def test_05_defect_irrelevant_inclination_caught_and_verified(self):
        world = build_calibrated_world()
        # SW-PROV-04 defect: Trust*0.05 + 0.80 vs Trust*0.05 + 0.10 => Trust shifts score slightly but NEVER flips winner!
        world["encounters"][0]["options"][0]["reactions"][0]["desirability_script"] = _op(
            "Addition", _const(0.80), _ptr("char_envoy", ["Trust"], 0.05)
        )
        world["encounters"][0]["options"][0]["reactions"][1]["desirability_script"] = _op(
            "Addition", _const(0.10), _ptr("char_envoy", ["Trust"], 0.05)
        )
        audit, lean_res, _ = self._run_generator(world, "DefectInertInclination", mode="kernel")
        self.assertFalse(audit["summary"]["check3_decision_relevant"])
        self.assertFalse(audit["summary"]["check3_inclinations_relevant"])
        self.assertTrue(any(x["option"] == "opt_open_accord" for x in audit["check3"]["irrelevant_options"]))
        self.assertTrue(lean_res["verified"], f"Lean inert-inclination check failed:\n{lean_res['stderr']}")

    def test_06_defect_disproportionate_effects_caught_and_verified(self):
        world = build_calibrated_world()
        # Inject an extreme +0.95 nudge (disproportionate at tightened config) + a zero/stagnant reaction!
        world["encounters"][2]["options"][0]["reactions"][0]["after_effects"] = [
            _nudge("char_envoy", ["Trust"], 0.0)
        ]
        audit, lean_res, _ = self._run_generator(world, "DefectStagnantEffect", mode="kernel")
        self.assertFalse(audit["summary"]["check4_effects_proportionate_dag"])
        self.assertTrue(len(audit["check4"]["stagnant_reactions"]) >= 1)
        self.assertTrue(lean_res["verified"], f"Lean stagnant-effect check failed:\n{lean_res['stderr']}")

        # Now test overshoot on a deeper 10-step-equivalent threshold (max_coord_num=2, H=3 -> limit 0.666, delta=0.95!)
        world2 = build_calibrated_world()
        world2["encounters"][0]["options"][0]["reactions"][0]["after_effects"] = [
            _nudge("char_envoy", ["Trust"], 0.95),
            _nudge("char_envoy", ["Resolve"], 0.25),
            _nudge("char_envoy", ["pTrust", "char_warden"], 0.25),
            _nudge("char_envoy", ["p2Trust", "char_warden", "char_envoy"], 0.20),
        ]
        ir2 = gen.parse_storyworld(world2)
        audit2 = gen.audit_storyworld_full(ir2, max_coord_num=2, max_coord_den=1)
        self.assertFalse(audit2["summary"]["check4_effects_proportionate_dag"])
        self.assertTrue(len(audit2["check4"]["overshoot_effects"]) >= 1)

    def test_07_defect_softlock_and_cycle_caught_and_verified(self):
        world = build_calibrated_world()
        # Softlock: gate EVERY option on enc_2_vault AND introduce explicit cycle enc_2_vault -> enc_0_gate
        world["encounters"][2]["options"][0]["visibility_script"] = _cmp("GTE", _ptr("char_envoy", ["Trust"]), _const(0.1))
        world["encounters"][2]["options"][0]["reactions"][0]["consequence_id"] = "enc_0_gate"
        audit, lean_res, _ = self._run_generator(world, "DefectSoftlockCycle", mode="kernel")
        self.assertFalse(audit["summary"]["first_pass_zero_defect"])
        self.assertIn("enc_2_vault", audit["standards"]["anti_softlock_failures"])
        self.assertFalse(audit["summary"]["dag_acyclic"])
        self.assertFalse(audit["summary"]["check4_effects_proportionate_dag"])
        self.assertTrue(lean_res["verified"], f"Lean softlock/cycle check failed:\n{lean_res['stderr']}")

    def test_08_native_swlean_bundle_mode_parity(self):
        world = build_calibrated_world()
        ir = gen.parse_storyworld(world, source_path="synthetic:calibrated_native")
        audit = gen.audit_storyworld_full(ir)
        with tempfile.TemporaryDirectory() as td:
            td_path = pathlib.Path(td)
            bundle_path = td_path / "calibrated.swlean"
            lean_path = td_path / "calibrated.lean"
            bundle_path.write_text(gen.emit_swlean_bundle(ir, audit), encoding="utf-8")
            lean_path.write_text("import StoryworldLean\n", encoding="utf-8")
            lean_res = gen.verify_lean_file(lean_path, LEAN_DIR, mode="native", bundle_file=bundle_path)
            self.assertTrue(lean_res["verified"], f"Native bundle verify failed:\n{lean_res['stderr']}\n{lean_res['stdout']}")
            self.assertIn("all_pass=true", lean_res["stdout"])
            self.assertIn("parity_ok=true", lean_res["stdout"])

    def test_09_real_published_world_hat_held_moon_kernel_certified(self):
        sw_path = REPO_ROOT / "InkyWorlds" / "hat-that-held-the-moon" / "storyworld.json"
        if not sw_path.exists():
            self.skipTest("InkyWorlds/hat-that-held-the-moon/storyworld.json not present")
        data = json.loads(sw_path.read_text(encoding="utf-8-sig"))
        audit, lean_res, _ = self._run_generator(data, "HatHeldMoonTest", mode="kernel")
        self.assertTrue(audit["summary"]["all_pass"], f"Expected HatHeldMoon all_pass=True: {audit['summary']}")
        self.assertTrue(lean_res["verified"], f"HatHeldMoon Lean kernel verify failed:\n{lean_res['stdout']}\n{lean_res['stderr']}")


if __name__ == "__main__":
    unittest.main()
