# Lean Storyworld Generator Contract (`tools/lean_storyworld_generator.py`)

## 1. Exact SweepWeave JSON Lowering

The generator reads any SweepWeave 0.1.9 JSON file (UTF-8 / UTF-8-BOM) and lowers it deterministically into `StoryworldLean` IR with `SCALE = 10000`:

| SweepWeave JSON Node | Lowered `StoryworldLean` AST | Semantics |
| :--- | :--- | :--- |
| `Bounded Number Constant` | `NumExpr.const v` | Exact rational-rounded `round(v * 10000)` |
| `Bounded Number Pointer` | `NumExpr.var idx coeff` | `mulScaled (stateGet s idx) coeff` (supports 1/2/3-element keyrings) |
| `Addition` / `Subtraction` / `Multiplication` | `.add` / `.sub` / `.mul` | Exact `Int` ops (`mulScaled` via `Int.tdiv` toward zero) |
| `Absolute Value` | `.abs` | `iabs` |
| `Maximum` / `Minimum` / `Arithmetic Mean` | `.max` / `.min` / `.divNat` | Exact integer ops |
| `Nudge` | `.nudge cur delta` | `clampB (cur + delta)` into `[-10000, 10000]` |
| `Blend` | `.blend a b w` | `clampB (((SCALE - w)*a + (SCALE + w)*b) / (2*SCALE))` |
| `If Then` | `.ite cond t f` | Conditional evaluation |
| `Arithmetic Comparator` (`GTE`/`LTE`/`GT`/`LT`/`EQ`/`NEQ`) | `BoolExpr.cmp op a b` | Exact integer comparison |
| `And` / `Or` / `Not` / `Boolean Constant` | `.and` / `.or` / `.not` / `.bconst` | Exact boolean connectives |
| `Bounded Number Effect` / `Spool Effect` | `Effect.setBNumber` / `Effect.setSpool` | Applied in listed order; `consequence_id == "wild"` routes via `selectNextWild` |

## 2. Three-Phase Witness Synthesis & Sound DAG Enclosures

1. **Phase 1 (Diverse State-Space BFS):** Explores legal trajectories from `initExec`, keeping up to `28` distinct states per encounter plus states that achieve new extrema along gate-referenced coordinates.
2. **Phase 2 (Directional & L1-Extremizing Rollouts):** Runs biased rollouts (uniform, gated-preferring, branch-biased, and maximum-L1-displacement) to reach deep acts and corner secret gates.
3. **Phase 3 (Targeted Metric-Guided Beam Search):** For any remaining unwitnessed encounter or gated option, computes reverse graph distance plus metric gate deficit and runs targeted beam search.
4. **Inductive DAG Sound Enclosure (`compute_sound_enclosure`):** Iterates sound interval propagation (`applyEffectsInterval`) with widening to a verified fixed point (`checkSoundEnclosure = true`). Whenever an encounter or gated option is unwitnessed and evaluates to `.alwaysFalse` on its sound enclosure, the generator emits an explicit **Lean kernel refutation theorem** (`encounter_metric_obstruction` / `gatedOption_metric_obstruction`).

## 3. Exact Parity & Zero-`sorry` Policy

- Every numeric operation in Python mirrors Lean 4 bit-for-bit (`tdiv`, `clamp_b`, `mul_scaled`, `eval_num`, `eval_bool`, `select_reaction_idx`, `select_next_wild`).
- Generated `kernel` modules NEVER emit `sorry`, `axiom`, or `native_decide` — every positive theorem composes `by decide` with a kernel-proved soundness theorem (`verifyAllEncountersAttainable_sound`, `verifyAllGatedOptionsAttainable_sound`, `verifyAllOptionsDecisionRelevant_sound`, `effectsProportionate_uniform_bound`, `verifyFullThoroughness_of_parts`).
- Generated `compiled` and `native` (`.swlean` via `StoryworldLean.Codec`) runs verify exact 8-way boolean parity across all checks against Python's audit summary and exit non-zero on any discrepancy.
