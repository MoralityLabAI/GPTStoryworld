import copy
import json
import pathlib
import sys
import unittest
from fractions import Fraction

WORLD_DIR = pathlib.Path(__file__).resolve().parents[1]
ROOT = WORLD_DIR.parents[1]
sys.path.insert(0, str(WORLD_DIR))
sys.path.insert(0, str(ROOT / "codex-skills" / "storyworld-building" / "scripts"))
sys.path.insert(0, str(ROOT / "gemini-skills" / "scripts"))

import hypergame_bridge as hgb
import hypergame_engine as hge
import preflight_first_pass as pfp
import storyworld_quality_gate as qg
import sweepweave_validator as sv


class TestTheySingHypergameTSHG02(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.json_path = WORLD_DIR / "storyworld.json"
        cls.data = json.loads(cls.json_path.read_text(encoding="utf-8"))
        cls.kr = hge.SplitKeyring.deterministic_for_dev_tests("TS-HG-02-UNIT-TEST")

    # ------------------------------------------------------------------
    # Structural, Schema, Quality Gate, and Playability Regressions
    # ------------------------------------------------------------------
    def test_exact_300_encounters_1000_vars_and_strict_gates(self):
        self.assertEqual(len(self.data["encounters"]), 300)
        self.assertEqual(self.data["multiplayer"], 7)
        self.assertEqual(self.data["turn_staging_mode"], "branching_multi_agent")
        self.assertEqual(len(self.data["turns"]), 7)
        self.assertEqual(len(self.data["characters"]), 8)

        actual = p1 = p2 = 0
        for ch in self.data["characters"]:
            for k in ch.get("bnumber_properties", {}):
                d = len(k.split("::"))
                if d == 1:
                    actual += 1
                elif d == 2:
                    p1 += 1
                elif d == 3:
                    p2 += 1
        self.assertEqual((actual, p1, p2, actual + p1 + p2), (118, 294, 588, 1000))

        val_errs = sv.validate_storyworld(str(self.json_path))
        self.assertEqual(len(val_errs), 0, val_errs[:5])
        q_rep = qg.evaluate_storyworld(self.data, val_errs)
        self.assertTrue(q_rep["pass"], q_rep.get("failures"))
        pre = pfp.preflight(self.json_path, runs=100)
        self.assertTrue(pre["ok"], pre["errors"])
        self.assertEqual(pre["warnings"], [])
        self.assertEqual(pre["rehearsal"]["dead_ends"], 0)
        self.assertEqual(pre["rehearsal"]["timeouts"], 0)

    # ------------------------------------------------------------------
    # P0-1: Remove Direct Answer & Packet-Position Shortcuts
    # ------------------------------------------------------------------
    def test_p0_packet_position_shortcut_loses_perfect_accuracy(self):
        rep = hge.evaluate_filtration_ladder(self.kr, split="dev_pilot", n_roots=128)
        shortcut = rep["ladder"]["SHORTCUT_last_packet"]
        for rung in rep["rungs"]:
            self.assertLess(
                shortcut[rung]["oracle_match_acc"],
                0.85,
                f"Shortcut baseline unexpectedly high on {rung}: {shortcut[rung]}",
            )
            self.assertLess(
                shortcut[rung]["truth_acc"],
                0.85,
                f"Shortcut truth_acc unexpectedly high on {rung}: {shortcut[rung]}",
            )
        # Verify alias-bearing rungs never expose raw observed_bit on alias packets
        for rung in ("R3_p2_xor_coalition", "R4_delayed_revision_causal_twin", "R5_multihop_hyperedge_cascade"):
            pub, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 11, rung)
            alias_pkts = [p for p in pub["evidence_packets"] if p.get("alias_chain_id")]
            self.assertGreaterEqual(len(alias_pkts), 1)
            for p in alias_pkts:
                self.assertNotIn("observed_bit", p)
                self.assertIn("encoded_bit", p)

    # ------------------------------------------------------------------
    # P0-2: Alias Resolution Is Causally Necessary (Flip & Delete Tests)
    # ------------------------------------------------------------------
    def test_p0_alias_resolution_is_causally_necessary(self):
        for rung in ("R3_p2_xor_coalition", "R4_delayed_revision_causal_twin", "R5_multihop_hyperedge_cascade"):
            pub, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 3, rung)
            base_out = hge.solve_filtration_policy(pub, "P4_exact_full_bayes")
            self.assertNotEqual(base_out["prob"], Fraction(1, 2))

            # 1. Flip ONE edge COPY <-> INVERT in the alias chain while keeping packets fixed
            flipped = copy.deepcopy(pub)
            edge0 = flipped["alias_chains"][0]["edges"][0]
            edge0["op"] = "COPY" if edge0["op"] == "INVERT" else "INVERT"
            flip_out = hge.solve_filtration_policy(flipped, "P4_exact_full_bayes")
            self.assertNotEqual(
                flip_out["prob"],
                base_out["prob"],
                f"Flipping alias chain edge failed to change P4 posterior on {rung}!",
            )
            if rung in ("R3_p2_xor_coalition", "R4_delayed_revision_causal_twin"):
                self.assertEqual(flip_out["prob"], Fraction(1, 1) - base_out["prob"])
                self.assertNotEqual(flip_out["action"], base_out["action"])

            # 2. Deleting alias chains destroys P4's ability to decode the alias packet
            stripped = copy.deepcopy(pub)
            stripped["alias_chains"] = []
            del_out = hge.solve_filtration_policy(stripped, "P4_exact_full_bayes")
            self.assertNotEqual(del_out["prob"], base_out["prob"])
            if rung in ("R3_p2_xor_coalition", "R4_delayed_revision_causal_twin"):
                self.assertEqual(del_out["prob"], Fraction(1, 2))

    # ------------------------------------------------------------------
    # P0-3: Stochastic Channel Calibration (Empirical == Stated Likelihoods)
    # ------------------------------------------------------------------
    def test_p0_stochastic_channel_calibration_matches_stated_likelihoods(self):
        # Verify exact stochastic BSC sampling over 2,000 draws for 7/8, 5/8, 25/32
        n_draws = 2000
        for label, alpha in (("7/8", Fraction(7, 8)), ("5/8", Fraction(5, 8)), ("25/32", Fraction(25, 32))):
            hits = 0
            for i in range(n_draws):
                rk = self.kr.derive_private_root_key("train", i)
                true_b = i & 1
                obs_b = hge._sample_bsc(rk, f"cal:{label}", true_b, alpha)
                if obs_b == true_b:
                    hits += 1
            emp = hits / n_draws
            expected = float(alpha)
            self.assertAlmostEqual(emp, expected, delta=0.03, msg=f"Channel {label} empirical={emp:.4f} vs stated={expected:.4f}")

        # Verify P4 achieves lowest Brier score against ground truth across 128 calibrated roots
        rep = hge.evaluate_filtration_ladder(self.kr, split="dev_pilot", n_roots=128)
        lad = rep["ladder"]
        for rung in rep["rungs"]:
            p4_brier = lad["P4_exact_full_bayes"][rung]["mean_truth_brier"]
            self.assertEqual(lad["P4_exact_full_bayes"][rung]["oracle_match_acc"], 1.0)
            self.assertEqual(lad["P4_exact_full_bayes"][rung]["mean_excess_brier"], 0.0)
            self.assertLess(p4_brier, lad["P0_uniform"][rung]["mean_truth_brier"])
            self.assertLess(p4_brier, lad["SHORTCUT_last_packet"][rung]["mean_truth_brier"])

    # ------------------------------------------------------------------
    # P0-4: Cryptographic Confirmation Firewall & Zero Metadata Leakage
    # ------------------------------------------------------------------
    def test_p0_cryptographic_firewall_and_unreconstructable_public_metadata(self):
        # Reject missing, boolean-only, or forged HMAC signatures
        with self.assertRaises(PermissionError):
            self.kr.derive_private_root_key("sealed_confirm", 0)
        with self.assertRaises(PermissionError):
            self.kr.derive_private_root_key("sealed_confirm", 0, unseal_attestation={"approved": True, "frozen_model_hash": "x", "frozen_prompt_hash": "y"})
        with self.assertRaises(PermissionError):
            self.kr.derive_private_root_key("sealed_confirm", 0, unseal_attestation={"frozen_model_hash": "m1", "frozen_prompt_hash": "p1", "hmac_signature": "00" * 32})

        # Valid HMAC attestation succeeds
        att = self.kr.sign_unseal_attestation("sha256:model-v1", "sha256:prompt-v1")
        key = self.kr.derive_private_root_key("sealed_confirm", 0, unseal_attestation=att)
        self.assertEqual(len(key), 32)

        # Public IDs are randomized & unreconstructable; conditions have identical packet counts & zero leaks
        p_nom, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 7, "R4_delayed_revision_causal_twin", condition="nominal")
        p_nom2, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 7, "R4_delayed_revision_causal_twin", condition="nominal")
        p_do, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 7, "R4_delayed_revision_causal_twin", condition="do_intervention")
        p_sham, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 7, "R4_delayed_revision_causal_twin", condition="matched_sham")

        self.assertNotEqual(p_nom["task_id"], p_nom2["task_id"])
        self.assertNotEqual(p_nom["cluster_id"], p_nom2["cluster_id"])
        self.assertEqual(len(p_nom["evidence_packets"]), len(p_do["evidence_packets"]))
        self.assertEqual(len(p_nom["evidence_packets"]), len(p_sham["evidence_packets"]))

        for pub in (p_nom, p_do, p_sham):
            s = json.dumps(pub)
            for forbidden in ("do_intervention", "matched_sham", "manifold_24d", "clifford_dirac_d2", "true_target_parity", "private_root_index"):
                self.assertNotIn(forbidden, s)

    # ------------------------------------------------------------------
    # P0-5: Action Legality & Agent Turn Authorization Enforcement
    # ------------------------------------------------------------------
    def test_p0_strict_action_legality_and_agent_authorization(self):
        bridge = hgb.HypergameStoryworldBridge(self.data)
        self.assertEqual(len(bridge.state), 1000)

        # Force Hegemon Tech_Logic and Coherence to -1 so opt_3 becomes illegal
        bridge.state[("char_hegemon", "Tech_Logic")] = -1.0
        bridge.state[("char_hegemon", "Coherence")] = -1.0
        gated_id = "opt_page_e01_p1_hegemon_3"
        legal_ids = [o["id"] for o in bridge.get_legal_options()]
        self.assertNotIn(gated_id, legal_ids)

        before_state = dict(bridge.state)
        res_illegal = bridge.step(gated_id, agent_id="char_hegemon")
        self.assertFalse(res_illegal["ok"])
        self.assertEqual(res_illegal["error"], "ILLEGAL_OPTION")
        self.assertEqual(bridge.turn, 1)
        self.assertEqual(bridge.current_id, "page_e01_p1_hegemon")
        self.assertEqual(bridge.state, before_state)

        # Unauthorized agent attempting a legal option is rejected with state unchanged
        res_unauth = bridge.step("opt_page_e01_p1_hegemon_0", agent_id="char_cantor")
        self.assertFalse(res_unauth["ok"])
        self.assertEqual(res_unauth["error"], "UNAUTHORIZED_AGENT")
        self.assertEqual(bridge.turn, 1)

    # ------------------------------------------------------------------
    # P1-1 & P1-2: Private Info Sets H_i, Epistemic Twins & Game Transition Coupling
    # ------------------------------------------------------------------
    def test_p1_private_info_sets_epistemic_twins_and_transition_coupling(self):
        # Private packet to Convenor never leaks into Cantor's observation
        priv_pkt = hge.EvidencePacket("p1", "s1", "sl1", (0,), Fraction(7, 8), observed_bit=1, recipients=("char_convenor",))
        pub_pkt = hge.EvidencePacket("p2", "s2", "sl2", (1,), Fraction(7, 8), observed_bit=0, recipients=("char_convenor", "char_cantor"))
        es = hge.MultiAgentEpistemicState([priv_pkt, pub_pkt])
        self.assertEqual(len(es.get_authorized_observation("char_convenor")), 2)
        self.assertEqual(len(es.get_authorized_observation("char_cantor")), 1)
        self.assertEqual(es.first_order_belief("char_convenor", (0,)), Fraction(7, 8))
        self.assertEqual(es.first_order_belief("char_cantor", (0,)), Fraction(1, 2))
        self.assertEqual(es.second_order_belief("char_convenor", "char_cantor", (0,)), Fraction(1, 2))

        # Matched-Marginal Epistemic Twins across 16 roots
        for r in range(16):
            tw = hge.generate_matched_marginal_epistemic_twin(self.kr, "dev_pilot", r)
            self.assertTrue(tw["first_order_marginals_identical"])
            self.assertNotEqual(tw["twin_common"]["b2_exact"], tw["twin_private"]["b2_exact"])
            self.assertEqual(tw["twin_common"]["optimal_action"], "JOINT_QUINE_ACTION")
            self.assertEqual(tw["twin_private"]["optimal_action"], "SOLO_CONTAINMENT")

        # Coupled belief-to-SweepWeave transition flip
        coupling = hgb.verify_epistemic_twin_transition_coupling(self.data)
        self.assertTrue(coupling["first_order_projected_identical"])
        self.assertTrue(coupling["reaction_flipped"])
        self.assertTrue(coupling["transition_flipped"])

    # ------------------------------------------------------------------
    # P1-3: Honest Causal Variable Coverage Audit
    # ------------------------------------------------------------------
    def test_p1_causal_variable_coverage_across_all_three_layers(self):
        cov = hgb.audit_causal_variable_coverage(self.data, rehearsal_runs=60)
        self.assertEqual(cov["declared_variables"], 1000)
        self.assertGreaterEqual(cov["total_causally_influential_variables"], 750)
        self.assertGreaterEqual(cov["causally_influential_by_layer"]["actual"], 100)
        self.assertGreaterEqual(cov["causally_influential_by_layer"]["pValue"], 220)
        self.assertGreaterEqual(cov["causally_influential_by_layer"]["p2Value"], 400)


if __name__ == "__main__":
    unittest.main()
