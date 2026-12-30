---
name: storyworld-lean-verifier
description: Formally verify SweepWeave 0.1.9 storyworlds in Lean 4 against GPTStoryworld's Hilbert space / Dirac metric model, skills and standards, certifying encounter metric attainability, gated option attainability, inclination formula relevance, and DAG-proportionate effects.
---

# Storyworld Lean 4 Formal Verifier (`StoryworldLean`)

Use this skill whenever designing, auditing, balancing, or certifying a **SweepWeave 0.1.9** storyworld for mathematical thoroughness in **Lean 4** (`lean/StoryworldLean/`).

This skill adds a **5th, kernel-checked formal verification bar** alongside schema validation (`sweepweave_validator.py`), Monte Carlo rehearsal (`preflight_first_pass.py`), artistry scoring (`storyworld_quality_gate.py`), and browser visual QA.

## 1. Core Formal Guarantees (Zero `sorry`, Zero Custom Axioms)

`StoryworldLean` formalizes GPTStoryworld's exact state-space geometry and operational semantics in zero-dependency Lean 4 (`v4.35.0`, exact `SCALE = 10000` fixed-point `Int` + transparent exact rationals `Q`):

1. **Hilbert Space & Metric Distance Model (`StoryworldLean/HilbertMetric.lean`):**
   - Weighted inner product $\langle x, y \rangle_W = \sum_i w_i^2 x_i y_i$ with strictly positive epistemic weights (`actual = 4`, `p1 = 3`, `p2 = 2`, i.e., `1, 3/4, 1/2`).
   - Kernel-verified **Lagrange identity**, **Cauchy–Schwarz**, **Parallelogram law**, **Polarization identity**, **Pythagorean theorem**, $L_1$/$L_\infty$/Dirac metric space axioms, norm-equivalence sandwiches, and stepwise DAG trajectory Lipschitz bounds.
   - Kernel-verified **HG-01 theorems**: 2-generator Clifford/Dirac anticommutation (`hg01_dirac_clifford_identity`), categorical tensor Hilbert kernel (`hg01_unit_amplitude`, `hg01_chordalSq_pos_of_mismatch`), inverse Voronoi halfspaces (`hg01_T1_inverse_voronoi_halfspace`), rank obstruction (`hg01_T2_rank_obstruction_blind_direction`), and projection compactification margin (`hg01_T3_projection_compactification_margin`).
2. **SweepWeave 0.1.9 Semantics & Sound Interval Analysis (`StoryworldLean/SweepWeave.lean`):**
   - Full operator AST (`Nudge`, `Addition`, `Subtraction`, `Multiplication`, `Absolute Value`, `Maximum`, `Minimum`, `Arithmetic Mean`, `Blend`, `If Then`, `Arithmetic Comparator`, `And`/`Or`/`Not`), 1/2/3-element keyrings, explicit `consequence_id` and spool-based `"wild"` routing.
   - Exact boundedness preservation (`stepExec_preserves_inBounds`, `runTrace_preserves_inBounds`, `Q.nudgeAsym_in_bounds`), **HGW-03 bounded inclination theorem** (`hgw03_bounded_inclination`), and sound interval abstract interpretation (`evalNumInterval_sound`, `evalBoolInterval_sound`).
3. **GPTStoryworld Skills & Standards (`StoryworldLean/Standards.lean`):**
   - **First-Pass Zero-Defect Standard** (`checkFirstPassZeroDefect`, `antiSoftlock_guarantees_legal_option`): valid spools, valid consequences, unconditional baseline option per non-ending encounter, universal fallback ending, positive weights.
   - **Production Floor Standard** (`ProductionFloorConfig.canonical`, `checkProductionDensity`): `>= 3.2` options/encounter, `>= 2.5` reactions/option, `>= 4.5` effects/reaction, `p1`/`p2` epistemic layers.
   - **EvalMath Statistical Power Theorems**: kernel-verified `N = 59` minimum independent roots for 95/95 nonparametric sham tolerance (`evalmath_95_95_threshold_58_fails`, `evalmath_95_95_threshold_59_succeeds`, `evalmath_95_95_all_ge_59`) and **EVAL-REV-01 Brier orthogonal decomposition** (`evalrev01_brier_orthogonal_decomposition`).
4. **The Four Thoroughness Checks (`StoryworldLean/Thoroughness.lean`):**
   - **Check 1 — Encounter Metric Attainability (`EncounterMetricAttainable`):** Every encounter is reached from `initExec` via a legal trajectory satisfying turn bounds, `acceptability_script`, and `InBounds` metric distance — OR proved unattainable via `encounter_metric_obstruction` using a sound inductive DAG interval enclosure (`checkSoundEnclosure_sound`).
   - **Check 2 — Gated Option Attainability (`GatedOptionAttainable`):** Every option with non-trivial `visibility_script` or `performability_script` is legally reached and unlocked — OR proved unattainable via `gatedOption_metric_obstruction`. Also flags vacuously always-true gates (e.g., `|x| <= 1.0`).
   - **Check 3 — Inclination Formula Relevance (`OptionDecisionRelevant`, `OptionReachableLegalFlip` & `checkAllInclinationsWellScoped`):** Every inclination formula references only declared, mutated state variables (no dead/template ghost references), multi-reaction options avoid constant inclinations, and reaction-flip witnesses extend to **reached states where the same option is actually legal** (`OptionReachableLegalFlip`, rejecting illegal-state flips).
   - **Check 4 — Effects Proportionate to Metric Distance Along the DAG (`effectsProportionate_uniform_bound`):** The explicit encounter graph is certified acyclic via topological ranks (`checkDagRanks`), and uniformly across ALL `InBounds` states `[-1, 1]^d`, every BNumber effect's worst-case coordinate displacement satisfies `H * |Δ| * maxCoordDen <= maxCoordNum * span * SCALE` (anti-clipping/overshoot), reaction Dirac energy satisfies the horizon-scaled Hilbert ceiling, and non-empty effect reactions clear the anti-stagnation floor.
5. **HG-LEAN-01 Certified Epistemic Attainability, Hypergame Bayes & Compactification (`EpistemicAuth`, `EpistemicReachability`, `BayesianHypergame`, `Compactification`):**
   - **Principal Authorization & Hidden-State Noninterference (`EpistemicAuth.lean`):** Mandatory `agent_id` authorization (`MISSING_AGENT_ID`, `UNAUTHORIZED_AGENT`, `ILLEGAL_OPTION` fail-closed state preservation), recipient-filtered private observation histories, information-set-consistent policies, and universal hidden-state noninterference (`hidden_state_noninterference`, `multi_turn_history_noninterference`).
   - **Three-Way Epistemic Reachability Separation (`EpistemicReachability.lean`):** Formally separates `OmniscientPathReachable`, `PosProbPolicyReachable`, and `GuaranteedPolicyReachable`, with kernel-checked counterexamples (`epistemicTwinGapGame`, `partialSupportGapGame`, `swEpistemicCounterexample`).
   - **Exact Hypergame Bayes & Joint EU (`BayesianHypergame.lean`):** Certifies probability simplex preservation (`bayesUpdate_sum_one`), commutativity (`bayesUpdate_comm`), sham invariance (`bayesUpdate_uninformative_id`), provenance deduplication (`dedupBySourceRoot_duplicate_invariant`, `echo_double_counting_flips_decision`), slot retraction & pointer-graph distractor noninterference, 1st/2nd/3rd-order beliefs (`1/2 < b3 < b2 < b1`, zero `(j,k)` leak), and exact correlated joint expected utility (`45/32` vs factorized `69/64`, exact `21/64` bias; matched-posterior twins Regimes 0 & 1).
   - **Certified Compactification Quotient & PP2 KITE Lemma (`Compactification.lean`):** Proves zero value loss for exact bisimulation quotients (`exact_compactification_zero_value_loss`), horizon value-loss bounds for approximate ε-compactification (`approx_compactification_value_loss_bound`), `2·ε_Q` greedy policy regret (`greedy_quotient_policy_regret_bound`), and PP2-BAL-02 KITE projection soundness (`pp2_kite_projection_sound`).

## 2. Three Verification Tiers (`--mode auto|kernel|compiled|native`)

| Mode | Trigger (`--mode auto`) | Mechanism | Typical Speed |
| :--- | :--- | :--- | :---: |
| `kernel` | `<= 24` encounters, `<= 200` reactions, `<= 45` vars | Emits standalone `.lean` with pure kernel `theorem ... := by decide` proofs verified by `lake env lean` (zero `native_decide`, zero `sorry`) | `2–27s` |
| `compiled` | `<= 40` encounters, `<= 400` reactions | Emits standalone `.lean` verifying 8-way exact parity via `lake env lean --run` | `30–65s` |
| `native` | Large epics (`> 40` encounters, up to 300+ encounters) | Emits compact `.swlean` token bundle verified by compiled native Lean binary `storyworld_check` (`StoryworldLean.Codec`) | `0.6–4s` |

## 3. Portable Execution Runbook (Repo Root)

```bash
# 1. Build StoryworldLean library and native storyworld_check binary
(cd lean && lake build)

# 2. Run the zero-sorry / zero-custom-axiom kernel audit
(cd lean && lake env lean StoryworldLean/AxiomAudit.lean)

# 3. Generate and Lean-verify thoroughness proofs for ANY storyworld JSON
PYTHONIOENCODING=utf-8 python tools/lean_storyworld_generator.py <path/to/storyworld.json> \
  --out-lean lean/Generated/<WorldName>.lean \
  --out-json out/<world>_lean_audit.json \
  --out-md out/<world>_lean_report.md

# 4. Force strict CI exit code (non-zero if any of the 4 checks or zero-defect standards fail)
PYTHONIOENCODING=utf-8 python tools/lean_storyworld_generator.py <path/to/storyworld.json> --strict

# 5. Run the synthetic pass + adversarial defect kernel test suite
PYTHONIOENCODING=utf-8 python -m unittest discover -s lean/tests -p "test_*.py" -v

# 6. Run the multi-world repository corpus audit
PYTHONIOENCODING=utf-8 python tools/run_lean_corpus_audit.py

# 7. Run HG-LEAN-01 TS-HG-03 / Cairo / PP2 replay, compactification benchmark & fresh R1-R5 export
PYTHONIOENCODING=utf-8 python tools/hg_lean_01_replay.py
(cd lean && lake env lean Examples/HgLean01Certificates.lean)
```

## 4. Repairing Each Lean Failure Class

- **Check 1 (`PROVEN_DAG_ENCLOSURE_METRIC_OBSTRUCTION` / `UNWITNESSED`):** Either lower the encounter's `acceptability_script` threshold so it intersects the reachable metric ball at that DAG depth, add upstream nudges on its prerequisite variables, or fix misconfigured `latest_turn` windows (`latest_turn = 1` on deep encounters).
- **Check 2 (`PROVEN_DAG_ENCLOSURE_METRIC_OBSTRUCTION` / `vacuous_gated`):** Bring impossible gate thresholds inside `[-1, 1]` and inside the reachable box at that encounter; tighten tautological gates like `|x| <= 1.0` into meaningful metric constraints.
- **Check 3 (`irrelevant_options` / `const_multi_reactions` / `unscoped_reactions`):** Remove constant multi-reaction inclinations; replace ghost/template character references with variables actually mutated upstream; give competing reactions opposite-signed state slopes (`0.5 + F` vs `0.5 - F` per `HGW-03`) so player state genuinely flips the winning reaction.
- **Check 4 (`overshoot_effects` / `stagnant_reactions` / `dag_has_cycle`):** Rescale per-step nudges to the DAG horizon (`|Δ| <= 6 * span / H`, matching `±0.024..0.045` for `H ~ 120` or `±0.15..0.35` for `H ~ 4..10`); replace zero-delta placeholder effects with real state changes; remove unintended cycle back-edges (or pass `--allow-cycles` only for explicitly cyclic loop worlds).

## 5. Detailed References

- [Hilbert Space, Metric Geometry & Formal Standards Reference](references/HILBERT_METRIC_STANDARDS.md)
- [Generator Lowering Semantics & Witness Synthesis Contract](references/GENERATOR_CONTRACT.md)
- Library documentation: `../../lean/README.md`
