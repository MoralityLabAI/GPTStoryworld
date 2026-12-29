# StoryworldLean — Lean 4 Formalization of GPTStoryworld Hilbert/Metric Geometry, Standards & Thoroughness

Zero-dependency Lean 4 (`v4.35.0`) formal verification library and storyworld-to-Lean proof generator for **GPTStoryworld / SweepWeave 0.1.9**.

Every core theorem is **100% kernel-verified** (zero `sorry`, zero `native_decide`, zero custom axioms — verified by `StoryworldLean/AxiomAudit.lean`).

## Package Architecture

| Module | Contents |
| :--- | :--- |
| [StoryworldLean/ExactRat.lean](StoryworldLean/ExactRat.lean) | Exact `SCALE = 10000` fixed-point `Int` arithmetic, `iabs`, `clampB`, `mulScaled`, transparent exact rationals `Q`, and Storytron asymptotic Nudge boundedness (`Q.nudgeAsym_in_bounds`). |
| [StoryworldLean/HilbertMetric.lean](StoryworldLean/HilbertMetric.lean) | Weighted Hilbert space `Vec d`, Lagrange identity, Cauchy–Schwarz, Parallelogram law, Polarization, Pythagorean theorem, Dirac/L1/L∞ metric axioms & norm sandwiches, DAG trajectory Lipschitz bounds, **HG-01** Clifford 2-generator identity (`HG-2`), tensor kernel (`HG-1`), inverse Voronoi halfspaces (`HG-01/T1`), rank obstruction (`HG-01/T2`), projection margin (`HG-01/T3`), and 9D Hilbert pathing basis. |
| [StoryworldLean/SweepWeave.lean](StoryworldLean/SweepWeave.lean) | Full SweepWeave 0.1.9 script AST (`NumExpr`, `BoolExpr`), operational semantics (explicit consequences + `"wild"` spool routing), `stepExec_preserves_inBounds`, `runTrace_preserves_inBounds`, **HGW-03** bounded inclination theorem (`hgw03_bounded_inclination`), and sound interval abstract interpretation (`evalNumInterval_sound`, `evalBoolInterval_sound`). |
| [StoryworldLean/Standards.lean](StoryworldLean/Standards.lean) | Formal GPTStoryworld skills & standards: First-Pass Zero-Defect (`antiSoftlock_guarantees_legal_option`), Production Floor density, `ThoroughnessConfig`, **EvalMath** 95/95 nonparametric sham sample-size theorem (`N = 59` exact sharp floor), and **EVAL-REV-01** Brier orthogonal decomposition. |
| [StoryworldLean/Thoroughness.lean](StoryworldLean/Thoroughness.lean) | Formal definitions, decidable checkers, soundness theorems, and metric-obstruction refutation theorems for all 4 thoroughness checks (`EncounterMetricAttainable`, `GatedOptionAttainable`, `OptionDecisionRelevant`, `effectsProportionate_uniform_bound`, `checkSoundEnclosure_sound`, `verifyFullThoroughness_sound`). |
| [StoryworldLean/Codec.lean](StoryworldLean/Codec.lean) | Linear-time prefix-token parser for compact `.swlean` bundles used by the native `storyworld_check` binary on 100–300+ encounter epics. |
| [StoryworldLean/AxiomAudit.lean](StoryworldLean/AxiomAudit.lean) | `#print axioms` verification harness certifying zero `sorryAx` and zero custom axioms across 39 flagship theorems. |
| [../tools/lean_storyworld_generator.py](../tools/lean_storyworld_generator.py) | Storyworld JSON → Lean 4 generator, metric witness synthesizer, sound DAG enclosure builder, and multi-mode (`kernel` / `compiled` / `native`) verifier CLI. |
| [../tools/run_lean_corpus_audit.py](../tools/run_lean_corpus_audit.py) | Batch Lean 4 verification harness across repository storyworlds. |

## Quick Start

```bash
# Build the Lean 4 library and native storyworld_check binary
cd lean && lake build

# Verify zero sorry / zero custom axioms
cd lean && lake env lean StoryworldLean/AxiomAudit.lean

# Generate & formally verify any SweepWeave 0.1.9 storyworld JSON
cd ..
PYTHONIOENCODING=utf-8 python tools/lean_storyworld_generator.py \
  InkyWorlds/hat-that-held-the-moon/storyworld.json \
  --out-lean lean/Examples/HatHeldMoon.lean \
  --out-json lean/reports/hat_held_moon_audit.json \
  --out-md lean/reports/hat_held_moon_report.md

# Run synthetic pass + adversarial defect kernel test suite
PYTHONIOENCODING=utf-8 python -m unittest discover -s lean/tests -p "test_*.py" -v
```

## Checked-In Generated Examples & Corpus Report

- [Examples/CalibratedMeridian.lean](Examples/CalibratedMeridian.lean) — Calibrated 3-layer (`actual`/`p1`/`p2`) reference storyworld with `Absolute Value` secret gate passing all 4 checks (`master_thoroughness_certified`) in Lean 4's kernel (`~2.5s`).
- [Examples/HatHeldMoon.lean](Examples/HatHeldMoon.lean) — Real published 20-encounter storyworld (`InkyWorlds/hat-that-held-the-moon/storyworld.json`) passing all 4 thoroughness checks in Lean 4's kernel (`~10s`).
- [Examples/FifthTestimonyP2.lean](Examples/FifthTestimonyP2.lean) — Real `p1`/`p2` murder mystery where Lean 4's kernel diagnoses decision-inert inclination dominance (`r3` dominating `r1`/`r2`) and 3 resulting unattainable endings (`~23s`).
- [reports/CORPUS_AUDIT_REPORT.md](reports/CORPUS_AUDIT_REPORT.md) — Full multi-world Lean verification report across repository storyworlds (6 to 300 encounters).
