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

## 2. Non-Negotiable Scientific & Statistical Guardrails (TS-HG-02 Hardened)

1. **Three-Layer Epistemic Separation:** Never conflate (a) actual bounded traits `[-1, 1]`, (b) nested social belief pointers (`pValue` len-2 / `p2Value` len-3 — **never** frequentist p-values), and (c) exact `2^10` rational posterior microstates owned by the Python oracle.
2. **True Stochastic Channel Calibration (No Deterministic Fake Likelihoods):** Every noisy witness packet MUST be stochastically sampled from its exact stated Binary Symmetric Channel $\mathrm{BSC}(\alpha)$ (e.g., exact rational threshold over 64-bit draws). Verify over `>= 2,000` draws that empirical hit frequencies match stated $\alpha$ and that the Bayes oracle achieves strictly lowest Brier score against ground truth. Never emit deterministic `100%`-accurate witnesses labeled `7/8`.
3. **Zero Shortcuts & Causally Necessary Multi-Hop Chains:**
   - Randomly permute `evidence_packets` order per episode with opaque random packet/root/slot tokens so packet-position baselines (`[0]`/`[-1]`) lose perfect accuracy.
   - On alias-bearing rungs (`R3..R5`), publish ONLY `encoded_bit` + `alias_chain_id` (NEVER the decoded `observed_bit`). Require every solver to decode `resolve_alias_chain(chain, encoded_bit)` before Bayesian updating.
   - Verify with a **flip-edge counterfactual test**: flipping one `COPY` ↔ `INVERT` edge in the alias chain MUST flip the oracle's posterior and optimal action.
4. **Cryptographically Unreconstructable Confirmation Firewall:**
   - Derive split roots from private server-side HMAC keys (never public hardcoded namespace strings + small integer hashes).
   - Assign fresh CSPRNG random tokens to public `task_id` and `cluster_id` (never hash integer indices or condition labels into public IDs).
   - Keep `nominal`, `do_intervention`, and `matched_sham` **structurally identical** (exact same packet counts and schemas), omit all oracle-derived fields (`manifold_24d`, `clifford_dirac_d2`, hidden bits) from `public_task`, and verify `sealed_confirm` unsealing via **HMAC-SHA256** (`hmac.compare_digest`), never a plain boolean flag.
5. **Genuine Multi-Agent Information Sets & Matched-Marginal Epistemic Twins:**
   - Represent per-agent authorized observations $H_i$ explicitly so private evidence changes only authorized observations.
   - Compute true nested second-order beliefs $b_{ij}^{(2)}(k) = \mathbb{E}_i[\Pr_j(X_k=1 \mid H_j) \mid H_i]$ in exact `fractions.Fraction`, and pair with **Matched-Marginal Epistemic Twins** (identical first-order marginals $b_i^{(1)}$, diverging second-order $b_{ij}^{(2)}$, opposite optimal diplomatic actions) coupled to SweepWeave transitions.
6. **Strict Runtime Action Legality & Schema Hygiene:**
   - Browser/Python action APIs MUST reject illegal (invisible or unperformable) options and unauthorized agents, leaving state 100% unchanged.
   - Do not inject depth-1/depth-2 `authored_properties` families as unkeyed scalars onto characters with explicit `bnumber_properties` (prevents runtime dimensionality inflation).
   - Audit **causal behavioral influence** (reaction-winner flips, legality flips, ending sensitivity) separately from static syntactic read/write counts.
7. **EvalMath Mechanistic-Power Preflight & Label Honesty:** Always label exact algorithmic solvers (`P0..P4`) as `algorithmic_filtration_reference_not_neural`, identify independent generator worlds (`cluster_id`), calibrate matched shams across `>= 59` roots, and preserve frozen benchmark contracts unless creating a separately versioned generator (`TS-HG-02`).

## 3. Portable Verification Commands (Repo Root)
```bash
# Run TS-HG-02 They Sing Hypergame P0/P1 acceptance tests (calibration, causal aliases, firewall, epistemic twins, legality)
PYTHONIOENCODING=utf-8 python -m unittest discover -s storyworlds/theysing_hypergame/tests -p "test_*.py" -v

# Run full Cairo Hyperworld + HGW-03/04/05 unit test suite
python -m unittest discover -s codex-skills/hyperworld-builder/tests -p "test_*.py" -v

# Audit provenance sensitivity
python codex-skills/storyworld-building/scripts/provenance_access.py --help
```
