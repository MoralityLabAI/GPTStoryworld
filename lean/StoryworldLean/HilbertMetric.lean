/-
  StoryworldLean/HilbertMetric.lean

  Formal Lean 4 model of GPTStoryworld's Hilbert space, weighted inner product,
  Dirac/Clifford metric geometry, L1/L∞ narrative metrics, HG-01 algebraic
  theorems (tensor kernel, 2-generator Clifford anticommutation, inverse
  Voronoi halfspaces, rank obstruction, projection margin), stepwise DAG
  trajectory metric bounds, and the 9D Hilbert pathing basis.

  Every theorem is kernel-verified with zero `sorry` and zero custom axioms.
-/

import StoryworldLean.ExactRat

namespace StoryworldLean

/-! ## Finite-Dimensional Weighted Hilbert Space `Vec d = Fin d → Int` -/

abbrev Vec (d : Nat) := Fin d → Int

/-- Exact finite sum over `Fin d` (transparent, kernel-reducible). -/
def finSum : {d : Nat} → (Fin d → Int) → Int
  | 0, _ => 0
  | _ + 1, f => f ⟨0, Nat.zero_lt_succ _⟩ + finSum (fun i => f i.succ)

theorem finSum_zero {d : Nat} : finSum (fun (_ : Fin d) => (0 : Int)) = 0 := by
  induction d with
  | zero => rfl
  | succ k ih =>
    simp only [finSum, ih, Int.add_zero]

theorem finSum_add {d : Nat} (f g : Fin d → Int) :
    finSum (fun i => f i + g i) = finSum f + finSum g := by
  induction d with
  | zero => rfl
  | succ k ih =>
    simp only [finSum]
    rw [ih]
    omega

theorem finSum_sub {d : Nat} (f g : Fin d → Int) :
    finSum (fun i => f i - g i) = finSum f - finSum g := by
  induction d with
  | zero => rfl
  | succ k ih =>
    simp only [finSum]
    rw [ih]
    omega

theorem finSum_neg {d : Nat} (f : Fin d → Int) :
    finSum (fun i => -f i) = -finSum f := by
  induction d with
  | zero => rfl
  | succ k ih =>
    simp only [finSum]
    rw [ih]
    omega

theorem finSum_const_mul {d : Nat} (c : Int) (f : Fin d → Int) :
    finSum (fun i => c * f i) = c * finSum f := by
  induction d with
  | zero =>
    simp [finSum]
  | succ k ih =>
    simp only [finSum]
    rw [ih, Int.mul_add]

theorem finSum_mul_const {d : Nat} (f : Fin d → Int) (c : Int) :
    finSum (fun i => f i * c) = finSum f * c := by
  induction d with
  | zero =>
    simp [finSum]
  | succ k ih =>
    simp only [finSum]
    rw [ih, Int.add_mul]

theorem finSum_const {d : Nat} (c : Int) :
    finSum (fun (_ : Fin d) => c) = (d : Int) * c := by
  induction d with
  | zero => simp [finSum]
  | succ k ih =>
    simp only [finSum]
    rw [ih]
    have h : ((k + 1 : Nat) : Int) = (k : Int) + 1 := by omega
    rw [h, Int.add_mul, Int.one_mul, Int.add_comm]

theorem finSum_congr {d : Nat} {f g : Fin d → Int} (h : ∀ i, f i = g i) :
    finSum f = finSum g := by
  induction d with
  | zero => rfl
  | succ k ih =>
    simp only [finSum]
    rw [h ⟨0, Nat.zero_lt_succ _⟩, ih (fun i => h i.succ)]

theorem finSum_le {d : Nat} {f g : Fin d → Int} (h : ∀ i, f i ≤ g i) :
    finSum f ≤ finSum g := by
  induction d with
  | zero => exact Int.le_refl 0
  | succ k ih =>
    simp only [finSum]
    exact Int.add_le_add (h ⟨0, Nat.zero_lt_succ _⟩) (ih (fun i => h i.succ))

theorem finSum_nonneg {d : Nat} {f : Fin d → Int} (h : ∀ i, 0 ≤ f i) :
    0 ≤ finSum f := by
  have hz : finSum (fun (_ : Fin d) => (0 : Int)) = 0 := finSum_zero
  rw [← hz]
  exact finSum_le h

theorem finSum_eq_zero_of_nonneg {d : Nat} {f : Fin d → Int}
    (hnn : ∀ i, 0 ≤ f i) (hz : finSum f = 0) : ∀ i, f i = 0 := by
  induction d with
  | zero => intro i; exact Fin.elim0 i
  | succ k ih =>
    simp only [finSum] at hz
    have h0 : 0 ≤ f ⟨0, Nat.zero_lt_succ _⟩ := hnn ⟨0, Nat.zero_lt_succ _⟩
    have hr : 0 ≤ finSum (fun i : Fin k => f i.succ) := finSum_nonneg (fun i => hnn i.succ)
    have hf0 : f ⟨0, Nat.zero_lt_succ _⟩ = 0 := by omega
    have hfr : finSum (fun i : Fin k => f i.succ) = 0 := by omega
    have hrest := ih (fun i => hnn i.succ) hfr
    intro i
    cases i using Fin.cases with
    | zero => exact hf0
    | succ j => exact hrest j

theorem finSum_swap {m n : Nat} (f : Fin m → Fin n → Int) :
    finSum (fun i => finSum (fun j => f i j)) =
    finSum (fun j => finSum (fun i => f i j)) := by
  induction m with
  | zero =>
    simp only [finSum]
    symm
    exact finSum_zero
  | succ k ih =>
    simp only [finSum]
    rw [ih (fun i j => f i.succ j), ← finSum_add]

theorem finSum_le_term {d : Nat} {f : Fin d → Int} (hnn : ∀ i, 0 ≤ f i) (k : Fin d) :
    f k ≤ finSum f := by
  induction d with
  | zero => exact Fin.elim0 k
  | succ m ih =>
    simp only [finSum]
    cases k using Fin.cases with
    | zero =>
      have hr := finSum_nonneg (fun i : Fin m => hnn i.succ)
      change f ⟨0, Nat.zero_lt_succ m⟩ ≤ _
      omega
    | succ j =>
      have h0 := hnn ⟨0, Nat.zero_lt_succ _⟩
      have hrec := ih (fun i => hnn i.succ) j
      omega

/-- Exact finite maximum of nonnegative terms over `Fin d`. -/
def finMaxNonneg : {d : Nat} → (Fin d → Int) → Int
  | 0, _ => 0
  | _ + 1, f =>
    let a := f ⟨0, Nat.zero_lt_succ _⟩
    let b := finMaxNonneg (fun i => f i.succ)
    if a ≥ b then a else b

theorem finMaxNonneg_nonneg {d : Nat} {f : Fin d → Int} (hnn : ∀ i, 0 ≤ f i) :
    0 ≤ finMaxNonneg f := by
  induction d with
  | zero => exact Int.le_refl 0
  | succ k ih =>
    simp only [finMaxNonneg]
    have h0 := hnn ⟨0, Nat.zero_lt_succ _⟩
    have hr := ih (fun i => hnn i.succ)
    split <;> omega

theorem le_finMaxNonneg {d : Nat} (f : Fin d → Int) (k : Fin d) :
    f k ≤ finMaxNonneg f := by
  induction d with
  | zero => exact Fin.elim0 k
  | succ m ih =>
    simp only [finMaxNonneg]
    cases k using Fin.cases with
    | zero =>
      change f ⟨0, Nat.zero_lt_succ m⟩ ≤ _
      split <;> omega
    | succ j =>
      have hr := ih (fun i => f i.succ) j
      split <;> omega

theorem finMaxNonneg_le {d : Nat} {f : Fin d → Int} {b : Int}
    (hb : 0 ≤ b) (hf : ∀ i, f i ≤ b) : finMaxNonneg f ≤ b := by
  induction d with
  | zero => exact hb
  | succ k ih =>
    simp only [finMaxNonneg]
    have h0 := hf ⟨0, Nat.zero_lt_succ _⟩
    have hr := ih (fun i => hf i.succ)
    split <;> omega

/-! ## Vector Operations -/

def vzero (d : Nat) : Vec d := fun _ => 0
def vadd {d : Nat} (x y : Vec d) : Vec d := fun i => x i + y i
def vsub {d : Nat} (x y : Vec d) : Vec d := fun i => x i - y i
def vneg {d : Nat} (x : Vec d) : Vec d := fun i => -x i
def vsmul {d : Nat} (c : Int) (x : Vec d) : Vec d := fun i => c * x i

/-! ## Weighted Hilbert Space Structure (`⟨x, y⟩_W = ∑ w_i^2 x_i y_i`) -/

/-- Weighted Hilbert inner product using squared axis weights `w_i^2`,
    matching HG-01 / HGW-03 Dirac geometry `⟨W x, W y⟩`. -/
def innerW {d : Nat} (w : Vec d) (x y : Vec d) : Int :=
  finSum (fun i => (w i * w i) * (x i * y i))

/-- Squared weighted Hilbert norm `‖x‖_W^2 = ⟨x, x⟩_W`. -/
def normSqW {d : Nat} (w : Vec d) (x : Vec d) : Int :=
  innerW w x x

/-- Weighted Dirac / Euclidean squared distance `d_D^2(x, y) = ‖x - y‖_W^2`. -/
def diracSq {d : Nat} (w : Vec d) (x y : Vec d) : Int :=
  normSqW w (vsub x y)

/-- Weighted L1 (Manhattan / SweepWeave `Absolute Value`) metric `d_{L1}(x, y) = ∑ |w_i| |x_i - y_i|`. -/
def l1Dist {d : Nat} (w : Vec d) (x y : Vec d) : Int :=
  finSum (fun i => iabs (w i) * iabs (x i - y i))

/-- Weighted L∞ (Chebyshev) metric `d_∞(x, y) = max_i |w_i| |x_i - y_i|`. -/
def linfDist {d : Nat} (w : Vec d) (x y : Vec d) : Int :=
  finMaxNonneg (fun i => iabs (w i) * iabs (x i - y i))

/-- Strictly positive axis weights condition (all coordinates observable/faithful). -/
def PosWeights {d : Nat} (w : Vec d) : Prop := ∀ i, 0 < w i

/-! ### Inner Product & Hilbert Space Axioms -/

theorem innerW_comm {d : Nat} (w x y : Vec d) : innerW w x y = innerW w y x := by
  unfold innerW
  exact finSum_congr (fun i => by rw [Int.mul_comm (x i) (y i)])

theorem innerW_add_left {d : Nat} (w x y z : Vec d) :
    innerW w (vadd x y) z = innerW w x z + innerW w y z := by
  unfold innerW vadd
  rw [← finSum_add]
  exact finSum_congr (fun i => by rw [Int.add_mul, Int.mul_add])

theorem innerW_add_right {d : Nat} (w x y z : Vec d) :
    innerW w x (vadd y z) = innerW w x y + innerW w x z := by
  rw [innerW_comm, innerW_add_left, innerW_comm w y x, innerW_comm w z x]

theorem innerW_sub_left {d : Nat} (w x y z : Vec d) :
    innerW w (vsub x y) z = innerW w x z - innerW w y z := by
  unfold innerW vsub
  rw [← finSum_sub]
  exact finSum_congr (fun i => by rw [Int.sub_mul, Int.mul_sub])

theorem innerW_sub_right {d : Nat} (w x y z : Vec d) :
    innerW w x (vsub y z) = innerW w x y - innerW w x z := by
  rw [innerW_comm, innerW_sub_left, innerW_comm w y x, innerW_comm w z x]

theorem innerW_smul_left {d : Nat} (w : Vec d) (c : Int) (x y : Vec d) :
    innerW w (vsmul c x) y = c * innerW w x y := by
  unfold innerW vsmul
  rw [← finSum_const_mul]
  exact finSum_congr (fun i => by
    calc (w i * w i) * (c * x i * y i)
        = (w i * w i) * (c * (x i * y i)) := by rw [Int.mul_assoc c]
      _ = c * ((w i * w i) * (x i * y i)) := by rw [Int.mul_left_comm])

theorem innerW_smul_right {d : Nat} (w : Vec d) (c : Int) (x y : Vec d) :
    innerW w x (vsmul c y) = c * innerW w x y := by
  rw [innerW_comm, innerW_smul_left, innerW_comm]

theorem normSqW_nonneg {d : Nat} (w x : Vec d) : 0 ≤ normSqW w x := by
  unfold normSqW innerW
  exact finSum_nonneg (fun i => Int.mul_nonneg (sq_nonneg (w i)) (sq_nonneg (x i)))

theorem normSqW_eq_zero_iff {d : Nat} {w : Vec d} (hw : PosWeights w) (x : Vec d) :
    normSqW w x = 0 ↔ x = vzero d := by
  constructor
  · intro h
    unfold normSqW innerW at h
    have hall := finSum_eq_zero_of_nonneg
      (fun i => Int.mul_nonneg (sq_nonneg (w i)) (sq_nonneg (x i))) h
    funext i
    have hi := hall i
    rcases Int.mul_eq_zero.mp hi with hwz | hxz
    · have hwi : w i ≠ 0 := Int.ne_of_gt (hw i)
      exact absurd ((sq_eq_zero_iff (w i)).mp hwz) hwi
    · exact (sq_eq_zero_iff (x i)).mp hxz
  · intro h
    subst h
    unfold normSqW innerW vzero
    simp only [Int.mul_zero]
    exact finSum_zero

/-- **Jordan–von Neumann Parallelogram Law** (defining characterization of Hilbert spaces). -/
theorem parallelogram_law {d : Nat} (w x y : Vec d) :
    normSqW w (vadd x y) + normSqW w (vsub x y) = 2 * normSqW w x + 2 * normSqW w y := by
  unfold normSqW
  rw [innerW_add_left, innerW_add_right, innerW_add_right,
      innerW_sub_left, innerW_sub_right, innerW_sub_right,
      innerW_comm w y x]
  omega

/-- **Polarization Identity** recovering inner product from squared Hilbert norms. -/
theorem polarization_identity {d : Nat} (w x y : Vec d) :
    4 * innerW w x y = normSqW w (vadd x y) - normSqW w (vsub x y) := by
  unfold normSqW
  rw [innerW_add_left, innerW_add_right, innerW_add_right,
      innerW_sub_left, innerW_sub_right, innerW_sub_right,
      innerW_comm w y x]
  omega

/-- **Pythagorean Theorem** for orthogonal vectors in the storyworld Hilbert space. -/
theorem pythagorean_theorem {d : Nat} (w x y : Vec d) (horth : innerW w x y = 0) :
    normSqW w (vadd x y) = normSqW w x + normSqW w y := by
  unfold normSqW
  rw [innerW_add_left, innerW_add_right, innerW_add_right, innerW_comm w y x, horth]
  omega

/-- **Lagrange's Identity** for weighted finite-dimensional Hilbert spaces:
    `2 * (‖x‖_W^2 * ‖y‖_W^2 - ⟨x, y⟩_W^2) = ∑_{i,j} w_i^2 w_j^2 (x_i y_j - x_j y_i)^2`. -/
theorem lagrange_identity {d : Nat} (w x y : Vec d) :
    2 * (normSqW w x * normSqW w y - innerW w x y * innerW w x y) =
    finSum (fun i => finSum (fun j =>
      (w i * w i) * (w j * w j) * ((x i * y j - x j * y i) * (x i * y j - x j * y i)))) := by
  -- Expand RHS into three double sums:
  -- S1 = ∑_i ∑_j w_i^2 w_j^2 x_i^2 y_j^2 = ‖x‖^2 * ‖y‖^2
  -- S2 = ∑_i ∑_j w_i^2 w_j^2 x_j^2 y_i^2 = ‖y‖^2 * ‖x‖^2
  -- S3 = ∑_i ∑_j w_i^2 w_j^2 (2 x_i y_i x_j y_j) = 2 ⟨x, y⟩^2
  have hexpand : ∀ (i j : Fin d),
      (w i * w i) * (w j * w j) * ((x i * y j - x j * y i) * (x i * y j - x j * y i)) =
      ((w i * w i) * (x i * x i)) * ((w j * w j) * (y j * y j)) +
      ((w i * w i) * (y i * y i)) * ((w j * w j) * (x j * x j)) -
      2 * (((w i * w i) * (x i * y i)) * ((w j * w j) * (x j * y j))) := by
    intro i j
    have hsq : ∀ (a b : Int), (a - b) * (a - b) = a * a + b * b - 2 * (a * b) := by
      intro a b
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
      omega
    rw [hsq (x i * y j) (x j * y i)]
    rw [Int.mul_sub, Int.mul_add]
    have t1 : (w i * w i) * (w j * w j) * (x i * y j * (x i * y j)) =
              ((w i * w i) * (x i * x i)) * ((w j * w j) * (y j * y j)) := by
      have hxy : x i * y j * (x i * y j) = (x i * x i) * (y j * y j) := by
        calc x i * y j * (x i * y j)
            = x i * (y j * (x i * y j)) := by rw [Int.mul_assoc]
          _ = x i * (x i * (y j * y j)) := by rw [Int.mul_left_comm (y j) (x i) (y j)]
          _ = (x i * x i) * (y j * y j) := by rw [← Int.mul_assoc]
      rw [hxy]
      calc (w i * w i) * (w j * w j) * ((x i * x i) * (y j * y j))
          = (w i * w i) * ((w j * w j) * ((x i * x i) * (y j * y j))) := by rw [Int.mul_assoc]
        _ = (w i * w i) * ((x i * x i) * ((w j * w j) * (y j * y j))) := by
              rw [Int.mul_left_comm (w j * w j) (x i * x i) (y j * y j)]
        _ = ((w i * w i) * (x i * x i)) * ((w j * w j) * (y j * y j)) := by rw [← Int.mul_assoc]
    have t2 : (w i * w i) * (w j * w j) * (x j * y i * (x j * y i)) =
              ((w i * w i) * (y i * y i)) * ((w j * w j) * (x j * x j)) := by
      have hxy : x j * y i * (x j * y i) = (y i * y i) * (x j * x j) := by
        calc x j * y i * (x j * y i)
            = y i * x j * (y i * x j) := by rw [Int.mul_comm (x j) (y i)]
          _ = y i * (x j * (y i * x j)) := by rw [Int.mul_assoc]
          _ = y i * (y i * (x j * x j)) := by rw [Int.mul_left_comm (x j) (y i) (x j)]
          _ = (y i * y i) * (x j * x j) := by rw [← Int.mul_assoc]
      rw [hxy]
      calc (w i * w i) * (w j * w j) * ((y i * y i) * (x j * x j))
          = (w i * w i) * ((w j * w j) * ((y i * y i) * (x j * x j))) := by rw [Int.mul_assoc]
        _ = (w i * w i) * ((y i * y i) * ((w j * w j) * (x j * x j))) := by
              rw [Int.mul_left_comm (w j * w j) (y i * y i) (x j * x j)]
        _ = ((w i * w i) * (y i * y i)) * ((w j * w j) * (x j * x j)) := by rw [← Int.mul_assoc]
    have t3 : (w i * w i) * (w j * w j) * (2 * (x i * y j * (x j * y i))) =
              2 * (((w i * w i) * (x i * y i)) * ((w j * w j) * (x j * y j))) := by
      have hxy : x i * y j * (x j * y i) = (x i * y i) * (x j * y j) := by
        calc x i * y j * (x j * y i)
            = x i * (y j * (y i * x j)) := by rw [Int.mul_assoc, Int.mul_comm (x j) (y i)]
          _ = x i * (y i * (y j * x j)) := by rw [Int.mul_left_comm (y j) (y i) (x j)]
          _ = (x i * y i) * (x j * y j) := by rw [← Int.mul_assoc, Int.mul_comm (y j) (x j)]
      rw [hxy, Int.mul_left_comm ((w i * w i) * (w j * w j)) 2]
      congr 1
      calc (w i * w i) * (w j * w j) * ((x i * y i) * (x j * y j))
          = (w i * w i) * ((w j * w j) * ((x i * y i) * (x j * y j))) := by rw [Int.mul_assoc]
        _ = (w i * w i) * ((x i * y i) * ((w j * w j) * (x j * y j))) := by
              rw [Int.mul_left_comm (w j * w j) (x i * y i) (x j * y j)]
        _ = ((w i * w i) * (x i * y i)) * ((w j * w j) * (x j * y j)) := by rw [← Int.mul_assoc]
    rw [t1, t2, t3]
  have hrew :
      finSum (fun i => finSum (fun j =>
        (w i * w i) * (w j * w j) * ((x i * y j - x j * y i) * (x i * y j - x j * y i)))) =
      finSum (fun i => finSum (fun j =>
        ((w i * w i) * (x i * x i)) * ((w j * w j) * (y j * y j)) +
        ((w i * w i) * (y i * y i)) * ((w j * w j) * (x j * x j)) -
        2 * (((w i * w i) * (x i * y i)) * ((w j * w j) * (x j * y j))))) :=
    finSum_congr (fun i => finSum_congr (fun j => hexpand i j))
  rw [hrew]
  -- Factor each of the three double sums
  have hinner : ∀ i : Fin d,
      finSum (fun j =>
        ((w i * w i) * (x i * x i)) * ((w j * w j) * (y j * y j)) +
        ((w i * w i) * (y i * y i)) * ((w j * w j) * (x j * x j)) -
        2 * (((w i * w i) * (x i * y i)) * ((w j * w j) * (x j * y j)))) =
      ((w i * w i) * (x i * x i)) * normSqW w y +
      ((w i * w i) * (y i * y i)) * normSqW w x -
      2 * (((w i * w i) * (x i * y i)) * innerW w x y) := by
    intro i
    rw [finSum_sub, finSum_add, finSum_const_mul, finSum_const_mul, finSum_const_mul, finSum_const_mul]
    rfl
  rw [finSum_congr hinner, finSum_sub, finSum_add,
      finSum_mul_const, finSum_mul_const, finSum_const_mul, finSum_mul_const]
  unfold normSqW innerW
  rw [Int.mul_comm (finSum (fun i => (w i * w i) * (y i * y i)))
                   (finSum (fun i => (w i * w i) * (x i * x i)))]
  omega

/-- **Cauchy–Schwarz Inequality** in the storyworld weighted Hilbert space:
    `⟨x, y⟩_W^2 ≤ ‖x‖_W^2 · ‖y‖_W^2`. -/
theorem cauchy_schwarz {d : Nat} (w x y : Vec d) :
    innerW w x y * innerW w x y ≤ normSqW w x * normSqW w y := by
  have hlag := lagrange_identity w x y
  have hnn : 0 ≤ finSum (fun i => finSum (fun j =>
      (w i * w i) * (w j * w j) * ((x i * y j - x j * y i) * (x i * y j - x j * y i)))) :=
    finSum_nonneg (fun i => finSum_nonneg (fun j =>
      Int.mul_nonneg (Int.mul_nonneg (sq_nonneg (w i)) (sq_nonneg (w j)))
                     (sq_nonneg (x i * y j - x j * y i))))
  omega

/-! ### Metric Space Axioms: Dirac (`d_D^2`), L1 (`d_{L1}`), and L∞ (`d_∞`) -/

theorem diracSq_nonneg {d : Nat} (w x y : Vec d) : 0 ≤ diracSq w x y :=
  normSqW_nonneg w (vsub x y)

theorem diracSq_self {d : Nat} (w x : Vec d) : diracSq w x x = 0 := by
  unfold diracSq normSqW innerW vsub
  simp only [Int.sub_self, Int.mul_zero]
  exact finSum_zero

theorem diracSq_symm {d : Nat} (w x y : Vec d) : diracSq w x y = diracSq w y x := by
  unfold diracSq normSqW innerW vsub
  exact finSum_congr (fun i => by
    have h : (x i - y i) * (x i - y i) = (y i - x i) * (y i - x i) := by
      have hneg : x i - y i = -(y i - x i) := by omega
      rw [hneg, Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [h])

theorem diracSq_eq_zero_iff {d : Nat} {w : Vec d} (hw : PosWeights w) (x y : Vec d) :
    diracSq w x y = 0 ↔ x = y := by
  unfold diracSq
  rw [normSqW_eq_zero_iff hw]
  constructor
  · intro h
    funext i
    have hi : vsub x y i = vzero d i := congrFun h i
    unfold vsub vzero at hi
    omega
  · intro h
    subst h
    funext i
    unfold vsub vzero
    omega

/-- **Exact Algebraic Triangle Inequality for Squared Dirac/Hilbert Distance**:
    `(d_D^2(x, z) - d_D^2(x, y) - d_D^2(y, z))^2 ≤ 4 · d_D^2(x, y) · d_D^2(y, z)`,
    algebraically equivalent to `√d_D^2(x, z) ≤ √d_D^2(x, y) + √d_D^2(y, z)`. -/
theorem diracSq_triangle_algebraic {d : Nat} (w x y z : Vec d) :
    (diracSq w x z - diracSq w x y - diracSq w y z) *
    (diracSq w x z - diracSq w x y - diracSq w y z) ≤
    4 * (diracSq w x y * diracSq w y z) := by
  have hsplit : vsub x z = vadd (vsub x y) (vsub y z) := by
    funext i; dsimp only [vsub, vadd]; omega
  have hexp : diracSq w x z =
      diracSq w x y + diracSq w y z + 2 * innerW w (vsub x y) (vsub y z) := by
    unfold diracSq normSqW
    rw [hsplit, innerW_add_left, innerW_add_right, innerW_add_right,
        innerW_comm w (vsub y z) (vsub x y)]
    omega
  have hdiff : diracSq w x z - diracSq w x y - diracSq w y z =
      2 * innerW w (vsub x y) (vsub y z) := by omega
  rw [hdiff]
  have hcs := cauchy_schwarz w (vsub x y) (vsub y z)
  have h4 : (2 * innerW w (vsub x y) (vsub y z)) * (2 * innerW w (vsub x y) (vsub y z)) =
            4 * (innerW w (vsub x y) (vsub y z) * innerW w (vsub x y) (vsub y z)) := by
    calc (2 * innerW w (vsub x y) (vsub y z)) * (2 * innerW w (vsub x y) (vsub y z))
        = 2 * (innerW w (vsub x y) (vsub y z) * (2 * innerW w (vsub x y) (vsub y z))) := by
            rw [Int.mul_assoc]
      _ = 2 * (2 * (innerW w (vsub x y) (vsub y z) * innerW w (vsub x y) (vsub y z))) := by
            rw [Int.mul_left_comm _ 2]
      _ = 4 * (innerW w (vsub x y) (vsub y z) * innerW w (vsub x y) (vsub y z)) := by
            rw [← Int.mul_assoc]; rfl
  rw [h4]
  exact Int.mul_le_mul_of_nonneg_left hcs (by omega)

/-- Relaxed triangle inequality for squared Dirac distance: `d_D^2(x, z) ≤ 2 d_D^2(x, y) + 2 d_D^2(y, z)`. -/
theorem diracSq_relaxed_triangle {d : Nat} (w x y z : Vec d) :
    diracSq w x z ≤ 2 * diracSq w x y + 2 * diracSq w y z := by
  have hsplit : vsub x z = vadd (vsub x y) (vsub y z) := by
    funext i; dsimp only [vsub, vadd]; omega
  have hpar := parallelogram_law w (vsub x y) (vsub y z)
  have hnn : 0 ≤ normSqW w (vsub (vsub x y) (vsub y z)) := normSqW_nonneg _ _
  unfold diracSq
  rw [hsplit]
  omega

/-- L1 Metric Axioms (`Absolute Value` distance used in SweepWeave secret gates). -/
theorem l1Dist_nonneg {d : Nat} (w x y : Vec d) : 0 ≤ l1Dist w x y :=
  finSum_nonneg (fun i => Int.mul_nonneg (iabs_nonneg (w i)) (iabs_nonneg (x i - y i)))

theorem l1Dist_self {d : Nat} (w x : Vec d) : l1Dist w x x = 0 := by
  unfold l1Dist
  simp only [Int.sub_self, iabs_zero, Int.mul_zero]
  exact finSum_zero

theorem l1Dist_symm {d : Nat} (w x y : Vec d) : l1Dist w x y = l1Dist w y x :=
  finSum_congr (fun i => by rw [iabs_sub_comm])

theorem l1Dist_eq_zero_iff {d : Nat} {w : Vec d} (hw : PosWeights w) (x y : Vec d) :
    l1Dist w x y = 0 ↔ x = y := by
  constructor
  · intro h
    unfold l1Dist at h
    have hall := finSum_eq_zero_of_nonneg
      (fun i => Int.mul_nonneg (iabs_nonneg (w i)) (iabs_nonneg (x i - y i))) h
    funext i
    have hi := hall i
    rcases Int.mul_eq_zero.mp hi with hwz | hxz
    · have hwi : w i ≠ 0 := Int.ne_of_gt (hw i)
      exact absurd ((iabs_eq_zero_iff (w i)).mp hwz) hwi
    · have hsub := (iabs_eq_zero_iff (x i - y i)).mp hxz
      omega
  · intro h
    subst h
    exact l1Dist_self w x

theorem l1Dist_triangle {d : Nat} (w x y z : Vec d) :
    l1Dist w x z ≤ l1Dist w x y + l1Dist w y z := by
  unfold l1Dist
  rw [← finSum_add]
  exact finSum_le (fun i => by
    rw [← Int.mul_add]
    exact Int.mul_le_mul_of_nonneg_left (iabs_sub_triangle (x i) (y i) (z i)) (iabs_nonneg (w i)))

/-- L∞ Metric Axioms. -/
theorem linfDist_nonneg {d : Nat} (w x y : Vec d) : 0 ≤ linfDist w x y :=
  finMaxNonneg_nonneg (fun i => Int.mul_nonneg (iabs_nonneg (w i)) (iabs_nonneg (x i - y i)))

theorem linfDist_self {d : Nat} (w x : Vec d) : linfDist w x x = 0 := by
  have hle : linfDist w x x ≤ 0 :=
    finMaxNonneg_le (Int.le_refl 0) (fun i => by simp [iabs_zero])
  have hge := linfDist_nonneg w x x
  omega

theorem linfDist_symm {d : Nat} (w x y : Vec d) : linfDist w x y = linfDist w y x := by
  unfold linfDist
  have heq : (fun i => iabs (w i) * iabs (x i - y i)) =
             (fun i => iabs (w i) * iabs (y i - x i)) := by
    funext i; rw [iabs_sub_comm]
  rw [heq]

theorem linfDist_triangle {d : Nat} (w x y z : Vec d) :
    linfDist w x z ≤ linfDist w x y + linfDist w y z := by
  unfold linfDist
  apply finMaxNonneg_le (Int.add_nonneg (linfDist_nonneg w x y) (linfDist_nonneg w y z))
  intro i
  have htri := Int.mul_le_mul_of_nonneg_left (iabs_sub_triangle (x i) (y i) (z i)) (iabs_nonneg (w i))
  rw [Int.mul_add] at htri
  have h1 : iabs (w i) * iabs (x i - y i) ≤ linfDist w x y :=
    le_finMaxNonneg (fun j => iabs (w j) * iabs (x j - y j)) i
  have h2 : iabs (w i) * iabs (y i - z i) ≤ linfDist w y z :=
    le_finMaxNonneg (fun j => iabs (w j) * iabs (y j - z j)) i
  omega

/-! ### Metric Equivalence & Norm Sandwich Inequalities -/

/-- `d_D^2(x, y) ≤ d_{L1}(x, y)^2`: squared Hilbert/Dirac distance never exceeds squared L1 distance. -/
theorem diracSq_le_l1Dist_sq {d : Nat} (w x y : Vec d) :
    diracSq w x y ≤ l1Dist w x y * l1Dist w x y := by
  -- Prove ∑ a_i^2 ≤ (∑ a_i)^2 for any nonnegative a_i
  have haux : ∀ {n : Nat} (a : Fin n → Int), (∀ i, 0 ≤ a i) →
      finSum (fun i => a i * a i) ≤ finSum a * finSum a := by
    intro n
    induction n with
    | zero => intro _ _; simp [finSum]
    | succ k ih =>
      intro a hnn
      simp only [finSum]
      have h0 : 0 ≤ a ⟨0, Nat.zero_lt_succ _⟩ := hnn ⟨0, Nat.zero_lt_succ _⟩
      have hr : 0 ≤ finSum (fun i : Fin k => a i.succ) := finSum_nonneg (fun i => hnn i.succ)
      have hrec := ih (fun i => a i.succ) (fun i => hnn i.succ)
      have hcross : 0 ≤ 2 * (a ⟨0, Nat.zero_lt_succ _⟩ * finSum (fun i : Fin k => a i.succ)) :=
        Int.mul_nonneg (by omega) (Int.mul_nonneg h0 hr)
      have hexp :
          (a ⟨0, Nat.zero_lt_succ _⟩ + finSum (fun i : Fin k => a i.succ)) *
          (a ⟨0, Nat.zero_lt_succ _⟩ + finSum (fun i : Fin k => a i.succ)) =
          a ⟨0, Nat.zero_lt_succ _⟩ * a ⟨0, Nat.zero_lt_succ _⟩ +
          finSum (fun i : Fin k => a i.succ) * finSum (fun i : Fin k => a i.succ) +
          2 * (a ⟨0, Nat.zero_lt_succ _⟩ * finSum (fun i : Fin k => a i.succ)) := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add,
            Int.mul_comm (finSum (fun i : Fin k => a i.succ)) (a ⟨0, Nat.zero_lt_succ _⟩)]
        omega
      omega
  have h := haux (fun i => iabs (w i) * iabs (x i - y i))
    (fun i => Int.mul_nonneg (iabs_nonneg _) (iabs_nonneg _))
  have hlhs : finSum (fun i => (iabs (w i) * iabs (x i - y i)) * (iabs (w i) * iabs (x i - y i))) =
              diracSq w x y := by
    unfold diracSq normSqW innerW vsub
    exact finSum_congr (fun i => by
      have h1 : (iabs (w i) * iabs (x i - y i)) * (iabs (w i) * iabs (x i - y i)) =
                (iabs (w i) * iabs (w i)) * (iabs (x i - y i) * iabs (x i - y i)) := by
        calc (iabs (w i) * iabs (x i - y i)) * (iabs (w i) * iabs (x i - y i))
            = iabs (w i) * (iabs (x i - y i) * (iabs (w i) * iabs (x i - y i))) := by rw [Int.mul_assoc]
          _ = iabs (w i) * (iabs (w i) * (iabs (x i - y i) * iabs (x i - y i))) := by
                rw [Int.mul_left_comm (iabs (x i - y i)) (iabs (w i))]
          _ = (iabs (w i) * iabs (w i)) * (iabs (x i - y i) * iabs (x i - y i)) := by
                rw [← Int.mul_assoc]
      rw [h1, iabs_sq, iabs_sq])
  rw [← hlhs]
  exact h

/-- `d_{L1}(x, y)^2 ≤ d · d_D^2(x, y)` (Cauchy–Schwarz norm equivalence). -/
theorem l1Dist_sq_le_dim_mul_diracSq {d : Nat} (w x y : Vec d) :
    l1Dist w x y * l1Dist w x y ≤ (d : Int) * diracSq w x y := by
  let ones : Vec d := fun _ => 1
  let a : Vec d := fun i => iabs (w i) * iabs (x i - y i)
  have hcs := cauchy_schwarz ones ones a
  have hinner : innerW ones ones a = l1Dist w x y := by
    unfold innerW ones l1Dist a
    exact finSum_congr (fun i => by simp)
  have hones : normSqW ones ones = (d : Int) := by
    unfold normSqW innerW ones
    simp only [Int.mul_one]
    rw [finSum_const, Int.mul_one]
  have ha : normSqW ones a = diracSq w x y := by
    unfold normSqW innerW ones a diracSq vsub
    exact finSum_congr (fun i => by
      simp only [Int.one_mul]
      have h1 : (iabs (w i) * iabs (x i - y i)) * (iabs (w i) * iabs (x i - y i)) =
                (iabs (w i) * iabs (w i)) * (iabs (x i - y i) * iabs (x i - y i)) := by
        calc (iabs (w i) * iabs (x i - y i)) * (iabs (w i) * iabs (x i - y i))
            = iabs (w i) * (iabs (x i - y i) * (iabs (w i) * iabs (x i - y i))) := by rw [Int.mul_assoc]
          _ = iabs (w i) * (iabs (w i) * (iabs (x i - y i) * iabs (x i - y i))) := by
                rw [Int.mul_left_comm (iabs (x i - y i)) (iabs (w i))]
          _ = (iabs (w i) * iabs (w i)) * (iabs (x i - y i) * iabs (x i - y i)) := by
                rw [← Int.mul_assoc]
      rw [h1, iabs_sq, iabs_sq])
  rw [hinner, hones, ha] at hcs
  exact hcs

/-- `d_∞(x, y)^2 ≤ d_D^2(x, y)`. -/
theorem linfDist_sq_le_diracSq {d : Nat} (w x y : Vec d) :
    linfDist w x y * linfDist w x y ≤ diracSq w x y := by
  have haux : ∀ {n : Nat} (a : Fin n → Int), (∀ i, 0 ≤ a i) →
      finMaxNonneg a * finMaxNonneg a ≤ finSum (fun i => a i * a i) := by
    intro n
    induction n with
    | zero => intro _ _; simp [finMaxNonneg, finSum]
    | succ k ih =>
      intro a hnn
      simp only [finMaxNonneg, finSum]
      have hrec := ih (fun i => a i.succ) (fun i => hnn i.succ)
      have h0sq : 0 ≤ a ⟨0, Nat.zero_lt_succ _⟩ * a ⟨0, Nat.zero_lt_succ _⟩ := sq_nonneg _
      have hrsq : 0 ≤ finSum (fun i : Fin k => a i.succ * a i.succ) :=
        finSum_nonneg (fun i => sq_nonneg _)
      split
      · omega
      · omega
  have h := haux (fun i => iabs (w i) * iabs (x i - y i))
    (fun i => Int.mul_nonneg (iabs_nonneg _) (iabs_nonneg _))
  have hrhs : finSum (fun i => (iabs (w i) * iabs (x i - y i)) * (iabs (w i) * iabs (x i - y i))) =
              diracSq w x y := by
    unfold diracSq normSqW innerW vsub
    exact finSum_congr (fun i => by
      have h1 : (iabs (w i) * iabs (x i - y i)) * (iabs (w i) * iabs (x i - y i)) =
                (iabs (w i) * iabs (w i)) * (iabs (x i - y i) * iabs (x i - y i)) := by
        calc (iabs (w i) * iabs (x i - y i)) * (iabs (w i) * iabs (x i - y i))
            = iabs (w i) * (iabs (x i - y i) * (iabs (w i) * iabs (x i - y i))) := by rw [Int.mul_assoc]
          _ = iabs (w i) * (iabs (w i) * (iabs (x i - y i) * iabs (x i - y i))) := by
                rw [Int.mul_left_comm (iabs (x i - y i)) (iabs (w i))]
          _ = (iabs (w i) * iabs (w i)) * (iabs (x i - y i) * iabs (x i - y i)) := by
                rw [← Int.mul_assoc]
      rw [h1, iabs_sq, iabs_sq])
  rw [hrhs] at h
  exact h

/-- `d_D^2(x, y) ≤ d · d_∞(x, y)^2`. -/
theorem diracSq_le_dim_mul_linfDist_sq {d : Nat} (w x y : Vec d) :
    diracSq w x y ≤ (d : Int) * (linfDist w x y * linfDist w x y) := by
  have hle : diracSq w x y ≤ finSum (fun (_ : Fin d) => linfDist w x y * linfDist w x y) := by
    unfold diracSq normSqW innerW vsub
    apply finSum_le
    intro i
    have hterm : iabs (w i) * iabs (x i - y i) ≤ linfDist w x y :=
      le_finMaxNonneg (fun j => iabs (w j) * iabs (x j - y j)) i
    have hnn1 : 0 ≤ iabs (w i) * iabs (x i - y i) :=
      Int.mul_nonneg (iabs_nonneg _) (iabs_nonneg _)
    have hnn2 : 0 ≤ linfDist w x y := linfDist_nonneg w x y
    have hsq : (iabs (w i) * iabs (x i - y i)) * (iabs (w i) * iabs (x i - y i)) ≤
               linfDist w x y * linfDist w x y :=
      Int.le_trans (Int.mul_le_mul_of_nonneg_right hterm hnn1)
                   (Int.mul_le_mul_of_nonneg_left hterm hnn2)
    have hrew : (w i * w i) * ((x i - y i) * (x i - y i)) =
                (iabs (w i) * iabs (x i - y i)) * (iabs (w i) * iabs (x i - y i)) := by
      rw [← iabs_sq (w i), ← iabs_sq (x i - y i)]
      calc (iabs (w i) * iabs (w i)) * (iabs (x i - y i) * iabs (x i - y i))
          = iabs (w i) * (iabs (w i) * (iabs (x i - y i) * iabs (x i - y i))) := by rw [Int.mul_assoc]
        _ = iabs (w i) * (iabs (x i - y i) * (iabs (w i) * iabs (x i - y i))) := by
              rw [Int.mul_left_comm (iabs (w i)) (iabs (x i - y i))]
        _ = (iabs (w i) * iabs (x i - y i)) * (iabs (w i) * iabs (x i - y i)) := by rw [← Int.mul_assoc]
    rw [hrew]
    exact hsq
  rw [finSum_const] at hle
  exact hle

/-! ## Stepwise DAG Trajectory Metric Bounds (Lipschitz & Reachability Core) -/

/-- Sum of per-step L1 displacements along a state trajectory `s_0, s_1, ..., s_k`. -/
def pathL1Length {d : Nat} (w : Vec d) : List (Vec d) → Int
  | [] => 0
  | [_] => 0
  | s0 :: s1 :: rest => l1Dist w s0 s1 + pathL1Length w (s1 :: rest)

/-- **DAG Trajectory L1 Triangle Bound**:
    Endpoint L1 metric distance is always bounded by cumulative step displacements along the path. -/
theorem l1Dist_le_pathL1Length {d : Nat} (w : Vec d) (s0 : Vec d) :
    ∀ (rest : List (Vec d)),
      l1Dist w s0 (rest.getLastD s0) ≤ pathL1Length w (s0 :: rest)
  | [] => by
    simp [List.getLastD, pathL1Length, l1Dist_self]
  | [s1] => by
    simp [List.getLastD, pathL1Length]
  | s1 :: s2 :: tl => by
    have ih := l1Dist_le_pathL1Length w s1 (s2 :: tl)
    have htri := l1Dist_triangle w s0 s1 ((s2 :: tl).getLastD s1)
    have hlast : (s1 :: s2 :: tl).getLastD s0 = (s2 :: tl).getLastD s1 := rfl
    rw [hlast]
    simp only [pathL1Length] at ih ⊢
    omega

/-- **Uniform Step-Lipschitz Corollary (DAG Horizon Proportionality)**:
    If every transition along a `k`-step trajectory has L1 displacement `≤ L`,
    then the total displacement from `s_0` to `s_k` is at most `k · L`,
    and the squared Dirac/Hilbert distance is at most `(k · L)^2`. -/
theorem pathL1Length_le_of_step_bound {d : Nat} (w : Vec d) (L : Int) (hL : 0 ≤ L) :
    ∀ (s0 : Vec d) (rest : List (Vec d)),
      (∀ (i : Nat) (h : i < rest.length),
        let prev := if i = 0 then s0 else rest[i - 1]!
        l1Dist w prev (rest[i]'h) ≤ L) →
      pathL1Length w (s0 :: rest) ≤ (rest.length : Int) * L
  | _, [], _ => by
    simp [pathL1Length]
  | s0, [s1], hstep => by
    have h0 := hstep 0 (by simp)
    simp only [List.length_singleton, pathL1Length, Int.add_zero] at h0 ⊢
    simpa using h0
  | s0, s1 :: s2 :: tl, hstep => by
    have h0 := hstep 0 (by simp)
    simp only [↓reduceIte, List.getElem_cons_zero] at h0
    have hrest :
        ∀ (i : Nat) (h : i < (s2 :: tl).length),
          let prev := if i = 0 then s1 else (s2 :: tl)[i - 1]!
          l1Dist w prev ((s2 :: tl)[i]'h) ≤ L := by
      intro i hi
      have hsucc := hstep (i + 1) (by simp at hi ⊢; omega)
      cases i with
      | zero =>
        simpa using hsucc
      | succ j =>
        simpa using hsucc
    have ih := pathL1Length_le_of_step_bound w L hL s1 (s2 :: tl) hrest
    simp only [pathL1Length, List.length_cons] at ih ⊢
    have hcast : ((tl.length + 1 + 1 : Nat) : Int) = 1 + ((tl.length + 1 : Nat) : Int) := by omega
    rw [hcast, Int.add_mul, Int.one_mul]
    omega

theorem diracSq_trajectory_lipschitz {d : Nat} (w : Vec d) (L : Int) (hL : 0 ≤ L)
    (s0 : Vec d) (rest : List (Vec d))
    (hstep : ∀ (i : Nat) (h : i < rest.length),
      let prev := if i = 0 then s0 else rest[i - 1]!
      l1Dist w prev (rest[i]'h) ≤ L) :
    diracSq w s0 (rest.getLastD s0) ≤
    ((rest.length : Int) * L) * ((rest.length : Int) * L) := by
  have hl1 : l1Dist w s0 (rest.getLastD s0) ≤ (rest.length : Int) * L :=
    Int.le_trans (l1Dist_le_pathL1Length w s0 rest)
                 (pathL1Length_le_of_step_bound w L hL s0 rest hstep)
  have hnn : 0 ≤ l1Dist w s0 (rest.getLastD s0) := l1Dist_nonneg _ _ _
  have hnnR : 0 ≤ (rest.length : Int) * L := Int.mul_nonneg (Int.natCast_nonneg _) hL
  exact Int.le_trans (diracSq_le_l1Dist_sq w s0 (rest.getLastD s0))
    (Int.le_trans (Int.mul_le_mul_of_nonneg_right hl1 hnn)
                  (Int.mul_le_mul_of_nonneg_left hl1 hnnR))

/-! ## HG-01 Kernel-Verified Theorems (Closing the Paper's Formal Verification Gap) -/

/-- Explicit 2×2 integer matrix for Clifford/Dirac generator verification (`HG-2`). -/
structure Mat2 where
  a11 : Int
  a12 : Int
  a21 : Int
  a22 : Int
  deriving DecidableEq, Repr

namespace Mat2

def id2 : Mat2 := ⟨1, 0, 0, 1⟩
def zero2 : Mat2 := ⟨0, 0, 0, 0⟩
def gamma1 : Mat2 := ⟨1, 0, 0, -1⟩   -- Pauli σ_z
def gamma2 : Mat2 := ⟨0, 1, 1, 0⟩    -- Pauli σ_x

def add (x y : Mat2) : Mat2 :=
  ⟨x.a11 + y.a11, x.a12 + y.a12, x.a21 + y.a21, x.a22 + y.a22⟩

def sub (x y : Mat2) : Mat2 :=
  ⟨x.a11 - y.a11, x.a12 - y.a12, x.a21 - y.a21, x.a22 - y.a22⟩

def smul (c : Int) (x : Mat2) : Mat2 :=
  ⟨c * x.a11, c * x.a12, c * x.a21, c * x.a22⟩

def mul (x y : Mat2) : Mat2 :=
  ⟨x.a11 * y.a11 + x.a12 * y.a21, x.a11 * y.a12 + x.a12 * y.a22,
   x.a21 * y.a11 + x.a22 * y.a21, x.a21 * y.a12 + x.a22 * y.a22⟩

/-- Clifford anticommutation relations: `Γ_1^2 = I`, `Γ_2^2 = I`, `Γ_1 Γ_2 + Γ_2 Γ_1 = 0`. -/
theorem clifford_relations :
    mul gamma1 gamma1 = id2 ∧
    mul gamma2 gamma2 = id2 ∧
    add (mul gamma1 gamma2) (mul gamma2 gamma1) = zero2 := by
  decide

/-- 2-generator Dirac operator `D_w(x) = w_1 x_1 Γ_1 + w_2 x_2 Γ_2`. -/
def diracOp2 (w1 w2 x1 x2 : Int) : Mat2 :=
  add (smul (w1 * x1) gamma1) (smul (w2 * x2) gamma2)

/-- **HG-01 Equation (HG-2)**: `(D_w(x) - D_w(y))^2 = (w_1^2 (x_1 - y_1)^2 + w_2^2 (x_2 - y_2)^2) · I`. -/
theorem hg01_dirac_clifford_identity (w1 w2 x1 x2 y1 y2 : Int) :
    let diff := sub (diracOp2 w1 w2 x1 x2) (diracOp2 w1 w2 y1 y2)
    mul diff diff =
    smul ((w1 * w1) * ((x1 - y1) * (x1 - y1)) + (w2 * w2) * ((x2 - y2) * (x2 - y2))) id2 := by
  simp only [diracOp2, sub, add, smul, mul, gamma1, gamma2, id2,
             Int.mul_one, Int.mul_zero, Int.add_zero, Int.zero_add, Int.mul_neg]
  congr 1
  · have h1 : (w1 * x1 - w1 * y1) * (w1 * x1 - w1 * y1) =
              (w1 * w1) * ((x1 - y1) * (x1 - y1)) := by
      rw [← Int.mul_sub]
      calc (w1 * (x1 - y1)) * (w1 * (x1 - y1))
          = w1 * ((x1 - y1) * (w1 * (x1 - y1))) := by rw [Int.mul_assoc]
        _ = w1 * (w1 * ((x1 - y1) * (x1 - y1))) := by rw [Int.mul_left_comm (x1 - y1) w1]
        _ = (w1 * w1) * ((x1 - y1) * (x1 - y1)) := by rw [← Int.mul_assoc]
    have h2 : (w2 * x2 - w2 * y2) * (w2 * x2 - w2 * y2) =
              (w2 * w2) * ((x2 - y2) * (x2 - y2)) := by
      rw [← Int.mul_sub]
      calc (w2 * (x2 - y2)) * (w2 * (x2 - y2))
          = w2 * ((x2 - y2) * (w2 * (x2 - y2))) := by rw [Int.mul_assoc]
        _ = w2 * (w2 * ((x2 - y2) * (x2 - y2))) := by rw [Int.mul_left_comm (x2 - y2) w2]
        _ = (w2 * w2) * ((x2 - y2) * (x2 - y2)) := by rw [← Int.mul_assoc]
    rw [h1, h2]
  · have hneg : -(w1 * x1) - -(w1 * y1) = -(w1 * x1 - w1 * y1) := by omega
    rw [hneg, Int.mul_neg, Int.mul_comm (w2 * x2 - w2 * y2)]
    omega
  · have hneg : -(w1 * x1) - -(w1 * y1) = -(w1 * x1 - w1 * y1) := by omega
    rw [hneg, Int.neg_mul, Int.mul_comm (w2 * x2 - w2 * y2)]
    omega
  · have h1 : (-(w1 * x1) - -(w1 * y1)) * (-(w1 * x1) - -(w1 * y1)) =
              (w1 * w1) * ((x1 - y1) * (x1 - y1)) := by
      have hn : -(w1 * x1) - -(w1 * y1) = -(w1 * (x1 - y1)) := by
        rw [Int.mul_sub]; omega
      rw [hn, Int.neg_mul, Int.mul_neg, Int.neg_neg]
      calc (w1 * (x1 - y1)) * (w1 * (x1 - y1))
          = w1 * ((x1 - y1) * (w1 * (x1 - y1))) := by rw [Int.mul_assoc]
        _ = w1 * (w1 * ((x1 - y1) * (x1 - y1))) := by rw [Int.mul_left_comm (x1 - y1) w1]
        _ = (w1 * w1) * ((x1 - y1) * (x1 - y1)) := by rw [← Int.mul_assoc]
    have h2 : (w2 * x2 - w2 * y2) * (w2 * x2 - w2 * y2) =
              (w2 * w2) * ((x2 - y2) * (x2 - y2)) := by
      rw [← Int.mul_sub]
      calc (w2 * (x2 - y2)) * (w2 * (x2 - y2))
          = w2 * ((x2 - y2) * (w2 * (x2 - y2))) := by rw [Int.mul_assoc]
        _ = w2 * (w2 * ((x2 - y2) * (x2 - y2))) := by rw [Int.mul_left_comm (x2 - y2) w2]
        _ = (w2 * w2) * ((x2 - y2) * (x2 - y2)) := by rw [← Int.mul_assoc]
    rw [h1, h2, Int.add_comm]

end Mat2

/-- **HG-01 Equation (HG-1)**: Categorical tensor-product Hilbert kernel `K(x, y) = (9/25)^h`,
    where `α = 3/5`, `β = 4/5`, `α^2 + β^2 = 1`, chordal squared distance `2(1 - K)`. -/
def hg01Alpha : Q := Q.mk' 3 5 (by decide)
def hg01Beta : Q := Q.mk' 4 5 (by decide)
def hg01Base : Q := Q.mk' 9 25 (by decide)
def hg01Kernel (hamming : Nat) : Q := Q.pow hg01Base hamming
def hg01ChordalSq (hamming : Nat) : Q :=
  Q.mul (Q.ofInt 2) (Q.sub (Q.ofInt 1) (hg01Kernel hamming))

theorem hg01_unit_amplitude :
    Q.add (Q.mul hg01Alpha hg01Alpha) (Q.mul hg01Beta hg01Beta) ≈q Q.ofInt 1 := by
  decide

theorem hg01_kernel_bounds (h : Nat) :
    Q.ofInt 0 <q hg01Kernel h ∧ hg01Kernel h ≤q Q.ofInt 1 :=
  ⟨Q.pow_pos (by decide) h, Q.pow_le_one (by decide) (by decide) h⟩

theorem hg01_chordalSq_zero : hg01ChordalSq 0 ≈q Q.ofInt 0 := by decide

theorem hg01_chordalSq_pos_of_mismatch {h : Nat} (hh : 0 < h) :
    Q.ofInt 0 <q hg01ChordalSq h := by
  cases h with
  | zero => omega
  | succ k =>
    have hk : Q.pow hg01Base k ≤q Q.ofInt 1 :=
      Q.pow_le_one (by decide) (by decide) k
    have hkpos : Q.ofInt 0 <q Q.pow hg01Base k :=
      Q.pow_pos (by decide) k
    rw [Q.le_one_iff] at hk
    rw [Q.pos_iff] at hkpos
    rw [Q.pos_iff]
    simp only [hg01ChordalSq, hg01Kernel, Q.pow, Q.mul, Q.sub, Q.add, Q.neg,
               Q.ofInt, Int.natCast_mul, Int.natCast_one, Int.one_mul, Int.mul_one]
    have hdk : (0 : Int) < ((Q.pow hg01Base k).den : Int) := Q.den_int_pos _
    have hnum : hg01Base.num = 9 := rfl
    have hden : (hg01Base.den : Int) = 25 := rfl
    rw [hnum, hden]
    omega

/-- **HG-01/T1 (Inverse Voronoi Halfspace Identity)**:
    Under weighted Dirac distance, action `c` beats rival `a` for goal `g` iff `g`
    lies in the exact closed affine halfspace `2⟨s_a - s_c, g⟩_W ≤ ‖s_a‖_W^2 - ‖s_c‖_W^2`. -/
theorem hg01_T1_inverse_voronoi_halfspace {d : Nat} (w s_c s_a g : Vec d) :
    diracSq w s_c g ≤ diracSq w s_a g ↔
    2 * innerW w (vsub s_a s_c) g ≤ normSqW w s_a - normSqW w s_c := by
  have hexp : ∀ s : Vec d, diracSq w s g = normSqW w s - 2 * innerW w s g + normSqW w g := by
    intro s
    unfold diracSq normSqW
    rw [innerW_sub_left, innerW_sub_right, innerW_sub_right, innerW_comm w g s]
    omega
  rw [hexp s_c, hexp s_a, innerW_sub_left]
  omega

/-- **HG-01/T2 (Rank Obstruction / Blind Directions)**:
    If `v` is orthogonal to every comparison normal `s_a - s_c` (i.e. `v ∈ ker M`),
    translating goal `g ↦ g + t·v` leaves every inverse-Voronoi preference comparison invariant. -/
theorem hg01_T2_rank_obstruction_blind_direction {d : Nat} (w s_c s_a g v : Vec d) (t : Int)
    (hker : innerW w (vsub s_a s_c) v = 0) :
    (diracSq w s_c (vadd g (vsmul t v)) ≤ diracSq w s_a (vadd g (vsmul t v))) ↔
    (diracSq w s_c g ≤ diracSq w s_a g) := by
  rw [hg01_T1_inverse_voronoi_halfspace, hg01_T1_inverse_voronoi_halfspace,
      innerW_add_right, innerW_smul_right, hker, Int.mul_zero, Int.add_zero]

/-- **HG-01/T3 (Compactification / Projection Margin Theorem)**:
    If full-space cost splits as `C a = P a + E a`, unique full minimizer `aStar`
    has gap `Δ ≤ C b - C aStar` for all `b ≠ aStar`, and omitted energy range
    `E_max - E_min < Δ`, then projected costs preserve `aStar` as unique strict minimizer. -/
theorem hg01_T3_projection_compactification_margin {α : Type}
    (P E : α → Int) (aStar : α) (Δ eMin eMax : Int)
    (hgap : ∀ b, b ≠ aStar → Δ ≤ (P b + E b) - (P aStar + E aStar))
    (hbounds : ∀ a, eMin ≤ E a ∧ E a ≤ eMax)
    (hmargin : eMax - eMin < Δ) :
    ∀ b, b ≠ aStar → P aStar < P b := by
  intro b hne
  have hg := hgap b hne
  have hb := hbounds b
  have ha := hbounds aStar
  omega

/-! ## 9-Dimensional Hilbert Pathing Basis (`build_hilbert_pathing_packet.py`) -/

/-- Exact scaled 9D Hilbert pathing weights (×100 from `build_hilbert_pathing_packet.py`). -/
def pathingHilbertWeights : Vec 9 := fun i =>
  match i.val with
  | 0 => 90   -- depth
  | 1 => 120  -- secret_affinity
  | 2 => 85   -- gate_density
  | 3 => 70   -- branching
  | 4 => 70   -- reaction_support
  | 5 => 70   -- effect_support
  | 6 => 100  -- pvalue_support
  | 7 => 100  -- p2value_support
  | _ => 80   -- clue_signal

theorem pathingHilbertWeights_pos : PosWeights pathingHilbertWeights := by
  intro ⟨v, hv⟩
  match v with
  | 0 => simp [pathingHilbertWeights]
  | 1 => simp [pathingHilbertWeights]
  | 2 => simp [pathingHilbertWeights]
  | 3 => simp [pathingHilbertWeights]
  | 4 => simp [pathingHilbertWeights]
  | 5 => simp [pathingHilbertWeights]
  | 6 => simp [pathingHilbertWeights]
  | 7 => simp [pathingHilbertWeights]
  | 8 => simp [pathingHilbertWeights]
  | n + 9 => omega

end StoryworldLean
