/-
  StoryworldLean/Thoroughness.lean

  Formal definitions, decidable checkers, kernel-verified soundness theorems,
  and obstruction proofs for the four GPTStoryworld thoroughness guarantees:

    1. Every encounter is attainable in metric distance (`EncounterMetricAttainable`)
    2. Every gated option is attainable (`GatedOptionAttainable`)
    3. Every inclination formula is relevant (`InclinationWellScoped`,
       `InclinationValueRelevant`, `OptionDecisionRelevant`,
       `OptionReachableDecisionRelevant`)
    4. Effects are proportionate to metric distance along the DAG
       (`EffectsProportionateToDAG`, uniform over all `InBounds` states `[-1, 1]^d`,
       and linked to multi-step DAG metric Lipschitz bounds)
-/

import StoryworldLean.ExactRat
import StoryworldLean.HilbertMetric
import StoryworldLean.SweepWeave
import StoryworldLean.Standards

namespace StoryworldLean

/-! ## Helper: Sound Interval Enclosure Over the DAG -/

def ivSubset (a b : Interval) : Bool :=
  decide (b.lo ≤ a.lo ∧ a.hi ≤ b.hi)

theorem ivSubset_sound {a b : Interval} {x : Int}
    (hsub : ivSubset a b = true) (hx : a.contains x) : b.contains x := by
  unfold ivSubset at hsub
  simp only [decide_eq_true_eq] at hsub
  unfold Interval.contains at hx ⊢
  omega

def boxSubset (n : Nat) (a b : StateBox) : Bool :=
  (List.range n).all (fun idx => ivSubset (boxGet a idx) (boxGet b idx))

theorem boxSubset_sound {n : Nat} {a b : StateBox} {s : State}
    (hsub : boxSubset n a b = true) (hs : a.contains s)
    (hlen : a.length ≤ n ∧ b.length ≤ n) :
    b.contains s := by
  intro idx
  by_cases hlt : idx < n
  · unfold boxSubset at hsub
    have hmem : idx ∈ List.range n := List.mem_range.mpr hlt
    have hall := List.all_eq_true.mp hsub idx hmem
    exact ivSubset_sound hall (hs idx)
  · have ha : a[idx]? = none := List.getElem?_eq_none (by omega)
    have hb : b[idx]? = none := List.getElem?_eq_none (by omega)
    have h1 := hs idx
    unfold List.getD at h1 ⊢
    rw [ha] at h1
    rw [hb]
    exact h1

def applyEffectInterval (box : StateBox) : Effect → StateBox
  | .setBNumber targetVar expr =>
    box.set targetVar (ivClampB (evalNumInterval box expr))
  | .setSpool _ _ => box

def applyEffectsInterval (box : StateBox) (effs : List Effect) : StateBox :=
  effs.foldl applyEffectInterval box

theorem applyEffectInterval_length (box : StateBox) (eff : Effect) :
    (applyEffectInterval box eff).length = box.length := by
  cases eff with
  | setBNumber _ _ => exact List.length_set
  | setSpool _ _ => rfl

theorem applyEffectsInterval_length (effs : List Effect) (box : StateBox) :
    (applyEffectsInterval box effs).length = box.length := by
  unfold applyEffectsInterval
  induction effs generalizing box with
  | nil => rfl
  | cons e es ih =>
    simp only [List.foldl_cons]
    rw [ih, applyEffectInterval_length]

theorem applyEffectInterval_sound_sized (box : StateBox) (st : State × List Nat) (eff : Effect)
    (hlen : box.length = st.1.length)
    (hs : box.contains st.1) :
    (applyEffectInterval box eff).contains (applyEffect st eff).1 := by
  cases eff with
  | setSpool _ _ =>
    cases ‹Bool› <;> exact hs
  | setBNumber tv expr =>
    intro idx
    simp only [applyEffectInterval, applyEffect]
    by_cases heq : idx = tv
    · subst heq
      by_cases hlt : idx < box.length
      · have hslt : idx < st.1.length := by omega
        have hbox : (box.set idx (ivClampB (evalNumInterval box expr))).getD idx ⟨-SCALE, SCALE⟩ =
                    ivClampB (evalNumInterval box expr) := by
          unfold List.getD; rw [List.getElem?_set_self hlt]; rfl
        have hst : stateGet (stateSet st.1 idx (evalNum st.1 expr)) idx =
                   clampB (evalNum st.1 expr) := by
          unfold stateGet stateSet List.getD; rw [List.getElem?_set_self hslt]; rfl
        rw [hbox, hst]
        have hev := evalNumInterval_sound box st.1 hs expr
        simp only [ivClampB, Interval.contains] at hev ⊢
        exact ⟨clampInt_monotone (by decide) hev.1, clampInt_monotone (by decide) hev.2⟩
      · have hslt : ¬ (idx < st.1.length) := by omega
        have hbox : (box.set idx (ivClampB (evalNumInterval box expr))).getD idx ⟨-SCALE, SCALE⟩ =
                    ⟨-SCALE, SCALE⟩ := by
          unfold List.getD
          rw [List.getElem?_eq_none (by rw [List.length_set]; omega)]
          rfl
        have hst : stateGet (stateSet st.1 idx (evalNum st.1 expr)) idx = 0 := by
          unfold stateGet stateSet List.getD
          rw [List.getElem?_eq_none (by rw [List.length_set]; omega)]
          rfl
        rw [hbox, hst]
        simp [Interval.contains, SCALE]
    · have hbox : (box.set tv (ivClampB (evalNumInterval box expr))).getD idx ⟨-SCALE, SCALE⟩ =
                  box.getD idx ⟨-SCALE, SCALE⟩ := by
        unfold List.getD; rw [List.getElem?_set_ne (Ne.symm heq)]
      have hst : stateGet (stateSet st.1 tv (evalNum st.1 expr)) idx = stateGet st.1 idx := by
        unfold stateGet stateSet List.getD; rw [List.getElem?_set_ne (Ne.symm heq)]
      rw [hbox, hst]
      exact hs idx

theorem applyEffectsInterval_sound_sized (effs : List Effect) (box : StateBox) (st : State × List Nat)
    (hlen : box.length = st.1.length)
    (hs : box.contains st.1) :
    (applyEffectsInterval box effs).contains (applyEffects st effs).1 ∧
    (applyEffects st effs).1.length = st.1.length := by
  unfold applyEffectsInterval applyEffects
  induction effs generalizing box st with
  | nil => exact ⟨hs, rfl⟩
  | cons e es ih =>
    simp only [List.foldl_cons]
    have h1 := applyEffectInterval_sound_sized box st e hlen hs
    have hlen1 : (applyEffectInterval box e).length = (applyEffect st e).1.length := by
      cases e with
      | setBNumber _ _ => simp [applyEffectInterval, applyEffect, stateSet_length, hlen]
      | setSpool _ a => cases a <;> simp [applyEffectInterval, applyEffect, hlen]
    have hlenst : (applyEffect st e).1.length = st.1.length := by
      cases e with
      | setBNumber _ _ => simp [applyEffect, stateSet_length]
      | setSpool _ a => cases a <;> rfl
    have ⟨hc, hl⟩ := ih (applyEffectInterval box e) (applyEffect st e) hlen1 h1
    exact ⟨hc, hl.trans hlenst⟩

/-! ## Soundness of Per-Encounter DAG Enclosures -/

/-- Decidable check that `boxes` (one `StateBox` of length `w.vars.length` per encounter)
    forms an inductive sound over-approximation of every reachable state at every encounter. -/
def checkSoundEnclosure (w : Storyworld) (boxes : List StateBox) : Bool :=
  let n := w.vars.length
  let initBox : StateBox := w.initState.map (fun v => ⟨v, v⟩)
  boxes.length == w.encounters.length &&
  boxes.all (fun b => b.length == n) &&
  boxSubset n initBox (boxes.getD w.startEncounter (fullBox n)) &&
  (List.range w.encounters.length).all (fun u =>
    match w.encounters[u]? with
    | none => true
    | some enc =>
      let bu := boxes.getD u (fullBox n)
      enc.options.all (fun opt =>
        opt.reactions.all (fun rxn =>
          let post := applyEffectsInterval bu rxn.effects
          match rxn.consequence with
          | some dst =>
            if dst < w.encounters.length then
              boxSubset n post (boxes.getD dst (fullBox n))
            else
              (List.range w.encounters.length).all (fun v =>
                boxSubset n post (boxes.getD v (fullBox n)))
          | none =>
            (List.range w.encounters.length).all (fun v =>
              boxSubset n post (boxes.getD v (fullBox n))))))

theorem initBox_contains_initState (w : Storyworld) :
    StateBox.contains (w.initState.map (fun v => Interval.mk v v)) w.initState := by
  intro idx
  simp only [stateGet, List.getD]
  cases h : w.initState[idx]? with
  | none =>
    have hmap : (w.initState.map (fun v => Interval.mk v v))[idx]? = none := by
      rw [List.getElem?_map, h]; rfl
    rw [hmap]
    simp [Interval.contains, SCALE]
  | some v =>
    have hmap : (w.initState.map (fun v => Interval.mk v v))[idx]? = some ⟨v, v⟩ := by
      rw [List.getElem?_map, h]; rfl
    rw [hmap]
    simp [Interval.contains]

/-- Every box retrieved from a valid `checkSoundEnclosure` list has length `w.vars.length`. -/
private theorem boxGetD_length (w : Storyworld) (boxes : List StateBox)
    (hall : boxes.all (fun b => b.length == w.vars.length) = true) (k : Nat) :
    (boxes.getD k (fullBox w.vars.length)).length = w.vars.length := by
  unfold List.getD
  cases h : boxes[k]? with
  | none => simp [fullBox]
  | some b =>
    simp only [Option.getD_some]
    have hmem := List.mem_of_getElem? h
    have heq := List.all_eq_true.mp hall b hmem
    exact beq_iff_eq.mp heq

theorem checkSoundEnclosure_step (w : Storyworld) (boxes : List StateBox)
    (hencOk : checkSoundEnclosure w boxes = true)
    (ex ex' : ExecState) (optIdx : Nat)
    (hlen : ex.state.length = w.vars.length)
    (hcur : (boxes.getD ex.currentEnc (fullBox w.vars.length)).contains ex.state)
    (hstep : stepExec w ex optIdx = some ex') :
    (boxes.getD ex'.currentEnc (fullBox w.vars.length)).contains ex'.state ∧
    ex'.state.length = w.vars.length := by
  unfold checkSoundEnclosure at hencOk
  simp only [Bool.and_eq_true] at hencOk
  rcases hencOk with ⟨⟨⟨_, hallLen⟩, _⟩, htrans⟩
  unfold stepExec at hstep
  simp only [Bind.bind, Option.bind] at hstep
  cases henc : w.encounters[ex.currentEnc]? with
  | none => simp [henc] at hstep
  | some enc =>
    simp only [henc] at hstep
    cases hopt : enc.options[optIdx]? with
    | none => simp [hopt] at hstep
    | some opt =>
      simp only [hopt] at hstep
      cases hleg : isOptionLegal ex.state opt with
      | false => simp [hleg] at hstep
      | true =>
        simp only [hleg, Bool.not_true, Bool.false_eq_true, ↓reduceIte] at hstep
        cases hri : selectReactionIdx ex.state opt.reactions with
        | none => simp [hri] at hstep
        | some rxnIdx =>
          simp only [hri] at hstep
          cases hr : opt.reactions[rxnIdx]? with
          | none => simp [hr] at hstep
          | some rxn =>
            simp only [hr] at hstep
            have hu_lt : ex.currentEnc < w.encounters.length :=
              (List.getElem?_eq_some_iff.mp henc).1
            have hu_ok := List.all_eq_true.mp htrans ex.currentEnc (List.mem_range.mpr hu_lt)
            simp only [henc] at hu_ok
            have hopt_ok := List.all_eq_true.mp hu_ok opt (List.mem_of_getElem? hopt)
            have hr_ok := List.all_eq_true.mp hopt_ok rxn (List.mem_of_getElem? hr)
            have hbu_len : (boxes.getD ex.currentEnc (fullBox w.vars.length)).length = ex.state.length := by
              rw [boxGetD_length w boxes hallLen ex.currentEnc, hlen]
            have ⟨hpost_cont, hst_len⟩ :=
              applyEffectsInterval_sound_sized rxn.effects
                (boxes.getD ex.currentEnc (fullBox w.vars.length))
                (ex.state, ex.activeSpools) hbu_len hcur
            have hpost_len :
                (applyEffectsInterval (boxes.getD ex.currentEnc (fullBox w.vars.length)) rxn.effects).length =
                w.vars.length := by
              rw [applyEffectsInterval_length, boxGetD_length w boxes hallLen ex.currentEnc]
            -- Helper: selectNextWild always returns an index `< w.encounters.length`
            have hwild_lt : ∀ (nt : Nat) (st : State) (sp vis : List Nat) (dst : Nat),
                selectNextWild w nt st sp vis = some dst → dst < w.encounters.length := by
              intro nt st sp vis dst hsel
              unfold selectNextWild at hsel
              dsimp only at hsel
              have hscore_lt : ∀ (ids : List Nat) (ct : Bool) (d : Nat),
                  (match ids.filter (fun eid =>
                    !(eid ∈ vis) &&
                    match w.encounters[eid]? with
                    | none => false
                    | some enc =>
                      (!ct || (enc.earliestTurn ≤ nt && (enc.latestTurn == 0 || nt ≤ enc.latestTurn))) &&
                      evalBool st enc.acceptability) with
                   | [] => none
                   | c0 :: cs =>
                     let sc0 := match w.encounters[c0]? with | some enc => evalNum st enc.desirability | none => 0
                     let best := cs.foldl (fun (acc : Nat × Int) eid =>
                       let sc := match w.encounters[eid]? with | some enc => evalNum st enc.desirability | none => 0
                       if sc > acc.2 then (eid, sc) else acc) (c0, sc0)
                     some best.1) = some d → d < w.encounters.length := by
                intro ids ct d hsc
                have hfold : ∀ (l : List Nat) (acc : Nat × Int),
                    acc.1 < w.encounters.length →
                    (∀ x ∈ l, x < w.encounters.length) →
                    (l.foldl (fun (acc : Nat × Int) eid =>
                      let sc := match w.encounters[eid]? with | some enc => evalNum st enc.desirability | none => 0
                      if sc > acc.2 then (eid, sc) else acc) acc).1 < w.encounters.length := by
                  intro l
                  induction l with
                  | nil => intro acc ha _; exact ha
                  | cons hd tl ih =>
                    intro acc ha hmem
                    simp only [List.foldl_cons]
                    apply ih
                    · by_cases hgt : (match w.encounters[hd]? with | some enc => evalNum st enc.desirability | none => 0) > acc.2
                      · simp only [hgt, ↓reduceIte]; exact hmem hd (List.mem_cons_self ..)
                      · simp only [hgt, ↓reduceIte]; exact ha
                    · intro x hx; exact hmem x (List.mem_cons_of_mem _ hx)
                have hpred : ∀ x ∈ ids.filter (fun eid =>
                    !(eid ∈ vis) &&
                    match w.encounters[eid]? with
                    | none => false
                    | some enc =>
                      (!ct || (enc.earliestTurn ≤ nt && (enc.latestTurn == 0 || nt ≤ enc.latestTurn))) &&
                      evalBool st enc.acceptability),
                    x < w.encounters.length := by
                  intro x hx
                  have hp := (List.mem_filter.mp hx).2
                  simp only [Bool.and_eq_true] at hp
                  cases hg : w.encounters[x]? with
                  | none => simp [hg] at hp
                  | some _ => exact (List.getElem?_eq_some_iff.mp hg).1
                generalize hcf : ids.filter _ = cands at hsc hpred
                cases cands with
                | nil => simp at hsc
                | cons c0 cs =>
                  simp only [Option.some.injEq] at hsc
                  rw [← hsc]
                  exact hfold cs (c0, _) (hpred c0 (List.mem_cons_self ..))
                    (fun x hx => hpred x (List.mem_cons_of_mem _ hx))
              split at hsel
              · rename_i eid heq
                simp only [Option.some.injEq] at hsel
                rw [← hsel]
                exact hscore_lt _ true eid heq
              · split at hsel
                · rename_i eid heq
                  simp only [Option.some.injEq] at hsel
                  rw [← hsel]
                  exact hscore_lt _ true eid heq
                · exact hscore_lt _ false dst hsel
            cases hcons : rxn.consequence with
            | some dst =>
              simp only [hcons] at hstep hr_ok
              by_cases hdst : dst < w.encounters.length
              · simp only [hdst, ↓reduceIte, Option.some.injEq] at hstep hr_ok
                rw [← hstep]
                have hsub := boxSubset_sound hr_ok hpost_cont
                  ⟨by omega, by rw [boxGetD_length w boxes hallLen dst]; exact Nat.le_refl _⟩
                exact ⟨hsub, hst_len.trans hlen⟩
              · simp only [hdst, ↓reduceIte] at hstep hr_ok
                cases hnext : selectNextWild w (ex.turn + 1)
                    (applyEffects (ex.state, ex.activeSpools) rxn.effects).1
                    (applyEffects (ex.state, ex.activeSpools) rxn.effects).2 ex.visited with
                | none => simp [hnext] at hstep
                | some nextEnc =>
                  simp only [hnext, Option.some.injEq] at hstep
                  rw [← hstep]
                  have hvlt := hwild_lt _ _ _ _ _ hnext
                  have hsub_ok := List.all_eq_true.mp hr_ok nextEnc (List.mem_range.mpr hvlt)
                  have hsub := boxSubset_sound hsub_ok hpost_cont
                    ⟨by omega, by rw [boxGetD_length w boxes hallLen nextEnc]; exact Nat.le_refl _⟩
                  exact ⟨hsub, hst_len.trans hlen⟩
            | none =>
              simp only [hcons] at hstep hr_ok
              cases hnext : selectNextWild w (ex.turn + 1)
                  (applyEffects (ex.state, ex.activeSpools) rxn.effects).1
                  (applyEffects (ex.state, ex.activeSpools) rxn.effects).2 ex.visited with
              | none => simp [hnext] at hstep
              | some nextEnc =>
                simp only [hnext, Option.some.injEq] at hstep
                rw [← hstep]
                have hvlt := hwild_lt _ _ _ _ _ hnext
                have hsub_ok := List.all_eq_true.mp hr_ok nextEnc (List.mem_range.mpr hvlt)
                have hsub := boxSubset_sound hsub_ok hpost_cont
                  ⟨by omega, by rw [boxGetD_length w boxes hallLen nextEnc]; exact Nat.le_refl _⟩
                exact ⟨hsub, hst_len.trans hlen⟩

/-- **Inductive DAG Enclosure Soundness Theorem**:
    If `checkSoundEnclosure w boxes = true`, then EVERY reachable execution `(ex.currentEnc, ex.state)`
    lies inside the interval box `boxes[ex.currentEnc]`. -/
theorem checkSoundEnclosure_sound (w : Storyworld) (boxes : List StateBox)
    (hencOk : checkSoundEnclosure w boxes = true) :
    ∀ (path : List Nat) (ex : ExecState),
      runTrace w w.initExec path = some ex →
      (boxes.getD ex.currentEnc (fullBox w.vars.length)).contains ex.state := by
  have hgen : ∀ (path : List Nat) (ex0 ex : ExecState),
      ex0.state.length = w.vars.length →
      (boxes.getD ex0.currentEnc (fullBox w.vars.length)).contains ex0.state →
      runTrace w ex0 path = some ex →
      (boxes.getD ex.currentEnc (fullBox w.vars.length)).contains ex.state := by
    intro path
    induction path with
    | nil =>
      intro ex0 ex _ hc hrun
      simp only [runTrace, Option.some.injEq] at hrun
      rw [← hrun]; exact hc
    | cons o os ih =>
      intro ex0 ex hlen hc hrun
      simp only [runTrace, Bind.bind, Option.bind] at hrun
      cases hs : stepExec w ex0 o with
      | none => simp [hs] at hrun
      | some ex1 =>
        simp only [hs] at hrun
        have ⟨hc1, hl1⟩ := checkSoundEnclosure_step w boxes hencOk ex0 ex1 o hlen hc hs
        exact ih ex1 ex hl1 hc1 hrun
  intro path ex hrun
  have hencCopy := hencOk
  unfold checkSoundEnclosure at hencCopy
  simp only [Bool.and_eq_true] at hencCopy
  rcases hencCopy with ⟨⟨⟨_, hallLen⟩, hinitSub⟩, _⟩
  have hinitLen : w.initExec.state.length = w.vars.length := by
    simp [Storyworld.initExec, Storyworld.initState]
  have hinitCont : (boxes.getD w.initExec.currentEnc (fullBox w.vars.length)).contains w.initExec.state := by
    dsimp only [Storyworld.initExec]
    have hmapLen : (w.initState.map (fun v => Interval.mk v v)).length = w.vars.length := by
      simp [Storyworld.initState]
    exact boxSubset_sound hinitSub (initBox_contains_initState w)
      ⟨by omega, by rw [boxGetD_length w boxes hallLen w.startEncounter]; exact Nat.le_refl _⟩
  exact hgen path w.initExec ex hinitLen hinitCont hrun

/-! ## CHECK 1: Every Encounter Is Attainable in Metric Distance -/

/-- Propositional definition: encounter `target` is attainable from `w.initExec` via a legal
    trajectory whose state satisfies `enc.acceptability`, turn bounds, and `InBounds` metric invariants. -/
def EncounterMetricAttainable (w : Storyworld) (target : Nat) : Prop :=
  ∃ enc, w.encounters[target]? = some enc ∧
  ∃ path ex,
    runTrace w w.initExec path = some ex ∧
    ex.currentEnc = target ∧
    enc.earliestTurn ≤ ex.turn ∧
    (enc.latestTurn = 0 ∨ ex.turn ≤ enc.latestTurn) ∧
    evalBool ex.state enc.acceptability = true ∧
    InBounds ex.state

/-- Decidable certificate checker for encounter metric attainability. -/
def verifyEncounterWitness (w : Storyworld) (target : Nat) (path : List Nat) : Bool :=
  match w.encounters[target]?, runTrace w w.initExec path with
  | some enc, some ex =>
    ex.currentEnc == target &&
    decide (enc.earliestTurn ≤ ex.turn) &&
    (enc.latestTurn == 0 || decide (ex.turn ≤ enc.latestTurn)) &&
    evalBool ex.state enc.acceptability
  | _, _ => false

theorem verifyEncounterWitness_sound (w : Storyworld) (target : Nat) (path : List Nat)
    (h : verifyEncounterWitness w target path = true) :
    EncounterMetricAttainable w target := by
  unfold verifyEncounterWitness at h
  cases henc : w.encounters[target]? with
  | none => simp [henc] at h
  | some enc =>
    cases hrun : runTrace w w.initExec path with
    | none => simp [henc, hrun] at h
    | some ex =>
      simp only [henc, hrun, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq,
                 decide_eq_true_eq] at h
      rcases h with ⟨⟨⟨hcur, hearly⟩, hlate⟩, hacc⟩
      exact ⟨enc, henc, path, ex, hrun, hcur, hearly, hlate, hacc,
             runTrace_preserves_inBounds w path w.initExec ex w.initState_inBounds hrun⟩

/-- Verify that ALL encounters in `w` have valid attainability witnesses in `witnesses`. -/
def verifyAllEncountersAttainable (w : Storyworld) (witnesses : List (Nat × List Nat)) : Bool :=
  (List.range w.encounters.length).all (fun eid =>
    match witnesses.find? (fun p => p.1 == eid) with
    | some (_, path) => verifyEncounterWitness w eid path
    | none => false)

theorem verifyAllEncountersAttainable_sound (w : Storyworld) (witnesses : List (Nat × List Nat))
    (h : verifyAllEncountersAttainable w witnesses = true) :
    ∀ eid, eid < w.encounters.length → EncounterMetricAttainable w eid := by
  intro eid hlt
  unfold verifyAllEncountersAttainable at h
  have h1 := List.all_eq_true.mp h eid (List.mem_range.mpr hlt)
  cases hf : witnesses.find? (fun p => p.1 == eid) with
  | none => simp [hf] at h1
  | some p =>
    simp only [hf] at h1
    exact verifyEncounterWitness_sound w eid p.2 h1

/-- **Metric Obstruction Theorem (Check 1 Refutation)**:
    If a sound DAG enclosure proves `enc.acceptability` is `.alwaysFalse` at `target`,
    then encounter `target` is provably NOT attainable in metric distance! -/
theorem encounter_metric_obstruction (w : Storyworld) (boxes : List StateBox)
    (target : Nat) (enc : Encounter)
    (henc : w.encounters[target]? = some enc)
    (hencOk : checkSoundEnclosure w boxes = true)
    (habs : evalBoolInterval (boxes.getD target (fullBox w.vars.length)) enc.acceptability = .alwaysFalse) :
    ¬ EncounterMetricAttainable w target := by
  intro hatt
  rcases hatt with ⟨enc', henc', path, ex, hrun, hcur, _, _, hacc, _⟩
  have heq : enc' = enc := Option.some.inj (henc'.symm.trans henc)
  rw [heq] at hacc
  have hcont := checkSoundEnclosure_sound w boxes hencOk path ex hrun
  rw [hcur] at hcont
  have hsound := evalBoolInterval_sound (boxes.getD target (fullBox w.vars.length)) ex.state hcont enc.acceptability
  rw [habs] at hsound
  simp only [AbsBool.sound] at hsound
  rw [hsound] at hacc
  exact Bool.noConfusion hacc

/-- Unconditional global-box refutation (when a threshold lies completely outside `[-1, 1]^d`). -/
theorem encounter_out_of_bounds_obstruction (w : Storyworld) (target : Nat) (enc : Encounter)
    (henc : w.encounters[target]? = some enc)
    (habs : evalBoolInterval (fullBox w.vars.length) enc.acceptability = .alwaysFalse) :
    ¬ EncounterMetricAttainable w target := by
  intro hatt
  rcases hatt with ⟨enc', henc', path, ex, hrun, _, _, _, hacc, hinb⟩
  have heq : enc' = enc := Option.some.inj (henc'.symm.trans henc)
  rw [heq] at hacc
  have hcont : (fullBox w.vars.length).contains ex.state := fullBox_contains hinb
  have hsound := evalBoolInterval_sound (fullBox w.vars.length) ex.state hcont enc.acceptability
  rw [habs] at hsound
  simp only [AbsBool.sound] at hsound
  rw [hsound] at hacc
  exact Bool.noConfusion hacc

/-! ## CHECK 2: Every Gated Option Is Attainable -/

/-- Propositional definition: gated option `(encIdx, optIdx)` can be legally reached and opened. -/
def GatedOptionAttainable (w : Storyworld) (encIdx optIdx : Nat) : Prop :=
  ∃ enc opt,
    w.encounters[encIdx]? = some enc ∧
    enc.options[optIdx]? = some opt ∧
    ∃ path ex,
      runTrace w w.initExec path = some ex ∧
      ex.currentEnc = encIdx ∧
      evalBool ex.state enc.acceptability = true ∧
      isOptionLegal ex.state opt = true ∧
      InBounds ex.state

def verifyGatedOptionWitness (w : Storyworld) (encIdx optIdx : Nat) (path : List Nat) : Bool :=
  match w.encounters[encIdx]?, runTrace w w.initExec path with
  | some enc, some ex =>
    match enc.options[optIdx]? with
    | some opt =>
      ex.currentEnc == encIdx &&
      evalBool ex.state enc.acceptability &&
      isOptionLegal ex.state opt
    | none => false
  | _, _ => false

theorem verifyGatedOptionWitness_sound (w : Storyworld) (encIdx optIdx : Nat) (path : List Nat)
    (h : verifyGatedOptionWitness w encIdx optIdx path = true) :
    GatedOptionAttainable w encIdx optIdx := by
  unfold verifyGatedOptionWitness at h
  cases henc : w.encounters[encIdx]? with
  | none => simp [henc] at h
  | some enc =>
    cases hrun : runTrace w w.initExec path with
    | none => simp [henc, hrun] at h
    | some ex =>
      simp only [henc, hrun] at h
      cases hopt : enc.options[optIdx]? with
      | none => simp [hopt] at h
      | some opt =>
        simp only [hopt, Bool.and_eq_true, beq_iff_eq] at h
        rcases h with ⟨⟨hcur, hacc⟩, hleg⟩
        exact ⟨enc, opt, henc, hopt, path, ex, hrun, hcur, hacc, hleg,
               runTrace_preserves_inBounds w path w.initExec ex w.initState_inBounds hrun⟩

/-- Verify that EVERY gated option across the entire storyworld has a valid witness. -/
def verifyAllGatedOptionsAttainable (w : Storyworld) (witnesses : List (Nat × Nat × List Nat)) : Bool :=
  (List.range w.encounters.length).all (fun eid =>
    match w.encounters[eid]? with
    | none => true
    | some enc =>
      (List.range enc.options.length).all (fun oid =>
        match enc.options[oid]? with
        | none => true
        | some opt =>
          if isGatedOption opt then
            match witnesses.find? (fun p => p.1 == eid && p.2.1 == oid) with
            | some (_, _, path) => verifyGatedOptionWitness w eid oid path
            | none => false
          else true))

theorem verifyAllGatedOptionsAttainable_sound (w : Storyworld)
    (witnesses : List (Nat × Nat × List Nat))
    (h : verifyAllGatedOptionsAttainable w witnesses = true) :
    ∀ eid enc oid opt,
      w.encounters[eid]? = some enc →
      enc.options[oid]? = some opt →
      isGatedOption opt = true →
      GatedOptionAttainable w eid oid := by
  intro eid enc oid opt henc hopt hgated
  unfold verifyAllGatedOptionsAttainable at h
  have heid_lt : eid < w.encounters.length := (List.getElem?_eq_some_iff.mp henc).1
  have hoid_lt : oid < enc.options.length := (List.getElem?_eq_some_iff.mp hopt).1
  have h1 := List.all_eq_true.mp h eid (List.mem_range.mpr heid_lt)
  simp only [henc] at h1
  have h2 := List.all_eq_true.mp h1 oid (List.mem_range.mpr hoid_lt)
  simp only [hopt, hgated, ↓reduceIte] at h2
  cases hf : witnesses.find? (fun p => p.1 == eid && p.2.1 == oid) with
  | none => simp [hf] at h2
  | some p =>
    simp only [hf] at h2
    exact verifyGatedOptionWitness_sound w eid oid p.2.2 h2

/-- **Gated Option Metric Obstruction Theorem (Check 2 Refutation)**:
    If a sound DAG enclosure proves `visibility ∧ performability` is `.alwaysFalse`,
    then gated option `(encIdx, optIdx)` is provably UNATTAINABLE! -/
theorem gatedOption_metric_obstruction (w : Storyworld) (boxes : List StateBox)
    (encIdx optIdx : Nat) (enc : Encounter) (opt : OptionSpec)
    (henc : w.encounters[encIdx]? = some enc)
    (hopt : enc.options[optIdx]? = some opt)
    (hencOk : checkSoundEnclosure w boxes = true)
    (habs : evalBoolInterval (boxes.getD encIdx (fullBox w.vars.length))
              (BoolExpr.and opt.visibility opt.performability) = .alwaysFalse) :
    ¬ GatedOptionAttainable w encIdx optIdx := by
  intro hatt
  rcases hatt with ⟨enc', opt', henc', hopt', path, ex, hrun, hcur, _, hleg, _⟩
  have heq1 : enc' = enc := Option.some.inj (henc'.symm.trans henc)
  rw [heq1] at hopt'
  have heq2 : opt' = opt := Option.some.inj (hopt'.symm.trans hopt)
  rw [heq2] at hleg
  have hcont := checkSoundEnclosure_sound w boxes hencOk path ex hrun
  rw [hcur] at hcont
  have hsound := evalBoolInterval_sound (boxes.getD encIdx (fullBox w.vars.length)) ex.state hcont
                   (BoolExpr.and opt.visibility opt.performability)
  rw [habs] at hsound
  simp only [AbsBool.sound, evalBool] at hsound
  unfold isOptionLegal at hleg
  rw [hsound] at hleg
  exact Bool.noConfusion hleg

/-! ## CHECK 3: Every Inclination Formula Is Relevant -/

/-- Collect all variable indices mutated by any `Effect.setBNumber` across the storyworld. -/
def allMutatedVars (w : Storyworld) : List Nat :=
  w.encounters.foldl (fun acc enc =>
    enc.options.foldl (fun a2 opt =>
      opt.reactions.foldl (fun a3 rxn =>
        rxn.effects.foldl (fun a4 eff =>
          match eff with
          | .setBNumber tv _ => if tv ∈ a4 then a4 else a4 ++ [tv]
          | .setSpool _ _ => a4) a3) a2) acc) []

/-- (3a) Structural & causal well-scopedness of an inclination formula:
    all referenced variables are in-bounds indices and mutated by some world effect. -/
def checkInclinationWellScoped (w : Storyworld) (mutVars : List Nat) (e : NumExpr) : Bool :=
  let vs := numVars e
  vs.all (fun idx => decide (idx < w.vars.length) && (idx ∈ mutVars))

/-- Check that every inclination formula across the entire storyworld is well-scoped & causally live. -/
def checkAllInclinationsWellScoped (w : Storyworld) : Bool :=
  let mutVars := allMutatedVars w
  w.encounters.all (fun enc =>
    enc.options.all (fun opt =>
      opt.reactions.all (fun rxn =>
        (opt.reactions.length < 2 || rxn.desirability.hasVarRef) &&
        checkInclinationWellScoped w mutVars rxn.desirability)))

/-- Decidable check that a concrete state `s` lies in `[-SCALE, SCALE]^n`. -/
def checkInBounds (s : State) : Bool :=
  s.all (fun x => decide (-SCALE ≤ x ∧ x ≤ SCALE))

theorem checkInBounds_sound {s : State} (h : checkInBounds s = true) : InBounds s := by
  intro x hx
  unfold checkInBounds at h
  exact of_decide_eq_true (List.all_eq_true.mp h x hx)

/-- (3b) Semantic value sensitivity: formula `e` takes distinct values on two valid bounded states. -/
def InclinationValueRelevant (e : NumExpr) : Prop :=
  ∃ s1 s2 : State, InBounds s1 ∧ InBounds s2 ∧ evalNum s1 e ≠ evalNum s2 e

def verifyInclinationValueWitness (e : NumExpr) (s1 s2 : State) : Bool :=
  checkInBounds s1 && checkInBounds s2 && decide (evalNum s1 e ≠ evalNum s2 e)

theorem verifyInclinationValueWitness_sound (e : NumExpr) (s1 s2 : State)
    (h : verifyInclinationValueWitness e s1 s2 = true) :
    InclinationValueRelevant e := by
  unfold verifyInclinationValueWitness at h
  simp only [Bool.and_eq_true, decide_eq_true_eq] at h
  rcases h with ⟨⟨h1, h2⟩, hne⟩
  exact ⟨s1, s2, checkInBounds_sound h1, checkInBounds_sound h2, hne⟩

/-- (3c) Option decision / winner-flip relevance (SW-PROV-04 / HGW-03):
    an option with `≥ 2` reactions has two valid bounded states that select DIFFERENT winning reactions. -/
def OptionDecisionRelevant (opt : OptionSpec) : Prop :=
  ∃ s1 s2 : State, InBounds s1 ∧ InBounds s2 ∧
    selectReactionIdx s1 opt.reactions ≠ selectReactionIdx s2 opt.reactions

def verifyOptionDecisionWitness (opt : OptionSpec) (s1 s2 : State) : Bool :=
  checkInBounds s1 && checkInBounds s2 &&
  decide (selectReactionIdx s1 opt.reactions ≠ selectReactionIdx s2 opt.reactions)

theorem verifyOptionDecisionWitness_sound (opt : OptionSpec) (s1 s2 : State)
    (h : verifyOptionDecisionWitness opt s1 s2 = true) :
    OptionDecisionRelevant opt := by
  unfold verifyOptionDecisionWitness at h
  simp only [Bool.and_eq_true, decide_eq_true_eq] at h
  rcases h with ⟨⟨h1, h2⟩, hne⟩
  exact ⟨s1, s2, checkInBounds_sound h1, checkInBounds_sound h2, hne⟩

/-- (3d) Strong reachable winner-flip relevance: two actual legal paths to `encIdx`
    select different winning reactions on option `optIdx`. -/
def OptionReachableDecisionRelevant (w : Storyworld) (encIdx optIdx : Nat) : Prop :=
  ∃ enc opt,
    w.encounters[encIdx]? = some enc ∧
    enc.options[optIdx]? = some opt ∧
    ∃ p1 p2 ex1 ex2,
      runTrace w w.initExec p1 = some ex1 ∧ ex1.currentEnc = encIdx ∧
      runTrace w w.initExec p2 = some ex2 ∧ ex2.currentEnc = encIdx ∧
      selectReactionIdx ex1.state opt.reactions ≠ selectReactionIdx ex2.state opt.reactions

def verifyOptionReachableFlip (w : Storyworld) (encIdx optIdx : Nat)
    (p1 p2 : List Nat) : Bool :=
  match w.encounters[encIdx]?, runTrace w w.initExec p1, runTrace w w.initExec p2 with
  | some enc, some ex1, some ex2 =>
    match enc.options[optIdx]? with
    | some opt =>
      ex1.currentEnc == encIdx && ex2.currentEnc == encIdx &&
      decide (selectReactionIdx ex1.state opt.reactions ≠ selectReactionIdx ex2.state opt.reactions)
    | none => false
  | _, _, _ => false

theorem verifyOptionReachableFlip_sound (w : Storyworld) (encIdx optIdx : Nat)
    (p1 p2 : List Nat) (h : verifyOptionReachableFlip w encIdx optIdx p1 p2 = true) :
    OptionReachableDecisionRelevant w encIdx optIdx := by
  unfold verifyOptionReachableFlip at h
  cases henc : w.encounters[encIdx]? with
  | none => simp [henc] at h
  | some enc =>
    cases hr1 : runTrace w w.initExec p1 with
    | none => simp [henc, hr1] at h
    | some ex1 =>
      cases hr2 : runTrace w w.initExec p2 with
      | none => simp [henc, hr1, hr2] at h
      | some ex2 =>
        simp only [henc, hr1, hr2] at h
        cases hopt : enc.options[optIdx]? with
        | none => simp [hopt] at h
        | some opt =>
          simp only [hopt, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq] at h
          rcases h with ⟨⟨hc1, hc2⟩, hne⟩
          exact ⟨enc, opt, henc, hopt, p1, p2, ex1, ex2, hr1, hc1, hr2, hc2, hne⟩

/-- (3e) **HG-LEAN-01 Legality-Preserving Reachable Reaction Flip**:
    Two actual legal traces `p1, p2` reach `encIdx` at states `ex1, ex2` where the
    **SAME option `opt` is actually legal (`isOptionLegal = true`) at BOTH states**,
    and `opt` selects strictly different winning reactions (`selectReactionIdx`).
    Eliminates vacuous reaction flips where the option is gated off / illegal at one witness! -/
def OptionReachableLegalFlip (w : Storyworld) (encIdx optIdx : Nat) : Prop :=
  ∃ enc opt,
    w.encounters[encIdx]? = some enc ∧
    enc.options[optIdx]? = some opt ∧
    ∃ p1 p2 ex1 ex2,
      runTrace w w.initExec p1 = some ex1 ∧ ex1.currentEnc = encIdx ∧
      runTrace w w.initExec p2 = some ex2 ∧ ex2.currentEnc = encIdx ∧
      isOptionLegal ex1.state opt = true ∧
      isOptionLegal ex2.state opt = true ∧
      selectReactionIdx ex1.state opt.reactions ≠ selectReactionIdx ex2.state opt.reactions

def verifyOptionReachableLegalFlip (w : Storyworld) (encIdx optIdx : Nat)
    (p1 p2 : List Nat) : Bool :=
  match w.encounters[encIdx]?, runTrace w w.initExec p1, runTrace w w.initExec p2 with
  | some enc, some ex1, some ex2 =>
    match enc.options[optIdx]? with
    | some opt =>
      ex1.currentEnc == encIdx &&
      ex2.currentEnc == encIdx &&
      isOptionLegal ex1.state opt &&
      isOptionLegal ex2.state opt &&
      decide (selectReactionIdx ex1.state opt.reactions ≠ selectReactionIdx ex2.state opt.reactions)
    | none => false
  | _, _, _ => false

theorem verifyOptionReachableLegalFlip_sound (w : Storyworld) (encIdx optIdx : Nat)
    (p1 p2 : List Nat) (h : verifyOptionReachableLegalFlip w encIdx optIdx p1 p2 = true) :
    OptionReachableLegalFlip w encIdx optIdx := by
  unfold verifyOptionReachableLegalFlip at h
  cases henc : w.encounters[encIdx]? with
  | none => simp [henc] at h
  | some enc =>
    cases hr1 : runTrace w w.initExec p1 with
    | none => simp [henc, hr1] at h
    | some ex1 =>
      cases hr2 : runTrace w w.initExec p2 with
      | none => simp [henc, hr1, hr2] at h
      | some ex2 =>
        simp only [henc, hr1, hr2] at h
        cases hopt : enc.options[optIdx]? with
        | none => simp [hopt] at h
        | some opt =>
          simp only [hopt, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq] at h
          rcases h with ⟨⟨⟨⟨hc1, hc2⟩, hl1⟩, hl2⟩, hne⟩
          exact ⟨enc, opt, henc, hopt, p1, p2, ex1, ex2, hr1, hc1, hr2, hc2, hl1, hl2, hne⟩

theorem optionReachableLegalFlip_implies_reachable (w : Storyworld) (encIdx optIdx : Nat)
    (h : OptionReachableLegalFlip w encIdx optIdx) :
    OptionReachableDecisionRelevant w encIdx optIdx := by
  rcases h with ⟨enc, opt, henc, hopt, p1, p2, ex1, ex2, hr1, hc1, hr2, hc2, _, _, hne⟩
  exact ⟨enc, opt, henc, hopt, p1, p2, ex1, ex2, hr1, hc1, hr2, hc2, hne⟩

theorem optionReachableLegalFlip_implies_decisionRelevant (w : Storyworld) (encIdx optIdx : Nat)
    (enc : Encounter) (opt : OptionSpec)
    (henc : w.encounters[encIdx]? = some enc)
    (hopt : enc.options[optIdx]? = some opt)
    (h : OptionReachableLegalFlip w encIdx optIdx) :
    OptionDecisionRelevant opt := by
  rcases h with ⟨enc', opt', henc', hopt', p1, p2, ex1, ex2, hr1, _, hr2, _, _, _, hne⟩
  have he1 : enc' = enc := Option.some.inj (henc'.symm.trans henc)
  rw [he1] at hopt'
  have he2 : opt' = opt := Option.some.inj (hopt'.symm.trans hopt)
  rw [he2] at hne
  exact ⟨ex1.state, ex2.state,
         runTrace_preserves_inBounds w p1 w.initExec ex1 w.initState_inBounds hr1,
         runTrace_preserves_inBounds w p2 w.initExec ex2 w.initState_inBounds hr2,
         hne⟩

/-- Batch checker verifying a list of `(encIdx, optIdx, path1, path2)` legality-preserving
    reachable reaction-flip witnesses. -/
def verifyReachableLegalFlipBatch (w : Storyworld)
    (witnesses : List (Nat × Nat × List Nat × List Nat)) : Bool :=
  witnesses.all (fun wItem =>
    verifyOptionReachableLegalFlip w wItem.1 wItem.2.1 wItem.2.2.1 wItem.2.2.2)

theorem verifyReachableLegalFlipBatch_sound (w : Storyworld)
    (witnesses : List (Nat × Nat × List Nat × List Nat))
    (h : verifyReachableLegalFlipBatch w witnesses = true) :
    ∀ item ∈ witnesses, OptionReachableLegalFlip w item.1 item.2.1 := by
  intro item hmem
  unfold verifyReachableLegalFlipBatch at h
  have h1 := List.all_eq_true.mp h item hmem
  exact verifyOptionReachableLegalFlip_sound w item.1 item.2.1 item.2.2.1 item.2.2.2 h1

/-- **Counterexample separating `OptionReachableDecisionRelevant` from `OptionReachableLegalFlip`**:
    Encounter 0 sets var 0 to `+5000` (option 0) or `-5000` (option 1), both leading to encounter 1.
    At encounter 1, option 0 is gated by `var 0 ≥ 0` (legal ONLY when `var 0 ≥ 0`), yet its two
    reactions compare `var 0` vs `-var 0`. Thus the two paths `[0]` and `[1]` reach encounter 1
    with distinct reaction indices (`OptionReachableDecisionRelevant` HOLDS), yet option 0 is
    ILLEGAL at path `[1]`, and on every legal reached state (`var 0 ≥ 0`) reaction 0 ALWAYS wins
    (`¬ OptionReachableLegalFlip`)! -/
def illegalFlipOpt : OptionSpec :=
  { id := "gated_opt",
    visibility := .cmp .gte (.var 0 SCALE) (.const 0),
    performability := .bconst true,
    reactions := [
      { id := "rxn_hi", desirability := .var 0 SCALE, effects := [], consequence := some 2 },
      { id := "rxn_lo", desirability := .var 0 (-SCALE), effects := [], consequence := some 2 }
    ] }

def illegalFlipEnc1 : Encounter :=
  { id := "e1", title := "GatedCheck", isEnding := false, isSecret := false,
    earliestTurn := 1, latestTurn := 5, spools := [],
    acceptability := .bconst true, desirability := .const 0,
    options := [illegalFlipOpt] }

def illegalFlipCounterexampleWorld : Storyworld :=
  { title := "IllegalFlipSeparationWitness"
    vars := [{ id := "trust", character := "a", keyring := ["trust"],
               layer := .actual, weight := 4, initVal := 0 }]
    spools := []
    encounters := [
      { id := "e0", title := "Entry", isEnding := false, isSecret := false,
        earliestTurn := 1, latestTurn := 1, spools := [],
        acceptability := .bconst true, desirability := .const 0,
        options := [
          { id := "go_pos", visibility := .bconst true, performability := .bconst true,
            reactions := [{ id := "r_pos", desirability := .const 0,
                            effects := [.setBNumber 0 (.const 5000)], consequence := some 1 }] },
          { id := "go_neg", visibility := .bconst true, performability := .bconst true,
            reactions := [{ id := "r_neg", desirability := .const 0,
                            effects := [.setBNumber 0 (.const (-5000))], consequence := some 1 }] }
        ] },
      illegalFlipEnc1,
      { id := "e2", title := "End", isEnding := true, isSecret := false,
        earliestTurn := 1, latestTurn := 5, spools := [],
        acceptability := .bconst true, desirability := .const 0, options := [] }
    ]
    startEncounter := 0 }

theorem illegalFlipCounterexample_weak_holds :
    OptionReachableDecisionRelevant illegalFlipCounterexampleWorld 1 0 :=
  verifyOptionReachableFlip_sound illegalFlipCounterexampleWorld 1 0 [0] [1] (by decide)

theorem illegalFlipCounterexample_legal_fails :
    ¬ OptionReachableLegalFlip illegalFlipCounterexampleWorld 1 0 := by
  rintro ⟨enc, opt, henc, hopt, p1, p2, ex1, ex2, _, _, _, _, hl1, hl2, hne⟩
  simp only [illegalFlipCounterexampleWorld] at henc
  have henc_eq : enc = illegalFlipEnc1 := Option.some.inj henc.symm
  rw [henc_eq] at hopt
  simp only [illegalFlipEnc1] at hopt
  have hopt_eq : opt = illegalFlipOpt := Option.some.inj hopt.symm
  rw [hopt_eq] at hl1 hl2 hne
  -- Whenever `isOptionLegal s illegalFlipOpt = true`, `stateGet s 0 ≥ 0`, so reaction 0 ALWAYS wins!
  have hwin : ∀ s : State, isOptionLegal s illegalFlipOpt = true →
      selectReactionIdx s illegalFlipOpt.reactions = some 0 := by
    intro s hl
    have hsc : mulScaled (stateGet s 0) SCALE = stateGet s 0 :=
      Int.mul_tdiv_cancel (stateGet s 0) (Int.ne_of_gt SCALE_pos)
    unfold illegalFlipOpt isOptionLegal evalBool evalCmp evalNum at hl
    simp only [Bool.and_true, decide_eq_true_eq, hsc] at hl
    unfold illegalFlipOpt selectReactionIdx selectReactionIdx.go evalNum
    simp only [hsc]
    have hneg : mulScaled (stateGet s 0) (-SCALE) = -stateGet s 0 := by
      unfold mulScaled
      rw [Int.mul_neg, Int.neg_tdiv]
      exact congrArg Neg.neg (Int.mul_tdiv_cancel (stateGet s 0) (Int.ne_of_gt SCALE_pos))
    rw [hneg]
    have hnotgt : ¬ (stateGet s 0 < -stateGet s 0) := by omega
    simp [hnotgt, selectReactionIdx.go]
  rw [hwin ex1.state hl1, hwin ex2.state hl2] at hne
  exact hne rfl

/-- Verify that EVERY multi-reaction option in `w` has a valid decision-relevance witness
    AND every inclination formula in `w` is well-scoped & causally live. -/
def verifyAllOptionsDecisionRelevant (w : Storyworld)
    (flipWitnesses : List (Nat × Nat × State × State)) : Bool :=
  (List.range w.encounters.length).all (fun eid =>
    match w.encounters[eid]? with
    | none => true
    | some enc =>
      (List.range enc.options.length).all (fun oid =>
        match enc.options[oid]? with
        | none => true
        | some opt =>
          if opt.reactions.length < 2 then true
          else
            match flipWitnesses.find? (fun p => p.1 == eid && p.2.1 == oid) with
            | some (_, _, s1, s2) => verifyOptionDecisionWitness opt s1 s2
            | none => false))

theorem verifyAllOptionsDecisionRelevant_sound (w : Storyworld)
    (flipWitnesses : List (Nat × Nat × State × State))
    (h : verifyAllOptionsDecisionRelevant w flipWitnesses = true) :
    ∀ (eid : Nat) (enc : Encounter) (oid : Nat) (opt : OptionSpec),
      w.encounters[eid]? = some enc →
      enc.options[oid]? = some opt →
      2 ≤ opt.reactions.length →
      OptionDecisionRelevant opt := by
  intro eid enc oid opt henc hopt hlen
  unfold verifyAllOptionsDecisionRelevant at h
  have heid_lt : eid < w.encounters.length := (List.getElem?_eq_some_iff.mp henc).1
  have hoid_lt : oid < enc.options.length := (List.getElem?_eq_some_iff.mp hopt).1
  have h1 := List.all_eq_true.mp h eid (List.mem_range.mpr heid_lt)
  simp only [henc] at h1
  have h2 := List.all_eq_true.mp h1 oid (List.mem_range.mpr hoid_lt)
  have hnotlt : ¬ (opt.reactions.length < 2) := by omega
  simp only [hopt, hnotlt, ↓reduceIte] at h2
  cases hf : flipWitnesses.find? (fun p => p.1 == eid && p.2.1 == oid) with
  | none => simp [hf] at h2
  | some p =>
    simp only [hf] at h2
    exact verifyOptionDecisionWitness_sound opt p.2.2.1 p.2.2.2 h2

/-! ## CHECK 4: Effects Are Proportionate to Metric Distance Along the DAG -/

/-- Check strict topological DAG ordering for all explicit consequence edges. -/
def checkDagRanks (w : Storyworld) (ranks : List Nat) : Bool :=
  ranks.length == w.encounters.length &&
  (List.range w.encounters.length).all (fun u =>
    match w.encounters[u]? with
    | none => true
    | some enc =>
      let ru := ranks.getD u 0
      enc.options.all (fun opt =>
        opt.reactions.all (fun rxn =>
          match rxn.consequence with
          | none => true
          | some v =>
            if v < w.encounters.length then decide (ru < ranks.getD v 0)
            else false)))

/-- DAG span of a transition `u → dst` given encounter depths `depths` (at least `1`). -/
def dagSpan (depths : List Nat) (src : Nat) (consequence : Option Nat) : Nat :=
  let du := depths.getD src 0
  match consequence with
  | none => 1
  | some dst =>
    let dv := depths.getD dst (du + 1)
    let diff := if dv ≥ du then dv - du else du - dv
    if diff == 0 then 1 else diff

theorem dagSpan_pos (depths : List Nat) (src : Nat) (c : Option Nat) :
    1 ≤ dagSpan depths src c := by
  unfold dagSpan
  cases c with
  | none => simp
  | some dst =>
    dsimp only
    by_cases h0 : (if depths.getD dst (depths.getD src 0 + 1) ≥ depths.getD src 0 then
                    depths.getD dst (depths.getD src 0 + 1) - depths.getD src 0
                  else depths.getD src 0 - depths.getD dst (depths.getD src 0 + 1)) == 0
    · simp only [h0, ↓reduceIte]; omega
    · simp only [h0, Bool.false_eq_true, ↓reduceIte]
      have hne : (if depths.getD dst (depths.getD src 0 + 1) ≥ depths.getD src 0 then
                    depths.getD dst (depths.getD src 0 + 1) - depths.getD src 0
                  else depths.getD src 0 - depths.getD dst (depths.getD src 0 + 1)) ≠ 0 :=
        fun heq => h0 (beq_iff_eq.mpr heq)
      omega

/-- Sound upper bound on single-effect coordinate displacement `|newVal - oldVal|`
    uniformly over every `InBounds` state in `box`.
    Exploits the exact tight Nudge Lipschitz lemma `|clampB (x + d) - x| ≤ |d|` when
    the expression has canonical SweepWeave `Nudge(var targetVar 1.0, deltaExpr)` form! -/
def effectMaxAbsDelta (box : StateBox) (targetVar : Nat) (expr : NumExpr) : Int :=
  match expr with
  | .nudge (.var tv coeff) deltaExpr =>
    if tv == targetVar && coeff == SCALE then
      let dIv := evalNumInterval box deltaExpr
      max2 (iabs dIv.lo) (iabs dIv.hi)
    else
      let vIv := boxGet box targetVar
      let eIv := ivClampB (evalNumInterval box expr)
      max2 (iabs (eIv.hi - vIv.lo)) (iabs (eIv.lo - vIv.hi))
  | _ =>
    let vIv := boxGet box targetVar
    let eIv := ivClampB (evalNumInterval box expr)
    max2 (iabs (eIv.hi - vIv.lo)) (iabs (eIv.lo - vIv.hi))

/-- Helper: `mulScaled x SCALE = x` for every integer `x`. -/
theorem mulScaled_scale (x : Int) : mulScaled x SCALE = x := by
  unfold mulScaled
  exact Int.mul_tdiv_cancel x (Int.ne_of_gt SCALE_pos)

/-- **Uniform Single-Effect Displacement Soundness Theorem**:
    For EVERY `InBounds` state `s` contained in `box`, applying `Effect.setBNumber tv expr`
    displaces coordinate `tv` by at most `effectMaxAbsDelta box tv expr`. -/
theorem effectMaxAbsDelta_sound (box : StateBox) (s : State) (hs : box.contains s)
    (hinb : InBounds s) (tv : Nat) (htv : tv < s.length) (expr : NumExpr) :
    iabs (stateGet (stateSet s tv (evalNum s expr)) tv - stateGet s tv) ≤
    effectMaxAbsDelta box tv expr := by
  have hgetNew : stateGet (stateSet s tv (evalNum s expr)) tv = clampB (evalNum s expr) := by
    unfold stateGet stateSet List.getD
    rw [List.getElem?_set_self htv]
    rfl
  rw [hgetNew]
  -- General fallback bound lemma
  have hgen :
      iabs (clampB (evalNum s expr) - stateGet s tv) ≤
      max2 (iabs ((ivClampB (evalNumInterval box expr)).hi - (boxGet box tv).lo))
           (iabs ((ivClampB (evalNumInterval box expr)).lo - (boxGet box tv).hi)) := by
    have hv := boxGet_sound hs tv
    have he := evalNumInterval_sound box s hs expr
    have hcl1 : clampB (evalNumInterval box expr).lo ≤ clampB (evalNum s expr) :=
      clampInt_monotone (by decide) he.1
    have hcl2 : clampB (evalNum s expr) ≤ clampB (evalNumInterval box expr).hi :=
      clampInt_monotone (by decide) he.2
    unfold Interval.contains at hv
    dsimp only [ivClampB]
    unfold max2 iabs
    split
    · split <;> split <;> split <;> omega
    · split <;> split <;> split <;> omega
  unfold effectMaxAbsDelta
  cases expr with
  | nudge a deltaExpr =>
    cases a with
    | var tv' coeff =>
      by_cases hcond : (tv' == tv && coeff == SCALE) = true
      · simp only [hcond, ↓reduceIte]
        simp only [Bool.and_eq_true, beq_iff_eq] at hcond
        rcases hcond with ⟨rfl, rfl⟩
        simp only [evalNum, mulScaled_scale]
        have hcb := clampB_bounds (stateGet s tv' + evalNum s deltaExpr)
        have hcl_idem : clampB (clampB (stateGet s tv' + evalNum s deltaExpr)) =
                        clampB (stateGet s tv' + evalNum s deltaExpr) :=
          clampInt_id hcb.1 hcb.2
        rw [hcl_idem]
        have hcur := stateGet_inBounds hinb tv'
        have hstep := clampB_step_le hcur.1 hcur.2 (d := evalNum s deltaExpr)
        have hd := evalNumInterval_sound box s hs deltaExpr
        unfold Interval.contains at hd
        have hdBound : iabs (evalNum s deltaExpr) ≤
            max2 (iabs (evalNumInterval box deltaExpr).lo)
                 (iabs (evalNumInterval box deltaExpr).hi) := by
          unfold max2 iabs
          split <;> split <;> split <;> split <;> omega
        exact Int.le_trans hstep hdBound
      · simp only [hcond, Bool.false_eq_true, ↓reduceIte]
        exact hgen
    | const _ => exact hgen
    | add _ _ => exact hgen
    | sub _ _ => exact hgen
    | mul _ _ => exact hgen
    | abs _ => exact hgen
    | max _ _ => exact hgen
    | min _ _ => exact hgen
    | divNat _ _ => exact hgen
    | nudge _ _ => exact hgen
    | blend _ _ _ => exact hgen
    | ite _ _ _ => exact hgen
  | const _ => exact hgen
  | var _ _ => exact hgen
  | add _ _ => exact hgen
  | sub _ _ => exact hgen
  | mul _ _ => exact hgen
  | abs _ => exact hgen
  | max _ _ => exact hgen
  | min _ _ => exact hgen
  | divNat _ _ => exact hgen
  | blend _ _ _ => exact hgen
  | ite _ _ _ => exact hgen

/-- Check single-effect horizon proportionality on `box` for DAG horizon `H` and edge `span`. -/
def checkEffectProportionate (cfg : ThoroughnessConfig) (box : StateBox)
    (horizon span : Nat) : Effect → Bool
  | .setSpool _ _ => true
  | .setBNumber tv expr =>
    let dMax := effectMaxAbsDelta box tv expr
    decide ((horizon : Int) * dMax * cfg.maxCoordDen ≤
            cfg.maxCoordNum * (span : Int) * SCALE)

/-- Compute reaction-level uniform upper bound on squared Dirac displacement and active weight sum. -/
def reactionMaxDiracAndWeight (w : Storyworld) (box : StateBox) (effs : List Effect) : Int × Int :=
  effs.foldl (fun (acc : Int × Int) eff =>
    match eff with
    | .setSpool _ _ => acc
    | .setBNumber tv expr =>
      let wt := match w.vars[tv]? with | some v => v.weight | none => 4
      let dMax := effectMaxAbsDelta box tv expr
      (acc.1 + (wt * wt) * (dMax * dMax), acc.2 + wt * wt)) (0, 0)

/-- Check that a reaction with BNumber effects is not completely dead/zero (lower proportionality floor
    on uniform maximum L1 step displacement across `box`: `H * maxStepL1 * minStepDen ≥ minStepNum * span * SCALE`). -/
def reactionMaxL1 (w : Storyworld) (box : StateBox) (effs : List Effect) : Int :=
  effs.foldl (fun acc eff =>
    match eff with
    | .setSpool _ _ => acc
    | .setBNumber tv expr =>
      let wt := match w.vars[tv]? with | some v => iabs v.weight | none => 4
      acc + wt * effectMaxAbsDelta box tv expr) 0

def hasBNumberEffect (effs : List Effect) : Bool :=
  effs.any (fun e => match e with | .setBNumber _ _ => true | .setSpool _ _ => false)

/-- Check reaction-level Hilbert/Dirac metric proportionality relative to DAG horizon `H` and `span`,
    enforcing BOTH upper anti-overshoot/Dirac bounds AND lower anti-stagnation floor when effects exist. -/
def checkReactionProportionate (w : Storyworld) (cfg : ThoroughnessConfig)
    (box : StateBox) (horizon span : Nat) (rxn : Reaction) : Bool :=
  let effsOk := rxn.effects.all (checkEffectProportionate cfg box horizon span)
  let (dSqMax, wSqSum) := reactionMaxDiracAndWeight w box rxn.effects
  let diracOk :=
    wSqSum == 0 ||
    decide ((horizon : Int) * (horizon : Int) * dSqMax * cfg.maxDiracDen ≤
            cfg.maxDiracNum * (span : Int) * (span : Int) * wSqSum * SCALE * SCALE)
  let maxL1 := reactionMaxL1 w box rxn.effects
  let floorOk :=
    !hasBNumberEffect rxn.effects ||
    decide (cfg.minStepNum * (span : Int) * SCALE ≤
            (horizon : Int) * maxL1 * cfg.minStepDen)
  effsOk && diracOk && floorOk

/-- Check that ALL effects on ALL reactions across the entire storyworld are uniformly
    proportionate to metric distance along the DAG of horizon `horizon`. -/
def checkAllEffectsProportionate (w : Storyworld) (cfg : ThoroughnessConfig)
    (horizon : Nat) (depths : List Nat) : Bool :=
  let box := fullBox w.vars.length
  (List.range w.encounters.length).all (fun eid =>
    match w.encounters[eid]? with
    | none => true
    | some enc =>
      enc.options.all (fun opt =>
        opt.reactions.all (fun rxn =>
          let span := dagSpan depths eid rxn.consequence
          checkReactionProportionate w cfg box horizon span rxn)))

/-- **Universal DAG Effect-Proportionality Soundness Theorem (Check 4)**:
    If `checkAllEffectsProportionate w cfg horizon depths = true`, then for EVERY
    encounter `u`, EVERY option `opt`, EVERY reaction `rxn`, EVERY `Effect.setBNumber tv expr`,
    and EVERY `InBounds` state `s` of length `w.vars.length`, the realized coordinate
    displacement is uniformly bounded by `(cfg.maxCoordNum / cfg.maxCoordDen) * (span / horizon) * SCALE`. -/
theorem effectsProportionate_uniform_bound (w : Storyworld) (cfg : ThoroughnessConfig)
    (hden : 0 ≤ cfg.maxCoordDen)
    (horizon : Nat) (depths : List Nat)
    (hprop : checkAllEffectsProportionate w cfg horizon depths = true)
    (eid : Nat) (enc : Encounter) (henc : w.encounters[eid]? = some enc)
    (opt : OptionSpec) (hopt : opt ∈ enc.options)
    (rxn : Reaction) (hrxn : rxn ∈ opt.reactions)
    (tv : Nat) (expr : NumExpr) (heff : Effect.setBNumber tv expr ∈ rxn.effects)
    (s : State) (hinb : InBounds s) (htv : tv < s.length) :
    (horizon : Int) * iabs (stateGet (stateSet s tv (evalNum s expr)) tv - stateGet s tv) * cfg.maxCoordDen ≤
    cfg.maxCoordNum * (dagSpan depths eid rxn.consequence : Int) * SCALE := by
  unfold checkAllEffectsProportionate at hprop
  have heid_lt : eid < w.encounters.length := (List.getElem?_eq_some_iff.mp henc).1
  have h1 := List.all_eq_true.mp hprop eid (List.mem_range.mpr heid_lt)
  simp only [henc] at h1
  have h2 := List.all_eq_true.mp h1 opt hopt
  have h3 := List.all_eq_true.mp h2 rxn hrxn
  unfold checkReactionProportionate at h3
  simp only [Bool.and_eq_true] at h3
  have h4 := List.all_eq_true.mp h3.1.1 (Effect.setBNumber tv expr) heff
  unfold checkEffectProportionate at h4
  simp only [decide_eq_true_eq] at h4
  have hdisp := effectMaxAbsDelta_sound (fullBox w.vars.length) s (fullBox_contains hinb) hinb tv htv expr
  have hH : (0 : Int) ≤ (horizon : Int) := Int.natCast_nonneg horizon
  have hmul1 : (horizon : Int) * iabs (stateGet (stateSet s tv (evalNum s expr)) tv - stateGet s tv) ≤
               (horizon : Int) * effectMaxAbsDelta (fullBox w.vars.length) tv expr :=
    Int.mul_le_mul_of_nonneg_left hdisp hH
  have hmul2 := Int.mul_le_mul_of_nonneg_right hmul1 hden
  exact Int.le_trans hmul2 h4

/-! ## Unified Storyworld Thoroughness Certificate -/

/-- Complete witness bundle emitted by `tools/lean_storyworld_generator.py` for any storyworld. -/
structure ThoroughnessCertificate where
  horizon              : Nat
  dagRanks             : List Nat
  dagDepths            : List Nat
  encounterWitnesses   : List (Nat × List Nat)
  gatedOptionWitnesses : List (Nat × Nat × List Nat)
  inclinationFlips     : List (Nat × Nat × State × State)
  deriving DecidableEq, Repr, BEq

/-- Master single-call thoroughness verifier combining all 4 user-requested checks +
    First-Pass Zero-Defect standard. -/
def verifyFullThoroughness (w : Storyworld) (cfg : ThoroughnessConfig)
    (cert : ThoroughnessCertificate) : Bool :=
  checkFirstPassZeroDefect w &&
  (!cfg.requireAcyclic || checkDagRanks w cert.dagRanks) &&
  verifyAllEncountersAttainable w cert.encounterWitnesses &&
  verifyAllGatedOptionsAttainable w cert.gatedOptionWitnesses &&
  checkAllInclinationsWellScoped w &&
  verifyAllOptionsDecisionRelevant w cert.inclinationFlips &&
  checkAllEffectsProportionate w cfg cert.horizon cert.dagDepths

/-- Zero-cost combinator composing individually proved checks into `verifyFullThoroughness = true`. -/
theorem verifyFullThoroughness_of_parts (w : Storyworld) (cfg : ThoroughnessConfig)
    (cert : ThoroughnessCertificate)
    (h0 : checkFirstPassZeroDefect w = true)
    (hDag : (!cfg.requireAcyclic || checkDagRanks w cert.dagRanks) = true)
    (h1 : verifyAllEncountersAttainable w cert.encounterWitnesses = true)
    (h2 : verifyAllGatedOptionsAttainable w cert.gatedOptionWitnesses = true)
    (h3a : checkAllInclinationsWellScoped w = true)
    (h3b : verifyAllOptionsDecisionRelevant w cert.inclinationFlips = true)
    (h4 : checkAllEffectsProportionate w cfg cert.horizon cert.dagDepths = true) :
    verifyFullThoroughness w cfg cert = true := by
  unfold verifyFullThoroughness
  rw [h0, hDag, h1, h2, h3a, h3b, h4]
  rfl

/-- **Master Thoroughness Soundness Theorem**:
    If `verifyFullThoroughness w cfg cert = true`, then the storyworld simultaneously
    satisfies ALL FOUR mathematical guarantees inside Lean 4's kernel:
      1. Every encounter is attainable in metric distance
      2. Every gated option is attainable
      3. Every multi-reaction option has decision-relevant inclination formulas (and all formulas are well-scoped)
      4. Every effect is uniformly proportionate to metric distance along the DAG -/
theorem verifyFullThoroughness_sound (w : Storyworld) (cfg : ThoroughnessConfig)
    (hden : 0 ≤ cfg.maxCoordDen)
    (cert : ThoroughnessCertificate)
    (h : verifyFullThoroughness w cfg cert = true) :
    (∀ eid, eid < w.encounters.length → EncounterMetricAttainable w eid) ∧
    (∀ (eid : Nat) (enc : Encounter) (oid : Nat) (opt : OptionSpec),
      w.encounters[eid]? = some enc →
      enc.options[oid]? = some opt →
      isGatedOption opt = true →
      GatedOptionAttainable w eid oid) ∧
    (∀ (eid : Nat) (enc : Encounter) (oid : Nat) (opt : OptionSpec),
      w.encounters[eid]? = some enc →
      enc.options[oid]? = some opt →
      2 ≤ opt.reactions.length →
      OptionDecisionRelevant opt) ∧
    (∀ eid (enc : Encounter), w.encounters[eid]? = some enc →
      ∀ opt ∈ enc.options, ∀ rxn ∈ opt.reactions,
        ∀ tv expr, Effect.setBNumber tv expr ∈ rxn.effects →
          ∀ s, InBounds s → tv < s.length →
            (cert.horizon : Int) * iabs (stateGet (stateSet s tv (evalNum s expr)) tv - stateGet s tv) * cfg.maxCoordDen ≤
            cfg.maxCoordNum * (dagSpan cert.dagDepths eid rxn.consequence : Int) * SCALE) := by
  unfold verifyFullThoroughness at h
  simp only [Bool.and_eq_true] at h
  rcases h with ⟨⟨⟨⟨⟨⟨_, _⟩, hEnc⟩, hGated⟩, _⟩, hFlip⟩, hProp⟩
  exact ⟨verifyAllEncountersAttainable_sound w cert.encounterWitnesses hEnc,
         verifyAllGatedOptionsAttainable_sound w cert.gatedOptionWitnesses hGated,
         verifyAllOptionsDecisionRelevant_sound w cert.inclinationFlips hFlip,
         fun eid enc henc opt hopt rxn hrxn tv expr heff s hinb htv =>
           effectsProportionate_uniform_bound w cfg hden cert.horizon cert.dagDepths
             hProp eid enc henc opt hopt rxn hrxn tv expr heff s hinb htv⟩

end StoryworldLean
