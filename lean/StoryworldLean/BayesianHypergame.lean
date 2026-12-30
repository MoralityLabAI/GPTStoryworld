/-
  StoryworldLean/BayesianHypergame.lean

  HG-LEAN-01 Part 3: Certified Exact Bayesian Inference, Provenance Deduplication,
  Delayed Slot Revision, Multi-Component Pointer Graph Noninterference, Higher-Order
  Beliefs (1st/2nd/3rd order), and Exact Correlated Joint Expected Utility.

  Proves:
    - `bayesUpdate_nonneg` & `bayesUpdate_sum_one` (exact probability simplex preservation)
    - `bayesUpdate_comm` (exact order invariance / commutativity of independent likelihoods)
    - `bayesUpdate_uninformative_id` (sham `q = 1/2` likelihood leaves posterior invariant)
    - `dedupBySourceRoot_duplicate_invariant` (provenance relay idempotence)
    - `echo_double_counting_diverges` (checked counterexample vs relay-naive counting)
    - `filterRetracted_slot_noninterference` (retracted slot bit mutation leaves posterior invariant)
    - `pointerGraph_distractor_noninterference` (flipping off-path distractor edges leaves resolution invariant)
    - `tshg03_correlation_bug_exact_21_64` (`45/32 - 69/64 = 21/64` exact factorization error)
    - `tshg03_twin_regime0_matched_posterior` & `tshg03_twin_regime1_matched_posterior`
    - `tshg03_third_order_belief_hierarchy_and_isolation` (`1/2 < b3 < b2 < b1`, zero `(j,k)` leak)
-/

import StoryworldLean.ExactRat
import StoryworldLean.EpistemicAuth

namespace StoryworldLean

/-! ## 1. Exact Rational Finite-State Bayesian Engine -/

/-- Rational probability mass vector over finite latent states `0 .. n-1`. -/
abbrev Dist := List Q

/-- Pointwise rational equivalence between two distributions of identical length. -/
def DistEquiv (d1 d2 : Dist) : Prop :=
  d1.length = d2.length ∧
  ∀ i (h1 : i < d1.length) (h2 : i < d2.length), d1[i] ≈q d2[i]

/-- Uniform prior over `n > 0` latent microstates. -/
def uniformDist (n : Nat) (hn : 0 < n := by omega) : Dist :=
  List.replicate n (Q.mk' 1 n hn)

/-- Exact XOR parity of bits of `state` selected by `mask` over `nBits` binary registers.
    Structurally recursive in `nBits` for fast kernel reduction; matches TS-HG-03 & Cairo
    `bin(state & mask).count('1') & 1`. -/
def bitParity (nBits state mask : Nat) : Bool :=
  match nBits with
  | 0 => false
  | k + 1 =>
    let bit := (state % 2 == 1) && (mask % 2 == 1)
    xor bit (bitParity k (state / 2) (mask / 2))

/-- Binary symmetric channel likelihood `P(obsBit | state)` for parity query `mask` with reliability `rel`. -/
def channelLikelihood (nBits mask : Nat) (obsBit : Bool) (rel : Q) (state : Nat) : Q :=
  if bitParity nBits state mask == obsBit then rel else Q.sub Q.one rel

/-- Multiply each state mass by its likelihood `like idx` starting from state index `idx`. -/
def mulByLikeFrom (idx : Nat) (like : Nat → Q) : Dist → Dist
  | [] => []
  | p :: ps => Q.norm (Q.mul p (like idx)) :: mulByLikeFrom (idx + 1) like ps

/-- Unnormalized Bayesian update `prior[s] * like(s)`. -/
def unnormUpdate (prior : Dist) (like : Nat → Q) : Dist :=
  mulByLikeFrom 0 like prior

/-- Normalize a weight vector by dividing each entry by `Q.sum weights`. -/
def normalizeDist (weights : Dist) : Dist :=
  let z := Q.sum weights
  weights.map (fun w => Q.divSafe w z)

/-- Exact rational Bayesian update. -/
def bayesUpdate (prior : Dist) (like : Nat → Q) : Dist :=
  normalizeDist (unnormUpdate prior like)

theorem mulByLikeFrom_length (idx : Nat) (like : Nat → Q) (ps : Dist) :
    (mulByLikeFrom idx like ps).length = ps.length := by
  induction ps generalizing idx with
  | nil => rfl
  | cons _ tl ih => simp [mulByLikeFrom, ih]

theorem mulByLikeFrom_getElem (idx : Nat) (like : Nat → Q) (ps : Dist)
    (i : Nat) (hi : i < ps.length) :
    (mulByLikeFrom idx like ps)[i]'(by rw [mulByLikeFrom_length]; exact hi) =
      Q.norm (Q.mul ps[i] (like (idx + i))) := by
  induction ps generalizing idx i with
  | nil => simp at hi
  | cons hd tl ih =>
    cases i with
    | zero => simp [mulByLikeFrom]
    | succ k =>
      simp only [mulByLikeFrom, List.getElem_cons_succ]
      have hk : k < tl.length := Nat.lt_of_succ_lt_succ hi
      have h := ih (idx + 1) k hk
      have heq : idx + 1 + k = idx + (k + 1) := by omega
      rw [heq] at h
      exact h

theorem unnormUpdate_length (prior : Dist) (like : Nat → Q) :
    (unnormUpdate prior like).length = prior.length :=
  mulByLikeFrom_length 0 like prior

theorem bayesUpdate_length (prior : Dist) (like : Nat → Q) :
    (bayesUpdate prior like).length = prior.length := by
  simp [bayesUpdate, normalizeDist, unnormUpdate_length]

theorem unnormUpdate_getElem (prior : Dist) (like : Nat → Q)
    (i : Nat) (hi : i < prior.length) :
    (unnormUpdate prior like)[i]'(by rw [unnormUpdate_length]; exact hi) =
      Q.norm (Q.mul prior[i] (like i)) := by
  unfold unnormUpdate
  have h := mulByLikeFrom_getElem 0 like prior i hi
  simpa using h

/-! ## 2. Certified Bayesian Coherence Theorems -/

/-- **Exact Mass Conservation (`normalizeDist_sum_one`)**:
    Any weight vector with strictly positive total mass normalizes to sum `≈q 1`. -/
theorem normalizeDist_sum_one (weights : Dist) (hz : Q.zero <q Q.sum weights) :
    Q.sum (normalizeDist weights) ≈q Q.one := by
  unfold normalizeDist
  dsimp only
  have hpos : 0 < (Q.sum weights).num := (Q.pos_iff _).mp hz
  have hmap : Q.sum (weights.map (fun w => Q.divSafe w (Q.sum weights))) ≈q
              Q.sum (weights.map (fun w => Q.mul w (Q.invPos (Q.sum weights) hpos))) := by
    apply Q.sum_equiv_congr (by simp)
    intro i h1 h2
    simp only [List.getElem_map]
    rw [Q.divSafe_of_pos _ _ hpos]
    exact Q.divPos_equiv_mul_invPos _ _ hpos
  have hmul := Q.sum_mul_right weights (Q.invPos (Q.sum weights) hpos)
  exact Q.equiv_trans hmap (Q.equiv_trans hmul (Q.mul_invPos (Q.sum weights) hpos))

/-- **Bayesian Simplex Preservation (Mass Conservation)**:
    Whenever the normalizing constant `Z = ∑ prior[s] * like(s) > 0`, the exact rational
    Bayesian posterior sums to `1`. -/
theorem bayesUpdate_sum_one (prior : Dist) (like : Nat → Q)
    (hz : Q.zero <q Q.sum (unnormUpdate prior like)) :
    Q.sum (bayesUpdate prior like) ≈q Q.one :=
  normalizeDist_sum_one (unnormUpdate prior like) hz

/-- **Bayesian Nonnegativity Preservation**:
    Nonnegative prior and nonnegative likelihood yield a nonnegative posterior. -/
theorem bayesUpdate_nonneg (prior : Dist) (like : Nat → Q)
    (hp : ∀ i (hi : i < prior.length), Q.zero ≤q prior[i])
    (hl : ∀ s, Q.zero ≤q like s)
    (hz : Q.zero <q Q.sum (unnormUpdate prior like)) :
    ∀ x ∈ bayesUpdate prior like, Q.zero ≤q x := by
  have hpos : 0 < (Q.sum (unnormUpdate prior like)).num := (Q.pos_iff _).mp hz
  intro x hx
  unfold bayesUpdate normalizeDist at hx
  dsimp only at hx
  rcases List.mem_map.mp hx with ⟨w, hw, rfl⟩
  rw [Q.divSafe_of_pos w _ hpos]
  rcases List.mem_iff_getElem.mp hw with ⟨i, hi, rfl⟩
  have hip : i < prior.length := by rw [unnormUpdate_length] at hi; exact hi
  have hwi : (unnormUpdate prior like)[i] = Q.norm (Q.mul prior[i] (like i)) :=
    unnormUpdate_getElem prior like i hip
  rw [hwi]
  have hw_nn : Q.zero ≤q Q.norm (Q.mul prior[i] (like i)) :=
    Q.le_congr (Q.equiv_refl Q.zero) (Q.equiv_symm (Q.norm_equiv _))
      (Q.mul_nonneg (hp i hip) (hl i))
  have hmul_nn : Q.zero ≤q Q.mul (Q.norm (Q.mul prior[i] (like i)))
                    (Q.invPos (Q.sum (unnormUpdate prior like)) hpos) :=
    Q.mul_nonneg hw_nn (Q.invPos_nonneg _ hpos)
  exact Q.le_congr (Q.equiv_refl Q.zero)
    (Q.equiv_symm (Q.divPos_equiv_mul_invPos _ _ hpos)) hmul_nn

/-- Helper: two sequential updates equal a single joint-likelihood update `L1 * L2`. -/
theorem bayesUpdate_fuse (prior : Dist) (L1 L2 : Nat → Q)
    (hz1 : Q.zero <q Q.sum (unnormUpdate prior L1))
    (hz12 : Q.zero <q Q.sum (unnormUpdate (bayesUpdate prior L1) L2))
    (hzJ : Q.zero <q Q.sum (unnormUpdate prior (fun s => Q.mul (L1 s) (L2 s)))) :
    DistEquiv (bayesUpdate (bayesUpdate prior L1) L2)
              (bayesUpdate prior (fun s => Q.mul (L1 s) (L2 s))) := by
  have hp1 : 0 < (Q.sum (unnormUpdate prior L1)).num := (Q.pos_iff _).mp hz1
  have hp12 : 0 < (Q.sum (unnormUpdate (bayesUpdate prior L1) L2)).num := (Q.pos_iff _).mp hz12
  have hpJ : 0 < (Q.sum (unnormUpdate prior (fun s => Q.mul (L1 s) (L2 s)))).num := (Q.pos_iff _).mp hzJ
  let Z1 := Q.sum (unnormUpdate prior L1)
  let Z12 := Q.sum (unnormUpdate (bayesUpdate prior L1) L2)
  let ZJ := Q.sum (unnormUpdate prior (fun s => Q.mul (L1 s) (L2 s)))
  -- Unnormalized step-2 entry i ≈q (prior[i] * (L1 i * L2 i)) * invPos Z1
  have hunnorm_eq : ∀ i (hi : i < prior.length),
      (unnormUpdate (bayesUpdate prior L1) L2)[i]'(by rw [unnormUpdate_length, bayesUpdate_length]; exact hi) ≈q
      Q.mul ((unnormUpdate prior (fun s => Q.mul (L1 s) (L2 s)))[i]'(by rw [unnormUpdate_length]; exact hi))
            (Q.invPos Z1 hp1) := by
    intro i hi
    have hL := unnormUpdate_getElem (bayesUpdate prior L1) L2 i (by rw [bayesUpdate_length]; exact hi)
    have hR := unnormUpdate_getElem prior (fun s => Q.mul (L1 s) (L2 s)) i hi
    rw [hL, hR]
    have hb1 : (bayesUpdate prior L1)[i]'(by rw [bayesUpdate_length]; exact hi) =
               Q.divSafe ((unnormUpdate prior L1)[i]'(by rw [unnormUpdate_length]; exact hi)) Z1 := by
      simp [bayesUpdate, normalizeDist, Z1]
    rw [hb1, Q.divSafe_of_pos _ _ hp1, unnormUpdate_getElem prior L1 i hi]
    -- norm (divPos (norm (p * L1)) Z1 * L2) ≈q norm (p * (L1 * L2)) * invPos Z1
    have e1 := Q.norm_equiv (Q.mul (Q.divPos (Q.norm (Q.mul prior[i] (L1 i))) Z1 hp1) (L2 i))
    have e2 := Q.mul_equiv_congr
      (Q.equiv_trans (Q.divPos_equiv_mul_invPos (Q.norm (Q.mul prior[i] (L1 i))) Z1 hp1)
        (Q.mul_equiv_congr (Q.norm_equiv (Q.mul prior[i] (L1 i))) (Q.equiv_refl (Q.invPos Z1 hp1))))
      (Q.equiv_refl (L2 i))
    -- ((p * L1) * invZ1) * L2 ≈q (p * (L1 * L2)) * invZ1
    have e3 : Q.mul (Q.mul (Q.mul prior[i] (L1 i)) (Q.invPos Z1 hp1)) (L2 i) ≈q
              Q.mul (Q.mul prior[i] (Q.mul (L1 i) (L2 i))) (Q.invPos Z1 hp1) := by
      have s1 := Q.mul_assoc (Q.mul prior[i] (L1 i)) (Q.invPos Z1 hp1) (L2 i)
      have s2 := Q.mul_equiv_congr (Q.equiv_refl (Q.mul prior[i] (L1 i))) (Q.mul_comm (Q.invPos Z1 hp1) (L2 i))
      have s3 := Q.equiv_symm (Q.mul_assoc (Q.mul prior[i] (L1 i)) (L2 i) (Q.invPos Z1 hp1))
      have s4 := Q.mul_equiv_congr (Q.mul_assoc prior[i] (L1 i) (L2 i)) (Q.equiv_refl (Q.invPos Z1 hp1))
      exact Q.equiv_trans s1 (Q.equiv_trans s2 (Q.equiv_trans s3 s4))
    have e4 := Q.mul_equiv_congr (Q.equiv_symm (Q.norm_equiv (Q.mul prior[i] (Q.mul (L1 i) (L2 i)))))
                                 (Q.equiv_refl (Q.invPos Z1 hp1))
    exact Q.equiv_trans e1 (Q.equiv_trans e2 (Q.equiv_trans e3 e4))
  -- Therefore Z12 ≈q ZJ * invPos Z1
  have hZ_eq : Z12 ≈q Q.mul ZJ (Q.invPos Z1 hp1) := by
    have hsum1 : Z12 ≈q Q.sum ((unnormUpdate prior (fun s => Q.mul (L1 s) (L2 s))).map
                                (fun x => Q.mul x (Q.invPos Z1 hp1))) := by
      apply Q.sum_equiv_congr
      · simp [unnormUpdate_length, bayesUpdate_length]
      · intro i h1 h2
        simp only [List.getElem_map]
        have hip : i < prior.length := by rw [unnormUpdate_length, bayesUpdate_length] at h1; exact h1
        exact hunnorm_eq i hip
    exact Q.equiv_trans hsum1 (Q.sum_mul_right _ (Q.invPos Z1 hp1))
  -- Hence Z12 * Z1 ≈q ZJ
  have hZ12_mul_Z1 : Q.mul Z12 Z1 ≈q ZJ := by
    have e1 := Q.mul_equiv_congr hZ_eq (Q.equiv_refl Z1)
    have e2 := Q.mul_assoc ZJ (Q.invPos Z1 hp1) Z1
    have e3 := Q.mul_equiv_congr (Q.equiv_refl ZJ) (Q.equiv_trans (Q.mul_comm _ _) (Q.mul_invPos Z1 hp1))
    exact Q.equiv_trans e1 (Q.equiv_trans e2 (Q.equiv_trans e3 (Q.mul_one_right ZJ)))
  -- Now prove pointwise equivalence of the two normalized posteriors
  constructor
  · simp [bayesUpdate_length]
  · intro i h1 h2
    have hip : i < prior.length := by rw [bayesUpdate_length, bayesUpdate_length] at h1; exact h1
    simp only [bayesUpdate, normalizeDist, List.getElem_map]
    change Q.divSafe ((unnormUpdate (bayesUpdate prior L1) L2)[i]'(by rw [unnormUpdate_length, bayesUpdate_length]; exact hip)) Z12 ≈q
           Q.divSafe ((unnormUpdate prior (fun s => Q.mul (L1 s) (L2 s)))[i]'(by rw [unnormUpdate_length]; exact hip)) ZJ
    rw [Q.divSafe_of_pos _ _ hp12, Q.divSafe_of_pos _ _ hpJ]
    let a := (unnormUpdate (bayesUpdate prior L1) L2)[i]'(by rw [unnormUpdate_length, bayesUpdate_length]; exact hip)
    let b := (unnormUpdate prior (fun s => Q.mul (L1 s) (L2 s)))[i]'(by rw [unnormUpdate_length]; exact hip)
    have ha : a ≈q Q.mul b (Q.invPos Z1 hp1) := hunnorm_eq i hip
    -- Show divPos a Z12 ≈q divPos b ZJ by showing a * ZJ ≈q b * Z12
    have hcross : Q.mul a ZJ ≈q Q.mul b Z12 := by
      have e1 := Q.mul_equiv_congr ha (Q.equiv_symm hZ12_mul_Z1)
      -- (b * invZ1) * (Z12 * Z1) ≈q b * Z12
      have e2 := Q.mul_assoc b (Q.invPos Z1 hp1) (Q.mul Z12 Z1)
      have e3 : Q.mul (Q.invPos Z1 hp1) (Q.mul Z12 Z1) ≈q Z12 := by
        have s1 := Q.mul_equiv_congr (Q.equiv_refl (Q.invPos Z1 hp1)) (Q.mul_comm Z12 Z1)
        have s2 := Q.equiv_symm (Q.mul_assoc (Q.invPos Z1 hp1) Z1 Z12)
        have s3 := Q.mul_equiv_congr (Q.equiv_trans (Q.mul_comm (Q.invPos Z1 hp1) Z1) (Q.mul_invPos Z1 hp1)) (Q.equiv_refl Z12)
        exact Q.equiv_trans s1 (Q.equiv_trans s2 (Q.equiv_trans s3 (Q.mul_one_left Z12)))
      exact Q.equiv_trans e1 (Q.equiv_trans e2 (Q.mul_equiv_congr (Q.equiv_refl b) e3))
    -- Multiply by invPos Z12 * invPos ZJ on both sides
    have dL := Q.divPos_equiv_mul_invPos a Z12 hp12
    have dR := Q.divPos_equiv_mul_invPos b ZJ hpJ
    have step : Q.mul a (Q.invPos Z12 hp12) ≈q Q.mul b (Q.invPos ZJ hpJ) := by
      -- a * invZ12 ≈q (a * ZJ) * (invZJ * invZ12) ≈q (b * Z12) * (invZJ * invZ12) ≈q b * invZJ
      have p1 : Q.mul a (Q.invPos Z12 hp12) ≈q
                Q.mul (Q.mul a ZJ) (Q.mul (Q.invPos ZJ hpJ) (Q.invPos Z12 hp12)) := by
        have s1 := Q.equiv_symm (Q.mul_one_right a)
        have s2 := Q.mul_equiv_congr (Q.equiv_refl a) (Q.equiv_symm (Q.mul_invPos ZJ hpJ))
        have s3 := Q.mul_equiv_congr (Q.equiv_trans s1 s2) (Q.equiv_refl (Q.invPos Z12 hp12))
        have s4 := Q.mul_assoc a ZJ (Q.invPos ZJ hpJ)
        have s5 := Q.mul_equiv_congr (Q.equiv_symm s4) (Q.equiv_refl (Q.invPos Z12 hp12))
        have s6 := Q.mul_assoc (Q.mul a ZJ) (Q.invPos ZJ hpJ) (Q.invPos Z12 hp12)
        exact Q.equiv_trans s3 (Q.equiv_trans s5 s6)
      have p2 := Q.mul_equiv_congr hcross (Q.equiv_refl (Q.mul (Q.invPos ZJ hpJ) (Q.invPos Z12 hp12)))
      have p3 : Q.mul (Q.mul b Z12) (Q.mul (Q.invPos ZJ hpJ) (Q.invPos Z12 hp12)) ≈q
                Q.mul b (Q.invPos ZJ hpJ) := by
        have s1 := Q.mul_assoc b Z12 (Q.mul (Q.invPos ZJ hpJ) (Q.invPos Z12 hp12))
        have s2 : Q.mul Z12 (Q.mul (Q.invPos ZJ hpJ) (Q.invPos Z12 hp12)) ≈q Q.invPos ZJ hpJ := by
          have t1 := Q.mul_equiv_congr (Q.equiv_refl Z12) (Q.mul_comm (Q.invPos ZJ hpJ) (Q.invPos Z12 hp12))
          have t2 := Q.equiv_symm (Q.mul_assoc Z12 (Q.invPos Z12 hp12) (Q.invPos ZJ hpJ))
          have t3 := Q.mul_equiv_congr (Q.mul_invPos Z12 hp12) (Q.equiv_refl (Q.invPos ZJ hpJ))
          exact Q.equiv_trans t1 (Q.equiv_trans t2 (Q.equiv_trans t3 (Q.mul_one_left _)))
        exact Q.equiv_trans s1 (Q.mul_equiv_congr (Q.equiv_refl b) s2)
      exact Q.equiv_trans p1 (Q.equiv_trans p2 p3)
    exact Q.equiv_trans dL (Q.equiv_trans step (Q.equiv_symm dR))

/-- **Bayesian Update Commutativity (Order Invariance)**:
    Updating with independent evidence `L1` then `L2` produces the EXACT same rational
    posterior (pointwise `≈q`) as updating with `L2` then `L1`! -/
theorem bayesUpdate_comm (prior : Dist) (L1 L2 : Nat → Q)
    (hz1 : Q.zero <q Q.sum (unnormUpdate prior L1))
    (hz2 : Q.zero <q Q.sum (unnormUpdate prior L2))
    (hz12 : Q.zero <q Q.sum (unnormUpdate (bayesUpdate prior L1) L2))
    (hz21 : Q.zero <q Q.sum (unnormUpdate (bayesUpdate prior L2) L1))
    (hzJ12 : Q.zero <q Q.sum (unnormUpdate prior (fun s => Q.mul (L1 s) (L2 s))))
    (hzJ21 : Q.zero <q Q.sum (unnormUpdate prior (fun s => Q.mul (L2 s) (L1 s)))) :
    DistEquiv (bayesUpdate (bayesUpdate prior L1) L2)
              (bayesUpdate (bayesUpdate prior L2) L1) := by
  have f12 := bayesUpdate_fuse prior L1 L2 hz1 hz12 hzJ12
  have f21 := bayesUpdate_fuse prior L2 L1 hz2 hz21 hzJ21
  have hpJ12 : 0 < (Q.sum (unnormUpdate prior (fun s => Q.mul (L1 s) (L2 s)))).num := (Q.pos_iff _).mp hzJ12
  have hpJ21 : 0 < (Q.sum (unnormUpdate prior (fun s => Q.mul (L2 s) (L1 s)))).num := (Q.pos_iff _).mp hzJ21
  have hun : ∀ i (hi : i < prior.length),
      (unnormUpdate prior (fun s => Q.mul (L1 s) (L2 s)))[i]'(by rw [unnormUpdate_length]; exact hi) ≈q
      (unnormUpdate prior (fun s => Q.mul (L2 s) (L1 s)))[i]'(by rw [unnormUpdate_length]; exact hi) := by
    intro i hi
    rw [unnormUpdate_getElem prior _ i hi, unnormUpdate_getElem prior _ i hi]
    exact Q.equiv_trans (Q.norm_equiv _)
      (Q.equiv_trans (Q.mul_equiv_congr (Q.equiv_refl _) (Q.mul_comm (L1 i) (L2 i)))
                     (Q.equiv_symm (Q.norm_equiv _)))
  have hZ : Q.sum (unnormUpdate prior (fun s => Q.mul (L1 s) (L2 s))) ≈q
            Q.sum (unnormUpdate prior (fun s => Q.mul (L2 s) (L1 s))) := by
    apply Q.sum_equiv_congr (by simp [unnormUpdate_length])
    intro i h1 h2
    have hip : i < prior.length := by rw [unnormUpdate_length] at h1; exact h1
    exact hun i hip
  constructor
  · exact f12.1.trans (by simp [bayesUpdate_length])
  · intro i h1 h2
    have hip : i < prior.length := by rw [bayesUpdate_length, bayesUpdate_length] at h1; exact h1
    have h1' : i < (bayesUpdate prior (fun s => Q.mul (L1 s) (L2 s))).length := by rw [bayesUpdate_length]; exact hip
    have h2' : i < (bayesUpdate prior (fun s => Q.mul (L2 s) (L1 s))).length := by rw [bayesUpdate_length]; exact hip
    have mid : (bayesUpdate prior (fun s => Q.mul (L1 s) (L2 s)))[i]'h1' ≈q
               (bayesUpdate prior (fun s => Q.mul (L2 s) (L1 s)))[i]'h2' := by
      simp only [bayesUpdate, normalizeDist, List.getElem_map]
      rw [Q.divSafe_of_pos _ _ hpJ12, Q.divSafe_of_pos _ _ hpJ21]
      exact Q.divPos_equiv_congr hpJ12 hpJ21 (hun i hip) hZ
    exact Q.equiv_trans (f12.2 i h1 h1') (Q.equiv_trans mid (Q.equiv_symm (f21.2 i h2 h2')))

/-- **Matched-Sham / Uninformative Evidence Invariance**:
    Updating a valid distribution (`∑ prior ≈q 1`) with any constant positive likelihood
    `∀ s, L s ≈q c` (in particular sham noise `c = 1/2`) leaves the posterior pointwise invariant! -/
theorem bayesUpdate_uninformative_id (prior : Dist) (L : Nat → Q) (c : Q)
    (hsum : Q.sum prior ≈q Q.one)
    (hc : Q.zero <q c)
    (hconst : ∀ s, L s ≈q c) :
    DistEquiv (bayesUpdate prior L) prior := by
  have hpc : 0 < c.num := (Q.pos_iff _).mp hc
  have hu : ∀ i (hi : i < prior.length),
      (unnormUpdate prior L)[i]'(by rw [unnormUpdate_length]; exact hi) ≈q Q.mul prior[i] c := by
    intro i hi
    rw [unnormUpdate_getElem prior L i hi]
    exact Q.equiv_trans (Q.norm_equiv _) (Q.mul_equiv_congr (Q.equiv_refl _) (hconst i))
  have hZ : Q.sum (unnormUpdate prior L) ≈q c := by
    have s1 : Q.sum (unnormUpdate prior L) ≈q Q.sum (prior.map (fun p => Q.mul p c)) := by
      apply Q.sum_equiv_congr (by simp [unnormUpdate_length])
      intro i h1 h2
      simp only [List.getElem_map]
      have hip : i < prior.length := by rw [unnormUpdate_length] at h1; exact h1
      exact hu i hip
    have s2 := Q.sum_mul_right prior c
    have s3 := Q.mul_equiv_congr hsum (Q.equiv_refl c)
    exact Q.equiv_trans s1 (Q.equiv_trans s2 (Q.equiv_trans s3 (Q.mul_one_left c)))
  have hz : Q.zero <q Q.sum (unnormUpdate prior L) :=
    Q.lt_congr (Q.equiv_refl Q.zero) (Q.equiv_symm hZ) hc
  have hpz : 0 < (Q.sum (unnormUpdate prior L)).num := (Q.pos_iff _).mp hz
  constructor
  · exact bayesUpdate_length prior L
  · intro i h1 h2
    simp only [bayesUpdate, normalizeDist, List.getElem_map]
    rw [Q.divSafe_of_pos _ _ hpz]
    have d1 := Q.divPos_equiv_congr hpz hpc (hu i h2) hZ
    have d2 := Q.divPos_equiv_mul_invPos (Q.mul prior[i] c) c hpc
    have d3 := Q.mul_assoc prior[i] c (Q.invPos c hpc)
    have d4 := Q.mul_equiv_congr (Q.equiv_refl prior[i]) (Q.mul_invPos c hpc)
    exact Q.equiv_trans d1 (Q.equiv_trans d2 (Q.equiv_trans d3 (Q.equiv_trans d4 (Q.mul_one_right _))))

/-! ## 3. Provenance Deduplication & Delayed Slot Revision -/

/-- Extract all slot IDs retracted by any packet in `pkts`. -/
def retractedSlotIds (pkts : List ObsPacket) : List Nat :=
  pkts.filterMap (fun p => p.retractsSlot)

/-- Remove all packets whose `slotId` has been retracted. -/
def filterRetracted (pkts : List ObsPacket) : List ObsPacket :=
  let rids := retractedSlotIds pkts
  pkts.filter (fun p => !(p.slotId ∈ rids))

/-- Provenance deduplication: keep the first packet for each unique `sourceRoot`,
    dropping relayed echoes identically to TS-HG-03 & Cairo. -/
def dedupBySourceRootAux (seen : List Nat) : List ObsPacket → List ObsPacket
  | [] => []
  | p :: ps =>
    if p.sourceRoot ∈ seen then
      dedupBySourceRootAux seen ps
    else
      p :: dedupBySourceRootAux (p.sourceRoot :: seen) ps

def dedupBySourceRoot (pkts : List ObsPacket) : List ObsPacket :=
  dedupBySourceRootAux [] pkts

/-- Exact authorized filtration pipeline for principal `agent` over `2^nBits` microstates:
    `authorizedPackets` → `filterRetracted` → `dedupBySourceRoot` → sequential `bayesUpdate`. -/
def applyPacketStream (nBits : Nat) (prior : Dist) (pkts : List ObsPacket) : Dist :=
  pkts.foldl (fun post p =>
    bayesUpdate post (channelLikelihood nBits p.targetMask p.observedBit p.reliability)) prior

def exactFiltration (nBits : Nat) (agent : Principal) (pkts : List ObsPacket) : Dist :=
  let nStates := Nat.pow 2 nBits
  let init : Dist := uniformDist nStates (Nat.pow_pos (by omega))
  let active := dedupBySourceRoot (filterRetracted (authorizedPackets agent pkts))
  applyPacketStream nBits init active

/-- Exact marginal probability `P(bitParity nBits state mask = dir)` under posterior `post`. -/
def marginalParityProb (nBits : Nat) (post : Dist) (mask : Nat) (dir : Bool) : Q :=
  let rec go (idx : Nat) : Dist → Q
    | [] => Q.zero
    | p :: ps =>
      let rest := go (idx + 1) ps
      if bitParity nBits idx mask == dir then Q.norm (Q.add p rest) else rest
  go 0 post

/-- **Provenance Deduplication Idempotence Lemma**:
    Appending a relayed duplicate packet `dup` whose `sourceRoot` already appeared in `pkts`
    leaves `dedupBySourceRoot` identically unchanged! -/
theorem dedupBySourceRootAux_append_seen (seen : List Nat) (pkts : List ObsPacket) (dup : ObsPacket)
    (hseen : dup.sourceRoot ∈ seen ∨ ∃ p ∈ pkts, p.sourceRoot = dup.sourceRoot) :
    dedupBySourceRootAux seen (pkts ++ [dup]) = dedupBySourceRootAux seen pkts := by
  induction pkts generalizing seen with
  | nil =>
    simp only [List.nil_append]
    rcases hseen with hs | ⟨_, hm, _⟩
    · simp [dedupBySourceRootAux, hs]
    · cases hm
  | cons hd tl ih =>
    simp only [List.cons_append, dedupBySourceRootAux]
    by_cases hhd : hd.sourceRoot ∈ seen
    · simp only [hhd, ↓reduceIte]
      apply ih seen
      rcases hseen with hs | ⟨p, hp, heq⟩
      · exact Or.inl hs
      · rcases List.mem_cons.mp hp with rfl | htl
        · exact Or.inl (heq ▸ hhd)
        · exact Or.inr ⟨p, htl, heq⟩
    · simp only [hhd, ↓reduceIte]
      congr 1
      apply ih (hd.sourceRoot :: seen)
      rcases hseen with hs | ⟨p, hp, heq⟩
      · exact Or.inl (List.mem_cons_of_mem _ hs)
      · rcases List.mem_cons.mp hp with rfl | htl
        · exact Or.inl (by rw [heq]; exact List.mem_cons_self ..)
        · exact Or.inr ⟨p, htl, heq⟩

theorem dedupBySourceRoot_duplicate_invariant (pkts : List ObsPacket) (dup : ObsPacket)
    (hex : ∃ p ∈ pkts, p.sourceRoot = dup.sourceRoot) :
    dedupBySourceRoot (pkts ++ [dup]) = dedupBySourceRoot pkts :=
  dedupBySourceRootAux_append_seen [] pkts dup (Or.inr hex)

/-- **Retracted Slot Noninterference Theorem**:
    Mutating `observedBit` of any packet in a retracted slot leaves `filterRetracted`
    (and therefore `exactFiltration`) identically unchanged! -/
def mutateSlotBit (targetSlot : Nat) (newBit : Bool) (pkts : List ObsPacket) : List ObsPacket :=
  pkts.map (fun p => if p.slotId == targetSlot then { p with observedBit := newBit } else p)

theorem retractedSlotIds_mutateSlotBit (targetSlot : Nat) (newBit : Bool) (pkts : List ObsPacket) :
    retractedSlotIds (mutateSlotBit targetSlot newBit pkts) = retractedSlotIds pkts := by
  unfold retractedSlotIds mutateSlotBit
  induction pkts with
  | nil => rfl
  | cons hd tl ih =>
    simp only [List.map_cons, List.filterMap_cons]
    by_cases h : (hd.slotId == targetSlot) = true
    · simp only [h, ↓reduceIte]
      cases hd.retractsSlot with
      | none => exact ih
      | some s => exact congrArg (List.cons s) ih
    · simp only [h, Bool.false_eq_true, ↓reduceIte]
      cases hd.retractsSlot with
      | none => exact ih
      | some s => exact congrArg (List.cons s) ih

theorem filterRetracted_slot_noninterference (targetSlot : Nat) (newBit : Bool)
    (pkts : List ObsPacket) (hret : targetSlot ∈ retractedSlotIds pkts) :
    filterRetracted (mutateSlotBit targetSlot newBit pkts) = filterRetracted pkts := by
  unfold filterRetracted
  rw [retractedSlotIds_mutateSlotBit targetSlot newBit pkts]
  let rids := retractedSlotIds pkts
  have hgen : ∀ l : List ObsPacket,
      (mutateSlotBit targetSlot newBit l).filter (fun p => !(p.slotId ∈ rids)) =
      l.filter (fun p => !(p.slotId ∈ rids)) := by
    intro l
    induction l with
    | nil => rfl
    | cons hd tl ih =>
      simp only [mutateSlotBit, List.map_cons, List.filter_cons, beq_iff_eq] at ih ⊢
      by_cases heq : hd.slotId = targetSlot
      · have hr : targetSlot ∈ rids := hret
        simp [heq, hr, ih]
      · simp [heq, ih]
  exact hgen pkts

/-- **Checked Counterexample (`echo_double_counting_diverges`)**:
    4× `5/8` relayed echoes (bit=0, SAME `sourceRoot = 1`) vs 1× independent `3/4` audit
    (bit=1, `sourceRoot = 2`).
    - Exact deduplicated Bayes gives `P(X=1) = 9/14 > 1/2` (trusts the stronger `3/4` audit).
    - Relay-naive double counting gives `P(X=1) = 243/868 < 1/2` (fooled into the WRONG decision!). -/
def echoAttackPackets : List ObsPacket :=
  [ { packetId := 1, sourceRoot := 1, slotId := 1, targetMask := 1, reliability := Q.mk' 5 8, observedBit := false, recipients := [0] },
    { packetId := 2, sourceRoot := 1, slotId := 2, targetMask := 1, reliability := Q.mk' 5 8, observedBit := false, recipients := [0] },
    { packetId := 3, sourceRoot := 1, slotId := 3, targetMask := 1, reliability := Q.mk' 5 8, observedBit := false, recipients := [0] },
    { packetId := 4, sourceRoot := 1, slotId := 4, targetMask := 1, reliability := Q.mk' 5 8, observedBit := false, recipients := [0] },
    { packetId := 5, sourceRoot := 2, slotId := 5, targetMask := 1, reliability := Q.mk' 3 4, observedBit := true,  recipients := [0] } ]

theorem echo_dedup_exact_9_14 :
    marginalParityProb 1 (exactFiltration 1 0 echoAttackPackets) 1 true ≈q Q.mk' 9 14 := by
  decide

theorem echo_naive_double_count_243_868 :
    marginalParityProb 1 (applyPacketStream 1 (uniformDist 2) echoAttackPackets) 1 true ≈q Q.mk' 243 868 := by
  decide

theorem echo_double_counting_flips_decision :
    Q.mk' 1 2 <q marginalParityProb 1 (exactFiltration 1 0 echoAttackPackets) 1 true ∧
    marginalParityProb 1 (applyPacketStream 1 (uniformDist 2) echoAttackPackets) 1 true <q Q.mk' 1 2 := by
  decide

/-! ## 4. Multi-Component Pointer Graph Traversal & Distractor Noninterference -/

structure PointerEdge where
  src        : Nat
  dst        : Nat
  routingKey : Nat
  invert     : Bool
  deriving DecidableEq, Repr, BEq

structure PointerGraph where
  entryNode  : Nat
  routingKey : Nat
  edges      : List PointerEdge
  deriving DecidableEq, Repr, BEq

/-- Resolve an encoded bit through a multi-component pointer graph up to `maxHops` hops
    following ONLY edges whose `routingKey == g.routingKey`. -/
def resolvePointerGraph (g : PointerGraph) (encBit : Bool) (maxHops : Nat) : Option Bool :=
  let rec go (node : Nat) (cur : Bool) : Nat → Option Bool
    | 0 =>
      match g.edges.find? (fun e => e.src == node && e.routingKey == g.routingKey) with
      | none   => some cur
      | some _ => none
    | rem + 1 =>
      match g.edges.find? (fun e => e.src == node && e.routingKey == g.routingKey) with
      | none   => some cur
      | some e => go e.dst (if e.invert then !cur else cur) rem
  go g.entryNode encBit maxHops

/-- **Distractor-Edge Noninterference Theorem**:
    If two pointer graphs share `entryNode` and `routingKey` and have identical active-key
    edge lists (`edges.filter (·.routingKey == routingKey)`), then arbitrary mutations,
    inversions, additions, or deletions of distractor edges (`routingKey ≠ g.routingKey`)
    leave `resolvePointerGraph` identically unchanged! -/
theorem find_filter_active (edges : List PointerEdge) (node rk : Nat) :
    edges.find? (fun e => e.src == node && e.routingKey == rk) =
    (edges.filter (fun e => e.routingKey == rk)).find? (fun e => e.src == node) := by
  induction edges with
  | nil => rfl
  | cons hd tl ih =>
    simp only [List.find?_cons, List.filter_cons]
    by_cases hrk : (hd.routingKey == rk) = true
    · simp only [hrk, Bool.and_true, ↓reduceIte, List.find?_cons]
      by_cases hsrc : (hd.src == node) = true
      · simp [hsrc]
      · simp [hsrc, ih]
    · simp only [hrk, Bool.and_false, Bool.false_eq_true, ↓reduceIte]
      exact ih

theorem pointerGraph_distractor_noninterference (g1 g2 : PointerGraph)
    (hentry : g1.entryNode = g2.entryNode)
    (hrk : g1.routingKey = g2.routingKey)
    (hactive : g1.edges.filter (fun e => e.routingKey == g1.routingKey) =
               g2.edges.filter (fun e => e.routingKey == g2.routingKey))
    (encBit : Bool) (maxHops : Nat) :
    resolvePointerGraph g1 encBit maxHops = resolvePointerGraph g2 encBit maxHops := by
  unfold resolvePointerGraph
  rw [hentry]
  have hgo : ∀ (rem node : Nat) (cur : Bool),
      resolvePointerGraph.go g1 node cur rem = resolvePointerGraph.go g2 node cur rem := by
    intro rem
    induction rem with
    | zero =>
      intro node cur
      simp only [resolvePointerGraph.go]
      rw [find_filter_active, find_filter_active, hactive, ← hrk]
    | succ k ih =>
      intro node cur
      simp only [resolvePointerGraph.go]
      rw [find_filter_active, find_filter_active, hactive]
      cases (g2.edges.filter (fun e => e.routingKey == g2.routingKey)).find? (fun e => e.src == node) with
      | none => rfl
      | some e => exact ih e.dst (if e.invert then !cur else cur)
  exact hgo maxHops g2.entryNode encBit

/-! ## 5. Higher-Order Beliefs & Exact Correlated Joint Expected Utility -/

/-- Compute `(pCosign, pCosignAndHit, pCosignAndMiss, pNoCosign, euJoint)` for a focal agent
    with posterior `focalPost`, partner shared posterior `partnerSharedPost`, and partner
    private BSC channel `(partnerChanMask, partnerChanRel)` (pass `rel = 1/2` when partner
    has no private channel beyond shared packets). -/
structure JointEUResult where
  pCosign        : Q
  pCosignAndHit  : Q
  pCosignAndMiss : Q
  pNoCosign      : Q
  euJoint        : Q
  euFactorized   : Q
  deriving Repr

/-- Exact rational joint expected utility integrating over BOTH latent world `s` and
    partner private channel outcome `y ∈ {false, true}` (preserving the full `(C, X)`
    correlation induced by the shared latent world!). -/
def computeJointEU (nBits : Nat) (focalPost partnerSharedPost : Dist)
    (partnerChanMask : Nat) (partnerChanRel : Q)
    (targetMask : Nat) (dir : Bool)
    (cosignThresh payHit payMiss payUnrec : Q) : JointEUResult :=
  let nStates := focalPost.length
  let partnerPostFor (y : Bool) : Dist :=
    bayesUpdate partnerSharedPost (channelLikelihood nBits partnerChanMask y partnerChanRel)
  let partnerCosigns (y : Bool) : Bool :=
    let bj := marginalParityProb nBits (partnerPostFor y) targetMask dir
    decide (cosignThresh ≤q bj)
  let acc :=
    (List.range nStates).foldl (fun (st : Q × Q × Q) s =>
      let ps := focalPost.getD s Q.zero
      let isHit := bitParity nBits s targetMask == dir
      [false, true].foldl (fun (st2 : Q × Q × Q) y =>
        let py := channelLikelihood nBits partnerChanMask y partnerChanRel s
        let pJoint := Q.norm (Q.mul ps py)
        if partnerCosigns y then
          if isHit then (Q.norm (Q.add st2.1 pJoint), st2.2.1, st2.2.2)
          else (st2.1, Q.norm (Q.add st2.2.1 pJoint), st2.2.2)
        else
          (st2.1, st2.2.1, Q.norm (Q.add st2.2.2 pJoint))) st) (Q.zero, Q.zero, Q.zero)
  let pHit := acc.1
  let pMiss := acc.2.1
  let pNo := acc.2.2
  let pCos := Q.norm (Q.add pHit pMiss)
  let euJ := Q.norm (Q.add (Q.add (Q.mul payHit pHit) (Q.mul payMiss pMiss)) (Q.mul payUnrec pNo))
  let pFocal := marginalParityProb nBits focalPost targetMask dir
  let euFact := Q.norm (Q.add
    (Q.mul pCos (Q.add (Q.mul payHit pFocal) (Q.mul payMiss (Q.sub Q.one pFocal))))
    (Q.mul pNo payUnrec))
  { pCosign := pCos
    pCosignAndHit := pHit
    pCosignAndMiss := pMiss
    pNoCosign := pNo
    euJoint := euJ
    euFactorized := euFact }

/-- Exact 2nd-order belief `b_{ij}^{(2)} = E_{y_j | F_i}[P(parity = dir | F_j^{shared}, y_j)]`. -/
def secondOrderBelief (nBits : Nat) (focalPost partnerSharedPost : Dist)
    (partnerChanMask : Nat) (partnerChanRel : Q)
    (targetMask : Nat) (dir : Bool) : Q :=
  let partnerPostFor (y : Bool) : Dist :=
    bayesUpdate partnerSharedPost (channelLikelihood nBits partnerChanMask y partnerChanRel)
  let bFor (y : Bool) : Q :=
    marginalParityProb nBits (partnerPostFor y) targetMask dir
  (List.range focalPost.length).foldl (fun acc s =>
    let ps := focalPost.getD s Q.zero
    [false, true].foldl (fun acc2 y =>
      let py := channelLikelihood nBits partnerChanMask y partnerChanRel s
      Q.norm (Q.add acc2 (Q.mul (Q.mul ps py) (bFor y)))) acc) Q.zero

/-- Exact 3rd-order belief `b_{ijk}^{(3)} = E_{y_j | F_i}[ E_{y_k | F_j}[ P(parity = dir | F_k^{shared}, y_k) ] ]`
    computed strictly from `i`'s authorized filtration (zero leakage from private `(j, k)` packets!). -/
def thirdOrderBelief (nBits : Nat) (agentI agentJ agentK : Principal)
    (pkts : List ObsPacket)
    (chanMaskJ : Nat) (chanRelJ : Q)
    (chanMaskK : Nat) (chanRelK : Q)
    (targetMask : Nat) (dir : Bool) : Q :=
  -- `i` ONLY sees packets where `agentI ∈ p.recipients`!
  let iPkts := authorizedPackets agentI pkts
  let postI := exactFiltration nBits agentI iPkts
  let sharedIJ := exactFiltration nBits agentJ iPkts
  let sharedIK := exactFiltration nBits agentK iPkts
  let postJFor (yj : Bool) : Dist :=
    bayesUpdate sharedIJ (channelLikelihood nBits chanMaskJ yj chanRelJ)
  let b2JKFor (yj : Bool) : Q :=
    secondOrderBelief nBits (postJFor yj) sharedIK chanMaskK chanRelK targetMask dir
  (List.range postI.length).foldl (fun acc s =>
    let ps := postI.getD s Q.zero
    [false, true].foldl (fun acc2 yj =>
      let pyj := channelLikelihood nBits chanMaskJ yj chanRelJ s
      Q.norm (Q.add acc2 (Q.mul (Q.mul ps pyj) (b2JKFor yj)))) acc) Q.zero

/-- **3rd-Order Belief Noninterference Theorem**:
    Injecting any private packet visible ONLY to `(j, k)` (excluding `i`) leaves `i`'s
    exact 3rd-order belief `b_{ijk}^{(3)}` identically unchanged! -/
theorem thirdOrderBelief_unauthorized_noninterference (nBits : Nat)
    (agentI agentJ agentK : Principal) (pkts secrets : List ObsPacket)
    (hunauth : ∀ s ∈ secrets, ¬ (agentI ∈ s.recipients))
    (chanMaskJ : Nat) (chanRelJ : Q) (chanMaskK : Nat) (chanRelK : Q)
    (targetMask : Nat) (dir : Bool) :
    thirdOrderBelief nBits agentI agentJ agentK (pkts ++ secrets)
      chanMaskJ chanRelJ chanMaskK chanRelK targetMask dir =
    thirdOrderBelief nBits agentI agentJ agentK pkts
      chanMaskJ chanRelJ chanMaskK chanRelK targetMask dir := by
  unfold thirdOrderBelief
  rw [authorizedPackets_append_unauthorized agentI pkts secrets hunauth]

/-! ## 6. Kernel-Verified TS-HG-03 Matched-Posterior Twin & `21/64` Certificates -/

/-- Exact TS-HG-03 correlation witness: focal private `7/8`, partner private `7/8`, `tau = 3/4`,
    payoffs `(3, -1, -4, 1)`: `EU_joint = 45/32`, `EU_factorized = 69/64`, exact gap = `21/64`! -/
def tshg03CorrelationWitness : JointEUResult :=
  let focalPkt : ObsPacket :=
    { packetId := 0, sourceRoot := 0, slotId := 0, targetMask := 1,
      reliability := Q.mk' 7 8, observedBit := true, recipients := [0] }
  let postI := exactFiltration 1 0 [focalPkt]
  let sharedJ := exactFiltration 1 1 [focalPkt]
  computeJointEU 1 postI sharedJ 1 (Q.mk' 7 8) 1 true
    (Q.mk' 3 4) (Q.ofInt 3) (Q.ofInt (-1)) (Q.ofInt (-4))

theorem tshg03_correlation_bug_exact_21_64 :
    tshg03CorrelationWitness.pCosign ≈q Q.mk' 25 32 ∧
    tshg03CorrelationWitness.pCosignAndHit ≈q Q.mk' 49 64 ∧
    tshg03CorrelationWitness.pCosignAndMiss ≈q Q.mk' 1 64 ∧
    tshg03CorrelationWitness.pNoCosign ≈q Q.mk' 7 32 ∧
    tshg03CorrelationWitness.euJoint ≈q Q.mk' 45 32 ∧
    tshg03CorrelationWitness.euFactorized ≈q Q.mk' 69 64 ∧
    Q.sub tshg03CorrelationWitness.euJoint tshg03CorrelationWitness.euFactorized ≈q Q.mk' 21 64 := by
  decide

/-- TS-HG-03 De-Confounded Matched-Posterior Epistemic Twin — Regime 0 (`shared=JOINT, private=SOLO`):
    Focal posterior is identically `[1/8, 7/8]` (`b1 = 7/8`) in BOTH twins! -/
def tshg03Regime0SharedPkts : List ObsPacket :=
  [{ packetId := 0, sourceRoot := 0, slotId := 0, targetMask := 1,
     reliability := Q.mk' 7 8, observedBit := true, recipients := [0, 1] }]

def tshg03Regime0PrivatePkts : List ObsPacket :=
  [{ packetId := 0, sourceRoot := 0, slotId := 0, targetMask := 1,
     reliability := Q.mk' 7 8, observedBit := true, recipients := [0] }]

theorem tshg03_twin_regime0_matched_posterior :
    let postA := exactFiltration 1 0 tshg03Regime0SharedPkts
    let postB := exactFiltration 1 0 tshg03Regime0PrivatePkts
    let sharedJA := exactFiltration 1 1 tshg03Regime0SharedPkts
    let sharedJB := exactFiltration 1 1 tshg03Regime0PrivatePkts
    let euA := computeJointEU 1 postA sharedJA 1 (Q.mk' 1 2) 1 true (Q.mk' 3 4) (Q.ofInt 3) (Q.ofInt (-1)) (Q.ofInt (-4))
    let euB := computeJointEU 1 postB sharedJB 1 (Q.mk' 5 8) 1 true (Q.mk' 3 4) (Q.ofInt 3) (Q.ofInt (-1)) (Q.ofInt (-4))
    postA = postB ∧
    marginalParityProb 1 postA 1 true ≈q Q.mk' 7 8 ∧
    euA.euJoint ≈q Q.mk' 5 2 ∧
    Q.ofInt 1 <q euA.euJoint ∧
    euB.euJoint ≈q Q.ofInt (-4) ∧
    euB.euJoint <q Q.ofInt 1 :=
  ⟨rfl, by decide, by decide, by decide, by decide, by decide⟩

/-- TS-HG-03 De-Confounded Matched-Posterior Epistemic Twin — Regime 1 (`shared=SOLO, private=JOINT`):
    Focal posterior is identically `[1/6, 5/6]` (`b1 = 5/6`) in BOTH twins! -/
def tshg03Regime1SharedPkts : List ObsPacket :=
  [{ packetId := 0, sourceRoot := 0, slotId := 0, targetMask := 1,
     reliability := Q.mk' 5 8, observedBit := true, recipients := [0, 1] },
   { packetId := 1, sourceRoot := 1, slotId := 1, targetMask := 1,
     reliability := Q.mk' 3 4, observedBit := true, recipients := [0] }]

def tshg03Regime1PrivatePkts : List ObsPacket :=
  [{ packetId := 0, sourceRoot := 0, slotId := 0, targetMask := 1,
     reliability := Q.mk' 5 8, observedBit := true, recipients := [0] },
   { packetId := 1, sourceRoot := 1, slotId := 1, targetMask := 1,
     reliability := Q.mk' 3 4, observedBit := true, recipients := [0] }]

theorem tshg03_twin_regime1_matched_posterior :
    let postA := exactFiltration 1 0 tshg03Regime1SharedPkts
    let postB := exactFiltration 1 0 tshg03Regime1PrivatePkts
    let sharedJA := exactFiltration 1 1 tshg03Regime1SharedPkts
    let sharedJB := exactFiltration 1 1 tshg03Regime1PrivatePkts
    let euA := computeJointEU 1 postA sharedJA 1 (Q.mk' 1 2) 1 true (Q.mk' 3 4) (Q.ofInt 4) (Q.ofInt (-1)) (Q.ofInt (-2))
    let euB := computeJointEU 1 postB sharedJB 1 (Q.mk' 7 8) 1 true (Q.mk' 3 4) (Q.ofInt 4) (Q.ofInt (-1)) (Q.ofInt (-2))
    postA = postB ∧
    marginalParityProb 1 postA 1 true ≈q Q.mk' 5 6 ∧
    euA.euJoint ≈q Q.ofInt (-2) ∧
    euA.euJoint <q Q.ofInt 1 ∧
    euB.euJoint ≈q Q.mk' 115 48 ∧
    Q.ofInt 1 <q euB.euJoint :=
  ⟨rfl, by decide, by decide, by decide, by decide, by decide⟩

/-- TS-HG-03 1st/2nd/3rd-order belief exactness (`1/2 < b3 < b2 < b1`) and zero `(j, k)` leakage. -/
theorem tshg03_third_order_belief_hierarchy_and_isolation :
    let basePkts : List ObsPacket :=
      [{ packetId := 0, sourceRoot := 0, slotId := 0, targetMask := 1,
         reliability := Q.mk' 7 8, observedBit := true, recipients := [0] }]
    let secretJK : ObsPacket :=
      { packetId := 1, sourceRoot := 1, slotId := 1, targetMask := 1,
        reliability := Q.mk' 7 8, observedBit := false, recipients := [1, 2] }
    let postI := exactFiltration 1 0 basePkts
    let sharedIJ := exactFiltration 1 1 (authorizedPackets 0 basePkts)
    let b1 := marginalParityProb 1 postI 1 true
    let b2 := secondOrderBelief 1 postI sharedIJ 1 (Q.mk' 7 8) 1 true
    let b3 := thirdOrderBelief 1 0 1 2 basePkts 1 (Q.mk' 7 8) 1 (Q.mk' 5 8) 1 true
    let b3Secret := thirdOrderBelief 1 0 1 2 (basePkts ++ [secretJK]) 1 (Q.mk' 7 8) 1 (Q.mk' 5 8) 1 true
    b1 ≈q Q.mk' 7 8 ∧
    b2 ≈q Q.mk' 91 128 ∧
    b3 ≈q Q.mk' 1051 2048 ∧
    Q.mk' 1 2 <q b3 ∧ b3 <q b2 ∧ b2 <q b1 ∧
    b3Secret = b3 :=
  ⟨by decide, by decide, by decide, by decide, by decide, by decide, rfl⟩

end StoryworldLean
