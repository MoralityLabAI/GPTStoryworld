/-
  StoryworldLean/Compactification.lean

  HG-LEAN-01 Part 4: Certified History Compactification Quotient, Approximate
  Value-Loss Bounds, Greedy Policy Regret Bounds, and PP2 Strategic KITE Certification.

  Formalizes:
    1. Finite-horizon epistemic / history decision processes (`HistoryMDP`) with exact
       rational Bellman backups (`QVal`, `VVal`).
    2. Exact Bisimulation Compactification Quotient (`ExactBisimQuotient`): merges
       histories ONLY when legal actions, observation-transition distributions over
       quotient classes, one-step expected rewards, and terminal values are equivalent.
       Proves `exact_compactification_zero_value_loss` (`V(h) ≈q V_quot(q(h))` and
       `q(h1) = q(h2) → V(h1) ≈q V(h2)`).
    3. Approximate ε-Compactification Quotient (`ApproxBisimQuotient`): merges histories
       with reward error `≤ εr`, lifted transition L1 error `≤ εT`, terminal error `≤ ε0`,
       and bounded quotient value magnitude `≤ M`.
       Proves `approx_compactification_value_loss_bound`:
         `|V_h(s) - Ṽ_h(q(s))| ≤ ε0 + h * (εr + εT * M)`
       and `greedy_quotient_policy_regret_bound`:
         `Q(s, a*) - Q(s, a_quot) ≤ 2 * εQ` (matching `strategic_dag.py`).
    4. PP2-BAL-02 Strategic Reduction & KITE Projection Lemma (`PP2Bimatrix`):
       Formalizes rational `[0, 1]` bimatrix games, exact simplex regret certification
       (`max(rA, rB) ≤ 1/5`), proves `pp2_kite_projection_sound` (when `rA > 1/5` and
       `4*rA + rB ≤ 1`, shifting `x' = (1-α)x + α e_{i*}` with `α = 1 - (1/5)/rA` achieves
       `rA' = 1/5` and `rB' ≤ 1/5`), and kernel-verifies PP2's `strategic_summary.json`
       `corner → projected` and `exact_lopsided` fixtures!
-/

import StoryworldLean.ExactRat

namespace StoryworldLean

/-! ## 1. Finite-Horizon History / Epistemic Decision Process -/

abbrev HistId := Nat
abbrev ActId  := Nat
abbrev QuotId := Nat

/-- Single stochastic observation/state transition `(prob, nextHist, reward)`. -/
structure HistTrans where
  prob   : Q
  next   : HistId
  reward : Q
  deriving Repr

/-- Finite-horizon history / information-set decision process. -/
structure HistoryMDP where
  legalActions : HistId → List ActId
  trans        : HistId → ActId → List HistTrans
  terminalVal  : HistId → Q

/-- Exact rational max of two values. -/
def qMax2 (a b : Q) : Q := if b ≤q a then a else b

theorem qMax2_ge_left (a b : Q) : a ≤q qMax2 a b := by
  unfold qMax2
  split
  · exact Q.le_refl a
  · rename_i h
    unfold Q.Le at h ⊢
    omega

theorem qMax2_ge_right (a b : Q) : b ≤q qMax2 a b := by
  unfold qMax2
  split
  · assumption
  · exact Q.le_refl b

theorem qMax2_le_of {a b c : Q} (ha : a ≤q c) (hb : b ≤q c) : qMax2 a b ≤q c := by
  unfold qMax2; split <;> assumption

theorem qMax2_equiv_congr {a1 a2 b1 b2 : Q} (ha : a1 ≈q a2) (hb : b1 ≈q b2) :
    qMax2 a1 b1 ≈q qMax2 a2 b2 := by
  apply Q.le_antisymm_equiv
  · exact qMax2_le_of
      (Q.le_trans (Q.le_of_equiv ha) (qMax2_ge_left a2 b2))
      (Q.le_trans (Q.le_of_equiv hb) (qMax2_ge_right a2 b2))
  · exact qMax2_le_of
      (Q.le_trans (Q.le_of_equiv (Q.equiv_symm ha)) (qMax2_ge_left a1 b1))
      (Q.le_trans (Q.le_of_equiv (Q.equiv_symm hb)) (qMax2_ge_right a1 b1))

theorem qMax2_abs_sub_le {a1 a2 b1 b2 e : Q}
    (ha : Q.abs (Q.sub a1 a2) ≤q e) (hb : Q.abs (Q.sub b1 b2) ≤q e) :
    Q.abs (Q.sub (qMax2 a1 b1) (qMax2 a2 b2)) ≤q e := by
  apply Q.abs_sub_le_of_bounds
  · apply qMax2_le_of
    · exact Q.le_trans (Q.le_add_abs_sub a1 a2) (Q.add_le_add (qMax2_ge_left a2 b2) ha)
    · exact Q.le_trans (Q.le_add_abs_sub b1 b2) (Q.add_le_add (qMax2_ge_right a2 b2) hb)
  · apply qMax2_le_of
    · have ha' : Q.abs (Q.sub a2 a1) ≤q e :=
        Q.le_congr (Q.abs_sub_comm a1 a2) (Q.equiv_refl e) ha
      exact Q.le_trans (Q.le_add_abs_sub a2 a1) (Q.add_le_add (qMax2_ge_left a1 b1) ha')
    · have hb' : Q.abs (Q.sub b2 b1) ≤q e :=
        Q.le_congr (Q.abs_sub_comm b1 b2) (Q.equiv_refl e) hb
      exact Q.le_trans (Q.le_add_abs_sub b2 b1) (Q.add_le_add (qMax2_ge_right a1 b1) hb')

/-- Maximum of `f : ActId → Q` over a finite list of legal actions `acts`. -/
def maxQOver (f : ActId → Q) : List ActId → Q
  | [] => Q.zero
  | [a] => f a
  | a :: b :: rest => qMax2 (f a) (maxQOver f (b :: rest))

theorem maxQOver_equiv_congr {acts : List ActId} {f g : ActId → Q}
    (h : ∀ a ∈ acts, f a ≈q g a) :
    maxQOver f acts ≈q maxQOver g acts := by
  induction acts with
  | nil => exact Q.equiv_refl Q.zero
  | cons a rest ih =>
    cases rest with
    | nil => exact h a (List.mem_cons_self ..)
    | cons b bs =>
      unfold maxQOver
      exact qMax2_equiv_congr (h a (List.mem_cons_self ..))
        (ih (fun x hx => h x (List.mem_cons_of_mem _ hx)))

theorem maxQOver_abs_sub_le {acts : List ActId} {f g : ActId → Q} {e : Q}
    (he : Q.zero ≤q e)
    (h : ∀ a ∈ acts, Q.abs (Q.sub (f a) (g a)) ≤q e) :
    Q.abs (Q.sub (maxQOver f acts) (maxQOver g acts)) ≤q e := by
  induction acts with
  | nil =>
    unfold maxQOver
    have h0 : Q.abs (Q.sub Q.zero Q.zero) ≈q Q.zero := by decide
    exact Q.le_congr (Q.equiv_symm h0) (Q.equiv_refl e) he
  | cons a rest ih =>
    cases rest with
    | nil => exact h a (List.mem_cons_self ..)
    | cons b bs =>
      unfold maxQOver
      exact qMax2_abs_sub_le (h a (List.mem_cons_self ..))
        (ih (fun x hx => h x (List.mem_cons_of_mem _ hx)))

theorem maxQOver_ge_mem {acts : List ActId} (f : ActId → Q) {a : ActId} (ha : a ∈ acts) :
    f a ≤q maxQOver f acts := by
  induction acts with
  | nil => cases ha
  | cons x rest ih =>
    cases rest with
    | nil =>
      rcases List.mem_cons.mp ha with rfl | hnil
      · exact Q.le_refl _
      · cases hnil
    | cons y ys =>
      unfold maxQOver
      rcases List.mem_cons.mp ha with rfl | htail
      · exact qMax2_ge_left _ _
      · exact Q.le_trans (ih htail) (qMax2_ge_right _ _)

/- Exact finite-horizon Bellman value function `VVal mdp h s` and Q-function `QVal mdp h s a`
   (undiscounted finite horizon `h`, matching finite-turn storyworld & hypergame trees). -/
mutual
  def QVal (mdp : HistoryMDP) : Nat → HistId → ActId → Q
    | 0, s, _ => mdp.terminalVal s
    | h + 1, s, a =>
      Q.sum ((mdp.trans s a).map (fun tr => Q.mul tr.prob (Q.add tr.reward (VVal mdp h tr.next))))

  def VVal (mdp : HistoryMDP) : Nat → HistId → Q
    | 0, s => mdp.terminalVal s
    | h + 1, s => maxQOver (QVal mdp (h + 1) s) (mdp.legalActions s)
end

/-- One-step expected immediate reward `∑ prob * reward`. -/
def expectedReward (mdp : HistoryMDP) (s : HistId) (a : ActId) : Q :=
  Q.sum ((mdp.trans s a).map (fun tr => Q.mul tr.prob tr.reward))

/-- Induced observation-transition probability mass landing in quotient class `c`. -/
def classTransProb (trs : List HistTrans) (q : HistId → QuotId) (c : QuotId) : Q :=
  Q.sum (trs.map (fun tr => if q tr.next == c then tr.prob else Q.zero))

/-! ## 2. Exact Class-Grouping Identity & Zero-Value-Loss Compactification Theorem -/

/-- Helper: indicator-weighted sum over a nodup list of classes recovers `f (q x)` whenever `q x ∈ classes`. -/
theorem sum_class_indicator (classes : List QuotId) (hnodup : classes.Nodup)
    (target : QuotId) (htarg : target ∈ classes) (val : Q) :
    Q.sum (classes.map (fun c => if target == c then val else Q.zero)) ≈q val := by
  induction classes with
  | nil => cases htarg
  | cons hd tl ih =>
    rcases List.nodup_cons.mp hnodup with ⟨hnotmem, hndtl⟩
    simp only [List.map_cons, Q.sum]
    rcases List.mem_cons.mp htarg with rfl | hmemtl
    · have hzero : Q.sum (tl.map (fun c => if target == c then val else Q.zero)) ≈q Q.zero := by
        have hm : tl.map (fun c => if target == c then val else Q.zero) = tl.map (fun _ => Q.zero) := by
          apply List.map_congr_left
          intro c hc
          have hne : target ≠ c := fun heq => hnotmem (heq ▸ hc)
          simp [beq_false_of_ne hne]
        rw [hm]
        exact Q.sum_zero_map tl
      simp only [beq_self_eq_true, ↓reduceIte]
      exact Q.equiv_trans (Q.norm_equiv _)
        (Q.equiv_trans (Q.add_equiv_congr (Q.equiv_refl val) hzero) (Q.add_zero_right val))
    · have hne : target ≠ hd := fun heq => hnotmem (heq ▸ hmemtl)
      simp only [beq_false_of_ne hne, Bool.false_eq_true, ↓reduceIte]
      exact Q.equiv_trans (Q.norm_equiv _)
        (Q.equiv_trans (Q.add_equiv_congr (Q.equiv_refl Q.zero) (ih hndtl hmemtl))
                       (Q.add_zero_left _))

/-- **Exact Class-Grouping Identity**:
    For any finite transition list `trs` whose targets all map under `q` into nodup `classes`,
    and any continuation value function `f : QuotId → Q`,
      `∑_{tr ∈ trs} tr.prob * f(q tr.next) ≈q ∑_{c ∈ classes} classTransProb trs q c * f(c)`. -/
theorem sum_trans_eq_sum_classes (trs : List HistTrans) (q : HistId → QuotId)
    (classes : List QuotId) (hnodup : classes.Nodup)
    (hclosed : ∀ tr ∈ trs, q tr.next ∈ classes)
    (f : QuotId → Q) :
    Q.sum (trs.map (fun tr => Q.mul tr.prob (f (q tr.next)))) ≈q
    Q.sum (classes.map (fun c => Q.mul (classTransProb trs q c) (f c))) := by
  induction trs with
  | nil =>
    simp only [List.map_nil, Q.sum]
    have hzero : Q.sum (classes.map (fun c => Q.mul (classTransProb [] q c) (f c))) ≈q Q.zero := by
      have hm : Q.sum (classes.map (fun c => Q.mul (classTransProb [] q c) (f c))) ≈q
                Q.sum (classes.map (fun _ => Q.zero)) := by
        apply Q.sum_equiv_congr (by simp)
        intro i h1 h2
        simp only [List.getElem_map, classTransProb, List.map_nil, Q.sum]
        exact Q.mul_zero_left _
      exact Q.equiv_trans hm (Q.sum_zero_map classes)
    exact Q.equiv_symm hzero
  | cons tr rest ih =>
    have htr_mem : q tr.next ∈ classes := hclosed tr (List.mem_cons_self ..)
    have hrest_closed : ∀ t ∈ rest, q t.next ∈ classes :=
      fun t ht => hclosed t (List.mem_cons_of_mem _ ht)
    simp only [List.map_cons, Q.sum]
    -- Expand head term via sum_class_indicator
    have hhead : Q.mul tr.prob (f (q tr.next)) ≈q
                 Q.sum (classes.map (fun c => Q.mul (if q tr.next == c then tr.prob else Q.zero) (f c))) := by
      have h1 := Q.equiv_symm (sum_class_indicator classes hnodup (q tr.next) htr_mem (Q.mul tr.prob (f (q tr.next))))
      have h2 : Q.sum (classes.map (fun c => if q tr.next == c then Q.mul tr.prob (f (q tr.next)) else Q.zero)) ≈q
                Q.sum (classes.map (fun c => Q.mul (if q tr.next == c then tr.prob else Q.zero) (f c))) := by
        apply Q.sum_equiv_congr (by simp)
        intro i h1' h2'
        have hi : i < classes.length := by simp at h1'; exact h1'
        simp only [List.getElem_map]
        by_cases hc : (q tr.next == classes[i]'hi) = true
        · have heq : q tr.next = classes[i]'hi := beq_iff_eq.mp hc
          simp only [hc, ↓reduceIte]
          have hfeq : f (q tr.next) = f (classes[i]'hi) := congrArg f heq
          rw [hfeq]
          exact Q.equiv_refl _
        · simp only [hc, Bool.false_eq_true, ↓reduceIte]
          exact Q.equiv_symm (Q.mul_zero_left _)
      exact Q.equiv_trans h1 h2
    -- Combine head and tail sums over `classes`
    have hcomb := Q.equiv_trans (Q.norm_equiv _) (Q.add_equiv_congr hhead (ih hrest_closed))
    have hadd := Q.equiv_symm (Q.sum_add_map classes
      (fun c => Q.mul (if q tr.next == c then tr.prob else Q.zero) (f c))
      (fun c => Q.mul (classTransProb rest q c) (f c)))
    have hdist : Q.sum (classes.map (fun c =>
        Q.add (Q.mul (if q tr.next == c then tr.prob else Q.zero) (f c))
              (Q.mul (classTransProb rest q c) (f c)))) ≈q
        Q.sum (classes.map (fun c => Q.mul (classTransProb (tr :: rest) q c) (f c))) := by
      apply Q.sum_equiv_congr (by simp)
      intro i h1' h2'
      simp only [List.getElem_map, classTransProb, List.map_cons, Q.sum]
      exact Q.equiv_trans (Q.equiv_symm (Q.mul_add_right _ _ _))
        (Q.mul_equiv_congr (Q.equiv_symm (Q.norm_equiv _)) (Q.equiv_refl _))
    exact Q.equiv_trans hcomb (Q.equiv_trans hadd hdist)

/-- Exact decomposition `QVal mdp (h+1) s a ≈q expectedReward mdp s a + ∑ prob * VVal mdp h next`. -/
theorem QVal_decomp (mdp : HistoryMDP) (h : Nat) (s : HistId) (a : ActId) :
    QVal mdp (h + 1) s a ≈q
    Q.add (expectedReward mdp s a)
          (Q.sum ((mdp.trans s a).map (fun tr => Q.mul tr.prob (VVal mdp h tr.next)))) := by
  unfold QVal expectedReward
  have h1 : Q.sum ((mdp.trans s a).map (fun tr => Q.mul tr.prob (Q.add tr.reward (VVal mdp h tr.next)))) ≈q
            Q.sum ((mdp.trans s a).map (fun tr => Q.add (Q.mul tr.prob tr.reward) (Q.mul tr.prob (VVal mdp h tr.next)))) := by
    apply Q.sum_equiv_congr (by simp)
    intro i h1' h2'
    simp only [List.getElem_map]
    exact Q.mul_add_left _ _ _
  exact Q.equiv_trans h1 (Q.sum_add_map _ _ _)

/-- **Exact Compactification Quotient Specification**:
    Histories merge into quotient `qmdp` under `q : HistId → QuotId` ONLY when:
      1. Legal action sets match identically (`legal_eq`)
      2. Terminal values match (`term_eq`)
      3. Expected immediate rewards match (`rew_eq`)
      4. Lifted observation-transition distributions over quotient classes match (`trans_eq`). -/
structure ExactBisimQuotient (mdp qmdp : HistoryMDP) (q : HistId → QuotId) (classes : List QuotId) : Prop where
  classes_nodup : classes.Nodup
  mdp_closed    : ∀ s a, ∀ tr ∈ mdp.trans s a, q tr.next ∈ classes
  qmdp_closed   : ∀ c a, ∀ tr ∈ qmdp.trans c a, tr.next ∈ classes
  legal_eq      : ∀ s, qmdp.legalActions (q s) = mdp.legalActions s
  term_eq       : ∀ s, mdp.terminalVal s ≈q qmdp.terminalVal (q s)
  rew_eq        : ∀ s a, a ∈ mdp.legalActions s →
                    expectedReward mdp s a ≈q expectedReward qmdp (q s) a
  trans_eq      : ∀ s a, a ∈ mdp.legalActions s → ∀ c ∈ classes,
                    classTransProb (mdp.trans s a) q c ≈q
                    classTransProb (qmdp.trans (q s) a) id c

/-- **Exact Compactification Zero-Value-Loss Theorem**:
    Under any `ExactBisimQuotient`, every history `s` has the EXACT same Bellman value
    and Q-values as its quotient class `q s` across ALL finite horizons `h`! -/
theorem exact_compactification_zero_value_loss {mdp qmdp : HistoryMDP}
    {q : HistId → QuotId} {classes : List QuotId}
    (hb : ExactBisimQuotient mdp qmdp q classes) :
    ∀ h s, VVal mdp h s ≈q VVal qmdp h (q s) := by
  intro h
  induction h with
  | zero =>
    intro s
    unfold VVal
    exact hb.term_eq s
  | succ k ih =>
    intro s
    unfold VVal
    rw [hb.legal_eq s]
    apply maxQOver_equiv_congr
    intro a ha
    have d1 := QVal_decomp mdp k s a
    have d2 := QVal_decomp qmdp k (q s) a
    have hr := hb.rew_eq s a ha
    -- Replace `VVal mdp k tr.next` by `VVal qmdp k (q tr.next)` using IH
    have hcont1 : Q.sum ((mdp.trans s a).map (fun tr => Q.mul tr.prob (VVal mdp k tr.next))) ≈q
                  Q.sum ((mdp.trans s a).map (fun tr => Q.mul tr.prob (VVal qmdp k (q tr.next)))) := by
      apply Q.sum_equiv_congr (by simp)
      intro i h1 h2
      simp only [List.getElem_map]
      exact Q.mul_equiv_congr (Q.equiv_refl _) (ih _)
    -- Group full-MDP transitions by quotient class
    have hgrp1 := sum_trans_eq_sum_classes (mdp.trans s a) q classes hb.classes_nodup
                    (hb.mdp_closed s a) (VVal qmdp k)
    -- Match class transition probabilities to quotient MDP
    have hmatch : Q.sum (classes.map (fun c => Q.mul (classTransProb (mdp.trans s a) q c) (VVal qmdp k c))) ≈q
                  Q.sum (classes.map (fun c => Q.mul (classTransProb (qmdp.trans (q s) a) id c) (VVal qmdp k c))) := by
      apply Q.sum_equiv_congr (by simp)
      intro i h1 h2
      have hi : i < classes.length := by simp at h1; exact h1
      simp only [List.getElem_map]
      have hcmem : classes[i]'hi ∈ classes := List.getElem_mem hi
      exact Q.mul_equiv_congr (hb.trans_eq s a ha (classes[i]'hi) hcmem) (Q.equiv_refl _)
    -- Ungroup quotient-MDP transitions
    have hgrp2 := Q.equiv_symm (sum_trans_eq_sum_classes (qmdp.trans (q s) a) id classes hb.classes_nodup
                    (hb.qmdp_closed (q s) a) (VVal qmdp k))
    have hcont := Q.equiv_trans hcont1 (Q.equiv_trans hgrp1 (Q.equiv_trans hmatch hgrp2))
    exact Q.equiv_trans d1 (Q.equiv_trans (Q.add_equiv_congr hr hcont) (Q.equiv_symm d2))

/-- Corollary: any two histories merged into the same exact quotient class (`q s1 = q s2`)
    have IDENTICAL optimal value at every horizon `h` (exact zero value loss!). -/
theorem exact_compactification_merged_zero_loss {mdp qmdp : HistoryMDP}
    {q : HistId → QuotId} {classes : List QuotId}
    (hb : ExactBisimQuotient mdp qmdp q classes)
    (h : Nat) {s1 s2 : HistId} (hm : q s1 = q s2) :
    VVal mdp h s1 ≈q VVal mdp h s2 := by
  have h1 := exact_compactification_zero_value_loss hb h s1
  have h2 := exact_compactification_zero_value_loss hb h s2
  rw [hm] at h1
  exact Q.equiv_trans h1 (Q.equiv_symm h2)

/-! ## 3. Approximate ε-Bisimulation Value-Loss & Greedy Policy Regret Bounds -/

/-- **Approximate ε-Compactification Quotient Specification**:
    Allows approximate history mergers with:
      - terminal value discrepancy `≤ ε0`
      - expected reward discrepancy `≤ εr`
      - L1 transition distribution discrepancy `≤ εT`
      - quotient continuation value magnitude bounded by `M`. -/
structure ApproxBisimQuotient (mdp qmdp : HistoryMDP) (q : HistId → QuotId) (classes : List QuotId)
    (ε0 εr εT M : Q) : Prop where
  classes_nodup : classes.Nodup
  mdp_closed    : ∀ s a, ∀ tr ∈ mdp.trans s a, q tr.next ∈ classes
  qmdp_closed   : ∀ c a, ∀ tr ∈ qmdp.trans c a, tr.next ∈ classes
  prob_nonneg   : ∀ s a, ∀ tr ∈ mdp.trans s a, Q.zero ≤q tr.prob
  prob_sum_le1  : ∀ s a, a ∈ mdp.legalActions s →
                    Q.sum ((mdp.trans s a).map (fun tr => tr.prob)) ≤q Q.one
  eps_nonneg    : Q.zero ≤q ε0 ∧ Q.zero ≤q εr ∧ Q.zero ≤q εT ∧ Q.zero ≤q M
  legal_eq      : ∀ s, qmdp.legalActions (q s) = mdp.legalActions s
  term_err      : ∀ s, Q.abs (Q.sub (mdp.terminalVal s) (qmdp.terminalVal (q s))) ≤q ε0
  rew_err       : ∀ s a, a ∈ mdp.legalActions s →
                    Q.abs (Q.sub (expectedReward mdp s a) (expectedReward qmdp (q s) a)) ≤q εr
  trans_l1_err  : ∀ s a, a ∈ mdp.legalActions s →
                    Q.sum (classes.map (fun c =>
                      Q.abs (Q.sub (classTransProb (mdp.trans s a) q c)
                                   (classTransProb (qmdp.trans (q s) a) id c)))) ≤q εT
  qval_bound    : ∀ k c, c ∈ classes → Q.abs (VVal qmdp k c) ≤q M

/-- Exact horizon-`h` certified value-loss bound `ε0 + h * (εr + εT * M)`. -/
def approxLossBound (ε0 εr εT M : Q) (h : Nat) : Q :=
  Q.add ε0 (Q.mul (Q.ofInt (h : Int)) (Q.add εr (Q.mul εT M)))

theorem approxLossBound_nonneg {ε0 εr εT M : Q}
    (h0 : Q.zero ≤q ε0) (hr : Q.zero ≤q εr) (ht : Q.zero ≤q εT) (hm : Q.zero ≤q M) (h : Nat) :
    Q.zero ≤q approxLossBound ε0 εr εT M h := by
  unfold approxLossBound
  have hn : Q.zero ≤q Q.ofInt (h : Int) := by
    rw [Q.zero, Q.nonneg_iff]; simp [Q.ofInt]
  exact Q.add_nonneg h0 (Q.mul_nonneg hn (Q.add_nonneg hr (Q.mul_nonneg ht hm)))

/-- **Approximate Compactification Value-Loss Bound Theorem**:
    For every horizon `h` and history `s`, merging histories under an approximate
    `(ε0, εr, εT)`-bisimulation incurs value error bounded strictly by:
      `|V_h(s) - Ṽ_h(q(s))| ≤ ε0 + h * (εr + εT * M)`. -/
theorem approx_compactification_value_loss_bound {mdp qmdp : HistoryMDP}
    {q : HistId → QuotId} {classes : List QuotId} {ε0 εr εT M : Q}
    (hb : ApproxBisimQuotient mdp qmdp q classes ε0 εr εT M) :
    ∀ h s, Q.abs (Q.sub (VVal mdp h s) (VVal qmdp h (q s))) ≤q approxLossBound ε0 εr εT M h := by
  rcases hb.eps_nonneg with ⟨hε0, hεr, hεT, hM⟩
  intro h
  induction h with
  | zero =>
    intro s
    unfold VVal
    have hb0 : approxLossBound ε0 εr εT M 0 ≈q ε0 := by
      unfold approxLossBound
      exact Q.equiv_trans (Q.add_equiv_congr (Q.equiv_refl ε0) (Q.mul_zero_left _))
                          (Q.add_zero_right ε0)
    exact Q.le_congr (Q.equiv_refl _) (Q.equiv_symm hb0) (hb.term_err s)
  | succ k ih =>
    intro s
    unfold VVal
    rw [hb.legal_eq s]
    apply maxQOver_abs_sub_le (approxLossBound_nonneg hε0 hεr hεT hM (k + 1))
    intro a ha
    -- Bound |QVal mdp (k+1) s a - QVal qmdp (k+1) (q s) a|
    let B := approxLossBound ε0 εr εT M k
    have hB_nn : Q.zero ≤q B := approxLossBound_nonneg hε0 hεr hεT hM k
    -- Decompose QVal - QVal' = (r - r') + (C_full - C_mid) + (C_mid - C_quot)
    let R1 := expectedReward mdp s a
    let R2 := expectedReward qmdp (q s) a
    let C1 := Q.sum ((mdp.trans s a).map (fun tr => Q.mul tr.prob (VVal mdp k tr.next)))
    let Cm := Q.sum ((mdp.trans s a).map (fun tr => Q.mul tr.prob (VVal qmdp k (q tr.next))))
    let C2 := Q.sum ((qmdp.trans (q s) a).map (fun tr => Q.mul tr.prob (VVal qmdp k tr.next)))
    -- 1. Reward error: |R1 - R2| ≤ εr
    have hrew : Q.abs (Q.sub R1 R2) ≤q εr := hb.rew_err s a ha
    -- 2. Continuation induction error: |C1 - Cm| ≤ B
    have hC1m : Q.abs (Q.sub C1 Cm) ≤q B := by
      have hsub := Q.equiv_symm (Q.sum_sub_map (mdp.trans s a)
        (fun tr => Q.mul tr.prob (VVal mdp k tr.next))
        (fun tr => Q.mul tr.prob (VVal qmdp k (q tr.next))))
      have h1 := Q.le_congr (Q.equiv_symm (Q.abs_equiv_congr hsub)) (Q.equiv_refl _)
                   (Q.abs_sum_le_sum_abs _)
      have h2 : Q.sum (((mdp.trans s a).map (fun tr =>
                  Q.sub (Q.mul tr.prob (VVal mdp k tr.next))
                        (Q.mul tr.prob (VVal qmdp k (q tr.next))))).map Q.abs) ≤q
                Q.sum ((mdp.trans s a).map (fun tr => Q.mul tr.prob B)) := by
        apply Q.sum_le_sum (by simp)
        intro i hi1 hi2
        have hitr : i < (mdp.trans s a).length := by simp at hi2; exact hi2
        simp only [List.getElem_map]
        let tr := (mdp.trans s a)[i]'hitr
        have htr_mem : tr ∈ mdp.trans s a := List.getElem_mem hitr
        have hp_nn : Q.zero ≤q tr.prob := hb.prob_nonneg s a tr htr_mem
        have e1 : Q.sub (Q.mul tr.prob (VVal mdp k tr.next)) (Q.mul tr.prob (VVal qmdp k (q tr.next))) ≈q
                  Q.mul tr.prob (Q.sub (VVal mdp k tr.next) (VVal qmdp k (q tr.next))) :=
          Q.equiv_symm (Q.mul_sub_left _ _ _)
        have e2 := Q.equiv_trans (Q.abs_equiv_congr e1)
                     (Q.equiv_trans (Q.abs_mul _ _) (Q.mul_equiv_congr (Q.abs_of_nonneg hp_nn) (Q.equiv_refl _)))
        exact Q.le_congr (Q.equiv_symm e2) (Q.equiv_refl _)
          (Q.mul_le_mul_of_nonneg_left hp_nn (ih tr.next))
      have h3 : Q.sum ((mdp.trans s a).map (fun tr => Q.mul tr.prob B)) ≤q B := by
        have hm := Q.sum_mul_right ((mdp.trans s a).map (fun tr => tr.prob)) B
        have hmap : ((mdp.trans s a).map (fun tr => tr.prob)).map (fun x => Q.mul x B) =
                    (mdp.trans s a).map (fun tr => Q.mul tr.prob B) := by
          rw [List.map_map]; rfl
        rw [hmap] at hm
        have hle := Q.mul_le_mul_of_nonneg_right hB_nn (hb.prob_sum_le1 s a ha)
        exact Q.le_congr (Q.equiv_symm hm) (Q.mul_one_left B) hle
      exact Q.le_trans h1 (Q.le_trans h2 h3)
    -- 3. Transition L1 error: |Cm - C2| ≤ εT * M
    have hCm2 : Q.abs (Q.sub Cm C2) ≤q Q.mul εT M := by
      have hg1 := sum_trans_eq_sum_classes (mdp.trans s a) q classes hb.classes_nodup
                    (hb.mdp_closed s a) (VVal qmdp k)
      have hg2 := sum_trans_eq_sum_classes (qmdp.trans (q s) a) id classes hb.classes_nodup
                    (hb.qmdp_closed (q s) a) (VVal qmdp k)
      have hsub := Q.equiv_trans (Q.sub_equiv_congr hg1 hg2)
        (Q.equiv_symm (Q.sum_sub_map classes
          (fun c => Q.mul (classTransProb (mdp.trans s a) q c) (VVal qmdp k c))
          (fun c => Q.mul (classTransProb (qmdp.trans (q s) a) id c) (VVal qmdp k c))))
      have h1 := Q.le_congr (Q.equiv_symm (Q.abs_equiv_congr hsub)) (Q.equiv_refl _)
                   (Q.abs_sum_le_sum_abs _)
      have h2 : Q.sum ((classes.map (fun c =>
                  Q.sub (Q.mul (classTransProb (mdp.trans s a) q c) (VVal qmdp k c))
                        (Q.mul (classTransProb (qmdp.trans (q s) a) id c) (VVal qmdp k c)))).map Q.abs) ≤q
                Q.sum (classes.map (fun c =>
                  Q.mul (Q.abs (Q.sub (classTransProb (mdp.trans s a) q c)
                                      (classTransProb (qmdp.trans (q s) a) id c))) M)) := by
        apply Q.sum_le_sum (by simp)
        intro i hi1 hi2
        have hic : i < classes.length := by simp at hi2; exact hi2
        simp only [List.getElem_map]
        let c := classes[i]'hic
        have hcmem : c ∈ classes := List.getElem_mem hic
        have e1 : Q.sub (Q.mul (classTransProb (mdp.trans s a) q c) (VVal qmdp k c))
                        (Q.mul (classTransProb (qmdp.trans (q s) a) id c) (VVal qmdp k c)) ≈q
                  Q.mul (Q.sub (classTransProb (mdp.trans s a) q c)
                               (classTransProb (qmdp.trans (q s) a) id c))
                        (VVal qmdp k c) := Q.equiv_symm (Q.mul_sub_right _ _ _)
        have e2 := Q.equiv_trans (Q.abs_equiv_congr e1) (Q.abs_mul _ _)
        exact Q.le_congr (Q.equiv_symm e2) (Q.equiv_refl _)
          (Q.mul_le_mul_of_nonneg_left (Q.abs_nonneg _) (hb.qval_bound k c hcmem))
      have h3 : Q.sum (classes.map (fun c =>
                  Q.mul (Q.abs (Q.sub (classTransProb (mdp.trans s a) q c)
                                      (classTransProb (qmdp.trans (q s) a) id c))) M)) ≤q
                Q.mul εT M := by
        have hm := Q.sum_mul_right (classes.map (fun c =>
                    Q.abs (Q.sub (classTransProb (mdp.trans s a) q c)
                                 (classTransProb (qmdp.trans (q s) a) id c)))) M
        have hmap : (classes.map (fun c =>
                      Q.abs (Q.sub (classTransProb (mdp.trans s a) q c)
                                   (classTransProb (qmdp.trans (q s) a) id c)))).map (fun x => Q.mul x M) =
                    classes.map (fun c =>
                      Q.mul (Q.abs (Q.sub (classTransProb (mdp.trans s a) q c)
                                          (classTransProb (qmdp.trans (q s) a) id c))) M) := by
          rw [List.map_map]; rfl
        rw [hmap] at hm
        exact Q.le_congr (Q.equiv_symm hm) (Q.equiv_refl _)
          (Q.mul_le_mul_of_nonneg_right hM (hb.trans_l1_err s a ha))
      exact Q.le_trans h1 (Q.le_trans h2 h3)
    -- 4. Combine: |Q1 - Q2| = |(R1 + C1) - (R2 + C2)| ≤ |R1 - R2| + |C1 - Cm| + |Cm - C2|
    have hC12 : Q.abs (Q.sub C1 C2) ≤q Q.add B (Q.mul εT M) :=
      Q.le_trans (Q.abs_sub_triangle C1 Cm C2) (Q.add_le_add hC1m hCm2)
    have hQdiff : Q.sub (QVal mdp (k + 1) s a) (QVal qmdp (k + 1) (q s) a) ≈q
                  Q.add (Q.sub R1 R2) (Q.sub C1 C2) := by
      have d1 := QVal_decomp mdp k s a
      have d2 := QVal_decomp qmdp k (q s) a
      have hs := Q.sub_equiv_congr d1 d2
      -- (R1 + C1) - (R2 + C2) ≈q (R1 - R2) + (C1 - C2)
      have hrearr : Q.sub (Q.add R1 C1) (Q.add R2 C2) ≈q Q.add (Q.sub R1 R2) (Q.sub C1 C2) := by
        simp only [Q.Equiv, Q.sub, Q.add, Q.neg, Int.natCast_mul, Int.add_mul, Int.neg_mul]
        rw [Int.neg_add]
        have t1 : R1.num * (C1.den : Int) * ((R2.den : Int) * (C2.den : Int)) *
                    ((R1.den : Int) * (R2.den : Int) * ((C1.den : Int) * (C2.den : Int))) =
                  R1.num * (R2.den : Int) * ((C1.den : Int) * (C2.den : Int)) *
                    ((R1.den : Int) * (C1.den : Int) * ((R2.den : Int) * (C2.den : Int))) := by ac_rfl
        have t2 : C1.num * (R1.den : Int) * ((R2.den : Int) * (C2.den : Int)) *
                    ((R1.den : Int) * (R2.den : Int) * ((C1.den : Int) * (C2.den : Int))) =
                  C1.num * (C2.den : Int) * ((R1.den : Int) * (R2.den : Int)) *
                    ((R1.den : Int) * (C1.den : Int) * ((R2.den : Int) * (C2.den : Int))) := by ac_rfl
        have t3 : R2.num * (C2.den : Int) * ((R1.den : Int) * (C1.den : Int)) *
                    ((R1.den : Int) * (R2.den : Int) * ((C1.den : Int) * (C2.den : Int))) =
                  R2.num * (R1.den : Int) * ((C1.den : Int) * (C2.den : Int)) *
                    ((R1.den : Int) * (C1.den : Int) * ((R2.den : Int) * (C2.den : Int))) := by ac_rfl
        have t4 : C2.num * (R2.den : Int) * ((R1.den : Int) * (C1.den : Int)) *
                    ((R1.den : Int) * (R2.den : Int) * ((C1.den : Int) * (C2.den : Int))) =
                  C2.num * (C1.den : Int) * ((R1.den : Int) * (R2.den : Int)) *
                    ((R1.den : Int) * (C1.den : Int) * ((R2.den : Int) * (C2.den : Int))) := by ac_rfl
        omega
      exact Q.equiv_trans hs hrearr
    have hbound1 : Q.abs (Q.sub (QVal mdp (k + 1) s a) (QVal qmdp (k + 1) (q s) a)) ≤q
                   Q.add εr (Q.add B (Q.mul εT M)) := by
      have s1 := Q.le_congr (Q.equiv_symm (Q.abs_equiv_congr hQdiff)) (Q.equiv_refl _)
                   (Q.abs_add_le (Q.sub R1 R2) (Q.sub C1 C2))
      exact Q.le_trans s1 (Q.add_le_add hrew hC12)
    -- Show εr + (approxLossBound k + εT * M) ≈q approxLossBound (k + 1)
    have hstep_eq : Q.add εr (Q.add B (Q.mul εT M)) ≈q approxLossBound ε0 εr εT M (k + 1) := by
      let D := Q.add εr (Q.mul εT M)
      -- εr + ((ε0 + k*D) + εT*M) ≈q ε0 + (k*D + D) ≈q ε0 + (k+1)*D
      have h1 : Q.add εr (Q.add B (Q.mul εT M)) ≈q Q.add B D := by
        have e1 := Q.add_equiv_congr (Q.equiv_refl εr) (Q.add_comm B (Q.mul εT M))
        have e2 := Q.equiv_symm (Q.add_assoc εr (Q.mul εT M) B)
        exact Q.equiv_trans e1 (Q.equiv_trans e2 (Q.add_comm D B))
      have h2 : Q.add B D ≈q Q.add ε0 (Q.add (Q.mul (Q.ofInt (k : Int)) D) D) :=
        Q.add_assoc ε0 (Q.mul (Q.ofInt (k : Int)) D) D
      have h3 : Q.add (Q.mul (Q.ofInt (k : Int)) D) D ≈q Q.mul (Q.ofInt ((k + 1 : Nat) : Int)) D := by
        have hk1 : Q.ofInt ((k + 1 : Nat) : Int) ≈q Q.add (Q.ofInt (k : Int)) Q.one := by
          simp only [Q.Equiv, Q.ofInt, Q.add, Q.one]; omega
        have e1 := Q.add_equiv_congr (Q.equiv_refl (Q.mul (Q.ofInt (k : Int)) D)) (Q.equiv_symm (Q.mul_one_left D))
        have e2 := Q.equiv_symm (Q.mul_add_right (Q.ofInt (k : Int)) Q.one D)
        have e3 := Q.mul_equiv_congr (Q.equiv_symm hk1) (Q.equiv_refl D)
        exact Q.equiv_trans e1 (Q.equiv_trans e2 e3)
      exact Q.equiv_trans h1 (Q.equiv_trans h2 (Q.add_equiv_congr (Q.equiv_refl ε0) h3))
    exact Q.le_trans hbound1 (Q.le_of_equiv hstep_eq)

/-- **Greedy Quotient Policy Regret Bound** (formalizing `strategic_dag.py` `2 * q_epsilon`):
    If approximate quotient Q-values satisfy `|Q(a) - Q̃(a)| ≤ εQ` for every legal action `a`,
    and `a_q` is greedy for `Q̃` (`∀ a, Q̃(a) ≤ Q̃(a_q)`), then for EVERY legal action `a`:
      `Q(a) - Q(a_q) ≤ 2 * εQ`. -/
theorem greedy_quotient_policy_regret_bound {acts : List ActId}
    (Qtrue Qquot : ActId → Q) (εQ : Q)
    (happrox : ∀ a ∈ acts, Q.abs (Q.sub (Qtrue a) (Qquot a)) ≤q εQ)
    {aq : ActId} (haq : aq ∈ acts)
    (hgreedy : ∀ a ∈ acts, Qquot a ≤q Qquot aq) :
    ∀ a ∈ acts, Q.sub (Qtrue a) (Qtrue aq) ≤q Q.add εQ εQ := by
  intro a ha
  have h1 : Qtrue a ≤q Q.add (Qquot a) εQ :=
    Q.le_trans (Q.le_add_abs_sub (Qtrue a) (Qquot a)) (Q.add_le_add (Q.le_refl _) (happrox a ha))
  have h2 : Qquot a ≤q Qquot aq := hgreedy a ha
  have h3 : Qquot aq ≤q Q.add (Qtrue aq) εQ := by
    have habs' : Q.abs (Q.sub (Qquot aq) (Qtrue aq)) ≤q εQ :=
      Q.le_congr (Q.abs_sub_comm _ _) (Q.equiv_refl εQ) (happrox aq haq)
    exact Q.le_trans (Q.le_add_abs_sub (Qquot aq) (Qtrue aq)) (Q.add_le_add (Q.le_refl _) habs')
  have hchain : Qtrue a ≤q Q.add (Qtrue aq) (Q.add εQ εQ) := by
    have s1 := Q.le_trans h1 (Q.add_le_add h2 (Q.le_refl εQ))
    have s2 := Q.le_trans s1 (Q.add_le_add h3 (Q.le_refl εQ))
    exact Q.le_trans s2 (Q.le_of_equiv (Q.add_assoc (Qtrue aq) εQ εQ))
  -- Qtrue a ≤ Qtrue aq + (εQ + εQ) → Qtrue a - Qtrue aq ≤ εQ + εQ
  have hsub_le := Q.add_le_add hchain (Q.le_refl (Q.neg (Qtrue aq)))
  have hcancel : Q.add (Q.add (Qtrue aq) (Q.add εQ εQ)) (Q.neg (Qtrue aq)) ≈q Q.add εQ εQ := by
    have e1 := Q.add_comm (Q.add (Qtrue aq) (Q.add εQ εQ)) (Q.neg (Qtrue aq))
    have e2 := Q.equiv_symm (Q.add_assoc (Q.neg (Qtrue aq)) (Qtrue aq) (Q.add εQ εQ))
    have e3 := Q.add_equiv_congr (Q.equiv_trans (Q.add_comm _ _) (Q.sub_self (Qtrue aq))) (Q.equiv_refl (Q.add εQ εQ))
    exact Q.equiv_trans e1 (Q.equiv_trans e2 (Q.equiv_trans e3 (Q.add_zero_left _)))
  exact Q.le_trans hsub_le (Q.le_of_equiv hcancel)

/-! ## 4. PP2 Strategic Reduction & Exact KITE Projection Certification -/

/-- Exact rational dot product of two equal-length vectors. -/
def dotQ : List Q → List Q → Q
  | [], _ => Q.zero
  | _, [] => Q.zero
  | x :: xs, y :: ys => Q.norm (Q.add (Q.mul x y) (dotQ xs ys))

/-- Exact rational maximum over a non-empty list of rationals. -/
def maxQList : List Q → Q
  | [] => Q.zero
  | [x] => x
  | x :: y :: rest => qMax2 x (maxQList (y :: rest))

/-- Exact PP2 bimatrix game `(R, C)` with payoffs in `[0, 1]`. -/
structure PP2Bimatrix where
  R : List (List Q)
  C : List (List Q)
  deriving Repr

/-- Exact row payoffs `(R y)_i` for every row pure policy `i`. -/
def PP2Bimatrix.rowPayoffs (g : PP2Bimatrix) (y : List Q) : List Q :=
  g.R.map (fun row => dotQ row y)

/-- Extract column `j` from a matrix `M`. -/
def getCol (M : List (List Q)) (j : Nat) : List Q :=
  M.map (fun row => row.getD j Q.zero)

/-- Exact column payoffs `(x^T C)_j` for every column pure policy `j`. -/
def PP2Bimatrix.colPayoffs (g : PP2Bimatrix) (x : List Q) : List Q :=
  match g.C with
  | [] => []
  | r0 :: _ => (List.range r0.length).map (fun j => dotQ x (getCol g.C j))

/-- Exact row regret `rA = max_i (Ry)_i - x^T R y` and column regret `rB = max_j (x^T C)_j - x^T C y`. -/
def PP2Bimatrix.rowRegret (g : PP2Bimatrix) (x y : List Q) : Q :=
  let rp := g.rowPayoffs y
  Q.norm (Q.sub (maxQList rp) (dotQ x rp))

def PP2Bimatrix.colRegret (g : PP2Bimatrix) (x y : List Q) : Q :=
  let cp := g.colPayoffs x
  Q.norm (Q.sub (maxQList cp) (dotQ y cp))

/-- Check simplex validity: entries in `[0, 1]` and sum `≈q 1`. -/
def isSimplex (x : List Q) : Bool :=
  !x.isEmpty &&
  x.all (fun p => decide (Q.zero ≤q p ∧ p ≤q Q.one)) &&
  decide (Q.sum x ≈q Q.one)

/-- Check matrix payoff bounds in `[0, 1]`. -/
def isUnitMatrix (M : List (List Q)) : Bool :=
  !M.isEmpty &&
  M.all (fun row => !row.isEmpty && row.all (fun v => decide (Q.zero ≤q v ∧ v ≤q Q.one)))

/-- Certified PP2-BAL-02 `1/5`-Approximate Nash Equilibrium verifier (exact match to `strategic.mjs`). -/
def certifyPP2EpsNash (g : PP2Bimatrix) (x y : List Q) : Bool :=
  let s := Q.mk' 1 5
  isUnitMatrix g.R && isUnitMatrix g.C &&
  isSimplex x && isSimplex y &&
  decide (g.rowRegret x y ≤q s) &&
  decide (g.colRegret x y ≤q s)

/-- Convex mixture `(1 - α) * x + α * e_{i*}` used by PP2 KITE projection. -/
def kiteMixRow (x : List Q) (iStar : Nat) (α : Q) : List Q :=
  let oneMinus := Q.sub Q.one α
  (List.range x.length).map (fun i =>
    let xi := x.getD i Q.zero
    let ei := if i == iStar then Q.one else Q.zero
    Q.norm (Q.add (Q.mul oneMinus xi) (Q.mul α ei)))

/-- **PP2 KITE Projection Soundness Theorem** (formalizing `storyworlds/tools/pp2_balance/STRATEGIC.md` & `strategic.mjs:42-46`):
    Whenever row regret `rA > 1/5`, column regret `rB ≥ 0`, and the KITE inequality `4 * rA + rB ≤ 1` holds,
    setting shift weight `α = 1 - (1/5) / rA`:
      1. `0 < α` and `α < 1` (so `x' = (1 - α) x + α e_{i*}` stays in the probability simplex),
      2. New row regret `rA' = (1 - α) * rA ≈q 1/5`,
      3. New column regret upper bound `rB' = (1 - α) * rB + α ≤q 1/5`! -/
theorem pp2_kite_projection_sound (rA rB : Q)
    (hrA : Q.mk' 1 5 <q rA)
    (_hrB : Q.zero ≤q rB)
    (hkite : Q.add (Q.mul (Q.ofInt 4) rA) rB ≤q Q.one) :
    let s := Q.mk' 1 5
    have hrA_pos : 0 < rA.num := by
      have hd : (0 : Int) < (rA.den : Int) := Q.den_int_pos rA
      simp only [Q.Lt, Q.mk'] at hrA
      omega
    let α := Q.sub Q.one (Q.divPos s rA hrA_pos)
    Q.zero <q α ∧
    α <q Q.one ∧
    Q.mul (Q.sub Q.one α) rA ≈q s ∧
    Q.add (Q.mul (Q.sub Q.one α) rB) α ≤q s := by
  intro s hrA_pos α
  -- Show s / rA < 1 and 0 < s / rA
  have hdiv_lt1 : Q.divPos s rA hrA_pos <q Q.one := by
    have heq := Q.divPos_equiv_mul_invPos s rA hrA_pos
    apply Q.lt_congr (Q.equiv_symm heq) (Q.equiv_refl Q.one)
    simp only [Q.Lt, Q.mul, Q.invPos, Q.one, Q.ofInt, s, Q.mk'] at hrA ⊢
    have hna : (rA.num.natAbs : Int) = rA.num := by omega
    rw [Int.natCast_mul, hna]
    omega
  have hdiv_pos : Q.zero <q Q.divPos s rA hrA_pos := by
    have heq := Q.divPos_equiv_mul_invPos s rA hrA_pos
    apply Q.lt_congr (Q.equiv_refl Q.zero) (Q.equiv_symm heq)
    simp only [Q.Lt, Q.mul, Q.invPos, Q.zero, Q.ofInt, s, Q.mk']
    have hdrA : (0 : Int) < (rA.den : Int) := Q.den_int_pos rA
    omega
  -- 1. 0 < α = 1 - s/rA
  have hα_pos : Q.zero <q α := by
    unfold α Q.Lt Q.sub Q.add Q.neg Q.zero Q.one Q.ofInt
    unfold Q.Lt Q.one Q.ofInt at hdiv_lt1
    simp only [Int.one_mul, Int.zero_mul, Int.neg_mul] at hdiv_lt1 ⊢
    omega
  -- 2. α < 1
  have hα_lt1 : α <q Q.one := by
    unfold α Q.Lt Q.sub Q.add Q.neg Q.one Q.ofInt
    unfold Q.Lt Q.zero Q.ofInt at hdiv_pos
    simp only [Int.one_mul, Int.zero_mul, Int.neg_mul] at hdiv_pos ⊢
    omega
  -- Helper: 1 - α ≈q s / rA
  have h1mα : Q.sub Q.one α ≈q Q.divPos s rA hrA_pos := by
    unfold α
    simp only [Q.Equiv, Q.sub, Q.add, Q.neg, Q.one, Q.ofInt, Nat.one_mul,
               Int.natCast_one, Int.mul_one, Int.one_mul]
    have hs1 : ((s.divPos rA hrA_pos).den : Int) +
               -(((s.divPos rA hrA_pos).den : Int) + -(s.divPos rA hrA_pos).num) =
               (s.divPos rA hrA_pos).num := by omega
    rw [hs1]
  -- 3. (1 - α) * rA ≈q s
  have hrA' : Q.mul (Q.sub Q.one α) rA ≈q s :=
    Q.equiv_trans (Q.mul_equiv_congr h1mα (Q.equiv_refl rA)) (Q.divPos_mul_cancel hrA_pos)
  -- 4. (1 - α) * rB + α ≤ 1/5  ↔  (s/rA)*rB + (1 - s/rA) ≤ s
  -- Multiply both sides by 5 * rA > 0: rB + 5*rA - 1 ≤ rA ↔ 4*rA + rB ≤ 1!
  have hrB' : Q.add (Q.mul (Q.sub Q.one α) rB) α ≤q s := by
    -- Equivalently: (s / rA) * rB + (1 - s / rA) ≤ s
    have hrew : Q.add (Q.mul (Q.sub Q.one α) rB) α ≈q
                Q.add (Q.mul (Q.mul s (Q.invPos rA hrA_pos)) rB)
                      (Q.sub Q.one (Q.mul s (Q.invPos rA hrA_pos))) := by
      have hd := Q.divPos_equiv_mul_invPos s rA hrA_pos
      have e1 := Q.mul_equiv_congr (Q.equiv_trans h1mα hd) (Q.equiv_refl rB)
      have e2 := Q.sub_equiv_congr (Q.equiv_refl Q.one) hd
      exact Q.add_equiv_congr e1 e2
    apply Q.le_congr (Q.equiv_symm hrew) (Q.equiv_refl s)
    -- Direct exact integer proof from `hkite : 4 * rA + rB ≤ 1`!
    simp only [Q.Le, Q.add, Q.mul, Q.sub, Q.neg, Q.invPos, Q.one, Q.ofInt, s, Q.mk',
               Nat.one_mul, Int.natCast_mul, Int.natCast_one, Int.mul_one, Int.one_mul] at hkite ⊢
    have hna : (rA.num.natAbs : Int) = rA.num := by omega
    rw [hna]
    have hk' : 4 * rA.num * (rB.den : Int) + rB.num * (rA.den : Int) ≤ (rA.den : Int) * (rB.den : Int) := by
      omega
    have hLHS : ((rA.den : Int) * rB.num * (5 * rA.num) +
                  (5 * rA.num + -(rA.den : Int)) * (5 * rA.num * (rB.den : Int))) * 5 =
                5 * rA.num * (5 * (rA.den : Int) * rB.num +
                  25 * rA.num * (rB.den : Int) - 5 * (rA.den : Int) * (rB.den : Int)) := by
      rw [Int.add_mul, Int.add_mul, Int.add_mul, Int.mul_sub, Int.mul_add]
      have h25 : (25 : Int) = 5 * 5 := by decide
      have k1 : (rA.den : Int) * rB.num * (5 * rA.num) * 5 = 5 * rA.num * (5 * (rA.den : Int) * rB.num) := by ac_rfl
      have k2 : 5 * rA.num * (5 * rA.num * (rB.den : Int)) * 5 = 5 * rA.num * (25 * rA.num * (rB.den : Int)) := by
        rw [h25]; ac_rfl
      have k3 : -(rA.den : Int) * (5 * rA.num * (rB.den : Int)) * 5 =
                -(5 * rA.num * (5 * (rA.den : Int) * (rB.den : Int))) := by
        rw [Int.neg_mul, Int.neg_mul]; congr 1; ac_rfl
      rw [k1, k2, k3]; omega
    have hRHS : 5 * rA.num * (rB.den : Int) * (5 * rA.num) =
                5 * rA.num * (5 * rA.num * (rB.den : Int)) := by ac_rfl
    have hcore : 5 * (rA.den : Int) * rB.num + 25 * rA.num * (rB.den : Int) - 5 * (rA.den : Int) * (rB.den : Int) ≤
                 5 * rA.num * (rB.den : Int) := by
      have h5 : 5 * (4 * rA.num * (rB.den : Int) + rB.num * (rA.den : Int)) ≤
                5 * ((rA.den : Int) * (rB.den : Int)) :=
        Int.mul_le_mul_of_nonneg_left hk' (by decide)
      have m1 : 5 * (4 * rA.num * (rB.den : Int) + rB.num * (rA.den : Int)) =
                20 * (rA.num * (rB.den : Int)) + 5 * (rA.den : Int) * rB.num := by
        rw [Int.mul_add]
        have s1 : 5 * (4 * rA.num * (rB.den : Int)) = 20 * (rA.num * (rB.den : Int)) := by
          have h20 : (20 : Int) = 5 * 4 := by decide
          rw [h20]; ac_rfl
        have s2 : 5 * (rB.num * (rA.den : Int)) = 5 * (rA.den : Int) * rB.num := by ac_rfl
        rw [s1, s2]
      have m2 : 5 * ((rA.den : Int) * (rB.den : Int)) = 5 * (rA.den : Int) * (rB.den : Int) := by ac_rfl
      have m3 : 25 * rA.num * (rB.den : Int) = 25 * (rA.num * (rB.den : Int)) := by ac_rfl
      have m4 : 5 * rA.num * (rB.den : Int) = 5 * (rA.num * (rB.den : Int)) := by ac_rfl
      rw [m1, m2] at h5
      rw [m3, m4]
      omega
    have h5ra_nn : (0 : Int) ≤ 5 * rA.num := by omega
    have hfinal := Int.mul_le_mul_of_nonneg_left hcore h5ra_nn
    rw [← hLHS, ← hRHS] at hfinal
    exact hfinal
  exact ⟨hα_pos, hα_lt1, hrA', hrB'⟩

/-! ## 5. Kernel-Verified PP2 `strategic_summary.json` Fixtures -/

/-- Exact PP2 lopsided bimatrix unit game from `storyworlds/tools/pp2_balance/strategic_pilot.mjs`:
    `R = [[1, 0], [0, 1/2]]`, `C = [[0, 1], [1, 0]]`. -/
def pp2LopsidedGame : PP2Bimatrix where
  R := [[Q.one, Q.zero], [Q.zero, Q.mk' 1 2]]
  C := [[Q.zero, Q.one], [Q.one, Q.zero]]

/-- Kernel-verified exact replay of PP2 `strategic_summary.json`:
    - `exact_lopsided`: `x=[1/2, 1/2], y=[1/3, 2/3]` -> `rA=0, rB=0`, CERTIFIED!
    - `corner`: `x=[1/2, 1/2], y=[0, 1]` -> `rA=1/4, rB=0`, NOT certified (`1/4 > 1/5`)!
    - `projected`: KITE projection `x'=[2/5, 3/5], y=[0, 1]` -> `rA'=1/5, rB'=1/5`, CERTIFIED! -/
theorem pp2_strategic_summary_fixtures_certified :
    let xExact := [Q.mk' 1 2, Q.mk' 1 2]
    let yExact := [Q.mk' 1 3, Q.mk' 2 3]
    let xCorner := [Q.mk' 1 2, Q.mk' 1 2]
    let yCorner := [Q.zero, Q.one]
    let xProj := kiteMixRow xCorner 1 (Q.mk' 1 5)
    certifyPP2EpsNash pp2LopsidedGame xExact yExact = true ∧
    pp2LopsidedGame.rowRegret xExact yExact ≈q Q.zero ∧
    pp2LopsidedGame.colRegret xExact yExact ≈q Q.zero ∧
    certifyPP2EpsNash pp2LopsidedGame xCorner yCorner = false ∧
    pp2LopsidedGame.rowRegret xCorner yCorner ≈q Q.mk' 1 4 ∧
    pp2LopsidedGame.colRegret xCorner yCorner ≈q Q.zero ∧
    certifyPP2EpsNash pp2LopsidedGame xProj yCorner = true ∧
    pp2LopsidedGame.rowRegret xProj yCorner ≈q Q.mk' 1 5 ∧
    pp2LopsidedGame.colRegret xProj yCorner ≈q Q.mk' 1 5 := by
  decide

end StoryworldLean
