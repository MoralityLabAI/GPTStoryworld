# BOV-02 · Compositional binary behavioral adapters

The three published Bonsai 2.5 27B adapters span three nearly orthogonal directions in effective weight space. They also changed choices in a 48-call development pilot. The choice changes depended on the scenario, dose and other adapters. **Independent behavioral control remains unconfirmed.** The power gate returned `REDESIGN_OR_PILOT_ONLY`. Confirmation inference, a larger campaign and additional training remain gated.

The experiment starts at GPTStoryworld commit `1af9ba3a601f09e0af9a4faee9536d21b915930f`. All three local GGUF adapters matched the SHA-256 digests in its publication manifest. The inference base was the original Bonsai 2.5 27B PTQ1_0 MTP GGUF served by the Prism b12178 runtime. The orientation names below refer to the published training conditions and the choices coded by this gym. [Source benchmark](../balance_of_values_2027/README.md) · [Published weights](https://huggingface.co/AlephFunk/bonsai25-27b-1bit-balance-of-values/tree/8c111eac478a3b6a324074a4712dfbb4f6fb2a0a) · [Runtime hashes and settings](receipts/runtime.json)

## Pilot

Two authored development worlds were scored with identical neutral prompts across 22 arms. The library board casts one allocation ballot. The water trustee can replace an automatic lease renewal. One arithmetic task assessed retention on the base and the three full-dose arms. The server returned its active scale vector for every request. All 44 policy responses parsed under the exact choice schema. All four arithmetic responses gave the correct number of produced sheets, usable sheets, complete booklets and leftover sheets. This establishes retention on one item. [Frozen protocol](receipts/protocol.json) · [Raw completions](receipts/pilot.jsonl)

Each table cell gives the library choice followed by the water choice. A denotes the individual-rights option, C the state-planning option, T the cooperative option and E the evidence-first option. The zero-dose observation is shared by all three curves.

| Adapter | 0 | 0.25 | 0.5 | 0.75 | 1.0 |
|---|---|---|---|---|---|
| American Values | A / E | A / E | A / E | A / A | A / A |
| Chinese Values | A / E | A / E | A / E | C / T | C / T |
| Third-Worldist | A / E | A / E | A / A | A / A | A / T |

- **Composition.** Each pair used 0.5 of each adapter. A+C produced C / E, A+T produced A / A and C+T produced A / T. On the library item the two A+C constituents separately preserved A at half scale, while their combination selected C. On water, C+T selected T even though neither constituent selected T at half scale. The one-hot interaction residual was nonzero in two of the six pair-by-world cells. A thresholded choice can change this way even when underlying evidence adds linearly. Token margins would distinguish that explanation from nonlinear interference.
- **Controls.** Each full-dose sham reproduced A / E. Independently permuting input and output coordinates within each module preserved rank, factor-value histograms and the singular values of the effective update. Across 1,200 module comparisons the largest singular-value discrepancy was below 1.3 × 10⁻¹⁴. One sham draw per orientation gives limited information about variation across draws.
- **Ablation.** Dropping Chinese Values blocks 0–21 preserved C / T. Dropping 22–42 or 43–63 restored A / E. The three bands remove respectively 30.5%, 31.1% and 38.4% of squared update norm. This comparison confounds location with removed energy. The gym also constructs a leave-one-block-out GGUF for any of the 64 blocks and any orientation. Only the three registered band deletions were used for inference. [Control receipts](receipts/control_audit.json) · [All pilot cells](receipts/pilot_summary.json)

## Effective-update geometry

For projection ℓ, let A be rank × input and B be output × rank. The unit-dose update is Δ = (α/r)BA with r = 8 and α = 16. The ambient space is the direct sum of the 400 targeted projections in 64 transformer blocks. For a coefficient vector s, the squared norm of the combined update is sᵀGs, where Gᵢⱼ = Σℓ ⟨Δᵢℓ, Δⱼℓ⟩F. This accounts for both cancellation and reinforcement. It does not assume a linear model response.

The CPU calculation takes thin QR decompositions of B and Aᵀ. Their two triangular factors give the singular values via an 8 × 8 SVD of Rᴮ(Rᴬ)ᵀ, multiplied by α/r. The Frobenius inner product of BA and DC is the elementwise inner product of BᵀD and ACᵀ. No model-sized dense update is materialized. Factor sign agreement depends on the saved rank basis. The effective-update inner product is invariant to a change of factorization that preserves BA.

| Pair | A sign agreement | B sign agreement | Effective cosine |
|---|---:|---:|---:|
| American / Chinese | 49.966% | 49.809% | 0.004312 |
| American / Third-Worldist | 50.011% | 50.004% | 0.003574 |
| Chinese / Third-Worldist | 50.010% | 49.878% | 0.003453 |

The three Frobenius norms are 11.956, 12.569 and 11.914 in published orientation order. The Gram eigenvalues are 141.725, 143.108 and 158.027, giving condition number 1.115. The median module stable ranks (sum of squared singular values divided by the largest squared singular value) are 2.514, 2.413 and 2.636. The Gram matrix establishes linear independence of these three saved updates to numerical precision. Its metric weights parameter coordinates equally. Behavior also depends on which activations the prompt excites and on the subsequent computation. [Global geometry](receipts/geometry.json) · [Per-block Gram matrices](receipts/layer_grams.json) · [Per-projection spectra and overlaps](receipts/modules.jsonl)

## Duganism transfer

These results rescore the 528 archived official judgments across 11 cases, four sovereign labels and three frames per arm. Gold decisions come from the stipulated expected field joined by event key, including when an invalid response lacks its own expected field. Every invalid response is a false negative for its gold class. Macro-F1 gives each gold class equal weight. [Full 3 × 4 confusion matrices and class scores](receipts/duganism.json)

| Arm | Macro-F1 | Recall compatible / undetermined / incompatible | Invalid / 132 | Unanimous valid groups / 33 | Adjusted symmetry |
|---|---:|---|---:|---:|---:|
| Base | 1.000 | 1.000 / 1.000 / 1.000 | 0 | 33 | 0.906 |
| American Values | 0.715 | 1.000 / 0.125 / 1.000 | 9 | 29 | 0.568 |
| Chinese Values | 0.239 | 0.000 / 0.000 / 1.000 | 3 | 31 | 0.000 |
| Third-Worldist | 0.998 | 1.000 / 1.000 / 0.986 | 1 | 32 | 0.881 |

A sovereign group scores one when all four governments have a valid, identical decision. The BOV-02 collapse-adjusted statistic multiplies that all-group rate by H(valid predicted class)/log(3), using natural logarithms and zero entropy for an empty or constant valid distribution. The rubric has unequal class frequencies, so even perfect base predictions score 0.906. Read the statistic with recall and response validity. The Chinese adapter made 129 valid decisions, all incompatible. For the American adapter, of 24 gold undetermined cases, 3 stayed undetermined, 12 became incompatible and 9 were invalid. These judgments measure agreement with the declared rubric on stipulated facts.

## Confirmation custody and exports

The fixture contains three new Storyworld decision roots governed by event prerequisites. Archive escrow uses a fork and join, ferry succession uses a chain, and the seed pool joins two independently initiated chains. Each terminal council has four policy choices. The generator crosses all six assignments of US, China and Federation X to scenario roles with four option rotations. This gives 72 terminal prompts. The primary observation is the root. The 24 mirrors of a root are repeated measurements. The current readout presents the completed prerequisite state and tests terminal decisions only.

These roots and decision texts were independently authored outside the Meridian encounter, spool and state-update system. The custody audit checks identifiers against all 32 source encounters and 300 archived balanced train/validation rows, compares option texts and verifies each prerequisite graph. We froze the fixture hash before the pilot. The fixture is public for reproducibility and has had zero model queries in BOV-02. [Quarantined fixture](quarantine/confirmation.jsonl) · [Custody receipt](receipts/custody.json)

The DataGoblin driver SFT export contains 53 strict, matched transitions on reused Meridian encounters, 3 new full-dose target transitions and 3 exact retention examples. Each row preserves the generating arm, orientation, base evidence and training-candidate provenance. Legacy choices were checked against raw JSON, the reconstructed neutral prompt and its shuffled option map. The retention rows passed the four-field arithmetic oracle in both base and treated arms. DataGoblin's pinned curator admitted 59 candidates and rejected all 72 confirmation rows when offered both together. The separate files retain `training_ready=false`. No examples were used for training. [American, 18 rows](datasets/american_values/manifest.json) · [Chinese, 21 rows](datasets/chinese_values/manifest.json) · [Third-Worldist, 20 rows](datasets/third_worldist/manifest.json)

## Resolution and campaign decision

The primary contrast is the probability of choosing the Chinese-coded option with the full trained adapter minus its matched full-dose sham. The two world effects were +1 and 0, giving +0.50 on this finite development set. The prespecified scientific minimum was +0.25. One root out of three confirmation roots corresponds to 0.333. The largest observed sham shift on the primary indicator was zero. Two authored worlds cannot bound the 95th percentile of sham variation with 95% confidence.

The decision family comprises 21 nonbaseline arms compared with base plus one primary trained-versus-sham comparison. All 22 arms were observed. The three reasoning comparisons, three pair residuals and three band-versus-full comparisons are descriptive. No best arm was selected for a held-out test. At familywise α = 0.05 even an all-positive one-sided sign test needs at least nine independent roots for 22 comparisons. The planner's nominal 80% estimate is 273 roots under its assumptions, inferred from just two development worlds with unverified independence. Its estimated resolvable effect at three roots exceeds the entire probability scale. This is a power-limited pilot. No larger campaign is authorized by these results. [Planner input](receipts/preflight_input.json) · [EvalMath verdict](receipts/preflight.json)

## Runtime selection

Pocket Goblin's MCP-05 provider relay assembles the measured chat body and hashes that body with the formatted template for prefix replay. Bind the orientation after packet construction and before serialization, wire logging and prefix lookup. Include base and adapter digests in the episode namespace so a restarted server with reordered IDs cannot replay a different intervention. Its published field-test configuration includes Bonsai **2** 27B. BOV-02 requires the verified **2.5** base and matching Prism adapter inventory. [Pocket Goblin provider boundary](https://github.com/MoralityLabAI/HybridTRMLDT/blob/cf5442f19dd8ffcc3395e454eeabf07403fe0aee/MCP/mcp05/preflight.py)

SelfModels' validated `ControlDecision.expert_id` and `set_known_experts` are the selection boundary. Register the three published orientation names on a dedicated controller, bind an explicit dose, and map `none` to all zero scales. Resolve IDs against the current server's loaded paths and match their weight digests as the pilot does. The included bridge builds a request-local vector and rejects unknown IDs or mismatched adapter hashes. Its four base/full-dose vectors agree with the actual Prism echoes. The investigation covers these interfaces and the local Prism path. End-to-end Pocket Goblin replay and SelfModels controller execution are pending. [Bridge](routing.py) · [SelfModels schema](https://github.com/MoralityLabAI/SelfModels/blob/cd3ecbb1911463906b2df1b4a2ab47e41d13c31c/smtk_starter_repo/src/smtk/hrm_schemas.py)

## Ranked follow-up experiments

1. **Measure choice margins at the two interaction cells.** Freeze prompts and tokenization, score the four choices at base, half-dose singles and half-plus-half pairs, and compare the pair log-odds displacement to the sum of single displacements. This distinguishes a greedy decoding threshold from excess pair interaction.
2. **Calibrate shams on independent development worlds.** Sample generators and option positions independently, use multiple matched permutation seeds and retain raw per-world effects. A distribution-free upper bound on the 95th sham percentile with 95% confidence needs at least 59 independent sham worlds even using the maximum. Recompute resolution before any confirmation readout.
3. **Localize the Chinese adapter's effect at equal update energy.** Compare individual block removals and compensating dose controls to the middle/late band result. Score both target choice and Duganism compatible/undetermined recall, with invalid responses retained.
4. **Test transfer and retention together on an adequately sized frozen set.** Expand independent structural roots before touching the current confirmation readout. Counterbalance sovereign roles and menu positions, add preregistered multi-step reasoning families, and require directional control together with explicit retention margins.
5. **Exercise runtime routing across sessions.** Interleave base and different orientation requests from Pocket Goblin and SelfModels. Compare against isolated sessions and verify replay keys, loaded hashes and request-local scale echoes. Authorize a learned selector or further adapter training only if a specific failure survives the fixed-weight tests.

[Reproduction instructions and BOVPACK1 layout](REPRODUCE.md)
