# BOV-02: Binary behavioral adapters

[Original PR #25](https://github.com/MoralityLabAI/GPTStoryworld/pull/25) · [Pinned full report](https://github.com/MoralityLabAI/GPTStoryworld/blob/f41f7e09e0a3e34e7939b91ba6394a7c8b1d52c3/benchmarks/bov_02/README.md) · [Provenance](MANIFEST.json)

Three saved weight updates were nearly orthogonal (pairwise effective cosines 0.00345–0.00431). A 48-call pilot spanning two authored decision worlds and a one-item arithmetic check found categorical interactions in 2/6 pair-by-world cells. Orthogonal weights do not prove independent behavioral effects. EvalMath returned REDESIGN_OR_PILOT_ONLY.

## Scope

Only aggregate pilot and geometry receipts were imported. No training rows, raw outputs, model weights, or confirmation prompts. The 72 quarantined prompts received no inference in the pilot; use independently held fresh roots rather than treating the original draft's prompts as sealed. This is historical development evidence, not a new replay or a release.
