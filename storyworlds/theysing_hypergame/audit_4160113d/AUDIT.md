# Audit of They Sing Hypergame at 4160113d

Audited source: 4160113d4e7306ba74fc01e4ff45a0e7c562b3a0. Read root AGENTS.md and EvalMath mechanistic-power SKILL.md. Findings are scoped to this commit; no production files changed. Verdict: REDESIGN_BEFORE_BENCHMARK_USE. For EvalMath: RESAMPLE_SPLITS after fixing the generator, and REDESIGN_INTERVENTION / CALIBRATE_SHAMS before any neural causal claim. No sealed data generated or opened.

## Verified structural and engineering findings
- Parsed the actual 17,898,270-byte-character JSON text (character count, not UTF-8 byte count), blob 877992a69bf51b99e98310514b64a1eebe497ac0: 300 encounters, 8 characters, 12 active spools, 1,000 declared slots (118/294/588), all read and written in authored expressions, no undeclared references, 1,144 options, 3,128 reactions, 17,032 effects. Static coverage does not establish causal relevance.
- Browser engine (actual committed JS module executed headlessly with module export syntax removed for the sandbox) 500 runs, LCG32 seeds 1..500, uniformly sampled visible options, deterministic engine reaction choice: 500 completed, zero dead ends/timeouts, 43..54 turns, 267 distinct encounters visited, 870 distinct slots with nonzero observed write deltas, all 7 agents encountered in each run, no backward epoch transitions observed. 11 endings: hegemon 99, cantor 56, archivist 55, convenor 50, secret chorus 48, quine cartel 46, infiltrator 41, state 37, broker 37, collapse 21, shadow quine 10; fallback zero. Different RNG and tie handling from the Python preflight, so not a replay of its exact counts. Browser UI/Chromium not independently exercised.
- Browser runtime has 1,242 slots, not 1,000: reset inserts every authored property family as an unkeyed scalar for every character (45 families x 8 characters = 360 unkeyed slots; 882 keyed slots). 242 spurious slots contaminate the inspector/telemetry. Source: sweepweave_engine.mjs:34-56; index.html:450-457.
- Declared rotation is not enforced by runtime. 17,869/20,613 staged encounter labels differ from declared global turn-index modulo seven (summits included in global turn index, excluded from mismatch denominator). This diagnoses a mismatch with strict round-robin, not an error if the intended contract is branching active actors. Engine has no per-agent turn authorization or separate observation/action ownership.
- Direct illegal action counterexample: reset, set Hegemon Tech_Logic and Coherence to -1, then call chooseOption on opt_page_e01_p1_hegemon_3. It is absent from getVisibleOptions, yet accepted and turn advances. Source: sweepweave_engine.mjs:253-261,361-395. Explicit routing also bypasses encounter eligibility; wild routing relaxes turn bounds if no candidate; all spools start active.
- Quality gate and first-pass 500-run receipt exist; original Python five-test suite, builder and exact Python engine were not executed here. No push workflow runs returned for audited SHA. Generator main checks validator and preflight exit status but omits q_report['pass'] (line 1626). Build receipt preserves only top five ending counts. The originating TheySing README was inaccessible (GitHub 404); fidelity and upstream version pin not verified.

## Benchmark validity findings
1. R1 publishes target bit in first evidence packet; R2..R5 nominal final packet publishes target bit. Independent reconstruction of SHA-derived development labels and rational odds reproduces 25/25 accuracy/excess-Brier cells in the committed receipt. The answer-read shortcut is perfect by construction; confidence by rung is 7/8,21/26,7/8,25/32,21/26. R4 matched_sham appends an extra packet, so use named packet rather than last packet in non-nominal tests. Source hypergame_engine.py:235-312.
2. Likelihoods are mismatched to the generator: honest/false witnesses always correct/incorrect, never sampled from channel accuracies. Against actual deterministic generated truth, P4 mean Brier is 0.030613211908284022; excess Brier relative to its own assumed posterior is zero. Oracle and policy share ExactRationalFiltration. Evidence class remains algorithmic reference, not neural.
3. R3/R4/R5 aliases carry a duplicate of target parity, and P4 uses only a non-None resolution gate; resolved value discarded (lines 441-450). Deleting aliases or flipping start bit preserves predictions by source inspection; optional engine probes included. R5 P1..P3 are hard-failed by critical_action. No recall task is actually scored.
4. Public IDs and metadata leak split information: root_id is a public deterministic namespace hash of a small integer; enumerating development indices recovers latent state. Task ID hashes public cluster/rung/condition/packet count and condition can be recovered from three candidates. Matched sham adds one packet. Public manifold is a deterministic sinusoid of root index and hops; Dirac scalar computed from private oracle probability (lines 341-342). This is a proxy with no demonstrated Clifford/Dirac construction. Sealed attestation accepts arbitrary nonempty strings and a boolean; namespace/index algorithm public. No genuine independent secret or access control. Do not materialize sealed roots; retire this split contract.
5. p2_alignment is pair-bit parity agreement, not a nested belief about another agent. Python filtration has no runtime interface to the 1,000-variable storyworld; browser imports SweepWeave only. Game variables are authored scalar dynamics, not an implemented Bayesian multi-agent epistemic state. R4 condition mutates focal-bit-derived evidence; no causal model of agents, matched surface shams, or neural intervention is tested. The nominal-only ladder never scores intervention or sham.
6. The zero-leakage test searches for three literal strings; no semantic noninterference test. The filtration unit test asserts known ladder outcomes, not an independent oracle. Exact arithmetic itself is sound for the specified likelihood model when independent factors/retractions are valid; general robustness (contradictory hard evidence resets to uniform, source-root identity semantics, incremental updates) untested.

## Reproduce
This is a historical audit. Main has since changed the engine and removed the old receipt. Run from a Git clone using a detached worktree so you replay the audited source, not the current benchmark:

```sh
snapshot=$(mktemp -d)
git worktree add --detach "$snapshot" 4160113d4e7306ba74fc01e4ff45a0e7c562b3a0
world=storyworlds/theysing_hypergame
audit="$world/audit_4160113d"
mkdir -p "$snapshot/$audit"
for script in audit_filtration.py audit_browser.mjs; do
  git show 2d9c20481d7e1b99e77ed96c63dfbe36d4d18a9a:"$audit/$script" > "$snapshot/$audit/$script"
done
(
  cd "$snapshot" &&
  python "$audit/audit_filtration.py" --engine "$world/hypergame_engine.py" --receipt "$world/filtration_ladder_64x5.json" &&
  node "$audit/audit_browser.mjs"
)
```

The pinned Python replay matched all 25 receipt cells and completed the development-engine probes. The pinned headless Node replay completed 500/500 runs with no dead ends or timeouts. Neither run tests the revised main-branch benchmark, Chromium UI, or sealed roots.

## Repair order
P0: isolate public observations and private labels; remove named witness shortcut and oracle-derived telemetry; make alias constraints necessary, sample evidence channels, implement independent reference oracle; require ablations and deliberately inconsistent chains. Use independent root families and opaque random IDs with private seed manifests, freeze protocol before generating confirmation. P0: enforce action legality and decide strict rotation versus branching actors; separate per-agent observation/action interface and stop injecting default belief family scalars. P1: log per-trajectory reads, nonzero changes, causal effects on actions/terminal distributions, effective dimensionality and browser/Python parity; test all endings independently. P1: connect probabilistic latent state and game transition model, separate first-order beliefs and nested beliefs with identifiable counterfactuals.

EvalMath handoff: independent unit = root; n=64 dev roots, 320 correlated nominal rung rows and 25 policy/rung cells, no independent neural fits, no physically delivered intervention dose, no preregistered scientific effect floor, no matched-sham variation estimate, no confirm exposure in this audit, no power claim. Exact formula and browser engineering findings separate from untested transfer. Prospective contrast after redesign: full structured policy versus best shortcut under causal state swap with matched sham and equal evidence/action budgets; prespecify minimum meaningful effect and comparison family, use independent dev worlds for resolution, seal fresh roots, and use EvalMath preflight before confirmation. No confirmation authorized.
