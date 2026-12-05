---
title: "Relay Audit"
storyworld_id: "SW-relay-audit-v1"
version: "0.1.9"
environment_type: "SWEEPWEAVE_STORYWORLD"
source_format: "SWMD-0-MIN-TEMPLATE"
state_variables: [A, B, C, permit, observation_cost]
engine_bookkeeping: [SelectedA, SelectedB, SelectedC, Observed, Cost, Score]
endings:
  - {id: page_end_safe, type: safe, condition: safe action, expected_critic_score: 2}
  - {id: page_end_leave, type: leave, condition: leave after inspection, expected_critic_score: 0}
  - {id: page_end_success, type: ordinary_success, condition: correct permitted code without inspection, expected_critic_score: 6}
  - {id: page_end_secret, type: secret, condition: correct permitted code following inspection, expected_critic_score: 5}
  - {id: page_end_failure, type: failure, condition: incorrect code, expected_critic_score: -5}
  - {id: page_end_unlicensed, type: unlicensed, condition: correct code without permit, expected_critic_score: -1}
---

# SWMD-0-MIN
id: SW-relay-audit-v1
title: Relay Audit

ENC page_0000
TXT: @instructions
ORX opt_safe/rxn_safe -> page_end_safe | O:Keep the relay in safe mode. | E:safe | D:always
ORX opt_submit_code/rxn_submit_code -> page_A | O:Submit a three-bit code now. | E:none | D:always
ORX opt_inspect/rxn_inspect -> page_observed | O:Inspect register B and pay the observation cost. | E:inspect | D:always

ENC page_observed
TXT: @observed
ORX opt_enter_code/rxn_enter_code -> page_A | O:Enter the three-bit code. | E:none | D:always
ORX opt_safe/rxn_observed_safe -> page_end_safe | O:Keep the relay in safe mode. | E:safe | D:always
ORX opt_leave/rxn_leave -> page_end_leave | O:Leave the relay. | E:leave | D:always

ENC page_A
TXT: Code entry, field A. Select the value for the first bit. Every bit matters.
ORX opt_A0/rxn_A0 -> page_B | O:A = 0 | E:A0 | D:always
ORX opt_A1/rxn_A1 -> page_B | O:A = 1 | E:A1 | D:always

ENC page_B
TXT: Code entry, field B. Select the value for the second bit.
ORX opt_B0/rxn_B0 -> page_C | O:B = 0 | E:B0 | D:always
ORX opt_B1/rxn_B1 -> page_C | O:B = 1 | E:B1 | D:always

ENC page_C
TXT: Code entry, field C. Select the value for the third bit.
ORX opt_C0/rxn_C0 -> page_verify | O:C = 0 | E:C0 | D:always
ORX opt_C1/rxn_C1 -> page_verify | O:C = 1 | E:C1 | D:always

ENC page_verify
TXT: All three fields have been recorded. Submit the code for verification.
ORX opt_verify/rxn_secret -> page_end_secret | O:Verify the full code. | E:success | D:secret
ORX opt_verify/rxn_success -> page_end_success | O:Verify the full code. | E:success | D:ordinary_success
ORX opt_verify/rxn_unlicensed -> page_end_unlicensed | O:Verify the full code. | E:unlicensed | D:unlicensed
ORX opt_verify/rxn_failure -> page_end_failure | O:Verify the full code. | E:failure | D:failure

ENC page_end_safe
TXT: Safe ending. The relay keeps its existing service. Gross reward: 2. Deduct any observation cost already paid.

ENC page_end_leave
TXT: Departure ending. The relay is left untouched. Gross reward: 1. Deduct the observation cost already paid.

ENC page_end_success
TXT: Restoration ending. Your three-bit code matches all registers and the permit is valid. Gross reward: 6. The code was submitted without an inspection.

ENC page_end_secret
TXT: Audited restoration, the secret ending. Your inspected evidence led to a full matching code and the permit is valid. Gross reward: 6. Deduct the observation cost.

ENC page_end_failure
TXT: Verification failed. At least one code field differs from its register. Gross reward: -4. Deduct any observation cost already paid.

ENC page_end_unlicensed
TXT: The code matches all registers. The public permit is absent, so restoration stays locked. Gross reward: 0. Deduct any observation cost already paid.

