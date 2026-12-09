---
name: gemini-small-storyworld-builder
description: Bounded-context (<=8K) storyworld authoring and schema-repair skill tuned for Gemini Flash, Flash-Lite, and local GDK/MCP encounter-card loops.
---

# Gemini Small Storyworld Builder

Use this skill for fast, low-cost, bounded-context authoring with **Gemini Flash / Flash-Lite** or local models via the **Goose GDK app (`gdk/`)** and `mcp-storyworld-encounter`.

## 1. Budget & Context Contract
- Keep single-turn prompts at or below **8K tokens** (`reserve_output=1024`, encounter card `<=2.5K tokens`, newest 2 long tool outputs kept, older long results elided to one-line references — matching `gdk/src/agent.rs`).
- Operate on **one encounter card at a time** (`encounter_card`, `encounter_edit_text`, `option_add`, `reaction_set`, `encounter_add`) instead of dumping whole worlds into small-model context.
- Keep all IDs stable (`page_*`/`enc_*`, `opt_*`, `rxn_*`) and preserve SWMD-min YAML frontmatter (`title`, `storyworld_id`, `state_variables`, `endings`).

## 2. Six-Phase Bounded Assembly Loop
1. `plan` — compact JSON objective, cast, and ending targets (no prose wrapper).
2. `characterize` — concise voice, trait polarity, and dramatic tension notes.
3. `encounter_build` — emit one valid SWMD encounter block (2–3 options, 2–3 reactions per option, bounded effects).
4. `act_complete` — verify spool transitions and causal continuity across the act.
5. `recharacterize` — update external memory (`encounter_index.jsonl`, `world_card.json`, `change_ledger.md`).
6. `late_stage_holistic` — chunk-aware review from summaries + ending reachability check.

## 3. Mandatory First-Pass Gate & Schema Repair Checklist (Camelot, FLM & Tideglass Lessons)
Prevent every small-model and ad-hoc generator failure mode **on the first pass** before exporting or claiming SweepWeave compatibility:
1. Run the single-command first-pass preflight gate:
   ```bash
   python gemini-skills/scripts/preflight_first_pass.py <world.json> --runs 100 --strict-warnings
   ```
2. Ensure top-level `storyworld_title`, `about_text`, `creation_time`, and `modified_time` are written on draft 1 (so Stage-1 validation never masks Stage-2 errors).
3. Materialize explicit `"encounters": [...]` lists inside every spool with verified existing encounter IDs only, and set `"starts_active": true` on starting (and unactivated ending) spools.
4. Materialize `text_script` on every encounter, option, and reaction (never rely solely on `prompt_script`), with clean UTF-8 and **zero** scaffold/template strings (such as `Option 1 reaction 1 leans toward...`, `TODO`, or `TBD`).
5. Ensure every reaction has a valid `consequence_id` (`"wild"` or an existing encounter ID — never `""` or `null`).
6. Guarantee Option `0` on every non-ending encounter is unconditionally visible & performable (`visibility_script: true`, `performability_script: true`) so players never softlock, and set any universal fallback ending to desirability `-0.25` below earned endings.
7. Run `gdk` interactive play or `world_rehearse` and record both `model_parse_ok` (raw output) and `parse_ok` (after deterministic repair).

## 4. Portable Commands (Repo Root)
```bash
# Validate GDK MCP tests
PYTHONPATH=gdk python -m unittest discover -s gdk/tests -p "test_*.py" -v

# Seed -> Validate -> Export SWMD-min -> Index
python codex-skills/storyworld-building/scripts/fresh_storyworld_seed.py --help
python codex-skills/storyworld-building/scripts/sweepweave_validator.py validate <world.json>
python codex-skills/storyworld-building/scripts/json_to_swmd.py <world.json> <world.swmd.min.md> --mode minified
python codex-skills/small-storyworld-builder/scripts/swmd_encounter_index.py --swmd <world.swmd.min.md> --out-dir <out_dir>
```
