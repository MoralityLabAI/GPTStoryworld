# The Golden Path: Chronicles of Dune (I–IV)

A vast **SweepWeave 0.1.9** interactive storyworld spanning **3,520 years** across Frank Herbert's first four Dune novels:

1. **Book I: *Dune*** *(10,191–10,193 AG — Castle Caladan, Arrakeen, Sietch Tabr, Water of Life, Battle of Arrakeen)*
2. **Book II: *Dune Messiah*** *(10,205–10,207 AG — The Twelve-Year Jihad, Wallach IX Conspiracy, Hayt the Ghola, Stone Burner, Blind Walk)*
3. **Book III: *Children of Dune*** *(10,216–10,219 AG — Greening Arrakis, Abomination of St. Alia, The Preacher, Jacurutu, Sandtrout Symbiosis, Salusa Secundus)*
4. **Book IV: *God Emperor of Dune*** *(13,724 AG — The Sareer & Citadel, Siona's Prescient Blind Spot, Duncan Idaho Gholas, Hwi Noree, The Bridge Over the Idaho River, The Scattering)*

---

## Scale & Structural Architecture

| Dimension | Metric |
| :--- | :--- |
| **Total Encounters** | **142** (126 branching story scenes + 16 epilogue endings) |
| **Spools** | **17** (4 acts/tracks per Book + 1 culminating Epilogues spool) |
| **Characters** | **12** (Atreides Lineage, Jessica, Chani, Stilgar, House Harkonnen, Irulan, Alia, Duncan Idaho, Guild/Tleilaxu/Ix, Moneo, Siona, Hwi Noree) |
| **Bounded Properties** | **24** (8 core bipolar axes + 8 first-order `pValue` beliefs + 8 second-order `p2Value` beliefs) |
| **Options** | **504** (4 per non-ending encounter; Options 0 & 1 unconditionally open to guarantee 0% softlocks) |
| **Reactions** | **1,516** (100% unique prose, opposite state slopes on competing reactions; 98.81% of options yield 2+ distinct winners across state space) |
| **Prose Footprint** | **142 encounters** (avg `94.34` words), **1,516 reactions** (avg `30.90` words), **0 duplicates**, **0 template leaks**, **0 mojibake** |

### Core Ideological & Cosmological Axes (`[-1, +1]`)
- `Prescience_Humility`: Oracular absolute vision (`+1`) vs. unseen human contingency (`-1`)
- `Fremen_Empire`: Sietch water-discipline (`+1`) vs. imperial Qizarate bureaucracy (`-1`)
- `Jihad_Restraint`: Unchained Mahdist fanaticism (`+1`) vs. restraint & mercy (`-1`)
- `Golden_Path`: *Secher Nbiw* metamorphosis (`+1`) vs. mortal refusal (`-1`)
- `Ancestral_Self`: Living ego sovereignty (`+1`) vs. Abomination swarm (`-1`)
- `Bene_Gesserit_Autonomy`: Unbound Atreides sovereignty (`+1`) vs. Sisterhood & Landsraad bargain (`-1`)
- `Ecology_Spice`: Living desert & sandworm stewardship (`+1`) vs. melange chokehold (`-1`)
- `Tyranny_Scattering`: Predator's inoculation & Scattering (`+1`) vs. eternal stasis (`-1`)

---

## Verification & 10,000-Run Monte Carlo Telemetry

All four independent verification bars pass with zero errors and zero warnings:

1. **Schema Validity (`sweepweave_validator.py`)**: `0` errors (`VALID OK`).
2. **First-Pass Preflight (`preflight_first_pass.py --runs 500 --strict-warnings`)**: `ok: true`, `0` errors, `0` warnings, `0` dead ends, `0` timeouts, `16/16` endings reachable.
3. **Quality-Gate Artistry Floor (`storyworld_quality_gate.py --strict`)**: **`28 / 28` checks PASS** (`failures: []`).
4. **Dual-Engine 10,000-Run Monte Carlo Rehearsal (`audit_dune_storyworld.py --runs 10000`) & JS `SweepWeaveEngine` (1,000 runs)**:
   - **Dead ends / Timeouts:** `0 / 10,000` (Python full engine), `0 / 10,000` (`monte_carlo_rehearsal.py`), `0 / 1,000` (`sweepweave_engine.mjs`)
   - **Reachability:** `142 / 142` encounters visited (`100%`), `16 / 16` endings reached (`100%`)
   - **Ending Balance:** Shannon entropy `3.906 bits` (`97.64%` normalized), every ending cleanly inside `3.13% – 11.57%`, combined secret endings `13.74%` (`page_secret_zensunni_wanderer` `5.84%`, `page_secret_dar_es_balat_archive` `4.05%`, `page_secret_count_fenring_shadow` `3.85%`), early Book I/II/III counterfactual hinges `3.13% – 4.09%`.
   - **Reaction Sensitivity:** `504 / 504` options visited, `498 / 504` (`98.81%`) trigger 2+ distinct reactions across state trajectories (`468 / 504` trigger all 3!).
5. **Live Chromium Playtest QA**: Played end-to-end across all four Books to both Book I counterfactual and Book IV canonical endings on `storyworlds/dune_golden_path/index.html` and verified clean JSON upload + multi-turn play on root `storyworld_reader.html` with `0` console errors and `0` failed network requests.

---

## Play & Reproduce

Serve from the repository root and play in any modern browser:

```bash
python -m http.server 8765
# Bespoke 4-epoch procedural Arrakis & Golden Path visual stage:
#   http://127.0.0.1:8765/storyworlds/dune_golden_path/index.html
# Or load storyworlds/dune_golden_path/storyworld.json in root reader:
#   http://127.0.0.1:8765/storyworld_reader.html
```

Rebuild and verify deterministically:

```bash
python storyworlds/dune_golden_path/build_dune_storyworld.py
python storyworlds/dune_golden_path/audit_dune_storyworld.py --runs 10000
python -m unittest storyworlds/dune_golden_path/test_dune_storyworld.py
python codex-skills/storyworld-building/scripts/sweepweave_validator.py validate storyworlds/dune_golden_path/storyworld.json
python gemini-skills/scripts/preflight_first_pass.py storyworlds/dune_golden_path/storyworld.json --runs 500 --strict-warnings
python codex-skills/storyworld-building/scripts/storyworld_quality_gate.py --storyworld storyworlds/dune_golden_path/storyworld.json --strict
```
