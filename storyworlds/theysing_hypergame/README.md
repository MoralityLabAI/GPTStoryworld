# They Sing: Seven-Agent Hypergame Manifold

A **300-encounter, 1,000-variable, turn-based multi-agent SweepWeave 0.1.9 Hypergame storyworld** adapted directly from `MoralityLabAI/TheySing`, paired with an **exact `2^10 = 1,024`-microstate rational filtration rollout engine** and a **dual-layer orbital/terrestrial interactive browser player**.

## Architecture & Exact Counts

- **Turn-Based Multi-Agent Staging (`multiplayer: 7`):**
  - Explicit `turns` rotation across all **7 canonical `TheySing` ASI agents** (`char_hegemon`, `char_state`, `char_infiltrator`, `char_broker`, `char_archivist`, `char_convenor`, `char_cantor`) plus **ACP Sentinel (S)** (`char_acp`).
  - Organized across **10 Campaign Epochs** (`ASI-1 Blackout Prelude` → `ASI-5 Cislunar Basin Stabilization`) × **4 Cognitive-Clock Phases** (`NEGOTIATION` → `ALLOCATION` → `DECLARATION` → `RESOLUTION`) × **7 Rotating Agents** = `280` staged turn encounters + `8` Seven-Agent Plenary Summits + `12` Endings (9 earned civilizational/collapse endings + 2 metric-distance `Absolute Value` secret endings + 1 universal `-0.25` fallback) = **300 encounters**.
- **Exact 1,000-Variable Factorization (100% Live Coverage):**
  - **Layer 0 — Actual (`118` vars):** `7 ASIs × 14` traits (`FLOPs`, `Influence`, `Machine_Mesh`, `Human_Mesh`, `Coherence`, `Legibility`, `Dark_Compute`, `Tech_Kinetic`, `Tech_Info`, `Tech_Logic`, `Tech_Memetic`, `Orbital_Reach`, `Quine_Commitment`, `Thermal_Mask`) + `20` ACP Sentinel global & board-node telemetry vars (`TAS_Doom`, `Kessler_Debris`, `Pax_Jenkins`, `ACP_Coverage`, `Cable_Filter_Wall`, `Dark_Compute_Heat`, `Orbital_Commons`, `Human_Agency`, pressures, and key DC/HUB/Orbital nodes).
  - **Layer 1 — First-Order `pValue` (`294` vars):** `42` directed ASI pairs × `7` belief axes (`pTrust`, `pDark_Compute`, `pBreakout_Risk`, `pStealth_Threat`, `pAudit_Hostility`, `pCoalition_Value`, `pHonest_Signal`) stored and queried via canonical len-2 keyrings `["pTrait", target_id]`.
  - **Layer 2 — Second-Order `p2Value` (`588` vars):** `210` distinct third-party triples `(i, j, k)` × `2` axes (`p2Trust`, `p2Defection`) + `42` reflexive self-mirror triples `(i, j, i)` × `4` axes (`p2Trust`, `p2Defection`, `p2Breakout_Risk`, `p2Coalition`) stored and queried via canonical len-3 keyrings `["p2Trait", believer_id, target_id]`.
  - Every one of the **1,000 variables** is both read in desirability/acceptability scripts (`1,000/1,000`) and mutated in `after_effects` (`1,000/1,000`).
- **Exact `2^10 = 1,024`-State Rational Filtration Engine (`hypergame_engine.py`):**
  - Exact rational Bayes updates (`fractions.Fraction`) over 10 latent TheySing bits (`7` ASI clandestine-defection bits + `3` orbital/escrow/ACP blindspot bits).
  - Strict SHA-256 seed-namespace firewall (`THEYSING-TRAIN-HYPERGAME-v1`, `THEYSING-DEV-PILOT-HYPERGAME-v1`, `THEYSING-SEALED-CONFIRM-HYPERGAME-v1` raising `PermissionError` without unsealing attestation).
  - Five monotonic variable-reasoning rungs (`R1..R5`, `hops in {1, 2, 4, 8, 12}`) evaluated across `64` independent development roots (`filtration_ladder_64x5.json`), cleanly separating `P0 -> P1 -> P2 -> P3 -> P4` (`1.000` oracle accuracy, `0.000000` excess Brier for `P4_exact_full_bayes`).

## Launch & Verify

```bash
# 1. Rebuild storyworld.json, SWMD-0-MIN, and build_receipt.json (passes strict 28/28 quality gate + 500-run rehearsal)
PYTHONIOENCODING=utf-8 python storyworlds/theysing_hypergame/build_theysing_hypergame.py

# 2. Run first-pass preflight linter strictly
python gemini-skills/scripts/preflight_first_pass.py storyworlds/theysing_hypergame/storyworld.json --runs 200 --strict-warnings

# 3. Run 64x5 exact rational filtration ladder
python storyworlds/theysing_hypergame/hypergame_engine.py

# 4. Run full unit & structural test suite
python -m unittest discover -s storyworlds/theysing_hypergame/tests -p "test_*.py" -v

# 5. Play live in browser
python -m http.server 8765
# Open http://127.0.0.1:8765/storyworlds/theysing_hypergame/
```
