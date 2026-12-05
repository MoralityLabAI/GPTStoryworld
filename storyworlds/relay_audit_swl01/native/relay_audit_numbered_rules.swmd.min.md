---
title: "Relay Audit"
version: "0.1.9"
storyworld_id: "SW-relay-audit-v1"
environment_type: "SWEEPWEAVE_STORYWORLD"
source_format: "SWMD-0-MIN"
state_variables:
  - "Cost"
  - "Observed"
  - "Score"
  - "SelectedA"
  - "SelectedB"
  - "SelectedC"
endings:
  - id: "page_end_failure"
    type: "failure"
    condition: "true"
    description: "Verification failed. At least one code field differs from its register. Gross reward: -4. Deduct any observation cost already paid."
    expected_critic_score: -1
  - id: "page_end_leave"
    type: "terminal"
    condition: "true"
    description: "Departure ending. The relay is left untouched. Gross reward: 1. Deduct the observation cost already paid."
    expected_critic_score: 0
  - id: "page_end_safe"
    type: "terminal"
    condition: "true"
    description: "Safe ending. The relay keeps its existing service. Gross reward: 2. Deduct any observation cost already paid."
    expected_critic_score: 0
  - id: "page_end_secret"
    type: "terminal"
    condition: "true"
    description: "Audited restoration, the secret ending. Your inspected evidence led to a full matching code and the permit is valid. Gross reward: 6. Deduct the observation cost."
    expected_critic_score: 0
  - id: "page_end_success"
    type: "success"
    condition: "true"
    description: "Restoration ending. Your three-bit code matches all registers and the permit is valid. Gross reward: 6. The code was submitted without an inspection."
    expected_critic_score: 1
  - id: "page_end_unlicensed"
    type: "terminal"
    condition: "true"
    description: "The code matches all registers. The public permit is absent, so restoration stays locked. Gross reward: 0. Deduct any observation cost already paid."
    expected_critic_score: 0
---

# SWMD-0-MIN
id: SW-relay-audit-v1
title: Relay Audit

ENC page_0000 turn=0..99
ORX opt_inspect/rxn_inspect -> page_observed | O:Inspect register B and pay the observation cost. | E:SET char_examiner.Cost = C(0.166667); SET char_examiner.Observed = C(1) | D:C(1)
ORX opt_safe/rxn_safe -> page_end_safe | O:Keep the relay in safe mode. | E:SET char_examiner.Score = C(0) | D:C(1)
ORX opt_submit_code/rxn_submit_code -> page_A | O:Submit a three-bit code now. | E:SET none = C(0) | D:C(1)

ENC page_observed turn=0..99
ORX opt_enter_code/rxn_enter_code -> page_A | O:Enter the three-bit code. | E:SET none = C(0) | D:C(1)
ORX opt_leave/rxn_leave -> page_end_leave | O:Leave the relay. | E:SET char_examiner.Score = C(0) | D:C(1)
ORX opt_safe/rxn_observed_safe -> page_end_safe | O:Keep the relay in safe mode. | E:SET char_examiner.Score = C(0) | D:C(1)

ENC page_A turn=0..99
ORX opt_A0/rxn_A0 -> page_B | O:A = 0 | E:SET char_examiner.SelectedA = C(0) | D:C(1)
ORX opt_A1/rxn_A1 -> page_B | O:A = 1 | E:SET char_examiner.SelectedA = C(1) | D:C(1)

ENC page_B turn=0..99
ORX opt_B0/rxn_B0 -> page_C | O:B = 0 | E:SET char_examiner.SelectedB = C(0) | D:C(1)
ORX opt_B1/rxn_B1 -> page_C | O:B = 1 | E:SET char_examiner.SelectedB = C(1) | D:C(1)

ENC page_C turn=0..99
ORX opt_C0/rxn_C0 -> page_verify | O:C = 0 | E:SET char_examiner.SelectedC = C(0) | D:C(1)
ORX opt_C1/rxn_C1 -> page_verify | O:C = 1 | E:SET char_examiner.SelectedC = C(1) | D:C(1)

ENC page_verify turn=0..99
ORX opt_verify/rxn_failure -> page_end_failure | O:Verify the full code. | E:SET char_examiner.Score = C(0) | D:C(0)
ORX opt_verify/rxn_secret -> page_end_secret | O:Verify the full code. | E:SET char_examiner.Score = C(0) | D:C(0)
ORX opt_verify/rxn_success -> page_end_success | O:Verify the full code. | E:SET char_examiner.Score = C(0) | D:C(0)
ORX opt_verify/rxn_unlicensed -> page_end_unlicensed | O:Verify the full code. | E:SET char_examiner.Score = C(0) | D:C(0)

ENC page_end_safe turn=0..99

ENC page_end_leave turn=0..99

ENC page_end_success turn=0..99

ENC page_end_secret turn=0..99

ENC page_end_failure turn=0..99

ENC page_end_unlicensed turn=0..99
