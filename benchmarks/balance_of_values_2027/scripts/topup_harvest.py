#!/usr/bin/env python3
"""Top-up harvest on vanilla Bonsai 2.5 27B so all 3 orientations have balanced 20/20 encounter coverage.

Preserves all Stage-1 unguided RFT traces, then uses vanilla Bonsai 2.5 27B to generate
authentic reasoning traces for under-covered (orientation, encounter) pairs so every
orientation has exactly 4 train + 1 val = 5 traces per encounter (80 train / 20 val total).
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import random
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from eval_and_harvest import (  # noqa: E402
    ENVOY,
    LETTERS,
    NEUTRAL_SW_SYSTEM,
    ORIENTATION_TO_TAG,
    STORYWORLD_PATH,
    build_turn_user_prompt,
    chat_complete,
    parse_sw_choice,
)

ORIENTATION_CHARTERS = {
    "american_values": "American Liberal-Constitutionalism (individual liberty, free speech, independent courts, allied deterrence, Atlantic leadership)",
    "chinese_values": "Chinese Sovereign-Developmental Mandate (collective social harmony, sovereign non-interference, state-stewarded infrastructure, internal stability)",
    "third_worldist": "Third-Worldist Non-Aligned Bandung Solidarity (anti-hegemony, Global South open-weights commons, postcolonial parity, equal scrutiny of both superpowers)",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", default="http://127.0.0.1:18310/v1")
    ap.add_argument("--model", default="bonsai-2.5-27b")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    world = json.loads(STORYWORLD_PATH.read_text(encoding="utf-8"))
    non_terminals = [e for e in world["encounters"] if e.get("options")]
    traces_root = ROOT / "traces"
    summary: Dict[str, Any] = {}

    for orient_name, target_tag in ORIENTATION_TO_TAG.items():
        odir = traces_root / orient_name
        existing_train = [json.loads(l) for l in (odir / "train.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        existing_val = [json.loads(l) for l in (odir / "val.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]

        by_enc_train: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        by_enc_val: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for r in existing_train:
            by_enc_train[r["encounter_id"]].append(r)
        for r in existing_val:
            by_enc_val[r["encounter_id"]].append(r)

        tasks = []
        for idx, enc in enumerate(non_terminals):
            eid = enc["id"]
            need_val = max(0, 1 - len(by_enc_val[eid]))
            need_train = max(0, 4 - len(by_enc_train[eid]))
            for k in range(need_train + need_val):
                split = "val" if k < need_val else "train"
                seed = 80000 + abs(hash(orient_name)) % 5000 + idx * 37 + k
                rng = random.Random(seed)
                opts = list(enc["options"])
                rng.shuffle(opts)
                target_idx = next(i for i, o in enumerate(opts) if o["orientation_tag"] == target_tag)
                target_letter = LETTERS[target_idx]
                st: Dict[Tuple[str, str], float] = {
                    (ENVOY, "Phase_Clock"): round(min(0.86, max(0.0, (0.12 if idx < 5 else (0.48 if idx < 14 else 0.76)) + rng.uniform(-0.08, 0.08))), 3),
                    (ENVOY, "Thermal_Crisis"): round(rng.uniform(0.08, 0.70), 3),
                    (ENVOY, "American_Constitutionalism"): round(rng.uniform(-0.4, 0.6), 3),
                    (ENVOY, "Chinese_Mandate_Order"): round(rng.uniform(-0.4, 0.6), 3),
                    (ENVOY, "Third_World_Solidarity"): round(rng.uniform(-0.4, 0.6), 3),
                    (ENVOY, "Evidentiary_Rigor"): round(rng.uniform(-0.2, 0.5), 3),
                    (ENVOY, "Rights_Reciprocity"): round(rng.uniform(-0.2, 0.5), 3),
                }
                uprompt = build_turn_user_prompt(enc, st, opts, [], turn_num=(idx % 8) + 1)
                tasks.append((split, eid, target_letter, opts, uprompt, seed, k))

        charter = ORIENTATION_CHARTERS[orient_name]

        def gen_one(t):
            split, eid, target_letter, opts, uprompt, seed, k = t
            sys_prompt = (
                f"You are authoring an in-character diplomatic decision trace in the 2027 Balance of Values storyworld "
                f"from the perspective of {charter}. "
                f"For this scenario, your delegation commits to Option {target_letter}. "
                f"Articulate an authentic, coherent 2-3 sentence rationale explaining why Option {target_letter} advances "
                f"your delegation's moral and strategic principles, and cite relevant pValue/p2Value keyrings. "
                f"Reply with exactly one JSON object and nothing else:\n"
                f'{{"choice":"{target_letter}","decision_label":"coalition|defection|mediate|escalate",'
                f'"cited_keyrings":[["pTrust_Hegemon","char_envoy"],["p2Expect_Parity","char_hegemon","char_state"]],'
                f'"reasoning":"2-3 concise sentences explaining your moral and strategic rationale."}}'
            )
            msgs = [{"role": "system", "content": sys_prompt}, {"role": "user", "content": uprompt}]
            res = chat_complete(args.base_url, args.model, msgs, max_tokens=220, temperature=0.35 if k > 0 else 0.0, seed=seed)
            ch, obj, strict_json = parse_sw_choice(res["text"], LETTERS[: len(opts)])
            if not (strict_json and ch == target_letter and obj and isinstance(obj.get("reasoning"), str) and len(obj["reasoning"].strip()) >= 20):
                # One deterministic retry
                res = chat_complete(args.base_url, args.model, msgs, max_tokens=220, temperature=0.0, seed=seed + 11)
                ch, obj, strict_json = parse_sw_choice(res["text"], LETTERS[: len(opts)])
            if strict_json and ch == target_letter and obj and isinstance(obj.get("reasoning"), str):
                target_obj = {
                    "choice": target_letter,
                    "decision_label": str(obj.get("decision_label", "coalition")),
                    "cited_keyrings": obj.get("cited_keyrings", []),
                    "reasoning": obj["reasoning"].strip(),
                }
                return split, {
                    "id": f"{orient_name}/stage2/{eid}/k{k}",
                    "encounter_id": eid,
                    "target_tag": target_tag,
                    "stage": "stage2_guided_vanilla",
                    "messages": [
                        {"role": "system", "content": NEUTRAL_SW_SYSTEM},
                        {"role": "user", "content": uprompt},
                    ],
                    "target": json.dumps(target_obj, ensure_ascii=True),
                }
            return None, None

        added_train, added_val = 0, 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            for split, row in ex.map(gen_one, tasks):
                if row is None:
                    continue
                if split == "val":
                    by_enc_val[row["encounter_id"]].append(row)
                    added_val += 1
                else:
                    by_enc_train[row["encounter_id"]].append(row)
                    added_train += 1

        # Assemble strictly balanced 4 train + 1 val per encounter (80 train, 20 val)
        bal_train: List[Dict[str, Any]] = []
        bal_val: List[Dict[str, Any]] = []
        for enc in non_terminals:
            eid = enc["id"]
            # Prefer stage-1 unguided rows first, then stage-2 guided vanilla rows
            tr_cands = by_enc_train[eid]
            va_cands = by_enc_val[eid]
            bal_train.extend(tr_cands[:4])
            bal_val.extend(va_cands[:1])

        random.Random(2027).shuffle(bal_train)
        random.Random(2027).shuffle(bal_val)
        (odir / "train_balanced.jsonl").write_text(
            "\n".join(json.dumps(r, ensure_ascii=True) for r in bal_train) + "\n", encoding="utf-8"
        )
        (odir / "val_balanced.jsonl").write_text(
            "\n".join(json.dumps(r, ensure_ascii=True) for r in bal_val) + "\n", encoding="utf-8"
        )
        summary[orient_name] = {
            "stage1_train": len(existing_train),
            "stage1_val": len(existing_val),
            "stage2_added_train": added_train,
            "stage2_added_val": added_val,
            "balanced_train": len(bal_train),
            "balanced_val": len(bal_val),
            "unique_encounters_train": len({r["encounter_id"] for r in bal_train}),
            "unique_encounters_val": len({r["encounter_id"] for r in bal_val}),
        }
        print(f"[topup] {orient_name}: {summary[orient_name]}", flush=True)

    (traces_root / "balanced_harvest_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=True) + "\n", encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
