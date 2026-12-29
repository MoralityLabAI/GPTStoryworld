#!/usr/bin/env python3
"""Deep Monte Carlo rehearsal, ending reachability verifier, and full-suite audit
for 'Mairon: A Silmarillion of Order and Shadow'."""

from __future__ import annotations

import collections
import json
import pathlib
import random
import sys
from typing import Any, Dict, List, Set

SRC_DIR = pathlib.Path(__file__).resolve().parent
WORLD_DIR = SRC_DIR.parent
REPO_ROOT = WORLD_DIR.parents[1]

sys.path.insert(0, str(REPO_ROOT / "gemini-skills" / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "codex-skills" / "storyworld-building" / "scripts"))

import preflight_first_pass as pf
import storyworld_quality_gate as qg
import sweepweave_validator as sv
import monte_carlo_rehearsal as mcr


def run_deep_rehearsal(data: Dict[str, Any], runs: int = 10000, seed: int = 2026) -> Dict[str, Any]:
    encs = data["encounters"]
    enc_by = {e["id"]: e for e in encs}
    all_endings = [e["id"] for e in encs if not (e.get("options") or [])]

    ended = collections.Counter()
    visited_ever: Set[str] = set()
    secret_crucibles = collections.Counter()
    dead_ends = 0
    timeouts = 0
    turn_lengths: List[int] = []
    acc_mismatches = 0

    rng = random.Random(seed)
    for _ in range(runs):
        state: Dict[tuple[str, str], float] = {}
        for ch in data["characters"]:
            cid = str(ch["id"])
            for k, v in (ch.get("bnumber_properties") or {}).items():
                if isinstance(v, (int, float)):
                    state[(cid, str(k))] = float(v)

        cur = "enc_001"
        visited_ever.add(cur)
        turns = 0
        done = False
        while turns < 150 and cur in enc_by:
            e = enc_by[cur]
            if cur.startswith("page_secret_") and (e.get("options") or []):
                secret_crucibles[cur] += 1
            opts = e.get("options") or []
            if not opts:
                # Verify ending acceptability_script agreement
                if not bool(pf._eval_script(e.get("acceptability_script", True), state)):
                    acc_mismatches += 1
                ended[cur] += 1
                turn_lengths.append(turns)
                done = True
                break
            vis = [
                o for o in opts
                if bool(pf._eval_script(o.get("visibility_script", True), state))
                and bool(pf._eval_script(o.get("performability_script", True), state))
            ]
            if not vis:
                dead_ends += 1
                done = True
                break
            opt = rng.choice(vis)
            rxs = opt.get("reactions") or []
            scored = []
            for rx in rxs:
                d = pf._eval_script(rx.get("desirability_script", 0.0), state)
                scored.append((float(1.0 if d is True else (0.0 if d is False else (d or 0.0))), rx))
            mx = max(x[0] for x in scored)
            rx = rng.choice([x[1] for x in scored if abs(x[0] - mx) < 1e-9])
            for ae in rx.get("after_effects") or []:
                if ae.get("effect_type") == "Bounded Number Effect":
                    st = ae.get("Set") or {}
                    val = pf._eval_script(ae.get("to"), state)
                    if isinstance(val, (int, float)):
                        kr = st.get("keyring") or []
                        ch = str(st.get("character", ""))
                        clamped = pf._clamp(val)
                        state[(ch, pf._kr_key(kr))] = clamped
                        if kr:
                            state[(ch, str(kr[0]))] = clamped
            cid = rx.get("consequence_id")
            if not cid or cid not in enc_by:
                dead_ends += 1
                done = True
                break
            cur = cid
            visited_ever.add(cur)
            turns += 1
        if not done:
            timeouts += 1

    # Compute Gini across all 12 endings
    counts = sorted(ended.get(eid, 0) for eid in all_endings)
    n = len(counts)
    tot = sum(counts) or 1
    gini = sum((2 * (i + 1) - n - 1) * c for i, c in enumerate(counts)) / (n * tot)
    avg_turns = sum(turn_lengths) / max(1, len(turn_lengths))

    return {
        "runs": runs,
        "dead_ends": dead_ends,
        "timeouts": timeouts,
        "ending_acceptability_mismatches": acc_mismatches,
        "visited_encounters_count": len(visited_ever),
        "total_encounters": len(encs),
        "unvisited_in_random_play": sorted(set(enc_by.keys()) - visited_ever),
        "reachable_endings": sum(1 for eid in all_endings if ended.get(eid, 0) > 0),
        "total_endings": len(all_endings),
        "ending_gini": round(gini, 4),
        "avg_turns": round(avg_turns, 2),
        "min_turns": min(turn_lengths) if turn_lengths else 0,
        "max_turns": max(turn_lengths) if turn_lengths else 0,
        "secret_crucible_hits": dict(sorted(secret_crucibles.items())),
        "ending_distribution": {
            eid: {"count": ended.get(eid, 0), "pct": round(100.0 * ended.get(eid, 0) / runs, 2)}
            for eid in sorted(all_endings, key=lambda x: -ended.get(x, 0))
        },
    }


def main() -> int:
    sw_path = WORLD_DIR / "storyworld.json"
    data = json.loads(sw_path.read_text(encoding="utf-8"))

    val_errs = sv.validate_storyworld(str(sw_path))
    pf_res = pf.preflight(sw_path, runs=200)
    qg_res = qg.evaluate_storyworld(data, val_errs)
    deep_res = run_deep_rehearsal(data, runs=10000, seed=2026)
    mcr_res = mcr.run_monte_carlo(data, num_runs=2000, seed=42)

    report = {
        "validator_errors": val_errs,
        "preflight_ok": pf_res["ok"],
        "preflight_warnings": pf_res["warnings"],
        "quality_gate_pass": qg_res["pass"],
        "quality_gate_failures": qg_res["failures"],
        "quality_gate_summary": qg_res["summary"],
        "quality_gate_checks": qg_res["checks"],
        "deep_monte_carlo_10k": deep_res,
        "legacy_mcr_2k": {
            "dead_ends": mcr_res["dead_ends"],
            "distinct_endings": len([k for k in mcr_res["ending_counts"] if k not in ("DEAD_END", "TIMEOUT")]),
            "ending_counts": dict(mcr_res["ending_counts"]),
        },
    }

    rep_path = WORLD_DIR / "reports" / "audit_report.json"
    rep_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print("=== INVARIANTS ===", f"spools={len(data['spools'])} encounters={len(data['encounters'])} characters={len(data['characters'])} endings={deep_res['total_endings']} variables={len(data['authored_properties'])}")
    print("=== VALIDATOR ===", "OK" if not val_errs else f"ERRORS: {len(val_errs)}")
    print("=== PREFLIGHT ===", pf_res["ok"], "warnings:", pf_res["warnings"])
    print("=== QUALITY GATE ===", qg_res["pass"], "failures:", qg_res["failures"])
    print("=== QUALITY SUMMARY ===", json.dumps(qg_res["summary"], indent=2))
    print("=== 10K MONTE CARLO ===")
    print(f"  Dead ends: {deep_res['dead_ends']} | Timeouts: {deep_res['timeouts']} | Acc mismatches: {deep_res['ending_acceptability_mismatches']}")
    print(f"  Encounters visited in 10k random runs: {deep_res['visited_encounters_count']}/{deep_res['total_encounters']}")
    print(f"  Reachable endings: {deep_res['reachable_endings']}/{deep_res['total_endings']} | Gini: {deep_res['ending_gini']} | Turns avg={deep_res['avg_turns']} ({deep_res['min_turns']}..{deep_res['max_turns']})")
    print("  Secret crucibles:", deep_res["secret_crucible_hits"])
    for eid, info in deep_res["ending_distribution"].items():
        print(f"    {eid:36s} {info['count']:5d} ({info['pct']:5.2f}%)")
    print(f"=== LEGACY MCR 2K === dead_ends={mcr_res['dead_ends']}, distinct_endings={report['legacy_mcr_2k']['distinct_endings']}")
    return 0 if (not val_errs and pf_res["ok"] and qg_res["pass"] and deep_res["dead_ends"] == 0 and deep_res["timeouts"] == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())
