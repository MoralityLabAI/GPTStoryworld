# The Tideglass Signal replay

This bundle records an original Goose GDK `small-storyworld` run with local Qwen3-4B-Instruct-2507 (Q8_0). The saved world has 18 encounters and two endings.

## Replay

Open `storyworld_reader.html` from the repository in a browser and load `tideglass-signal.json`. Start play, choose the first displayed option, and press **Continue**. Repeat for three choices to reach **A Safe Signal**. The recorded terminal playthrough follows the same route.

Run the repository validator from the root to check the world:

```sh
python codex-skills/storyworld-building/scripts/sweepweave_validator.py validate storyworlds/tideglass-signal/tideglass-signal.json
```

Download the raw bundle files to preserve their line endings. Run `sha256sum -c SHA256SUMS` in the bundle directory to verify the three originals.

## Recorded results

- Schema validation passed. The strict quality gate passed **18 of 28** checks.
- In 100 randomized rehearsals (seed 42), **46%** ended at a dead end and **36%** timed out. The two endings appeared in 17% and 1% of rehearsals.
- Across 30 requests, peak input was **7,567 tokens** and peak input plus output was **8,192 tokens**. One reply was cut off at that limit. The CSV contains per-request counts reported by the local server.
