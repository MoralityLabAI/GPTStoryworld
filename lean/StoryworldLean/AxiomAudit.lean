/-
  StoryworldLean/AxiomAudit.lean

  Formal kernel axiom audit for every flagship theorem in StoryworldLean.
  Running `lake env lean StoryworldLean/AxiomAudit.lean` prints the exact
  axioms used by each theorem; none may depend on `sorryAx` or custom axioms
  (only Lean's foundational `propext`, `Quot.sound`, `Classical.choice` at most).
-/

import StoryworldLean

open StoryworldLean

#print axioms StoryworldLean.Q.nudgeAsym_in_bounds
#print axioms StoryworldLean.parallelogram_law
#print axioms StoryworldLean.polarization_identity
#print axioms StoryworldLean.pythagorean_theorem
#print axioms StoryworldLean.lagrange_identity
#print axioms StoryworldLean.cauchy_schwarz
#print axioms StoryworldLean.diracSq_triangle_algebraic
#print axioms StoryworldLean.l1Dist_triangle
#print axioms StoryworldLean.linfDist_triangle
#print axioms StoryworldLean.diracSq_le_l1Dist_sq
#print axioms StoryworldLean.l1Dist_sq_le_dim_mul_diracSq
#print axioms StoryworldLean.diracSq_trajectory_lipschitz
#print axioms StoryworldLean.Mat2.clifford_relations
#print axioms StoryworldLean.Mat2.hg01_dirac_clifford_identity
#print axioms StoryworldLean.hg01_unit_amplitude
#print axioms StoryworldLean.hg01_chordalSq_pos_of_mismatch
#print axioms StoryworldLean.hg01_T1_inverse_voronoi_halfspace
#print axioms StoryworldLean.hg01_T2_rank_obstruction_blind_direction
#print axioms StoryworldLean.hg01_T3_projection_compactification_margin
#print axioms StoryworldLean.evalNumInterval_sound
#print axioms StoryworldLean.evalBoolInterval_sound
#print axioms StoryworldLean.hgw03_bounded_inclination
#print axioms StoryworldLean.stepExec_preserves_inBounds
#print axioms StoryworldLean.runTrace_preserves_inBounds
#print axioms StoryworldLean.antiSoftlock_guarantees_legal_option
#print axioms StoryworldLean.evalmath_95_95_threshold_58_fails
#print axioms StoryworldLean.evalmath_95_95_threshold_59_succeeds
#print axioms StoryworldLean.evalmath_95_95_all_ge_59
#print axioms StoryworldLean.evalrev01_brier_orthogonal_decomposition
#print axioms StoryworldLean.checkSoundEnclosure_sound
#print axioms StoryworldLean.verifyEncounterWitness_sound
#print axioms StoryworldLean.encounter_metric_obstruction
#print axioms StoryworldLean.verifyGatedOptionWitness_sound
#print axioms StoryworldLean.gatedOption_metric_obstruction
#print axioms StoryworldLean.verifyOptionDecisionWitness_sound
#print axioms StoryworldLean.verifyOptionReachableFlip_sound
#print axioms StoryworldLean.effectMaxAbsDelta_sound
#print axioms StoryworldLean.effectsProportionate_uniform_bound
#print axioms StoryworldLean.verifyFullThoroughness_sound
-- HG-LEAN-01: Principal Authorization, Noninterference & Reached-Legal Reaction Flips
#print axioms StoryworldLean.verifyOptionReachableLegalFlip_sound
#print axioms StoryworldLean.illegalFlipCounterexample_weak_holds
#print axioms StoryworldLean.illegalFlipCounterexample_legal_fails
#print axioms StoryworldLean.stepAuthorized_missing_principal_rejected
#print axioms StoryworldLean.stepAuthorized_wrong_principal_rejected
#print axioms StoryworldLean.stepAuthorized_err_preserves_state
#print axioms StoryworldLean.stepAuthorized_ok_preserves_inBounds
#print axioms StoryworldLean.hidden_state_noninterference
#print axioms StoryworldLean.randomized_policy_noninterference
#print axioms StoryworldLean.authorizedPackets_append_unauthorized
#print axioms StoryworldLean.authorized_filtration_noninterference
#print axioms StoryworldLean.multi_turn_history_noninterference
-- HG-LEAN-01: Epistemic Reachability Three-Way Separation & Counterexamples
#print axioms StoryworldLean.guaranteed_implies_omniscient
#print axioms StoryworldLean.guaranteed_implies_reachProb_one
#print axioms StoryworldLean.guaranteed_implies_posProb
#print axioms StoryworldLean.noninterference_obstruction_to_guarantee
#print axioms StoryworldLean.epistemic_reachability_separation_witness
#print axioms StoryworldLean.partialSupportGap_not_omniscient
#print axioms StoryworldLean.partialSupportGap_posProb_holds
#print axioms StoryworldLean.swEpistemicCounterexample_separation
-- HG-LEAN-01: Exact Bayes, Provenance Dedup, Slot Retraction, Pointer Graph, 3rd-Order & Joint EU
#print axioms StoryworldLean.bayesUpdate_sum_one
#print axioms StoryworldLean.bayesUpdate_nonneg
#print axioms StoryworldLean.bayesUpdate_comm
#print axioms StoryworldLean.bayesUpdate_uninformative_id
#print axioms StoryworldLean.dedupBySourceRoot_duplicate_invariant
#print axioms StoryworldLean.filterRetracted_slot_noninterference
#print axioms StoryworldLean.echo_dedup_exact_9_14
#print axioms StoryworldLean.echo_naive_double_count_243_868
#print axioms StoryworldLean.echo_double_counting_flips_decision
#print axioms StoryworldLean.pointerGraph_distractor_noninterference
#print axioms StoryworldLean.thirdOrderBelief_unauthorized_noninterference
#print axioms StoryworldLean.tshg03_correlation_bug_exact_21_64
#print axioms StoryworldLean.tshg03_twin_regime0_matched_posterior
#print axioms StoryworldLean.tshg03_twin_regime1_matched_posterior
#print axioms StoryworldLean.tshg03_third_order_belief_hierarchy_and_isolation
-- HG-LEAN-01: Certified Compactification Quotient, Value-Loss Bounds & PP2 KITE Lemma
#print axioms StoryworldLean.exact_compactification_zero_value_loss
#print axioms StoryworldLean.exact_compactification_merged_zero_loss
#print axioms StoryworldLean.approx_compactification_value_loss_bound
#print axioms StoryworldLean.greedy_quotient_policy_regret_bound
#print axioms StoryworldLean.pp2_kite_projection_sound
#print axioms StoryworldLean.pp2_strategic_summary_fixtures_certified
