# Hilbert Space, Metric Distance & Formal Standards Reference

This reference maps GPTStoryworld's mathematical models and authoring standards 1-to-1 to kernel-verified Lean 4 theorems in `lean/StoryworldLean/`.

## 1. Exact Fixed-Point & Rational Substrate (`ExactRat.lean`)

- **Fixed-Point Scale:** `SCALE = 10000` (`1.0000 ↔ 10000`), bounded hypercube `[-SCALE, SCALE]^d ↔ [-1, 1]^d`.
- **Transparent Exact Rationals (`Q`):** `num : Int`, `den : Nat`, `den_pos : 0 < den`, with cross-multiplied equivalence (`≈q`), order (`≤q`, `<q`), and zero opaque reduction barriers.
- **Dual Nudge Formalization:**
  - *Clamped linear Nudge* (`clampB (x + d)`): `clampB_bounds`, `clampB_step_le` (`|clampB(x+d) - x| ≤ |d|` for `x ∈ [-1, 1]`).
  - *Asymptotic Storytron Nudge* (`Q.nudgeAsym`): `Q.nudgeAsym_in_bounds` proves `[-1, 1] × [-1, 1] → [-1, 1]` without clamping.

## 2. Weighted Hilbert Space & Metric Geometry (`HilbertMetric.lean`)

Given finite state dimension `d` and strictly positive axis weights `w : Fin d → Int` (`PosWeights w`):

| Concept | Exact Formula | Lean 4 Theorem(s) |
| :--- | :--- | :--- |
| Weighted Inner Product | $\langle x, y \rangle_W = \sum_i w_i^2 x_i y_i$ | `innerW_comm`, `innerW_add_left`, `innerW_smul_left` |
| Positive Definiteness | $\|x\|_W^2 \ge 0$ and $\|x\|_W^2 = 0 \iff x = 0$ | `normSqW_nonneg`, `normSqW_eq_zero_iff` |
| Hilbert Characterization | $\|x+y\|_W^2 + \|x-y\|_W^2 = 2\|x\|_W^2 + 2\|y\|_W^2$ | `parallelogram_law`, `polarization_identity`, `pythagorean_theorem` |
| Cauchy–Schwarz | $\langle x, y \rangle_W^2 \le \|x\|_W^2 \|y\|_W^2$ | `lagrange_identity`, `cauchy_schwarz` |
| Dirac / Weighted Euclidean | $d_D^2(x, y) = \sum_i w_i^2 (x_i - y_i)^2$ | `diracSq_nonneg`, `diracSq_symm`, `diracSq_eq_zero_iff`, `diracSq_triangle_algebraic`, `diracSq_relaxed_triangle` |
| Weighted $L_1$ (`Absolute Value`) | $d_{L_1}(x, y) = \sum_i |w_i| |x_i - y_i|$ | `l1Dist_nonneg`, `l1Dist_symm`, `l1Dist_eq_zero_iff`, `l1Dist_triangle` |
| Weighted $L_\infty$ (Chebyshev) | $d_\infty(x, y) = \max_i |w_i| |x_i - y_i|$ | `linfDist_nonneg`, `linfDist_symm`, `linfDist_triangle` |
| Norm Sandwich Inequalities | $d_\infty^2 \le d_D^2 \le d_{L_1}^2 \le d \cdot d_D^2 \le d^2 d_\infty^2$ | `linfDist_sq_le_diracSq`, `diracSq_le_l1Dist_sq`, `l1Dist_sq_le_dim_mul_diracSq`, `diracSq_le_dim_mul_linfDist_sq` |
| DAG Trajectory Lipschitz | $d_{L_1}(s_0, s_k) \le \sum_t d_{L_1}(s_t, s_{t+1}) \le k L$, $d_D^2(s_0, s_k) \le (k L)^2$ | `l1Dist_le_pathL1Length`, `pathL1Length_le_of_step_bound`, `diracSq_trajectory_lipschitz` |
| HG-01 Clifford 2-Generator | $\Gamma_i \Gamma_j + \Gamma_j \Gamma_i = 2\delta_{ij} I$, $(D_w(x)-D_w(y))^2 = d_D^2(x,y) I$ | `Mat2.clifford_relations`, `Mat2.hg01_dirac_clifford_identity` |
| HG-01 Tensor Kernel | $\alpha = 3/5, \beta = 4/5, K=(9/25)^h, 2(1-K) > 0$ for $h>0$ | `hg01_unit_amplitude`, `hg01_kernel_bounds`, `hg01_chordalSq_pos_of_mismatch` |
| HG-01/T1 Inverse Voronoi | $d_D^2(s_c,g) \le d_D^2(s_a,g) \iff 2\langle s_a - s_c, g\rangle_W \le \|s_a\|_W^2 - \|s_c\|_W^2$ | `hg01_T1_inverse_voronoi_halfspace` |
| HG-01/T2 Rank Obstruction | $\langle s_a - s_c, v\rangle_W = 0 \implies g \mapsto g + tv$ invariant | `hg01_T2_rank_obstruction_blind_direction` |
| HG-01/T3 Projection Margin | $\Delta > E_{\max} - E_{\min} \implies P_{a^*} < P_b$ | `hg01_T3_projection_compactification_margin` |
| 9D Hilbert Pathing Basis | Exact positive weights from `build_hilbert_pathing_packet.py` | `pathingHilbertWeights`, `pathingHilbertWeights_pos` |

## 3. Formalized GPTStoryworld Skills & Standards (`Standards.lean`)

1. **Three-Layer Epistemic Separation (`EpistemicLayer`):**
   - `actual` (depth 0, weight `4 = 1.00 × 4`)
   - `p1` first-order belief pointer (depth 1, weight `3 = 0.75 × 4`)
   - `p2` second-order belief pointer (depth 2, weight `2 = 0.50 × 4`)
2. **First-Pass Zero-Defect Standard (`checkFirstPassZeroDefect`):**
   - Valid non-empty spools with `starts_active = true` and resolvable encounter IDs.
   - Valid reaction consequences (explicit target index or `"wild"`).
   - **Anti-Softlock Theorem (`antiSoftlock_guarantees_legal_option`):** every non-ending encounter exposes at least one unconditionally legal option in every state.
   - Universal fallback ending (`acceptability = true`).
3. **HGW-03 Reaction Math (`hgw03_bounded_inclination`):**
   - For bounded coordinates $|x_j| \le 1$ and $\|c\|_1 \le 0.34$, $I_0 = 0.5 + F \in [0.16, 0.84]$ and $I_1 = 0.5 - F \in [0.16, 0.84]$.
4. **EvalMath Statistical Power (`Standards.lean`):**
   - `evalmath_95_95_threshold_58_fails`, `evalmath_95_95_threshold_59_succeeds`, `evalmath_95_95_all_ge_59`: exact kernel proof that $N = 59$ is the sharp minimum sample size for 95/95 nonparametric sham tolerance.
   - `evalrev01_brier_orthogonal_decomposition`: exact Pythagorean decomposition of excess Brier score in `Vec d`.
   - `signTest_5_rungs_64_roots`: Bonferroni sign-test resolution at 5 rungs and 64 independent roots.

## 4. Thoroughness Standards (`ThoroughnessConfig.canonical`)

| Parameter | Default | Meaning |
| :--- | :---: | :--- |
| `maxCoordNum / maxCoordDen` | `6 / 1` | Upper bound `H · |Δ_k| ≤ 6 · span` (yields `|Δ_k| ≤ 0.05` for `H = 120`, matching `STORYWORLD_BALANCING.md`) |
| `minStepNum / minStepDen` | `1 / 20` | Lower non-stagnation floor `H · L1_step ≥ 0.05 · span` for reactions with BNumber effects |
| `maxDiracNum / maxDiracDen` | `36 / 1` | Squared Dirac step-energy ceiling `H² · d_D²(r) ≤ 36 · span² · ∑ w_k²` |
| `requireAcyclic` | `true` | Explicit consequence edges admit a strict topological rank order `ranks[u] < ranks[v]` |
