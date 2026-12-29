/-
  StoryworldLean/Standards.lean

  Formal Lean 4 encoding of GPTStoryworld's canonical skills, quality floors,
  first-pass zero-defect invariants, HGW-03 reaction math contracts, and
  EvalMath statistical power theorems.

  Sources codified:
    - `gemini-skills/storyworld-building/SKILL.md` (First-Pass Zero-Defect Invariants)
    - `codex-skills/storyworld-building/references/PRODUCTION_QUALITY.md`
    - `codex-skills/storyworld-building/scripts/polish_metrics.py`
    - `codex-skills/hyperworld-builder/references/HGW03_REACTION_MATH.md`
    - `MoralityLabAI/EvalMath` (FSI-01, EVAL-REV-01, 95/95 nonparametric sham floor)
-/

import StoryworldLean.ExactRat
import StoryworldLean.HilbertMetric
import StoryworldLean.SweepWeave

namespace StoryworldLean

/-! ## 1. First-Pass Zero-Defect Standard (`gemini-storyworld-building`) -/

/-- Check that every spool encounter index resolves inside `w.encounters`. -/
def checkSpoolsValid (w : Storyworld) : Bool :=
  !w.spools.isEmpty &&
  w.spools.any (·.startsActive) &&
  w.spools.all (fun sp => !sp.encounters.isEmpty && sp.encounters.all (fun eid => eid < w.encounters.length))

/-- Check that every reaction consequence index (when explicit) resolves inside `w.encounters`. -/
def checkConsequencesValid (w : Storyworld) : Bool :=
  w.encounters.all (fun enc =>
    enc.options.all (fun opt =>
      opt.reactions.all (fun rxn =>
        match rxn.consequence with
        | none => true
        | some dst => dst < w.encounters.length)))

/-- Anti-Softlock Invariant: every non-ending encounter has at least one unconditionally
    visible & performable baseline option (`visibility = true ∧ performability = true`). -/
def checkAntiSoftlock (w : Storyworld) : Bool :=
  w.encounters.all (fun enc =>
    enc.isEnding || enc.options.isEmpty ||
    enc.options.any (fun opt => !isGatedOption opt))

/-- Universal Fallback Ending Invariant: at least one terminal ending is unconditionally acceptable. -/
def checkFallbackEnding (w : Storyworld) : Bool :=
  w.encounters.any (fun enc =>
    (enc.isEnding || enc.options.isEmpty) && enc.acceptability.isTriviallyTrue)

/-- Positive Hilbert/Dirac Axis Weights Invariant: all declared state variables have weight > 0. -/
def checkPositiveWeights (w : Storyworld) : Bool :=
  w.vars.all (fun v => decide (0 < v.weight))

/-- Complete First-Pass Zero-Defect Gate. -/
def checkFirstPassZeroDefect (w : Storyworld) : Bool :=
  !w.encounters.isEmpty &&
  w.startEncounter < w.encounters.length &&
  checkSpoolsValid w &&
  checkConsequencesValid w &&
  checkAntiSoftlock w &&
  checkFallbackEnding w &&
  checkPositiveWeights w

/-- Propositional First-Pass Standard: non-softlocking guarantees every non-ending encounter
    has at least one legal option in EVERY reachable state. -/
theorem antiSoftlock_guarantees_legal_option (w : Storyworld) (h : checkAntiSoftlock w = true)
    (enc : Encounter) (henc : enc ∈ w.encounters)
    (hnonend : enc.isEnding = false) (hopts : enc.options.isEmpty = false) (s : State) :
    ∃ opt ∈ enc.options, isOptionLegal s opt = true := by
  unfold checkAntiSoftlock at h
  have h1 := List.all_eq_true.mp h enc henc
  simp only [hnonend, hopts, Bool.false_or, List.any_eq_true] at h1
  rcases h1 with ⟨opt, hopt, hungated⟩
  refine ⟨opt, hopt, ?_⟩
  unfold isGatedOption at hungated
  simp only [Bool.not_eq_true', Bool.not_eq_false', Bool.and_eq_true] at hungated
  rcases hungated with ⟨hv, hp⟩
  cases hvis : opt.visibility with
  | bconst b =>
    cases b
    · simp [hvis, BoolExpr.isTriviallyTrue] at hv
    · cases hperf : opt.performability with
      | bconst bp =>
        cases bp
        · simp [hperf, BoolExpr.isTriviallyTrue] at hp
        · simp [isOptionLegal, hvis, hperf, evalBool]
      | cmp _ _ _ => simp [hperf, BoolExpr.isTriviallyTrue] at hp
      | and _ _ => simp [hperf, BoolExpr.isTriviallyTrue] at hp
      | or _ _ => simp [hperf, BoolExpr.isTriviallyTrue] at hp
      | not _ => simp [hperf, BoolExpr.isTriviallyTrue] at hp
  | cmp _ _ _ => simp [hvis, BoolExpr.isTriviallyTrue] at hv
  | and _ _ => simp [hvis, BoolExpr.isTriviallyTrue] at hv
  | or _ _ => simp [hvis, BoolExpr.isTriviallyTrue] at hv
  | not _ => simp [hvis, BoolExpr.isTriviallyTrue] at hv

/-! ## 2. Production Quality Floor Standard (`polish_metrics.py` & `PRODUCTION_QUALITY.md`) -/

/-- Exact rational threshold specifications (numerator/denominator to avoid floats). -/
structure ProductionFloorConfig where
  minOptionsPerEncNum    : Nat := 32  -- 3.2 options / non-ending encounter
  minOptionsPerEncDen    : Nat := 10
  minReactionsPerOptNum  : Nat := 25  -- 2.5 reactions / option
  minReactionsPerOptDen  : Nat := 10
  minEffectsPerRxnNum    : Nat := 45  -- 4.5 effects / reaction
  minEffectsPerRxnDen    : Nat := 10
  minHardOptsPerNonEnd   : Nat := 2   -- hard floor: >= 2 options on non-ending encounters
  minHardRxnsPerOpt      : Nat := 2   -- hard floor: >= 2 reactions per option
  minEncWords            : Nat := 50
  maxEncWords            : Nat := 300
  minRxnWords            : Nat := 20
  maxRxnWords            : Nat := 150
  requireP1Var           : Bool := true
  requireP2Var           : Bool := true
  deriving DecidableEq, Repr, BEq

def ProductionFloorConfig.canonical : ProductionFloorConfig := {}

/-- Structural density counts extracted from any `Storyworld`. -/
structure DensityMetrics where
  encounters         : Nat
  nonEndingEncs      : Nat
  endingEncs         : Nat
  secretEncs         : Nat
  totalOptions       : Nat
  gatedOptions       : Nat
  totalReactions     : Nat
  totalEffects       : Nat
  p1VarCount         : Nat
  p2VarCount         : Nat
  deriving DecidableEq, Repr, BEq

def computeDensityMetrics (w : Storyworld) : DensityMetrics :=
  let nonEnds := w.encounters.filter (fun e => !e.isEnding && !e.options.isEmpty)
  let ends := w.encounters.filter (fun e => e.isEnding || e.options.isEmpty)
  let secrets := w.encounters.filter (·.isSecret)
  let opts := w.encounters.foldl (fun acc e => acc + e.options.length) 0
  let gated := w.encounters.foldl (fun acc e =>
    acc + (e.options.filter isGatedOption).length) 0
  let rxns := w.encounters.foldl (fun acc e =>
    acc + e.options.foldl (fun a2 o => a2 + o.reactions.length) 0) 0
  let effs := w.encounters.foldl (fun acc e =>
    acc + e.options.foldl (fun a2 o =>
      a2 + o.reactions.foldl (fun a3 r => a3 + r.effects.length) 0) 0) 0
  let p1 := (w.vars.filter (fun v => v.layer == .p1)).length
  let p2 := (w.vars.filter (fun v => v.layer == .p2)).length
  { encounters := w.encounters.length
    nonEndingEncs := nonEnds.length
    endingEncs := ends.length
    secretEncs := secrets.length
    totalOptions := opts
    gatedOptions := gated
    totalReactions := rxns
    totalEffects := effs
    p1VarCount := p1
    p2VarCount := p2 }

def checkProductionDensity (cfg : ProductionFloorConfig) (w : Storyworld) : Bool :=
  let m := computeDensityMetrics w
  let optOk := m.nonEndingEncs == 0 ||
    m.totalOptions * cfg.minOptionsPerEncDen ≥ cfg.minOptionsPerEncNum * m.nonEndingEncs
  let rxnOk := m.totalOptions == 0 ||
    m.totalReactions * cfg.minReactionsPerOptDen ≥ cfg.minReactionsPerOptNum * m.totalOptions
  let effOk := m.totalReactions == 0 ||
    m.totalEffects * cfg.minEffectsPerRxnDen ≥ cfg.minEffectsPerRxnNum * m.totalReactions
  let p1Ok := !cfg.requireP1Var || m.p1VarCount ≥ 1
  let p2Ok := !cfg.requireP2Var || m.p2VarCount ≥ 1
  optOk && rxnOk && effOk && p1Ok && p2Ok

/-! ## 3. Thoroughness & Effect-Proportionality Standards Configuration -/

/--
  Configuration for DAG-normalized effect proportionality and thoroughness auditing.
  All ratios are exact rationals `num / den` against the bounded domain `[-SCALE, SCALE]`
  and DAG horizon `H ≥ 1`.

  For any reaction transition spanning `span = max(1, |depth(v) - depth(u)|)` along a
  DAG of horizon `H`:
    - Per-coordinate effect upper bound (anti-clipping/overshoot):
        `H * |Δ_k| * maxCoordDen ≤ maxCoordNum * span * SCALE`
      Default `maxCoord = 6 / 1` (e.g., for `H = 120`, `|Δ_k| ≤ 0.05`, matching
      `STORYWORLD_BALANCING.md`'s calibrated `0.045`; for `H = 6`, `|Δ_k| ≤ 1.0`).
    - Nonzero reaction floor (anti-stagnation for non-empty effect lists):
        `H * L1_step * minStepDen ≥ minStepNum * span * SCALE`
      Default `minStep = 1 / 20` (at least `0.05 / H` weighted L1 displacement when
      a reaction carries effects).
    - Reaction Dirac-energy upper bound (weighted Hilbert norm squared vs horizon):
        `H^2 * d_D^2(r) * maxDiracDen ≤ maxDiracNum * span^2 * activeWeightSqSum * SCALE^2`
      Default `maxDirac = 36 / 1` (consistent with `maxCoord = 6` per active coordinate).
-/
structure ThoroughnessConfig where
  maxCoordNum    : Int := 6
  maxCoordDen    : Int := 1
  minStepNum     : Int := 1
  minStepDen     : Int := 20
  maxDiracNum    : Int := 36
  maxDiracDen    : Int := 1
  requireAcyclic : Bool := true
  requireEveryReactionWinnable : Bool := false
  deriving DecidableEq, Repr, BEq

def ThoroughnessConfig.canonical : ThoroughnessConfig := {}

/-! ## 4. EvalMath Power & Proper-Score Theorems (Kernel-Verified) -/

/--
  **EvalMath 95/95 Nonparametric Sham Tolerance Sample-Size Theorem**:
  `(0.95)^N ≤ 0.05 ↔ 19^N * 20 ≤ 20^N`.
  Kernel-verified exact threshold: `N = 58` FAILS and `N = 59` SUCCEEDS,
  so `N = 59` is the exact minimum number of independent world roots.
-/
theorem evalmath_95_95_threshold_58_fails : ¬ (19 ^ 58 * 20 ≤ 20 ^ 58) := by decide

theorem evalmath_95_95_threshold_59_succeeds : 19 ^ 59 * 20 ≤ 20 ^ 59 := by decide

/-- Monotonicity: once `N ≥ 59`, `(19/20)^N ≤ 1/20` holds for every `N`. -/
theorem evalmath_95_95_all_ge_59 : ∀ k : Nat, 19 ^ (59 + k) * 20 ≤ 20 ^ (59 + k)
  | 0 => evalmath_95_95_threshold_59_succeeds
  | k + 1 => by
    have ih := evalmath_95_95_all_ge_59 k
    have h1 : 19 ^ (59 + (k + 1)) * 20 = (19 ^ (59 + k) * 20) * 19 := by
      have heq : 59 + (k + 1) = (59 + k) + 1 := by omega
      rw [heq, Nat.pow_succ]
      rw [Nat.mul_right_comm]
    have h2 : 20 ^ (59 + (k + 1)) = 20 ^ (59 + k) * 20 := by
      have heq : 59 + (k + 1) = (59 + k) + 1 := by omega
      rw [heq, Nat.pow_succ]
    rw [h1, h2]
    exact Nat.le_trans (Nat.mul_le_mul_right 19 ih) (Nat.mul_le_mul_left _ (by decide))

/--
  **EVAL-REV-01 Exact Proper-Score (Brier) Orthogonal Decomposition Theorem**
  in the weighted Hilbert space `Vec d`:
  If action `a`, filtration posterior `π_G`, full posterior `π_H`, and outcome `Z`
  satisfy the martingale orthogonality conditions:
    `⟨a - π_G, π_G - Z⟩_W = 0` and `⟨π_G - π_H, π_H - Z⟩_W = 0`,
  then excess squared-error (Brier) decomposes exactly as:
    `‖a - Z‖_W^2 - ‖π_H - Z‖_W^2 = ‖a - π_G‖_W^2 + ‖π_G - π_H‖_W^2`.
-/
theorem evalrev01_brier_orthogonal_decomposition {d : Nat} (w a piG piH Z : Vec d)
    (h1 : innerW w (vsub a piG) (vsub piG Z) = 0)
    (h2 : innerW w (vsub piG piH) (vsub piH Z) = 0) :
    diracSq w a Z - diracSq w piH Z =
    diracSq w a piG + diracSq w piG piH := by
  have hs1 : vsub a Z = vadd (vsub a piG) (vsub piG Z) := by
    funext i; dsimp only [vsub, vadd]; omega
  have hs2 : vsub piG Z = vadd (vsub piG piH) (vsub piH Z) := by
    funext i; dsimp only [vsub, vadd]; omega
  have hp1 : diracSq w a Z = diracSq w a piG + diracSq w piG Z := by
    unfold diracSq
    rw [hs1]
    exact pythagorean_theorem w (vsub a piG) (vsub piG Z) h1
  have hp2 : diracSq w piG Z = diracSq w piG piH + diracSq w piH Z := by
    unfold diracSq
    rw [hs2]
    exact pythagorean_theorem w (vsub piG piH) (vsub piH Z) h2
  omega

/-- **EvalMath Discrete Sign-Test Root Floor**:
    With `m` simultaneous comparisons and `R` independent roots, Bonferroni-adjusted
    exact sign-test resolution `m / 2^R ≤ αNum / αDen` holds iff `m * αDen ≤ αNum * 2^R`. -/
def signTestResolved (m R alphaNum alphaDen : Nat) : Prop :=
  m * alphaDen ≤ alphaNum * (2 ^ R)

theorem signTest_5_rungs_64_roots : signTestResolved 5 64 5 100 := by
  unfold signTestResolved
  decide

end StoryworldLean
