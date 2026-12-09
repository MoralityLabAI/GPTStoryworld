---
name: gemini-diplomacy-and-moral-quandaries
description: Gemini-optimized skill for authoring multi-actor diplomacy, betrayal/reputation memory, moral hysteresis, and constitutional alignment storyworlds with verified cross-surface JS-to-SweepWeave parity.
---

# Gemini Diplomacy, Moral Quandaries & Constitutional Alignment

Use this skill when building multi-actor geopolitical diplomacy, moral-dilemma, or constitutional-alignment storyworlds (synthesizing `diplomacy-negotiation-storyworld`, `moral-quandary-storyworlds`, `balance_of_reason`, `balance_of_values_2027`, and `7-15-2026-constitutional-alignment-evals-v2`).

## 1. Dramatic & Structural Architecture

1. **Multi-Actor Cast & Asymmetric Beliefs:** Model 3–12 actors/factions with explicit actual traits (`Authority`, `Mercy`, `Legitimacy`, `Escalation`, `Cooperation`) and directional `pValue` / `p2Value` trust/suspicion beliefs so betrayals leave persistent hysteresis rather than resetting between scenes.
2. **Genuine Moral Trade-Offs (No Dominant "Saint" Choice):** Every non-ending encounter must present 2–4 defensible choices where gaining on one value axis imposes a measurable cost on another axis or alienates an autonomous constituency.
3. **Autonomous Constituency Countermoves:** Separate player policy actions from independent faction countermoves (as in `storyworlds/balance_of_reason/storyworld.json`) so actors react to accumulated reputation, not just the latest turn.
4. **Constitutional & Ending Separation:** Design 4–15 distinct endings covering principled compromise, institutional capture, collapse/brinkmanship, quiet defection, and earned secret syntheses — plus one low-priority fallback ending (`desirability = -0.25`) so zero play paths ever dead-end.

## 2. Cross-Surface Parity & Verification Discipline

When pairing a bespoke browser frontend (`index.html` / `engine.mjs` / `storyworlds/top20_visual_suite/`) with a compiled SweepWeave JSON world:
1. Keep canonical source cards or SweepWeave JSON as the single source of truth; verify deterministic trace replay across both surfaces.
2. Preserve exact `Nudge` clamping (`[-1, 1]`) and tie-breaking (`creation_index` ascending on equal desirability).
3. Validate with `sweepweave_validator.py` (`0` errors) and run `>=150` Monte Carlo episodes verifying `0` dead ends and balanced ending distribution across distinct value policies (cooperative, hawkish, institutionalist, erratic).
4. Pair with a fitting visual engine from `../storyworld-visual-styles/SKILL.md` (e.g., 16-bit Grand Strategy Pixel, Cyanotype Subsea Blueprint, Parchment Tactical War Map, or Brutalist Swiss Editorial Triage).

## 3. Portable Validation Commands (Repo Root)
```bash
# Validate diplomacy / turn-trace core package
python storyworld/validators/validate_storyworld.py storyworld/examples/diplomacy_min.json
python -m unittest storyworld.tests.test_turn_trace_export storyworld.tests.test_pluto_strategic_dag -v

# Validate SweepWeave storyworld JSON
python codex-skills/storyworld-building/scripts/sweepweave_validator.py validate <world.json>
```
