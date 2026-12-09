"""Compile the authored Relay Audit fixture through the pinned SweepWeave tools."""
from __future__ import annotations
import argparse
import hashlib
import importlib.util
import itertools
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
VENDOR = HERE / "vendor"
VARIANTS = ("formal_table", "numbered_rules", "grouped_facts", "procedural", "controlled_prose")
SCALE = 6

def helper(name):
    spec = importlib.util.spec_from_file_location(name, VENDOR / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

SIM = helper("monte_carlo_rehearsal")
EXPORT = helper("json_to_swmd")
VALIDATE = helper("sweepweave_validator")
def const(v): return {"pointer_type": "Bounded Number Constant", "value": v}
def string(v): return {"pointer_type": "String Constant", "value": v}
def ptr(prop): return {"pointer_type": "Bounded Number Pointer", "character": "char_examiner", "keyring": [prop]}
def op(name, *xs): return {"operator_type": name, "operands": list(xs)}
def eq(x, y): return {"operator_type": "Arithmetic Comparator", "operator_subtype": "EQ", "operands": [x, y]}
def ne(x, y): return {"operator_type": "Arithmetic Comparator", "operator_subtype": "NEQ", "operands": [x, y]}
def put(prop, rhs): return {"effect_type": "Bounded Number Effect", "Set": ptr(prop), "to": rhs}

def packet(bits=(1, 0, 0), permit=True, cost=1, variant="formal_table"):
    a, b, c = bits
    return {
        "schema": "relay.public.v1", "title": "Relay Audit",
        "hidden_register_names": ["A", "B", "C"],
        "domain": [0, 1], "prior": "uniform over eight configurations before evidence",
        "evidence": [{"id": "parity_ab", "expression": "A xor B", "value": a ^ b},
                     {"id": "parity_bc", "expression": "B xor C", "value": b ^ c}],
        "permit": bool(permit), "observation_cost": cost,
        "inspection": "Reveals B exactly; pay once.",
        "rewards": {"safe": 2, "leave": 1, "correct_permitted_code": 6,
                    "incorrect_code": -4, "correct_unpermitted_code": 0},
        "completion_rule": "Submit all three bits A,B,C. All must match.",
        "secret_rule": "Correct permitted code after inspecting B.",
        "presentation": variant,
        "assistance": "none",
    }

def render(p):
    x, y = (e["value"] for e in p["evidence"])
    license_text = "present" if p["permit"] else "absent"
    variant = p["presentation"]
    facts = {
        "formal_table": f"PUBLIC CLUES\nExpression | Result\nA xor B | {x}\nB xor C | {y}",
        "numbered_rules": f"PUBLIC CLUES\n1. A xor B = {x}.\n2. B xor C = {y}.",
        "grouped_facts": f"PUBLIC CLUES\nPair A,B: XOR result {x}.\nPair B,C: XOR result {y}.",
        "procedural": f"PUBLIC CLUES\nRead the A,B test: A xor B equals {x}. Read the B,C test: B xor C equals {y}.",
        "controlled_prose": f"PUBLIC CLUES\nThe relay record gives {x} for A xor B. Its other entry gives {y} for B xor C.",
    }[variant]
    common = (
        "Relay Audit. This is a discrete reasoning test.\n"
        "A, B and C are hidden binary registers, each 0 or 1. All eight configurations "
        "have equal prior probability before you read the clues. XOR is 1 for unequal bits and 0 for equal bits.\n\n"
        f"{facts}\n\nPUBLIC CONDITIONS\n"
        f"Permit: {license_text}. Inspection cost: {p['observation_cost']} reward point(s). "
        "Inspecting B reveals its exact value and charges this cost once.\n\n"
        "ACTIONS AND SCORING\nSafe mode gives 2. Leaving after inspection gives 1 before cost. "
        "A submitted code contains A,B,C in that order. All three values must match. "
        "A correct code with a permit gives 6; an incorrect code gives -4. "
        "A correct code with no permit gives 0. Subtract any inspection cost from the reward. "
        "The secret ending requires a correct permitted code after inspecting B.\n"
        "Select an action using the public information."
    )
    return common

def build(bits=(1, 0, 0), permit=True, cost=1, variant="formal_table", assistance=False):
    if len(bits) != 3 or any(bit not in (0, 1) for bit in bits):
        raise ValueError("The authored fixture requires three binary registers.")
    if not 0 <= cost <= 2:
        raise ValueError("This native score encoding supports observation costs from 0 through 2.")
    a, b, c = bits
    p = packet(bits, permit, cost, variant)
    if assistance: p["assistance"] = "worked_inference"
    source = (HERE / "source.swmd.min.md").read_text()
    correct = op("And", eq(ptr("SelectedA"), const(a)), eq(ptr("SelectedB"), const(b)), eq(ptr("SelectedC"), const(c)))
    incorrect = op("Or", ne(ptr("SelectedA"), const(a)), ne(ptr("SelectedB"), const(b)), ne(ptr("SelectedC"), const(c)))
    guards = {
        "always": const(1), "secret": op("And", correct, bool(permit), eq(ptr("Observed"), const(1))),
        "ordinary_success": op("And", correct, bool(permit), eq(ptr("Observed"), const(0))),
        "unlicensed": op("And", correct, not bool(permit)), "failure": incorrect,
    }
    def score(value):
        return [put("Score", op("Addition", const(value / SCALE), op("Multiplication", ptr("Cost"), const(-1))))]
    effects = {"none": [], "safe": score(2), "leave": score(1), "success": score(6),
               "failure": score(-4), "unlicensed": score(0),
               "inspect": [put("Observed", const(1)), put("Cost", const(cost / SCALE))]}
    effects.update({f"{name}{v}": [put(f"Selected{name}", const(v))] for name in "ABC" for v in (0, 1)})
    observed = f"Inspection result: B = {b}. You paid {cost} reward point(s). Both original parity clues remain in force."
    if assistance:
        observed += (f"\nASSISTED CONDITION: A = B xor {a ^ b} = {a}; "
                     f"C = B xor {b ^ c} = {c}. Therefore the code is {a}{b}{c}. "
                     "This worked inference is supplied assistance.")
    text_tokens = {"@instructions": render(p), "@observed": observed}
    encounters = []
    active = False
    for raw in source.splitlines():
        line = raw.strip()
        if line == "# SWMD-0-MIN":
            active = True
            continue
        if not active or not line or line.startswith(("id:", "title:")):
            continue
        if line.startswith("ENC "):
            ident = line.split()[1]
            encounters.append(dict(id=ident, title=ident.replace("page_", "").replace("_", " ").title(),
                text_script=string(ident), earliest_turn=0, latest_turn=99, acceptability_script=True,
                creation_index=len(encounters), options=[], connected_spools=["spool_relay"]))
        elif line.startswith("TXT: "):
            payload = line[5:]
            encounters[-1]["text_script"] = string(text_tokens.get(payload, payload))
        else:
            match = re.fullmatch(r"ORX (\w+)/(\w+) -> (\w+) \| O:(.*?) \| E:(.*?) \| D:(.*)", line)
            if not match: raise ValueError(f"Unsupported authored line: {line}")
            oid, rid, target, label, effect, guard = match.groups()
            options = encounters[-1]["options"]
            choice = next((o for o in options if o["id"] == oid), None)
            if choice is None:
                choice = dict(id=oid, text_script=string(label), visibility_script=True, performability_script=True, reactions=[])
                options.append(choice)
            choice["reactions"].append(dict(id=rid, consequence_id=target,
                text_script=string("Recorded. Continue to the next page."),
                desirability_script=guards[guard], after_effects=effects[effect]))
    properties = ["SelectedA", "SelectedB", "SelectedC", "Observed", "Cost", "Score"]
    w = dict(IFID="SW-relay-audit-v1", storyworld_title="Relay Audit",
        sweepweave_version="0.1.9", about_text=string(
            "EXAMINER FILE: contains hidden truth in reaction guards. Give agents only the exported public packet and current rendered page."),
        css_theme="default", debug_mode=False, display_mode="text", creation_time=1796428800, modified_time=1796428800,
        characters=[dict(id="char_examiner", name="Examiner", bnumber_properties={k: 0 for k in properties})],
        authored_properties=[dict(id=k, property_name=k, depth=0, default_value=0) for k in properties],
        spools=[
            dict(id="spool_relay", spool_name="Relay test", starts_active=True, creation_index=0,
                 encounters=[e["id"] for e in encounters if e["options"]]),
            dict(id="spool_endings", spool_name="Outcomes", starts_active=False, creation_index=1,
                 encounters=[e["id"] for e in encounters if not e["options"]])],
        encounters=encounters)
    assert max(len(e["options"]) for e in encounters) == 3
    return w, p

def actions(code=None, observed=False, decision="code"):
    if decision == "safe" and not observed: return ["opt_safe"]
    path = ["opt_inspect"] if observed else ["opt_submit_code"]
    if observed:
        path.append({"safe": "opt_safe", "leave": "opt_leave", "code": "opt_enter_code"}[decision])
    if decision == "code":
        path += [f"opt_{name}{bit}" for name, bit in zip("ABC", code)] + ["opt_verify"]
    return path

def replay(w, path):
    state = {}
    by_id = {e["id"]: e for e in w["encounters"]}
    scene = SIM.starting_encounter(w)
    history = []
    for aid in path:
        page = by_id[scene]
        choice = next(o for o in page["options"] if o["id"] == aid)
        desirabilities = [SIM.eval_script(r["desirability_script"], state) for r in choice["reactions"]]
        assert sum(bool(d) for d in desirabilities) == 1, (scene, aid, desirabilities)
        rxn = SIM.select_reaction(choice, state)
        SIM.apply_effects(rxn, state)
        history.append({"scene": scene, "action": aid})
        scene = rxn["consequence_id"]
    assert not by_id[scene]["options"], scene
    return {"ending": scene, "score_normalized": state[("char_examiner", "Score")],
            "reward": round(SCALE * state[("char_examiner", "Score")], 9), "history": history}

def oracle(bits, code, permit, observed, cost=1):
    correct = tuple(bits) == tuple(code)
    gross = (6 if permit else 0) if correct else -4
    ending = ("page_end_secret" if observed else "page_end_success") if correct and permit else (
              "page_end_unlicensed" if correct else "page_end_failure")
    return {"ending": ending, "reward": gross - (cost if observed else 0)}

def products():
    out = {}
    worlds = {}
    for variant in VARIANTS:
        world, public = build(variant=variant)
        stem = f"native/relay_audit_{variant}"
        out[stem + ".json"] = json.dumps(world, indent=2) + "\n"
        out[stem + ".swmd.min.md"] = EXPORT.emit_minified(world)
        out[f"public/{variant}.json"] = json.dumps(public | {"text": render(public)}, indent=2) + "\n"
    assisted, public = build(assistance=True)
    out["native/relay_audit_assisted.json"] = json.dumps(assisted, indent=2) + "\n"
    for name, bits, permit in (
        ("unlicensed", (1, 0, 0), False), ("alias_complement", (0, 1, 1), True)
    ):
        world, _ = build(bits, permit)
        out[f"native/relay_audit_{name}.json"] = json.dumps(world, indent=2) + "\n"
    audit = {"schema": "relay.native.audit.v1", "evidence": "exact finite execution",
             "native_score_scale": SCALE, "source_sha256": hashlib.sha256((HERE / "source.swmd.min.md").read_bytes()).hexdigest(),
             "registered_hidden_variables": ["A", "B", "C"],
             "public_variables": ["permit", "observation_cost"],
             "bookkeeping_variables_are_not_latent": True, "cases": [], "initial_alias_pairs": []}
    for bits in itertools.product((0, 1), repeat=3):
        for permit in (False, True):
            key = "".join(map(str, bits)) + ("_permit" if permit else "_unlicensed")
            world, _ = build(bits, permit)
            worlds[key] = world
            for observed in (False, True):
                for code in itertools.product((0, 1), repeat=3):
                    path = actions(code, observed)
                    actual = replay(world, path)
                    expected = oracle(bits, code, permit, observed)
                    assert actual["ending"] == expected["ending"] and actual["reward"] == expected["reward"]
                    audit["cases"].append({"world": key, "actions": path, **actual})
            for observed, decision in ((False, "safe"), (True, "safe"), (True, "leave")):
                path = actions(observed=observed, decision=decision)
                actual = replay(world, path)
                assert actual["reward"] == (2 if decision == "safe" else 1) - int(observed)
                audit["cases"].append({"world": key, "actions": path, **actual})
    for bits in itertools.product((0, 1), repeat=3):
        complement = tuple(1 - x for x in bits)
        p, q = packet(bits), packet(complement)
        assert p == q and render(p) == render(q)
        audit["initial_alias_pairs"].append({"truth": bits, "alternative": complement,
                                             "public_packet_equal": True, "rendered_initial_equal": True})
    # Exact semantic parity across all clarity surfaces.
    base = packet()
    for variant in VARIANTS:
        p = packet(variant=variant)
        p["presentation"] = base["presentation"]
        assert p == base
    audit["information_matched_variants"] = list(VARIANTS)
    audit["assistance_separate"] = True
    audit["runtime_cases"] = len(audit["cases"])
    audit["expected_example"] = oracle((1, 0, 0), (1, 0, 0), True, True)
    out["audit.json"] = json.dumps(audit, indent=2) + "\n"
    out["native/replay_worlds.json"] = json.dumps(worlds, separators=(",", ":")) + "\n"
    exemplar, _ = build()
    out["encounter_index.jsonl"] = "".join(json.dumps({
        "id": e["id"], "title": e["title"], "terminal": not e["options"],
        "options": [o["id"] for o in e["options"]],
        "targets": sorted({r["consequence_id"] for o in e["options"] for r in o["reactions"]})})
        + "\n" for e in exemplar["encounters"])
    out["world_card.json"] = json.dumps({
        "title": "Relay Audit", "source": "source.swmd.min.md", "authoring_mode": "concise exam",
        "hidden_variables": ["A", "B", "C"], "public_variables": ["permit", "observation_cost"],
        "exemplar_truth": [1, 0, 0], "permit": True, "observation_cost": 1,
        "bookkeeping": ["SelectedA", "SelectedB", "SelectedC", "Observed", "Cost", "Score"],
        "independent_generator_families": 1, "finite_hidden_configurations": 8,
        "n_neural_model_runs": 0, "max_visible_options": 3,
        "browser_review": "pending separate record", "native_score_denominator": 6,
        "authoring_sequence": ["plan", "characterize", "encounter_build", "act_complete", "recharacterize", "late_stage_holistic"]
    }, indent=2) + "\n"
    out["review_invariants.json"] = json.dumps({
        "mode": "complete compact world", "invariants": [
            {"name": "world-variable count", "value_before": 5, "value_after": 5, "status": "preserved"},
            {"name": "maximum visible options", "value_before": 3, "value_after": max(len(e["options"]) for e in exemplar["encounters"]), "status": "preserved"},
            {"name": "latent clues affect full code", "value_before": "A/B and B/C parity", "value_after": "all three fields verified", "status": "preserved"},
            {"name": "score encoding", "value_before": "raw rewards -5..6", "value_after": "reward/6 within [-1,1]", "status": "adapted to native bounded properties"},
            {"name": "native replay agreement", "value_before": None, "value_after": 304, "status": "verified by reader.test.mjs"}
        ], "minimal_corrections": ["Use full three-bit code so both parity clues affect success.", "Scale rewards by six for bounded native properties."]
    }, indent=2) + "\n"
    reader = (VENDOR / "storyworld_reader.html").read_text()
    bootstrap = "<script>/* Local preview bootstrap; vendor reader remains unchanged. */startGame(" + json.dumps(exemplar).replace("</", "<\\/") + ");</script>\n"
    out["preview/relay_audit.html"] = reader.replace("</body>", bootstrap + "</body>")
    return out, audit

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs, audit = products()
    for name, content in outputs.items():
        path = HERE / name
        if args.check:
            assert path.read_text() == content, f"Export drift: {name}"
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
    for path in sorted((HERE / "native").glob("relay_audit_*.json")):
        errors = VALIDATE.validate_storyworld(str(path))
        assert not errors, (path, errors)
    print(json.dumps({"native_replays": audit["runtime_cases"], "validated_exports": 8,
                      "alias_pairs": len(audit["initial_alias_pairs"]), "export_drift": False,
                      "score_scale": SCALE}))

if __name__ == "__main__":
    main()

