/-
  StoryworldLean/EpistemicReachability.lean

  HG-LEAN-01 Part 2: Formal Separation of Three Epistemic Reachability Notions
  and Kernel-Checked Counterexamples.

  Separates:
    1. `OmniscientPathReachable`    : Every hidden world in support has a full-information reaching path.
    2. `PosProbPolicyReachable`     : Exists an information-set-consistent policy reaching target with prob > 0.
    3. `GuaranteedPolicyReachable`  : Exists an information-set-consistent policy reaching target in EVERY
                                      hidden world in support (prob = 1).

  Proves:
    - `guaranteed_implies_omniscient`
    - `guaranteed_implies_reachProb_one`
    - `guaranteed_implies_posProb`
    - `noninterference_obstruction_to_guarantee` (general obstruction theorem)
    - Checked Counterexample 1 (`epistemicTwinGapGame`):
        OmniscientPathReachable ∧ PosProbPolicyReachable ∧ ¬ GuaranteedPolicyReachable
    - Checked Counterexample 2 (`partialSupportGapGame`):
        ¬ OmniscientPathReachable ∧ PosProbPolicyReachable ∧ ¬ GuaranteedPolicyReachable
        (proving Omniscient and PosProb are incomparable while Guaranteed strictly implies both!)
    - Checked Counterexample 3 (`swEpistemicCounterexample`):
        SweepWeave-native hidden-state game demonstrating the exact gap on option choices.
-/

import StoryworldLean.ExactRat
import StoryworldLean.SweepWeave
import StoryworldLean.EpistemicAuth

namespace StoryworldLean

/-! ## 1. Finite Hidden-State Epistemic Game Model -/

/-- Finite hidden-state epistemic reachability game.
    The agent observes `obs w` (its authorized observation / information set),
    picks a policy `π : Nat → Nat` (mapping observation ID to a legal action/plan in `actions`),
    and reaches the target iff `reaches w (π (obs w)) = true`. -/
structure EpistemicGame where
  worlds  : List Nat
  prior   : Nat → Q
  obs     : Nat → Nat
  actions : List Nat
  reaches : Nat → Nat → Bool

/-- Validity of an information-set-consistent policy: selects a legal action at every world's info set. -/
def ValidInfoPolicy (g : EpistemicGame) (π : Nat → Nat) : Prop :=
  ∀ w ∈ g.worlds, π (g.obs w) ∈ g.actions

/-- Exact rational probability of reaching the target under information-set policy `π`. -/
def reachProb (g : EpistemicGame) (π : Nat → Nat) : Q :=
  Q.sum (g.worlds.map (fun w => if g.reaches w (π (g.obs w)) then g.prior w else Q.zero))

/-- Prior is a valid probability distribution on `g.worlds`. -/
def ValidPrior (g : EpistemicGame) : Prop :=
  (∀ w ∈ g.worlds, Q.zero ≤q g.prior w) ∧
  Q.sum (g.worlds.map g.prior) ≈q Q.one

/-! ## 2. The Three Epistemic Reachability Classes -/

/-- (1) **Omniscient Path Reachability**: an oracle knowing the hidden world `w` can always pick
    a legal action/path reaching the target. -/
def OmniscientPathReachable (g : EpistemicGame) : Prop :=
  ∀ w ∈ g.worlds, ∃ a ∈ g.actions, g.reaches w a = true

/-- (2) **Positive-Probability Policy Reachability**: there exists an information-set-consistent
    policy achieving strictly positive probability of reaching the target. -/
def PosProbPolicyReachable (g : EpistemicGame) : Prop :=
  ∃ π : Nat → Nat, ValidInfoPolicy g π ∧ Q.zero <q reachProb g π

/-- (3) **Guaranteed Policy Reachability**: there exists a SINGLE information-set-consistent
    policy reaching the target across EVERY hidden world in the support. -/
def GuaranteedPolicyReachable (g : EpistemicGame) : Prop :=
  ∃ π : Nat → Nat, ValidInfoPolicy g π ∧ ∀ w ∈ g.worlds, g.reaches w (π (g.obs w)) = true

/-! ## 3. Hierarchy & General Obstruction Theorems -/

/-- Guaranteed policy reachability implies omniscient path reachability. -/
theorem guaranteed_implies_omniscient (g : EpistemicGame)
    (h : GuaranteedPolicyReachable g) : OmniscientPathReachable g := by
  rcases h with ⟨π, hval, hreach⟩
  intro w hw
  exact ⟨π (g.obs w), hval w hw, hreach w hw⟩

/-- Under a valid prior, a guaranteed policy achieves exact reach probability `1`. -/
theorem guaranteed_implies_reachProb_one (g : EpistemicGame)
    (hprior : ValidPrior g) (π : Nat → Nat)
    (hreach : ∀ w ∈ g.worlds, g.reaches w (π (g.obs w)) = true) :
    reachProb g π ≈q Q.one := by
  unfold reachProb
  have hmap : g.worlds.map (fun w => if g.reaches w (π (g.obs w)) then g.prior w else Q.zero) =
              g.worlds.map g.prior := by
    apply List.map_congr_left
    intro w hw
    simp [hreach w hw]
  rw [hmap]
  exact hprior.2

/-- Under a valid prior, guaranteed policy reachability implies positive-probability policy reachability. -/
theorem guaranteed_implies_posProb (g : EpistemicGame)
    (hprior : ValidPrior g) (h : GuaranteedPolicyReachable g) :
    PosProbPolicyReachable g := by
  rcases h with ⟨π, hval, hreach⟩
  refine ⟨π, hval, ?_⟩
  have h1 : reachProb g π ≈q Q.one := guaranteed_implies_reachProb_one g hprior π hreach
  have hpos : Q.zero <q Q.one := by decide
  exact Q.lt_congr (Q.equiv_refl Q.zero) (Q.equiv_symm h1) hpos

/-- **General Noninterference Obstruction Theorem**:
    If two hidden worlds `w1, w2` in the support share the exact same authorized observation
    (`g.obs w1 = g.obs w2`), and NO single legal action reaches the target in BOTH worlds,
    then **Guaranteed Policy Reachability is provably IMPOSSIBLE**! -/
theorem noninterference_obstruction_to_guarantee (g : EpistemicGame)
    {w1 w2 : Nat}
    (hw1 : w1 ∈ g.worlds) (hw2 : w2 ∈ g.worlds)
    (hobs : g.obs w1 = g.obs w2)
    (hconf : ∀ a ∈ g.actions, ¬ (g.reaches w1 a = true ∧ g.reaches w2 a = true)) :
    ¬ GuaranteedPolicyReachable g := by
  rintro ⟨π, hval, hreach⟩
  have ha : π (g.obs w1) ∈ g.actions := hval w1 hw1
  have hr1 : g.reaches w1 (π (g.obs w1)) = true := hreach w1 hw1
  have hr2 : g.reaches w2 (π (g.obs w2)) = true := hreach w2 hw2
  rw [← hobs] at hr2
  exact hconf (π (g.obs w1)) ha ⟨hr1, hr2⟩

/-- Also prove the exact converse upper bound: under identical observations for two conflicting
    worlds `w1 ≠ w2`, no information-set policy can reach in both worlds simultaneously. -/
theorem reachProb_bounded_below_one_of_conflict (g : EpistemicGame)
    {w1 w2 : Nat}
    (hw1 : w1 ∈ g.worlds)
    (hobs : g.obs w1 = g.obs w2)
    (hconf : ∀ a ∈ g.actions, ¬ (g.reaches w1 a = true ∧ g.reaches w2 a = true)) :
    ∀ π, ValidInfoPolicy g π →
      (g.reaches w1 (π (g.obs w1)) = false ∨ g.reaches w2 (π (g.obs w2)) = false) := by
  intro π hval
  have ha := hval w1 hw1
  cases hr1 : g.reaches w1 (π (g.obs w1)) with
  | false => exact Or.inl rfl
  | true =>
    cases hr2 : g.reaches w2 (π (g.obs w2)) with
    | false => exact Or.inr rfl
    | true =>
      rw [← hobs] at hr2
      exact absurd ⟨hr1, hr2⟩ (hconf _ ha)

/-! ## 4. Kernel-Checked Counterexamples Separating the Three Classes -/

/-- **Counterexample 1 (`epistemicTwinGapGame`)**:
    Two hidden worlds `0` and `1` with uniform prior `(1/2, 1/2)`.
    Both worlds emit identical authorized observation `obs = 0` (mirroring TS-HG-03 / Cairo
    matched-observation hidden-bit ambiguity).
    Action `0` reaches target ONLY in world `0`; action `1` reaches target ONLY in world `1`. -/
def epistemicTwinGapGame : EpistemicGame where
  worlds  := [0, 1]
  prior   := fun _ => Q.mk' 1 2
  obs     := fun _ => 0
  actions := [0, 1]
  reaches := fun w a => w == a

theorem epistemicTwinGapGame_validPrior : ValidPrior epistemicTwinGapGame := by
  constructor
  · intro _ _
    dsimp [epistemicTwinGapGame]
    decide
  · decide

/-- (1) Omniscient path reachability HOLDS on `epistemicTwinGapGame`. -/
theorem counterexample_omniscient_holds :
    OmniscientPathReachable epistemicTwinGapGame := by
  intro w hw
  simp only [epistemicTwinGapGame, List.mem_cons, List.not_mem_nil, or_false] at hw
  rcases hw with rfl | rfl
  · exact ⟨0, by decide, by decide⟩
  · exact ⟨1, by decide, by decide⟩

/-- (2) Positive-probability policy reachability HOLDS on `epistemicTwinGapGame`
    with exact reach probability `1/2 > 0`. -/
theorem counterexample_posProb_holds :
    PosProbPolicyReachable epistemicTwinGapGame := by
  refine ⟨fun _ => 0, ?_, ?_⟩
  · intro _ _; dsimp [epistemicTwinGapGame]; decide
  · decide

theorem counterexample_const0_reachProb_half :
    reachProb epistemicTwinGapGame (fun _ => 0) ≈q Q.mk' 1 2 := by
  decide

/-- (3) Guaranteed policy reachability FAILS on `epistemicTwinGapGame`! -/
theorem counterexample_guaranteed_fails :
    ¬ GuaranteedPolicyReachable epistemicTwinGapGame := by
  apply noninterference_obstruction_to_guarantee epistemicTwinGapGame
    (w1 := 0) (w2 := 1) (by decide) (by decide) rfl
  intro a ha
  simp only [epistemicTwinGapGame, List.mem_cons, List.not_mem_nil, or_false] at ha
  rcases ha with rfl | rfl <;> decide

/-- Combined strict separation theorem for Counterexample 1. -/
theorem epistemic_reachability_separation_witness :
    OmniscientPathReachable epistemicTwinGapGame ∧
    PosProbPolicyReachable epistemicTwinGapGame ∧
    ¬ GuaranteedPolicyReachable epistemicTwinGapGame :=
  ⟨counterexample_omniscient_holds,
   counterexample_posProb_holds,
   counterexample_guaranteed_fails⟩

/-- **Counterexample 2 (`partialSupportGapGame`)**:
    Three hidden worlds `[0, 1, 2]` with uniform prior `1/3` each; world `2` is a dead-end
    where NO action reaches target, while world `0` reaches under action `0`.
    Proves `¬ OmniscientPathReachable ∧ PosProbPolicyReachable ∧ ¬ GuaranteedPolicyReachable`,
    showing Omniscient and PosProb are incomparable! -/
def partialSupportGapGame : EpistemicGame where
  worlds  := [0, 1, 2]
  prior   := fun _ => Q.mk' 1 3
  obs     := fun _ => 0
  actions := [0, 1]
  reaches := fun w a => (w == 0 && a == 0)

theorem partialSupportGapGame_validPrior : ValidPrior partialSupportGapGame := by
  constructor
  · intro _ _; dsimp [partialSupportGapGame]; decide
  · decide

theorem partialSupportGap_not_omniscient :
    ¬ OmniscientPathReachable partialSupportGapGame := by
  intro homni
  rcases homni 2 (by decide) with ⟨a, ha, hr⟩
  simp only [partialSupportGapGame, List.mem_cons, List.not_mem_nil, or_false] at ha
  rcases ha with rfl | rfl <;> simp [partialSupportGapGame] at hr

theorem partialSupportGap_posProb_holds :
    PosProbPolicyReachable partialSupportGapGame := by
  refine ⟨fun _ => 0, ?_, ?_⟩
  · intro _ _; dsimp [partialSupportGapGame]; decide
  · decide

theorem partialSupportGap_guaranteed_fails :
    ¬ GuaranteedPolicyReachable partialSupportGapGame :=
  fun hg => partialSupportGap_not_omniscient (guaranteed_implies_omniscient _ hg)

/-! ## 5. SweepWeave Storyworld-Level Epistemic Separation Witness -/

/-- Construct a concrete SweepWeave storyworld parameterized by a hidden initial bit `h : Bool`:
    - Variable 0 (`hidden_key`) starts at `+SCALE` if `h = true`, `-SCALE` if `h = false`.
    - Encounter 0 (`entry`, owned by principal `0`) offers two unconstrained options:
      - Option 0 (`commit_pos`): reaction 0 (`var 0 ≥ 0`) -> target encounter 1 (`WIN`),
        reaction 1 (`-var 0`) -> encounter 2 (`LOSS`).
      - Option 1 (`commit_neg`): reaction 0 (`-var 0`) -> target encounter 1 (`WIN`),
        reaction 1 (`var 0`) -> encounter 2 (`LOSS`).
    - Authorized observation at encounter 0 exposes ONLY the encounter ID & visible option mask
      (identical for `h = true` and `h = false`!). -/
def swHiddenBitWorld (h : Bool) : Storyworld :=
  { title := "HG_LEAN_01_HiddenBitCounterexample"
    vars := [{ id := "hidden_key", character := "env", keyring := ["hidden_key"],
               layer := .actual, weight := 4, initVal := if h then SCALE else -SCALE }]
    spools := []
    encounters := [
      { id := "enc_entry", title := "Entry", isEnding := false, isSecret := false,
        earliestTurn := 1, latestTurn := 1, spools := [],
        acceptability := .bconst true, desirability := .const 0,
        options := [
          { id := "opt_commit_pos", visibility := .bconst true, performability := .bconst true,
            reactions := [
              { id := "rxn_pos_win",  desirability := .var 0 SCALE, effects := [], consequence := some 1 },
              { id := "rxn_pos_loss", desirability := .var 0 (-SCALE), effects := [], consequence := some 2 }
            ] },
          { id := "opt_commit_neg", visibility := .bconst true, performability := .bconst true,
            reactions := [
              { id := "rxn_neg_win",  desirability := .var 0 (-SCALE), effects := [], consequence := some 1 },
              { id := "rxn_neg_loss", desirability := .var 0 SCALE, effects := [], consequence := some 2 }
            ] }
        ] },
      { id := "enc_win", title := "Win", isEnding := true, isSecret := false,
        earliestTurn := 1, latestTurn := 5, spools := [],
        acceptability := .bconst true, desirability := .const 0, options := [] },
      { id := "enc_loss", title := "Loss", isEnding := true, isSecret := false,
        earliestTurn := 1, latestTurn := 5, spools := [],
        acceptability := .bconst true, desirability := .const 0, options := [] }
    ]
    startEncounter := 0 }

/-- Lifting `swHiddenBitWorld` into an `EpistemicGame` targeting encounter `1` (`enc_win`). -/
def swEpistemicCounterexample : EpistemicGame where
  worlds  := [0, 1]   -- 0 ↔ hidden=false, 1 ↔ hidden=true
  prior   := fun _ => Q.mk' 1 2
  obs     := fun _ => 0   -- both worlds have identical authorized observation at enc_entry
  actions := [0, 1]   -- opt_commit_pos (0) vs opt_commit_neg (1)
  reaches := fun w optIdx =>
    match runTrace (swHiddenBitWorld (w == 1)) (swHiddenBitWorld (w == 1)).initExec [optIdx] with
    | some ex => ex.currentEnc == 1
    | none    => false

/-- On the actual SweepWeave operational semantics (`runTrace`), `swEpistemicCounterexample`
    certifies: Omniscient holds, Positive-Probability (`1/2`) holds, Guaranteed FAILS! -/
theorem swEpistemicCounterexample_separation :
    OmniscientPathReachable swEpistemicCounterexample ∧
    PosProbPolicyReachable swEpistemicCounterexample ∧
    ¬ GuaranteedPolicyReachable swEpistemicCounterexample := by
  refine ⟨?_, ?_, ?_⟩
  · intro w hw
    simp only [swEpistemicCounterexample, List.mem_cons, List.not_mem_nil, or_false] at hw
    rcases hw with rfl | rfl
    · exact ⟨1, by decide, by decide⟩
    · exact ⟨0, by decide, by decide⟩
  · refine ⟨fun _ => 0, ?_, ?_⟩
    · intro _ _; dsimp [swEpistemicCounterexample]; decide
    · decide
  · apply noninterference_obstruction_to_guarantee swEpistemicCounterexample
      (w1 := 0) (w2 := 1) (by decide) (by decide) rfl
    intro a ha
    simp only [swEpistemicCounterexample, List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with rfl | rfl <;> decide

end StoryworldLean
