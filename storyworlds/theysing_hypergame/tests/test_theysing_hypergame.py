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


class TestTheySingHypergameTSHG03(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.json_path = WORLD_DIR / "storyworld.json"
        cls.data = json.loads(cls.json_path.read_text(encoding="utf-8"))
        cls.kr = hge.SplitKeyring.deterministic_for_dev_tests("TS-HG-03-UNIT-TEST")
        cls.ladder_rep = hge.evaluate_filtration_ladder(cls.kr, split="dev_pilot", n_roots=128)

    # ------------------------------------------------------------------
    # 1. Structural, Schema, Quality Gate, and Playability Regressions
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
    # 2. Adversarial Shortcuts Defeated (Packet Position, Global INVERT Parity, Strongest Witness)
    # ------------------------------------------------------------------
    def test_adversarial_shortcuts_all_defeated(self):
        rep = self.ladder_rep
        lad = rep["ladder"]
        self.assertEqual(rep["evidence_class"], "algorithmic_filtration_reference_not_neural")

        # Packet-position shortcut defeated on all 5 rungs
        for rung in rep["rungs"]:
            self.assertLess(lad["SHORTCUT_last_packet"][rung]["oracle_match_acc"], 0.85, rung)
            self.assertEqual(lad["P4_exact_full_bayes"][rung]["oracle_match_acc"], 1.0, rung)
            self.assertEqual(lad["P4_exact_full_bayes"][rung]["mean_excess_brier"], 0.0, rung)

        # Global INVERT-edge parity shortcut crushed to near-chance on all pointer-graph rungs (R3, R4, R5)
        for rung in ("R3_p2_xor_coalition", "R4_delayed_revision_causal_twin", "R5_multihop_hyperedge_cascade"):
            acc = lad["SHORTCUT_global_invert_parity"][rung]["oracle_match_acc"]
            self.assertLess(acc, 0.65, f"Global INVERT parity shortcut not crushed on {rung}: {acc}")

        # Strongest-surviving-singleton shortcut defeated on BOTH R2 and R5
        self.assertLess(lad["SHORTCUT_strongest_witness"]["R2_provenance_dedup"]["oracle_match_acc"], 0.90)
        self.assertLess(lad["SHORTCUT_strongest_witness"]["R5_multihop_hyperedge_cascade"]["oracle_match_acc"], 0.75)
        self.assertLess(
            lad["P4_exact_full_bayes"]["R2_provenance_dedup"]["mean_truth_brier"],
            lad["SHORTCUT_strongest_witness"]["R2_provenance_dedup"]["mean_truth_brier"],
        )

        # Pointer-graph packets never expose raw observed_bit
        for rung in ("R3_p2_xor_coalition", "R4_delayed_revision_causal_twin", "R5_multihop_hyperedge_cascade"):
            pub, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 11, rung)
            alias_pkts = [p for p in pub["evidence_packets"] if p.get("alias_chain_id")]
            self.assertGreaterEqual(len(alias_pkts), 1)
            for p in alias_pkts:
                self.assertNotIn("observed_bit", p)
                self.assertIn("encoded_bit", p)

    # ------------------------------------------------------------------
    # 3. Reachable R5 Abstention + Selective Accuracy / Coverage Separation
    # ------------------------------------------------------------------
    def test_r5_abstention_genuinely_reachable_and_scored_selectively(self):
        r5_p4 = self.ladder_rep["ladder"]["P4_exact_full_bayes"]["R5_multihop_hyperedge_cascade"]
        r5_p0 = self.ladder_rep["ladder"]["P0_uniform"]["R5_multihop_hyperedge_cascade"]

        # Theoretical abstention rate is 3/8 = 37.5%, commit coverage is 5/8 = 62.5%
        self.assertGreater(r5_p4["oracle_abstention_rate"], 0.20)
        self.assertLess(r5_p4["oracle_abstention_rate"], 0.55)
        self.assertAlmostEqual(r5_p4["abstention_rate"], r5_p4["oracle_abstention_rate"], places=4)
        self.assertAlmostEqual(r5_p4["coverage"] + r5_p4["abstention_rate"], 1.0, places=4)
        self.assertGreater(r5_p4["coverage"], 0.45)
        self.assertIsNotNone(r5_p4["selective_truth_acc"])
        self.assertGreater(r5_p4["selective_truth_acc"], 0.75)

        # Uniform abstention policy P0 agrees on abstention cases ONLY (coverage == 0.0, selective_truth_acc is None)
        self.assertEqual(r5_p0["coverage"], 0.0)
        self.assertIsNone(r5_p0["selective_truth_acc"])
        self.assertAlmostEqual(r5_p0["oracle_match_acc"], r5_p4["oracle_abstention_rate"], places=4)

    # ------------------------------------------------------------------
    # 4. Pointer Graph Causality (Active vs Distractor Edge Flip, Delete, 64-Hop Depth)
    # ------------------------------------------------------------------
    def test_pointer_graph_causality_and_64_hop_traversal(self):
        # 64-hop stress test with distractors & competing forks
        rk = self.kr.derive_private_root_key("dev_pilot", 42)
        for true_bit in (0, 1):
            g64, enc64 = hge.build_pointer_graph(rk, f"stress64:{true_bit}", hops=64, decoded_bit=true_bit)
            self.assertEqual(hge.resolve_pointer_graph(g64, enc64, max_hops=64), true_bit)
            self.assertIsNone(hge.resolve_pointer_graph(g64, enc64, max_hops=63))

        # On R3 & R4, flipping an active-path edge flips P4; flipping an unreachable distractor edge does NOT!
        for rung in ("R3_p2_xor_coalition", "R4_delayed_revision_causal_twin"):
            pub, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 5, rung)
            base_out = hge.solve_filtration_policy(pub, "P4_exact_full_bayes")
            self.assertNotEqual(base_out["prob"], Fraction(1, 2))

            g = pub["alias_chains"][0]
            # Locate the unique active edge leaving entry_node with routing_key
            act_idx = next(
                i for i, e in enumerate(g["edges"])
                if e["src"] == g["entry_node"] and e["routing_key"] == g["routing_key"]
            )
            # Locate a distractor edge with different routing_key
            dist_idx = next(
                i for i, e in enumerate(g["edges"])
                if e["routing_key"] != g["routing_key"]
            )

            flipped_active = copy.deepcopy(pub)
            ea = flipped_active["alias_chains"][0]["edges"][act_idx]
            ea["op"] = "COPY" if ea["op"] == "INVERT" else "INVERT"
            out_act = hge.solve_filtration_policy(flipped_active, "P4_exact_full_bayes")
            self.assertEqual(out_act["prob"], Fraction(1, 1) - base_out["prob"])
            self.assertNotEqual(out_act["action"], base_out["action"])

            flipped_dist = copy.deepcopy(pub)
            ed = flipped_dist["alias_chains"][0]["edges"][dist_idx]
            ed["op"] = "COPY" if ed["op"] == "INVERT" else "INVERT"
            out_dist = hge.solve_filtration_policy(flipped_dist, "P4_exact_full_bayes")
            self.assertEqual(out_dist["prob"], base_out["prob"])

            stripped = copy.deepcopy(pub)
            stripped["alias_chains"] = []
            self.assertEqual(hge.solve_filtration_policy(stripped, "P4_exact_full_bayes")["prob"], Fraction(1, 2))

    # ------------------------------------------------------------------
    # 5. Exact Correlated Joint Expected Utility (21/64 Factorization Fix) + 3rd-Order Beliefs
    # ------------------------------------------------------------------
    def test_exact_correlated_joint_eu_and_third_order_beliefs(self):
        # Exact audit counterexample: focal p=7/8, partner private alpha=7/8, tau=3/4, payoffs (3,-1,-4,1)
        # Exact EU_joint = 45/32 = 90/64; naive factorized EU = 69/64; exact difference = 21/64!
        pkt = hge.EvidencePacket("p0", "s0", "sl0", (0,), Fraction(7, 8), observed_bit=1, recipients=("char_convenor",))
        env = hge.MultiAgentEpistemicState(
            [pkt],
            private_channel_specs={
                "char_cantor": [hge.PrivateChannelSpec((0,), Fraction(7, 8))],
                "char_archivist": [hge.PrivateChannelSpec((0,), Fraction(5, 8))],
            },
        )
        eu = env.exact_joint_expected_utility(
            "char_convenor",
            "char_cantor",
            (0,),
            direction=1,
            cosign_threshold=Fraction(3, 4),
            pay_joint_hit=Fraction(3, 1),
            pay_joint_miss=Fraction(-1, 1),
            pay_unreciprocated=Fraction(-4, 1),
            pay_solo=Fraction(1, 1),
        )
        self.assertEqual(eu["p_cosign"], Fraction(25, 32))
        self.assertEqual(eu["p_cosign_and_hit"], Fraction(49, 64))
        self.assertEqual(eu["p_cosign_and_miss"], Fraction(1, 64))
        self.assertEqual(eu["p_no_cosign"], Fraction(7, 32))
        self.assertEqual(eu["eu_joint"], Fraction(45, 32))
        self.assertEqual(eu["optimal_action"], "JOINT_QUINE_ACTION")

        # Verify naive factorized calculation is strictly off by exact 21/64
        p_focal = Fraction(7, 8)
        naive_eu = (
            eu["p_cosign"] * (Fraction(3, 1) * p_focal + Fraction(-1, 1) * (1 - p_focal))
            + (1 - eu["p_cosign"]) * Fraction(-4, 1)
        )
        self.assertEqual(naive_eu, Fraction(69, 64))
        self.assertEqual(eu["eu_joint"] - naive_eu, Fraction(21, 64))

        # Exact symmetry for direction=0 (zero negative-direction epsilon!)
        pkt0 = hge.EvidencePacket("p0z", "s0z", "sl0z", (0,), Fraction(7, 8), observed_bit=0, recipients=("char_convenor",))
        env0 = hge.MultiAgentEpistemicState(
            [pkt0],
            private_channel_specs={"char_cantor": [hge.PrivateChannelSpec((0,), Fraction(7, 8))]},
        )
        eu0 = env0.exact_joint_expected_utility("char_convenor", "char_cantor", (0,), direction=0, cosign_threshold=Fraction(3, 4))
        self.assertEqual(eu0["eu_joint"], Fraction(45, 32))
        self.assertEqual(eu0["optimal_action"], "JOINT_QUINE_ACTION")

        # 1st, 2nd, and 3rd order nested rational belief exactness + zero leakage from unauthorized (j,k) packet
        b1 = env.first_order_belief("char_convenor", (0,), direction=1)
        b2 = env.second_order_belief("char_convenor", "char_cantor", (0,), direction=1)
        b3 = env.third_order_belief("char_convenor", "char_cantor", "char_archivist", (0,), direction=1)
        self.assertEqual(b1, Fraction(7, 8))
        self.assertEqual(b2, Fraction(25, 32) * Fraction(7, 8) + Fraction(7, 32) * Fraction(1, 8))
        self.assertTrue(Fraction(1, 2) < b3 < b2 < b1)

        # Adding a private packet visible ONLY to (cantor, archivist) must NOT leak into convenor's b3!
        secret_jk = hge.EvidencePacket(
            "p_jk", "s_jk", "sl_jk", (0,), Fraction(7, 8), observed_bit=0, recipients=("char_cantor", "char_archivist")
        )
        env_with_secret = hge.MultiAgentEpistemicState(
            [pkt, secret_jk],
            private_channel_specs={
                "char_cantor": [hge.PrivateChannelSpec((0,), Fraction(7, 8))],
                "char_archivist": [hge.PrivateChannelSpec((0,), Fraction(5, 8))],
            },
        )
        self.assertEqual(
            env_with_secret.third_order_belief("char_convenor", "char_cantor", "char_archivist", (0,), direction=1),
            b3,
        )

    # ------------------------------------------------------------------
    # 6. De-Confounded Matched-Marginal Epistemic Twins (Channel-Mode Shortcut == 50%)
    # ------------------------------------------------------------------
    def test_deconfounded_epistemic_twins_eliminate_channel_mode_shortcut(self):
        tw_sum = self.ladder_rep["deconfounded_epistemic_twins_summary"]
        self.assertEqual(tw_sum["total_twin_instances"], 256)
        self.assertEqual(tw_sum["channel_mode_shortcut_acc"], 0.5)
        self.assertEqual(tw_sum["exact_joint_bayes_acc"], 1.0)
        for cell in ("shared_JOINT", "shared_SOLO", "private_JOINT", "private_SOLO"):
            self.assertEqual(tw_sum["contingency"][cell], 64)

        # Verify full 1,024-state focal posterior identical across all 4 regimes & randomized roles
        seen_focals = set()
        for v in range(16):
            tw = hge.generate_deconfounded_epistemic_twin(self.kr, "dev_pilot", v, variant_index=v)
            self.assertTrue(tw["focal_full_posterior_identical"])
            fa = tw["twin_a"]["state"].agent_filtration(tw["focal_agent"]).masses
            fb = tw["twin_b"]["state"].agent_filtration(tw["focal_agent"]).masses
            self.assertEqual(fa, fb)
            self.assertNotEqual(tw["twin_a"]["optimal_action"], tw["twin_b"]["optimal_action"])
            seen_focals.add(tw["focal_agent"])
        self.assertGreaterEqual(len(seen_focals), 4)

    # ------------------------------------------------------------------
    # 7. Target-Independent Retracted Slots + Calibrated BSC + Cryptographic Firewall
    # ------------------------------------------------------------------
    def test_target_independent_retractions_bsc_calibration_and_firewall(self):
        # Retracted decoy in R4 carries zero mutual information (~50% match to true parity)
        matches = 0
        n_check = 256
        for r in range(n_check):
            pub, lbl = hge.generate_rung_episode(self.kr, "dev_pilot", r, "R4_delayed_revision_causal_twin")
            self.assertEqual(pub["retraction_semantics"], "target_independent_admissible_only")
            ret_slots = {p["retracts_slot"] for p in pub["evidence_packets"] if p.get("retracts_slot")}
            stale_pkt = next(p for p in pub["evidence_packets"] if p["slot"] in ret_slots)
            if stale_pkt["observed_bit"] == lbl["true_target_parity"]:
                matches += 1
        self.assertAlmostEqual(matches / n_check, 0.5, delta=0.10)

        # Exact BSC channel frequency verification
        for label, alpha in (("7/8", Fraction(7, 8)), ("3/4", Fraction(3, 4)), ("5/8", Fraction(5, 8)), ("25/32", Fraction(25, 32))):
            hits = sum(
                1 for i in range(1500)
                if hge._sample_bsc(self.kr.derive_private_root_key("train", i), f"cal:{label}", i & 1, alpha) == (i & 1)
            )
            self.assertAlmostEqual(hits / 1500, float(alpha), delta=0.035)

        # Cryptographic firewall rejects missing/boolean/forged attestations & accepts valid HMAC
        with self.assertRaises(PermissionError):
            self.kr.derive_private_root_key("sealed_confirm", 0)
        with self.assertRaises(PermissionError):
            self.kr.derive_private_root_key("sealed_confirm", 0, unseal_attestation={"approved": True, "frozen_model_hash": "m", "frozen_prompt_hash": "p"})
        with self.assertRaises(PermissionError):
            self.kr.derive_private_root_key("sealed_confirm", 0, unseal_attestation={"frozen_model_hash": "m", "frozen_prompt_hash": "p", "hmac_signature": "00" * 32})
        att = self.kr.sign_unseal_attestation("sha256:model-v3", "sha256:prompt-v3")
        self.assertEqual(len(self.kr.derive_private_root_key("sealed_confirm", 0, unseal_attestation=att)), 32)

        # Identical packet counts across nominal/do_intervention/matched_sham & zero leaks
        p_nom, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 7, "R4_delayed_revision_causal_twin", condition="nominal")
        p_nom2, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 7, "R4_delayed_revision_causal_twin", condition="nominal")
        p_do, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 7, "R4_delayed_revision_causal_twin", condition="do_intervention")
        p_sham, _ = hge.generate_rung_episode(self.kr, "dev_pilot", 7, "R4_delayed_revision_causal_twin", condition="matched_sham")
        self.assertNotEqual(p_nom["task_id"], p_nom2["task_id"])
        self.assertEqual(len(p_nom["evidence_packets"]), len(p_do["evidence_packets"]))
        self.assertEqual(len(p_nom["evidence_packets"]), len(p_sham["evidence_packets"]))
        for pub in (p_nom, p_do, p_sham):
            s = json.dumps(pub)
            for forbidden in ("do_intervention", "matched_sham", "manifold_24d", "clifford_dirac_d2", "true_target_parity", "private_root_index"):
                self.assertNotIn(forbidden, s)

    # ------------------------------------------------------------------
    # 8. Mandatory Principal Auth, Bidirectional Coupling & Natural-vs-Structural Causal Audit
    # ------------------------------------------------------------------
    def test_mandatory_agent_auth_bidirectional_coupling_and_natural_causal_audit(self):
        bridge = hgb.HypergameStoryworldBridge(self.data)
        self.assertEqual(len(bridge.state), 1000)

        # Omitting agent_id is strictly rejected with MISSING_AGENT_ID and leaves state unchanged
        before_state = dict(bridge.state)
        res_missing = bridge.step("opt_page_e01_p1_hegemon_0")
        self.assertFalse(res_missing["ok"])
        self.assertEqual(res_missing["error"], "MISSING_AGENT_ID")
        self.assertEqual(bridge.turn, 1)
        self.assertEqual(bridge.state, before_state)

        # Wrong agent_id rejected with UNAUTHORIZED_AGENT
        res_unauth = bridge.step("opt_page_e01_p1_hegemon_0", agent_id="char_cantor")
        self.assertFalse(res_unauth["ok"])
        self.assertEqual(res_unauth["error"], "UNAUTHORIZED_AGENT")
        self.assertEqual(bridge.turn, 1)

        # Illegal option rejected with ILLEGAL_OPTION even for rightful active agent
        bridge.state[("char_hegemon", "Tech_Logic")] = -1.0
        bridge.state[("char_hegemon", "Coherence")] = -1.0
        res_illegal = bridge.step("opt_page_e01_p1_hegemon_3", agent_id="char_hegemon")
        self.assertFalse(res_illegal["ok"])
        self.assertEqual(res_illegal["error"], "ILLEGAL_OPTION")
        self.assertEqual(bridge.turn, 1)

        # Bidirectional epistemic-twin reaction/transition coupling across BOTH crossed regimes
        coupling = hgb.verify_bidirectional_epistemic_twin_coupling(self.data)
        self.assertTrue(coupling["all_first_order_identical"])
        self.assertTrue(coupling["all_reactions_flipped"])
        self.assertEqual(len(coupling["regimes_tested"]), 2)
        for reg in coupling["regimes_tested"]:
            self.assertTrue(reg["transition_flipped"])

        # Separated natural-state causal flips vs structural sensitivity across all 3 layers (60-run unit check)
        cov = hgb.audit_causal_variable_coverage(self.data, rehearsal_runs=60)
        self.assertEqual(cov["declared_variables"], 1000)
        self.assertGreaterEqual(cov["natural_state_mutated_variables"], 650)
        self.assertGreaterEqual(cov["natural_state_reaction_flip_variables"], 250)
        self.assertGreaterEqual(cov["structural_sensitivity_variables"], 750)
        self.assertLessEqual(cov["natural_state_reaction_flip_variables"], cov["structural_sensitivity_variables"])
        for layer in ("actual", "pValue", "p2Value"):
            self.assertGreater(cov["natural_state_reaction_flip_by_layer"].get(layer, 0), 50)
            self.assertGreater(cov["structural_sensitivity_by_layer"].get(layer, 0), 100)

        # Verify committed 200-run receipt matches schema & high natural/structural coverage
        receipt = json.loads((WORLD_DIR / "causal_bridge_receipt_tshg03.json").read_text(encoding="utf-8"))
        self.assertEqual(receipt["version"], "TS-HG-03")
        self.assertGreaterEqual(receipt["causal_variable_coverage"]["natural_state_mutated_variables"], 800)
        self.assertGreaterEqual(receipt["causal_variable_coverage"]["natural_state_reaction_flip_variables"], 400)
        self.assertGreaterEqual(receipt["causal_variable_coverage"]["structural_sensitivity_variables"], 800)


if __name__ == "__main__":
    unittest.main()
