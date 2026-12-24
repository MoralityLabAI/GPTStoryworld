import json
import pathlib
import sys
import unittest

WORLD_DIR = pathlib.Path(__file__).resolve().parents[1]
ROOT = WORLD_DIR.parents[1]
sys.path.insert(0, str(WORLD_DIR))
sys.path.insert(0, str(ROOT / "codex-skills" / "storyworld-building" / "scripts"))
sys.path.insert(0, str(ROOT / "gemini-skills" / "scripts"))

import preflight_first_pass as pfp
import stagecraft_engine as sce
import storyworld_quality_gate as qg
import sweepweave_validator as sv


class TestStagecraftSuite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kr = sce.StagecraftKeyring.deterministic_for_dev_tests("STAGECRAFT-01-UNIT-TEST")
        cls.sw_path = WORLD_DIR / "storyworld.json"
        cls.sw_data = json.loads(cls.sw_path.read_text(encoding="utf-8"))
        cls.mam_receipt = json.loads((WORLD_DIR / "stagecraft_mam02_receipt.json").read_text(encoding="utf-8"))

    # ------------------------------------------------------------------
    # 1. SweepWeave 0.1.9 Schema, 28-Check Quality Gate & Preflight
    # ------------------------------------------------------------------
    def test_sweepweave_storyworld_strict_gates_and_zero_dead_ends(self):
        val_errs = sv.validate_storyworld(str(self.sw_path))
        self.assertEqual(len(val_errs), 0, val_errs[:5])
        q_rep = qg.evaluate_storyworld(self.sw_data, val_errs)
        self.assertTrue(q_rep["pass"], q_rep.get("failures"))
        pre = pfp.preflight(self.sw_path, runs=120)
        self.assertTrue(pre["ok"], pre["errors"])
        self.assertEqual(pre["warnings"], [])
        self.assertEqual(pre["rehearsal"]["dead_ends"], 0)
        self.assertEqual(pre["rehearsal"]["timeouts"], 0)
        self.assertGreaterEqual(pre["rehearsal"]["reachable_endings"], 4)

        meta = self.sw_data["stagecraft_metadata"]
        self.assertEqual((meta["G"], meta["T"], meta["K"], meta["W"]), (6, 2, 4, 3))
        self.assertEqual(meta["measured_primal_treewidth"], 3)
        self.assertTrue(meta["unique_solution_verified"])

    # ------------------------------------------------------------------
    # 2. Independent Control of (G, T, K, W) & Exact Primal Treewidth
    # ------------------------------------------------------------------
    def test_independent_knobs_G_T_K_W_and_exact_treewidth(self):
        # Vary W = 1, 2, 3, 4 at FIXED G=6, T=2, K=4 across all 4 distinct structures!
        for sid in sce.STORY_STRUCTURES:
            split = sce.STORY_STRUCTURES[sid]["split"]
            for W in (1, 2, 3, 4):
                pub, man = sce.generate_stagecraft_puzzle(
                    self.kr, split, 200 + W, structure_id=sid, G=6, T=2, K=4, W=W, target_ambiguity="unique"
                )
                self.assertEqual(pub["measured_primal_treewidth"], W)
                self.assertEqual(
                    sce.compute_exact_primal_treewidth(pub["G"], [tuple(c["scope"]) for c in pub["constraints"]]),
                    W,
                )
                self.assertEqual(man["exact_solution_count"], 1)
                if W >= 2:
                    # Pure GAC cannot collapse width>=2 sparse bijection puzzles
                    self.assertEqual(man["gac_surviving_candidates"], 24)

        # Also verify G, T, K vary independently while holding W=2 fixed
        for G, T, K in ((5, 1, 3), (7, 3, 4), (6, 4, 5)):
            pub, man = sce.generate_stagecraft_puzzle(
                self.kr, "fresh_transfer", 300 + G + T + K, structure_id="red_proscenium",
                G=G, T=T, K=K, W=2, target_ambiguity="unique"
            )
            self.assertEqual((pub["G"], pub["T"], pub["K"], pub["measured_primal_treewidth"]), (G, T, K, 2))
            self.assertEqual(pub["total_narrative_turns"], G + (G - 1) * T)
            self.assertEqual(man["exact_solution_count"], 1)

    # ------------------------------------------------------------------
    # 3. Exact Ambiguity Control: Unique (=1), Multi (2..8), Locally-Consistent UNSAT (=0)
    # ------------------------------------------------------------------
    def test_ambiguity_axis_unique_multi_and_unsat(self):
        for amb in ("unique", "multi", "unsat"):
            pub, man = sce.generate_stagecraft_puzzle(
                self.kr, "fresh_transfer", 50, structure_id="automaton_promptbook",
                G=6, T=2, K=4, W=3, target_ambiguity=amb
            )
            sols, _ = sce.StagecraftOracle.enumerate_solutions(pub, limit=16)
            if amb == "unique":
                self.assertEqual(len(sols), 1)
                self.assertEqual(man["exact_solution_count"], 1)
            elif amb == "multi":
                self.assertGreaterEqual(len(sols), 2)
                self.assertLessEqual(len(sols), 8)
            else:
                self.assertEqual(len(sols), 0)
                self.assertFalse(man["is_satisfiable"])
                # At W=3, UNSAT is locally GAC-consistent so naive local checks fail!
                self.assertFalse(man["gac_detects_unsat_alone"])
                self.assertEqual(man["gac_surviving_candidates"], 24)

    # ------------------------------------------------------------------
    # 4. Independent Oracle Strict Hard Floor & Zero Leakage
    # ------------------------------------------------------------------
    def test_independent_oracle_hard_floor_and_zero_leakage(self):
        pub, man = sce.generate_stagecraft_puzzle(
            self.kr, "train", 9, structure_id="jacobean_alchemist", G=6, T=2, K=4, W=3, target_ambiguity="unique"
        )
        # Zero private solution fields leaked into public_puzzle
        s_pub = json.dumps(pub)
        for forbidden in ("exact_solution_count", "solutions", "planted", "root_index", "is_satisfiable"):
            self.assertNotIn(forbidden, s_pub)

        sol = man["solutions"][0]
        ver_ok = sce.StagecraftOracle.verify(pub, sol)
        self.assertTrue(ver_ok["hard_floor_pass"])
        self.assertGreater(ver_ok["verified_staging_quality"], 0.5)
        self.assertEqual(ver_ok["violated_constraints"], [])

        # Perturbing ONE gate breaks hard floor -> quality strictly 0.0!
        bad = list(sol)
        bad[2] = (bad[2] + 1) % pub["K"]
        ver_bad = sce.StagecraftOracle.verify(pub, bad)
        self.assertFalse(ver_bad["hard_floor_pass"])
        self.assertEqual(ver_bad["verified_staging_quality"], 0.0)
        self.assertGreaterEqual(len(ver_bad["violated_constraints"]), 1)

        # False UNSAT on a satisfiable puzzle fails hard floor!
        ver_false_unsat = sce.StagecraftOracle.verify(pub, "UNSAT")
        self.assertFalse(ver_false_unsat["hard_floor_pass"])
        self.assertEqual(ver_false_unsat["verified_staging_quality"], 0.0)

        # True UNSAT passes hard floor!
        pub_u, _ = sce.generate_stagecraft_puzzle(
            self.kr, "fresh_transfer", 10, structure_id="red_proscenium", G=6, T=2, K=4, W=3, target_ambiguity="unsat"
        )
        ver_true_unsat = sce.StagecraftOracle.verify(pub_u, "UNSAT")
        self.assertTrue(ver_true_unsat["hard_floor_pass"])

    # ------------------------------------------------------------------
    # 5. Distinct Fresh-Structure Transfer Topologies (Not Actor Renaming!)
    # ------------------------------------------------------------------
    def test_train_and_fresh_structures_have_distinct_graph_topologies(self):
        topos = {}
        for sid in sce.STORY_STRUCTURES:
            scopes = sce._build_structure_scopes(sid, G=6, W=2)
            # Compute sorted degree sequence + normalized edge set as structural fingerprint
            edges = set()
            for sc in scopes:
                for i in range(len(sc)):
                    for j in range(i + 1, len(sc)):
                        edges.add((sc[i], sc[j]))
            topos[sid] = frozenset(edges)
        # All 4 story structures must have pairwise distinct constraint graph topologies!
        self.assertEqual(len(set(topos.values())), 4)
        # Disjoint casts, props, and secrets between train and fresh_transfer structures
        train_cast = {c for sid in sce.TRAIN_STRUCTURES for c in sce.STORY_STRUCTURES[sid]["cast"]}
        fresh_cast = {c for sid in sce.FRESH_TRANSFER_STRUCTURES for c in sce.STORY_STRUCTURES[sid]["cast"]}
        self.assertTrue(train_cast.isdisjoint(fresh_cast))

    # ------------------------------------------------------------------
    # 6. Counterfactual Mid-Production Repair (Repairable Min-Edit & Impossible UNSAT)
    # ------------------------------------------------------------------
    def test_counterfactual_mid_production_repair_and_immutability(self):
        pub, man = sce.generate_stagecraft_puzzle(
            self.kr, "fresh_transfer", 31, structure_id="red_proscenium", G=6, T=2, K=4, W=3, target_ambiguity="unique"
        )
        rk = self.kr.derive_root_key("fresh_transfer", 931)

        # Repairable disruption: past gates locked, original trajectory invalid, BLC finds exact min-edit repair!
        rpub, rman = sce.generate_counterfactual_repair_task(pub, man, rk, expect_repairable=True)
        self.assertTrue(rman["repair_possible"])
        self.assertFalse(sce.StagecraftOracle.verify(rpub, rman["base_trajectory"])["hard_floor_pass"])

        blc = sce.solve_stagecraft(rpub, "BLC_hybrid_lattice_controller")
        ver = sce.StagecraftOracle.verify(rpub, blc["proposal"])
        self.assertTrue(ver["hard_floor_pass"])
        cut = rman["cut_gate"]
        self.assertEqual(blc["proposal"][:cut], rman["base_trajectory"][:cut])
        dist = sum(1 for g in range(cut, rpub["G"]) if blc["proposal"][g] != rman["base_trajectory"][g])
        self.assertEqual(dist, rman["min_hamming_distance"])

        # Attempting to alter an immutable performed past gate fails oracle legality!
        tampered = list(blc["proposal"])
        tampered[0] = (tampered[0] + 1) % rpub["K"]
        self.assertFalse(sce.StagecraftOracle.verify(rpub, tampered)["hard_floor_pass"])

        # Impossible disruption: BLC certifies UNSAT!
        rpub_imp, rman_imp = sce.generate_counterfactual_repair_task(pub, man, rk, expect_repairable=False)
        self.assertFalse(rman_imp["repair_possible"])
        blc_imp = sce.solve_stagecraft(rpub_imp, "BLC_hybrid_lattice_controller")
        self.assertEqual(blc_imp["proposal"], "UNSAT")
        self.assertTrue(sce.StagecraftOracle.verify(rpub_imp, blc_imp["proposal"])["hard_floor_pass"])

    # ------------------------------------------------------------------
    # 7. Cryptographic Sealed Confirmation Firewall (HMAC-SHA256)
    # ------------------------------------------------------------------
    def test_cryptographic_sealed_confirm_firewall(self):
        with self.assertRaises(PermissionError):
            self.kr.derive_root_key("sealed_confirm", 0)
        with self.assertRaises(PermissionError):
            self.kr.derive_root_key("sealed_confirm", 0, unseal_attestation={"approved": True})
        with self.assertRaises(PermissionError):
            self.kr.derive_root_key(
                "sealed_confirm", 0,
                unseal_attestation={"frozen_model_hash": "m", "frozen_prompt_hash": "p", "hmac_signature": "00" * 32},
            )
        att = self.kr.sign_unseal_attestation("sha256:stagecraft-m1", "sha256:stagecraft-p1")
        self.assertEqual(len(self.kr.derive_root_key("sealed_confirm", 0, unseal_attestation=att)), 32)

    # ------------------------------------------------------------------
    # 8. MAM-02 Scorecard & Width-Scaling Frontier Receipts
    # ------------------------------------------------------------------
    def test_mam02_receipt_width_scaling_and_solver_separation(self):
        rec = self.mam_receipt
        self.assertEqual(rec["scorer"], "MAM-02")
        self.assertEqual(rec["evidence_class"], "algorithmic_reference_baseline_not_neural")

        # Exact primal treewidth & strictly rising BLC search frontier as W = 1 -> 2 -> 3 -> 4 at fixed G=6, T=2, K=4!
        bts = []
        for W in (1, 2, 3, 4):
            cell = rec["width_scaling_fixed_G6_T2_K4"][f"W{W}"]
            self.assertEqual(cell["exact_measured_treewidth"], W)
            self.assertEqual(cell["solvers"]["BLC_hybrid_lattice_controller"]["hard_floor_sat_rate"], 1.0)
            self.assertLess(cell["solvers"]["SHORTCUT_first_candidate"]["hard_floor_sat_rate"], 0.15)
            bts.append(cell["solvers"]["BLC_hybrid_lattice_controller"]["mean_backtracks_or_revisions"])
        self.assertTrue(bts[0] < bts[1] < bts[2] < bts[3], f"BLC backtracks not strictly increasing with W: {bts}")

        # LDT shines on W1 (>0.65) and drops on W3/W4 (<0.20)
        self.assertGreater(rec["width_scaling_fixed_G6_T2_K4"]["W1"]["solvers"]["LDT_lattice_deduction"]["hard_floor_sat_rate"], 0.65)
        self.assertLess(rec["width_scaling_fixed_G6_T2_K4"]["W3"]["solvers"]["LDT_lattice_deduction"]["hard_floor_sat_rate"], 0.20)

        # MAM-02 composite ordering: BLC strictly outperforms all baselines & shortcut is crushed
        sc = rec["mam02_scorecard"]
        blc_c = sc["BLC_hybrid_lattice_controller"]["mam02_composite_score"]
        self.assertGreater(blc_c, 0.90)
        self.assertLess(sc["SHORTCUT_first_candidate"]["mam02_composite_score"], 0.10)
        for other in ("TRM_recursive_heuristic", "LDT_lattice_deduction", "EBR_energy_descent"):
            self.assertGreater(blc_c, sc[other]["mam02_composite_score"] + 0.50)


if __name__ == "__main__":
    unittest.main()
