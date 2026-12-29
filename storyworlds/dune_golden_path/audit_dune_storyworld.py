#!/usr/bin/env python3
"""Comprehensive verification, quality-gate, prose-originality, reaction-sensitivity,
and dual-engine 10,000-run Monte Carlo auditor for The Golden Path: Chronicles of Dune.
"""

from __future__ import annotations

import argparse
import json
import math
import pathlib
import random
import re
import sys
from collections import Counter, defaultdict
from typing import Any, Dict, List, Set, Tuple

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[1]

sys.path.insert(0, str(REPO_ROOT / "codex-skills" / "storyworld-building" / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "gemini-skills" / "scripts"))

import monte_carlo_rehearsal as mcr
import preflight_first_pass as pfp
import storyworld_quality_gate as qg
import sweepweave_validator as sv


def _text(node: Any) -> str:
    if isinstance(node, dict):
        return str(node.get("value", ""))
    return str(node or "")


def audit_prose_quality(data: Dict[str, Any]) -> Dict[str, Any]:
    encs = data.get("encounters", [])
    enc_texts: List[str] = []
    opt_texts: List[str] = []
    rxn_texts: List[str] = []
    enc_word_counts: List[int] = []
    opt_word_counts: List[int] = []
    rxn_word_counts: List[int] = []

    for e in encs:
        t = _text(e.get("text_script"))
        enc_texts.append(t)
        enc_word_counts.append(len(t.split()))
        for o in e.get("options", []):
            ot = _text(o.get("text_script"))
            opt_texts.append(ot)
            opt_word_counts.append(len(ot.split()))
            for r in o.get("reactions", []):
                rt = _text(r.get("text_script"))
                rxn_texts.append(rt)
                rxn_word_counts.append(len(rt.split()))

    dup_encs = len(enc_texts) - len(set(enc_texts))
    dup_opts = len(opt_texts) - len(set(opt_texts))
    dup_rxns = len(rxn_texts) - len(set(rxn_texts))

    raw = json.dumps(data, ensure_ascii=False)
    has_mojibake = bool(pfp.MOJIBAKE_RE.search(raw))
    leaks = [s[:70] for s in (enc_texts + opt_texts + rxn_texts) if pfp.TEMPLATE_LEAK_RE.search(s)]

    return {
        "encounters": len(enc_texts),
        "options": len(opt_texts),
        "reactions": len(rxn_texts),
        "avg_encounter_words_single_field": round(sum(enc_word_counts) / max(1, len(enc_word_counts)), 2),
        "min_encounter_words": min(enc_word_counts) if enc_word_counts else 0,
        "avg_option_words": round(sum(opt_word_counts) / max(1, len(opt_word_counts)), 2),
        "avg_reaction_words": round(sum(rxn_word_counts) / max(1, len(rxn_word_counts)), 2),
        "min_reaction_words": min(rxn_word_counts) if rxn_word_counts else 0,
        "duplicate_encounters": dup_encs,
        "duplicate_options": dup_opts,
        "duplicate_reactions": dup_rxns,
        "mojibake_detected": has_mojibake,
        "template_leaks": len(leaks),
        "sample_leaks": leaks[:3],
    }


def dual_engine_monte_carlo(data: Dict[str, Any], runs: int = 5000, seed: int = 10191) -> Dict[str, Any]:
    """Run identical random seeds through BOTH:
      1) Full SweepWeave engine semantics (mirrors sweepweave_engine.mjs & storyworld_reader.html)
      2) Legacy monte_carlo_rehearsal.py semantics (checks ending acceptability_script on landing)
    Track:
      - ending distribution, dead ends, timeouts, turn lengths
      - empirical encounter visit coverage (out of 142)
      - reaction winner diversity (how many distinct reactions actually fire across options!)
      - cross-engine parity mismatches
    """
    encs = data.get("encounters", [])
    enc_by = {e["id"]: e for e in encs}
    all_endings = [e["id"] for e in encs if not (e.get("options") or [])]
    secret_endings = [eid for eid in all_endings if eid.startswith("page_secret_")]

    end_counts_full: Counter[str] = Counter()
    end_counts_mcr: Counter[str] = Counter()
    visited_ever: Counter[str] = Counter()
    rxn_wins_by_opt: Dict[str, Counter[str]] = defaultdict(Counter)
    turn_lengths: List[int] = []
    dead_full = 0
    timeouts_full = 0
    acceptability_mismatches = 0

    for i in range(runs):
        rng = random.Random(seed + i)
        state: Dict[Tuple[str, str], float] = {}
        for ch in data.get("characters", []):
            cid = str(ch["id"])
            for k, v in (ch.get("bnumber_properties") or {}).items():
                if isinstance(v, (int, float)):
                    state[(cid, str(k))] = float(v)

        cur = "b1_caladan_gom_jabbar"
        visited_ever[cur] += 1
        turns = 0
        done = False
        while turns < 180 and cur in enc_by:
            e = enc_by[cur]
            opts = e.get("options") or []
            if not opts:
                end_counts_full[cur] += 1
                ok = bool(pfp._eval_script(e.get("acceptability_script", True), state))
                if ok:
                    end_counts_mcr[cur] += 1
                else:
                    acceptability_mismatches += 1
                    end_counts_mcr["page_end_fallback"] += 1
                turn_lengths.append(turns)
                done = True
                break

            vis = [
                o for o in opts
                if bool(pfp._eval_script(o.get("visibility_script", True), state))
                and bool(pfp._eval_script(o.get("performability_script", True), state))
            ]
            if not vis:
                dead_full += 1
                done = True
                break
            opt = rng.choice(vis)
            rxs = opt.get("reactions") or []
            best_rx = None
            best_score = -1e9
            for rx in rxs:
                sc = pfp._eval_script(rx.get("desirability_script", 0.0), state)
                val = 1.0 if sc is True else (0.0 if sc is False else float(sc or 0.0))
                if val > best_score:
                    best_score = val
                    best_rx = rx
            if not best_rx:
                dead_full += 1
                done = True
                break
            rxn_wins_by_opt[opt["id"]][best_rx["id"]] += 1
            for ae in best_rx.get("after_effects") or []:
                if ae.get("effect_type") == "Bounded Number Effect":
                    st = ae.get("Set") or {}
                    val = pfp._eval_script(ae.get("to"), state)
                    if isinstance(val, (int, float)):
                        state[(str(st["character"]), str(st["keyring"][0]))] = max(-1.0, min(1.0, float(val)))
            cur = best_rx.get("consequence_id")
            if cur in enc_by:
                visited_ever[cur] += 1
            turns += 1
        if not done:
            timeouts_full += 1

    # Also run canonical monte_carlo_rehearsal.py directly for independent confirmation
    mcr_res = mcr.run_monte_carlo(data, num_runs=min(runs, 5000), seed=seed)

    # Metrics
    probs = [c / runs for c in end_counts_full.values() if c > 0]
    shannon_entropy = -sum(p * math.log2(p) for p in probs) if probs else 0.0
    max_entropy = math.log2(len(all_endings)) if all_endings else 1.0
    secret_total = sum(end_counts_full[s] for s in secret_endings)
    max_end_id, max_end_cnt = end_counts_full.most_common(1)[0] if end_counts_full else ("none", 0)

    # Reaction sensitivity: fraction of visited options where >=2 distinct reactions win across runs
    visited_opts = len(rxn_wins_by_opt)
    multi_winner_opts = sum(1 for c in rxn_wins_by_opt.values() if len(c) >= 2)
    triple_winner_opts = sum(1 for c in rxn_wins_by_opt.values() if len(c) >= 3)

    unreached_encs = [e["id"] for e in encs if visited_ever[e["id"]] == 0]
    unreached_ends = [eid for eid in all_endings if end_counts_full[eid] == 0]

    return {
        "runs": runs,
        "dead_ends_full": dead_full,
        "timeouts_full": timeouts_full,
        "mcr_dead_ends": mcr_res["dead_ends"],
        "acceptability_mismatches": acceptability_mismatches,
        "avg_turns": round(sum(turn_lengths) / max(1, len(turn_lengths)), 2),
        "min_turns": min(turn_lengths) if turn_lengths else 0,
        "max_turns": max(turn_lengths) if turn_lengths else 0,
        "encounters_visited": len(visited_ever),
        "encounters_total": len(encs),
        "unreached_encounters": unreached_encs,
        "endings_reached": len(all_endings) - len(unreached_ends),
        "endings_total": len(all_endings),
        "unreached_endings": unreached_ends,
        "max_ending": {"id": max_end_id, "pct": round(100.0 * max_end_cnt / runs, 2)},
        "secret_total_pct": round(100.0 * secret_total / runs, 2),
        "shannon_entropy_bits": round(shannon_entropy, 3),
        "normalized_entropy": round(shannon_entropy / max_entropy, 4),
        "ending_distribution_pct": {
            eid: round(100.0 * end_counts_full[eid] / runs, 2)
            for eid in sorted(all_endings, key=lambda x: -end_counts_full[x])
        },
        "mcr_ending_distribution_pct": {
            eid: round(100.0 * end_counts_mcr[eid] / runs, 2)
            for eid in sorted(all_endings, key=lambda x: -end_counts_mcr[x])
        },
        "reaction_sensitivity": {
            "visited_options": visited_opts,
            "options_with_2plus_winners": multi_winner_opts,
            "options_with_3plus_winners": triple_winner_opts,
            "multi_winner_pct": round(100.0 * multi_winner_opts / max(1, visited_opts), 2),
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit The Golden Path: Chronicles of Dune")
    ap.add_argument("--storyworld", default=str(HERE / "storyworld.json"))
    ap.add_argument("--runs", type=int, default=5000)
    ap.add_argument("--report-out", default=str(HERE / "audit_receipt.json"))
    args = ap.parse_args()

    sw_path = pathlib.Path(args.storyworld).resolve()
    data = json.loads(sw_path.read_text(encoding="utf-8"))

    val_errs = sv.validate_storyworld(str(sw_path))
    pf = pfp.preflight(sw_path, runs=200)
    try:
        pf["world"] = sw_path.relative_to(REPO_ROOT).as_posix()
    except ValueError:
        pf["world"] = sw_path.name
    qg_rep = qg.evaluate_storyworld(data, val_errs)
    prose = audit_prose_quality(data)
    mc = dual_engine_monte_carlo(data, runs=args.runs)

    overall_pass = (
        len(val_errs) == 0
        and pf["ok"]
        and len(pf["warnings"]) == 0
        and qg_rep["pass"]
        and prose["duplicate_encounters"] == 0
        and prose["duplicate_reactions"] == 0
        and not prose["mojibake_detected"]
        and prose["template_leaks"] == 0
        and mc["dead_ends_full"] == 0
        and mc["timeouts_full"] == 0
        and mc["mcr_dead_ends"] == 0
        and mc["endings_reached"] == mc["endings_total"]
        and len(mc["unreached_encounters"]) == 0
        and mc["max_ending"]["pct"] <= 30.0
    )

    report = {
        "overall_pass": overall_pass,
        "validator_errors": val_errs,
        "preflight": pf,
        "quality_gate_pass": qg_rep["pass"],
        "quality_gate_failures": qg_rep["failures"],
        "quality_gate_summary": qg_rep["summary"],
        "prose_audit": prose,
        "monte_carlo": mc,
    }

    out_path = pathlib.Path(args.report_out)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    print("=" * 72)
    print(f"DUNE TETRALOGY AUDIT SUMMARY  |  OVERALL PASS: {overall_pass}")
    print("=" * 72)
    print(f"Validator errors:      {len(val_errs)}")
    print(f"Preflight OK/Warnings: {pf['ok']} / {len(pf['warnings'])}")
    print(f"Quality Gate:          {qg_rep['pass']} (failures: {qg_rep['failures']})")
    print(f"Prose:                 {prose['encounters']} enc (avg {prose['avg_encounter_words_single_field']}w), "
          f"{prose['options']} opt, {prose['reactions']} rxn (avg {prose['avg_reaction_words']}w), "
          f"dups={prose['duplicate_encounters']}/{prose['duplicate_reactions']}, leaks={prose['template_leaks']}")
    print(f"Monte Carlo ({args.runs}):   dead={mc['dead_ends_full']}/{mc['mcr_dead_ends']}, "
          f"timeouts={mc['timeouts_full']}, acc_mismatch={mc['acceptability_mismatches']}")
    print(f"Reachability:          {mc['encounters_visited']}/{mc['encounters_total']} encounters, "
          f"{mc['endings_reached']}/{mc['endings_total']} endings")
    print(f"Ending Balance:        max={mc['max_ending']}, secrets={mc['secret_total_pct']}%, "
          f"H={mc['shannon_entropy_bits']} bits ({mc['normalized_entropy']}), avg_turns={mc['avg_turns']}")
    print(f"Reaction Sensitivity:  {mc['reaction_sensitivity']}")
    print("\n--- Ending Distribution (%) ---")
    for eid, pct in mc["ending_distribution_pct"].items():
        bar = "#" * int(pct)
        print(f"  {eid:38s} {pct:5.2f}%  {bar}")
    if mc["unreached_encounters"]:
        print(f"\nUNREACHED ENCOUNTERS ({len(mc['unreached_encounters'])}): {mc['unreached_encounters'][:15]}")
    return 0 if overall_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
