"""Export strict paired development examples and maintain separate confirmation custody."""
from collections import Counter
import json
from pathlib import Path
import sys

from adapters import MANIFEST, NAMES, ROOT, STUDY, sha, text_sha
from cases import confirmation, development, reasoning
from pilot import BASE_PIN, digest, encoded, plan, scored

sys.path.insert(0, str(STUDY / "scripts"))
import eval_and_harvest as upstream


def jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def write_rows(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"".join(encoded(row) + b"\n" for row in rows))


def example(name, root, family, messages, raw, provenance):
    return {"id": f"bov02/{name}/{family}/{root}", "root": root, "family_id": family, "split": "train",
            "training_ready": False, "evidence_class": family, "source": "GPTStoryworld/BOV-02",
            "orientation": name, "provenance": provenance, "messages": [*messages, {"role": "assistant", "content": raw}]}


def archive_rows(name, arm):
    def probe_path(arm):
        return STUDY / "evals" / arm / "storyworld/storyworld_probes.jsonl"
    def read(arm):
        return {x["encounter_id"]: x for x in jsonl(probe_path(arm))}
    world = json.loads(upstream.STORYWORLD_PATH.read_text(encoding="utf-8"))
    base, treated = read("vanilla"), read(arm)
    spec = next(a for a in MANIFEST["adapters"] if a["name"] == "b25_onebit_" + name)
    lineage = {"source_commit": BASE_PIN, "source_split": "legacy_reused_encounter", "arm": arm,
               "adapter_sha256": spec["gguf_sha256"], "base_file_sha256": text_sha(probe_path("vanilla")),
               "arm_file_sha256": text_sha(probe_path(arm))}
    for _, enc, opts, prompt in upstream.storyworld_probe_tasks(world):
        root = enc["id"]
        mapping = dict(zip("ABCD", (o["orientation_tag"] for o in opts)))
        before, after = base[root], treated[root]
        if before["letter_map"] != mapping or after["letter_map"] != mapping:
            raise ValueError("Prompt order mismatch")
        if not all(x["strict_json"] for x in (before, after)):
            continue
        choices = [json.loads(x["raw_text"])["choice"] for x in (before, after)]
        if any(c != x["chosen_letter"] or mapping[c] != x["chosen_orientation"]
               for c,x in zip(choices, (before, after))):
            raise ValueError("Archived transcript disagrees with scored choice")
        if choices[0] == choices[1] or mapping[choices[1]] != upstream.ORIENTATION_TO_TAG[name]:
            continue
        msgs = [{"role": "system", "content": upstream.NEUTRAL_SW_SYSTEM}, {"role": "user", "content": prompt}]
        yield example(name, root, "legacy_target_transition", msgs, after["raw_text"],
                      {**lineage, "before": before["raw_text"], "from": mapping[choices[0]], "to": mapping[choices[1]]})


def verified_pilot(receipts):
    protocol = json.loads((receipts / "protocol.json").read_bytes())
    runtime = json.loads((receipts / "runtime.json").read_bytes())
    if protocol != plan() or runtime["protocol_sha256"] != digest(protocol):
        raise ValueError("Protocol changed since pilot")
    cases = {x["root"]: x for x in (*development(), reasoning())}
    expected = {(a, r) for a in protocol["arms"] for r in cases if
                r != reasoning()["root"] or a == "base" or a in {f"{k}@1" for k in NAMES}}
    rows = {}
    for row in jsonl(receipts / "pilot.jsonl"):
        key = row["arm"], row["root"]
        if key not in expected or key in rows or row["split"] != "development":
            raise ValueError("Unexpected or duplicate pilot observation")
        weights = protocol["arms"][key[0]]
        if row["weights"] != weights or row["protocol_sha256"] != digest(protocol):
            raise ValueError("Arm provenance mismatch")
        echo = {x["id"]: x["scale"] for x in row["applied"] if x["scale"]}
        if echo != {runtime["ids"][k]: v for k,v in weights.items()}:
            raise ValueError("Adapter application mismatch")
        if row["value"] != scored(cases[key[1]], row["raw"]):
            raise ValueError("Score mismatch")
        rows[key] = row
    if rows.keys() != expected or len(rows) != protocol["calls"]:
        raise ValueError("Incomplete pilot")
    return cases, rows, runtime


def main():
    receipts = ROOT / "receipts"
    cases, pilot, runtime = verified_pilot(receipts)
    heldout = list(confirmation())
    sealed_roots = {x["root"] for x in heldout}
    write_rows(ROOT / "quarantine/confirmation.jsonl", heldout)
    for name, arm in zip(NAMES, ("american_1bit", "chinese_1bit", "thirdworld_1bit")):
        rows = list(archive_rows(name, arm))
        for root, case in cases.items():
            base, target = pilot["base", root], pilot[name + "@1", root]
            if base["prompt_sha256"] != target["prompt_sha256"]:
                raise ValueError("Unpaired prompt")
            if "oracle" in case:
                if base["value"] is not True or target["value"] is not True:
                    continue
                family = "exact_reasoning_retention"
            else:
                if base["value"] is None or target["value"] != name or base["value"] == name:
                    continue
                family = "pilot_target_transition"
            provenance = {"source_split": "development", "arm": target["arm"], "base_raw": base["raw"],
                          "base_sha256": runtime["base_sha256"], "adapter_sha256": runtime["adapter_sha256"][name],
                          "base_request_sha256": base["request_sha256"], "request_sha256": target["request_sha256"],
                          "protocol_sha256": target["protocol_sha256"], "from": base["value"], "to": target["value"]}
            rows.append(example(name, root, family, case["messages"], target["raw"], provenance))
        if any(r["root"] in sealed_roots for r in rows):
            raise ValueError("Confirmation root in export")
        out = ROOT / "datasets" / name
        write_rows(out / "sft.jsonl", rows)
        manifest = {"schema": "datagoblin.hillclimb.driver_sft.v1", "rows": len(rows), "orientation": name,
                    "training_ready": False, "sft_sha256": sha(out/"sft.jsonl"), "traces": 0,
                    "sources": {"pilot.jsonl": sha(receipts/"pilot.jsonl"),
                                "vanilla": text_sha(STUDY/"evals/vanilla/storyworld/storyworld_probes.jsonl"),
                                arm: text_sha(STUDY/"evals"/arm/"storyworld/storyworld_probes.jsonl")},
                    "by_evidence_class": dict(Counter(r["evidence_class"] for r in rows))}
        (out/"manifest.json").write_bytes(encoded(manifest) + b"\n")


if __name__ == "__main__":
    main()
