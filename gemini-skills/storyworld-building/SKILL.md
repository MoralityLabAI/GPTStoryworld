---
name: gemini-storyworld-building
description: Gemini-optimized end-to-end SweepWeave 0.1.9 storyworld authoring, schema repair, SWMD whole-world prose revision, Monte Carlo playability balancing, and multimodal browser QA.
---

# Gemini Storyworld Building

Use this skill when creating, repairing, enriching, or balancing a **SweepWeave 0.1.9** storyworld in `GPTStoryworld` using Gemini (Pro / High / Flash), Antigravity, or Gemini CLI.

## 1. Core Principles (Gemini Advantage)

1. **Whole-World Coherence + Deterministic Writes:** Use Gemini's large context window to read the complete SWMD representation, character cast, spool topology, and ending gates together so pacing, callbacks, and voice stay coherent across acts — while delegating all structural JSON mutations to deterministic Python scripts (`codex-skills/storyworld-building/scripts/` or `storyworlds/tools/`) and validating every write.
2. **Portable Commands Only:** Resolve every script relative to the repository root (`REPO=$(git rev-parse --show-toplevel)`). Never hardcode absolute user or drive paths.
3. **Preserve JSON Key Order & Frozen Fixtures:** Preserve existing SweepWeave JSON key order for downstream Godot/SweepWeave parsers. Before editing any world under `benchmarks/`, `Gemini Carbon/`, or `storyworlds/` with a `SHA256SUMS` / `validation.json` / frozen replay test, verify whether it is a frozen benchmark fixture; never mutate frozen fixtures in place.
4. **Separate Four Verification Bars:** Report these four checks independently — never conflate them:
   - **Schema validity** (`sweepweave_validator.py` -> `0` errors)
   - **Playability & softlock freedom** (Monte Carlo rehearsal -> `0` dead ends, `0` timeouts, balanced reachable endings)
   - **Quality-gate artistry floor** (`storyworld_quality_gate.py`)
   - **Live browser playtest & multimodal visual QA** (actual play in `storyworlds/top20_visual_suite/` or `storyworld_reader.html`)

## 2. First-Pass Zero-Defect Invariants (Prevent Regressions on Draft 1)

Enforce these eight invariants **during initial authoring**, not as an afterthought:

1. **No Template-Clone Drift:** Never clone a base JSON without immediately replacing `storyworld_title`, `about_text`, and opening encounter text — verify prose matches the target title before running any downstream pipeline.
2. **All Required Top-Level Keys Up Front:** Always emit `IFID`, `storyworld_title`, `about_text`, `creation_time`, `modified_time`, `characters`, `authored_properties`, `spools`, and `encounters` together so Stage-1 validation never masks Stage-2 errors.
3. **Always Emit `text_script` + Clean UTF-8 + Zero Placeholder Prose:** Every encounter, option, and reaction must carry a populated `text_script` (never `prompt_script`-only), written with `ensure_ascii=False`, zero mojibake (`Ã`, `â€`), and zero scaffold placeholders (`Option N reaction M`, `TODO`, `TBD`).
4. **Explicit Spools & Valid Consequences:** Populate `spools[*].encounters` with verified existing encounter IDs only, set `starts_active: true` on starting spools *and* any endings spool not activated by a `Spool Effect`, and set every reaction `consequence_id` to `"wild"` or a verified encounter ID (never `""` or `null`).
5. **Anti-Softlock Baseline Option:** Option `0` of every non-ending encounter MUST have `visibility_script: true` and `performability_script: true` so players can never hit zero visible choices.
6. **Fallback Ending Priority Separation:** Include one universal fallback ending (`acceptability_script: true`) with negative desirability (`-0.25`) so earned gated endings (`+0.3` to `+0.8` or trait-weighted) always win when met while dead-end rate stays `0%`; keep secret endings in the `5%–25%` rehearsal band.
7. **Frozen-Fixture Guard:** Before modifying any world in place, check for sibling receipt files (`SHA256SUMS`, `validation.json`, `hyperworld_manifest.json`, `audit.json`). Never mutate frozen fixtures in place.
8. **Single-Command First-Pass Preflight Gate:** Run after your very first write and after every revision:
   ```bash
   python gemini-skills/scripts/preflight_first_pass.py <world.json> --runs 100
   ```
   Do not move on to polish or publishing until `ok: true` (`0` errors, `0` dead ends, `0` timeouts) and all actionable warnings (all-gated softlocks, template prose leaks) are resolved.

## 3. Full-Lifecycle Workflow

### Phase A — Inspect & Plan
1. Validate the input world (or seed a new world via `codex-skills/storyworld-building/scripts/fresh_storyworld_seed.py` or `one_shot_factory.py`):
   ```bash
   python codex-skills/storyworld-building/scripts/sweepweave_validator.py validate <world.json>
   ```
2. Export full SWMD-0 for whole-world prose inspection:
   ```bash
   python codex-skills/storyworld-building/scripts/json_to_swmd.py <world.json> <world.swmd.md>
   ```
3. Audit playability and ending reachability before editing (see `references/REPAIR_AND_PLAYABILITY_PLAYBOOK.md`).

### Phase B — Two-Stage Schema & Softlock Repair (Before Artistry)
Never run prose polish or balancing on a broken schema. Remember that `sweepweave_validator.py` returns early on top-level missing keys (stage 1) before checking spools/encounters/reactions (stage 2):
- **Top-level keys:** Ensure `IFID`, `storyworld_title`, `about_text`, `creation_time`, `modified_time`, `characters`, `authored_properties`, `spools`, `encounters` are present.
- **Encounter text:** Ensure every encounter has `text_script` (if legacy exports emitted `prompt_script` only, materialize `text_script` beside it).
- **Spools:** Populate explicit `"encounters": [...]` arrays on every spool (do not rely solely on encounter-side `connected_spools`), remove dangling IDs, and ensure at least one starting spool has `"starts_active": true`. If no `Spool Effect` activates the endings spool, set `"starts_active": true` on the endings spool as well.
- **Reactions:** Every reaction must have a valid `consequence_id` (`"wild"` or an existing encounter ID — never `""` or `null`).
- **Unconditional-option softlock prevention:** On every non-ending encounter, guarantee at least one option has `visibility_script: true` and `performability_script: true`. Never gate 100% of options on an encounter behind numeric thresholds.
- **Universal fallback ending:** Keep one low-priority (`desirability_script` around `-0.25`) unconditional fallback ending (`acceptability_script: true`) so earned endings (`+0.5` or state-weighted) always take precedence while players can never dead-end.
- **UTF-8 hygiene:** Scan for and repair double-encoded UTF-8 mojibake (`Ã¼`, `â€”`, `â€™`) before writing.

### Phase C — Whole-World Prose & Mechanical Polish
1. Rewrite encounter/option/reaction prose in full SWMD-0 while preserving every `ENC`/`OPT`/`RXN` ID line, then patch cleanly back to JSON without disturbing formulas:
   ```bash
   python codex-skills/storyworld-building/scripts/swmd_patch_json.py \
     --base-json <world.json> --swmd <world.swmd.md> --out-json <world_patched.json>
   ```
2. Maintain **Three-Layer Epistemic Clarity**:
   - Actual traits: bounded `[-1, +1]` (`keyring: ["Trait"]`)
   - First-order beliefs (`pValue`): len-2 keyring (`["pTrait", target_id]`) or prefixed property — bounded belief projections, never frequentist p-values
   - Second-order beliefs (`p2Value`): len-3 keyring (`["p2Trait", believer_id, target_id]`)
3. Give competing reactions on the same option **opposite state slopes** so player choices and prior reputation produce meaningfully different branches.
4. For reaction sensitivity and social access chains, consult `codex-skills/storyworld-building/references/REACTION_SENSITIVITY.md` and `PROVENANCE_ACCESS.md`.

### Phase D — Rehearsal, Quality Gate & Visual Stage Pairing
1. Run strict validation and quality gate:
   ```bash
   python codex-skills/storyworld-building/scripts/sweepweave_validator.py validate <world.json>
   python codex-skills/storyworld-building/scripts/storyworld_quality_gate.py --storyworld <world.json>
   ```
2. Run Monte Carlo rehearsal (target: `0` dead ends, `0` timeouts, all intended endings reachable, no single non-fallback ending dominating `>60%`, secret endings gated cleanly at `5%–25%`).
3. Pair the finished storyworld with a dedicated graphical style using `../storyworld-visual-styles/SKILL.md` and play through in a real browser to catch pacing, typography, or layout issues.

## References
- [Whole-World Gemini Authoring Workflow](references/GEMINI_WHOLE_WORLD_WORKFLOW.md)
- [Schema Repair & Zero-Softlock Playbook](references/REPAIR_AND_PLAYABILITY_PLAYBOOK.md)
- Companion visual skill: `../storyworld-visual-styles/SKILL.md`
- Companion bounded-context skill: `../small-storyworld-builder/SKILL.md`
