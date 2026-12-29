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
