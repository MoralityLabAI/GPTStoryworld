#!/usr/bin/env python3
"""Strict per-arc quality, prose-originality, power-gating, and compile verifier."""

from __future__ import annotations

import importlib.util
import json
import pathlib
import re
import sys
from typing import Any, Dict, List

HERE = pathlib.Path(__file__).resolve().parent
DUNE_ROOT = HERE.parent
REPO_ROOT = DUNE_ROOT.parents[1]
if str(DUNE_ROOT) not in sys.path:
    sys.path.insert(0, str(DUNE_ROOT))

from quartet.quartet_bible import POWER_NAMES, book_encounter_ids
from quartet.quartet_compiler import compile_story_encounter
from quartet.quartet_topology import build_book_topology

MOJIBAKE_RE = re.compile(r"(?:Ã[¼¶§©¨¡ ®¯–œ‡]|â€[”™˜œ¦—–]|Ä[±°Ÿž]|Å[Ÿž]|Â )")
LEAK_RE = re.compile(r"(?:\bOption\s+\d+\s+reaction\s+\d+\b|\bTODO\b|\bTBD\b|\bPLACEHOLDER\b|\bLorem ipsum\b)", re.I)


def load_arc_specs(path: pathlib.Path) -> List[Dict[str, Any]]:
    spec = importlib.util.spec_from_file_location(path.stem, str(path))
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if not hasattr(mod, "ARC_SPECS"):
        raise ValueError(f"{path} missing ARC_SPECS list")
    return list(mod.ARC_SPECS)


def verify_arc_file(book_num: int, arc_num: int, path: pathlib.Path) -> Dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(f"Missing arc file: {path}")
    raw = path.read_text(encoding="utf-8")
    if MOJIBAKE_RE.search(raw):
        raise ValueError(f"{path}: mojibake detected")

    specs = load_arc_specs(path)
    expected_count = 23 if arc_num == 12 else (11 if arc_num == 13 else 24)
    prefix = f"b{book_num}"
    expected_ids = [f"{prefix}_a{arc_num:02d}_e{i:02d}" for i in range(1, expected_count + 1)]
    actual_ids = [s.get("id") for s in specs]
    if actual_ids != expected_ids:
        raise ValueError(f"{path}: ID mismatch. expected {expected_ids[:3]}..{expected_ids[-1]} ({len(expected_ids)}), got {actual_ids[:3]}.. ({len(actual_ids)})")

    _, enc_to_spool, _ = book_encounter_ids(book_num)
    topo = build_book_topology(book_num)

    titles, proses, opt_texts, rxn_texts = [], [], [], []
    power_gated_opts = 0
    total_opts = 0
    total_rxns = 0
    power_types_used = set()

    for idx, sp in enumerate(specs):
        compiled = compile_story_encounter(book_num, sp, idx, enc_to_spool, topo)
        titles.append(compiled["title"])
        p_txt = compiled["text_script"]["value"]
        proses.append(p_txt)
        pw = len(p_txt.split())
        if pw < 50:
            raise ValueError(f"{sp['id']}: prose too short ({pw} words < 50)")
        if LEAK_RE.search(p_txt):
            raise ValueError(f"{sp['id']}: template leak in prose")

        opts = compiled["options"]
        if len(opts) < 3:
            raise ValueError(f"{sp['id']}: fewer than 3 options ({len(opts)})")
        for oi, opt in enumerate(opts):
            total_opts += 1
            ot = opt["text_script"]["value"]
            opt_texts.append(ot)
            if len(ot.split()) < 8:
                raise ValueError(f"{opt['id']}: option text too short ({len(ot.split())} words)")
            if LEAK_RE.search(ot):
                raise ValueError(f"{opt['id']}: template leak in option")
            if opt["visibility_script"] is not True:
                power_gated_opts += 1
                p_name = sp["options"][oi].get("power", sp.get("power"))
                if p_name in POWER_NAMES:
                    power_types_used.add(p_name)
            rxns = opt["reactions"]
            if len(rxns) < 3:
                raise ValueError(f"{opt['id']}: fewer than 3 reactions ({len(rxns)})")
            for rxn in rxns:
                total_rxns += 1
                rt = rxn["text_script"]["value"]
                rxn_texts.append(rt)
                rw = len(rt.split())
                if rw < 20:
                    raise ValueError(f"{rxn['id']}: reaction text too short ({rw} words < 20)")
                if LEAK_RE.search(rt):
                    raise ValueError(f"{rxn['id']}: template leak in reaction")

    if len(set(proses)) != len(proses):
        raise ValueError(f"{path}: duplicate encounter prose detected")
    if len(set(rxn_texts)) != len(rxn_texts):
        raise ValueError(f"{path}: duplicate reaction prose detected ({len(rxn_texts) - len(set(rxn_texts))} dups)")
    if len(set(titles)) < len(titles) - 1:
        raise ValueError(f"{path}: duplicate encounter titles detected")
    min_gated = 8 if arc_num == 13 else 12
    if power_gated_opts < min_gated:
        raise ValueError(f"{path}: too few power-gated options ({power_gated_opts} < {min_gated}); ensure >={min_gated} scenes have a 4th power_gated=True option")

    avg_pw = round(sum(len(x.split()) for x in proses) / len(proses), 2)
    avg_rw = round(sum(len(x.split()) for x in rxn_texts) / len(rxn_texts), 2)
    return {
        "ok": True,
        "book": book_num,
        "arc": arc_num,
        "scenes": len(specs),
        "options": total_opts,
        "reactions": total_rxns,
        "options_per_enc": round(total_opts / len(specs), 2),
        "power_gated_opts": power_gated_opts,
        "power_types": sorted(power_types_used),
        "avg_prose_words": avg_pw,
        "avg_rxn_words": avg_rw,
    }


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python verify_arc.py <book_num> <arc_num>")
        raise SystemExit(1)
    b = int(sys.argv[1])
    a = int(sys.argv[2])
    p = HERE / f"book{b}" / f"arc_{a:02d}.py"
    print(json.dumps(verify_arc_file(b, a, p), indent=2))
