import json
import pathlib
import sys
import unittest

WORLD_DIR = pathlib.Path(__file__).resolve().parents[1]
ROOT = WORLD_DIR.parents[1]
sys.path.insert(0, str(WORLD_DIR))
sys.path.insert(0, str(ROOT / "codex-skills" / "storyworld-building" / "scripts"))
sys.path.insert(0, str(ROOT / "gemini-skills" / "scripts"))

import hypergame_engine as hge
import preflight_first_pass as pfp
import storyworld_quality_gate as qg
import sweepweave_validator as sv


class TestTheySingHypergame(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.json_path = WORLD_DIR / "storyworld.json"
        cls.data = json.loads(cls.json_path.read_text(encoding="utf-8"))

    def test_exact_300_encounters_and_multiplayer_staging(self):
        self.assertEqual(len(self.data["encounters"]), 300)
        self.assertEqual(self.data["multiplayer"], 7)
        self.assertEqual(len(self.data["turns"]), 7)
        self.assertEqual(len(self.data["characters"]), 8)  # 7 ASIs + ACP Sentinel
        self.assertEqual(len(self.data["spools"]), 12)

    def test_exact_1000_factored_variables_100pct_live_coverage(self):
        actual = 0
        p1 = 0
        p2 = 0
        declared = set()
        for ch in self.data["characters"]:
            cid = ch["id"]
            for k in ch.get("bnumber_properties", {}):
                parts = tuple(k.split("::"))
                declared.add((cid, parts))
                if len(parts) == 1:
                    actual += 1
                elif len(parts) == 2:
                    p1 += 1
                elif len(parts) == 3:
                    p2 += 1
        self.assertEqual(len(declared), 1000)
        self.assertEqual(actual, 118)
        self.assertEqual(p1, 294)
        self.assertEqual(p2, 588)

        reads = set()
        writes = set()

        def walk(node):
            if isinstance(node, dict):
                if node.get("pointer_type") == "Bounded Number Pointer":
                    reads.add((node.get("character"), tuple(node.get("keyring") or [])))
                for v in node.values():
                    walk(v)
            elif isinstance(node, list):
                for x in node:
                    walk(x)

        for e in self.data["encounters"]:
            walk(e.get("acceptability_script"))
            walk(e.get("desirability_script"))
            for o in e.get("options", []):
                walk(o.get("visibility_script"))
                walk(o.get("performability_script"))
                for r in o.get("reactions", []):
                    walk(r.get("desirability_script"))
                    for ae in r.get("after_effects", []):
                        if ae.get("effect_type") == "Bounded Number Effect":
                            st = ae.get("Set") or {}
                            writes.add((st.get("character"), tuple(st.get("keyring") or [])))
                            walk(ae.get("to"))

        self.assertEqual(len(declared & reads), 1000)
        self.assertEqual(len(declared & writes), 1000)

    def test_strict_validator_quality_gate_and_preflight(self):
        val_errs = sv.validate_storyworld(str(self.json_path))
        self.assertEqual(len(val_errs), 0, val_errs[:5])

        q_rep = qg.evaluate_storyworld(self.data, val_errs)
        self.assertTrue(q_rep["pass"], f"Quality gate failed: {q_rep.get('failures')}")

        pre = pfp.preflight(self.json_path, runs=120)
        self.assertTrue(pre["ok"], pre["errors"])
        self.assertEqual(pre["warnings"], [])
        self.assertEqual(pre["rehearsal"]["dead_ends"], 0)
        self.assertEqual(pre["rehearsal"]["timeouts"], 0)
        self.assertGreaterEqual(pre["rehearsal"]["reachable_endings"], 8)

    def test_sealed_confirm_namespace_firewall(self):
        with self.assertRaises(PermissionError):
            hge.derive_root_seed("sealed_confirm", 0)
        with self.assertRaises(PermissionError):
            hge.derive_root_seed("sealed_confirm", 0, unseal_attestation={"approved": True})
        root_id, seed_int = hge.derive_root_seed(
            "sealed_confirm",
            0,
            unseal_attestation={
                "approved": True,
                "frozen_model_hash": "sha256:model-frozen",
                "frozen_prompt_hash": "sha256:prompt-frozen",
            },
        )
        self.assertTrue(root_id.startswith("sea_"))
        self.assertIsInstance(seed_int, int)

    def test_zero_oracle_leakage_and_monotonic_filtration_ladder(self):
        # Verify zero condition or latent bit leakage in public tasks
        for cond in ("nominal", "do_intervention", "matched_sham"):
            pub, lbl = hge.generate_rung_episode("dev_pilot", 7, "R4_delayed_revision_causal_twin", condition=cond)
            pub_str = json.dumps(pub)
            self.assertNotIn("do_intervention", pub_str)
            self.assertNotIn("matched_sham", pub_str)
            self.assertNotIn("true_target_parity", pub_str)
            self.assertEqual(len(pub["reasoning_interpret_log"]["manifold_24d"]), 24)
            self.assertEqual(len(pub["reasoning_interpret_log"]["cited_pValue_keyring"][1]), 2)
            self.assertEqual(len(pub["reasoning_interpret_log"]["cited_p2Value_keyring"][1]), 3)
            self.assertEqual(pub["cluster_id"], lbl["cluster_id"])

        # Verify exact monotonic separation across 64 roots (R1..R5)
        rep = hge.evaluate_filtration_ladder(split="dev_pilot", n_roots=64)
        self.assertEqual(rep["evidence_class"], "algorithmic_filtration_reference_not_neural")
        lad = rep["ladder"]
        # P1 solves R1, fails R2 echo trap
        self.assertEqual(lad["P1_first_order_relay_naive"]["R1_direct_marginal"]["oracle_match_acc"], 1.0)
        self.assertEqual(lad["P1_first_order_relay_naive"]["R2_provenance_dedup"]["oracle_match_acc"], 0.0)
        # P2 solves R1 & R2, drops on R3 p2 XOR
        self.assertEqual(lad["P2_dedup_first_order"]["R2_provenance_dedup"]["oracle_match_acc"], 1.0)
        self.assertLess(lad["P2_dedup_first_order"]["R3_p2_xor_coalition"]["oracle_match_acc"], 0.75)
        # P3 solves R1..R3, drops on R4/R5
        self.assertEqual(lad["P3_p2_stale_depth4"]["R3_p2_xor_coalition"]["oracle_match_acc"], 1.0)
        self.assertEqual(lad["P3_p2_stale_depth4"]["R5_multihop_hyperedge_cascade"]["oracle_match_acc"], 0.0)
        # P4 exact full Bayes achieves 1.000 acc & 0.0 excess Brier on ALL 5 rungs
        for rung in rep["rungs"]:
            self.assertEqual(lad["P4_exact_full_bayes"][rung]["oracle_match_acc"], 1.0)
            self.assertEqual(lad["P4_exact_full_bayes"][rung]["mean_excess_brier"], 0.0)


if __name__ == "__main__":
    unittest.main()
