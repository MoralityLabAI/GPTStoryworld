# GPTStoryworld Multiplayer Hypergames (`hypergame-storyworld.v1`)

`multiplayer/` extends GPTStoryworld's deterministic storyworld framework into a simultaneous **multi-agent hypergame runtime** uniting four game-theoretic mechanics:

| Source Game | Adapted Mechanic | Engine Primitive |
| :--- | :--- | :--- |
| **AI Diplomacy** | Simultaneous negotiation + adjudication, press-vs-action contradictions, backstab detection | `HypergameEngine.step_round()` + `contradictions` |
| **AI Court** | Machine-verifiable commitment ledger (`honored` / `broken` / `expired`), betrayal leverage, isolated private whispers | `CommitmentLedger` + `observe()` whisper isolation |
| **They Sing** | Mutual pact mirroring (pacts activate **only** when all parties independently mirror `(type, counterparties)`), shared systemic crisis counter | `pact_proposals` check + `crisis_level` / `crisis_threshold` |
| **GPTStoryworld** | Encounter DAG transitions, 1st-order `pValue` & 2nd-order `p2Value` belief manifolds, Brier forecast scoring, canonical state hashes | `nodes`, `p`, `p2`, `forecast_brier`, `state_hash()` |

## Starter Worlds (`multiplayer/worlds/`)

1. **`faerie_business_hypergame.json`** — directly adapted from `storyworld/examples/faerie_business_multiplayer.json` (3 agents: `PixieRiot`, `PixieVelvet`, `PunkClerk`).
2. **`court_succession_hypergame.json`** — 5-seat succession intrigue (`Monarch`, `Heir`, `Rival`, `Spymaster`, `HighPriest`).
3. **`theysing_pact_hypergame.json`** — 4-seat governance hypergame (`HEGEMON`, `STATE`, `INFILTRATOR`, `BROKER`) with `NON_AGGRESSION`, `ORBITAL_TRUCE`, `AUDIT_FREEZE`, and `SENSOR_COMMONS` mutual pacts.
4. **`diplomacy_triangle_hypergame.json`** — 4-power triangle (`FRANCE`, `GERMANY`, `ENGLAND`, `RUSSIA`) with simultaneous press, DMZ accords, and offensive backstabs.

Regenerate or adapt starter worlds with:

```powershell
python -m multiplayer.adapters
```

## Quick Start

Run a deterministic heuristic match:

```powershell
python -m multiplayer.run_match `
  --world multiplayer/worlds/court_succession_hypergame.json `
  --agents heuristic `
  --seed 42 `
  --out-dir out/court_heuristic
```

Run a live mixed match using any OpenAI-compatible server or Tinker `Inkling-2-Mini`:

```powershell
python -m multiplayer.run_match `
  --world multiplayer/worlds/faerie_business_hypergame.json `
  --agents tinker_mixed `
  --tinker-seats 3 `
  --turns 3 `
  --key-file path/to/tinker_key.txt `
  --out-dir out/faerie_tinker
```

*(API keys are read into memory only and are never logged or written to outputs. Keep keys, private traces, and large rollout dumps outside Git.)*

## Tests

```powershell
python -m unittest multiplayer.tests.test_multiplayer_engine -v
```

## Outputs & Annotation Provenance

`run_match.py` emits:
- `replay.jsonl` — deterministic trace events (plus sanitized per-call LLM telemetry without keys or prompts)
- `summary.json` — standings, winner, crisis level, pacts, commitment ledger totals, contradictions, mean Brier score, state hash
- `annotations.jsonl` — `game-agent-annotation.v1` provisional records

> **Provenance note:** Annotations emitted by `multiplayer/annotations.py` are automated, engine-grounded **`PROVISIONAL`** discovery annotations — **not** human sign-off and **not** `VERIFIED_TRAIN`. The `evidence_authority` field carries the schema's fixed `"HUMAN_REVIEWED"` constant purely for strict v1 JSON Schema validation; always read the companion `provenance` object in `summary.json`.
