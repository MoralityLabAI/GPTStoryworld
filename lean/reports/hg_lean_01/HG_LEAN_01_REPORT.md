# HG-LEAN-01 — Certified Epistemic Attainability & Hypergame Strategy

- **Base `StoryworldLean` commit:** `87678a0c3ce9f94d539c12b18ab189c74f655b2e`
- **Base `TS-HG-03` / `PP2` / `Cairo` commit:** `acda4eb9f0fd9025ca277b0d91084239aa36c950`
- **Execution hardware:** CPU-only (Lean 4 `v4.35.0` zero-dependency kernel + native `storyworld_check` + Python 3 + Node.js)
- **Evidence class (algorithmic baselines):** `algorithmic_filtration_reference_not_neural`
- **Sealed split integrity:** `sealed_confirm` untouched (`sealed_confirm_touched = false`)

## 1. Formal Verification Architecture (80 Kernel-Audited Theorems, 0 `sorry`, 0 `native_decide`, 0 Custom Axioms)

| Lean 4 Module | Formalized Guarantees | Flagship Theorems |
|---|---|---|
| `StoryworldLean/EpistemicAuth.lean` | Mandatory principal authorization (`MISSING_AGENT_ID`, `UNAUTHORIZED_AGENT`, `ILLEGAL_OPTION`), private observation packets, information-set policies, hidden-state noninterference | `stepAuthorized_missing_principal_rejected`, `stepAuthorized_wrong_principal_rejected`, `stepAuthorized_err_preserves_state`, `hidden_state_noninterference`, `randomized_policy_noninterference`, `authorizedPackets_append_unauthorized`, `multi_turn_history_noninterference` |
| `StoryworldLean/EpistemicReachability.lean` | Three-way separation of `OmniscientPathReachable`, `PosProbPolicyReachable`, and `GuaranteedPolicyReachable` + checked counterexamples | `guaranteed_implies_omniscient`, `guaranteed_implies_posProb`, `noninterference_obstruction_to_guarantee`, `epistemic_reachability_separation_witness`, `partialSupportGap_not_omniscient`, `swEpistemicCounterexample_separation` |
| `StoryworldLean/Thoroughness.lean` | Extended reaction-flip witnesses to reached states where the same option is actually legal (`OptionReachableLegalFlip`) + illegal-flip counterexample | `verifyOptionReachableLegalFlip_sound`, `illegalFlipCounterexample_weak_holds`, `illegalFlipCounterexample_legal_fails` |
| `StoryworldLean/BayesianHypergame.lean` | Exact rational Bayes coherence, provenance deduplication, slot retraction, pointer-graph distractor noninterference, 1st/2nd/3rd-order beliefs, exact joint EU (`21/64` fix) | `bayesUpdate_sum_one`, `bayesUpdate_nonneg`, `bayesUpdate_comm`, `bayesUpdate_uninformative_id`, `dedupBySourceRoot_duplicate_invariant`, `filterRetracted_slot_noninterference`, `echo_double_counting_flips_decision`, `pointerGraph_distractor_noninterference`, `tshg03_correlation_bug_exact_21_64`, `tshg03_twin_regime0_matched_posterior`, `tshg03_twin_regime1_matched_posterior`, `tshg03_third_order_belief_hierarchy_and_isolation` |
| `StoryworldLean/Compactification.lean` | Certified exact bisimulation quotient (zero value loss), approximate ε-bisimulation value-loss bound, greedy policy regret bound (`2 ε_Q`), PP2 KITE projection soundness | `exact_compactification_zero_value_loss`, `approx_compactification_value_loss_bound`, `greedy_quotient_policy_regret_bound`, `pp2_kite_projection_sound`, `pp2_strategic_summary_fixtures_certified` |

## 2. Exact Replay Parity Against Actual TS-HG-03, Cairo, and PP2 Fixtures

| Suite | Engine Pair | Cases Verified | Exact Parity | Key Findings |
|---|---|---:|---:|---|
| **TS-HG-03 Filtration (`dev_pilot`)** | Python `ExactRationalFiltration` vs Lean 4 `exactFiltration` (1024-state) | 100 (20×5 rungs) + 640 ladder + 256 twins | **100/100 (100%)** | Committed 128×5 ladder parity=True, twins 64/64/64/64 parity=True; auth checks all fail-closed |
| **TS-HG-03 Reached-Legal Flips** | Python `HypergameStoryworldBridge` (authorized 7-agent replay) | 220 runs (131 encs) | **54 options** | 25 witnesses independently re-verified; 0 illegal-only flips rejected |
| **Cairo Hyperworld (`HGW-02/03`)** | Python `CairoHyperworld` vs Lean 4 `exactFiltration` (1024-state) | 48 marginals + 4 secret witnesses | **48/48 (100%)** | All 4/4 secret endings matched; `4` reached-legal flip options; `dispatch-one` naive double-counting drift preserved |
| **PP2-BAL-02 Strategic Reduction** | Node `strategic.mjs` (`acda4eb9` reader) vs Lean 4 `certifyPP2EpsNash` | 99 (3 unit + 96 pilot) | **99/99 (100%)** | Exact parity on all 96 pilot games & 577 KITE projections; KITE lemma formally proved |
| **Fresh Root-Disjoint R1–R5 Evals** | Python vs Lean 4 `exactFiltration` (`HG-LEAN-01-FRESH-ROOT-DISJOINT-2026`) | 50 Lean + 640 JSONL + 256 twins | **50/50 (100%)** | **0** cluster overlap with `TS-HG-03-DEV-PILOT-ONLY`; R5 abstention & uncertainty preserved |

## 3. Certified Compactification Quotient & Verifier-Cost Reduction

Directly answering **how much subjective game state a small agent must retain to make the right decisions**:

| Benchmark | Mode | Full States → Quot States | State Red. | Bits (`log₂`) | Full Ops → Quot Ops | Verifier Op Red. | Lean Wall-Clock (`µs`) | Empirical Max Loss | Certified Lean Bound | Greedy Regret | Bound OK |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `tshg03_r2_echo_exact` | `exact_bisimulation` | 982 → 31 | **96.84%** (31.68×) | 9.94 → **4.95** | 52857 → 1029 | **98.05%** | 16238 → **249** (65.21×) | `0/1` | `0/1` | `0/1` | True |
| `tshg03_r4_retracted_distractor_exact` | `exact_bisimulation` | 1366 → 16 | **98.83%** (85.38×) | 10.42 → **4.0** | 79866 → 612 | **99.23%** | 25951 → **136** (190.82×) | `0/1` | `0/1` | `0/1` | True |
| `tshg03_r5_exact` | `exact_bisimulation` | 136 → 49 | **63.97%** (2.78×) | 7.09 → **5.61** | 7848 → 2256 | **71.25%** | 2193 → **511** (4.29×) | `0/1` | `0/1` | `0/1` | True |
| `tshg03_r5_approx_10bins` | `approx_belief_grid_10` | 136 → 37 | **72.79%** (3.68×) | 7.09 → **5.21** | 7848 → 1560 | **80.12%** | 2551 → **418** (6.1×) | `277/988` | `397/20` | `0/1` | True |
| `tshg03_r5_approx_4bins` | `approx_belief_grid_4` | 136 → 27 | **80.15%** (5.04×) | 7.09 → **4.75** | 7848 → 1032 | **86.85%** | 1871 → **251** (7.45×) | `23545/26182` | `9987/323` | `0/1` | True |
| `cairo_7turn_exact` | `exact_bisimulation` | 132 → 60 | **54.55%** (2.2×) | 7.04 → **5.91** | 7752 → 3264 | **57.89%** | 1936 → **804** (2.41×) | `0/1` | `0/1` | `0/1` | True |
| `cairo_7turn_approx_6bins` | `approx_belief_grid_6` | 132 → 28 | **78.79%** (4.71×) | 7.04 → **4.81** | 7752 → 1296 | **83.28%** | 1819 → **385** (4.72×) | `47520/97567` | `3500240/97567` | `0/1` | True |

### Research Takeaway: Minimal Sufficient Subjective Game State

1. **Exact zero-loss compression eliminates nuisance history exponentially:** Provenance echoes (`tshg03_r2_echo_exact`), retracted decoys and off-path distractor routing bits (`tshg03_r4_retracted_distractor_exact`), and repeated Cairo dispatches (`cairo_7turn_exact`) collapse dramatically under exact bisimulation with **provably zero (`0/1`) value loss**.
2. **What cannot be discarded without value loss:** Cross-agent information-set structure (2nd/3rd-order beliefs distinguishing matched-posterior twins) and active provenance-deduplicated sufficient statistics. Discarding higher-order beliefs collapses accuracy on de-confounded twins to **50.0%** (random chance); discarding exact `(C, X)` correlation causes a provable **`21/64`** expected-utility bias.
3. **Approximate belief-grid compactification trades bounded regret for further state shrinkage:** Coarsening the belief sufficient statistic to 10 or 4 bins cuts state count even further while Lean 4 formally certifies `|V(s) - Ṽ(q(s))| ≤ ε_0 + H·(ε_r + ε_T·M)` and greedy policy regret `≤ 2·ε_Q`.

## 4. Fresh Root-Disjoint R1–R5 Evaluation Ladder (128 Independent Roots × 5 Rungs)

- **Namespace:** `HG-LEAN-01-FRESH-ROOT-DISJOINT-2026` (cluster overlap with `TS-HG-03-DEV-PILOT-ONLY`: **0**)
- **De-confounded fresh twins (256 instances):** exact joint Bayes = **100.0%**, channel-mode shortcut = **50.0%**, contingency = `{'private_JOINT': 64, 'private_SOLO': 64, 'shared_JOINT': 64, 'shared_SOLO': 64}`

| Rung | P4 Exact Acc | P4 Coverage | P4 Abstention | P4 Selective Truth Acc | P4 Truth Brier | Last-Packet Shortcut | Global-Invert Shortcut | Strongest-Witness Shortcut |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1_direct_marginal` | **1.0000** | 1.0000 | 0.0000 | 0.8828 | 0.103516 | 0.8047 | 1.0000 | 1.0000 |
| `R2_provenance_dedup` | **1.0000** | 1.0000 | 0.0000 | 0.9141 | 0.070833 | 0.7422 | 1.0000 | 0.8203 |
| `R3_p2_xor_coalition` | **1.0000** | 1.0000 | 0.0000 | 0.8281 | 0.144531 | 0.4688 | 0.5156 | 1.0000 |
| `R4_delayed_revision_causal_twin` | **1.0000** | 1.0000 | 0.0000 | 0.8047 | 0.157715 | 0.4688 | 0.4766 | 1.0000 |
| `R5_multihop_hyperedge_cascade` | **1.0000** | 0.5703 | 0.4297 | 0.8904 | 0.150978 | 0.3672 | 0.4766 | 0.5703 |

## 5. Preserved Counterexamples

1. **Epistemic Reachability Gap (`epistemicTwinGapGame` & `swEpistemicCounterexample`):** Omniscient path reachability holds (`100%`), positive-probability policy reachability holds (`1/2`), yet guaranteed policy reachability provably fails via hidden-state noninterference.
2. **Omniscient vs Positive-Probability Incomparability (`partialSupportGapGame`):** World `2` has no reaching path (`¬Omniscient`), yet policy `π ≡ 0` reaches with probability `1/3 > 0` (`PosProb ∧ ¬Omniscient ∧ ¬Guaranteed`).
3. **Illegal-State Reaction Flip (`illegalFlipCounterexampleWorld`):** Weak `OptionReachableDecisionRelevant` holds across `[0]` and `[1]`, but option 0 is illegal at `[1]` and constant across all legal reached states (`¬OptionReachableLegalFlip`).
4. **Factorized Joint EU Bias (`tshg03_correlation_bug_exact_21_64`):** Exact joint EU = `45/32`, naive factorized EU = `69/64`, exact bias = `21/64`.
5. **Provenance Echo Attack (`echo_double_counting_flips_decision` & Cairo `dispatch-one`):** 4× `5/8` echoes on one `source_root` vs 1× `3/4` audit gives `9/14 > 1/2` (exact) vs `243/868 < 1/2` (naive double counting, flipping the decision). On Cairo `dispatch-one` (2× `3/4`), exact = `3/4` vs naive = `9/10` (`+3/20` overconfidence drift).
6. **PP2 KITE Boundary (`pp2_strategic_summary_fixtures_certified`):** Corner profile `x=[1/2,1/2], y=[0,1]` fails `1/5`-Nash (`rA=1/4 > 1/5`), whereas KITE projection `x'=[2/5,3/5]` satisfies `rA'=1/5, rB'=1/5`.

## 6. Artifact Manifest

- `lean/reports/hg_lean_01/hg_lean_01_receipt.json`
- `lean/reports/hg_lean_01/fresh_r1_r5_evals.jsonl`
- `lean/reports/hg_lean_01/fresh_r1_r5_certificates.json`
- `lean/Examples/HgLean01Certificates.lean`
