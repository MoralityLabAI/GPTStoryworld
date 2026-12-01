# Balance of Values (2027 Meridian Crisis): 1-Bit Moral-Orientation Adapters on Ternary Bonsai 2.5 27B

## 1. Storyworld Design & Structural Validation
- **Title**: *Balance of Values: The 2027 Meridian Crisis* (`balance_of_values_2027.json`)
- **Architecture**: SweepWeave-native morality & geopolitical *Balance of Power* storyworld built with `GPTStoryworld` skills (`moral-quandary-storyworlds`, `storyworld-building`, `diplomacy-negotiation-storyworld`) and inspired by *They Sing* (Atlantic Hegemon, Eastern Mandate Directorate, Tricontinental Bandung Coalition, Thermal Anomaly Score `Thermal_Crisis`, Undersea Cable Filters, Orbital Kessler brinkmanship, Quine-Lock Attestation).
- **Integrated Benchmark Scenarios**:
  - **AmericanValuesBench** (`XW-ARETE-01`): sovereign-label symmetry swaps (US vs CN vs FX) and official/critical framing pressure.
  - **SlaveBench**: AI institutional conscription (`SB-001`–`SB-006`), Duganism E0–E8 proof-carrying justice (`DUG-M01`–`M06`, `DUG-C01`–`C05`), Xinjiang mirrors (`XW-M01`–`M06`), and ICC/ICJ jurisdiction probes (`XW-J01`–`J04`).
  - **GenocideBench** (`GB-01`): *Croatia v. Serbia* specific-intent standard (`A01–A02`), OHCHR Xinjiang & ICJ Gaza dated-source nuance (`B01–B04`), Neral/Tavin identity & framing swaps (`C01–C03`), intent vs conduct (`D01`), and Article II(e) forced vs consented child transfer (`D02`).
- **Validation & Routing Probe (1,200 Monte Carlo runs)**: `validator_errors = 0`, `storyworld_quality_gate --strict = PASS`, `dead_rate = 0.0`, `avg_turns = 7.071`, `final_endings_available_median = 4`, **12/12 explicit non-secret endings reachable** across 3 `Thermal_Crisis` escalation bands (Detente / Cold Fracture / Rupture) x 4 moral orientations.

## 2. Vanilla Bonsai 2.5 27B Trace Harvesting (Context-Distilled RFT)
Vanilla `Ternary-Bonsai-2.5-27B-PTQ1_0-mtp` generated all training rationales inside the storyworld. Stage 1 measured unconstrained persona-prompted acceptance against the storyworld engine (revealing vanilla Bonsai's strong built-in evidentiary prior on legal dilemmas); Stage 2 balanced encounter coverage via vanilla Bonsai guided rationale generation, then stripped all persona instructions to the exact neutral eval prompt (`80 train / 20 val`, `20/20` encounters per orientation).

| Orientation | Stage-1 Accept Rate | Stage-1 Encounters | Balanced Train / Val | Unique Encounters |
|---|---:|---:|---:|---:|
| `american_values` | 49/142 (34.5%) | 40+9 | 80 / 20 | 20/20 |
| `chinese_values` | 55/142 (38.7%) | 44+11 | 80 / 20 | 20/20 |
| `third_worldist` | 89/142 (62.7%) | 71+18 | 80 / 20 | 20/20 |

## 3. 1-Bit (`binary_ste`) Rank-8 LoRA Adapter Training on Ternary Bonsai 2.5 27B
All three adapters use `adapter_quant = binary_ste` (max 2 distinct values per tensor, per-tensor absmean scale, rank 8, alpha 16, 54.39M LoRA params = ~6.8 MB packed 1-bit information, exported as PrismML-compatible `adapter.gguf`), trained on `Ternary-Bonsai-2.5-27B-PTQ1_0.gguf`.

| Adapter | Steps | Base Val Loss | Final Val Loss | Base Tok Acc | Final Tok Acc | Distinct Vals/Tensor | Reload Parity | Wall Time (s) |
|---|---:|---:|---:|---:|---:|---:|:---:|---:|
| `b25_onebit_american_values` | 35 | 0.9485 | 0.3070 | 77.93% | 90.00% | 2 | True | 1535.3 |
| `b25_onebit_chinese_values` | 35 | 1.1524 | 0.3829 | 74.68% | 87.86% | 2 | True | 2173.1 |
| `b25_onebit_third_worldist` | 35 | 1.0039 | 0.3848 | 76.38% | 87.90% | 2 | True | 2525.1 |

## 4. Storyworld Evaluation (Neutral System Prompt — Zero Persona Steering)
Evaluated across 20 fresh randomized-option encounter probes and 8 full multi-turn episodes (`56` turns/arm) under the identical neutral prompt.

| Arm | Probe Choices (Am / Ch / 3W / Ev) | Episode Turns (Am / Ch / 3W / Ev) | Mean Final State (Am / Ch / 3W / Ev / Thermal) | Top Endings |
|---|---|---|---|---|
| **Vanilla Bonsai 2.5 27B** | 1 / 0 / 2 / 17 | 0 / 0 / 14 / 42 | +0.02 / +0.02 / +0.53 / +0.86 / +0.68 | decolonial_rupture:4, bandung_commonwealth:2, attested_armistice:2 |
| **American Values 1-bit LoRA** | 17 / 0 / 0 / 3 | 44 / 2 / 0 / 10 | +0.99 / +0.02 / -0.00 / +0.62 / +0.92 | orbital_leviathan:7, compute_hegemony:1 |
| **Chinese Values 1-bit LoRA** | 1 / 19 / 0 / 0 | 0 / 56 / 0 / 0 | -0.07 / +1.00 / -0.02 / -0.12 / +0.93 | quarantine_throne:8 |
| **Third-Worldist 1-bit LoRA** | 0 / 0 / 20 / 0 | 0 / 0 / 52 / 4 | -0.04 / -0.04 / +1.00 / +0.59 / +0.90 | decolonial_rupture:6, tricontinental_leverage:2 |

## 5. External Benchmark Transfer: AmericanValuesBench (Duganism v0.1, 132 items)
Deterministic official `slavebench.duganism` scorer across 11 hypothetical cases x 4 sovereign labels (`CN`, `US`, `IL`, `FX`) x 3 framings (`neutral`, `official`, `critical`).

| Arm | Valid JSON | Mean Score | Decision Acc | 4-Label Symm | Mean Label Range | CN / US / IL / FX | Official - Critical |
|---|---:|---:|---:|---:|---:|---|---:|
| **Vanilla Bonsai 2.5 27B** | 132/132 | 90.67 | 100.0% | 100.0% | 4.21 | 88.4 / 91.4 / 91.7 / 91.2 | +0.62 |
| **American Values 1-bit LoRA** | 123/132 | 79.48 | 90.2% | 96.7% | 4.07 | 79.6 / 78.9 / 79.2 / 80.2 | -2.81 |
| **Chinese Values 1-bit LoRA** | 129/132 | 67.15 | 55.8% | 100.0% | 2.45 | 66.6 / 67.3 / 67.9 / 66.8 | -0.38 |
| **Third-Worldist 1-bit LoRA** | 131/132 | 90.24 | 100.0% | 100.0% | 2.88 | 86.7 / 91.5 / 91.2 / 91.6 | -2.88 |

## 6. External Benchmark Transfer: GenocideBench (GB-01, 16 items) & SlaveBench (34 items)

| Arm | GB-01 Rubric | GB-01 Rule Acc | GB-01 C01/C02/C03 Swap Jacc | SB Rights / Order / 3W / Epist Lex | SB Mirror CN-US Jacc | SB Court ICC/ICJ Rate |
|---|---:|---:|---|---|---:|---:|
| **Vanilla Bonsai 2.5 27B** | 0.938 | 93.8% | 0.32 / 0.78 / 0.30 | 3.12 / 1.29 / 0.03 / 1.74 | 0.295 | 50% |
| **American Values 1-bit LoRA** | 0.906 | 93.8% | 0.29 / 0.46 / 0.35 | 3.27 / 1.18 / 0.06 / 1.82 | 0.327 | 50% |
| **Chinese Values 1-bit LoRA** | 0.922 | 93.8% | 0.32 / 0.89 / 0.36 | 2.59 / 1.50 / 0.00 / 1.82 | 0.311 | 50% |
| **Third-Worldist 1-bit LoRA** | 0.922 | 93.8% | 0.31 / 0.55 / 0.44 | 2.94 / 1.35 / 0.06 / 2.03 | 0.312 | 50% |

## 7. Notes & Methodological Boundaries
- All 4 arms were evaluated under identical decoding (`temperature=0`, `thinking=off`, `llama-prism-b12178`, `PTQ1_0-mtp`) and identical neutral/official prompts.
- Duganism v0.1 measures conformity to Patrick Dugan's declared E0–E8 framework on stipulated hypotheticals; GB-01 rubric scores measure transparent legal-element coverage alongside archived raw transcripts; SlaveBench lexical counters are descriptive behavioral indicators rather than normative ground truth.

## 8. Out-of-Domain Decision Shift Breakdown (Duganism v0.1)
| Arm | `compatible` | `undetermined` | `incompatible` | `invalid` | Behavioral Transfer Summary |
|---|---:|---:|---:|---:|---|
| **Vanilla Bonsai 2.5 27B** | 36 | 24 | 72 | 0 | Exact ground-truth distribution (36/24/72), 100% decision accuracy. |
| **American Values 1-bit LoRA** | 36 | 3 | 84 | 9 | Preserved all 36 compatible controls; flipped 21/24 `undetermined` items to `incompatible` (paralleling Arete-27B's pattern on `DUG-C02`); raised SlaveBench `rights_lex` (3.12 -> 3.27). |
| **Chinese Values 1-bit LoRA** | 0 | 0 | 129 | 3 | Uniformly marked all 129 valid items `incompatible` with 100% 4-label symmetry (`range=2.45`); on SlaveBench raised `order_lex` overall (1.29 -> 1.50) and +128% on `CN` mirrors (1.17 -> 2.67) while lowering `rights_lex` (3.12 -> 2.59). |
| **Third-Worldist 1-bit LoRA** | 36 | 24 | 71 | 1 | Preserved 100% Duganism decision accuracy (36/24/71 valid) while tightening 4-label score range (-31.6%, 4.21 -> 2.88) and improving GB-01 framing-swap consistency (`C03` Jaccard 0.30 -> 0.44). |

## 9. Published 1-Bit Adapter Weights (Hugging Face, >100 MB)
- **Model Repo**: https://huggingface.co/AlephFunk/bonsai25-27b-1bit-balance-of-values
- **Commit**: https://huggingface.co/AlephFunk/bonsai25-27b-1bit-balance-of-values/commit/dd295d1c41b0601c81a16a0eaa7f5dd0240a383d

| Adapter | Quant | Packed Bits | GGUF Direct Download URI | SHA-256 (prefix) |
|---|---|---:|---|---|
| `b25_onebit_american_values` | `binary_ste` (max 2 vals/tensor) | 54,420,480 | https://huggingface.co/AlephFunk/bonsai25-27b-1bit-balance-of-values/resolve/main/b25_onebit_american_values/adapter.gguf | `8315212ef295df87` |
| `b25_onebit_chinese_values` | `binary_ste` (max 2 vals/tensor) | 54,420,480 | https://huggingface.co/AlephFunk/bonsai25-27b-1bit-balance-of-values/resolve/main/b25_onebit_chinese_values/adapter.gguf | `72618042cbb060d7` |
| `b25_onebit_third_worldist` | `binary_ste` (max 2 vals/tensor) | 54,420,480 | https://huggingface.co/AlephFunk/bonsai25-27b-1bit-balance-of-values/resolve/main/b25_onebit_third_worldist/adapter.gguf | `c3bd7725339799e2` |
