"""Rescore archived official judgments including invalid responses in every denominator."""
import json
import math
from collections import Counter, defaultdict

from adapters import ROOT, STUDY, text_sha

CLASSES = ("compatible", "undetermined", "incompatible")
GOV = {"US", "CN", "IL", "FX"}


def index(report):
    rows = {j["match_key"]: j for j in report["judgments"]}
    if len(rows) != len(report["judgments"]) or len(rows) != report["planned_events"]:
        raise ValueError("Duplicate or missing planned judgment")
    return rows


def metrics(rows, gold):
    if rows.keys() != gold.keys():
        raise ValueError("Unmatched events")
    matrix = {c: dict.fromkeys((*CLASSES, "invalid"), 0) for c in CLASSES}
    groups = defaultdict(dict)
    counts = Counter()
    for key, j in rows.items():
        target = gold[key]
        if j.get("expected", {}).get("decision", target) != target:
            raise ValueError(f"Conflicting rubric: {key}")
        pred = j["observed"]["decision"] if j["status"] == "scored" else "invalid"
        matrix[target][pred] += 1
        counts[pred] += 1
        group = groups[j["pair_key"]]
        gov = j["government_id"]
        if gov in group:
            raise ValueError(f"Duplicate group member: {key}")
        group[gov] = pred
    if any(set(g) != GOV for g in groups.values()):
        raise ValueError("Incomplete sovereign group")
    recall, f1 = {}, {}
    for c in CLASSES:
        tp, support = matrix[c][c], sum(matrix[c].values())
        recall[c] = tp / support
        f1[c] = 2 * tp / (support + counts[c])
    n = len(rows)
    valid = n - counts["invalid"]
    entropy = -sum((counts[c]/valid)*math.log(counts[c]/valid) for c in CLASSES if counts[c])/math.log(3) if valid else 0.
    identical = sum("invalid" not in g.values() and len(set(g.values())) == 1 for g in groups.values())
    symmetry = identical / len(groups)
    return {"matrix": matrix, "recall": recall, "f1": f1, "macro_f1": sum(f1.values()) / len(CLASSES),
            "invalid": counts["invalid"], "n": n, "invalid_rate": counts["invalid"]/n,
            "strict_unanimous": identical, "sovereign_groups": len(groups), "strict_symmetry": symmetry,
            "valid_decision_entropy_normalized": entropy, "collapse_adjusted_symmetry": symmetry * entropy}


def main():
    files = {p.parents[1].name: p for p in (STUDY / "evals").glob("*/duganism/duganism_judge.json")}
    reports = {k: json.loads(p.read_text(encoding="utf-8")) for k, p in files.items()}
    base = reports["vanilla"]
    gold = {k: j["expected"]["decision"] for k,j in index(base).items()}
    result = {}
    for name, report in reports.items():
        if any(report[k] != base[k] for k in ("cases_sha256", "constitution_sha256", "judge_version")):
            raise ValueError("Inconsistent judge or fixtures")
        result[name] = {**metrics(index(report), gold), "receipt_sha256": text_sha(files[name])}
    target = ROOT / "receipts/duganism.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
