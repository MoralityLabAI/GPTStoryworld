# The Golden Path: Dune Governance Quartet (4 × 318 = 1,272 Encounters)

A vast, formally validated **SweepWeave 0.1.9** interactive storyworld quartet spanning **3,520 years** across Frank Herbert's first four *Dune* novels—combining **explicit L1 metric-distance modeling**, **three-layer epistemic beliefs**, **HGW-04 bilinear causal inclinations**, **six Dune Power disciplines**, **17 bespoke animated Canvas character designs**, **1,401 unique procedural encounter backgrounds**, and a full **AI Legislation & Moral-Architecture Expansion** where House Atreides debates and enacts competing long-term constitutional arcs for humanity:

1. **Book I: *Dune*** (`books/book1_dune.json` · *10,191–10,193 AG* · 318 encounters · 18 endings · 238 power-gated options)
2. **Book II: *Dune Messiah*** (`books/book2_messiah.json` · *10,205–10,207 AG* · 318 encounters · 18 endings · 253 power-gated options)
3. **Book III: *Children of Dune*** (`books/book3_children.json` · *10,216–10,219 AG* · 318 encounters · 18 endings · 262 power-gated options)
4. **Book IV: *God Emperor of Dune*** (`books/book4_god_emperor.json` · *13,724 AG* · 318 encounters · 18 endings · 255 power-gated options)
5. **Unified Governance Quartet** (`dune_quartet_1272.json` hosted canonically on Hugging Face + `books/dune_quartet_1272.swmd.md` & `books/dune_quartet_1272.swmd.min.md` in Git · **1,272 encounters**, **4,681 options**, **14,043 unique reactions**, **1,008 power-gated options**, **72 total book endings**)

*(A lightweight 142-encounter single-file Tetralogy Preview is also retained at `storyworld.json`.)*

---

## AI Legislation Debates & Alternative Atreides Moral Arcs (`Arc 13` + 24 Alternative Endings)

Each Book features **Act III-C: The Butlerian Charter & Moral Architecture (`Arc 13`, `12` branching legislative-debate scenes)** culminating in **6 bespoke AI-Legislation Alternative Endings (`24` across the Quartet)** modeled via **4 explicit 3-layer Moral-Governance Axes** (`Governance_Centralization`, `Cognitive_Rights`, `Butlerian_Synthesis`, `Deliberative_Consent` × actual/`p1`/`p2` = 12 new epistemic properties, bringing total bounded properties to **54**):

| AI Legislation Framework | Moral Philosophy | Book I (*Dune*) | Book II (*Messiah*) | Book III (*Children*) | Book IV (*God Emperor*) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Frontier Compute/Capability Thresholds & Liability** *(SB 1047 / EO 14110)* | Precautionary Consequentialism & Custodial Liability | `page_alt_b1_frontier_compute_accord` | `page_alt_b2_oracular_redteam_tribunal` | `page_alt_b3_preborn_safety_containment` | `page_alt_b4_siona_auditable_frontier_compact` |
| **Risk-Tiered Bans on Cognitive Manipulation & Scoring** *(EU AI Act Unacceptable-Risk)* | Deontological Human Dignity & Cognitive Sovereignty | `page_alt_b1_cognitive_rights_charter` | `page_alt_b2_anti_manipulation_edict` | `page_alt_b3_ecological_fiduciary_law` | `page_alt_b4_unmonitorable_human_rights` |
| **Open-Weights Decentralization & Anti-Capture** *(Open-Source AI Pluralism)* | Anti-Authoritarian Epistemic Pluralism | `page_alt_b1_open_sietch_pluralism` | `page_alt_b2_decentralized_navigation_commons` | `page_alt_b3_open_memory_federation` | `page_alt_b4_open_scattering_commons` |
| **International Verification Treaty & Non-Proliferation** *(IAEA-for-AI / Seoul Compact)* | Contractarian Cosmopolitanism & Mutual Inspection | `page_alt_b1_great_convention_treaty` | `page_alt_b2_four_powers_verification_pact` | `page_alt_b3_salusa_arrakis_verification_court` | `page_alt_b4_interstellar_nonproliferation_accord` |
| **Participatory Deliberative Assemblies** *(Collective Constitutional AI)* | Deliberative Virtue Ethics & Intergenerational Consent | `page_alt_b1_caladan_moral_parliament` | `page_alt_b2_blind_emperors_constitution` | `page_alt_b3_harum_deliberative_republic` | `page_alt_b4_hwi_moral_commonwealth` |
| **Audited Human-Machine Symbiosis & Synthetic Personhood** *(Post-Butlerian Co-Evolution)* | Promethean Flourishing & Accountable Symbiosis | `page_alt_b1_butlerian_symbiotic_amendment` | `page_alt_b2_hayt_aligned_autonomy` | `page_alt_b3_living_tool_covenant` | `page_alt_b4_ixian_human_coevolution` |

---

## Scale, Mathematical Modeling & Power Gating

| Volume | Encounters | Options | Unique Reactions | Power-Gated Options | Avg Enc / Rxn Words | JSON Size | SWMD-0 / MIN |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Book I: *Dune*** | 318 | 1,136 | 3,408 | 238 | 77.96 / 27.46 | 26.17 MB | 4.63 / 3.97 MB |
| **Book II: *Dune Messiah*** | 318 | 1,151 | 3,453 | 253 | 78.62 / 28.78 | 26.55 MB | 4.71 / 4.03 MB |
| **Book III: *Children of Dune*** | 318 | 1,160 | 3,480 | 262 | 79.28 / 27.81 | 26.73 MB | 4.71 / 4.04 MB |
| **Book IV: *God Emperor*** | 318 | 1,153 | 3,459 | 255 | 76.64 / 26.70 | 26.48 MB | 4.61 / 3.97 MB |
| **Unified Quartet (I–IV)** | **1,272** | **4,681** | **14,043** | **1,008** | **78.13 / 27.92** | **107.60 MB** *(HF)* | **18.99 / 16.29 MB** |

- **Universal SweepWeave 0.1.9 AST (`quartet/math_dsl.py`):** Weighted L1 Manhattan distance $d_{L_1}(x,t)=\sum_i w_i |x_i - t_i|$, 3-layer epistemic discrepancy $d_{\text{ep}}(x,p_1,p_2)=|x-p_1|+|p_1-p_2|$, HGW-04 bilinear causal inclinations (bounded coefficient mass $0.32 \le 0.34$), and `1,008` Act-scaled Dune Power gates (`[VOICE]`, `[WEIRDING]`, `[MENTAT]`, `[PRESCIENCE]`, `[OTHER MEMORY]`, `[SANDRIDER]`, `secret_endings_gates.py` score `1.000`).

---

## Verification & 22,500-Run Monte Carlo Telemetry (`books/quartet_audit_receipt.json`)

Every standalone Book and the unified 1,272-encounter Quartet pass all verification bars with **`OK = True`**:

| World | Validator | `secret_endings_gates` | Quality Gate | Preflight | MC Runs | Visited | Endings | Entropy $H$ (Norm) | AI-Leg Branch | Secret Band | Fallback | Rxn Flip |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Book I** | 0 err | 238/238 (`1.000`) | 28/28 PASS | 0 err / 0 warn | 5,000 | **318/318** | **18/18** | 4.071 (`97.64%`) | **37.46%** | 7.10% | 3.58% | 88.45% |
| **Book II** | 0 err | 253/253 (`1.000`) | 28/28 PASS | 0 err / 0 warn | 5,000 | **318/318** | **18/18** | 4.088 (`98.04%`) | **30.74%** | 8.68% | 4.32% | 88.82% |
| **Book III** | 0 err | 262/262 (`1.000`) | 28/28 PASS | 0 err / 0 warn | 5,000 | **318/318** | **18/18** | 4.093 (`98.14%`) | **32.74%** | 9.78% | 3.30% | 89.74% |
| **Book IV** | 0 err | 255/255 (`1.000`) | 28/28 PASS | 0 err / 0 warn | 5,000 | **318/318** | **18/18** | 4.110 (`98.57%`) | **34.04%** | 9.90% | 3.36% | 87.65% |
| **Unified 1272** | 0 err | 1008/1008 (`1.000`) | 28/28 PASS | 0 err / 0 warn | 2,500 | **1272/1272** | **45/45** | — | — | — | — | 91.12% |

- **Zero Failures Across Every Engine:** `0` dead ends, `0` timeouts, `0` duplicate encounters, `0` duplicate reactions, `0` template leaks, `0` mojibake.
- **JS `SweepWeaveEngine` Parity (`quartet/verify_js_engine.mjs`, 2,000 runs + 99-turn 4-Book carry-state chain):** `0` dead ends, `0` timeouts, `18/18` endings reached per Book, carry-state chain flowing cleanly from `page_alt_b1_great_convention_treaty` through Book IV.
- **Unit Tests (`test_dune_storyworld.py` + `test_top20_suite.py`):** `10 / 10` PASS (`OK`).
- **Canvas Character Designs & Per-Encounter Scene Engine (`dune_characters.mjs`, `dune_scenes.mjs`, `dune_stage.mjs`, `scene_atlas.json`):** `1,401 / 1,401` unique SHA-256 visual seeds (`0` missing across all 6 worlds) spanning **24 Frank Herbert & Legislative biomes** (including `landsraad_charter_chamber` and `ixian_audit_foundry`), **26 focal props** (including `charter_scales`, `compute_ledger_monolith`, `open_sietch_beacon`, `moral_parliament_ring`), **17 bespoke animated Canvas character designs** (+ interactive Cast Gallery), and live Chrome CDP QA across both `storyworlds/dune_golden_path/index.html` and `storyworld_reader.html` (`0` console errors).

---

## Canonical Dataset & Artifact URIs (`QUARTET_MANIFEST.json`)

- **Hugging Face Dataset (canonical host for `107.60 MB` `dune_quartet_1272.json` + complete mirror):**
  - Dataset Repo: https://huggingface.co/datasets/AlephFunk/dune-golden-path-quartet-1200
  - Unified 1,272-Encounter JSON (`107.60 MB`): https://huggingface.co/datasets/AlephFunk/dune-golden-path-quartet-1200/resolve/main/dune_quartet_1272.json
- **Git Repository (`<= 100 MB` standalone Books, SWMD-0 / SWMD-0-MIN, scene atlas, compiler, Canvas engines, tests, and audit receipt):**
  - Branch Tree: https://github.com/MoralityLabAI/GPTStoryworld/tree/feat/dune-tetralogy-storyworld/storyworlds/dune_golden_path
  - Manifest & SHA-256 Index: https://github.com/MoralityLabAI/GPTStoryworld/blob/feat/dune-tetralogy-storyworld/storyworlds/dune_golden_path/QUARTET_MANIFEST.json

---

## Play & Reproduce

```bash
# Serve locally and open the 4-Book Visual Stage Hub or generic SweepWeave reader:
python -m http.server 8765
#   http://127.0.0.1:8765/storyworlds/dune_golden_path/index.html
#   http://127.0.0.1:8765/storyworld_reader.html

# Deterministically rebuild all 4 Books (318/book) + Unified 1,272-Encounter JSON + SWMD-0/MIN + Scene Atlas:
python storyworlds/dune_golden_path/quartet/build_quartet.py --books 1 2 3 4 --unified
python storyworlds/dune_golden_path/quartet/generate_scene_atlas.py

# Run full multi-engine audit, JS runtime verification, and regression test suite:
python storyworlds/dune_golden_path/quartet/audit_quartet.py --books 1 2 3 4 --unified --runs 5000
node storyworlds/dune_golden_path/quartet/verify_js_engine.mjs
python -m unittest storyworlds/dune_golden_path/test_dune_storyworld.py storyworlds/top20_visual_suite/test_top20_suite.py -v
```
