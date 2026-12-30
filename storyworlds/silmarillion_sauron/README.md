# Mairon: A Silmarillion of Order and Shadow (300-Encounter Edition)

A monumental, replayable **SweepWeave 0.1.9** storyworld spanning all five books of *The Silmarillion* (*Ainulindalë*, *Valaquenta*, *Quenta Silmarillion*, *Akallabêth*, and *Of the Rings of Power and the Third Age*) — experienced entirely from the eyes of **Sauron** (*Mairon the Admirable → Regent of Angband → Gorthaur the Cruel → Annatar, Lord of Gifts → High Counsellor Zîgur → The Dark Lord of Mordor*).

## Exact Architectural Scale

- **20 Spools** (`18` chronological Silmarillion Acts + `1` Secret Crucibles spool + `1` Endings spool)
- **300 Encounters** (`276` chronological scenes on 3-lane braided diamond DAGs + `12` Secret Crucibles + `12` Terminal Endings) — `100%` reachable (`300 / 300` visited in random play), `0` cycles, `0` dead ends, `0` timeouts
- **20 Characters** spanning Valinor, Utumno, Angband, Beleriand, Eregion, Mordor, and Númenor
- **12 Terminal Endings** (`9` major canonical/divergent dooms + `2` `Absolute Value` secret endings + `1` low-priority universal fallback ending)
- **8 Authored Variables (`depth: 2`)** powering Depth-0 traits, `31` Depth-1 `pValue` beliefs, and `16` Depth-2 `p2Value` meta-beliefs

### Twenty Spools Across the Ages of Arda

| Spool | Scenes | Era & Key Events |
|---|---:|---|
| **Act I** (`spool_01_ainulindale`) | 15 | Ainulindalë, the Third Theme, and Aulë's Forge |
| **Act II** (`spool_02_two_lamps`) | 15 | Illuin & Ormal, Almaren espionage, and Fall of the Two Lamps |
| **Act III** (`spool_03_cuivienen`) | 16 | Cuiviénen, the Siege of Utumno, and Chain Angainor |
| **Act IV** (`spool_04_angband_regency`) | 16 | Three Ages of the Regency of Angband, Gothmog, Draugluin & Thuringwethil |
| **Act V** (`spool_05_silmarils`) | 15 | The Silmarils, Ungoliant at Lammoth, and Return of Morgoth |
| **Act VI** (`spool_06_long_siege`) | 15 | The Long Siege of Angband, Maedhros, and Hildórien's Awakening |
| **Act VII** (`spool_07_bragollach`) | 16 | Dagor Bragollach, Fingolfin's Duel, and Fall of Tol Sirion |
| **Act VIII** (`spool_08_tol_in_gaurhoth`) | 16 | Tol-in-Gaurhoth — Finrod Felagund, Lúthien Tinúviel & Huan |
| **Act IX** (`spool_09_nirnaeth_dragons`) | 15 | Nirnaeth Arnoediad, Shadow of Glaurung, and Fall of Nargothrond |
| **Act X** (`spool_10_ruin_beleriand`) | 15 | Ruin of Doriath, Fall of Gondolin, and the War of Wrath |
| **Act XI** (`spool_11_eonwe_silence`) | 15 | Before Eönwë (early penitence hinge) & Five Silent Centuries |
| **Act XII** (`spool_12_annatar_lindon`) | 15 | Annatar at Lindon, Gil-galad's gates & Galadriel's scrutiny |
| **Act XIII** (`spool_13_eregion_rings`) | 16 | Ost-in-Edhil, Celebrimbor & Forging the Great Rings |
| **Act XIV** (`spool_14_war_elves`) | 15 | Sammath Naur, Sack of Eregion, Gwathló (early Eregion compact hinge) |
| **Act XV** (`spool_15_nine_and_seven`) | 15 | The Nine Nazgûl, The Seven Dwarf-Rings & Eastern Kingdoms |
| **Act XVI** (`spool_16_umbar_armada`) | 15 | King of Men, Haven of Umbar & Unarmed Surrender to Ar-Pharazôn |
| **Act XVII** (`spool_17_akallabeth`) | 16 | High Counsellor Zîgur, Nimloth, Temple of Melkor & Akallabêth (early Emperor hinge) |
| **Act XVIII** (`spool_18_last_alliance`) | 15 | Last Alliance, Minas Ithil, Dagorlad, Barad-dûr & Orodruin Climax Gate |
| **Act XIX** (`spool_19_secrets`) | 12 | Twelve Unwritten Chords — Metric-distance (`Absolute Value`) Secret Crucibles |
| **Act XX** (`spool_20_endings`) | 12 | The Twelve Dooms of Arda (`9` major, `2` secret, `1` fallback) |

## Cast & 8-Variable Depth-2 Epistemic Web

- **20 Cast Minds:** Mairon (Sauron), Aulë, Melkor (Morgoth), Manwë & Varda, Gothmog, Ungoliant & Thuringwethil, Fëanor & Maedhros, Fingolfin, Melian & Thingol of Doriath, **Olórin (Gandalf the Grey)**, Finrod Felagund, Lúthien & Huan, Glaurung, Eönwë, Galadriel, Celebrimbor, Witch-king & Khamûl, Ar-Pharazôn, Amandil & Isildur, and Elendil & Gil-galad.
- **8 Depth-2 Authored Variables (`[-1, +1]`):** `Order_Chaos`, `Domination_Mercy`, `FairForm_Terror`, `Craft_Sorcery`, `Guile_Candor`, `Autonomy_Fealty`, `Ring_Anchor`, `Morgoth_Echo`.
- **Epistemic Depth:** All `31` first-order `pValue` beliefs (`[var, target]`) and `16` second-order `p2Value` meta-beliefs (`[var, believer, target]`) — including Gandalf's dedicated belief web (`pGandalf_Mercy`, `pGandalf_Order`, `pGandalf_Guile`, `p2Gandalf_Aule_Sauron`, `p2Gandalf_Manwe_Sauron`) — are built strictly over the 8 depth-2 variables (`11,810` `pValue` references, `2,610` `p2Value` references).

## Recruiting Gandalf & Rebalanced 12-Ending Paths

Across five Acts, Mairon can encounter, debate, and recruit **Olórin (Gandalf the Grey)** — beginning in Valinor (`enc_004`), sharing a canyon hearth in Rhûn during the Five Silent Centuries (`enc_162`, `enc_166`), inviting Narya's destined keeper into an open Ring-Covenant at Eregion (`enc_198`), witnessing Olórin step off Eönwë's swan-ship in Secret Crucible IX (`page_secret_09`), and parleying under Nienna's truce-staff on Orodruin (`enc_275`, `enc_276`).

These arcs unlock dedicated **Grey** and **Reformed Good** endings alongside the dark, canonical, and secret dooms:
- **Grey Ending (Recruited Gandalf):** `page_end_grey_compact_gandalf` — *The Grey Compact — Wardens of the Twilight* (`11.02%`): Sauron unfastens the Ring's slave-claw and co-governs a shadowed-silver twilight realm checked by Gandalf's Narya and absolute veto of mercy.
- **Reformed Good Ending (Recruited Gandalf):** `page_end_reformed_fellowship` — *The Reformed Maia — Fellowship of the Grey Flame* (`4.44%`): Sauron casts the One Ring into Sammath Naur unforced beside Gandalf and walks Middle-earth in plain grey wool to heal the world.
- **Reformed Penitent & Secret Good Endings:** `page_end_penitent_of_valinor` (`10.50%`) and `page_secret_end_fourth_theme` (*The Fourth Theme of the Ainur*, `5.61%`, uniting Aulë, Melian, Finrod, Eönwë, and Gandalf).

## Bespoke Canvas Character & Per-Encounter Scene Design System

- **20 Hand-Crafted Canvas Characters + 7 Sauron Transformations (`character_renderer.mjs`):** Every cast member has a distinct multi-layered animated canvas design with iconic weapons, crowns, cloaks, auras, and directional scene rim-lighting — including **Olórin (Gandalf the Grey)** (storm-grey pilgrim mantle, wide-brimmed pointed hat, silver beard, gnarled ash staff with Secret Fire crystal, and Narya ruby glow) and **Melian & Thingol of Doriath** (woven Girdle veil with Thingol's antlered silhouette), alongside Golden Mairon, Aulë, Melkor, Manwë & Varda, Gothmog, Ungoliant & Thuringwethil, Fëanor & Maedhros, Fingolfin, Finrod, Lúthien & Huan, Glaurung, Eönwë, Galadriel, Celebrimbor, the twin Nazgûl, Ar-Pharazôn, Amandil & Isildur, Elendil & Gil-galad, and the Dark Lord of Mordor.
- **300 Unique Per-Encounter Backgrounds (`scene_manifest.mjs` + `scene_renderer.mjs`):** Generated and curated 1:1 from `storyworld.json` via `src/generate_scene_manifest.py` across **24 Silmarillion architectural/landscape biomes**, **28 bespoke focal landmarks**, **12 celestial sky formations**, **12 weather/particle engines**, **6 camera framings**, and **7 staging layouts**, overlaid with subtle painterly WebP patina and live SweepWeave telemetry.
- **Interactive Art Atlas Modal:** Open `Art Atlas: 20 Cast · 300 Scenes` in `index.html` to browse all 27 live character/guise portraits and filter/preview every one of the 300 encounter backgrounds live.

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
# Recompile storyworld.json from modular 20-spool sources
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
| Architectural Invariants | **`20` spools, `300` encounters, `20` characters, `12` endings, `8` depth-2 variables** |
| `sweepweave_validator.py` | **VALID OK** (`0` errors) |
| `preflight_first_pass.py --runs 200 --strict-warnings` | **`ok: true`** (`0` errors, `0` warnings) |
| `storyworld_quality_gate.py --strict` | **`pass: true`** (**`28 / 28` checks passing**) |
| Authored Complexity | `1,010` options (`3.51` avg), `3,034` reactions (`3.00` avg), `15,807` effects (`5.21` avg), `243.81` avg encounter words, `41.86` avg reaction words |
| Epistemic Belief Depth | `11,810` first-order `pValue` refs, `2,610` second-order `p2Value` refs |
| Operator Balance & Non-Constancy | `5` desirability ops (max share `0.5626`), `3` effect ops (max share `0.3333`), `100%` non-constant effects & desirabilities |
| 10,000-Run Monte Carlo Rehearsal | `0` dead ends, `0` timeouts, `0` acceptability mismatches, **`300 / 300` encounters visited**, **`12 / 12` secret crucibles hit**, **`12 / 12` endings reachable (`4.44%–15.56%`)**, **Gini `0.2013`**, avg `115.34` turns (`63..124`) |
| Legacy `monte_carlo_rehearsal.py` (2,000 runs) | `0` dead ends, **`12 / 12` distinct endings reachable** |
| Node `SweepWeaveEngine` Suite (`storyworld.test.mjs`) | **`4 / 4` passing** (`20` cast + `7` Sauron guises + `300` scenes `0` NaNs; `300` JS playthroughs, `0` softlocks/timeouts) |
