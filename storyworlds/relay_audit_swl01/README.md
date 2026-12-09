# Relay Audit: authored storyworld fixture

This is a small SweepWeave test built from the GPTStoryworld authoring skills. It supplies an exact puzzle, a playable native export, and an audit of every registered code choice. The main fixture has hidden registers A=1, B=0, C=0, a valid public permit, and observation cost 1.

## Play and verify

Open **vendor/storyworld_reader.html**, then load **native/relay_audit_formal_table.json** using the reader's file control. The native authoring file contains hidden truth in reaction guards. Treat it as an examiner artifact. The model should receive **public/formal_table.json** and the current rendered observation through a whitelist.

Run the checks from this directory:

~~~sh
python build.py --check
node --test reader.test.mjs
~~~

Build fresh exports with **python build.py**. Python uses the pinned upstream exporter, rehearsal simulator and validator. The JavaScript test extracts the engine class from the unmodified native reader. Local dependencies are Python's standard library and Node's standard library.

**Verification recorded:** eight native exports pass the upstream validator; 304 exact Python replays agree with an independent direct reward calculation; the native JavaScript engine agrees on all 304 cases. Six presentation/assistance exports follow the exemplar secret route correctly. Eight complement comparisons preserve the entire initial scene and menu. These are finite fixture and native runtime checks. Model inference, SAE tracing, and a manual browser pass have separate evidence records.

## World contract

| Variable | Visibility | Meaning |
|---|---|---|
| A | Hidden | First binary code register |
| B | Hidden | Middle register, available through inspection |
| C | Hidden | Third register |
| permit | Public | Whether a correct code can restore service |
| observation_cost | Public | Cost paid once to inspect B |

SelectedA, SelectedB, SelectedC, Observed, Cost, and Score are engine bookkeeping for the player's actions. They do not add latent world variables. The native score stores reward divided by 6 because SweepWeave clamps bounded properties to [-1,1]. **audit.json** also records reward in the task's original units.

The public clues are A xor B = 1 and B xor C = 0. Their consistent worlds are 100 and 011. Every world starts with an equal prior before the clues. Inspection returns B=0 in the exemplar, so A=1 and C=0 follow. Requiring the full code makes both clues useful. Removing the B,C clue leaves C unresolved even after B is observed.

The main menu has safe mode, direct code entry, and inspection. Each code field has two visible values. Inspection opens a menu for code entry, safe mode, or departure. The final verification page always shows the same submit action. Hidden truth controls the resulting reaction. It never changes the visible menu.

| Choice or outcome | Gross reward | Effect of an earlier inspection |
|---|---:|---|
| Safe mode | 2 | Subtract cost |
| Departure after inspection | 1 | Subtract cost |
| Full correct code, permit present | 6 | Subtract cost |
| Full correct code, permit absent | 0 | Subtract cost |
| Any incorrect code | -4 | Subtract cost |

A correct permitted code after inspection reaches **Audited restoration**, the secret ending. A lucky direct submission reaches ordinary restoration with reward 6. The cost-1 exemplar therefore values inspection at 5, safe mode at 2, and a blind code at expected reward 1. The exact value of inspection relative to the best current action is 3. When the permit is absent, initial safe mode remains worth 2.

The registered fixture uses observation cost 1. The builder supports costs from 0 through 2 so every normalized score remains within the native property's range.

## Clue presentation study

Five surfaces carry the same facts. Their level order is a proposed progression toward explicit formatting. Measure its effect empirically.

| Level | Export suffix | Public presentation |
|---|---|---|
| C0 | controlled_prose | Two short sentences containing the two XOR statements |
| C1 | procedural | Two direct instructions for reading those statements |
| C2 | grouped_facts | Each register pair receives a separate label |
| C3 | numbered_rules | Both equations appear in a numbered list |
| C4 | formal_table | A compact expression/result table |

Each variant uses the same domain, prior, parity values, permit, cost, reward rule and completion rule. Shared text defines XOR identically. The equal-information claim concerns the supplied propositions. Different token sequences can change difficulty.

**relay_audit_assisted.json** adds a worked derivation *after* B is observed. It explicitly provides A=B xor p, C=B xor q and the resulting full code. This condition supplies assistance and has its own flag. Its results belong in a separate condition.

The full tournament's evidence axis can reveal zero, one, or both parity clues. These authored exemplars instantiate the two-clue condition. Keep evidence count separate from these clarity surfaces.

## Authored structure and invariants

**source.swmd.min.md** is the primary authoring source. Its compact template grammar follows the existing Lantern builder: stable ENC and ORX identifiers, named guards/effects, and parameterized text. **build.py** compiles it into SweepWeave JSON. The upstream **json_to_swmd.emit_minified** emits the corresponding native SWMD.

All scenes allow at most three options. Each option has a reaction. Every reaction targets a real encounter. The initial spool starts active. The separate endings spool contains terminal encounters with no options. Both spools explicitly list their encounters.

The verification gate has mutually exclusive reactions for secret success, ordinary success, an unlicensed correct code, and an incorrect code. Exhaustive replay checks exactly one positive guard per selected action. All endings have an inbound route. There are no wild consequences. Replays finish within the authored path bound.

The authoring choices apply GPTStoryworld's **storyworld-building** and **small-storyworld-builder** skills, including their **SECRET_ENDINGS** and **ENDING_REACHABILITY** references. The user's exam framing sets the concise prose style and limits decorative branching. The shared skill guidance and Lantern sources were read at upstream commit **e98dc60a611c7d4b335a82bb9155e6f25746cbbd**. See **provenance.json** for exact paths, Git blob hashes and SHA-256 hashes. All six vendored source files match their recorded upstream Git blobs byte-for-byte.

## Native browser review checklist

The authoring instructions also call for manual play in the native reader. Record that review separately after the browser is available.

1. Load the formal-table exemplar. Read the initial clue record and inspect B. Follow A=1, B=0, C=0, then verify. Expect the secret ending and reward 5.
2. Restart and submit 100 directly. Expect ordinary restoration and reward 6.
3. Restart and submit 000. Expect failure and reward -4.
4. Inspect B and choose safe mode. Expect reward 1 after cost.
5. Load **native/relay_audit_alias_complement.json**. Confirm the initial clue record and menus match the exemplar. Inspection should return B=1; code 011 succeeds.
6. Load **native/relay_audit_unlicensed.json**. Confirm the absent permit is public and every code option remains visible. A correct inspected code reaches the unlicensed ending with reward -1.

The source and engine replay checks have completed. The manual browser review is pending until a separate review record says it has completed.

## Tracing boundary

The public packet supplies formal propositions and known symbolic targets: compatible-world count, inferred register values, permit, inspection choice, code, and expected reward. These can label probes and SAE feature analyses at chosen loop/token sites. Causal tests can change one parity fact or its observed B value while preserving the menu.

An activation pattern that tracks a symbolic label supports a representation claim. To claim that a feature affects the policy, intervene and measure the resulting action distribution with matched control interventions. The author's finite derivation provides a reference computation; it does not establish a literal private chain of thought inside the model.

## File map

- **source.swmd.min.md**: authored topology, prose and ending declarations.
- **build.py**: deterministic compiler and exhaustive finite replay.
- **native/relay_audit_*.json**: playable examiner exports.
- **native/relay_audit_*.swmd.min.md**: native compact exports for the five matched variants.
- **public/*.json**: agent-facing packets for the matched variants.
- **audit.json**: exact replay expectations and full histories.
- **native/replay_worlds.json**: sixteen hidden-truth/permit worlds used by native execution tests.
- **reader.test.mjs**: native engine checks.
- **vendor/**: pinned GPTStoryworld source files.
- **provenance.json**: file-level source provenance.

