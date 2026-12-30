/-
  StoryworldLean/EpistemicAuth.lean

  HG-LEAN-01 Part 1: Principal Authorization, Private Observation Histories,
  Information-Set-Consistent Policies, and Hidden-State Noninterference.

  Formalizes:
    1. Mandatory principal authorization on multiplayer SweepWeave storyworlds
       (`AuthStoryworld`, `stepAuthorized`), matching TS-HG-03 `hypergame_bridge.py`
       and `sweepweave_engine.mjs` (`MISSING_AGENT_ID`, `UNAUTHORIZED_AGENT`,
       `ILLEGAL_OPTION`), with kernel-verified state-preservation proofs on rejection.
    2. Private observation packets (`ObsPacket`), recipient-filtered views
       (`authorizedPackets`), multi-turn observation histories (`ObsHistory`),
       and information-set-consistent deterministic & randomized policies.
    3. Universal hidden-state noninterference theorems:
       - `hidden_state_noninterference`
       - `randomized_policy_noninterference`
       - `packet_unauthorized_noninterference`
       - `authorized_filtration_noninterference`
       - `multi_turn_history_noninterference`
-/

import StoryworldLean.ExactRat
import StoryworldLean.SweepWeave

namespace StoryworldLean

/-! ## 1. Mandatory Principal Authorization on Multiplayer Storyworlds -/

/-- Canonical numeric principal identifier (maps 1-to-1 to character/agent IDs). -/
abbrev Principal := Nat

/-- Multiplayer SweepWeave storyworld equipped with explicit principal ownership per encounter. -/
structure AuthStoryworld where
  world          : Storyworld
  multiplayer    : Nat
  encounterOwner : List (Option Principal)
  deriving DecidableEq, Repr, BEq

/-- Exact rejection codes matching TS-HG-03 `hypergame_bridge.py` / `sweepweave_engine.mjs`. -/
inductive AuthStepError where
  | missingPrincipal       -- `MISSING_AGENT_ID`
  | unauthorizedPrincipal  -- `UNAUTHORIZED_AGENT`
  | illegalOption          -- `ILLEGAL_OPTION`
  | invalidEncounter
  | invalidOption
  | invalidReaction
  | noNextEncounter
  deriving DecidableEq, Repr, BEq

/-- Outcome of an authorized step: either transitions to `next` or fails closed preserving `preserved`. -/
inductive AuthStepResult where
  | ok  (next : ExecState)
  | err (code : AuthStepError) (preserved : ExecState)
  deriving DecidableEq, Repr, BEq

/-- Lookup the declared owning principal of encounter `eid`. -/
def AuthStoryworld.ownerOf (aw : AuthStoryworld) (eid : Nat) : Option Principal :=
  match aw.encounterOwner[eid]? with
  | some p => p
  | none   => none

/-- Execute one SweepWeave step with mandatory principal authorization when `multiplayer > 1`. -/
def stepAuthorized (aw : AuthStoryworld) (ex : ExecState)
    (caller : Option Principal) (optIdx : Nat) : AuthStepResult :=
  if aw.multiplayer > 1 then
    match caller with
    | none => .err .missingPrincipal ex
    | some p =>
      match aw.ownerOf ex.currentEnc with
      | some owner =>
        if p != owner then .err .unauthorizedPrincipal ex
        else
          match aw.world.encounters[ex.currentEnc]? with
          | none => .err .invalidEncounter ex
          | some enc =>
            match enc.options[optIdx]? with
            | none => .err .invalidOption ex
            | some opt =>
              if !isOptionLegal ex.state opt then .err .illegalOption ex
              else
                match stepExec aw.world ex optIdx with
                | some ex' => .ok ex'
                | none     => .err .noNextEncounter ex
      | none =>
        match aw.world.encounters[ex.currentEnc]? with
        | none => .err .invalidEncounter ex
        | some enc =>
          match enc.options[optIdx]? with
          | none => .err .invalidOption ex
          | some opt =>
            if !isOptionLegal ex.state opt then .err .illegalOption ex
            else
              match stepExec aw.world ex optIdx with
              | some ex' => .ok ex'
              | none     => .err .noNextEncounter ex
  else
    match aw.world.encounters[ex.currentEnc]? with
    | none => .err .invalidEncounter ex
    | some enc =>
      match enc.options[optIdx]? with
      | none => .err .invalidOption ex
      | some opt =>
        if !isOptionLegal ex.state opt then .err .illegalOption ex
        else
          match stepExec aw.world ex optIdx with
          | some ex' => .ok ex'
          | none     => .err .noNextEncounter ex

/-- Omitting `caller` in any multiplayer (`> 1`) storyworld is strictly rejected with
    `MISSING_AGENT_ID` and leaves the execution state identically unchanged. -/
theorem stepAuthorized_missing_principal_rejected (aw : AuthStoryworld)
    (hmp : aw.multiplayer > 1) (ex : ExecState) (optIdx : Nat) :
    stepAuthorized aw ex none optIdx = .err .missingPrincipal ex := by
  unfold stepAuthorized
  simp [hmp]

/-- Presenting a wrong `caller ≠ owner` in a multiplayer storyworld is strictly rejected
    with `UNAUTHORIZED_AGENT` and leaves the execution state identically unchanged. -/
theorem stepAuthorized_wrong_principal_rejected (aw : AuthStoryworld)
    (hmp : aw.multiplayer > 1) (ex : ExecState) (p owner : Principal) (optIdx : Nat)
    (hown : aw.ownerOf ex.currentEnc = some owner) (hne : p ≠ owner) :
    stepAuthorized aw ex (some p) optIdx = .err .unauthorizedPrincipal ex := by
  unfold stepAuthorized
  have hneB : (p != owner) = true := bne_iff_ne.mpr hne
  simp [hmp, hown, hneB]

/-- Presenting an illegal option is strictly rejected with `ILLEGAL_OPTION` even by the
    rightful owning principal, leaving the execution state identically unchanged. -/
theorem stepAuthorized_illegal_option_rejected (aw : AuthStoryworld)
    (hmp : aw.multiplayer > 1) (ex : ExecState) (owner : Principal) (optIdx : Nat)
    (enc : Encounter) (opt : OptionSpec)
    (hown : aw.ownerOf ex.currentEnc = some owner)
    (henc : aw.world.encounters[ex.currentEnc]? = some enc)
    (hopt : enc.options[optIdx]? = some opt)
    (hilleg : isOptionLegal ex.state opt = false) :
    stepAuthorized aw ex (some owner) optIdx = .err .illegalOption ex := by
  unfold stepAuthorized
  simp [hmp, hown, henc, hopt, hilleg]

/-- Fail-closed invariant: EVERY rejected `stepAuthorized` preserves the exact `ExecState`. -/
theorem stepAuthorized_err_preserves_state (aw : AuthStoryworld) (ex ex' : ExecState)
    (caller : Option Principal) (optIdx : Nat) (code : AuthStepError)
    (herr : stepAuthorized aw ex caller optIdx = .err code ex') :
    ex' = ex := by
  unfold stepAuthorized at herr
  split at herr
  · cases caller with
    | none =>
      simp only [AuthStepResult.err.injEq] at herr
      exact herr.2.symm
    | some p =>
      cases hown : aw.ownerOf ex.currentEnc with
      | some owner =>
        simp only [hown] at herr
        split at herr
        · simp only [AuthStepResult.err.injEq] at herr; exact herr.2.symm
        · cases henc : aw.world.encounters[ex.currentEnc]? with
          | none => simp only [henc, AuthStepResult.err.injEq] at herr; exact herr.2.symm
          | some enc =>
            simp only [henc] at herr
            cases hopt : enc.options[optIdx]? with
            | none => simp only [hopt, AuthStepResult.err.injEq] at herr; exact herr.2.symm
            | some opt =>
              simp only [hopt] at herr
              split at herr
              · simp only [AuthStepResult.err.injEq] at herr; exact herr.2.symm
              · cases hst : stepExec aw.world ex optIdx with
                | some _ => simp [hst] at herr
                | none => simp only [hst, AuthStepResult.err.injEq] at herr; exact herr.2.symm
      | none =>
        simp only [hown] at herr
        cases henc : aw.world.encounters[ex.currentEnc]? with
        | none => simp only [henc, AuthStepResult.err.injEq] at herr; exact herr.2.symm
        | some enc =>
          simp only [henc] at herr
          cases hopt : enc.options[optIdx]? with
          | none => simp only [hopt, AuthStepResult.err.injEq] at herr; exact herr.2.symm
          | some opt =>
            simp only [hopt] at herr
            split at herr
            · simp only [AuthStepResult.err.injEq] at herr; exact herr.2.symm
            · cases hst : stepExec aw.world ex optIdx with
              | some _ => simp [hst] at herr
              | none => simp only [hst, AuthStepResult.err.injEq] at herr; exact herr.2.symm
  · cases henc : aw.world.encounters[ex.currentEnc]? with
    | none => simp only [henc, AuthStepResult.err.injEq] at herr; exact herr.2.symm
    | some enc =>
      simp only [henc] at herr
      cases hopt : enc.options[optIdx]? with
      | none => simp only [hopt, AuthStepResult.err.injEq] at herr; exact herr.2.symm
      | some opt =>
        simp only [hopt] at herr
        split at herr
        · simp only [AuthStepResult.err.injEq] at herr; exact herr.2.symm
        · cases hst : stepExec aw.world ex optIdx with
          | some _ => simp [hst] at herr
          | none => simp only [hst, AuthStepResult.err.injEq] at herr; exact herr.2.symm

/-- Every successful `stepAuthorized` executes the underlying SweepWeave `stepExec` semantics. -/
theorem stepAuthorized_ok_eq_stepExec (aw : AuthStoryworld) (ex ex' : ExecState)
    (caller : Option Principal) (optIdx : Nat)
    (hok : stepAuthorized aw ex caller optIdx = .ok ex') :
    stepExec aw.world ex optIdx = some ex' := by
  unfold stepAuthorized at hok
  split at hok
  · cases caller with
    | none => simp at hok
    | some p =>
      cases hown : aw.ownerOf ex.currentEnc with
      | some owner =>
        simp only [hown] at hok
        split at hok
        · simp at hok
        · cases henc : aw.world.encounters[ex.currentEnc]? with
          | none => simp [henc] at hok
          | some enc =>
            simp only [henc] at hok
            cases hopt : enc.options[optIdx]? with
            | none => simp [hopt] at hok
            | some opt =>
              simp only [hopt] at hok
              split at hok
              · simp at hok
              · cases hst : stepExec aw.world ex optIdx with
                | none => simp [hst] at hok
                | some nxt =>
                  simp only [hst, AuthStepResult.ok.injEq] at hok
                  rw [hok]
      | none =>
        simp only [hown] at hok
        cases henc : aw.world.encounters[ex.currentEnc]? with
        | none => simp [henc] at hok
        | some enc =>
          simp only [henc] at hok
          cases hopt : enc.options[optIdx]? with
          | none => simp [hopt] at hok
          | some opt =>
            simp only [hopt] at hok
            split at hok
            · simp at hok
            · cases hst : stepExec aw.world ex optIdx with
              | none => simp [hst] at hok
              | some nxt =>
                simp only [hst, AuthStepResult.ok.injEq] at hok
                rw [hok]
  · cases henc : aw.world.encounters[ex.currentEnc]? with
    | none => simp [henc] at hok
    | some enc =>
      simp only [henc] at hok
      cases hopt : enc.options[optIdx]? with
      | none => simp [hopt] at hok
      | some opt =>
        simp only [hopt] at hok
        split at hok
        · simp at hok
        · cases hst : stepExec aw.world ex optIdx with
          | none => simp [hst] at hok
          | some nxt =>
            simp only [hst, AuthStepResult.ok.injEq] at hok
            rw [hok]

/-- Every successful `stepAuthorized` preserves the `InBounds` SweepWeave state invariant. -/
theorem stepAuthorized_ok_preserves_inBounds (aw : AuthStoryworld) (ex ex' : ExecState)
    (caller : Option Principal) (optIdx : Nat)
    (hinb : InBounds ex.state)
    (hok : stepAuthorized aw ex caller optIdx = .ok ex') :
    InBounds ex'.state :=
  stepExec_preserves_inBounds aw.world ex ex' optIdx hinb
    (stepAuthorized_ok_eq_stepExec aw ex ex' caller optIdx hok)

/-- Execute a finite authorized trace of `(Option Principal, optIdx)` commands. -/
def runAuthorizedTrace (aw : AuthStoryworld) (ex : ExecState) :
    List (Option Principal × Nat) → Option ExecState
  | [] => some ex
  | (caller, optIdx) :: rest =>
    match stepAuthorized aw ex caller optIdx with
    | .ok ex' => runAuthorizedTrace aw ex' rest
    | .err _ _ => none

theorem runAuthorizedTrace_sound_runTrace (aw : AuthStoryworld) (ex ex' : ExecState)
    (trace : List (Option Principal × Nat))
    (h : runAuthorizedTrace aw ex trace = some ex') :
    runTrace aw.world ex (trace.map Prod.snd) = some ex' := by
  induction trace generalizing ex with
  | nil =>
    simp only [runAuthorizedTrace, Option.some.injEq] at h
    simp [runTrace, h]
  | cons hd tl ih =>
    rcases hd with ⟨caller, optIdx⟩
    simp only [runAuthorizedTrace] at h
    cases hst : stepAuthorized aw ex caller optIdx with
    | err _ _ => simp [hst] at h
    | ok ex1 =>
      simp only [hst] at h
      have hse := stepAuthorized_ok_eq_stepExec aw ex ex1 caller optIdx hst
      simp only [List.map_cons, runTrace, Bind.bind, Option.bind, hse]
      exact ih ex1 h

/-! ## 2. Private Observation Packets, Histories & Information-Set Policies -/

/-- Exact rational evidence/observation packet with explicit recipient authorization list,
    provenance `sourceRoot`, and optional slot retraction `retractsSlot`. -/
structure ObsPacket where
  packetId     : Nat
  sourceRoot   : Nat
  slotId       : Nat
  targetMask   : Nat
  reliability  : Q
  observedBit  : Bool
  recipients   : List Principal
  retractsSlot : Option Nat := none
  deriving Repr

/-- Recipient-filtered observation view for principal `agent` (matches TS-HG-03
    `MultiAgentEpistemicState.agent_filtration` and `get_authorized_observation`). -/
def authorizedPackets (agent : Principal) (pkts : List ObsPacket) : List ObsPacket :=
  pkts.filter (fun p => agent ∈ p.recipients)

/-- Finite chronological observation history seen by a single principal. -/
abbrev ObsHistory (Obs : Type) := List Obs

/-- Deterministic information-set-consistent policy: depends ONLY on the principal's
    authorized observation history, never on hidden latent state or other agents' private packets. -/
structure InfoSetPolicy (Obs Act : Type) where
  choose : ObsHistory Obs → Act

/-- Randomized information-set-consistent policy returning an exact rational action distribution. -/
structure RandInfoSetPolicy (Obs Act : Type) where
  chooseDist : ObsHistory Obs → List (Act × Q)

/-- Evaluate a deterministic information-set policy on a world via an authorized observation map. -/
def evalPolicyOnWorld {World Obs Act : Type}
    (authObs : World → ObsHistory Obs)
    (π : InfoSetPolicy Obs Act)
    (w : World) : Act :=
  π.choose (authObs w)

/-- Evaluate a randomized information-set policy on a world via an authorized observation map. -/
def evalRandPolicyOnWorld {World Obs Act : Type}
    (authObs : World → ObsHistory Obs)
    (π : RandInfoSetPolicy Obs Act)
    (w : World) : List (Act × Q) :=
  π.chooseDist (authObs w)

/-! ## 3. Hidden-State Noninterference Theorems -/

/-- **Hidden-State Noninterference (Deterministic Policies)**:
    If two worlds `w1` and `w2` yield identical authorized observation histories for an agent,
    then EVERY information-set-consistent policy chooses the exact same action in both worlds,
    regardless of arbitrary differences in hidden latent state or unauthorized secrets. -/
theorem hidden_state_noninterference {World Obs Act : Type}
    (authObs : World → ObsHistory Obs)
    (π : InfoSetPolicy Obs Act)
    {w1 w2 : World}
    (hobs : authObs w1 = authObs w2) :
    evalPolicyOnWorld authObs π w1 = evalPolicyOnWorld authObs π w2 := by
  unfold evalPolicyOnWorld
  rw [hobs]

/-- **Hidden-State Noninterference (Randomized Policies)**:
    Identical authorized observation histories force identical action distributions
    for EVERY randomized information-set-consistent policy. -/
theorem randomized_policy_noninterference {World Obs Act : Type}
    (authObs : World → ObsHistory Obs)
    (π : RandInfoSetPolicy Obs Act)
    {w1 w2 : World}
    (hobs : authObs w1 = authObs w2) :
    evalRandPolicyOnWorld authObs π w1 = evalRandPolicyOnWorld authObs π w2 := by
  unfold evalRandPolicyOnWorld
  rw [hobs]

/-- **Unauthorized Packet Isolation Lemma**:
    Inserting a private packet `secret` whose recipient list excludes `agent` leaves
    `authorizedPackets agent` identically unchanged. -/
theorem authorizedPackets_cons_unauthorized (agent : Principal)
    (secret : ObsPacket) (pkts : List ObsPacket)
    (hunauth : ¬ (agent ∈ secret.recipients)) :
    authorizedPackets agent (secret :: pkts) = authorizedPackets agent pkts := by
  unfold authorizedPackets
  simp [hunauth]

/-- **Unauthorized Packet Stream Noninterference**:
    Appending any arbitrary list of unauthorized packets `secrets` (none of which authorize `agent`)
    anywhere before or after `pkts` leaves `authorizedPackets agent` identically unchanged. -/
theorem authorizedPackets_append_unauthorized (agent : Principal)
    (pkts secrets : List ObsPacket)
    (hunauth : ∀ s ∈ secrets, ¬ (agent ∈ s.recipients)) :
    authorizedPackets agent (pkts ++ secrets) = authorizedPackets agent pkts := by
  unfold authorizedPackets
  rw [List.filter_append]
  have hemp : secrets.filter (fun p => decide (agent ∈ p.recipients)) = [] := by
    induction secrets with
    | nil => rfl
    | cons hd tl ih =>
      have hhd : ¬ (agent ∈ hd.recipients) := hunauth hd (List.mem_cons_self ..)
      have htl : tl.filter (fun p => decide (agent ∈ p.recipients)) = [] :=
        ih (fun s hs => hunauth s (List.mem_cons_of_mem _ hs))
      simp [hhd, htl]
  simp [hemp]

/-- **Authorized Filtration Noninterference**:
    Any belief-update / filtration operator `F` computed from `authorizedPackets agent pkts`
    is provably invariant to arbitrary injections of unauthorized packets (e.g., private
    `(j, k)` side-channel packets invisible to `i`). -/
theorem authorized_filtration_noninterference {α : Type}
    (agent : Principal) (F : List ObsPacket → α)
    (pkts secrets : List ObsPacket)
    (hunauth : ∀ s ∈ secrets, ¬ (agent ∈ s.recipients)) :
    F (authorizedPackets agent (pkts ++ secrets)) = F (authorizedPackets agent pkts) := by
  rw [authorizedPackets_append_unauthorized agent pkts secrets hunauth]

/-- Multi-turn interactive rollout of a single information-set policy `π` against an
    environment transition `(stepWorld, emitObs)` starting from hidden world `w` and history `hist`. -/
def rolloutInfoSet {World Obs Act : Type}
    (stepWorld : World → Act → World)
    (emitObs   : World → Obs)
    (π         : InfoSetPolicy Obs Act) :
    Nat → World → ObsHistory Obs → List Act
  | 0, _, _ => []
  | n + 1, w, hist =>
    let hist' := hist ++ [emitObs w]
    let a := π.choose hist'
    a :: rolloutInfoSet stepWorld emitObs π n (stepWorld w a) hist'

/-- **Multi-Turn Hidden-State Noninterference**:
    If two hidden worlds `w1, w2` produce identical authorized observations along every
    closed-loop step of `π` for `n` turns (formally, `ObsIndistinguishable stepWorld emitObs π n w1 w2 hist`),
    then `π` executes the exact same `n`-turn action sequence in both worlds. -/
def ObsIndistinguishable {World Obs Act : Type}
    (stepWorld : World → Act → World)
    (emitObs   : World → Obs)
    (π         : InfoSetPolicy Obs Act) :
    Nat → World → World → ObsHistory Obs → Prop
  | 0, _, _, _ => True
  | n + 1, w1, w2, hist =>
    emitObs w1 = emitObs w2 ∧
    let hist' := hist ++ [emitObs w1]
    let a := π.choose hist'
    ObsIndistinguishable stepWorld emitObs π n (stepWorld w1 a) (stepWorld w2 a) hist'

theorem multi_turn_history_noninterference {World Obs Act : Type}
    (stepWorld : World → Act → World)
    (emitObs   : World → Obs)
    (π         : InfoSetPolicy Obs Act) :
    ∀ (n : Nat) (w1 w2 : World) (hist : ObsHistory Obs),
      ObsIndistinguishable stepWorld emitObs π n w1 w2 hist →
      rolloutInfoSet stepWorld emitObs π n w1 hist =
      rolloutInfoSet stepWorld emitObs π n w2 hist
  | 0, _, _, _, _ => rfl
  | n + 1, w1, w2, hist, ⟨heq, hrest⟩ => by
    simp only [rolloutInfoSet, heq]
    have ih := multi_turn_history_noninterference stepWorld emitObs π n
      (stepWorld w1 (π.choose (hist ++ [emitObs w2])))
      (stepWorld w2 (π.choose (hist ++ [emitObs w2])))
      (hist ++ [emitObs w2])
    rw [heq] at hrest
    rw [ih hrest]

end StoryworldLean
