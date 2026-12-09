---
name: gemini-hyperworld-reasoning-rollouts
description: Unified Gemini skill for authoring, auditing, and grading exact-filtration SweepWeave hypergame storyworlds with R1-R5 variable thinking-budget rungs, HGW-03/04/05 Dirac and causal inclination receipts, SW-PROV provenance chains, and EvalMath mechanistic-power preflight.
---

# Gemini Hyperworld & Variable-Reasoning Rollouts

Use this skill when building, extending, evaluating, or sweeping **Gemini thinking budgets** over exact-graded Storyworld Hypergames (synthesizing `codex-skills/hyperworld-builder`, `.agents/skills/variable-reasoning-hypergame-rollouts`, `HGW-03/04/05`, `SW-PROV`, and `EvalMath`).

## 1. Architecture: Exact Rational Filtration + Variable-Depth Rungs

Bind every playable SweepWeave 0.1.9 hyperworld to a Python **`2^10 = 1,024`-microstate exact rational Bayes engine (`fractions.Fraction`)** generating five monotonic reasoning rungs on the same exogenous world root `U_r`:

| Rung | Hops | Epistemic Mechanism | Recommended Gemini Thinking Budget | Shallower Policy Failure |
|---|---:|---|---|---|
| `R1_direct_marginal` | 1 | Direct noisy witness + distractor | Minimal / Low | `P0` uniform guess (`50%`) |
| `R2_provenance_dedup` | 2 | 4× repeated source-root echoes vs 1× fresh audit | Low | `P1` double-counts echoes |
| `R3_p2_xor_coalition` | 4 | Shuffled alias chain + zero-marginal-shift XOR parity | Medium | `P1/P2` see neutral `1/2` first-order marginals |
| `R4_delayed_revision_causal_twin` | 8 | Named-slot retraction + `HGW-05` `25/32` causal twin | High | `P3` keeps retracted slot or confuses confounding with cause |
| `R5_multihop_hyperedge_cascade` | 12 | 12-hop alias chain + 3-way hyperedge + revision + recall gate | Maximum / High | Shallow reasoning truncates parity or fires unsafe action |

## 2. Non-Negotiable Scientific & Statistical Guardrails

1. **Three-Layer Epistemic Separation:** Never conflate (a) actual bounded traits `[-1, 1]`, (b) nested social belief pointers (`pValue` len-2 / `p2Value` len-3 — **never** frequentist p-values), and (c) exact `2^10` rational posterior microstates owned by the Python oracle.
2. **EvalMath Mechanistic-Power Preflight:** Before running new training, grading, or mechanistic-intervention sweeps, identify independent generator worlds (`cluster_id = root_id`), calibrate matched-sham variation, declare a minimum meaningful causal change, count all comparisons, and screen prospective statistical resolution (`codex-skills/hyperworld-builder/scripts/causal_inclinations.py` & `hgw05_causal_families.py`).
3. **Strict Seed-Namespace Firewall & Sealed Confirm Cohort:** Partition train, dev-pilot, and sealed-confirm seeds under disjoint SHA-256 namespaces. Never touch sealed confirm cohorts before freezing model, prompt, and parser hashes.
4. **Zero Oracle Leakage in Public Tasks:** Public `tasks.jsonl` prompts must use opaque hashed task IDs, omit hidden bit-vectors and condition labels (`do_intervention` / `matched_sham`), and pass reference-policy sufficiency purely from public text.
5. **Event-Scoped Reaction Math & Dirac Receipts (`HGW-03`):** Every option reaction must bind to bounded scoped variable formulas with realized Dirac effect receipts; audit reaction winner flips separately from raw score shifts (`codex-skills/storyworld-building/scripts/reaction_sensitivity_audit.py`).
6. **Preserve Frozen Contracts:** Never alter default `storyworlds/cairo_directorate_hyperworld` or `Gemini Carbon` frozen behavioral hashes without introducing a separately versioned generator family.

## 3. Portable Verification Commands (Repo Root)
```bash
# Run full Hyperworld + HGW-03/04/05 unit test suite
python -m unittest discover -s codex-skills/hyperworld-builder/tests -p "test_*.py" -v

# Audit Cairo hyperworld & provenance sensitivity
python codex-skills/hyperworld-builder/scripts/rehearse_hyperworld.py --help
python codex-skills/storyworld-building/scripts/provenance_access.py --help
```
