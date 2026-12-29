/-
  StoryworldLean/SweepWeave.lean

  Formal SweepWeave 0.1.9 syntax, operational semantics, bounded-number
  invariants, HGW-03 inclination bounds, and sound interval abstract
  interpretation in Lean 4.

  Covers all SweepWeave script operators observed across the GPTStoryworld corpus:
    const, var (1/2/3-element keyring with coefficient), add, sub, mul, abs,
    max, min, divConst (Arithmetic Mean), nudge, blend, ite, bconst,
    cmp (GTE/LTE/GT/LT/EQ/NEQ), and, or, not;
  plus both explicit `consequence_id` and spool-based `wild` routing.
-/

import StoryworldLean.ExactRat
import StoryworldLean.HilbertMetric

namespace StoryworldLean

/-! ## Epistemic Layers & State Representation -/

/-- Three-layer epistemic separation (Actual traits, first-order pValues, second-order p2Values). -/
inductive EpistemicLayer where
  | actual   -- depth 0 (keyring length 1): default Dirac weight 4 (= 1.00 * 4)
  | p1       -- depth 1 (keyring length 2): default Dirac weight 3 (= 0.75 * 4)
  | p2       -- depth 2 (keyring length 3): default Dirac weight 2 (= 0.50 * 4)
  deriving DecidableEq, Repr, BEq

def EpistemicLayer.defaultWeight : EpistemicLayer → Int
  | .actual => 4
  | .p1     => 3
  | .p2     => 2

theorem EpistemicLayer.defaultWeight_pos (l : EpistemicLayer) : 0 < l.defaultWeight := by
  cases l <;> decide

/-- Metadata for a single state coordinate `(character, keyring)` in the storyworld vector space. -/
structure VarSpec where
  id        : String
  character : String
  keyring   : List String
  layer     : EpistemicLayer := .actual
  weight    : Int := 4
  initVal   : Int := 0
  deriving DecidableEq, Repr, BEq

/-- State vector: list of exact scaled bounded integers (`[-SCALE, SCALE]`). -/
abbrev State := List Int

/-- Lookup variable `idx` in state `s` (defaults to `0` if out of range). -/
def stateGet (s : State) (idx : Nat) : Int :=
  s.getD idx 0

/-- Update variable `idx` in state `s` with a clamped BNumber value. -/
def stateSet (s : State) (idx : Nat) (v : Int) : State :=
  s.set idx (clampB v)

/-- Boundedness invariant: every coordinate lies in `[-SCALE, SCALE]`. -/
def InBounds (s : State) : Prop :=
  ∀ x ∈ s, -SCALE ≤ x ∧ x ≤ SCALE

theorem stateGet_inBounds {s : State} (hs : InBounds s) (idx : Nat) :
    -SCALE ≤ stateGet s idx ∧ stateGet s idx ≤ SCALE := by
  unfold stateGet List.getD
  cases hget : s[idx]? with
  | none =>
    simp only [Option.getD_none]
    decide
  | some v =>
    simp only [Option.getD_some]
    exact hs v (List.mem_of_getElem? hget)

theorem stateSet_inBounds {s : State} (hs : InBounds s) (idx : Nat) (v : Int) :
    InBounds (stateSet s idx v) := by
  unfold stateSet InBounds
  intro x hx
  rcases List.mem_or_eq_of_mem_set hx with hmem | heq
  · exact hs x hmem
  · rw [heq]; exact clampB_bounds v

theorem stateSet_length (s : State) (idx : Nat) (v : Int) :
    (stateSet s idx v).length = s.length :=
  List.length_set

/-- Convert a `State` to a fixed-dimension Hilbert vector `Vec d`. -/
def stateToVec (d : Nat) (s : State) : Vec d :=
  fun i => stateGet s i.val

/-- Convert variable weights `List VarSpec` to a weight vector `Vec d`. -/
def varsWeightsVec (d : Nat) (vars : List VarSpec) : Vec d :=
  fun i =>
    match vars[i.val]? with
    | some v => v.weight
    | none => 4

/-- Weighted L1 distance directly on `State` lists given axis weights. -/
def stateL1Dist (weights : List Int) (s1 s2 : State) : Int :=
  let rec go : List Int → State → State → Int
    | [], _, _ => 0
    | w :: ws, a :: as, b :: bs => iabs w * iabs (a - b) + go ws as bs
    | w :: ws, a :: as, [] => iabs w * iabs a + go ws as []
    | w :: ws, [], b :: bs => iabs w * iabs b + go ws [] bs
    | _ :: ws, [], [] => go ws [] []
  go weights s1 s2

/-- Weighted squared Dirac distance directly on `State` lists given axis weights. -/
def stateDiracSq (weights : List Int) (s1 s2 : State) : Int :=
  let rec go : List Int → State → State → Int
    | [], _, _ => 0
    | w :: ws, a :: as, b :: bs => (w * w) * ((a - b) * (a - b)) + go ws as bs
    | w :: ws, a :: as, [] => (w * w) * (a * a) + go ws as []
    | w :: ws, [], b :: bs => (w * w) * (b * b) + go ws [] bs
    | _ :: ws, [], [] => go ws [] []
  go weights s1 s2

theorem stateL1Dist_nonneg (weights : List Int) (s1 s2 : State) :
    0 ≤ stateL1Dist weights s1 s2 := by
  unfold stateL1Dist
  induction weights generalizing s1 s2 with
  | nil => simp [stateL1Dist.go]
  | cons w ws ih =>
    cases s1 <;> cases s2
    · exact ih [] []
    · simp only [stateL1Dist.go]
      exact Int.add_nonneg (Int.mul_nonneg (iabs_nonneg _) (iabs_nonneg _)) (ih [] _)
    · simp only [stateL1Dist.go]
      exact Int.add_nonneg (Int.mul_nonneg (iabs_nonneg _) (iabs_nonneg _)) (ih _ [])
    · simp only [stateL1Dist.go]
      exact Int.add_nonneg (Int.mul_nonneg (iabs_nonneg _) (iabs_nonneg _)) (ih _ _)

theorem stateDiracSq_nonneg (weights : List Int) (s1 s2 : State) :
    0 ≤ stateDiracSq weights s1 s2 := by
  unfold stateDiracSq
  induction weights generalizing s1 s2 with
  | nil => simp [stateDiracSq.go]
  | cons w ws ih =>
    cases s1 <;> cases s2
    · exact ih [] []
    · simp only [stateDiracSq.go]
      exact Int.add_nonneg (Int.mul_nonneg (sq_nonneg _) (sq_nonneg _)) (ih [] _)
    · simp only [stateDiracSq.go]
      exact Int.add_nonneg (Int.mul_nonneg (sq_nonneg _) (sq_nonneg _)) (ih _ [])
    · simp only [stateDiracSq.go]
      exact Int.add_nonneg (Int.mul_nonneg (sq_nonneg _) (sq_nonneg _)) (ih _ _)

/-! ## SweepWeave 0.1.9 Script AST (`NumExpr` & `BoolExpr`) -/

inductive CmpOp where
  | gte
  | lte
  | gt
  | lt
  | eq
  | neq
  deriving DecidableEq, Repr, BEq

def evalCmp (op : CmpOp) (a b : Int) : Bool :=
  match op with
  | .gte => decide (a ≥ b)
  | .lte => decide (a ≤ b)
  | .gt  => decide (a > b)
  | .lt  => decide (a < b)
  | .eq  => decide (a = b)
  | .neq => decide (a ≠ b)

mutual
  /-- Numeric SweepWeave script expression (first-order mutual inductive AST). -/
  inductive NumExpr where
    | const    (v : Int)
    | var      (idx : Nat) (coeff : Int)     -- `mulScaled (stateGet s idx) coeff`
    | add      (a b : NumExpr)
    | sub      (a b : NumExpr)
    | mul      (a b : NumExpr)               -- `mulScaled (eval a) (eval b)`
    | abs      (a : NumExpr)
    | max      (a b : NumExpr)
    | min      (a b : NumExpr)
    | divNat   (a : NumExpr) (k : Nat)       -- exact truncated division by `k` (if `k > 0`)
    | nudge    (cur delta : NumExpr)         -- `clampB (eval cur + eval delta)`
    | blend    (a b w : NumExpr)             -- `clampB (((SCALE-w)*a + (SCALE+w)*b) / (2*SCALE))`
    | ite      (c : BoolExpr) (t f : NumExpr)
    deriving DecidableEq, Repr, BEq

  /-- Boolean SweepWeave script expression. -/
  inductive BoolExpr where
    | bconst (b : Bool)
    | cmp    (op : CmpOp) (a b : NumExpr)
    | and    (a b : BoolExpr)
    | or     (a b : BoolExpr)
    | not    (a : BoolExpr)
    deriving DecidableEq, Repr, BEq
end

mutual
  /-- Exact kernel-reducible evaluation of numeric SweepWeave scripts. -/
  def evalNum (s : State) : NumExpr → Int
    | .const v       => v
    | .var idx coeff => mulScaled (stateGet s idx) coeff
    | .add a b       => evalNum s a + evalNum s b
    | .sub a b       => evalNum s a - evalNum s b
    | .mul a b       => mulScaled (evalNum s a) (evalNum s b)
    | .abs a         => iabs (evalNum s a)
    | .max a b       =>
      let va := evalNum s a
      let vb := evalNum s b
      if va ≥ vb then va else vb
    | .min a b       =>
      let va := evalNum s a
      let vb := evalNum s b
      if va ≤ vb then va else vb
    | .divNat a k    => if k = 0 then 0 else Int.tdiv (evalNum s a) (k : Int)
    | .nudge cur d   => clampB (evalNum s cur + evalNum s d)
    | .blend a b w   =>
      let va := evalNum s a
      let vb := evalNum s b
      let vw := evalNum s w
      clampB (Int.tdiv (va * (SCALE - vw) + vb * (SCALE + vw)) (2 * SCALE))
    | .ite c t f     => if evalBool s c then evalNum s t else evalNum s f

  /-- Exact kernel-reducible evaluation of boolean SweepWeave scripts. -/
  def evalBool (s : State) : BoolExpr → Bool
    | .bconst b     => b
    | .cmp op a b   => evalCmp op (evalNum s a) (evalNum s b)
    | .and a b      => evalBool s a && evalBool s b
    | .or a b       => evalBool s a || evalBool s b
    | .not a        => !evalBool s a
end

/-! ## Static Variable Inspection Helpers -/

mutual
  def numVars : NumExpr → List Nat
    | .const _       => []
    | .var idx _     => [idx]
    | .add a b       => numVars a ++ numVars b
    | .sub a b       => numVars a ++ numVars b
    | .mul a b       => numVars a ++ numVars b
    | .abs a         => numVars a
    | .max a b       => numVars a ++ numVars b
    | .min a b       => numVars a ++ numVars b
    | .divNat a _    => numVars a
    | .nudge a b     => numVars a ++ numVars b
    | .blend a b w   => numVars a ++ numVars b ++ numVars w
    | .ite c t f     => boolVars c ++ numVars t ++ numVars f

  def boolVars : BoolExpr → List Nat
    | .bconst _    => []
    | .cmp _ a b   => numVars a ++ numVars b
    | .and a b     => boolVars a ++ boolVars b
    | .or a b      => boolVars a ++ boolVars b
    | .not a       => boolVars a
end

def NumExpr.hasVarRef (e : NumExpr) : Bool := !(numVars e).isEmpty
def BoolExpr.hasVarRef (e : BoolExpr) : Bool := !(boolVars e).isEmpty

def BoolExpr.isTriviallyTrue : BoolExpr → Bool
  | .bconst true => true
  | _ => false

/-! ## Sound Interval Abstract Interpretation (`evalNumInterval_sound` & `evalBoolInterval_sound`) -/

/-- Closed integer interval `[lo, hi]` with `lo ≤ hi`. -/
structure Interval where
  lo : Int
  hi : Int
  deriving DecidableEq, Repr, BEq

def Interval.contains (iv : Interval) (x : Int) : Prop :=
  iv.lo ≤ x ∧ x ≤ iv.hi

def Interval.valid (iv : Interval) : Prop := iv.lo ≤ iv.hi

/-- Tri-valued boolean abstract domain for sound gate reachability/obstruction proofs. -/
inductive AbsBool where
  | alwaysTrue
  | alwaysFalse
  | unknown
  deriving DecidableEq, Repr, BEq

def AbsBool.sound (ab : AbsBool) (b : Bool) : Prop :=
  match ab with
  | .alwaysTrue  => b = true
  | .alwaysFalse => b = false
  | .unknown     => True

/-- State enclosure box: per-variable closed intervals. -/
abbrev StateBox := List Interval

def StateBox.contains (box : StateBox) (s : State) : Prop :=
  ∀ idx : Nat,
    let iv := box.getD idx ⟨-SCALE, SCALE⟩
    iv.contains (stateGet s idx)

def boxGet (box : StateBox) (idx : Nat) : Interval :=
  box.getD idx ⟨-SCALE, SCALE⟩

theorem boxGet_sound {box : StateBox} {s : State} (h : box.contains s) (idx : Nat) :
    (boxGet box idx).contains (stateGet s idx) :=
  h idx

/-- Monotonicity of `Int.tdiv · k` in numerator for `k > 0`. -/
theorem tdiv_monotone {u v k : Int} (hk : 0 < k) (huv : u ≤ v) :
    Int.tdiv u k ≤ Int.tdiv v k := by
  have h1 : ∀ a : Int, 0 ≤ a → Int.tdiv a k = a / k := by
    intro a ha
    rw [Int.tdiv_eq_ediv_of_nonneg ha]
  have h2 : ∀ a : Int, a ≤ 0 → Int.tdiv a k = -((-a) / k) := by
    intro a ha
    have hnn : 0 ≤ -a := by omega
    have hneg : Int.tdiv (-a) k = (-a) / k := h1 (-a) hnn
    rw [Int.neg_tdiv] at hneg
    omega
  by_cases hu : 0 ≤ u
  · have hv : 0 ≤ v := by omega
    rw [h1 u hu, h1 v hv]
    exact Int.ediv_le_ediv hk huv
  · by_cases hv : 0 ≤ v
    · have hu' : u ≤ 0 := by omega
      rw [h2 u hu', h1 v hv]
      have hpos1 : 0 ≤ (-u) / k := Int.ediv_nonneg (by omega) (Int.le_of_lt hk)
      have hpos2 : 0 ≤ v / k := Int.ediv_nonneg hv (Int.le_of_lt hk)
      omega
    · have hu' : u ≤ 0 := by omega
      have hv' : v ≤ 0 := by omega
      rw [h2 u hu', h2 v hv']
      have hle : (-v) / k ≤ (-u) / k := Int.ediv_le_ediv hk (by omega)
      omega

theorem mulScaled_monotone_left {a b c : Int} (hab : a ≤ b) (hc : 0 ≤ c) :
    mulScaled a c ≤ mulScaled b c := by
  unfold mulScaled
  exact tdiv_monotone SCALE_pos (Int.mul_le_mul_of_nonneg_right hab hc)

def min2 (a b : Int) : Int := if a ≤ b then a else b
def max2 (a b : Int) : Int := if a ≥ b then a else b
def min4 (a b c d : Int) : Int := min2 (min2 a b) (min2 c d)
def max4 (a b c d : Int) : Int := max2 (max2 a b) (max2 c d)

theorem min2_le_left (a b : Int) : min2 a b ≤ a := by unfold min2; split <;> omega
theorem min2_le_right (a b : Int) : min2 a b ≤ b := by unfold min2; split <;> omega
theorem left_le_max2 (a b : Int) : a ≤ max2 a b := by unfold max2; split <;> omega
theorem right_le_max2 (a b : Int) : b ≤ max2 a b := by unfold max2; split <;> omega

theorem mul_in_corners {a b c d x y : Int}
    (hx1 : a ≤ x) (hx2 : x ≤ b) (hy1 : c ≤ y) (hy2 : y ≤ d) :
    min4 (a * c) (a * d) (b * c) (b * d) ≤ x * y ∧
    x * y ≤ max4 (a * c) (a * d) (b * c) (b * d) := by
  -- Step 1: linear in y for fixed x => x*y lies between min(x*c, x*d) and max(x*c, x*d)
  have hxy : min2 (x * c) (x * d) ≤ x * y ∧ x * y ≤ max2 (x * c) (x * d) := by
    by_cases hx : 0 ≤ x
    · have h1 := Int.mul_le_mul_of_nonneg_left hy1 hx
      have h2 := Int.mul_le_mul_of_nonneg_left hy2 hx
      unfold min2 max2; constructor <;> (split <;> omega)
    · have hx' : 0 ≤ -x := by omega
      have h1 := Int.mul_le_mul_of_nonneg_left hy1 hx'
      have h2 := Int.mul_le_mul_of_nonneg_left hy2 hx'
      rw [Int.neg_mul, Int.neg_mul] at h1 h2
      unfold min2 max2; constructor <;> (split <;> omega)
  -- Step 2: linear in x for fixed c => x*c lies between min(a*c, b*c) and max(a*c, b*c)
  have hxc : min2 (a * c) (b * c) ≤ x * c ∧ x * c ≤ max2 (a * c) (b * c) := by
    by_cases hc : 0 ≤ c
    · have h1 := Int.mul_le_mul_of_nonneg_right hx1 hc
      have h2 := Int.mul_le_mul_of_nonneg_right hx2 hc
      unfold min2 max2; constructor <;> (split <;> omega)
    · have hc' : 0 ≤ -c := by omega
      have h1 := Int.mul_le_mul_of_nonneg_right hx1 hc'
      have h2 := Int.mul_le_mul_of_nonneg_right hx2 hc'
      rw [Int.mul_neg, Int.mul_neg] at h1 h2
      unfold min2 max2; constructor <;> (split <;> omega)
  -- Step 3: linear in x for fixed d => x*d lies between min(a*d, b*d) and max(a*d, b*d)
  have hxd : min2 (a * d) (b * d) ≤ x * d ∧ x * d ≤ max2 (a * d) (b * d) := by
    by_cases hd : 0 ≤ d
    · have h1 := Int.mul_le_mul_of_nonneg_right hx1 hd
      have h2 := Int.mul_le_mul_of_nonneg_right hx2 hd
      unfold min2 max2; constructor <;> (split <;> omega)
    · have hd' : 0 ≤ -d := by omega
      have h1 := Int.mul_le_mul_of_nonneg_right hx1 hd'
      have h2 := Int.mul_le_mul_of_nonneg_right hx2 hd'
      rw [Int.mul_neg, Int.mul_neg] at h1 h2
      unfold min2 max2; constructor <;> (split <;> omega)
  have h1 : min4 (a * c) (a * d) (b * c) (b * d) ≤ a * c :=
    Int.le_trans (min2_le_left _ _) (min2_le_left _ _)
  have h2 : min4 (a * c) (a * d) (b * c) (b * d) ≤ a * d :=
    Int.le_trans (min2_le_left _ _) (min2_le_right _ _)
  have h3 : min4 (a * c) (a * d) (b * c) (b * d) ≤ b * c :=
    Int.le_trans (min2_le_right _ _) (min2_le_left _ _)
  have h4 : min4 (a * c) (a * d) (b * c) (b * d) ≤ b * d :=
    Int.le_trans (min2_le_right _ _) (min2_le_right _ _)
  have g1 : a * c ≤ max4 (a * c) (a * d) (b * c) (b * d) :=
    Int.le_trans (left_le_max2 _ _) (left_le_max2 _ _)
  have g2 : a * d ≤ max4 (a * c) (a * d) (b * c) (b * d) :=
    Int.le_trans (right_le_max2 _ _) (left_le_max2 _ _)
  have g3 : b * c ≤ max4 (a * c) (a * d) (b * c) (b * d) :=
    Int.le_trans (left_le_max2 _ _) (right_le_max2 _ _)
  have g4 : b * d ≤ max4 (a * c) (a * d) (b * c) (b * d) :=
    Int.le_trans (right_le_max2 _ _) (right_le_max2 _ _)
  unfold min2 max2 at hxy hxc hxd
  constructor
  · by_cases hxcd : x * c ≤ x * d
    · simp only [hxcd, ↓reduceIte] at hxy
      by_cases hab : a * c ≤ b * c <;> simp only [hab, ↓reduceIte] at hxc <;> omega
    · simp only [hxcd, ↓reduceIte] at hxy
      by_cases hab : a * d ≤ b * d <;> simp only [hab, ↓reduceIte] at hxd <;> omega
  · by_cases hxcd : x * c ≥ x * d
    · simp only [hxcd, ↓reduceIte] at hxy
      by_cases hab : a * c ≥ b * c <;> simp only [hab, ↓reduceIte] at hxc <;> omega
    · simp only [hxcd, ↓reduceIte] at hxy
      by_cases hab : a * d ≥ b * d <;> simp only [hab, ↓reduceIte] at hxd <;> omega

def ivAdd (a b : Interval) : Interval := ⟨a.lo + b.lo, a.hi + b.hi⟩
def ivSub (a b : Interval) : Interval := ⟨a.lo - b.hi, a.hi - b.lo⟩

def ivMulScaled (a b : Interval) : Interval :=
  let lo := min4 (a.lo * b.lo) (a.lo * b.hi) (a.hi * b.lo) (a.hi * b.hi)
  let hi := max4 (a.lo * b.lo) (a.lo * b.hi) (a.hi * b.lo) (a.hi * b.hi)
  ⟨Int.tdiv lo SCALE, Int.tdiv hi SCALE⟩

def ivAbs (a : Interval) : Interval :=
  let lo := if 0 ≤ a.lo then a.lo else if a.hi ≤ 0 then -a.hi else 0
  let hi := max2 (iabs a.lo) (iabs a.hi)
  ⟨lo, hi⟩

def ivMax (a b : Interval) : Interval := ⟨max2 a.lo b.lo, max2 a.hi b.hi⟩
def ivMin (a b : Interval) : Interval := ⟨min2 a.lo b.lo, min2 a.hi b.hi⟩
def ivJoin (a b : Interval) : Interval := ⟨min2 a.lo b.lo, max2 a.hi b.hi⟩

def ivClampB (a : Interval) : Interval := ⟨clampB a.lo, clampB a.hi⟩

def ivDivNat (a : Interval) (k : Nat) : Interval :=
  if k = 0 then ⟨0, 0⟩ else ⟨Int.tdiv a.lo (k : Int), Int.tdiv a.hi (k : Int)⟩

def evalCmpInterval (op : CmpOp) (a b : Interval) : AbsBool :=
  match op with
  | .gte =>
    if a.lo ≥ b.hi then .alwaysTrue
    else if a.hi < b.lo then .alwaysFalse
    else .unknown
  | .lte =>
    if a.hi ≤ b.lo then .alwaysTrue
    else if a.lo > b.hi then .alwaysFalse
    else .unknown
  | .gt =>
    if a.lo > b.hi then .alwaysTrue
    else if a.hi ≤ b.lo then .alwaysFalse
    else .unknown
  | .lt =>
    if a.hi < b.lo then .alwaysTrue
    else if a.lo ≥ b.hi then .alwaysFalse
    else .unknown
  | .eq =>
    if a.lo = a.hi && b.lo = b.hi && a.lo = b.lo then .alwaysTrue
    else if a.hi < b.lo || b.hi < a.lo then .alwaysFalse
    else .unknown
  | .neq =>
    if a.hi < b.lo || b.hi < a.lo then .alwaysTrue
    else if a.lo = a.hi && b.lo = b.hi && a.lo = b.lo then .alwaysFalse
    else .unknown

def absAnd (a b : AbsBool) : AbsBool :=
  match a, b with
  | .alwaysFalse, _ => .alwaysFalse
  | _, .alwaysFalse => .alwaysFalse
  | .alwaysTrue, .alwaysTrue => .alwaysTrue
  | _, _ => .unknown

def absOr (a b : AbsBool) : AbsBool :=
  match a, b with
  | .alwaysTrue, _ => .alwaysTrue
  | _, .alwaysTrue => .alwaysTrue
  | .alwaysFalse, .alwaysFalse => .alwaysFalse
  | _, _ => .unknown

def absNot : AbsBool → AbsBool
  | .alwaysTrue => .alwaysFalse
  | .alwaysFalse => .alwaysTrue
  | .unknown => .unknown

mutual
  def evalNumInterval (box : StateBox) : NumExpr → Interval
    | .const v       => ⟨v, v⟩
    | .var idx coeff => ivMulScaled (boxGet box idx) ⟨coeff, coeff⟩
    | .add a b       => ivAdd (evalNumInterval box a) (evalNumInterval box b)
    | .sub a b       => ivSub (evalNumInterval box a) (evalNumInterval box b)
    | .mul a b       => ivMulScaled (evalNumInterval box a) (evalNumInterval box b)
    | .abs a         => ivAbs (evalNumInterval box a)
    | .max a b       => ivMax (evalNumInterval box a) (evalNumInterval box b)
    | .min a b       => ivMin (evalNumInterval box a) (evalNumInterval box b)
    | .divNat a k    => ivDivNat (evalNumInterval box a) k
    | .nudge cur d   => ivClampB (ivAdd (evalNumInterval box cur) (evalNumInterval box d))
    | .blend _ _ _   => ⟨-SCALE, SCALE⟩
    | .ite c t f     =>
      match evalBoolInterval box c with
      | .alwaysTrue  => evalNumInterval box t
      | .alwaysFalse => evalNumInterval box f
      | .unknown     => ivJoin (evalNumInterval box t) (evalNumInterval box f)

  def evalBoolInterval (box : StateBox) : BoolExpr → AbsBool
    | .bconst true  => .alwaysTrue
    | .bconst false => .alwaysFalse
    | .cmp op a b   => evalCmpInterval op (evalNumInterval box a) (evalNumInterval box b)
    | .and a b      => absAnd (evalBoolInterval box a) (evalBoolInterval box b)
    | .or a b       => absOr (evalBoolInterval box a) (evalBoolInterval box b)
    | .not a        => absNot (evalBoolInterval box a)
end

mutual
/-- Soundness of interval evaluation for `NumExpr`. -/
theorem evalNumInterval_sound (box : StateBox) (s : State) (hs : box.contains s) :
    ∀ e : NumExpr, (evalNumInterval box e).contains (evalNum s e)
  | .const v => by
    simp [evalNumInterval, evalNum, Interval.contains]
  | .var idx coeff => by
    have hv := boxGet_sound hs idx
    simp only [evalNumInterval, evalNum, ivMulScaled, Interval.contains, mulScaled]
    have ⟨hlo, hhi⟩ := mul_in_corners hv.1 hv.2 (Int.le_refl coeff) (Int.le_refl coeff)
    exact ⟨tdiv_monotone SCALE_pos hlo, tdiv_monotone SCALE_pos hhi⟩
  | .add a b => by
    have ha := evalNumInterval_sound box s hs a
    have hb := evalNumInterval_sound box s hs b
    simp only [evalNumInterval, evalNum, ivAdd, Interval.contains] at ha hb ⊢
    omega
  | .sub a b => by
    have ha := evalNumInterval_sound box s hs a
    have hb := evalNumInterval_sound box s hs b
    simp only [evalNumInterval, evalNum, ivSub, Interval.contains] at ha hb ⊢
    omega
  | .mul a b => by
    have ha := evalNumInterval_sound box s hs a
    have hb := evalNumInterval_sound box s hs b
    simp only [evalNumInterval, evalNum, ivMulScaled, Interval.contains, mulScaled] at ha hb ⊢
    have ⟨hlo, hhi⟩ := mul_in_corners ha.1 ha.2 hb.1 hb.2
    exact ⟨tdiv_monotone SCALE_pos hlo, tdiv_monotone SCALE_pos hhi⟩
  | .abs a => by
    have ha := evalNumInterval_sound box s hs a
    simp only [evalNumInterval, evalNum, ivAbs, Interval.contains, max2, iabs] at ha ⊢
    constructor
    · split
      · split <;> omega
      · split
        · split <;> omega
        · split <;> omega
    · split
      · split <;> split <;> split <;> omega
      · split <;> split <;> split <;> omega
  | .max a b => by
    have ha := evalNumInterval_sound box s hs a
    have hb := evalNumInterval_sound box s hs b
    simp only [evalNumInterval, evalNum, ivMax, Interval.contains, max2] at ha hb ⊢
    constructor <;> (split <;> split <;> omega)
  | .min a b => by
    have ha := evalNumInterval_sound box s hs a
    have hb := evalNumInterval_sound box s hs b
    simp only [evalNumInterval, evalNum, ivMin, Interval.contains, min2] at ha hb ⊢
    constructor <;> (split <;> split <;> omega)
  | .divNat a k => by
    have ha := evalNumInterval_sound box s hs a
    simp only [evalNumInterval, evalNum, ivDivNat, Interval.contains] at ha ⊢
    split
    · simp
    · rename_i hnz
      have hk : (0 : Int) < (k : Int) := by omega
      exact ⟨tdiv_monotone hk ha.1, tdiv_monotone hk ha.2⟩
  | .nudge cur d => by
    have hc := evalNumInterval_sound box s hs cur
    have hd := evalNumInterval_sound box s hs d
    simp only [evalNumInterval, evalNum, ivClampB, ivAdd, Interval.contains] at hc hd ⊢
    exact ⟨clampInt_monotone (by decide) (by omega),
           clampInt_monotone (by decide) (by omega)⟩
  | .blend a b w => by
    simp only [evalNumInterval, evalNum, Interval.contains]
    exact clampB_bounds _
  | .ite c t f => by
    have hc := evalBoolInterval_sound box s hs c
    have ht := evalNumInterval_sound box s hs t
    have hf := evalNumInterval_sound box s hs f
    simp only [evalNumInterval, evalNum]
    cases hci : evalBoolInterval box c with
    | alwaysTrue =>
      rw [hci] at hc
      simp only [AbsBool.sound] at hc
      simp only [hc, ↓reduceIte]
      exact ht
    | alwaysFalse =>
      rw [hci] at hc
      simp only [AbsBool.sound] at hc
      simp only [hc, Bool.false_eq_true, ↓reduceIte]
      exact hf
    | unknown =>
      simp only [ivJoin, Interval.contains, min2, max2] at ht hf ⊢
      split
      · constructor <;> (split <;> omega)
      · constructor <;> (split <;> omega)

theorem evalBoolInterval_sound (box : StateBox) (s : State) (hs : box.contains s) :
    ∀ b : BoolExpr, (evalBoolInterval box b).sound (evalBool s b)
  | .bconst true => rfl
  | .bconst false => rfl
  | .cmp op a b => by
    have ha := evalNumInterval_sound box s hs a
    have hb := evalNumInterval_sound box s hs b
    simp only [Interval.contains] at ha hb
    cases op
    · simp only [evalBoolInterval, evalBool, evalCmpInterval, evalCmp]
      split
      · simp [AbsBool.sound]; omega
      · split
        · simp [AbsBool.sound]; omega
        · trivial
    · simp only [evalBoolInterval, evalBool, evalCmpInterval, evalCmp]
      split
      · simp [AbsBool.sound]; omega
      · split
        · simp [AbsBool.sound]; omega
        · trivial
    · simp only [evalBoolInterval, evalBool, evalCmpInterval, evalCmp]
      split
      · simp [AbsBool.sound]; omega
      · split
        · simp [AbsBool.sound]; omega
        · trivial
    · simp only [evalBoolInterval, evalBool, evalCmpInterval, evalCmp]
      split
      · simp [AbsBool.sound]; omega
      · split
        · simp [AbsBool.sound]; omega
        · trivial
    · simp only [evalBoolInterval, evalBool, evalCmpInterval, evalCmp]
      split
      · rename_i heq
        simp only [Bool.and_eq_true, decide_eq_true_eq] at heq
        simp [AbsBool.sound]; omega
      · split
        · rename_i _ hne
          simp only [Bool.or_eq_true, decide_eq_true_eq] at hne
          simp [AbsBool.sound]; omega
        · trivial
    · simp only [evalBoolInterval, evalBool, evalCmpInterval, evalCmp]
      split
      · rename_i hne
        simp only [Bool.or_eq_true, decide_eq_true_eq] at hne
        simp [AbsBool.sound]; omega
      · split
        · rename_i _ heq
          simp only [Bool.and_eq_true, decide_eq_true_eq] at heq
          simp [AbsBool.sound]; omega
        · trivial
  | .and a b => by
    have ha := evalBoolInterval_sound box s hs a
    have hb := evalBoolInterval_sound box s hs b
    simp only [evalBoolInterval, evalBool, absAnd]
    cases h1 : evalBoolInterval box a <;> cases h2 : evalBoolInterval box b <;>
      rw [h1] at ha <;> rw [h2] at hb <;>
      simp [AbsBool.sound] at ha hb ⊢ <;> simp [ha, hb]
  | .or a b => by
    have ha := evalBoolInterval_sound box s hs a
    have hb := evalBoolInterval_sound box s hs b
    simp only [evalBoolInterval, evalBool, absOr]
    cases h1 : evalBoolInterval box a <;> cases h2 : evalBoolInterval box b <;>
      rw [h1] at ha <;> rw [h2] at hb <;>
      simp [AbsBool.sound] at ha hb ⊢ <;> simp [ha, hb]
  | .not a => by
    have ha := evalBoolInterval_sound box s hs a
    simp only [evalBoolInterval, evalBool, absNot]
    cases h1 : evalBoolInterval box a <;>
      rw [h1] at ha <;>
      simp [AbsBool.sound] at ha ⊢ <;> simp [ha]
end

/-- Universal hypercube enclosure `[-SCALE, SCALE]^n` contains every `InBounds` state. -/
def fullBox (n : Nat) : StateBox := List.replicate n ⟨-SCALE, SCALE⟩

theorem fullBox_contains {n : Nat} {s : State} (hs : InBounds s) :
    (fullBox n).contains s := by
  intro idx
  have hb := stateGet_inBounds hs idx
  unfold fullBox List.getD
  cases h : (List.replicate n (Interval.mk (-SCALE) SCALE))[idx]? with
  | none =>
    simp only [Option.getD_none, Interval.contains]
    exact hb
  | some iv =>
    have hmem := List.mem_of_getElem? h
    have heq := List.eq_of_mem_replicate hmem
    rw [heq]
    simp only [Option.getD_some, Interval.contains]
    exact hb

/-! ## HGW-03 Bounded Inclination Theorem -/

/-- Sum of absolute coefficients `∑ |c_j|` and linear combination `∑ mulScaled c_j x_j`. -/
def l1Coeffs (cs : List Int) : Int :=
  cs.foldl (fun acc c => acc + iabs c) 0

def evalLinear (terms : List (Int × Int)) : Int :=
  terms.foldl (fun acc p => acc + mulScaled p.1 p.2) 0

private theorem iabs_foldl_linear (terms : List (Int × Int)) (initA initC : Int)
    (hinit : iabs initA ≤ initC)
    (hb : ∀ p ∈ terms, iabs p.2 ≤ SCALE) :
    iabs (terms.foldl (fun acc p => acc + mulScaled p.1 p.2) initA) ≤
    terms.foldl (fun acc p => acc + iabs p.1) initC := by
  induction terms generalizing initA initC with
  | nil => exact hinit
  | cons hd tl ih =>
    simp only [List.foldl_cons]
    have hhd : iabs hd.2 ≤ SCALE := hb hd (List.mem_cons_self ..)
    have hmul := mulScaled_iabs_le hd.1 hd.2
    have hstep : iabs (mulScaled hd.1 hd.2) ≤ iabs hd.1 := by
      have h1 : iabs hd.1 * iabs hd.2 ≤ iabs hd.1 * SCALE :=
        Int.mul_le_mul_of_nonneg_left hhd (iabs_nonneg hd.1)
      have h2 : iabs (mulScaled hd.1 hd.2) * SCALE ≤ iabs hd.1 * SCALE := Int.le_trans hmul h1
      exact Int.le_of_mul_le_mul_right h2 SCALE_pos
    have htri : iabs (initA + mulScaled hd.1 hd.2) ≤ initC + iabs hd.1 := by
      have hadd := iabs_add_le initA (mulScaled hd.1 hd.2)
      omega
    exact ih (initA + mulScaled hd.1 hd.2) (initC + iabs hd.1) htri
      (fun p hp => hb p (List.mem_cons_of_mem _ hp))

/-- **HGW-03 Bounded Inclination Theorem**:
    If every bounded coordinate satisfies `|x_j| ≤ SCALE` (`[-1, 1]`) and authored
    signed coefficients satisfy `∑ |c_j| ≤ 3400` (`≤ 0.34`), then both paired
    inclination scores `I0 = 0.5 + F` and `I1 = 0.5 - F` lie strictly in `[0.16, 0.84]`
    (`[1600, 8400]` at `SCALE = 10000`). -/
theorem hgw03_bounded_inclination (terms : List (Int × Int))
    (hb : ∀ p ∈ terms, iabs p.2 ≤ SCALE)
    (hl1 : terms.foldl (fun acc p => acc + iabs p.1) 0 ≤ 3400) :
    let F := evalLinear terms
    (1600 ≤ 5000 + F ∧ 5000 + F ≤ 8400) ∧
    (1600 ≤ 5000 - F ∧ 5000 - F ≤ 8400) := by
  have hF : iabs (evalLinear terms) ≤ 3400 :=
    Int.le_trans (iabs_foldl_linear terms 0 0 (by decide) hb) hl1
  have ⟨hlo, hhi⟩ := (iabs_le_iff _ _).mp hF
  constructor <;> omega

/-! ## Storyworld Data Model & Operational Semantics -/

/-- State effect applied by a reaction (BNumber update and/or spool activation). -/
inductive Effect where
  | setBNumber (targetVar : Nat) (expr : NumExpr)
  | setSpool   (spoolIdx : Nat) (active : Bool)
  deriving DecidableEq, Repr, BEq

structure Reaction where
  id           : String
  consequence  : Option Nat       -- `none` = wild (spool routing); `some dst` = explicit target
  desirability : NumExpr
  effects      : List Effect
  wordCount    : Nat := 25
  deriving DecidableEq, Repr, BEq

structure OptionSpec where
  id             : String
  visibility     : BoolExpr
  performability : BoolExpr
  reactions      : List Reaction
  deriving DecidableEq, Repr, BEq

structure Encounter where
  id            : String
  title         : String
  isEnding      : Bool
  isSecret      : Bool
  earliestTurn  : Nat := 0
  latestTurn    : Nat := 9999
  spools        : List Nat
  acceptability : BoolExpr
  desirability  : NumExpr
  options       : List OptionSpec
  wordCount     : Nat := 60
  deriving DecidableEq, Repr, BEq

structure Spool where
  id           : String
  startsActive : Bool
  encounters   : List Nat
  deriving DecidableEq, Repr, BEq

structure Storyworld where
  title          : String
  vars           : List VarSpec
  spools         : List Spool
  encounters     : List Encounter
  startEncounter : Nat
  deriving DecidableEq, Repr, BEq

/-- Initial state vector from variable defaults (clamped to `[-SCALE, SCALE]`). -/
def Storyworld.initState (w : Storyworld) : State :=
  w.vars.map (fun v => clampB v.initVal)

theorem Storyworld.initState_inBounds (w : Storyworld) : InBounds w.initState := by
  intro x hx
  unfold Storyworld.initState at hx
  rcases List.mem_map.mp hx with ⟨v, _, rfl⟩
  exact clampB_bounds v.initVal

/-- Runtime execution configuration of a SweepWeave storyworld. -/
structure ExecState where
  turn         : Nat
  currentEnc   : Nat
  state        : State
  activeSpools : List Nat
  visited      : List Nat
  deriving DecidableEq, Repr, BEq

def Storyworld.initExec (w : Storyworld) : ExecState :=
  let actSpools :=
    let indexed := (List.range w.spools.length).filter (fun i =>
      match w.spools[i]? with
      | some sp => sp.startsActive
      | none => false)
    if indexed.isEmpty then List.range w.spools.length else indexed
  { turn := 1
    currentEnc := w.startEncounter
    state := w.initState
    activeSpools := actSpools
    visited := [w.startEncounter] }

def isOptionLegal (s : State) (opt : OptionSpec) : Bool :=
  evalBool s opt.visibility && evalBool s opt.performability

def isGatedOption (opt : OptionSpec) : Bool :=
  !(opt.visibility.isTriviallyTrue && opt.performability.isTriviallyTrue)

/-- Deterministic SweepWeave reaction selector: first highest-scoring reaction wins ties
    (exact match to `sweepweave_engine.mjs` and `SW-PROV-04`). -/
def selectReactionIdx (s : State) (rxns : List Reaction) : Option Nat :=
  let rec go (idx : Nat) (bestIdx : Nat) (bestScore : Int) : List Reaction → Nat
    | [] => bestIdx
    | r :: rs =>
      let sc := evalNum s r.desirability
      if sc > bestScore then go (idx + 1) idx sc rs
      else go (idx + 1) bestIdx bestScore rs
  match rxns with
  | [] => none
  | r0 :: rs => some (go 1 0 (evalNum s r0.desirability) rs)

/-- Apply one effect to `(State, activeSpools)`. -/
def applyEffect (st : State × List Nat) : Effect → State × List Nat
  | .setBNumber targetVar expr =>
    (stateSet st.1 targetVar (evalNum st.1 expr), st.2)
  | .setSpool sid true =>
    (st.1, if sid ∈ st.2 then st.2 else st.2 ++ [sid])
  | .setSpool sid false =>
    (st.1, st.2.filter (· != sid))

/-- Apply all effects of a reaction in listed order. -/
def applyEffects (st : State × List Nat) (effs : List Effect) : State × List Nat :=
  effs.foldl applyEffect st

theorem applyEffect_preserves_inBounds (st : State × List Nat) (e : Effect)
    (hs : InBounds st.1) : InBounds (applyEffect st e).1 := by
  cases e with
  | setBNumber tv expr => exact stateSet_inBounds hs tv _
  | setSpool sid act => cases act <;> exact hs

theorem applyEffects_preserves_inBounds (effs : List Effect) (st : State × List Nat)
    (hs : InBounds st.1) : InBounds (applyEffects st effs).1 := by
  unfold applyEffects
  induction effs generalizing st with
  | nil => exact hs
  | cons hd tl ih =>
    simp only [List.foldl_cons]
    exact ih (applyEffect st hd) (applyEffect_preserves_inBounds st hd hs)

/-- Select next encounter for `"wild"` consequence routing (mirrors `sweepweave_engine.mjs`). -/
def selectNextWild (w : Storyworld) (nextTurn : Nat) (s : State)
    (activeSpools visited : List Nat) : Option Nat :=
  let poolIds : List Nat :=
    activeSpools.foldl (fun acc sid =>
      match w.spools[sid]? with
      | some sp => acc ++ sp.encounters.filter (fun eid => !(eid ∈ acc))
      | none => acc) []
  let allIds := List.range w.encounters.length
  let scorePool (ids : List Nat) (checkTurn : Bool) : Option Nat :=
    let cands := ids.filter (fun eid =>
      !(eid ∈ visited) &&
      match w.encounters[eid]? with
      | none => false
      | some enc =>
        let turnOk := !checkTurn ||
          (enc.earliestTurn ≤ nextTurn &&
           (enc.latestTurn == 0 || nextTurn ≤ enc.latestTurn))
        turnOk && evalBool s enc.acceptability)
    match cands with
    | [] => none
    | c0 :: cs =>
      let sc0 := match w.encounters[c0]? with
                 | some enc => evalNum s enc.desirability
                 | none => 0
      let best := cs.foldl (fun (acc : Nat × Int) eid =>
        let sc := match w.encounters[eid]? with
                  | some enc => evalNum s enc.desirability
                  | none => 0
        if sc > acc.2 then (eid, sc) else acc) (c0, sc0)
      some best.1
  match scorePool (if poolIds.isEmpty then allIds else poolIds) true with
  | some eid => some eid
  | none =>
    match scorePool allIds true with
    | some eid => some eid
    | none => scorePool allIds false

/-- Execute a single player option choice `optIdx` at the current encounter. -/
def stepExec (w : Storyworld) (ex : ExecState) (optIdx : Nat) : Option ExecState := do
  let enc ← w.encounters[ex.currentEnc]?
  let opt ← enc.options[optIdx]?
  if !isOptionLegal ex.state opt then none
  let rxnIdx ← selectReactionIdx ex.state opt.reactions
  let rxn ← opt.reactions[rxnIdx]?
  let (st', sp') := applyEffects (ex.state, ex.activeSpools) rxn.effects
  let nextTurn := ex.turn + 1
  let nextEnc? :=
    match rxn.consequence with
    | some dst => if dst < w.encounters.length then some dst else selectNextWild w nextTurn st' sp' ex.visited
    | none     => selectNextWild w nextTurn st' sp' ex.visited
  let nextEnc ← nextEnc?
  some { turn := nextTurn
         currentEnc := nextEnc
         state := st'
         activeSpools := sp'
         visited := if nextEnc ∈ ex.visited then ex.visited else ex.visited ++ [nextEnc] }

theorem stepExec_preserves_inBounds (w : Storyworld) (ex ex' : ExecState) (optIdx : Nat)
    (hs : InBounds ex.state) (hstep : stepExec w ex optIdx = some ex') :
    InBounds ex'.state := by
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
            cases hnext :
              (match rxn.consequence with
               | some dst =>
                 if dst < w.encounters.length then some dst
                 else selectNextWild w (ex.turn + 1)
                   (applyEffects (ex.state, ex.activeSpools) rxn.effects).1
                   (applyEffects (ex.state, ex.activeSpools) rxn.effects).2 ex.visited
               | none =>
                 selectNextWild w (ex.turn + 1)
                   (applyEffects (ex.state, ex.activeSpools) rxn.effects).1
                   (applyEffects (ex.state, ex.activeSpools) rxn.effects).2 ex.visited) with
            | none => simp [hnext] at hstep
            | some nextEnc =>
              simp only [hnext, Option.some.injEq] at hstep
              rw [← hstep]
              exact applyEffects_preserves_inBounds rxn.effects (ex.state, ex.activeSpools) hs

/-- Execute a finite list of option choices starting from `ex`. -/
def runTrace (w : Storyworld) (ex : ExecState) : List Nat → Option ExecState
  | [] => some ex
  | o :: os => do
    let ex' ← stepExec w ex o
    runTrace w ex' os

theorem runTrace_preserves_inBounds (w : Storyworld) (path : List Nat) (ex ex' : ExecState)
    (hs : InBounds ex.state) (hrun : runTrace w ex path = some ex') :
    InBounds ex'.state := by
  induction path generalizing ex with
  | nil =>
    simp only [runTrace, Option.some.injEq] at hrun
    rw [← hrun]; exact hs
  | cons o os ih =>
    simp only [runTrace, Bind.bind, Option.bind] at hrun
    cases hstep : stepExec w ex o with
    | none => simp [hstep] at hrun
    | some ex1 =>
      simp only [hstep] at hrun
      exact ih ex1 (stepExec_preserves_inBounds w ex ex1 o hs hstep) hrun

/-- Exact reachable execution predicate: `ex` is reached from `w.initExec` via legal option choices. -/
def ReachableExec (w : Storyworld) (ex : ExecState) : Prop :=
  ∃ path : List Nat, runTrace w w.initExec path = some ex

theorem reachableExec_inBounds {w : Storyworld} {ex : ExecState} (hr : ReachableExec w ex) :
    InBounds ex.state := by
  rcases hr with ⟨path, hpath⟩
  exact runTrace_preserves_inBounds w path w.initExec ex w.initState_inBounds hpath

end StoryworldLean
