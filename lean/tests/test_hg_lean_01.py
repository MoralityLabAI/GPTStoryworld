import hashlib
import json
import os
import pathlib
import subprocess
import unittest
from fractions import Fraction

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
LEAN_DIR = REPO_ROOT / "lean"
REPORT_DIR = LEAN_DIR / "reports" / "hg_lean_01"


def _lean_env() -> dict:
    env = os.environ.copy()
    elan_bin = pathlib.Path.home() / ".elan" / "bin"
    if elan_bin.exists():
        env["PATH"] = str(elan_bin) + os.pathsep + env.get("PATH", "")
    return env


class TestHgLean01(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt_path = REPORT_DIR / "hg_lean_01_receipt.json"
        cls.certs_path = REPORT_DIR / "fresh_r1_r5_certificates.json"
        cls.evals_path = REPORT_DIR / "fresh_r1_r5_evals.jsonl"
        cls.report_path = REPORT_DIR / "HG_LEAN_01_REPORT.md"
        cls.receipt = json.loads(cls.receipt_path.read_text(encoding="utf-8"))
        cls.certs = json.loads(cls.certs_path.read_text(encoding="utf-8"))

    def test_axiom_audit_zero_sorry_zero_native_decide(self):
        proc = subprocess.run(
            ["lake", "env", "lean", "StoryworldLean/AxiomAudit.lean"],
            cwd=str(LEAN_DIR),
            env=_lean_env(),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr + "\n" + proc.stdout)
        out = proc.stdout + "\n" + proc.stderr
        for forbidden in ("sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"):
            self.assertNotIn(forbidden, out, f"Forbidden axiom {forbidden} found!")
        for thm in (
            "StoryworldLean.hidden_state_noninterference",
            "StoryworldLean.epistemic_reachability_separation_witness",
            "StoryworldLean.swEpistemicCounterexample_separation",
            "StoryworldLean.verifyOptionReachableLegalFlip_sound",
            "StoryworldLean.illegalFlipCounterexample_legal_fails",
            "StoryworldLean.bayesUpdate_sum_one",
            "StoryworldLean.bayesUpdate_comm",
            "StoryworldLean.dedupBySourceRoot_duplicate_invariant",
            "StoryworldLean.filterRetracted_slot_noninterference",
            "StoryworldLean.tshg03_correlation_bug_exact_21_64",
            "StoryworldLean.tshg03_twin_regime0_matched_posterior",
            "StoryworldLean.tshg03_twin_regime1_matched_posterior",
            "StoryworldLean.tshg03_third_order_belief_hierarchy_and_isolation",
            "StoryworldLean.exact_compactification_zero_value_loss",
            "StoryworldLean.approx_compactification_value_loss_bound",
            "StoryworldLean.greedy_quotient_policy_regret_bound",
            "StoryworldLean.pp2_kite_projection_sound",
            "StoryworldLean.pp2_strategic_summary_fixtures_certified",
        ):
            self.assertIn(thm, out, f"Missing audited theorem {thm}")

    def test_generated_certificates_module_kernel_verified(self):
        proc = subprocess.run(
            ["lake", "env", "lean", "Examples/HgLean01Certificates.lean"],
            cwd=str(LEAN_DIR),
            env=_lean_env(),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr + "\n" + proc.stdout)
        out = proc.stdout + "\n" + proc.stderr
        for forbidden in ("sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"):
            self.assertNotIn(forbidden, out)
        for cert_name in (
            "cert_epistemic_reachability_gap",
            "cert_reached_legal_flip_holds",
            "cert_tshg03_exact_21_64",
            "cert_cairo_dispatch_one_dedup_vs_naive",
            "cert_pp2_pilot_game_and_kite",
            "cert_echo_quotient_zero_value_loss",
        ):
            self.assertIn(cert_name, out)

    def test_tshg03_cairo_pp2_exact_replay_parity(self):
        r = self.receipt
        self.assertEqual(r["hardware"], "cpu_only")
        self.assertEqual(r["pinned_commits"]["storyworld_lean_base"], "87678a0c3ce9f94d539c12b18ab189c74f655b2e")
        self.assertEqual(r["pinned_commits"]["tshg03_pp2_cairo_base"], "acda4eb9f0fd9025ca277b0d91084239aa36c950")

        tshg = r["replays"]["tshg03"]
        self.assertTrue(tshg["committed_ladder_exact_parity"])
        self.assertTrue(tshg["committed_twins_exact_parity"])
        self.assertTrue(tshg["lean_bayes_replay"]["exact_rational_parity"])
        self.assertEqual(tshg["lean_bayes_replay"]["cases_total"], 100)
        self.assertEqual(tshg["lean_bayes_replay"]["cases_matched"], 100)

        auth = tshg["principal_auth_and_reached_legal_flips"]["auth_checks"]
        self.assertTrue(auth["missing_agent_rejected"])
        self.assertTrue(auth["wrong_agent_rejected"])
        self.assertTrue(auth["illegal_option_rejected"])
        self.assertGreater(tshg["principal_auth_and_reached_legal_flips"]["reached_legal_flip_options"], 10)
        self.assertGreater(tshg["principal_auth_and_reached_legal_flips"]["reverified_witness_count"], 10)

        cairo = r["replays"]["cairo"]
        self.assertEqual(cairo["secret_witnesses_matched"], cairo["secret_witnesses_total"])
        self.assertGreaterEqual(cairo["secret_witnesses_total"], 4)
        self.assertTrue(cairo["lean_bayes_replay"]["exact_rational_parity"])
        self.assertGreaterEqual(len(cairo["dispatch_one_naive_drift_counterexamples"]), 1)
        self.assertGreater(cairo["reached_legal_flips"]["reached_legal_flip_options"], 0)

        pp2 = r["replays"]["pp2"]
        self.assertTrue(pp2["committed_summary_parity"])
        self.assertEqual(pp2["pilot_kite_projections"], 577)
        self.assertEqual(pp2["lean_pp2_replay"]["cases_total"], 99)
        self.assertEqual(pp2["lean_pp2_replay"]["cases_matched"], 99)
        self.assertTrue(pp2["lean_pp2_replay"]["exact_rational_parity"])

    def test_compactification_bounds_and_cost_reduction(self):
        comp = self.receipt["compactification"]
        self.assertTrue(comp["all_lean_bounds_verified"])
        self.assertGreaterEqual(comp["benchmarks_count"], 6)
        exact_cases = [b for b in comp["benchmarks"] if b["mode"] == "exact_bisimulation"]
        approx_cases = [b for b in comp["benchmarks"] if b["mode"].startswith("approx_")]
        self.assertGreaterEqual(len(exact_cases), 4)
        self.assertGreaterEqual(len(approx_cases), 3)

        for b in exact_cases:
            self.assertEqual(b["empirical_max_value_loss"], "0/1")
            self.assertEqual(b["certified_value_loss_bound"], "0/1")
            self.assertEqual(b["greedy_policy_regret"], "0/1")
            self.assertGreater(b["state_reduction_pct"], 50.0)
            self.assertGreater(b["verifier_op_reduction_pct"], 50.0)

        for b in approx_cases:
            emp = Fraction(b["empirical_max_value_loss"])
            bnd = Fraction(b["certified_value_loss_bound"])
            reg = Fraction(b["greedy_policy_regret"])
            reg_bnd = Fraction(b["greedy_regret_certified_bound"])
            self.assertLessEqual(emp, bnd)
            self.assertLessEqual(reg, reg_bnd)
            self.assertLess(b["quotient_states"], b["full_states"])

    def test_fresh_root_disjoint_evals_and_uncertainty(self):
        fresh = self.receipt["fresh_root_disjoint_evals"]
        self.assertEqual(fresh["cluster_overlap_with_dev_pilot"], 0)
        self.assertFalse(fresh["sealed_confirm_touched"])
        self.assertEqual(fresh["fresh_episodes_exported"], 640)
        self.assertEqual(fresh["lean_fresh_replay"]["cases_total"], 50)
        self.assertEqual(fresh["lean_fresh_replay"]["cases_matched"], 50)

        rows = [json.loads(line) for line in self.evals_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        self.assertEqual(len(rows), 640)
        r5_rows = [row for row in rows if row["rung"] == "R5_multihop_hyperedge_cascade"]
        self.assertEqual(len(r5_rows), 128)
        r5_abstain_rate = sum(1 for row in r5_rows if row["exact_bayes_abstained"]) / len(r5_rows)
        self.assertGreater(r5_abstain_rate, 0.20)
        self.assertLess(r5_abstain_rate, 0.55)

        tw = fresh["fresh_twins_summary"]
        self.assertEqual(tw["total_twin_instances"], 256)
        self.assertEqual(tw["exact_joint_bayes_acc"], 1.0)
        self.assertEqual(tw["channel_mode_shortcut_acc"], 0.5)
        for cell in ("shared_JOINT", "shared_SOLO", "private_JOINT", "private_SOLO"):
            self.assertEqual(tw["contingency"][cell], 64)

    def test_artifact_hashes_and_zero_local_path_leaks(self):
        for art in self.receipt["artifacts"].values():
            p = REPO_ROOT / art["relpath"]
            self.assertTrue(p.exists(), f"Missing artifact {art['relpath']}")
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), art["sha256"])

        for p in (self.receipt_path, self.certs_path, self.evals_path, self.report_path,
                  LEAN_DIR / "Examples" / "HgLean01Certificates.lean"):
            txt = p.read_text(encoding="utf-8")
            for forbidden in ("C:\\Users\\", "C:/Users/", "C:\\projects\\", "C:/projects/", "hf_", "ghp_"):
                self.assertNotIn(forbidden, txt, f"Path/secret leak {forbidden!r} in {p.name}")


if __name__ == "__main__":
    unittest.main()
