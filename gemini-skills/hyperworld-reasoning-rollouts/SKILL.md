---
name: gemini-hyperworld-reasoning-rollouts
description: Unified Gemini skill for authoring, auditing, and grading exact-filtration SweepWeave hypergame storyworlds with R1-R5 variable thinking-budget rungs, pointer-graph multi-hop traversal, de-confounded 1st/2nd/3rd-order epistemic twins, exact joint EU, SW-PROV provenance chains, and EvalMath mechanistic-power preflight.
---

# Gemini Hyperworld & Variable-Reasoning Rollouts (`TS-HG-03`)

Use this skill when building, extending, evaluating, or sweeping **Gemini thinking budgets** over exact-graded Storyworld Hypergames (synthesizing `codex-skills/hyperworld-builder`, `.agents/skills/variable-reasoning-hypergame-rollouts`, `HGW-03/04/05`, `SW-PROV`, `TS-HG-03`, and `EvalMath`).

## 1. Architecture: Unified Multi-Agent Exact Filtration + Pointer-Graph Rungs

Bind every playable SweepWeave 0.1.9 hyperworld to a unified Python **`MultiAgentEpistemicState` (`2^10 = 1,024`-microstate `fractions.Fraction` exact Bayes engine)** generating five monotonic reasoning rungs on the same exogenous world root `U_r`:

| Rung | Hops | Epistemic Mechanism | Recommended Gemini Thinking Budget | Shallower / Shortcut Failure |
|---|---:|---|---|---|
| `R1_direct_marginal` | 1 | Direct noisy BSC witness + side distractor | Minimal / Low | `P0` uniform (`~50%`), packet-position shortcut |
| `R2_provenance_dedup` | 2 | 4× repeated `5/8` source-root echoes + 2× `3/4` vs 1× `25/32` witness | Low | `P1` double-counts echoes; strongest-singleton shortcut outvoted by 2× `3/4` |
| `R3_p2_xor_coalition` | 4 | Multi-component distractor pointer graph + zero-marginal-shift XOR parity | Medium | `P1/P2` see neutral `1/2` marginals; global-INVERT-parity shortcut crushed to `~50%` |
| `R4_delayed_revision_causal_twin` | 8 | Target-independent retracted decoy + 8-hop distractor pointer graph (`25/32`) | High | `P3` truncates depth-4 / keeps stale slot; global-parity shortcut crushed to `~50%` |
| `R5_multihop_hyperedge_cascade` | 12 | 12-hop pointer graph (`3/4`) + independent `3/4` + 4× `5/8` echoes + `3/4` abstention gate | Maximum / High | Reachable `~37.5%` abstention; defeats strongest-singleton & global-parity shortcuts |

## 2. Non-Negotiable Scientific & Statistical Guardrails (TS-HG-03 Hardened)

1. **Three-Layer Epistemic Separation:** Never conflate (a) actual bounded traits `[-1, 1]`, (b) nested social belief pointers (`pValue` len-2 / `p2Value` len-3 — **never** frequentist p-values), and (c) exact `2^10` rational posterior microstates owned by the Python oracle.
2. **True Stochastic Channel Calibration & Target-Independent Retractions:**
   - Every noisy witness packet MUST be stochastically sampled from its exact stated Binary Symmetric Channel $\mathrm{BSC}(\alpha)$ (`_sample_bsc`). Verify over `>= 1,500` draws that empirical hit rates match stated $\alpha$ and `P4` achieves lowest Brier score against ground truth.
   - All retracted decoy packets MUST be sampled **independently of the latent target** (zero mutual information with $X$), with `retraction_semantics: "target_independent_admissible_only"` declared explicitly so admissible-evidence Bayes and full generative Bayes coincide.
3. **Defeating All Known Algorithmic Shortcuts (Position, Global-Parity, Strongest-Singleton):**
   - **Packet-position shortcut:** Randomly permute `evidence_packets` per episode with opaque random IDs/roots/slots; alias packets publish ONLY `encoded_bit` + `alias_chain_id` (NEVER decoded `observed_bit`).
   - **Global INVERT-parity / bag-of-edges shortcut:** Never build single-component linear alias chains where counting `INVERT` edges in any order solves the parity! Use **multi-component distractor pointer graphs** (`1–64` hops) with opaque random node IDs (`v_<hex>`), disconnected distractor chains/cycles, and competing fork branches selected by an explicit per-graph `routing_key`. Verify `SHORTCUT_global_invert_parity` collapses to `~50%` (`< 0.65`) AND verify counterfactual edge-flip causality (flipping an active edge flips `P4`; flipping a distractor edge leaves `P4` unchanged).
   - **Strongest-surviving-singleton shortcut:** Ensure multi-witness rungs (`R2`, `R5`) include independent weaker witnesses that can legitimately outvote or neutralize the single strongest witness (`SHORTCUT_strongest_witness` strictly inferior to `P4` in oracle match and Brier).
4. **Reachable Abstention & Separate Selective-Accuracy / Coverage Reporting:**
   - Calibrate evidence likelihoods vs `abstain_threshold` so abstention is **genuinely reachable** (`~25–45%` abstention, `~55–75%` commits — e.g., two `3/4` witnesses + `5/8` echo vs `3/4` gate yields exact `3/8 = 37.5%` abstention).
   - Always report `oracle_match_acc`, `coverage`, `selective_truth_acc` (on committed predictions only), `abstention_rate`, `oracle_abstention_rate`, `mean_excess_brier`, and `mean_truth_brier` separately.
5. **Exact Joint Expected Utility & De-Confounded Multi-Order Epistemic Twins (`1st`/`2nd`/`3rd` Order):**
   - Never factorize $\Pr(C \land X=d) \approx \Pr(C)\Pr(X=d)$ when partner private observations correlate with $X$! Integrate $\mathrm{EU}_{\text{joint}} = u_{\text{hit}}\Pr(C \land X=d) + u_{\text{miss}}\Pr(C \land X \neq d) + u_{\text{unrec}}\Pr(\neg C)$ **exactly** in `fractions.Fraction` over $(s, y_j)$ with exact `>=` inequalities for both `d=1` and `d=0` (zero epsilons).
   - Represent per-agent authorized observations $H_i$ inside a unified `MultiAgentEpistemicState` computing exact $b_i^{(1)}$, $b_{ij}^{(2)}$, and $b_{ijk}^{(3)}$ without leaking unauthorized `(j, k)` packets into agent `i`.
   - **De-confound Matched-Marginal Epistemic Twins:** Cross communication topology (`shared_plenary` vs `private_asymmetric`) with partner reliability (`5/8` vs `7/8`), payoffs, and randomized roles across agents while asserting identical full 1,024-state focal posterior `f_a.masses == f_b.masses`. Verify a communication-mode shortcut classifier drops to **exact `50%` chance** (`64/64/64/64` balanced contingency).
6. **Cryptographically Unreconstructable Confirmation Firewall:**
   - Derive split roots from private server-side HMAC keys (`SplitKeyring`); assign CSPRNG opaque tokens to `task_id` and `cluster_id`; enforce identical packet counts across `nominal`/`do_intervention`/`matched_sham`; omit all oracle-derived fields from `public_task`; verify `sealed_confirm` unsealing via **HMAC-SHA256** (`hmac.compare_digest`).
7. **Mandatory Principal Authorization, Runtime Legality & Honest Natural-vs-Structural Causal Audits:**
   - Multi-agent action APIs (`SweepWeaveEngine.chooseOption`, `HypergameStoryworldBridge.step`) MUST **strictly reject omitted/`null`/empty `agentId`** (`MISSING_AGENT_ID`), unauthorized agents (`UNAUTHORIZED_AGENT`), and illegal options (`ILLEGAL_OPTION`), leaving state 100% unchanged.
   - Preserve explicit `bnumber_properties` without injecting unkeyed property-family bloat.
   - Report **natural on-policy causal reaction-flip coverage** (interventions at actually reached campaign states) **separately** from **structural extreme-probe sensitivity**, plus their exact intersection.
8. **EvalMath Mechanistic-Power Preflight & Label Honesty:** Label algorithmic solvers (`P0..P4`) explicitly as `algorithmic_filtration_reference_not_neural`; never claim a neural transformer depth lower bound from a symbolic traversal cap; identify independent generator worlds (`cluster_id`); and keep sealed confirmation splits untouched prior to frozen-checkpoint cryptographic attestation.

## 3. Portable Verification Commands (Repo Root)
```bash
# Run TS-HG-03 They Sing Hypergame full acceptance suite (pointer graphs, reachable abstention, exact joint EU, de-confounded twins, mandatory auth, natural causal audit)
PYTHONIOENCODING=utf-8 python -m unittest discover -s storyworlds/theysing_hypergame/tests -p "test_*.py" -v

# Regenerate TS-HG-03 filtration ladder & causal bridge receipts
PYTHONIOENCODING=utf-8 python storyworlds/theysing_hypergame/hypergame_engine.py
PYTHONIOENCODING=utf-8 python storyworlds/theysing_hypergame/hypergame_bridge.py

# Run full Cairo Hyperworld + HGW-03/04/05 unit test suite
python -m unittest discover -s codex-skills/hyperworld-builder/tests -p "test_*.py" -v
```
