# Mairon: A Silmarillion of Order and Shadow

An epic, replayable **SweepWeave 0.1.9** storyworld spanning all five books of *The Silmarillion* (*Ainulindalë*, *Valaquenta*, *Quenta Silmarillion*, *Akallabêth*, and *Of the Rings of Power and the Third Age*) — experienced entirely from the perspective of **Sauron** (*Mairon the Admirable → Gorthaur the Cruel → Annatar, Lord of Gifts → High Counsellor Zîgur → The Dark Lord of Mordor*).

## Scale & Architecture

- **134 Encounters across 10 Spools** (100% reachable acyclic DAG, 0 dead ends, 0 timeouts):
  - **Act I (`spool_act1_ainulindale`, 12 scenes):** The Third Theme in the Timeless Halls, Aulë's Anvil, Illuin & Almaren espionage, the Fall of the Two Lamps, and the Founding of Angband.
  - **Act II (`spool_act2_trees_angband`, 14 scenes):** Starlight over Cuiviénen, the Fall of Utumno, the Three-Age Regency of Angband, Gothmog's rivalry, Draugluin & Thuringwethil, Morgoth's return with the Silmarils, and the Burning at Losgar.
  - **Act III (`spool_act3_siege_beleriand`, 15 scenes):** The 400-year Siege of Angband, Maedhros on Thangorodrim, the Awakening of Men in Hildórien, leaking the Kinslaying to Menegroth, Glaurung's sortie, Dagor Bragollach, Fingolfin's duel, seizing Tol Sirion, and Gorlim the Unhappy.
  - **Act IV (`spool_act4_tol_in_gaurhoth`, 14 scenes):** The Song of Wizardry against Finrod Felagund, the Pit of Tol-in-Gaurhoth, Lúthien and Huan at the bridge, werewolf combat, vampire flight to Taur-nu-Fuin, the War of Wrath, and the pivotal moral hinge before Eönwë.
  - **Act V (`spool_act5_annatar_eregion`, 15 scenes):** Five centuries of silence, Lindon's closed gates, Galadriel's scrutiny, Ost-in-Edhil & Celebrimbor, forging the Sixteen & the One Ring in Sammath Naur, the sack of Eregion, and Tar-Minastir's armada at the Gwathló.
  - **Act VI (`spool_act6_nine_and_seven`, 12 scenes):** Distributing the Nine to mortal kings and watching the Nazgûl fade, testing the Seven on Aulë's Dwarves, ruling Rhûn and Harad, tracking Númenor's schism, and descending Barad-dûr unarmed before Ar-Pharazôn.
  - **Act VII (`spool_act7_akallabeth`, 15 scenes):** Bronze chains at Rómenna, rising to High Counsellor Zîgur, preaching Melkor the Giver of Freedom, Amandil & Isildur's raid on Nimloth, the 500-foot Temple of Melkor, Manwë's eagle-lightning, the Great Armament, and the drowning of Westernesse.
  - **Act VIII (`spool_act8_last_alliance`, 15 scenes):** Ash over Gorgoroth bereft of fair form forever, Minas Ithil & the Ithil-stone, the Last Alliance of Gil-galad and Elendil, Dagorlad, the seven-year siege of Barad-dûr, and the final crucible on the slopes of Orodruin.
  - **Secret Crucibles (`spool_secrets_apocrypha`, 6 scenes):** Metric-distance (`Absolute Value`) hidden encounters across the Ages (*The Unsung Fourth Theme*, *Parley With Melian*, *The Fourth Ring of Celebrimbor*, *The Master-Stone of Avallónë*, *Morgoth's Ring in the Stone*, and *Eönwë's Unclosed Summons*).
  - **Endings (`spool_endings`, 16 terminal endings):** 12 major canonical and divergent dooms, 3 `Absolute Value` secret endings (*The Fourth Theme of the Ainur*, *The Two Maiar of Middle-earth*, *Master of Morgoth's Ring*), and 1 low-priority universal fallback ending.

## Cast & Three-Layer Epistemic Web

- **12 Cast Minds:** Mairon/Sauron, Aulë, Melkor/Morgoth, Gothmog, Melian, Finrod Felagund, Lúthien & Huan, Eönwë, Galadriel, Celebrimbor, Ar-Pharazôn, and Elendil & Gil-galad.
- **8 Core Bipolar Traits (`[-1, +1]`):** `Order_Chaos`, `Domination_Mercy`, `FairForm_Terror`, `Craft_Sorcery`, `Guile_Candor`, `Autonomy_Fealty`, `Ring_Anchor`, `Morgoth_Echo`.
- **15 First-Order Beliefs (`pValue`, len-2 keyrings):** e.g. `pTrust_Sauron`, `pRemorse_Sauron`, `pRivalry_Sauron`, `pResonance_Sauron`, `pRepentance_Sauron`, `pTrust_Annatar`, `pSuspicion_Annatar`, `pThrall_Zigur`, `pDread_Sauron`.
- **8 Second-Order Beliefs (`p2Value`, len-3 keyrings):** e.g. `p2Melkor_Fealty_Sauron`, `p2Aule_Hope_Mairon`, `p2Eonwe_Mercy_Sauron`, `p2Galadriel_Doubt_Celebrimbor`, `p2Celebrimbor_Motive_Annatar`, `p2Pharazon_Fear_Valar`, `p2Elendil_Weakness_Sauron`, `p2Sauron_Mask_Eregion`.

## Play Locally

Serve from the repository root so relative imports (`../top20_visual_suite/sweepweave_engine.mjs`) resolve cleanly:

```bash
python -m http.server 8765
```

Then open either:
- **Bespoke Visual Stage Player:** `http://127.0.0.1:8765/storyworlds/silmarillion_sauron/`
- **Universal Reader:** `http://127.0.0.1:8765/storyworld_reader.html` (load `storyworlds/silmarillion_sauron/storyworld.json`)

## Rebuild & Verify

```bash
# Recompile storyworld.json from modular Act sources
python storyworlds/silmarillion_sauron/src/build_storyworld.py

# Schema validation, first-pass preflight, strict 28-check quality gate, & 10,000-run Monte Carlo audit
python codex-skills/storyworld-building/scripts/sweepweave_validator.py validate storyworlds/silmarillion_sauron/storyworld.json
python gemini-skills/scripts/preflight_first_pass.py storyworlds/silmarillion_sauron/storyworld.json --runs 200 --strict-warnings
python codex-skills/storyworld-building/scripts/storyworld_quality_gate.py --storyworld storyworlds/silmarillion_sauron/storyworld.json --strict
python storyworlds/silmarillion_sauron/src/audit_and_balance.py

# Node SweepWeave 0.1.9 runtime integration tests
node --test storyworlds/silmarillion_sauron/storyworld.test.mjs
```

## Audited Verification Metrics

Full machine-readable receipt: [reports/audit_report.json](reports/audit_report.json)

| Check | Result |
|---|---|
| `sweepweave_validator.py` | **VALID OK** (`0` errors) |
| `preflight_first_pass.py --strict-warnings` | **`ok: true`** (`0` errors, `0` warnings) |
| `storyworld_quality_gate.py --strict` | **`pass: true`** (`28 / 28` checks passing) |
| Scale | `134` encounters (`16` endings, `6` secret crucibles), `416` options (`3.53` avg), `1,259` reactions (`3.03` avg), `6,407` effects (`5.09` avg) |
| Epistemic Belief Depth | `5,580` first-order `pValue` refs, `1,577` second-order `p2Value` refs |
| Operator Balance | `5` desirability ops (max share `0.578`), `3` effect ops (max share `0.333`), `100%` non-constant scripts |
| 10,000-Run Monte Carlo Rehearsal | `0` dead ends, `0` timeouts, `0` acceptability mismatches, `134 / 134` encounters visited, `16 / 16` endings reachable (`1.93%–12.14%`), Gini `0.2829`, avg `60.07` turns |
| Legacy `monte_carlo_rehearsal.py` (2,000 runs) | `0` dead ends, `16 / 16` distinct endings reachable |
| Node `SweepWeaveEngine` Suite (`storyworld.test.mjs`) | `3 / 3` passing (`300` JS playthroughs, `0` softlocks/timeouts) |

