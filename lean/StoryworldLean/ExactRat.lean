/-
  StoryworldLean/ExactRat.lean

  Zero-dependency, kernel-reducible exact rational arithmetic (`Q`) and
  exact fixed-point bounded-number arithmetic (`SCALE = 10000`) for
  GPTStoryworld formalization.

  Every operation is transparent to Lean 4's kernel (no `Float`, no `sorry`,
  no custom axioms), so algebraic theorems prove cleanly and concrete
  storyworld checks verify inside the Lean kernel via `decide`/`rfl`.
-/

namespace StoryworldLean

/-- Canonical fixed-point scale for SweepWeave BNumbers: `1.0000 ↔ 10000`. -/
def SCALE : Int := 10000

theorem SCALE_pos : 0 < SCALE := by decide

/-- Exact integer absolute value as `Int` (nonnegative, transparent to `omega`). -/
def iabs (x : Int) : Int := if 0 ≤ x then x else -x

theorem iabs_nonneg (x : Int) : 0 ≤ iabs x := by
  unfold iabs; split <;> omega

theorem iabs_zero : iabs 0 = 0 := rfl

theorem iabs_eq_zero_iff (x : Int) : iabs x = 0 ↔ x = 0 := by
  unfold iabs; split <;> omega

theorem iabs_neg (x : Int) : iabs (-x) = iabs x := by
  unfold iabs; split <;> split <;> omega

theorem iabs_sub_comm (a b : Int) : iabs (a - b) = iabs (b - a) := by
  unfold iabs; split <;> split <;> omega

theorem iabs_add_le (a b : Int) : iabs (a + b) ≤ iabs a + iabs b := by
  unfold iabs; split <;> split <;> split <;> omega

theorem iabs_sub_triangle (a b c : Int) : iabs (a - c) ≤ iabs (a - b) + iabs (b - c) := by
  have h : a - c = (a - b) + (b - c) := by omega
  rw [h]
  exact iabs_add_le (a - b) (b - c)

theorem iabs_eq_natAbs (x : Int) : iabs x = (x.natAbs : Int) := by
  unfold iabs
  cases x with
  | ofNat n => simp
  | negSucc n =>
    have hlt : ¬ (0 ≤ Int.negSucc n) := by omega
    simp [hlt]

theorem iabs_mul (a b : Int) : iabs (a * b) = iabs a * iabs b := by
  rw [iabs_eq_natAbs, iabs_eq_natAbs, iabs_eq_natAbs, Int.natAbs_mul, Int.natCast_mul]

theorem iabs_sq (x : Int) : iabs x * iabs x = x * x := by
  unfold iabs
  split
  · rfl
  · simp [Int.neg_mul, Int.mul_neg]

theorem neg_iabs_le (x : Int) : -iabs x ≤ x := by
  unfold iabs; split <;> omega

theorem le_iabs (x : Int) : x ≤ iabs x := by
  unfold iabs; split <;> omega

theorem iabs_le_iff (x b : Int) : iabs x ≤ b ↔ -b ≤ x ∧ x ≤ b := by
  unfold iabs; split <;> omega

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rw [← iabs_sq x]
  exact Int.mul_nonneg (iabs_nonneg x) (iabs_nonneg x)

theorem sq_eq_zero_iff (x : Int) : x * x = 0 ↔ x = 0 := by
  constructor
  · intro h
    rcases Int.mul_eq_zero.mp h with h1 | h1 <;> exact h1
  · intro h
    subst h
    rfl

/-- Exact integer clamping to `[lo, hi]`. -/
def clampInt (lo hi x : Int) : Int :=
  if x < lo then lo else if hi < x then hi else x

theorem clampInt_bounds {lo hi : Int} (hle : lo ≤ hi) (x : Int) :
    lo ≤ clampInt lo hi x ∧ clampInt lo hi x ≤ hi := by
  unfold clampInt
  split
  · omega
  · split <;> omega

theorem clampInt_id {lo hi x : Int} (hlo : lo ≤ x) (hhi : x ≤ hi) :
    clampInt lo hi x = x := by
  unfold clampInt
  split
  · omega
  · split <;> omega

theorem clampInt_sub_le {lo hi x d : Int} (hlo : lo ≤ x) (hhi : x ≤ hi) :
    iabs (clampInt lo hi (x + d) - x) ≤ iabs d := by
  unfold clampInt iabs
  split
  · split <;> split <;> omega
  · split
    · split <;> split <;> omega
    · split <;> split <;> omega

theorem clampInt_monotone {lo hi x y : Int} (hle : lo ≤ hi) (hxy : x ≤ y) :
    clampInt lo hi x ≤ clampInt lo hi y := by
  unfold clampInt
  split
  · split
    · exact Int.le_refl lo
    · split <;> omega
  · split
    · split
      · omega
      · split <;> omega
    · split
      · omega
      · split <;> omega

/-- Exact clamping to SweepWeave's bounded-number domain `[-SCALE, SCALE]`. -/
def clampB (x : Int) : Int := clampInt (-SCALE) SCALE x

theorem clampB_bounds (x : Int) : -SCALE ≤ clampB x ∧ clampB x ≤ SCALE :=
  clampInt_bounds (by decide) x

theorem clampB_iabs_le (x : Int) : iabs (clampB x) ≤ SCALE := by
  have ⟨h1, h2⟩ := clampB_bounds x
  exact (iabs_le_iff _ _).mpr ⟨h1, h2⟩

theorem clampB_step_le {x d : Int} (hx1 : -SCALE ≤ x) (hx2 : x ≤ SCALE) :
    iabs (clampB (x + d) - x) ≤ iabs d :=
  clampInt_sub_le hx1 hx2

/-- Symmetric fixed-point multiplication `(a * b) / SCALE` (truncated toward zero). -/
def mulScaled (a b : Int) : Int := Int.tdiv (a * b) SCALE

theorem mulScaled_zero_left (b : Int) : mulScaled 0 b = 0 := by
  unfold mulScaled; simp

theorem mulScaled_zero_right (a : Int) : mulScaled a 0 = 0 := by
  unfold mulScaled; simp

theorem mulScaled_iabs_le (a b : Int) : iabs (mulScaled a b) * SCALE ≤ iabs a * iabs b := by
  unfold mulScaled
  rw [iabs_eq_natAbs, iabs_eq_natAbs, iabs_eq_natAbs]
  have hnat : ((a * b).tdiv SCALE).natAbs * SCALE.natAbs ≤ (a * b).natAbs := by
    rw [Int.natAbs_tdiv]
    exact Nat.div_mul_le_self (a * b).natAbs SCALE.natAbs
  have hcast : (((((a * b).tdiv SCALE).natAbs * SCALE.natAbs) : Nat) : Int) ≤
               (((a * b).natAbs : Nat) : Int) := Int.ofNat_le.mpr hnat
  rw [Int.natCast_mul, Int.natAbs_mul, Int.natCast_mul] at hcast
  have hSn : (SCALE.natAbs : Int) = SCALE := by decide
  rw [hSn] at hcast
  exact hcast

/--
  Transparent exact rational number `Q = num / den` with `den > 0`.
  Used for exact algebraic identities (e.g. HG-01 tensor kernel `(9/25)^h`,
  asymptotic Nudge proofs, and arbitrary-precision rational ratios) where
  kernel-reducible equality and inequalities are required.
-/
structure Q where
  num : Int
  den : Nat
  den_pos : 0 < den
  deriving Repr

namespace Q

def ofInt (n : Int) : Q := ⟨n, 1, by omega⟩

def mk' (num : Int) (den : Nat) (h : 0 < den := by omega) : Q := ⟨num, den, h⟩

/-- Cross-multiplied rational equivalence (`a.num * b.den = b.num * a.den`). -/
def Equiv (a b : Q) : Prop :=
  a.num * (b.den : Int) = b.num * (a.den : Int)

infix:50 " ≈q " => Q.Equiv

/-- Cross-multiplied rational order (`a ≤ b`). -/
def Le (a b : Q) : Prop :=
  a.num * (b.den : Int) ≤ b.num * (a.den : Int)

infix:50 " ≤q " => Q.Le

/-- Cross-multiplied strict rational order (`a < b`). -/
def Lt (a b : Q) : Prop :=
  a.num * (b.den : Int) < b.num * (a.den : Int)

infix:50 " <q " => Q.Lt

instance (a b : Q) : Decidable (a ≈q b) :=
  inferInstanceAs (Decidable (a.num * (b.den : Int) = b.num * (a.den : Int)))

instance (a b : Q) : Decidable (a ≤q b) :=
  inferInstanceAs (Decidable (a.num * (b.den : Int) ≤ b.num * (a.den : Int)))

instance (a b : Q) : Decidable (a <q b) :=
  inferInstanceAs (Decidable (a.num * (b.den : Int) < b.num * (a.den : Int)))

def add (a b : Q) : Q :=
  ⟨a.num * (b.den : Int) + b.num * (a.den : Int),
   a.den * b.den,
   Nat.mul_pos a.den_pos b.den_pos⟩

def neg (a : Q) : Q := ⟨-a.num, a.den, a.den_pos⟩

def sub (a b : Q) : Q := add a (neg b)

def mul (a b : Q) : Q :=
  ⟨a.num * b.num, a.den * b.den, Nat.mul_pos a.den_pos b.den_pos⟩

def pow (a : Q) : Nat → Q
  | 0 => ofInt 1
  | n + 1 => mul a (pow a n)

def abs (a : Q) : Q := ⟨iabs a.num, a.den, a.den_pos⟩

theorem den_int_pos (a : Q) : (0 : Int) < (a.den : Int) := by
  have := a.den_pos; omega

theorem equiv_refl (a : Q) : a ≈q a := rfl

theorem equiv_symm {a b : Q} (h : a ≈q b) : b ≈q a := h.symm

theorem equiv_trans {a b c : Q} (hab : a ≈q b) (hbc : b ≈q c) : a ≈q c := by
  unfold Equiv at *
  have hb : (0 : Int) < (b.den : Int) := den_int_pos b
  have h1 : a.num * (c.den : Int) * (b.den : Int) =
            b.num * (a.den : Int) * (c.den : Int) := by
    calc a.num * (c.den : Int) * (b.den : Int)
        = (a.num * (b.den : Int)) * (c.den : Int) := by rw [Int.mul_right_comm]
      _ = (b.num * (a.den : Int)) * (c.den : Int) := by rw [hab]
  have h2 : c.num * (a.den : Int) * (b.den : Int) =
            b.num * (a.den : Int) * (c.den : Int) := by
    calc c.num * (a.den : Int) * (b.den : Int)
        = (c.num * (b.den : Int)) * (a.den : Int) := by rw [Int.mul_right_comm]
      _ = (b.num * (c.den : Int)) * (a.den : Int) := by rw [← hbc]
      _ = b.num * (a.den : Int) * (c.den : Int) := by rw [Int.mul_right_comm]
  exact Int.eq_of_mul_eq_mul_right (Int.ne_of_gt hb) (h1.trans h2.symm)

theorem le_refl (a : Q) : a ≤q a := Int.le_refl _

theorem le_trans {a b c : Q} (hab : a ≤q b) (hbc : b ≤q c) : a ≤q c := by
  unfold Le at *
  have ha : (0 : Int) < (a.den : Int) := den_int_pos a
  have hb : (0 : Int) < (b.den : Int) := den_int_pos b
  have hc : (0 : Int) < (c.den : Int) := den_int_pos c
  have h1 := Int.mul_le_mul_of_nonneg_right hab (Int.le_of_lt hc)
  have h2 := Int.mul_le_mul_of_nonneg_right hbc (Int.le_of_lt ha)
  have h3 : (a.num * (c.den : Int)) * (b.den : Int) ≤
            (c.num * (a.den : Int)) * (b.den : Int) := by
    calc (a.num * (c.den : Int)) * (b.den : Int)
        = (a.num * (b.den : Int)) * (c.den : Int) := by rw [Int.mul_right_comm]
      _ ≤ (b.num * (a.den : Int)) * (c.den : Int) := h1
      _ = (b.num * (c.den : Int)) * (a.den : Int) := by rw [Int.mul_right_comm]
      _ ≤ (c.num * (b.den : Int)) * (a.den : Int) := h2
      _ = (c.num * (a.den : Int)) * (b.den : Int) := by rw [Int.mul_right_comm]
  exact Int.le_of_mul_le_mul_right h3 hb

theorem nonneg_iff (a : Q) : ofInt 0 ≤q a ↔ 0 ≤ a.num := by
  unfold Le ofInt
  simp

theorem pos_iff (a : Q) : ofInt 0 <q a ↔ 0 < a.num := by
  unfold Lt ofInt
  simp

theorem le_one_iff (a : Q) : a ≤q ofInt 1 ↔ a.num ≤ (a.den : Int) := by
  unfold Le ofInt
  simp

theorem neg_one_le_iff (a : Q) : ofInt (-1) ≤q a ↔ -(a.den : Int) ≤ a.num := by
  unfold Le ofInt
  simp

theorem mul_nonneg {a b : Q} (ha : ofInt 0 ≤q a) (hb : ofInt 0 ≤q b) :
    ofInt 0 ≤q mul a b := by
  rw [nonneg_iff] at ha hb ⊢
  exact Int.mul_nonneg ha hb

theorem pow_nonneg {a : Q} (ha : ofInt 0 ≤q a) (n : Nat) : ofInt 0 ≤q pow a n := by
  induction n with
  | zero => rw [pow, nonneg_iff]; decide
  | succ k ih => exact mul_nonneg ha ih

theorem pow_pos {a : Q} (ha : ofInt 0 <q a) (n : Nat) : ofInt 0 <q pow a n := by
  induction n with
  | zero => rw [pow, pos_iff]; decide
  | succ k ih =>
    simp only [pow, mul, pos_iff] at ih ⊢
    rw [pos_iff] at ha
    exact Int.mul_pos ha ih

theorem pow_le_one {a : Q} (ha0 : ofInt 0 ≤q a) (ha1 : a ≤q ofInt 1) (n : Nat) :
    pow a n ≤q ofInt 1 := by
  induction n with
  | zero => rw [pow]; exact le_refl _
  | succ k ih =>
    rw [le_one_iff] at ha1 ih ⊢
    have hpk : 0 ≤ (pow a k).num := (nonneg_iff _).mp (pow_nonneg ha0 k)
    have hda : (0 : Int) ≤ (a.den : Int) := Int.natCast_nonneg _
    simp only [pow, mul, Int.natCast_mul]
    exact Int.le_trans
      (Int.mul_le_mul_of_nonneg_right ha1 hpk)
      (Int.mul_le_mul_of_nonneg_left ih hda)

/-- Exact asymptotic Storytron Nudge in `Q`:
    for `x, d ∈ [-1, 1]`, `nudgeAsym x d = x + (1 - x)*d` if `d ≥ 0`, else `x + (1 + x)*d`. -/
def nudgeAsym (x d : Q) : Q :=
  if ofInt 0 ≤q d then
    add x (mul (sub (ofInt 1) x) d)
  else
    add x (mul (add (ofInt 1) x) d)

/-- Exact proof that Storytron asymptotic Nudge maps `[-1, 1] × [-1, 1]` into `[-1, 1]`. -/
theorem nudgeAsym_in_bounds {x d : Q}
    (hxlo : ofInt (-1) ≤q x) (hxhi : x ≤q ofInt 1)
    (hdlo : ofInt (-1) ≤q d) (hdhi : d ≤q ofInt 1) :
    ofInt (-1) ≤q nudgeAsym x d ∧ nudgeAsym x d ≤q ofInt 1 := by
  rw [neg_one_le_iff] at hxlo hdlo
  rw [le_one_iff] at hxhi hdhi
  have hdx : (0 : Int) < (x.den : Int) := den_int_pos x
  have hdd : (0 : Int) < (d.den : Int) := den_int_pos d
  have hdx_nn : (0 : Int) ≤ (x.den : Int) := Int.le_of_lt hdx
  unfold nudgeAsym
  split
  · rename_i hge
    rw [nonneg_iff] at hge
    rw [neg_one_le_iff, le_one_iff]
    simp only [add, mul, sub, neg, ofInt, Int.natCast_mul, Int.natCast_one,
               Int.one_mul, Int.mul_one]
    have h1 : 0 ≤ ((x.den : Int) - x.num) * d.num := Int.mul_nonneg (by omega) hge
    have h2 : 0 ≤ ((x.den : Int) - x.num) * ((d.den : Int) - d.num) :=
      Int.mul_nonneg (by omega) (by omega)
    have h3 : 0 ≤ ((x.den : Int) + x.num) * (d.den : Int) := Int.mul_nonneg (by omega) (by omega)
    have hlow := Int.mul_nonneg hdx_nn (Int.add_nonneg h3 h1)
    have hhigh := Int.mul_nonneg hdx_nn h2
    have h1eq :
        (x.den : Int) * (((x.den : Int) + x.num) * (d.den : Int) + ((x.den : Int) - x.num) * d.num) =
        x.num * ((x.den : Int) * (d.den : Int)) + ((x.den : Int) + -x.num) * d.num * (x.den : Int) +
        (x.den : Int) * ((x.den : Int) * (d.den : Int)) := by
      simp only [Int.mul_add, Int.add_mul, Int.sub_eq_add_neg, Int.mul_neg, Int.neg_mul,
                 Int.mul_assoc]
      have c1 : (x.den : Int) * (x.num * (d.den : Int)) = x.num * ((x.den : Int) * (d.den : Int)) := by
        rw [Int.mul_left_comm]
      have c2 : (x.den : Int) * ((x.den : Int) * d.num) = (x.den : Int) * (d.num * (x.den : Int)) := by
        rw [Int.mul_comm (x.den : Int) d.num]
      have c3 : (x.den : Int) * (x.num * d.num) = x.num * (d.num * (x.den : Int)) := by
        rw [Int.mul_left_comm, Int.mul_comm (x.den : Int) d.num]
      omega
    have h2eq :
        (x.den : Int) * (((x.den : Int) - x.num) * ((d.den : Int) - d.num)) =
        (x.den : Int) * ((x.den : Int) * (d.den : Int)) -
        (x.num * ((x.den : Int) * (d.den : Int)) + ((x.den : Int) + -x.num) * d.num * (x.den : Int)) := by
      simp only [Int.mul_add, Int.add_mul, Int.sub_eq_add_neg, Int.mul_neg, Int.neg_mul,
                 Int.mul_assoc]
      have c1 : (x.den : Int) * (x.num * (d.den : Int)) = x.num * ((x.den : Int) * (d.den : Int)) := by
        rw [Int.mul_left_comm]
      have c2 : (x.den : Int) * ((x.den : Int) * d.num) = (x.den : Int) * (d.num * (x.den : Int)) := by
        rw [Int.mul_comm (x.den : Int) d.num]
      have c3 : (x.den : Int) * (x.num * d.num) = x.num * (d.num * (x.den : Int)) := by
        rw [Int.mul_left_comm, Int.mul_comm (x.den : Int) d.num]
      omega
    omega
  · rename_i hlt
    rw [nonneg_iff] at hlt
    rw [neg_one_le_iff, le_one_iff]
    simp only [add, mul, ofInt, Int.natCast_mul, Int.natCast_one, Int.one_mul, Int.mul_one]
    have h1 : 0 ≤ ((x.den : Int) + x.num) * ((d.den : Int) + d.num) :=
      Int.mul_nonneg (by omega) (by omega)
    have h2 : 0 ≤ ((x.den : Int) - x.num) * (d.den : Int) := Int.mul_nonneg (by omega) (by omega)
    have h3 : 0 ≤ ((x.den : Int) + x.num) * (-d.num) := Int.mul_nonneg (by omega) (by omega)
    have hlow := Int.mul_nonneg hdx_nn h1
    have hhigh := Int.mul_nonneg hdx_nn (Int.add_nonneg h2 h3)
    have h1eq :
        (x.den : Int) * (((x.den : Int) + x.num) * ((d.den : Int) + d.num)) =
        x.num * ((x.den : Int) * (d.den : Int)) + ((x.den : Int) + x.num) * d.num * (x.den : Int) +
        (x.den : Int) * ((x.den : Int) * (d.den : Int)) := by
      simp only [Int.mul_add, Int.add_mul, Int.mul_assoc]
      have c1 : (x.den : Int) * (x.num * (d.den : Int)) = x.num * ((x.den : Int) * (d.den : Int)) := by
        rw [Int.mul_left_comm]
      have c2 : (x.den : Int) * ((x.den : Int) * d.num) = (x.den : Int) * (d.num * (x.den : Int)) := by
        rw [Int.mul_comm (x.den : Int) d.num]
      have c3 : (x.den : Int) * (x.num * d.num) = x.num * (d.num * (x.den : Int)) := by
        rw [Int.mul_left_comm, Int.mul_comm (x.den : Int) d.num]
      omega
    have h2eq :
        (x.den : Int) * (((x.den : Int) - x.num) * (d.den : Int) + ((x.den : Int) + x.num) * (-d.num)) =
        (x.den : Int) * ((x.den : Int) * (d.den : Int)) -
        (x.num * ((x.den : Int) * (d.den : Int)) + ((x.den : Int) + x.num) * d.num * (x.den : Int)) := by
      simp only [Int.mul_add, Int.add_mul, Int.sub_eq_add_neg, Int.mul_neg, Int.neg_mul,
                 Int.mul_assoc]
      have c1 : (x.den : Int) * (x.num * (d.den : Int)) = x.num * ((x.den : Int) * (d.den : Int)) := by
        rw [Int.mul_left_comm]
      have c2 : (x.den : Int) * ((x.den : Int) * d.num) = (x.den : Int) * (d.num * (x.den : Int)) := by
        rw [Int.mul_comm (x.den : Int) d.num]
      have c3 : (x.den : Int) * (x.num * d.num) = x.num * (d.num * (x.den : Int)) := by
        rw [Int.mul_left_comm, Int.mul_comm (x.den : Int) d.num]
      omega
    omega

end Q

end StoryworldLean
