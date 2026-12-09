# Schema Repair & Zero-Softlock Playbook

Real-world failure patterns diagnosed and repaired across GPTStoryworld's Top 20 corpus (see `storyworlds/tools/improve_top20_storyworlds.py`):

1. **Stage-1 Early Return Hiding Stage-2 Errors (`first_and_last_men_complete.json`):**
   - Missing top-level `modified_time` caused the validator to stop after 1 error, hiding 401 deeper errors (400 missing `consequence_id` values + 1 empty `spool_secrets`).
   - **Rule:** Always re-run `sweepweave_validator.py` after every repair pass until it reports `0` errors on two consecutive runs.

2. **`prompt_script` Without `text_script` (`first_and_last_men_complete.json`):**
   - Legacy generators wrote encounter prose only to `prompt_script`, causing standard readers to render blank pages.
   - **Rule:** Materialize `text_script` mirroring `prompt_script` while preserving encounter key ordering.

3. **Empty `consequence_id` & Dangling Spool References (`ottoman_qadi.json`):**
   - 1,096 reactions had `""` instead of `"wild"`, and `spool_age_2` referenced a nonexistent `page_legacy_of_debate`.
   - **Rule:** Normalize empty/invalid `consequence_id` to `"wild"` and filter every spool's `encounters` array against the world's valid encounter IDs.

4. **All-Options-Gated Softlocks (`gaza_doctor.json`, `validated_macbeth_reinforced.json`):**
   - Putting `visibility_script` thresholds on *every* option of an encounter caused 16.7% of random runs in `gaza_doctor.json` (25/150) and 1/150 in `macbeth` to hit 0 visible options.
   - **Rule:** Guarantee option `0` (the baseline/default human response) on every non-ending encounter has `visibility_script: true` and `performability_script: true`.

5. **Double-Encoded UTF-8 Mojibake (`ottoman_qadi.json`):**
   - Strings like `SÃ¼leyman` break literary immersion.
   - **Rule:** Run a Latin-1 -> UTF-8 mojibake repair pass on non-frozen worlds and verify zero stray `Ã`/`â€` sequences remain.

6. **Unconditional Fallback Ending Priority (`first_and_last_men_complete.json`):**
   - When every ending has strict `Logical And` gates, players can exhaust scenes and dead-end. Setting one ending to `acceptability_script: true` with `desirability = 0.0` alongside other `0.0` endings causes the fallback to win too often.
   - **Rule:** Give the universal fallback ending a lower desirability (`-0.25`) while earned gated endings score higher (`+0.5` or trait-weighted formulas).
