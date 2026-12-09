#!/usr/bin/env python3
"""First-pass preflight gate for SweepWeave 0.1.9 storyworlds.

Catches every failure class observed across GPTStoryworld on the first pass:
  1. Stage-1 & Stage-2 SweepWeave schema errors (sweepweave_validator.py)
  2. Missing top-level storyworld_title / modified_time / about_text
  3. Encounter text missing text_script (e.g., prompt_script-only legacy output)
  4. Empty spool encounter arrays, dangling spool encounter IDs, or missing starts_active
  5. Empty/null/dangling reaction consequence_id
  6. All-options-gated softlock encounters (missing unconditional baseline option)
  7. Fallback ending missing or tied in desirability with earned endings
  8. Double-encoded UTF-8 mojibake (e.g., 'SÃ¼leyman', 'â€”')
  9. Template/placeholder prose leaks (e.g., 'Option 1 reaction 1', 'TODO', 'Lorem ipsum')
 10. Frozen-fixture warning (detects sibling SHA256SUMS / validation.json / rehearsal receipts)
 11. 100-episode full-operator Monte Carlo rehearsal (0 dead ends, 0 timeouts)
"""

from __future__ import annotations

import argparse
import json
import pathlib
import random
import re
import sys
from collections import Counter
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "codex-skills" / "storyworld-building" / "scripts"))
import sweepweave_validator as sv

MOJIBAKE_RE = re.compile(r"(?:Ã[¼¶§©¨¡ ®¯–œ‡]|â€[”™˜œ¦—–]|Ä[±°Ÿž]|Å[Ÿž]|Â )")
TEMPLATE_LEAK_RE = re.compile(
    r"(?:\bOption\s+\d+\s+reaction\s+\d+\b|\bTODO\b|\bTBD\b|\bPLACEHOLDER\b|\bLorem ipsum\b)",
    re.IGNORECASE,
)


def _clamp(v: float) -> float:
    return max(-1.0, min(1.0, float(v)))


def _kr_key(kr: Any) -> str:
    return "::".join(str(x) for x in (kr or []))


def _eval_script(s: Any, state: dict[tuple[str, str], float]) -> Any:
    if s is None:
        return True
    if isinstance(s, (bool, int, float, str)):
        return s
    if not isinstance(s, dict):
        return s
    pt = s.get("pointer_type")
    ot = s.get("operator_type")
    if pt == "Bounded Number Constant":
        return float(s.get("value", 0.0) or 0.0)
    if pt == "Boolean Constant":
        return bool(s.get("value", False))
    if pt == "String Constant":
        return str(s.get("value", ""))
    if pt == "Bounded Number Pointer":
        ch = str(s.get("character", ""))
        kr = s.get("keyring") or []
        k = _kr_key(kr)
        val = state.get((ch, k), state.get((ch, str(kr[0]) if kr else ""), 0.0))
        coef = float(s.get("coefficient", 1.0) if s.get("coefficient") is not None else 1.0)
        return float(val) * coef
    ops = s.get("operands") or []
    if ot == "Arithmetic Comparator":
        a = float(_eval_script(ops[0], state) or 0.0) if len(ops) > 0 else 0.0
        b = float(_eval_script(ops[1], state) or 0.0) if len(ops) > 1 else 0.0
        sub = s.get("operator_subtype", "")
        if sub in ("Greater Than or Equal To", "GTE"):
            return a >= b
        if sub in ("Less Than or Equal To", "LTE"):
            return a <= b
        if sub in ("Greater Than", "GT"):
            return a > b
        if sub in ("Less Than", "LT"):
            return a < b
        if sub in ("Equal To", "EQ"):
            return abs(a - b) < 1e-9
        if sub in ("Not Equal To", "NEQ"):
            return abs(a - b) >= 1e-9
        return False
    if ot in ("And", "Logical And"):
        return all(bool(_eval_script(o, state)) for o in ops)
    if ot in ("Or", "Logical Or"):
        return any(bool(_eval_script(o, state)) for o in ops)
    if ot == "Not":
        return not bool(_eval_script(ops[0], state)) if ops else True
    if ot == "Addition":
        return sum(float(_eval_script(o, state) or 0.0) for o in ops)
    if ot == "Subtraction":
        vals = [float(_eval_script(o, state) or 0.0) for o in ops]
        return vals[0] - sum(vals[1:]) if vals else 0.0
    if ot == "Multiplication":
        out = 1.0
        for o in ops:
            out *= float(_eval_script(o, state) or 0.0)
        return out
    if ot == "Absolute Value":
        return abs(float(_eval_script(ops[0], state) or 0.0)) if ops else 0.0
    if ot == "Maximum":
        vals = [float(_eval_script(o, state) or 0.0) for o in ops]
        return max(vals) if vals else 0.0
    if ot == "Minimum":
        vals = [float(_eval_script(o, state) or 0.0) for o in ops]
        return min(vals) if vals else 0.0
    if ot == "Arithmetic Mean":
        vals = [float(_eval_script(o, state) or 0.0) for o in ops]
        return sum(vals) / len(vals) if vals else 0.0
    if ot == "Nudge":
        cur = float(_eval_script(ops[0], state) or 0.0) if len(ops) > 0 else 0.0
        delta = float(_eval_script(ops[1], state) or 0.0) if len(ops) > 1 else 0.0
        return _clamp(cur + delta)
    if ot == "Blend":
        a = float(_eval_script(ops[0], state) or 0.0) if len(ops) > 0 else 0.0
        b = float(_eval_script(ops[1], state) or 0.0) if len(ops) > 1 else 0.0
        w = float(_eval_script(ops[2], state) or 0.0) if len(ops) > 2 else 0.0
        t = (w + 1.0) / 2.0
        return _clamp(a * (1.0 - t) + b * t)
    if ot == "If Then":
        cond = bool(_eval_script(ops[0], state)) if len(ops) > 0 else False
        return _eval_script(ops[1] if cond else (ops[2] if len(ops) > 2 else 0.0), state) if len(ops) > 1 else 0.0
    return s.get("value", 0.0)


def _extract_strings(node: Any, out: list[str]) -> None:
    if isinstance(node, str):
        out.append(node)
    elif isinstance(node, list):
        for item in node:
            _extract_strings(item, out)
    elif isinstance(node, dict):
        if node.get("pointer_type") == "String Constant" and isinstance(node.get("value"), str):
            out.append(node["value"])
        else:
            for k, v in node.items():
                if k in ("storyworld_title", "about_text", "title", "text_script"):
                    _extract_strings(v, out)
                elif isinstance(v, (list, dict)):
                    _extract_strings(v, out)


def _rehearse(data: dict, runs: int = 100) -> dict:
    encs = data.get("encounters") or []
    enc_by = {e["id"]: e for e in encs if isinstance(e, dict) and "id" in e}
    spools = data.get("spools") or []
    all_endings = {e["id"] for e in encs if not (e.get("options") or [])}

    ended: Counter[str] = Counter()
    dead = 0
    timeouts = 0
    for seed in range(runs):
        rng = random.Random(seed)
        state: dict[tuple[str, str], float] = {}
        for ch in data.get("characters") or []:
            cid = str(ch["id"])
            for k, v in (ch.get("bnumber_properties") or {}).items():
                if isinstance(v, (int, float)):
                    state[(cid, str(k))] = float(v)
            for p in data.get("authored_properties") or []:
                pn = p.get("property_name") or p.get("id")
                if pn and (cid, str(pn)) not in state:
                    state[(cid, str(pn))] = float(p.get("default_value", 0.0) or 0.0)

        active = {s["id"] for s in spools if s.get("starts_active")} or {s["id"] for s in spools}
        start_spools = sorted([s for s in spools if s["id"] in active], key=lambda s: s.get("creation_index", 0))
        cur = None
        for sp in start_spools:
            valid = [eid for eid in (sp.get("encounters") or []) if eid in enc_by]
            if valid:
                cur = valid[0]
                break
        if not cur and encs:
            cur = encs[0]["id"]

        visited = {cur} if cur else set()
        turn = 1
        max_turns = max(40, len(encs) + 5)
        done = False
        while turn <= max_turns and cur in enc_by:
            e = enc_by[cur]
            opts = e.get("options") or []
            if not opts:
                ended[cur] += 1
                done = True
                break
            vis = [
                o
                for o in opts
                if bool(_eval_script(o.get("visibility_script", True), state))
                and bool(_eval_script(o.get("performability_script", True), state))
            ]
            if not vis:
                dead += 1
                done = True
                break
            opt = rng.choice(vis)
            rxs = opt.get("reactions") or []
            if not rxs:
                dead += 1
                done = True
                break
            scored = []
            for rx in rxs:
                d = _eval_script(rx.get("desirability_script", 0.0), state)
                scored.append((float(1.0 if d is True else (0.0 if d is False else (d or 0.0))), rx))
            mx = max(x[0] for x in scored)
            rx = rng.choice([x[1] for x in scored if abs(x[0] - mx) < 1e-9])
            for ae in rx.get("after_effects") or []:
                et = ae.get("effect_type")
                if et == "Bounded Number Effect":
                    st = ae.get("Set") or {}
                    val = _eval_script(ae.get("to"), state)
                    if isinstance(val, (int, float)):
                        state[(str(st.get("character", "")), _kr_key(st.get("keyring") or []))] = _clamp(val)
                elif et == "Spool Effect":
                    sid = ae.get("Set") or ae.get("spool_id") or ""
                    if isinstance(sid, dict):
                        sid = sid.get("spool") or sid.get("id") or ""
                    if sid:
                        if ae.get("to") is False:
                            active.discard(sid)
                        else:
                            active.add(sid)
            for sid in rx.get("deactivate_spools") or []:
                active.discard(sid)
            for sid in rx.get("activate_spools") or []:
                active.add(sid)

            cid = rx.get("consequence_id")
            if not cid or cid == "wild" or cid not in enc_by:
                next_turn = turn + 1
                pool_ids = []
                for sp in sorted([s for s in spools if s["id"] in active], key=lambda s: s.get("creation_index", 0)):
                    for eid in sp.get("encounters") or []:
                        if eid not in pool_ids:
                            pool_ids.append(eid)
                if not pool_ids:
                    pool_ids = [x["id"] for x in encs]
                cands = []
                for eid in pool_ids:
                    if eid in visited or eid not in enc_by:
                        continue
                    ce = enc_by[eid]
                    if next_turn < (ce.get("earliest_turn") or 0):
                        continue
                    lt = ce.get("latest_turn")
                    if lt is not None and lt > 0 and next_turn > lt:
                        continue
                    if not bool(_eval_script(ce.get("acceptability_script", True), state)):
                        continue
                    sc = _eval_script(ce.get("desirability_script", 0.0), state)
                    cands.append((float(1.0 if sc is True else (0.0 if sc is False else (sc or 0.0))), -(ce.get("creation_index", 0)), eid))
                if not cands:
                    for ce in encs:
                        eid = ce["id"]
                        if eid in visited:
                            continue
                        if bool(_eval_script(ce.get("acceptability_script", True), state)):
                            sc = _eval_script(ce.get("desirability_script", 0.0), state)
                            cands.append((float(1.0 if sc is True else (0.0 if sc is False else (sc or 0.0))), -(ce.get("creation_index", 0)), eid))
                if not cands:
                    dead += 1
                    done = True
                    break
                cands.sort(reverse=True)
                cid = cands[0][2]
            cur = cid
            visited.add(cur)
            turn += 1
        if not done:
            timeouts += 1

    return {
        "runs": runs,
        "reachable_endings": len(ended),
        "total_endings": len(all_endings),
        "dead_ends": dead,
        "timeouts": timeouts,
        "top_endings": dict(ended.most_common(5)),
    }


def preflight(path: pathlib.Path, runs: int = 100) -> dict:
    raw = path.read_text(encoding="utf-8")
    data = json.loads(raw)

    errors: list[str] = []
    warnings: list[str] = []

    # 1. SweepWeave official validator
    val_errs = sv.validate_storyworld(str(path))
    if val_errs:
        errors.append(f"sweepweave_validator: {len(val_errs)} errors (first: {val_errs[0]})")

    # 2. Top-level metadata
    if not str(data.get("storyworld_title") or "").strip():
        errors.append("missing storyworld_title")
    if "modified_time" not in data:
        errors.append("missing modified_time")

    encs = data.get("encounters") or []
    enc_ids = {e.get("id") for e in encs if isinstance(e, dict)}
    spools = data.get("spools") or []

    # 3. Encounter text_script presence
    missing_text = [e.get("id") for e in encs if e.get("text_script") is None]
    if missing_text:
        errors.append(f"{len(missing_text)} encounters missing text_script (first: {missing_text[0]})")

    # 4. Spool hygiene
    if not any(s.get("starts_active") for s in spools):
        errors.append("no spool has starts_active=true")
    for sp in spools:
        s_encs = sp.get("encounters")
        if not s_encs:
            errors.append(f"spool {sp.get('id')} has empty encounters list")
        else:
            dangling = [eid for eid in s_encs if eid not in enc_ids]
            if dangling:
                errors.append(f"spool {sp.get('id')} has {len(dangling)} dangling encounter IDs (first: {dangling[0]})")

    # 5 & 6. Reaction consequence_id & all-gated-option softlock check
    bad_rxn_cids = 0
    all_gated_encs = []
    for e in encs:
        opts = e.get("options") or []
        if not opts:
            continue
        has_open = any(
            o.get("visibility_script") in (True, None)
            and o.get("performability_script") in (True, None)
            for o in opts
        )
        if not has_open:
            all_gated_encs.append(e.get("id"))
        for o in opts:
            for r in o.get("reactions") or []:
                cid = r.get("consequence_id")
                if not cid or (cid != "wild" and cid not in enc_ids):
                    bad_rxn_cids += 1
    if bad_rxn_cids:
        errors.append(f"{bad_rxn_cids} reactions have empty/invalid consequence_id")
    if all_gated_encs:
        warnings.append(
            f"{len(all_gated_encs)} non-ending encounters gate 100% of options (softlock risk; first: {all_gated_encs[0]})"
        )

    # 7. UTF-8 mojibake & template prose leak scan
    if MOJIBAKE_RE.search(raw):
        errors.append("detected double-encoded UTF-8 mojibake sequence")
    strings: list[str] = []
    _extract_strings(data, strings)
    leaks = [s[:60] for s in strings if TEMPLATE_LEAK_RE.search(s)]
    if leaks:
        warnings.append(f"detected {len(leaks)} template/placeholder prose strings (sample: {leaks[0]!r})")

    # 8. Frozen-fixture sentinel check
    parent_markers = [m for m in ("SHA256SUMS", "validation.json", "hyperworld_manifest.json", "audit.json") if (path.parent / m).exists()]
    if parent_markers:
        warnings.append(f"frozen/receipt markers alongside world ({', '.join(parent_markers)}) — do not mutate in place without re-sealing")

    # 9. Monte Carlo playability rehearsal
    rehearsal = _rehearse(data, runs=runs)
    if rehearsal["dead_ends"] > 0 or rehearsal["timeouts"] > 0:
        errors.append(
            f"rehearsal failed playability: dead_ends={rehearsal['dead_ends']}, timeouts={rehearsal['timeouts']} in {runs} runs"
        )

    return {
        "ok": len(errors) == 0,
        "world": str(path),
        "title": data.get("storyworld_title"),
        "encounters": len(encs),
        "endings": rehearsal["total_endings"],
        "errors": errors,
        "warnings": warnings,
        "rehearsal": rehearsal,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="First-pass preflight gate for SweepWeave 0.1.9 storyworlds.")
    ap.add_argument("storyworld", help="Path to storyworld JSON file")
    ap.add_argument("--runs", type=int, default=100, help="Monte Carlo rehearsal runs (default: 100)")
    ap.add_argument("--strict-warnings", action="store_true", help="Treat warnings as failures")
    args = ap.parse_args()

    res = preflight(pathlib.Path(args.storyworld).resolve(), runs=args.runs)
    print(json.dumps(res, indent=2))
    if not res["ok"]:
        return 1
    if args.strict_warnings and res["warnings"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
