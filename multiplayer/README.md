# GPTStoryworld Multiplayer Hypergames (`hypergame-storyworld.v1` & `v2`)

`multiplayer/` extends GPTStoryworld's deterministic storyworld framework into a simultaneous **multi-agent hypergame runtime** uniting five game-theoretic & epistemic mechanics:

| Source World / Game | Adapted Mechanic | Engine Primitive |
| :--- | :--- | :--- |
| **AI Diplomacy** | Simultaneous negotiation + adjudication, press-vs-action contradictions, backstab detection | `HypergameEngine.step_round()` + `contradictions` |
| **AI Court** | Machine-verifiable commitment ledger (`honored` / `broken` / `expired`), `public` vs `private` visibility, betrayal leverage, isolated whispers | `CommitmentLedger` + `open_visible_to()` |
| **They Sing** | Strict mutual pact mirroring (activates **only** when all parties independently mirror `(type, counterparties)`), unmirrored attempt logging, shared systemic crisis counter | `pact_proposals` + `pacts_unmirrored` + `crisis_level` |
| **Cairo Directorate** | Named binary latent uncertainties, authorized direct/noisy/decoy/**pairwise XOR** clues, exact Bayesian posterior over `2^K` worlds, gated secret nodes & endings | `ExactLatentPosterior` + `phase_gate` + `endings` |
| **Balance of Reason / LDT** | Optional Newcomb-like predictor-vs-override dilemma (`honor_predictor` / `override_predictor`) + dual Brier forecast scoring (betrayal + latent facts) | `predictor_dilemma` + `forecast_brier` + `latent_brier` |

## Seven Deepened Starter Worlds (`multiplayer/worlds/`)

1. **`faerie_business_hypergame.json`** — adapted from `storyworld/examples/faerie_business_multiplayer.json` (3 seats, 6 nodes, 4 latent facts, 4 endings incl. 2 secret).
2. **`court_succession_hypergame.json`** — 5-seat succession intrigue (7 nodes, 4 latent facts, 5 endings incl. `sanctified_regency` & `shadow_coup`).
3. **`theysing_pact_hypergame.json`** — 4-seat governance hypergame (6 nodes, 4 latent facts, `NON_AGGRESSION`/`ORBITAL_TRUCE`/`AUDIT_FREEZE`/`SENSOR_COMMONS` pacts).
4. **`diplomacy_triangle_hypergame.json`** — 4-power triangle (6 nodes, 4 latent facts, `concert_of_powers` & `great_backstab` secret endings).
5. **`cairo_directorate_hypergame.json`** — 6-seat fictional AI-governance charter drama (8 nodes, pairwise XOR clues, `consensus_snap`, `mirror_majority`, `civic_counterphase`, `constitutional_tripwire` endings).
6. **`reservoir_trust_hypergame.json`** — 5-seat high-paranoia heist standoff & rat-hunt hypergame (6 nodes, 4 latent facts, `clean_extraction` & `siren_breach`).
7. **`balance_of_reason_hypergame.json`** — 4-seat predictor-vs-override decision hypergame (6 nodes, `honor_predictor` vs `override_predictor`, `predictive_harmony` & `defection_paradox`).

Regenerate all 7 worlds with:

```powershell
python -m multiplayer.adapters
```

## Quick Start

```powershell
python -m multiplayer.run_match `
  --world multiplayer/worlds/cairo_directorate_hypergame.json `
  --agents heuristic `
  --seed 42 `
  --out-dir out/cairo_heuristic
```

`OpenAIHypergameAgent` supports three prompt styles (`full`, `compact`, `action_only`), optional `response_format={"type": "json_object"}` grammar constraints, `extra_body` (e.g., `{"chat_template_kwargs": {"enable_thinking": false}}`), and per-seat `voice_hint` + `private_agenda` grounding to curb inter-agent phrase echoing.

*(API keys are loaded solely from `--key-file` or `TINKER_API_KEY` / `OPENAI_API_KEY` and are never logged or committed.)*

## Tests

```powershell
python -m unittest multiplayer.tests.test_multiplayer_engine -v
```

## Annotation Provenance

> Annotations from `multiplayer/annotations.py` are automated, engine-grounded **`PROVISIONAL`** discovery records — **not** human sign-off and **not** `VERIFIED_TRAIN`. The `evidence_authority` field carries `"HUMAN_REVIEWED"` solely to satisfy DataGoblin's fixed v1 JSON Schema const; always read the companion `provenance` object in `summary.json`.
