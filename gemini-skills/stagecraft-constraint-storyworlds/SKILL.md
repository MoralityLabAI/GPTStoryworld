---
name: gemini-stagecraft-constraint-storyworlds
description: Portable Gemini skill for authoring, scaling, and auditing Stagecraft spool-gate theatrical constraint storyworlds with independent (G, T, K, W) width control, exact primal treewidth verification, unique/multi/unsat ambiguity, counterfactual mid-production repair, and MAM-02 evaluation for TRM, LDT, BLC, and EBR.
---

# Gemini Stagecraft · Spool-Gate Constraint-Lattice Storyworlds

Use this skill when building, scaling, or evaluating **theatrical constraint storyworlds** ("Sudoku for theater kids") where a SweepWeave 0.1.9 storyworld renders an exact hidden constraint graph over **Spool Gates** (`G`), **Narrative Turn Depth** (`T`), **Gate Grab-Bag Size** (`K`), and **Constraint Graph Width** (`W`).

## 1. Core Design Principle: Spool Gates as Theatrical Sudoku Boxes

Treat each Spool Gate `g in {0 .. G-1}` as a finite-domain variable `X_g in D_g` (`|D_g| = K`) whose candidate encounter bundles encode concrete theatrical physics:
- **Stage blocking & entrances/exits** (`Left`, `Center`, `Right`, `Balcony`, `Wings`)
- **Costume turnaround cooldowns** bounded by inter-gate narrative turn depth `T`
- **Physical prop custody & handoffs** across scenes
- **Character epistemic knowledge preconditions** (no actor speaks a secret cue before witnessing it)
- **Causal cue precedence** across acts

## 2. Independent Difficulty Axes (Non-Negotiable Invariants)

1. **Control Constraint Graph Width (`W`) Independently of `(G, T, K)`:**
   - Never rely solely on longer scripts (`G` or `T`) for difficulty—a 20-gate chain (`W = 1`) is still linearly trivial for arc consistency!
   - Construct overlapping `W+1`-arity sparse quasigroup / random-bijection hyperedges (`sum_i perm_i[x_i] mod K == rhs`) so EVERY individual constraint is **100% locally Generalized Arc Consistent (GAC)** for `W >= 2`, forcing genuine joint width-`W` consistency.
   - Verify exact primal treewidth (`compute_exact_primal_treewidth(G, scopes) == W`) on every generated puzzle and confirm exact frontier scaling (`~K^W` search nodes as `W = 1 -> 2 -> 3 -> 4` at fixed `G, T, K`).
2. **Exact Ambiguity Control (`unique`, `multi`, `unsat`):**
   - Exhaustively verify every generated instance via an independent oracle:
     - `unique`: exact `1` valid complete trajectory
     - `multi`: `2..8` valid complete trajectories (enabling **Verified Staging Quality** ranking above the constraint floor)
     - `unsat`: exact `0` valid trajectories—and for `W >= 2`, keep every clause locally GAC-consistent so naive local checkers fail and only global reasoning certifies `UNSAT`.
3. **Distinct Fresh-Structure Transfer (Never Actor Renaming):**
   - Partition train vs fresh-transfer splits by **distinct primal graph topologies** AND disjoint casts/props/genres (e.g., cyclic disguise ring & epistemic cascade DAG in `train` vs hub-and-spoke alibi star & interleaved even/odd cue-sync hypergraph in `fresh_transfer`).
   - Protect `sealed_confirm` splits behind private `StagecraftKeyring` HMAC-SHA256 attestation and keep zero solution fields in `public_puzzle`.
4. **Counterfactual Mid-Production Repair:**
   - Lock already-performed past gates `0 .. cut-1` (`cut = G // 2`) as immutable, inject a mid-show theatrical disruption (shattered prop / jammed costume clasp / shifted cue) that strictly invalidates the original trajectory, and score both exact validity AND minimal Hamming edit distance (or certified `UNSAT` when repair is impossible).
5. **MAM-02 Scoring & Strict Hard Floor (`TRM`, `LDT`, `BLC`, `EBR`):**
   - Enforce **Exact Constraint Satisfaction** (or exact `UNSAT` certification) as an unforgiving **hard floor**: any single violated constraint receives **`0.0` Verified Staging Quality**.
   - Track exact compute cost (`lattice_steps`, `backtracks_or_revisions`, `oracle_checks`, `mam02_compute_efficiency`) alongside fresh-structure transfer and counterfactual repair.
   - Explicitly tag symbolic reference policies as `algorithmic_reference_baseline_not_neural`.
6. **SweepWeave 0.1.9 Compilation Hygiene:**
   - Compile playable productions directly from verified constraint instances with `css_theme`, `debug_mode`, `display_mode`, 3-layer `actual`/`pValue`/`p2Value` variables, non-constant option gating leaving `>= 2` unconditional baseline choices per encounter, and a strictly lowest-desirability fallback ending.
   - Require `0` SweepWeave validator errors, `28/28` quality gate pass, and `0` dead ends in `preflight_first_pass.py`.

## 3. Portable Verification Commands (Repo Root)

```bash
# Run Stagecraft CSP engine, independent width-scaling sweep & MAM-02 scorecard
PYTHONIOENCODING=utf-8 python storyworlds/stagecraft/stagecraft_engine.py

# Compile & gate the playable SweepWeave 0.1.9 Stagecraft storyworld
PYTHONIOENCODING=utf-8 python storyworlds/stagecraft/build_stagecraft_storyworld.py

# Run full 8-test Stagecraft acceptance suite
PYTHONIOENCODING=utf-8 python -m unittest discover -s storyworlds/stagecraft/tests -p "test_*.py" -v
```
