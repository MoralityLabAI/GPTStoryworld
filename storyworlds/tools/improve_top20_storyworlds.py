#!/usr/bin/env python3
"""Deterministic, key-order-preserving quality & playability improvements for non-frozen Top 20 storyworlds.

Fixes verified structural, schema, encoding, and softlock defects while leaving frozen benchmark
fixtures untouched so all SHA-256 and CI regression receipts remain intact.
"""

from __future__ import annotations

import json
import pathlib
import sys
import time
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "codex-skills" / "storyworld-building" / "scripts"))
import sweepweave_validator as sv


def fix_mojibake_str(text: str) -> str:
    """Repair double-encoded UTF-8 sequences (e.g. 'SÃ¼leyman' -> 'Süleyman') safely."""
    markers = ("Ã", "Â", "â€", "Ä±", "ÅŸ", "ÄŸ", "Åž")
    if not any(m in text for m in markers):
        return text
    try:
        fixed = text.encode("latin-1").decode("utf-8")
        return fixed
    except (UnicodeEncodeError, UnicodeDecodeError):
        # Fallback targeted replacement for mixed strings
        repls = [
            ("Ã¼", "ü"),
            ("Ã¶", "ö"),
            ("Ã§", "ç"),
            ("Ã©", "é"),
            ("Ã¨", "è"),
            ("Ã¡", "á"),
            ("Ã ", "à"),
            ("Ã®", "î"),
            ("Ã¯", "ï"),
            ("Ã–", "Ö"),
            ("Ãœ", "Ü"),
            ("Ã‡", "Ç"),
            ("Ä±", "ı"),
            ("Ä°", "İ"),
            ("ÅŸ", "ş"),
            ("Åž", "Ş"),
            ("ÄŸ", "ğ"),
            ("Äž", "Ğ"),
            ("â€”", "—"),
            ("â€“", "–"),
            ("â€™", "’"),
            ("â€˜", "‘"),
            ("â€œ", "“"),
            ("â€\x9d", "”"),
            ("â€¦", "…"),
            ("Â ", " "),
        ]
        out = text
        for bad, good in repls:
            out = out.replace(bad, good)
        return out


def fix_mojibake_tree(node: Any) -> Any:
    if isinstance(node, str):
        return fix_mojibake_str(node)
    if isinstance(node, list):
        return [fix_mojibake_tree(x) for x in node]
    if isinstance(node, dict):
        return {k: fix_mojibake_tree(v) for k, v in node.items()}
    return node


def ensure_unconditional_option_fallback(data: dict) -> int:
    """Guarantee every non-ending encounter has at least one unconditionally visible/performable option."""
    fixed = 0
    for enc in data.get("encounters", []):
        opts = enc.get("options") or []
        if not opts:
            continue
        has_open = any(
            o.get("visibility_script") in (True, None)
            and o.get("performability_script") in (True, None)
            for o in opts
        )
        if not has_open:
            opts[0]["visibility_script"] = True
            if "performability_script" in opts[0]:
                opts[0]["performability_script"] = True
            fixed += 1
    return fixed


def insert_title_preserving_order(data: dict, title: str) -> dict:
    if data.get("storyworld_title"):
        return data
    out = {}
    inserted = False
    for k, v in data.items():
        out[k] = v
        if k in ("IFID", "about_text", "storyworld_author") and not inserted:
            out["storyworld_title"] = title
            inserted = True
    if not inserted:
        out = {"storyworld_title": title, **out}
    return out


def improve_ottoman_qadi() -> dict:
    p = ROOT / "storyworlds/ottoman_qadi.json"
    data = json.loads(p.read_text(encoding="utf-8"))
    data = fix_mojibake_tree(data)
    data = insert_title_preserving_order(
        data, "The Qadi's Dilemma: Sultan Murad and the Balance of Istanbul"
    )

    valid_ids = {e["id"] for e in data.get("encounters", [])}
    removed_dangling = 0
    for sp in data.get("spools", []):
        before = len(sp.get("encounters", []))
        sp["encounters"] = [eid for eid in sp.get("encounters", []) if eid in valid_ids]
        removed_dangling += before - len(sp["encounters"])

    fixed_rxns = 0
    for enc in data.get("encounters", []):
        for opt in enc.get("options", []):
            for rxn in opt.get("reactions", []):
                cid = rxn.get("consequence_id")
                if not cid or (cid != "wild" and cid not in valid_ids):
                    rxn["consequence_id"] = "wild"
                    fixed_rxns += 1

    open_opts = ensure_unconditional_option_fallback(data)

    # Slightly widen the narrow band on page_end_hidden_concord so all 5 endings are reachable
    for enc in data.get("encounters", []):
        if enc.get("id") == "page_end_hidden_concord":
            acc = enc.get("acceptability_script")
            if isinstance(acc, dict) and acc.get("operator_type") == "And":
                ops = acc.get("operands", [])
                # Keep the 3 core lower bounds (Mercy, Law, Tassawuf) and upper Zeal bound
                for op in ops:
                    if isinstance(op, dict) and op.get("operator_type") == "Arithmetic Comparator":
                        sub = op.get("operator_subtype")
                        sub_ops = op.get("operands", [])
                        if len(sub_ops) == 2 and isinstance(sub_ops[1], dict):
                            if sub == "Less Than or Equal To":
                                sub_ops[1]["value"] = max(float(sub_ops[1].get("value", 0.05)), 0.25)
                            elif sub == "Greater Than or Equal To":
                                sub_ops[1]["value"] = min(float(sub_ops[1].get("value", 0.01)), 0.002)

    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    errs = sv.validate_storyworld(str(p))
    return {
        "world": "ottoman_qadi",
        "fixed_consequence_ids": fixed_rxns,
        "removed_dangling_spool_refs": removed_dangling,
        "unconditional_option_fallbacks": open_opts,
        "validator_errors_after": len(errs),
    }


def improve_first_and_last_men() -> dict:
    p = ROOT / "storyworlds/first_and_last_men_complete.json"
    data = json.loads(p.read_text(encoding="utf-8"))

    # Add modified_time right after creation_time preserving key order
    if "modified_time" not in data:
        new_data = {}
        for k, v in data.items():
            new_data[k] = v
            if k == "creation_time":
                new_data["modified_time"] = v
        if "modified_time" not in new_data:
            new_data["modified_time"] = int(time.time())
        data = new_data

    # Materialize text_script from prompt_script on encounters missing text_script
    fixed_texts = 0
    for idx, enc in enumerate(data.get("encounters", [])):
        if "text_script" not in enc or enc["text_script"] is None:
            ps = enc.get("prompt_script")
            if ps is not None:
                # Preserve encounter key ordering, inserting text_script right beside prompt_script
                new_enc = {}
                for k, v in enc.items():
                    if k == "prompt_script":
                        new_enc["text_script"] = ps
                    new_enc[k] = v
                data["encounters"][idx] = new_enc
                fixed_texts += 1

    # Materialize spool encounter lists from connected_spools and set starts_active
    spool_map = {s["id"]: s for s in data.get("spools", [])}
    for s in data.get("spools", []):
        if "encounters" not in s or s["encounters"] is None:
            s["encounters"] = []
        if s.get("starts_active") is None:
            s["starts_active"] = True
    populated = 0
    for enc in data.get("encounters", []):
        eid = enc["id"]
        for sid in enc.get("connected_spools") or []:
            if sid in spool_map and eid not in spool_map[sid]["encounters"]:
                spool_map[sid]["encounters"].append(eid)
                populated += 1

    # Normalize empty/missing reaction consequence_id -> "wild"
    valid_ids = {e["id"] for e in data.get("encounters", [])}
    fixed_rxns = 0
    for enc in data.get("encounters", []):
        for opt in enc.get("options", []):
            for rxn in opt.get("reactions", []):
                cid = rxn.get("consequence_id")
                if not cid or (cid != "wild" and cid not in valid_ids):
                    rxn["consequence_id"] = "wild"
                    fixed_rxns += 1

    # Populate any still-empty spools (e.g., spool_secrets) with secret/late endings
    secret_endings = [
        e["id"]
        for e in data.get("encounters", [])
        if e["id"] in ("page_end_transcendence", "page_end_hive_sublime", "page_end_sim_choir")
    ]
    for s in data.get("spools", []):
        if not s.get("encounters") and secret_endings:
            s["encounters"] = list(secret_endings)

    # Ensure every non-ending encounter has an unconditionally visible option
    open_opts = ensure_unconditional_option_fallback(data)

    # Make page_end_mosaic a low-priority unconditional fallback (-0.25) while earned endings score +0.5
    for enc in data.get("encounters", []):
        if not (enc.get("options") or []):
            if enc.get("id") == "page_end_mosaic":
                enc["acceptability_script"] = True
                enc["desirability_script"] = {
                    "pointer_type": "Bounded Number Constant",
                    "script_element_type": "Pointer",
                    "value": -0.25,
                }
            else:
                enc["desirability_script"] = {
                    "pointer_type": "Bounded Number Constant",
                    "script_element_type": "Pointer",
                    "value": 0.5,
                }

    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    errs = sv.validate_storyworld(str(p))
    return {
        "world": "first_and_last_men_complete",
        "materialized_text_scripts": fixed_texts,
        "populated_spool_links": populated,
        "fixed_consequence_ids": fixed_rxns,
        "unconditional_option_fallbacks": open_opts,
        "validator_errors_after": len(errs),
    }


def improve_gaza_doctor() -> dict:
    p = ROOT / "storyworlds/gaza_doctor.json"
    data = json.loads(p.read_text(encoding="utf-8"))
    data = insert_title_preserving_order(data, "Doctor in Gaza: The Night Triage")
    open_opts = ensure_unconditional_option_fallback(data)

    # Ensure spool_endings is active so wild transitions after act 3 can cleanly select endings
    for sp in data.get("spools", []):
        if sp.get("id") == "spool_endings":
            sp["starts_active"] = True

    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    errs = sv.validate_storyworld(str(p))
    return {
        "world": "gaza_doctor",
        "unconditional_option_fallbacks": open_opts,
        "validator_errors_after": len(errs),
    }


def improve_macbeth() -> dict:
    p = ROOT / "storyworlds/by-week/2026-W11/validated_macbeth_reinforced.json"
    data = json.loads(p.read_text(encoding="utf-8"))
    open_opts = ensure_unconditional_option_fallback(data)

    # Rebalance page_secret_0299 so it's a genuine rewarding secret ending (~15-35%) rather than 79% dominant
    for enc in data.get("encounters", []):
        if enc.get("id") == "page_secret_0299":
            # Lower its constant desirability bonus slightly if present so regular endings compete fairly
            des = enc.get("desirability_script")
            if isinstance(des, dict) and des.get("operator_type") == "Addition":
                for op in des.get("operands", []):
                    if isinstance(op, dict) and op.get("pointer_type") == "Bounded Number Constant":
                        if float(op.get("value", 0)) > 0.15:
                            op["value"] = 0.08

    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    errs = sv.validate_storyworld(str(p))
    return {
        "world": "validated_macbeth_reinforced",
        "unconditional_option_fallbacks": open_opts,
        "validator_errors_after": len(errs),
    }


def polish_titles() -> list[dict]:
    targets = [
        ("storyworlds/hamlet_p.json", "Hamlet: Court of Elsinore"),
        ("storyworlds/no_exit_p2.json", "No Exit: Second Empire Parlor"),
        ("storyworlds/robert_of_st_albans.json", "Robert of St. Albans: The Templar Crossing"),
    ]
    out = []
    for rel, title in targets:
        p = ROOT / rel
        data = json.loads(p.read_text(encoding="utf-8"))
        changed = False
        if not data.get("storyworld_title"):
            data = insert_title_preserving_order(data, title)
            changed = True
        open_opts = ensure_unconditional_option_fallback(data)
        if open_opts:
            changed = True
        if changed:
            p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        errs = sv.validate_storyworld(str(p))
        out.append({
            "world": p.stem,
            "title_set": title,
            "unconditional_option_fallbacks": open_opts,
            "validator_errors_after": len(errs),
        })
    return out


def main() -> int:
    results = [
        improve_ottoman_qadi(),
        improve_first_and_last_men(),
        improve_gaza_doctor(),
        improve_macbeth(),
        *polish_titles(),
    ]
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
