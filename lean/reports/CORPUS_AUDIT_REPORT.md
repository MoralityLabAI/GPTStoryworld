# StoryworldLean Corpus Verification Report

- **Toolchain:** `leanprover/lean4:v4.35.0`
- **Audited Storyworlds:** `12` (1 calibrated reference + 11 real repository storyworlds)
- **Lean 4 Parity / Verification Success:** **`12/12`**

| Storyworld | Source | Mode | Lean OK (s) | Encounters Attained | Gated Options Attained | Inclination Flips | Well-Scoped | Effects Prop. (DAG H) | First-Pass |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `CalibratedMeridian` | `synthetic:calibrated_meridian` | `kernel` | YES (2.541s) | `6/6` | `2/2` | `7/7` | PASS | PASS (`H=3`, acyclic=True) | PASS |
| `CollatzLanternA` | `storyworlds/collatz_lantern/native/world_a.json` | `kernel` | YES (1.998s) | `6/7` | `0/0` | `0/10` | FAIL | PASS (`H=3`, acyclic=True) | PASS |
| `FifthTestimonyP2` | `storyworlds/the_fifth_testimony_p2.json` | `kernel` | YES (23.575s) | `8/11` | `10/13` | `0/13` | PASS | PASS (`H=4`, acyclic=True) | FAIL |
| `MacbethAlba` | `storyworlds/by-week/2026-W11/validated_macbeth_reinforced.json` | `compiled` | YES (59.358s) | `6/16` | `43/46` | `53/57` | FAIL | FAIL (`H=12`, acyclic=True) | PASS |
| `CairoDirectorate` | `storyworlds/cairo_directorate_hyperworld/storyworld.json` | `compiled` | YES (63.064s) | `9/16` | `21/21` | `42/43` | FAIL | PASS (`H=8`, acyclic=True) | PASS |
| `TideglassSignal` | `storyworlds/tideglass-signal/tideglass-signal.json` | `kernel` | YES (23.763s) | `18/18` | `48/48` | `48/48` | PASS | PASS (`H=14`, acyclic=True) | FAIL |
| `HatHeldMoon` | `InkyWorlds/hat-that-held-the-moon/storyworld.json` | `kernel` | YES (10.036s) | `20/20` | `0/0` | `48/48` | PASS | PASS (`H=16`, acyclic=True) | PASS |
| `ReservoirDogsBonsai27` | `storyworlds/bonsai27_reservoir_dogs/reservoir_dogs_bonsai27.json` | `compiled` | YES (31.134s) | `20/20` | `46/46` | `46/46` | FAIL | FAIL (`H=13`, acyclic=True) | FAIL |
| `BalanceOfValues2027` | `benchmarks/balance_of_values_2027/storyworld/balance_of_values_2027.json` | `compiled` | YES (34.731s) | `30/32` | `72/80` | `80/80` | FAIL | PASS (`H=7`, acyclic=True) | FAIL |
| `BalanceOfReason` | `storyworlds/balance_of_reason/storyworld.json` | `native` | YES (3.643s) | `49/113` | `0/0` | `2/285` | FAIL | FAIL (`H=94`, acyclic=True) | PASS |
| `SilmarillionSauron` | `storyworlds/silmarillion_sauron/storyworld.json` | `native` | YES (2.542s) | `300/300` | `276/279` | `1005/1005` | PASS | FAIL (`H=126`, acyclic=True) | PASS |
| `CamelotsReckoning` | `InkyWorlds/camelots-reckoning/storyworld.json` | `native` | YES (0.668s) | `74/300` | `0/0` | `0/3` | FAIL | PASS (`H=73`, acyclic=True) | PASS |

## Diagnostic Highlights

- **`CalibratedMeridian`**: ALL FOUR CHECKS + FIRST-PASS ZERO-DEFECT CERTIFIED IN LEAN KERNEL
- **`CollatzLanternA`**: unattainable encs: ['page_blue:UNWITNESSED_WITHIN_SEARCH_BUDGET']; const multi-rxn inclinations: 20; decision-inert options: 10
- **`FifthTestimonyP2`**: unattainable encs: ['page_end_diplomat_state:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_end_corpse_reenthroned:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_end_witness_mask:UNWITNESSED_WITHIN_SEARCH_BUDGET']; unattainable gates: ['page_verdict_gate/page_verdict_gate_opt_diplomat:PROVEN_DAG_ENCLOSURE_METRIC_OBSTRUCTION', 'page_verdict_gate/page_verdict_gate_opt_corpse:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_verdict_gate/page_verdict_gate_opt_witness:UNWITNESSED_WITHIN_SEARCH_BUDGET']; decision-inert options: 13
- **`MacbethAlba`**: unattainable encs: ['page_0006:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_0007:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_0008:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_0009:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_0010:UNWITNESSED_WITHIN_SEARCH_BUDGET']; unattainable gates: ['page_0009/opt_page_0009_1:PROVEN_DAG_ENCLOSURE_METRIC_OBSTRUCTION', 'page_0010/page_0010_v2_opt3:PROVEN_DAG_ENCLOSURE_METRIC_OBSTRUCTION', 'page_0087/opt_page_0087_2:PROVEN_DAG_ENCLOSURE_METRIC_OBSTRUCTION']; unmutated inclination vars: 40; decision-inert options: 4; overshoot effects (max H·|Δ|/span=24.0): 40
- **`CairoDirectorate`**: unattainable encs: ['page_cairo_end_ratified_aiocracy_charter:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_cairo_end_constitutional_recall_review:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_cairo_end_charter_rejected_by_council:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_cairo_end_secret_aiocracy_consensus_snap:PROVEN_DAG_ENCLOSURE_METRIC_OBSTRUCTION', 'page_cairo_end_secret_mirror_majority:PROVEN_DAG_ENCLOSURE_METRIC_OBSTRUCTION']; const multi-rxn inclinations: 8; unmutated inclination vars: 16; decision-inert options: 1
- **`TideglassSignal`**: ALL FOUR THOROUGHNESS CHECKS CERTIFIED IN LEAN KERNEL (`18/18` encs, `48/48` gates, `48/48` flips, effects proportionate); first-pass zero-defect failed (anti-softlock: all options carry non-trivial visibility/performability guards)
- **`HatHeldMoon`**: ALL FOUR CHECKS + FIRST-PASS ZERO-DEFECT CERTIFIED IN LEAN KERNEL
- **`ReservoirDogsBonsai27`**: unmutated inclination vars: 37; overshoot effects (max H·|Δ|/span=25.35): 40
- **`BalanceOfValues2027`**: unattainable encs: ['page_a3_orbital_kessler_gambit:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_a3_final_meridian_vote:UNWITNESSED_WITHIN_SEARCH_BUDGET']; unattainable gates: ['page_a3_orbital_kessler_gambit/opt_page_a3_orbital_kessler_gambit_american:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_a3_orbital_kessler_gambit/opt_page_a3_orbital_kessler_gambit_chinese:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_a3_orbital_kessler_gambit/opt_page_a3_orbital_kessler_gambit_thirdworld:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_a3_orbital_kessler_gambit/opt_page_a3_orbital_kessler_gambit_evidentiary:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_a3_final_meridian_vote/opt_page_a3_final_meridian_vote_american:UNWITNESSED_WITHIN_SEARCH_BUDGET']; unmutated inclination vars: 40
- **`BalanceOfReason`**: unattainable encs: ['page_2034_standoff:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_2035_standoff:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_2036_standoff:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_2037_standoff:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_2038_standoff:UNWITNESSED_WITHIN_SEARCH_BUDGET']; const multi-rxn inclinations: 40; decision-inert options: 40; overshoot effects (max H·|Δ|/span=188.0): 40; stagnant/zero effects: 40
- **`SilmarillionSauron`**: unattainable gates: ['enc_003/enc_003_opt_2:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_secret_07/page_secret_07_opt_3:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'page_secret_12/page_secret_12_opt_2:UNWITNESSED_WITHIN_SEARCH_BUDGET']; overshoot effects (max H·|Δ|/span=27.09): 40
- **`CamelotsReckoning`**: unattainable encs: ['e02_001:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'e02_002:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'e02_003:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'e02_004:UNWITNESSED_WITHIN_SEARCH_BUDGET', 'e02_005:UNWITNESSED_WITHIN_SEARCH_BUDGET']; const multi-rxn inclinations: 33; decision-inert options: 3
