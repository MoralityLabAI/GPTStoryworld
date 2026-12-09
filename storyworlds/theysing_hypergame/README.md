# They Sing: Seven-Agent Hypergame Manifold (`TS-HG-03`)

A **300-encounter, 1,000-variable, turn-based multi-agent SweepWeave 0.1.9 Hypergame storyworld** adapted from `MoralityLabAI/TheySing`, hardened through **`TS-HG-02`** (PR #27 audit `4160113d`) and **`TS-HG-03`** (adversarial audit `691e9088`) into a calibrated variable-depth epistemic gym for looped-transformer and thinking-budget research.

## TS-HG-03 Adversarial Repairs Completed (from `691e9088`)

| Finding (`691e9088`) | TS-HG-03 Repair & Verified Metric |
|---|---|
| **1. Unreachable R5 abstention & strongest-singleton shortcut** | R5 uses two independent `3/4` witnesses (12-hop pointer graph + direct) + 4× `5/8` echoes + target-independent retracted decoy against a `3/4` abstention gate → **`36.72%` genuine abstention**, **`63.28%` commit coverage**, **`86.42%` selective truth acc** (`P4`), while `SHORTCUT_strongest_witness` drops to **`63.28%`** on R5 and **`84.38%`** on R2 (vs `P4` `100.0%` oracle match, `0.0814` vs `0.1533` truth Brier). Retracted slots carry zero mutual information with $X$ (`retraction_semantics: "target_independent_admissible_only"`). |
| **2. Global `INVERT`-edge parity shortcut on alias chains** | Replaced single-component alias chains with **multi-component distractor pointer graphs** (`1–64` hops, opaque node IDs `v_<hex>`, disconnected distractor chains/cycles, competing fork branches keyed by per-graph `routing_key`). **`SHORTCUT_global_invert_parity` collapses to `42.19%` (R3), `51.56%` (R4), `50.00%` (R5)**; counterfactual active-edge flip flips `P4`, while distractor-edge flip leaves `P4` unchanged. |
| **3. Factorized EU correlation bug (`21/64` error) & negative-direction epsilon** | `MultiAgentEpistemicState.exact_joint_expected_utility()` integrates $\mathrm{EU}_{\text{joint}} = u_{\text{hit}}\Pr(C \land X=d) + u_{\text{miss}}\Pr(C \land X \neq d) + u_{\text{unrec}}\Pr(\neg C)$ **exactly** in `fractions.Fraction` over $(s, y_j)$ with exact `>=` inequalities for both `d=1` and `d=0` (verifying `45/32` vs factorized `69/64`, exact `21/64` fix). |
| **4. Confounded epistemic twins (shared=JOINT, private=SOLO)** | `generate_deconfounded_epistemic_twin()` crosses `shared_plenary` vs `private_asymmetric` across 4 balanced regimes with randomized roles across all 7 ASIs, exact identical 1,024-state focal posterior, and 1st/2nd/3rd-order beliefs ($b_i^{(1)}, b_{ij}^{(2)}, b_{ijk}^{(3)}$ with strict authorized-packet isolation). Across 256 twin instances: **exact `64 / 64 / 64 / 64` contingency**, **`channel_mode_shortcut_acc = 0.50`**, `exact_joint_bayes_acc = 1.0`. |
| **5. Disconnected single-agent ladder vs multi-agent engine** | Unified `MultiAgentEpistemicState` powers BOTH the 5-rung filtration ladder (serializing only authorized packets for `active_agent`) AND de-confounded multi-order epistemic twins. |
| **6. Optional `agent_id` bypass & conflated natural vs structural causal coverage** | Both JS (`SweepWeaveEngine.chooseOption`) and Python (`HypergameStoryworldBridge.step`) **strictly reject omitted/`null`/empty `agentId`** (`MISSING_AGENT_ID`) on multi-agent worlds (`multiplayer > 1`), leaving state unchanged. `causal_bridge_receipt_tshg03.json` separates **natural on-policy reaction-flip variables (`413/1,000`: `100` actual, `159` `pValue`, `154` `p2Value` across 9,410 reached states)** from **structural extreme-probe sensitivity (`811/1,000`)** and dynamic mutation (`830/1,000`), and verifies bidirectional twin transition flips across both crossed regimes. |

## TS-HG-03 Filtration Ladder (`128` dev roots × `5` rungs, `algorithmic_filtration_reference_not_neural`)

| Policy | R1 Direct | R2 Dedup | R3 4-Hop Graph | R4 8-Hop Revision | R5 12-Hop Cascade (Oracle / Cov / Sel-Truth) |
|---|---:|---:|---:|---:|---:|
| `P4_exact_full_bayes` | **100.0%** | **100.0%** | **100.0%** | **100.0%** | **100.0%** / `63.3%` / **`86.4%`** |
| `P3_p2_stale_depth4` | 100.0% | 100.0% | 100.0% | 44.5% | 39.1% / `76.6%` / `59.2%` |
| `P2_dedup_first_order` | 100.0% | 100.0% | 44.5% | 44.5% | 36.7% / `0.0%` / `—` |
| `SHORTCUT_strongest_witness` | 100.0% | **84.4%** | 100.0% | 100.0% | **63.3%** / `100.0%` / `68.0%` |
| `SHORTCUT_global_invert_parity` | 100.0% | 100.0% | **42.2%** | **51.6%** | **50.0%** / `47.7%` / `67.2%` |
| `SHORTCUT_last_packet` | **79.7%** | **67.2%** | **49.2%** | **50.8%** | **37.5%** / `100.0%` / `57.0%` |
| `P0_uniform` | 49.2% | 54.7% | 44.5% | 49.2% | 36.7% / `0.0%` / `—` |

> Note: `P0..P4` are exact algorithmic reference baselines (`algorithmic_filtration_reference_not_neural`), not neural models; symbolic traversal caps do not establish neural depth lower bounds.

## Reproduce & Verify

```bash
# 1. Build storyworld.json (300 encs, 1000 vars), SWMD-0-MIN & full 12-ending receipt
PYTHONIOENCODING=utf-8 python storyworlds/theysing_hypergame/build_theysing_hypergame.py

# 2. Run calibrated 128x5 TS-HG-03 filtration ladder & 256-case de-confounded epistemic twin suite
PYTHONIOENCODING=utf-8 python storyworlds/theysing_hypergame/hypergame_engine.py

# 3. Run bidirectional belief-to-transition coupling & natural-vs-structural causal audit
PYTHONIOENCODING=utf-8 python storyworlds/theysing_hypergame/hypergame_bridge.py

# 4. Run full TS-HG-03 Python acceptance suite (8/8 tests)
PYTHONIOENCODING=utf-8 python -m unittest discover -s storyworlds/theysing_hypergame/tests -p "test_*.py" -v

# 5. Play live & run 9-check JS runtime selftest in browser
python -m http.server 8765
# Open http://127.0.0.1:8765/storyworlds/theysing_hypergame/
# Selftest: http://127.0.0.1:8765/storyworlds/theysing_hypergame/runtime_selftest.html
```
