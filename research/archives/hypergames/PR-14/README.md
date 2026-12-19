# HG-08: Active causal support discovery

[Original PR #14](https://github.com/MoralityLabAI/GPTStoryworld/pull/14) · [Pinned full report](https://github.com/MoralityLabAI/GPTStoryworld/blob/d9da2ab1a5d5a6a275c485ee4ad2dd5e096ac0ba/verifiers_envs/storyworld-hypergames-env/Hypergames/single_player/HG08_RESULTS.md) · [Provenance](MANIFEST.json)

The public synthetic census contains 3,840 records. Exact-support gates H1–H4 passed. In the native-1024, rank-one, 128-query condition, adaptive support discovery succeeded on 24/24 seeds versus 0/24 for singleton scanning and 10/24 for a fixed partition. The group-query oracle is stronger than the singleton interface. The matched recurrent CPU experiment failed its registered H5 gate (1/6 paired wins; 4/6 required), with all models abstaining across 48 fits.

## Scope

The target independently added a different registration and runner at the same paths. Neither was overwritten. The original head preserves the implementation and preregistration; this archive imports no workflows, per-episode traces or HG-09 files. This is historical development evidence, not a new replay or a release.
