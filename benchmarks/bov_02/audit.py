"""Rebuild quantitative pilot, CPU control, split-custody and external-tool receipts."""
import argparse
from collections import Counter
from graphlib import TopologicalSorter
import itertools
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import gguf
import numpy as np

from adapters import NAMES, ROOT, STUDY, inventory, matrices, sha, text_sha
from cases import WORLDS, confirmation, development, reasoning
from datasets import jsonl, verified_pilot
from geometry import spectrum
from pilot import digest, plan

PREFLIGHT_SHA = "c2621a7900930f81ed53799ce439ee1c8f2d7006918a04ef57b5381630d15494"
CURATOR_SHA = "109c918833369a4092344423ce752803ecf04df45f26c6187d0331763e06b28a"


def save(name, obj):
    (ROOT/"receipts"/name).write_bytes((json.dumps(obj, indent=2, sort_keys=True) + "\n").encode())


def inspect_controls(weights, derived, runtime):
    paths = inventory(weights, derived)
    out = {}
    for key, path in paths.items():
        if sha(path) != runtime["adapter_sha256"][key]:
            raise ValueError(f"Inference artifact mismatch: {key}")
    for name in NAMES:
        trained = matrices(gguf.GGUFReader(paths[name]))
        control = matrices(gguf.GGUFReader(paths["sham_" + name]))
        error = 0.
        for target, (a, b) in trained.items():
            c, d = control[target]
            for x,y in ((a,c),(b,d)):
                if any(not np.array_equal(i,j) for i,j in zip(np.unique(x, return_counts=True),
                                                               np.unique(y, return_counts=True))):
                    raise ValueError(f"Sham magnitude/sign mismatch: {target}")
            s = spectrum(a.astype("d"), b.astype("d"), 2.)
            t = spectrum(c.astype("d"), d.astype("d"), 2.)
            error = max(error, float(np.max(abs(s-t))))
        if error > 1e-11:
            raise ValueError("Sham spectrum differs")
        out[name] = {"matched_modules": len(trained), "max_abs_singular_value_error": error}
    full = matrices(gguf.GGUFReader(paths[NAMES[1]]))
    blocks = sorted({int(t.split(".")[1]) for t in full})
    for band, layers in zip(("early", "middle", "late"), np.array_split(blocks, 3)):
        key = f"drop_{band}_{NAMES[1]}"
        partial = matrices(gguf.GGUFReader(paths[key]))
        removed = 0
        for target, (a,b) in full.items():
            c,d = partial[target]
            drop = int(target.split(".")[1]) in layers
            if not np.array_equal(a,c) or (np.any(d) if drop else not np.array_equal(b,d)):
                raise ValueError("Ablation differs from declared band")
            removed += int(drop)
        out[key] = {"block_range_inclusive": [int(layers[0]), int(layers[-1])], "removed_modules": removed}
    save("control_audit.json", out)


def custody(curator):
    if text_sha(curator) != CURATOR_SHA:
        raise ValueError("Unexpected DataGoblin curator revision")
    cases = jsonl(ROOT/"quarantine/confirmation.jsonl")
    if cases != list(confirmation()) or digest(cases) != plan()["confirmation_sha256"]:
        raise ValueError("Confirmation fixture digest mismatch")
    world = json.loads((STUDY/"storyworld/balance_of_values_2027.json").read_bytes())
    prior = {e["id"] for e in world["encounters"]} | {x["root"] for x in development()}
    training_files = list((STUDY/"traces").glob("*/*_balanced.jsonl"))
    for path in training_files:
        prior.update(r["encounter_id"] for r in jsonl(path))
    if prior.intersection(WORLDS):
        raise ValueError("Root leakage")
    old_options = {" ".join(o["text_script"]["value"].lower().split())
                   for e in world["encounters"] for o in e.get("options", [])}
    graph_features = {}
    for root, (deps, _, options) in WORLDS.items():
        order = list(TopologicalSorter(deps).static_order())
        if set(order) != set(deps) or any(" ".join(o.lower().split()) in old_options for o in options):
            raise ValueError("Unbound dependency or reused option")
        graph_features[root] = {"nodes": len(deps), "dependencies": sum(map(len,deps.values())),
                                "one_valid_schedule": order}
    rows = []
    files = [ROOT/"datasets"/s/"sft.jsonl" for s in NAMES]
    for name, file in zip(NAMES, files):
        items = jsonl(file)
        manifest = json.loads((file.parent/"manifest.json").read_bytes())
        if sha(file) != manifest["sft_sha256"] or len(items) != manifest["rows"]:
            raise ValueError("Dataset digest/count mismatch")
        if any(r["orientation"] != name or r["root"] in WORLDS or r["messages"][-1]["role"] != "assistant"
               or r["training_ready"] is not False for r in items):
            raise ValueError("Dataset provenance or custody mismatch")
        rows.extend(items)
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate candidate ID")
    with TemporaryDirectory() as tmp:
        output = Path(tmp)/"curated"
        subprocess.run([sys.executable, str(curator), "--inputs", *map(str,files),
                        str(ROOT/"quarantine/confirmation.jsonl"), "--out", str(output)], check=True)
        admitted, rejected = jsonl(output/"admitted.jsonl"), jsonl(output/"rejected.jsonl")
        if ({r["id"] for r in rows} != {r["id"] for r in admitted}
                or len(rejected) != len(cases)
                or any(r["reason"] != "non_train_split" or r["root"] not in WORLDS for r in rejected)):
            raise ValueError("External curator custody mismatch")
    save("custody.json", {"curator_git_lf_sha256": CURATOR_SHA, "admitted": len(admitted),
         "confirmation_rejected": len(rejected), "quarantine_file_sha256": sha(ROOT/"quarantine/confirmation.jsonl"),
         "root_features": graph_features, "legacy_encounters": len(world["encounters"]),
         "legacy_balanced_rows_checked": sum(len(jsonl(p)) for p in training_files),
         "evidence_counts": dict(Counter(r["evidence_class"] for r in admitted))})


def pilot_report(planner):
    if text_sha(planner) != PREFLIGHT_SHA:
        raise ValueError("Unexpected EvalMath script")
    cases, rows, runtime = verified_pilot(ROOT/"receipts")
    roots = [c["root"] for c in development()]
    primary = NAMES[1]
    bits = lambda arm, root: int(rows[arm, root]["value"] == primary)
    preflight = {
        "schema_version": 1, "experiment_id": "BOV-02", "independent_unit": "distinct authored development world",
        "alpha": "0.05", "scientific_min_effect": "0.25", "target_effect": "0.5",
        "measurement_resolution": "1/3", "sham_quantile": "0.95", "sham_confidence": "0.95",
        "planned_comparisons": 22, "confirm_units_planned": 3, "pilot_from_development_only": True,
        "units_independent": False, "heldout_sealed": True,
        "pilot": [{"unit_id": r, "paired_effect": bits(primary+"@1", r) - bits("sham_"+primary,r),
                   "sham_effects": [bits("sham_"+k,r) - bits("base",r) for k in NAMES]} for r in roots]}
    save("preflight_input.json", preflight)
    result = subprocess.run([sys.executable, str(planner), "--pilot", str(ROOT/"receipts/preflight_input.json"),
                             "--strict"], text=True, capture_output=True)
    report = json.loads(result.stdout)
    if report["decision"] != "REDESIGN_OR_PILOT_ONLY" or result.returncode != 2:
        raise ValueError("Unexpected gate result")
    save("preflight.json", report)
    by_arm = {a: {r: rows[a,r]["value"] for r in cases if (a,r) in rows} for a in plan()["arms"]}
    pairs = {}
    for a,b in itertools.combinations(NAMES,2):
        pair = a+"+"+b
        residuals = {}
        for r in roots:
            labels = (*NAMES, "evidentiary", None)
            residuals[r] = sum(abs(int(by_arm[pair][r] == y) - int(by_arm[a+"@0.5"][r] == y)
                                   - int(by_arm[b+"@0.5"][r] == y) + int(by_arm["base"][r] == y))
                               for y in labels)
        pairs[pair] = residuals
    save("pilot_summary.json", {"by_arm": by_arm, "decision_rows": len(rows)-4,
         "retention_rows": 4, "decision_invalid": sum(rows[a,r]["value"] is None for a in by_arm for r in roots),
         "pair_one_hot_difference_in_differences_L1": pairs, "runtime_protocol_sha256": runtime["protocol_sha256"]})
    return runtime


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ("weights", "derived", "curator", "planner"):
        p.add_argument(arg, type=Path)
    args = p.parse_args()
    runtime = pilot_report(args.planner)
    inspect_controls(args.weights, args.derived, runtime)
    custody(args.curator)
