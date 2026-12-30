# StoryworldLean — Lean 4 Formalization of GPTStoryworld Hilbert/Metric Geometry, Standards & Thoroughness

Zero-dependency Lean 4 (`v4.35.0`) formal verification library and storyworld-to-Lean proof generator for **GPTStoryworld / SweepWeave 0.1.9**.

Every core theorem is **100% kernel-verified** (zero `sorry`, zero `native_decide`, zero custom axioms — verified by `StoryworldLean/AxiomAudit.lean`).

## Package Architecture

| Module | Contents |
| :--- | :--- |
| [StoryworldLean/ExactRat.lean](StoryworldLean/ExactRat.lean) | Exact `SCALE = 10000` fixed-point `Int` arithmetic, `iabs`, `clampB`, `mulScaled`, transparent exact rationals `Q`, and Storytron asymptotic Nudge boundedness (`Q.nudgeAsym_in_bounds`). |
| [StoryworldLean/HilbertMetric.lean](StoryworldLean/HilbertMetric.lean) | Weighted Hilbert space `Vec d`, Lagrange identity, Cauchy–Schwarz, Parallelogram law, Polarization, Pythagorean theorem, Dirac/L1/L∞ metric axioms & norm sandwiches, DAG trajectory Lipschitz bounds, **HG-01** Clifford 2-generator identity (`HG-2`), tensor kernel (`HG-1`), inverse Voronoi halfspaces (`HG-01/T1`), rank obstruction (`HG-01/T2`), projection margin (`HG-01/T3`), and 9D Hilbert pathing basis. |
| [StoryworldLean/SweepWeave.lean](StoryworldLean/SweepWeave.lean) | Full SweepWeave 0.1.9 script AST (`NumExpr`, `BoolExpr`), operational semantics (explicit consequences + `"wild"` spool routing), `stepExec_preserves_inBounds`, `runTrace_preserves_inBounds`, **HGW-03** bounded inclination theorem (`hgw03_bounded_inclination`), and sound interval abstract interpretation (`evalNumInterval_sound`, `evalBoolInterval_sound`). |
| [StoryworldLean/Standards.lean](StoryworldLean/Standards.lean) | Formal GPTStoryworld skills & standards: First-Pass Zero-Defect (`antiSoftlock_guarantees_legal_option`), Production Floor density, `ThoroughnessConfig`, **EvalMath** 95/95 nonparametric sham sample-size theorem (`N = 59` exact sharp floor), and **EVAL-REV-01** Brier orthogonal decomposition. |
| [StoryworldLean/Thoroughness.lean](StoryworldLean/Thoroughness.lean) | Formal definitions, decidable checkers, soundness theorems, and metric-obstruction refutation theorems for all 4 thoroughness checks (`EncounterMetricAttainable`, `GatedOptionAttainable`, `OptionDecisionRelevant`, **`OptionReachableLegalFlip`** for reached-legal reaction flips + illegal-flip counterexample, `effectsProportionate_uniform_bound`, `checkSoundEnclosure_sound`, `verifyFullThoroughness_sound`). |
| [StoryworldLean/EpistemicAuth.lean](StoryworldLean/EpistemicAuth.lean) | **HG-LEAN-01:** Mandatory principal authorization (`AuthStoryworld`, `stepAuthorized` rejecting `MISSING_AGENT_ID`, `UNAUTHORIZED_AGENT`, `ILLEGAL_OPTION` fail-closed), private observation histories, information-set-consistent policies, and universal hidden-state noninterference (`hidden_state_noninterference`, `randomized_policy_noninterference`, `authorizedPackets_append_unauthorized`, `multi_turn_history_noninterference`). |
| [StoryworldLean/EpistemicReachability.lean](StoryworldLean/EpistemicReachability.lean) | **HG-LEAN-01:** Formal three-way separation of `OmniscientPathReachable`, `PosProbPolicyReachable`, and `GuaranteedPolicyReachable`, general noninterference obstruction theorem, and kernel-checked counterexamples (`epistemicTwinGapGame`, `partialSupportGapGame`, `swEpistemicCounterexample`). |
| [StoryworldLean/BayesianHypergame.lean](StoryworldLean/BayesianHypergame.lean) | **HG-LEAN-01:** Exact rational Bayesian inference coherence (`bayesUpdate_sum_one`, `bayesUpdate_nonneg`, `bayesUpdate_comm`, `bayesUpdate_uninformative_id`), provenance deduplication (`dedupBySourceRoot_duplicate_invariant`, `echo_double_counting_flips_decision`), slot retraction noninterference, pointer-graph distractor noninterference, 1st/2nd/3rd-order belief hierarchy (`1/2 < b3 < b2 < b1`) & zero `(j,k)` leakage, and exact correlated joint expected utility (`tshg03_correlation_bug_exact_21_64`, matched-posterior twins Regimes 0 & 1). |
| [StoryworldLean/Compactification.lean](StoryworldLean/Compactification.lean) | **HG-LEAN-01:** Finite-horizon history/epistemic MDP exact compactification quotient (`exact_compactification_zero_value_loss`), approximate ε-bisimulation value-loss bound (`approx_compactification_value_loss_bound`), greedy quotient policy regret bound (`greedy_quotient_policy_regret_bound`, `2·ε_Q`), and **PP2-BAL-02** strategic reduction & KITE projection soundness (`pp2_kite_projection_sound`, `pp2_strategic_summary_fixtures_certified`). |
| [StoryworldLean/Codec.lean](StoryworldLean/Codec.lean) | Linear-time prefix-token parser for compact `.swlean` bundles used by the native `storyworld_check` binary on 100–300+ encounter epics. |
| [StoryworldLean/AxiomAudit.lean](StoryworldLean/AxiomAudit.lean) | `#print axioms` verification harness certifying zero `sorryAx`, zero `native_decide`, and zero custom axioms across **80 flagship theorems** (39 Hilbert/Thoroughness + 41 HG-LEAN-01). |
| [../tools/lean_storyworld_generator.py](../tools/lean_storyworld_generator.py) | Storyworld JSON → Lean 4 generator, metric witness synthesizer, sound DAG enclosure builder, and multi-mode (`kernel` / `compiled` / `native`) verifier CLI. |
| [../tools/hg_lean_01_replay.py](../tools/hg_lean_01_replay.py) | **HG-LEAN-01** CPU-only replay & export harness: replays actual TS-HG-03, Cairo, and PP2 fixtures against Python/Node & Lean 4, runs Lean 4 compactification & verifier-cost benchmarks, and exports fresh root-disjoint R1–R5 evals & certificates. |
| [../tools/run_lean_corpus_audit.py](../tools/run_lean_corpus_audit.py) | Batch Lean 4 verification harness across repository storyworlds. |

## Quick Start

```bash
# Build the Lean 4 library and native storyworld_check binary
cd lean && lake build

# Verify zero sorry / zero custom axioms
cd lean && lake env lean StoryworldLean/AxiomAudit.lean

# Generate & formally verify any SweepWeave 0.1.9 storyworld JSON
cd ..
PYTHONIOENCODING=utf-8 python tools/lean_storyworld_generator.py \
  InkyWorlds/hat-that-held-the-moon/storyworld.json \
  --out-lean lean/Examples/HatHeldMoon.lean \
  --out-json lean/reports/hat_held_moon_audit.json \
  --out-md lean/reports/hat_held_moon_report.md

# Run synthetic pass + adversarial defect kernel test suite
PYTHONIOENCODING=utf-8 python -m unittest discover -s lean/tests -p "test_*.py" -v
```

## Checked-In Generated Examples & Corpus Report

- [Examples/CalibratedMeridian.lean](Examples/CalibratedMeridian.lean) — Calibrated 3-layer (`actual`/`p1`/`p2`) reference storyworld with `Absolute Value` secret gate passing all 4 checks (`master_thoroughness_certified`) in Lean 4's kernel (`~2.5s`).
- [Examples/HatHeldMoon.lean](Examples/HatHeldMoon.lean) — Real published 20-encounter storyworld (`InkyWorlds/hat-that-held-the-moon/storyworld.json`) passing all 4 thoroughness checks in Lean 4's kernel (`~10s`).
- [Examples/FifthTestimonyP2.lean](Examples/FifthTestimonyP2.lean) — Real `p1`/`p2` murder mystery where Lean 4's kernel diagnoses decision-inert inclination dominance (`r3` dominating `r1`/`r2`) and 3 resulting unattainable endings (`~23s`).
- [Examples/HgLean01Certificates.lean](Examples/HgLean01Certificates.lean) — **HG-LEAN-01** kernel-verified certificates covering epistemic reachability separation, reached-legal reaction flips, TS-HG-03 `21/64` & matched-posterior twins, Cairo `"dispatch-one"` deduplication drift, PP2 pilot game certification, and exact 4→2 bisimulation zero-value-loss compactification.
- [reports/CORPUS_AUDIT_REPORT.md](reports/CORPUS_AUDIT_REPORT.md) — Full multi-world Lean verification report across repository storyworlds (6 to 300 encounters).
- [reports/hg_lean_01/HG_LEAN_01_REPORT.md](reports/hg_lean_01/HG_LEAN_01_REPORT.md) — Full **HG-LEAN-01** certified epistemic attainability, hypergame replay parity, compactification verifier-cost reduction, and fresh root-disjoint R1–R5 evaluation report + machine-readable receipts (`hg_lean_01_receipt.json`, `fresh_r1_r5_evals.jsonl`, `fresh_r1_r5_certificates.json`).
