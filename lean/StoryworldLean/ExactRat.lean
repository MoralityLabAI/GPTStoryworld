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

/-! ## HG-LEAN-01 Exact Rational Algebra, GCD Normalization & List Aggregators -/

def zero : Q := ofInt 0
def one  : Q := ofInt 1

/-- GCD-normalized exact rational (`Q.norm a ≈q a`), preventing denominator blowup
    during multi-step Bayesian updates and compactification checks. -/
def norm (a : Q) : Q :=
  let g := Nat.gcd a.num.natAbs a.den
  if hg : 0 < g then
    ⟨a.num / (g : Int), a.den / g, Nat.div_pos (Nat.le_of_dvd a.den_pos (Nat.gcd_dvd_right _ _)) hg⟩
  else
    a

theorem norm_equiv (a : Q) : norm a ≈q a := by
  unfold norm
  dsimp only
  split
  · rename_i hg
    unfold Equiv
    dsimp only
    have hdvd_num : ((Nat.gcd a.num.natAbs a.den : Nat) : Int) ∣ a.num :=
      Int.ofNat_dvd_left.mpr (Nat.gcd_dvd_left _ _)
    have hdvd_den : Nat.gcd a.num.natAbs a.den ∣ a.den := Nat.gcd_dvd_right _ _
    have hmul_num : (a.num / (Nat.gcd a.num.natAbs a.den : Int)) * (Nat.gcd a.num.natAbs a.den : Int) = a.num :=
      Int.ediv_mul_cancel hdvd_num
    have hmul_den_nat : (a.den / Nat.gcd a.num.natAbs a.den) * Nat.gcd a.num.natAbs a.den = a.den :=
      Nat.div_mul_cancel hdvd_den
    have hmul_den : ((a.den / Nat.gcd a.num.natAbs a.den : Nat) : Int) * (Nat.gcd a.num.natAbs a.den : Int) = (a.den : Int) := by
      rw [← Int.natCast_mul, hmul_den_nat]
    have hg_pos : (0 : Int) < (Nat.gcd a.num.natAbs a.den : Int) := by omega
    have h1 : (a.num / (Nat.gcd a.num.natAbs a.den : Int)) * (a.den : Int) * (Nat.gcd a.num.natAbs a.den : Int) =
              a.num * (a.den : Int) := by
      rw [Int.mul_right_comm, hmul_num]
    have h2 : a.num * ((a.den / Nat.gcd a.num.natAbs a.den : Nat) : Int) * (Nat.gcd a.num.natAbs a.den : Int) =
              a.num * (a.den : Int) := by
      rw [Int.mul_assoc, hmul_den]
    exact Int.eq_of_mul_eq_mul_right (Int.ne_of_gt hg_pos) (h1.trans h2.symm)
  · exact equiv_refl a

/-- Exact multiplicative inverse of a strictly positive rational (`0 < b.num`). -/
def invPos (b : Q) (hb : 0 < b.num) : Q :=
  ⟨(b.den : Int), b.num.natAbs, by omega⟩

theorem invPos_pos (b : Q) (hb : 0 < b.num) : zero <q invPos b hb := by
  simp only [zero, pos_iff, invPos]
  exact den_int_pos b

theorem invPos_nonneg (b : Q) (hb : 0 < b.num) : zero ≤q invPos b hb := by
  simp only [zero, nonneg_iff, invPos]
  exact Int.le_of_lt (den_int_pos b)

theorem mul_invPos (b : Q) (hb : 0 < b.num) : mul b (invPos b hb) ≈q one := by
  simp only [Equiv, mul, invPos, one, ofInt, Int.natCast_mul, Int.natCast_one, Int.mul_one, Int.one_mul]
  have hbn : (b.num.natAbs : Int) = b.num := by omega
  rw [hbn]
  exact Int.mul_comm b.num (b.den : Int)

/-- Exact division by a strictly positive rational (`0 < b.num`), normalized via GCD. -/
def divPos (a b : Q) (hb : 0 < b.num) : Q :=
  norm (mul a (invPos b hb))

/-- Safe total rational division returning `zero` when `b = 0`. -/
def divSafe (a b : Q) : Q :=
  if hpos : 0 < b.num then
    divPos a b hpos
  else if hneg : b.num < 0 then
    neg (divPos a (neg b) (by simp [neg]; omega))
  else
    zero

theorem divSafe_of_pos (a b : Q) (hb : 0 < b.num) :
    divSafe a b = divPos a b hb := by
  unfold divSafe
  simp [hb]

/-- Sum of a list of exact rationals (GCD-normalized at each step). -/
def sum : List Q → Q
  | [] => zero
  | x :: xs => norm (add x (sum xs))

theorem add_comm (a b : Q) : add a b ≈q add b a := by
  simp only [Equiv, add]
  rw [Int.add_comm, Nat.mul_comm]

theorem add_assoc (a b c : Q) : add (add a b) c ≈q add a (add b c) := by
  simp only [Equiv, add, Int.natCast_mul, Int.add_mul]
  have t1 : a.num * (b.den : Int) * (c.den : Int) * ((a.den : Int) * ((b.den : Int) * (c.den : Int))) =
            a.num * ((b.den : Int) * (c.den : Int)) * ((a.den : Int) * (b.den : Int) * (c.den : Int)) := by ac_rfl
  have t2 : b.num * (a.den : Int) * (c.den : Int) * ((a.den : Int) * ((b.den : Int) * (c.den : Int))) =
            b.num * (c.den : Int) * (a.den : Int) * ((a.den : Int) * (b.den : Int) * (c.den : Int)) := by ac_rfl
  have t3 : c.num * ((a.den : Int) * (b.den : Int)) * ((a.den : Int) * ((b.den : Int) * (c.den : Int))) =
            c.num * (b.den : Int) * (a.den : Int) * ((a.den : Int) * (b.den : Int) * (c.den : Int)) := by ac_rfl
  omega

theorem mul_comm (a b : Q) : mul a b ≈q mul b a := by
  simp only [Equiv, mul]
  rw [Int.mul_comm a.num b.num, Nat.mul_comm a.den b.den]

theorem mul_assoc (a b c : Q) : mul (mul a b) c ≈q mul a (mul b c) := by
  simp only [Equiv, mul, Int.natCast_mul]
  ac_rfl

theorem add_zero_right (a : Q) : add a zero ≈q a := by
  simp only [Equiv, add, zero, ofInt]; simp

theorem add_zero_left (a : Q) : add zero a ≈q a := by
  simp only [Equiv, add, zero, ofInt]; simp

theorem mul_one_right (a : Q) : mul a one ≈q a := by
  simp only [Equiv, mul, one, ofInt]; simp

theorem mul_one_left (a : Q) : mul one a ≈q a := by
  simp only [Equiv, mul, one, ofInt]; simp

theorem mul_zero_right (a : Q) : mul a zero ≈q zero := by
  simp only [Equiv, mul, zero, ofInt]; simp

theorem mul_zero_left (a : Q) : mul zero a ≈q zero := by
  simp only [Equiv, mul, zero, ofInt]; simp

theorem sub_self (a : Q) : sub a a ≈q zero := by
  simp only [Equiv, sub, add, neg, zero, ofInt]
  rw [Int.neg_mul]; omega

theorem add_equiv_congr {a1 a2 b1 b2 : Q} (ha : a1 ≈q a2) (hb : b1 ≈q b2) :
    add a1 b1 ≈q add a2 b2 := by
  simp only [Equiv, add, Int.natCast_mul, Int.add_mul] at ha hb ⊢
  have t1 : a1.num * (b1.den : Int) * ((a2.den : Int) * (b2.den : Int)) =
            a2.num * (b2.den : Int) * ((a1.den : Int) * (b1.den : Int)) := by
    calc a1.num * (b1.den : Int) * ((a2.den : Int) * (b2.den : Int))
        = (a1.num * (a2.den : Int)) * ((b1.den : Int) * (b2.den : Int)) := by ac_rfl
      _ = (a2.num * (a1.den : Int)) * ((b1.den : Int) * (b2.den : Int)) := by rw [ha]
      _ = a2.num * (b2.den : Int) * ((a1.den : Int) * (b1.den : Int)) := by ac_rfl
  have t2 : b1.num * (a1.den : Int) * ((a2.den : Int) * (b2.den : Int)) =
            b2.num * (a2.den : Int) * ((a1.den : Int) * (b1.den : Int)) := by
    calc b1.num * (a1.den : Int) * ((a2.den : Int) * (b2.den : Int))
        = (b1.num * (b2.den : Int)) * ((a1.den : Int) * (a2.den : Int)) := by ac_rfl
      _ = (b2.num * (b1.den : Int)) * ((a1.den : Int) * (a2.den : Int)) := by rw [hb]
      _ = b2.num * (a2.den : Int) * ((a1.den : Int) * (b1.den : Int)) := by ac_rfl
  omega

theorem mul_equiv_congr {a1 a2 b1 b2 : Q} (ha : a1 ≈q a2) (hb : b1 ≈q b2) :
    mul a1 b1 ≈q mul a2 b2 := by
  simp only [Equiv, mul, Int.natCast_mul] at ha hb ⊢
  calc a1.num * b1.num * ((a2.den : Int) * (b2.den : Int))
      = (a1.num * (a2.den : Int)) * (b1.num * (b2.den : Int)) := by ac_rfl
    _ = (a2.num * (a1.den : Int)) * (b2.num * (b1.den : Int)) := by rw [ha, hb]
    _ = a2.num * b2.num * ((a1.den : Int) * (b1.den : Int)) := by ac_rfl

theorem neg_equiv_congr {a b : Q} (h : a ≈q b) : neg a ≈q neg b := by
  simp only [Equiv, neg] at h ⊢
  rw [Int.neg_mul, Int.neg_mul, h]

theorem sub_equiv_congr {a1 a2 b1 b2 : Q} (ha : a1 ≈q a2) (hb : b1 ≈q b2) :
    sub a1 b1 ≈q sub a2 b2 :=
  add_equiv_congr ha (neg_equiv_congr hb)

theorem abs_equiv_congr {a b : Q} (h : a ≈q b) : abs a ≈q abs b := by
  simp only [Equiv, abs] at h ⊢
  have h1 : iabs (a.num * (b.den : Int)) = iabs (b.num * (a.den : Int)) := congrArg iabs h
  rw [iabs_mul, iabs_mul] at h1
  have hda : iabs (a.den : Int) = (a.den : Int) := by unfold iabs; split <;> omega
  have hdb : iabs (b.den : Int) = (b.den : Int) := by unfold iabs; split <;> omega
  rw [hda, hdb] at h1
  exact h1

theorem divPos_equiv_mul_invPos (a b : Q) (hb : 0 < b.num) :
    divPos a b hb ≈q mul a (invPos b hb) :=
  norm_equiv (mul a (invPos b hb))

theorem divPos_mul_cancel {a b : Q} (hb : 0 < b.num) :
    mul (divPos a b hb) b ≈q a := by
  have h1 := mul_equiv_congr (divPos_equiv_mul_invPos a b hb) (equiv_refl b)
  have h2 := mul_assoc a (invPos b hb) b
  have h3 := mul_equiv_congr (equiv_refl a) (equiv_trans (mul_comm (invPos b hb) b) (mul_invPos b hb))
  exact equiv_trans h1 (equiv_trans h2 (equiv_trans h3 (mul_one_right a)))

theorem invPos_equiv_congr {a b : Q} (ha : 0 < a.num) (hb : 0 < b.num) (hab : a ≈q b) :
    invPos a ha ≈q invPos b hb := by
  simp only [Equiv, invPos] at hab ⊢
  have han : (a.num.natAbs : Int) = a.num := by omega
  have hbn : (b.num.natAbs : Int) = b.num := by omega
  rw [han, hbn]
  calc (a.den : Int) * b.num = b.num * (a.den : Int) := Int.mul_comm _ _
    _ = a.num * (b.den : Int) := hab.symm
    _ = (b.den : Int) * a.num := Int.mul_comm _ _

theorem divPos_equiv_congr {a1 a2 b1 b2 : Q} (hb1 : 0 < b1.num) (hb2 : 0 < b2.num)
    (ha : a1 ≈q a2) (hb : b1 ≈q b2) :
    divPos a1 b1 hb1 ≈q divPos a2 b2 hb2 :=
  equiv_trans (divPos_equiv_mul_invPos a1 b1 hb1)
    (equiv_trans (mul_equiv_congr ha (invPos_equiv_congr hb1 hb2 hb))
                 (equiv_symm (divPos_equiv_mul_invPos a2 b2 hb2)))

theorem le_of_equiv {a b : Q} (h : a ≈q b) : a ≤q b := by
  unfold Le; unfold Equiv at h; omega

theorem le_antisymm_equiv {a b : Q} (h1 : a ≤q b) (h2 : b ≤q a) : a ≈q b := by
  unfold Le at h1 h2; unfold Equiv; omega

theorem le_congr {a1 a2 b1 b2 : Q} (ha : a1 ≈q a2) (hb : b1 ≈q b2) (hle : a1 ≤q b1) :
    a2 ≤q b2 :=
  le_trans (le_of_equiv (equiv_symm ha)) (le_trans hle (le_of_equiv hb))

theorem lt_congr {a1 a2 b1 b2 : Q} (ha : a1 ≈q a2) (hb : b1 ≈q b2) (hlt : a1 <q b1) :
    a2 <q b2 := by
  unfold Lt at hlt ⊢
  unfold Equiv at ha hb
  have hpos : (0 : Int) < (a1.den : Int) * (b1.den : Int) :=
    Int.mul_pos (den_int_pos a1) (den_int_pos b1)
  have hpos2 : (0 : Int) < (a2.den : Int) * (b2.den : Int) :=
    Int.mul_pos (den_int_pos a2) (den_int_pos b2)
  have step1 : a2.num * (b2.den : Int) * ((a1.den : Int) * (b1.den : Int)) =
               a1.num * (b1.den : Int) * ((a2.den : Int) * (b2.den : Int)) := by
    calc a2.num * (b2.den : Int) * ((a1.den : Int) * (b1.den : Int))
        = (a2.num * (a1.den : Int)) * ((b2.den : Int) * (b1.den : Int)) := by ac_rfl
      _ = (a1.num * (a2.den : Int)) * ((b2.den : Int) * (b1.den : Int)) := by rw [← ha]
      _ = a1.num * (b1.den : Int) * ((a2.den : Int) * (b2.den : Int)) := by ac_rfl
  have step2 : b2.num * (a2.den : Int) * ((a1.den : Int) * (b1.den : Int)) =
               b1.num * (a1.den : Int) * ((a2.den : Int) * (b2.den : Int)) := by
    calc b2.num * (a2.den : Int) * ((a1.den : Int) * (b1.den : Int))
        = (b2.num * (b1.den : Int)) * ((a2.den : Int) * (a1.den : Int)) := by ac_rfl
      _ = (b1.num * (b2.den : Int)) * ((a2.den : Int) * (a1.den : Int)) := by rw [← hb]
      _ = b1.num * (a1.den : Int) * ((a2.den : Int) * (b2.den : Int)) := by ac_rfl
  have hmul := Int.mul_lt_mul_of_pos_right hlt hpos2
  rw [← step1, ← step2] at hmul
  exact Int.lt_of_mul_lt_mul_right hmul (Int.le_of_lt hpos)

theorem add_le_add {a1 a2 b1 b2 : Q} (ha : a1 ≤q a2) (hb : b1 ≤q b2) :
    add a1 b1 ≤q add a2 b2 := by
  simp only [Le, add, Int.natCast_mul, Int.add_mul] at ha hb ⊢
  have hb12 : (0 : Int) ≤ (b1.den : Int) * (b2.den : Int) :=
    Int.mul_nonneg (Int.le_of_lt (den_int_pos b1)) (Int.le_of_lt (den_int_pos b2))
  have ha12 : (0 : Int) ≤ (a1.den : Int) * (a2.den : Int) :=
    Int.mul_nonneg (Int.le_of_lt (den_int_pos a1)) (Int.le_of_lt (den_int_pos a2))
  have t1 : a1.num * (b1.den : Int) * ((a2.den : Int) * (b2.den : Int)) ≤
            a2.num * (b2.den : Int) * ((a1.den : Int) * (b1.den : Int)) := by
    have h := Int.mul_le_mul_of_nonneg_right ha hb12
    have l1 : a1.num * (b1.den : Int) * ((a2.den : Int) * (b2.den : Int)) =
              (a1.num * (a2.den : Int)) * ((b1.den : Int) * (b2.den : Int)) := by ac_rfl
    have r1 : a2.num * (b2.den : Int) * ((a1.den : Int) * (b1.den : Int)) =
              (a2.num * (a1.den : Int)) * ((b1.den : Int) * (b2.den : Int)) := by ac_rfl
    rw [l1, r1]; exact h
  have t2 : b1.num * (a1.den : Int) * ((a2.den : Int) * (b2.den : Int)) ≤
            b2.num * (a2.den : Int) * ((a1.den : Int) * (b1.den : Int)) := by
    have h := Int.mul_le_mul_of_nonneg_right hb ha12
    have l2 : b1.num * (a1.den : Int) * ((a2.den : Int) * (b2.den : Int)) =
              (b1.num * (b2.den : Int)) * ((a1.den : Int) * (a2.den : Int)) := by ac_rfl
    have r2 : b2.num * (a2.den : Int) * ((a1.den : Int) * (b1.den : Int)) =
              (b2.num * (b1.den : Int)) * ((a1.den : Int) * (a2.den : Int)) := by ac_rfl
    rw [l2, r2]; exact h
  omega

theorem add_nonneg {a b : Q} (ha : zero ≤q a) (hb : zero ≤q b) : zero ≤q add a b :=
  le_congr (equiv_symm (add_zero_left zero)) (equiv_refl _) (add_le_add ha hb)

theorem mul_le_mul_of_nonneg_left {a b c : Q} (hc : zero ≤q c) (hab : a ≤q b) :
    mul c a ≤q mul c b := by
  simp only [Le, mul, Int.natCast_mul] at hab ⊢
  rw [zero, nonneg_iff] at hc
  have hcc : (0 : Int) ≤ c.num * (c.den : Int) :=
    Int.mul_nonneg hc (Int.le_of_lt (den_int_pos c))
  have h := Int.mul_le_mul_of_nonneg_left hab hcc
  have l : c.num * a.num * ((c.den : Int) * (b.den : Int)) =
           c.num * (c.den : Int) * (a.num * (b.den : Int)) := by ac_rfl
  have r : c.num * b.num * ((c.den : Int) * (a.den : Int)) =
           c.num * (c.den : Int) * (b.num * (a.den : Int)) := by ac_rfl
  rw [l, r]; exact h

theorem mul_le_mul_of_nonneg_right {a b c : Q} (hc : zero ≤q c) (hab : a ≤q b) :
    mul a c ≤q mul b c :=
  le_congr (mul_comm c a) (mul_comm c b) (mul_le_mul_of_nonneg_left hc hab)

theorem mul_add_left (a b c : Q) : mul a (add b c) ≈q add (mul a b) (mul a c) := by
  simp only [Equiv, mul, add, Int.natCast_mul, Int.mul_add, Int.add_mul]
  have t1 : a.num * (b.num * (c.den : Int)) * ((a.den : Int) * (b.den : Int) * ((a.den : Int) * (c.den : Int))) =
            a.num * b.num * ((a.den : Int) * (c.den : Int)) * ((a.den : Int) * ((b.den : Int) * (c.den : Int))) := by ac_rfl
  have t2 : a.num * (c.num * (b.den : Int)) * ((a.den : Int) * (b.den : Int) * ((a.den : Int) * (c.den : Int))) =
            a.num * c.num * ((a.den : Int) * (b.den : Int)) * ((a.den : Int) * ((b.den : Int) * (c.den : Int))) := by ac_rfl
  omega

theorem mul_add_right (a b c : Q) : mul (add a b) c ≈q add (mul a c) (mul b c) :=
  equiv_trans (mul_comm (add a b) c)
    (equiv_trans (mul_add_left c a b) (add_equiv_congr (mul_comm c a) (mul_comm c b)))

theorem mul_sub_left (a b c : Q) : mul a (sub b c) ≈q sub (mul a b) (mul a c) := by
  unfold sub
  have h1 := mul_add_left a b (neg c)
  have hneg : mul a (neg c) ≈q neg (mul a c) := by
    simp only [Equiv, mul, neg]; rw [Int.mul_neg]
  exact equiv_trans h1 (add_equiv_congr (equiv_refl _) hneg)

theorem mul_sub_right (a b c : Q) : mul (sub a b) c ≈q sub (mul a c) (mul b c) :=
  equiv_trans (mul_comm (sub a b) c)
    (equiv_trans (mul_sub_left c a b) (sub_equiv_congr (mul_comm c a) (mul_comm c b)))

theorem abs_nonneg (a : Q) : zero ≤q abs a := by
  rw [zero, nonneg_iff]; exact iabs_nonneg a.num

theorem abs_of_nonneg {a : Q} (h : zero ≤q a) : abs a ≈q a := by
  rw [zero, nonneg_iff] at h
  simp only [Equiv, abs, iabs, h, ↓reduceIte]

theorem abs_sub_comm (a b : Q) : abs (sub a b) ≈q abs (sub b a) := by
  simp only [Equiv, abs, sub, add, neg]
  rw [Int.neg_mul, Int.neg_mul, Nat.mul_comm a.den b.den]
  have h : a.num * (b.den : Int) + -(b.num * (a.den : Int)) =
           -(b.num * (a.den : Int) + -(a.num * (b.den : Int))) := by omega
  rw [h, iabs_neg]

theorem abs_add_le (a b : Q) : abs (add a b) ≤q add (abs a) (abs b) := by
  simp only [Le, abs, add]
  have h1 : iabs (a.num * (b.den : Int) + b.num * (a.den : Int)) ≤
            iabs (a.num * (b.den : Int)) + iabs (b.num * (a.den : Int)) := iabs_add_le _ _
  rw [iabs_mul, iabs_mul] at h1
  have ha : iabs (a.den : Int) = (a.den : Int) := by unfold iabs; split <;> omega
  have hb : iabs (b.den : Int) = (b.den : Int) := by unfold iabs; split <;> omega
  rw [ha, hb] at h1
  exact Int.mul_le_mul_of_nonneg_right h1 (Int.natCast_nonneg _)

theorem abs_mul (a b : Q) : abs (mul a b) ≈q mul (abs a) (abs b) := by
  simp only [Equiv, abs, mul]; rw [iabs_mul]

theorem sub_le_abs_sub (a b : Q) : sub a b ≤q abs (sub a b) := by
  simp only [Le, abs, sub, add, neg]
  exact Int.mul_le_mul_of_nonneg_right (le_iabs _) (Int.natCast_nonneg _)

theorem le_add_abs_sub (a b : Q) : a ≤q add b (abs (sub a b)) := by
  simp only [Le, add, abs, sub, neg, Int.natCast_mul]
  have hda : (0 : Int) < (a.den : Int) := den_int_pos a
  have hdb : (0 : Int) < (b.den : Int) := den_int_pos b
  have h1 : a.num * (b.den : Int) - b.num * (a.den : Int) ≤
            iabs (a.num * (b.den : Int) + -(b.num * (a.den : Int))) := by
    have h := le_iabs (a.num * (b.den : Int) + -(b.num * (a.den : Int)))
    omega
  have h2 := Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt hdb)
  have hl : a.num * ((b.den : Int) * ((a.den : Int) * (b.den : Int))) =
            a.num * (b.den : Int) * (b.den : Int) * (a.den : Int) := by ac_rfl
  have hr : (b.num * ((a.den : Int) * (b.den : Int)) +
             iabs (a.num * (b.den : Int) + (-b.num) * (a.den : Int)) * (b.den : Int)) * (a.den : Int) =
            (b.num * (a.den : Int) * (b.den : Int) +
             iabs (a.num * (b.den : Int) + -(b.num * (a.den : Int))) * (b.den : Int)) * (a.den : Int) := by
    rw [Int.neg_mul, Int.mul_assoc b.num]
  rw [hl, hr]
  have h3 : a.num * (b.den : Int) * (b.den : Int) ≤
            b.num * (a.den : Int) * (b.den : Int) +
            iabs (a.num * (b.den : Int) + -(b.num * (a.den : Int))) * (b.den : Int) := by
    rw [Int.sub_mul] at h2; omega
  exact Int.mul_le_mul_of_nonneg_right h3 (Int.le_of_lt hda)

theorem abs_sub_le_of_bounds {a b e : Q}
    (h1 : a ≤q add b e) (h2 : b ≤q add a e) : abs (sub a b) ≤q e := by
  simp only [Le, abs, sub, add, neg, Int.natCast_mul] at h1 h2 ⊢
  rw [Int.neg_mul]
  have h1' : (a.num * (b.den : Int) - b.num * (a.den : Int)) * (e.den : Int) ≤
             e.num * ((a.den : Int) * (b.den : Int)) := by
    have e1 : a.num * ((b.den : Int) * (e.den : Int)) = a.num * (b.den : Int) * (e.den : Int) := by ac_rfl
    have e2 : (b.num * (e.den : Int) + e.num * (b.den : Int)) * (a.den : Int) =
              b.num * (a.den : Int) * (e.den : Int) + e.num * ((a.den : Int) * (b.den : Int)) := by
      rw [Int.add_mul]
      have p1 : b.num * (e.den : Int) * (a.den : Int) = b.num * (a.den : Int) * (e.den : Int) := by ac_rfl
      have p2 : e.num * (b.den : Int) * (a.den : Int) = e.num * ((a.den : Int) * (b.den : Int)) := by ac_rfl
      rw [p1, p2]
    rw [e1, e2] at h1
    rw [Int.sub_mul]; omega
  have h2' : (b.num * (a.den : Int) - a.num * (b.den : Int)) * (e.den : Int) ≤
             e.num * ((a.den : Int) * (b.den : Int)) := by
    have e1 : b.num * ((a.den : Int) * (e.den : Int)) = b.num * (a.den : Int) * (e.den : Int) := by ac_rfl
    have e2 : (a.num * (e.den : Int) + e.num * (a.den : Int)) * (b.den : Int) =
              a.num * (b.den : Int) * (e.den : Int) + e.num * ((a.den : Int) * (b.den : Int)) := by
      rw [Int.add_mul]
      have p1 : a.num * (e.den : Int) * (b.den : Int) = a.num * (b.den : Int) * (e.den : Int) := by ac_rfl
      have p2 : e.num * (a.den : Int) * (b.den : Int) = e.num * ((a.den : Int) * (b.den : Int)) := by ac_rfl
      rw [p1, p2]
    rw [e1, e2] at h2
    rw [Int.sub_mul]; omega
  unfold iabs
  split
  · rw [Int.add_mul, Int.neg_mul]
    rw [Int.sub_mul] at h1'; omega
  · have hneg : -(a.num * (b.den : Int) + -(b.num * (a.den : Int))) =
                b.num * (a.den : Int) - a.num * (b.den : Int) := by omega
    rw [hneg]; exact h2'

theorem abs_sub_triangle (a b c : Q) :
    abs (sub a c) ≤q add (abs (sub a b)) (abs (sub b c)) := by
  have h1 : a ≤q add b (abs (sub a b)) := le_add_abs_sub a b
  have h2 : b ≤q add c (abs (sub b c)) := le_add_abs_sub b c
  have h3 : c ≤q add b (abs (sub c b)) := le_add_abs_sub c b
  have h4 : b ≤q add a (abs (sub b a)) := le_add_abs_sub b a
  have h_ac : a ≤q add c (add (abs (sub a b)) (abs (sub b c))) := by
    have step := le_trans h1 (add_le_add h2 (le_refl _))
    have heq : add (add c (abs (sub b c))) (abs (sub a b)) ≈q
               add c (add (abs (sub a b)) (abs (sub b c))) :=
      equiv_trans (add_assoc c (abs (sub b c)) (abs (sub a b)))
                  (add_equiv_congr (equiv_refl c) (add_comm _ _))
    exact le_trans step (le_of_equiv heq)
  have h_ca : c ≤q add a (add (abs (sub a b)) (abs (sub b c))) := by
    have h3' : c ≤q add b (abs (sub b c)) :=
      le_trans h3 (le_of_equiv (add_equiv_congr (equiv_refl _) (abs_sub_comm c b)))
    have h4' : b ≤q add a (abs (sub a b)) :=
      le_trans h4 (le_of_equiv (add_equiv_congr (equiv_refl _) (abs_sub_comm b a)))
    have step := le_trans h3' (add_le_add h4' (le_refl _))
    exact le_trans step (le_of_equiv (add_assoc a (abs (sub a b)) (abs (sub b c))))
  exact abs_sub_le_of_bounds h_ac h_ca

theorem sum_nonneg {xs : List Q} (h : ∀ x ∈ xs, zero ≤q x) : zero ≤q sum xs := by
  induction xs with
  | nil => exact le_refl zero
  | cons hd tl ih =>
    unfold sum
    have hhd : zero ≤q hd := h hd (List.mem_cons_self ..)
    have htl : zero ≤q sum tl := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
    exact le_congr (equiv_refl _) (equiv_symm (norm_equiv _)) (add_nonneg hhd htl)

theorem sum_le_sum {xs ys : List Q} (hlen : xs.length = ys.length)
    (hle : ∀ i (h1 : i < xs.length) (h2 : i < ys.length), xs[i] ≤q ys[i]) :
    sum xs ≤q sum ys := by
  induction xs generalizing ys with
  | nil =>
    cases ys with
    | nil => exact le_refl _
    | cons _ _ => simp at hlen
  | cons x xt ih =>
    cases ys with
    | nil => simp at hlen
    | cons y yt =>
      simp only [List.length_cons, Nat.succ.injEq] at hlen
      unfold sum
      have h0 : x ≤q y := hle 0 (by simp) (by simp)
      have htl : sum xt ≤q sum yt := ih hlen (fun i hi1 hi2 =>
        hle (i + 1) (Nat.succ_lt_succ hi1) (Nat.succ_lt_succ hi2))
      exact le_congr (equiv_symm (norm_equiv _)) (equiv_symm (norm_equiv _)) (add_le_add h0 htl)

theorem sum_equiv_congr {xs ys : List Q} (hlen : xs.length = ys.length)
    (heq : ∀ i (h1 : i < xs.length) (h2 : i < ys.length), xs[i] ≈q ys[i]) :
    sum xs ≈q sum ys := by
  induction xs generalizing ys with
  | nil =>
    cases ys with
    | nil => exact equiv_refl _
    | cons _ _ => simp at hlen
  | cons x xt ih =>
    cases ys with
    | nil => simp at hlen
    | cons y yt =>
      simp only [List.length_cons, Nat.succ.injEq] at hlen
      unfold sum
      have h0 : x ≈q y := heq 0 (by simp) (by simp)
      have htl : sum xt ≈q sum yt := ih hlen (fun i hi1 hi2 =>
        heq (i + 1) (Nat.succ_lt_succ hi1) (Nat.succ_lt_succ hi2))
      exact equiv_trans (norm_equiv _) (equiv_trans (add_equiv_congr h0 htl) (equiv_symm (norm_equiv _)))

theorem sum_mul_left (c : Q) (xs : List Q) :
    sum (xs.map (mul c)) ≈q mul c (sum xs) := by
  induction xs with
  | nil =>
    simp only [List.map_nil, sum]
    exact equiv_symm (mul_zero_right c)
  | cons x xt ih =>
    simp only [List.map_cons, sum]
    have h1 := norm_equiv (add (mul c x) (sum (xt.map (mul c))))
    have h2 := add_equiv_congr (equiv_refl (mul c x)) ih
    have h3 := equiv_symm (mul_add_left c x (sum xt))
    have h4 := mul_equiv_congr (equiv_refl c) (equiv_symm (norm_equiv (add x (sum xt))))
    exact equiv_trans h1 (equiv_trans h2 (equiv_trans h3 h4))

theorem sum_mul_right (xs : List Q) (c : Q) :
    sum (xs.map (fun x => mul x c)) ≈q mul (sum xs) c := by
  have hm : sum (xs.map (fun x => mul x c)) ≈q sum (xs.map (mul c)) := by
    apply sum_equiv_congr (by simp)
    intro i h1 h2
    simp only [List.getElem_map]
    exact mul_comm _ _
  exact equiv_trans hm (equiv_trans (sum_mul_left c xs) (mul_comm c (sum xs)))

theorem sum_add_map {α : Type} (xs : List α) (f g : α → Q) :
    sum (xs.map (fun a => add (f a) (g a))) ≈q add (sum (xs.map f)) (sum (xs.map g)) := by
  induction xs with
  | nil =>
    simp only [List.map_nil, sum]
    exact equiv_symm (add_zero_left zero)
  | cons hd tl ih =>
    simp only [List.map_cons, sum]
    have h1 := norm_equiv (add (add (f hd) (g hd)) (sum (tl.map (fun a => add (f a) (g a)))))
    have h2 := add_equiv_congr (equiv_refl (add (f hd) (g hd))) ih
    -- (f hd + g hd) + (Sf + Sg) ≈ (f hd + Sf) + (g hd + Sg)
    have hrearr : ∀ u v x y : Q, add (add u v) (add x y) ≈q add (add u x) (add v y) := by
      intro u v x y
      have e1 := add_assoc u v (add x y)
      have e2 := add_equiv_congr (equiv_refl u)
        (equiv_trans (equiv_symm (add_assoc v x y))
          (equiv_trans (add_equiv_congr (add_comm v x) (equiv_refl y))
                       (add_assoc x v y)))
      have e3 := equiv_symm (add_assoc u x (add v y))
      exact equiv_trans e1 (equiv_trans e2 e3)
    have h3 := hrearr (f hd) (g hd) (sum (tl.map f)) (sum (tl.map g))
    have h4 := add_equiv_congr (equiv_symm (norm_equiv (add (f hd) (sum (tl.map f)))))
                               (equiv_symm (norm_equiv (add (g hd) (sum (tl.map g)))))
    exact equiv_trans h1 (equiv_trans h2 (equiv_trans h3 h4))

theorem sum_sub_map {α : Type} (xs : List α) (f g : α → Q) :
    sum (xs.map (fun a => sub (f a) (g a))) ≈q sub (sum (xs.map f)) (sum (xs.map g)) := by
  have hneg : ∀ ys : List Q, sum (ys.map neg) ≈q neg (sum ys) := by
    intro ys
    induction ys with
    | nil => simp [sum, Equiv, neg, zero, ofInt]
    | cons y yt ih =>
      simp only [List.map_cons, sum]
      have h1 := norm_equiv (add (neg y) (sum (yt.map neg)))
      have h2 := add_equiv_congr (equiv_refl (neg y)) ih
      have h3 : add (neg y) (neg (sum yt)) ≈q neg (add y (sum yt)) := by
        simp only [Equiv, add, neg]; rw [Int.neg_mul, Int.neg_mul, Int.neg_add]
      have h4 := neg_equiv_congr (equiv_symm (norm_equiv (add y (sum yt))))
      exact equiv_trans h1 (equiv_trans h2 (equiv_trans h3 h4))
  have hmap : xs.map (fun a => sub (f a) (g a)) = xs.map (fun a => add (f a) (neg (g a))) := rfl
  rw [hmap]
  have h1 := sum_add_map xs f (fun a => neg (g a))
  have h2 : xs.map (fun a => neg (g a)) = (xs.map g).map neg := by rw [List.map_map]; rfl
  rw [h2] at h1
  exact equiv_trans h1 (add_equiv_congr (equiv_refl _) (hneg (xs.map g)))

theorem abs_sum_le_sum_abs (xs : List Q) :
    abs (sum xs) ≤q sum (xs.map abs) := by
  induction xs with
  | nil => simp [sum, Le, abs, zero, ofInt, iabs]
  | cons x xt ih =>
    simp only [List.map_cons, sum]
    have h1 := abs_equiv_congr (norm_equiv (add x (sum xt)))
    have h2 := abs_add_le x (sum xt)
    have h3 := add_le_add (le_refl (abs x)) ih
    exact le_congr (equiv_symm h1) (equiv_symm (norm_equiv _)) (le_trans h2 h3)

theorem mem_le_sum_of_nonneg {xs : List Q} (hnn : ∀ x ∈ xs, zero ≤q x) {x : Q} (hx : x ∈ xs) :
    x ≤q sum xs := by
  induction xs with
  | nil => cases hx
  | cons hd tl ih =>
    unfold sum
    have hhd : zero ≤q hd := hnn hd (List.mem_cons_self ..)
    have htl : zero ≤q sum tl := sum_nonneg (fun y hy => hnn y (List.mem_cons_of_mem _ hy))
    rcases List.mem_cons.mp hx with rfl | hmem
    · have hle : add x zero ≤q add x (sum tl) := add_le_add (le_refl x) htl
      exact le_congr (add_zero_right x) (equiv_symm (norm_equiv _)) hle
    · have ih' := ih (fun y hy => hnn y (List.mem_cons_of_mem _ hy)) hmem
      have hle : add zero x ≤q add hd (sum tl) := add_le_add hhd ih'
      exact le_congr (add_zero_left x) (equiv_symm (norm_equiv _)) hle

theorem sum_zero_map {α : Type} (xs : List α) :
    sum (xs.map (fun _ => zero)) ≈q zero := by
  induction xs with
  | nil => exact equiv_refl zero
  | cons _ tl ih =>
    simp only [List.map_cons, sum]
    exact equiv_trans (norm_equiv _) (equiv_trans (add_equiv_congr (equiv_refl zero) ih) (add_zero_left zero))

end Q

end StoryworldLean
