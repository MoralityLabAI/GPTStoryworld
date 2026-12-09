# Gemini Whole-World Authoring Workflow

## Model-Tier Routing
- **Gemini Pro / High (long-context + deep reasoning):** World Bible design, whole-world SWMD-0 narrative continuity pass, multi-act foreshadowing, `pValue`/`p2Value` slope calibration, ending-gate balancing, and causal/provenance audits.
- **Gemini Flash:** Rapid encounter-card drafts, repetitive boilerplate repairs, local GDK bounded-context loops, and automated browser playtest QA via the `browser` subagent.
- **Gemini Image Generation (`image-generator`):** Pre-rendered 16:9 key art plates for illustrated visual styles (see `../../storyworld-visual-styles/SKILL.md`).

## Full Operator Coverage Contract (SweepWeave 0.1.9)
Any custom JS or Python runtime evaluating repository storyworlds must implement all 14 operators observed across the Top 20 corpus:
- **Arithmetic & Clamping:** `Nudge` (clamped `[-1, 1]`), `Addition`, `Subtraction`, `Multiplication`, `Absolute Value`, `Maximum`, `Minimum`, `Arithmetic Mean`, `Blend` (`w in [-1, 1]` mapped via `t = (w + 1)/2`).
- **Logic & Branching:** `Arithmetic Comparator` (`GTE`, `LTE`, `GT`, `LT`, `EQ`, `NEQ` and full English names), `And` / `Logical And`, `Or` / `Logical Or`, `Not`, `If Then`.
- **Pointers:** `Bounded Number Pointer` (1-, 2-, and 3-element `keyring` with optional `coefficient`), `Bounded Number Constant`, `Boolean Constant`, `String Constant`.
- **Effects:** `Bounded Number Effect` and `Spool Effect` (plus `activate_spools` / `deactivate_spools` on reactions).

Reference implementation: `storyworlds/top20_visual_suite/sweepweave_engine.mjs`.
