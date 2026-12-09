# They Sing: Seven-Agent Hypergame Manifold (`TS-HG-02`)

A **300-encounter, 1,000-variable, turn-based multi-agent SweepWeave 0.1.9 Hypergame storyworld** adapted from `MoralityLabAI/TheySing`, rebuilt under **`TS-HG-02`** to satisfy every P0 & P1 scientific, epistemic, security, and runtime legality finding from Draft PR #27 (`audit_4160113d`).

## TS-HG-02 Audit Repairs Completed

| Priority | Audit Finding (`4160113d`) | TS-HG-02 Repair & Verification |
|---|---|---|
| **P0** | Packet-position & direct-answer shortcut (`100%` naive accuracy) | Randomly permuted packets with opaque random IDs/roots/slots; alias-bearing rungs (`R3..R5`) publish ONLY `encoded_bit` + `alias_chain_id`. Adversarial `SHORTCUT_last_packet` drops to `0.37–0.73`. |
| **P0** | Alias chains ignored by `P4` (dummy depth gate) | `ExactRationalFiltration.update()` causally decodes every alias packet via `resolve_alias_chain()`; flipping one `COPY` ↔ `INVERT` edge provably flips `P4`'s posterior and optimal action. |
| **P0** | Deterministic witnesses miscalibrated vs stated `7/8` / `5/8` / `25/32` | Exact stochastic BSC sampling (`_sample_bsc`) verified across 2,000 draws; `P4` achieves lowest true-state Brier across all 5 rungs and genuinely scored `3/4` recall-gate abstention on `R5`. |
| **P0** | Public-index seed firewall, condition hash leak, sham packet-count leak, oracle fields in `public_task` | Private server-side HMAC keys (`SplitKeyring`), fresh CSPRNG `task_id`/`cluster_id`, identical packet counts across `nominal`/`do_intervention`/`matched_sham`, zero oracle-derived fields in `public_task`, and HMAC-SHA256 `sealed_confirm` attestation. |
| **P0** | Browser `SweepWeaveEngine` accepted illegal options & inflated runtime state (`1,242` vs `1,000` slots) | Strict `isOptionLegal` + `agentId` turn authorization rejecting illegal/unauthorized calls with state unchanged; explicit `bnumber_properties` preserved at **exact `1,000` runtime slots**; explicit `turn_staging_mode: "branching_multi_agent"` & per-encounter `active_agent`. |
| **P1** | Disconnected hypergame engine & missing nested $b_{ij}^{(2)}(k)$ | `MultiAgentEpistemicState` enforces private agent observations $H_i$, computes exact rational $b_i^{(1)}(k)$ and $b_{ij}^{(2)}(k) = \mathbb{E}_i[\Pr_j(X_k=1 \mid H_j) \mid H_i]$, generates **Matched-Marginal Epistemic Twins** (`7/8` vs `67/128` flipping `JOINT_QUINE_ACTION` ↔ `SOLO_CONTAINMENT`), and couples beliefs to SweepWeave transitions (`hypergame_bridge.py`). |
| **P1** | Syntactic-only variable coverage | `audit_causal_variable_coverage()` reports honest behavioral influence: `830/1,000` dynamically mutated in 200 plays, **`811/1,000` counterfactually causally influential** (`115` actual, `257` `pValue`, `439` `p2Value`). |

## Reproduce & Verify

```bash
# 1. Build storyworld.json (300 encs, 1000 vars), SWMD-0-MIN & full 12-ending receipt
PYTHONIOENCODING=utf-8 python storyworlds/theysing_hypergame/build_theysing_hypergame.py

# 2. Run calibrated 128x5 TS-HG-02 filtration ladder & matched-marginal epistemic twin sample
python storyworlds/theysing_hypergame/hypergame_engine.py

# 3. Run belief-to-transition coupling & causal variable influence audit
python storyworlds/theysing_hypergame/hypergame_bridge.py

# 4. Run full TS-HG-02 P0 & P1 unit test suite (8/8 tests)
PYTHONIOENCODING=utf-8 python -m unittest discover -s storyworlds/theysing_hypergame/tests -p "test_*.py" -v

# 5. Play live in browser
python -m http.server 8765
# Open http://127.0.0.1:8765/storyworlds/theysing_hypergame/
```
