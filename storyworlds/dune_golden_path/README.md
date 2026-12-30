# The Golden Path: Dune Quartet (4 × 300 = 1,200 Encounters)

A vast, formally validated **SweepWeave 0.1.9** interactive storyworld quartet spanning **3,520 years** across Frank Herbert's first four *Dune* novels—authored with explicit **L1 metric-distance modeling**, **three-layer epistemic discrepancy**, **HGW-04 bilinear causal inclinations**, **six Dune Power-gated disciplines**, and both **SWMD-0 / SWMD-0-MIN** standard serializations:

1. **Book I: *Dune*** (`books/book1_dune.json` · *10,191–10,193 AG* · 300 encounters · 12 endings · 225 power-gated options)
2. **Book II: *Dune Messiah*** (`books/book2_messiah.json` · *10,205–10,207 AG* · 300 encounters · 12 endings · 240 power-gated options)
3. **Book III: *Children of Dune*** (`books/book3_children.json` · *10,216–10,219 AG* · 300 encounters · 12 endings · 249 power-gated options)
4. **Book IV: *God Emperor of Dune*** (`books/book4_god_emperor.json` · *13,724 AG* · 300 encounters · 12 endings · 242 power-gated options)
5. **Unified Quartet** (`dune_quartet_1200.json` hosted on Hugging Face + `books/dune_quartet_1200.swmd.md` & `books/dune_quartet_1200.swmd.min.md` in Git · **1,200 encounters**, **4,462 options**, **13,386 unique reactions**, **956 power-gated options**)

*(A lightweight 142-encounter single-file Tetralogy Preview is also retained at `storyworld.json`.)*

---

## Scale & Structural Architecture

| Volume | Encounters | Options | Unique Reactions | Power-Gated Options | Avg Enc / Rxn Words | JSON Size | SWMD-0 / MIN |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Book I: *Dune*** | 300 | 1,088 | 3,264 | 225 | 77.79 / 27.50 | 25.02 MB | 4.41 / 3.79 MB |
| **Book II: *Dune Messiah*** | 300 | 1,103 | 3,309 | 240 | 78.13 / 28.82 | 25.40 MB | 4.50 / 3.84 MB |
| **Book III: *Children of Dune*** | 300 | 1,112 | 3,336 | 249 | 79.24 / 27.88 | 25.58 MB | 4.50 / 3.86 MB |
| **Book IV: *God Emperor*** | 300 | 1,105 | 3,315 | 242 | 76.36 / 26.70 | 25.33 MB | 4.40 / 3.79 MB |
| **Unified Quartet (I–IV)** | **1,200** | **4,462** | **13,386** | **956** | **77.88 / 27.88** | **102.43 MB** *(HF)* | **18.02 / 15.46 MB** |

- **Strictly Acyclic Forward DAG:** Each Book has 12 authored arcs × 24 branching scenes (`288` story scenes) + `12` bespoke epilogue endings = `300` encounters (`0` cycles, `300/300` reachable, `21–28` turns per Book; unified Quartet uses interactive 3-choice Chapter-Turn Bridge Epilogues across Books I–III for `62.6` avg turns and `1,200/1,200` reachability).
- **12 Iconic Cast Members:** Atreides Lineage (`char_atreides`), Lady Jessica, Chani, Naib Stilgar, House Harkonnen, Princess Irulan, St. Alia, Duncan Idaho, Guild/Tleilaxu/Ix, Moneo Atreides, Siona Atreides, and Hwi Noree.
- **42 Bounded Properties per Character (`[-1, +1]`):** 14 core axes (6 Dune Powers + 8 Ideological Axes) tracked across 3 epistemic layers: actual (depth 0), first-order belief `p*` (depth 1), and second-order belief `p2*` (depth 2).

---

## Mathematical Modeling & Dune Power Gating

Every script uses strictly universal SweepWeave 0.1.9 AST operators (`Nudge`, `Addition`, `Multiplication`, `Absolute Value`, `Arithmetic Comparator`, `And`, `Or`, `Bounded Number Pointer`, `Bounded Number Constant`) for 100% parity across Godot SweepWeave, `storyworld_reader.html`, `sweepweave_engine.mjs`, and Python auditors.

### 1. Explicit L1 Metric Distance & Epistemic Discrepancy (`quartet/math_dsl.py`)
- **Weighted L1 / Manhattan Distance to Target Manifold $t$:**
  $$d_{L_1}(x, t) = \sum_{i} w_i \, |x_i - t_i|$$
- **Three-Layer Epistemic Discrepancy Distance:**
  $$d_{\text{ep}}(x, p_1, p_2) = |x - p_1| + |p_1 - p_2|$$

### 2. HGW-04 Bilinear Causal Inclinations
Each option presents 3 competing reactions with opposite causal slopes and bounded HGW-04 L1 coefficient mass ($0.14 + 0.10 + 0.08 = 0.32 \le 0.34$):
- **Reaction 0 (Resonant / Ascendant):** $0.50 + F_{\text{HGW04}}(x, p_1, p_2) - 0.14 \, d_{L_1}(x, t_{\text{res}})$
- **Reaction 1 (Contested / Counter-Slope):** $0.50 - F_{\text{HGW04}}(x, p_1, p_2) - 0.14 \, d_{L_1}(x, t_{\text{con}})$
- **Reaction 2 (Epistemic Fracture):** $0.47 + 0.24 \, d_{\text{ep}}(x, p_1, p_2) - 0.12 \, \text{Power}$

Every reaction applies **5 coupled after-effects** updating primary axis (coupled to `p1`), secondary axis (modulated by L1 distance), focal Dune Power, NPC first-order belief `p*`, and ally second-order belief `p2*`.

### 3. Six Esoteric Dune Power Disciplines (`956` Gated Options)
| Power Property | UI Badge | Book I | Book II | Book III | Book IV | Total |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `Power_Voice` | `[VOICE]` | 45 | 45 | 45 | 38 | **173** |
| `Power_Prescience` | `[PRESCIENCE]` | 42 | 51 | 40 | 46 | **179** |
| `Power_Mentat` | `[MENTAT]` | 39 | 47 | 35 | 41 | **162** |
| `Power_DesertWay` | `[SANDRIDER]` | 36 | 32 | 43 | 45 | **156** |
| `Power_OtherMemory` | `[OTHER MEMORY]` | 22 | 34 | 52 | 42 | **150** |
| `Power_Weirding` | `[WEIRDING]` | 41 | 31 | 34 | 30 | **136** |

Power options require both **Act-scaled positive power mastery** (`Act I >= 0.09`, `Act II >= 0.17`, `Act III >= 0.25`) AND an **L1 ideological metric-distance guard** (`|axis - target| <= 0.92`), with Options 0 & 1 unconditionally open to guarantee `0.00%` softlocks.

---

## Verification & 22,500-Run Monte Carlo Telemetry (`books/quartet_audit_receipt.json`)

Every standalone Book and the unified 1,200-encounter Quartet pass all verification bars with **`OK = True`**:

| World | Validator | `secret_endings_gates` | Quality Gate | Preflight | MC Runs | Visited | Endings | Entropy $H$ (Norm) | Secret Band | Fallback | Power Open | Rxn Flip |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Book I** | 0 err | 225/225 (`1.000`) | 28/28 PASS | 0 err / 0 warn | 5,000 | **300/300** | **12/12** | 3.476 (`96.97%`) | 12.20% | 5.80% | 31.84% | 89.18% |
| **Book II** | 0 err | 240/240 (`1.000`) | 28/28 PASS | 0 err / 0 warn | 5,000 | **300/300** | **12/12** | 3.479 (`97.05%`) | 12.10% | 6.00% | 41.08% | 89.25% |
| **Book III** | 0 err | 249/249 (`1.000`) | 28/28 PASS | 0 err / 0 warn | 5,000 | **300/300** | **12/12** | 3.479 (`97.04%`) | 15.16% | 4.84% | 42.79% | 90.20% |
| **Book IV** | 0 err | 242/242 (`1.000`) | 28/28 PASS | 0 err / 0 warn | 5,000 | **300/300** | **12/12** | 3.505 (`97.76%`) | 15.18% | 4.76% | 52.81% | 88.67% |
| **Unified 1200** | 0 err | 956/956 (`1.000`) | 28/28 PASS | 0 err / 0 warn | 2,500 | **1200/1200** | **30/30** | — | — | — | — | 93.28% |

- **Zero Failures Across Every Engine:** `0` dead ends, `0` timeouts, `0` duplicate encounters, `0` duplicate reactions, `0` template leaks, `0` mojibake.
- **JS `SweepWeaveEngine` Parity (`quartet/verify_js_engine.mjs`, 1,600 runs + 94-turn 4-Book carry-state chain):** `0` dead ends, `0` timeouts, `12/12` endings per Book, power-gate open rates matching Python within `±0.9%`.
- **Unit Tests (`test_dune_storyworld.py` + `test_top20_suite.py`):** `10 / 10` PASS (including `100%` coverage & unique visual seeds across all `1,329` encounters in `scene_atlas.json`).
- **Canvas Character Designs & Per-Encounter Scene Engine (`dune_characters.mjs`, `dune_scenes.mjs`, `dune_stage.mjs`, `scene_atlas.json`):**
  - **1,329 Unique Encounter Scene Blueprints (`1,200` Quartet + `142` Preview, `0` missing, `1,329` distinct SHA-256 visual seeds):** Prose-anchored across **22 Frank Herbert biomes/architectures** (Castle Caladan, Arrakeen Palace, Coriolis Tempest, Sietch Tabr Cavern, Smuggler Vault, Breached Shield Wall, Imperial Throne Hall, Keep of Muad'Dib, Navigator Sanctum, Stone Burner Crater, St. Alia's Bronze Temple, Greening Qanats, Jacurutu, Salusa Secundus, Sareer Citadel & Forbidden Forest, Festival City of Onn, Idaho River Gorge & Bridge, Dar-es-Balat Ridulian Vault, Cosmic Scattering), **22 focal props**, **8 times-of-day**, and **8 animated weather engines**.
  - **17 Bespoke Animated Canvas Character Designs:** 6 evolutionary Atreides forms (*Caladan Paul*, *Fremen Muad'Dib*, *Emperor Muad'Dib*, *Blind Muad'Dib*, *Sandtrout Leto II*, and *7-Meter Pre-Worm God Emperor Leto II on his Ixian Hover-Cart*) + all 11 iconic cast members (*Lady Jessica*, *Chani*, *Stilgar*, *House Harkonnen*, *Irulan*, *St. Alia* with reactive Baron phantom, *Duncan Idaho / silver-eyed Hayt*, *Guild Navigator / Tleilaxu*, *Majordomo Moneo*, *Siona* with prescient blind-spot eclipse, and *Hwi Noree*), plus 6 animated Dune Power auras and an interactive 17-portrait Cast Design Gallery.
  - **Live Chromium QA:** Verified both `storyworlds/dune_golden_path/index.html` and root `storyworld_reader.html` (`0` console/network errors, full-viewport per-encounter background canvas + hero character stage, live Book I–IV switching, Book I → II state carry-over, Cast Design Gallery modal, and dynamic per-encounter visual transitions).

---

## Canonical Dataset & Artifact URIs (`QUARTET_MANIFEST.json`)

- **Hugging Face Dataset (canonical host for `102.43 MB` `dune_quartet_1200.json` + complete mirror):**
  - Dataset Repo: https://huggingface.co/datasets/AlephFunk/dune-golden-path-quartet-1200
  - Unified 1,200-Encounter JSON (`102.43 MB`): https://huggingface.co/datasets/AlephFunk/dune-golden-path-quartet-1200/resolve/main/dune_quartet_1200.json
- **Git Repository (`<= 100 MB` standalone Books, SWMD-0 / SWMD-0-MIN, compiler, tests, visual stage, and audit receipt):**
  - Branch Tree: https://github.com/MoralityLabAI/GPTStoryworld/tree/feat/dune-tetralogy-storyworld/storyworlds/dune_golden_path
  - Manifest & SHA-256 Index: https://github.com/MoralityLabAI/GPTStoryworld/blob/feat/dune-tetralogy-storyworld/storyworlds/dune_golden_path/QUARTET_MANIFEST.json

---

## Play & Reproduce

```bash
# Serve locally and open the 4-Book Visual Stage Hub or generic SweepWeave reader:
python -m http.server 8765
#   http://127.0.0.1:8765/storyworlds/dune_golden_path/index.html
#   http://127.0.0.1:8765/storyworld_reader.html

# Deterministically rebuild all 4 Books + Unified 1,200-Encounter JSON + SWMD-0/MIN:
python storyworlds/dune_golden_path/quartet/build_quartet.py --books 1 2 3 4 --unified

# Run full multi-engine audit, JS runtime verification, and regression test suite:
python storyworlds/dune_golden_path/quartet/audit_quartet.py --books 1 2 3 4 --unified --runs 5000
node storyworlds/dune_golden_path/quartet/verify_js_engine.mjs
python -m unittest storyworlds/dune_golden_path/test_dune_storyworld.py storyworlds/top20_visual_suite/test_top20_suite.py -v
```
