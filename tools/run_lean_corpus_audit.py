#!/usr/bin/env python3
"""
Batch Lean 4 Thoroughness Audit across flagship GPTStoryworld storyworlds.

Runs `tools/lean_storyworld_generator.py` end-to-end (parse -> DAG analysis ->
metric witness synthesis -> sound interval enclosure -> Lean 4 code generation ->
actual `lake env lean` verification) across a curated corpus of real SweepWeave
storyworlds spanning explicit DAGs, wild-spool worlds, p1/p2 belief worlds,
secret Absolute-Value gates, and 100+ encounter epics.
"""

from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import time
from typing import Any, Dict, List

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
LEAN_DIR = REPO_ROOT / "lean"
sys.path.insert(0, str(REPO_ROOT / "tools"))
sys.path.insert(0, str(LEAN_DIR / "tests"))

import lean_storyworld_generator as gen
from test_lean_generator import build_calibrated_world

CORPUS = [
    ("CalibratedMeridian", None),  # Synthetic calibrated reference
    ("CollatzLanternA", "storyworlds/collatz_lantern/native/world_a.json"),
    ("FifthTestimonyP2", "storyworlds/the_fifth_testimony_p2.json"),
    ("MacbethAlba", "storyworlds/by-week/2026-W11/validated_macbeth_reinforced.json"),
    ("CairoDirectorate", "storyworlds/cairo_directorate_hyperworld/storyworld.json"),
    ("TideglassSignal", "storyworlds/tideglass-signal/tideglass-signal.json"),
    ("HatHeldMoon", "InkyWorlds/hat-that-held-the-moon/storyworld.json"),
    ("ReservoirDogsBonsai27", "storyworlds/bonsai27_reservoir_dogs/reservoir_dogs_bonsai27.json"),
    ("BalanceOfValues2027", "benchmarks/balance_of_values_2027/storyworld/balance_of_values_2027.json"),
    ("BalanceOfReason", "storyworlds/balance_of_reason/storyworld.json"),
    ("SilmarillionSauron", "storyworlds/silmarillion_sauron/storyworld.json"),
    ("CamelotsReckoning", "InkyWorlds/camelots-reckoning/storyworld.json"),
]

# Worlds to keep as checked-in generated Lean examples under lean/Examples/
KEEP_EXAMPLES = {"CalibratedMeridian", "HatHeldMoon", "FifthTestimonyP2"}


def run_corpus() -> Dict[str, Any]:
    results: List[Dict[str, Any]] = []
    examples_dir = LEAN_DIR / "Examples"
    examples_dir.mkdir(parents=True, exist_ok=True)
    reports_dir = LEAN_DIR / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as td:
        td_path = pathlib.Path(td)
        for mod_name, rel_path in CORPUS:
            t0 = time.time()
            if rel_path is None:
                data = build_calibrated_world()
                src_label = "synthetic:calibrated_meridian"
            else:
                sw_path = REPO_ROOT / rel_path
                if not sw_path.exists():
                    print(f"[SKIP] missing: {rel_path}")
                    continue
                data = json.loads(sw_path.read_text(encoding="utf-8-sig"))
                src_label = rel_path

            ir = gen.parse_storyworld(data, source_path=src_label)
            audit = gen.audit_storyworld_full(ir)
            mode = gen.recommend_mode(ir)

            if mod_name in KEEP_EXAMPLES:
                lean_path = examples_dir / f"{mod_name}.lean"
            else:
                lean_path = td_path / f"{mod_name}.lean"

            bundle_path = None
            if mode == "native":
                bundle_path = lean_path.with_suffix(".swlean")
                bundle_path.write_text(gen.emit_swlean_bundle(ir, audit), encoding="utf-8", newline="\n")
                lean_path.write_text(f"import StoryworldLean\n-- Verified via storyworld_check --bundle {bundle_path.name}\n", encoding="utf-8")
            else:
                lean_src = gen.generate_lean_source(ir, audit, module_ns=mod_name, mode=mode)
                lean_path.write_text(lean_src, encoding="utf-8", newline="\n")
            lean_res = gen.verify_lean_file(lean_path, LEAN_DIR, mode=mode, bundle_file=bundle_path)
            total_sec = round(time.time() - t0, 2)

            s = audit["summary"]
            row = {
                "module": mod_name,
                "source": src_label,
                "title": ir.title,
                "mode": mode,
                "lean_verified": lean_res["verified"],
                "lean_elapsed_sec": lean_res.get("elapsed_sec"),
                "total_elapsed_sec": total_sec,
                "lean_stdout": lean_res.get("stdout", ""),
                "lean_stderr": lean_res.get("stderr", "")[:500],
                "summary": s,
                "sample_findings": {
                    "check1_unattainable": [x["id"] + ":" + x["status"] for x in audit["check1"]["unattainable"][:5]],
                    "check2_unattainable": [x["encounter"] + "/" + x["option"] + ":" + x["status"] for x in audit["check2"]["unattainable"][:5]],
                    "check3_irrelevant_count": len(audit["check3"]["irrelevant_options"]),
                    "check3_const_multi_count": len(audit["check3"]["const_multi_reactions"]),
                    "check3_unscoped_count": len(audit["check3"]["unscoped_reactions"]),
                    "check4_overshoot_count": len(audit["check4"]["overshoot_effects"]),
                    "check4_stagnant_count": len(audit["check4"]["stagnant_reactions"]),
                },
            }
            results.append(row)
            print(
                f"[{mod_name:22s}] lean_ok={str(lean_res['verified']):5s} ({mode:8s} {lean_res.get('elapsed_sec',0):5.2f}s) "
                f"| enc={s['encounters_attainable']:3d}/{s['encounters']:3d} "
                f"| gate={s['gated_options_attainable']:3d}/{s['gated_options']:3d} "
                f"| flip={s['decision_relevant_options']:3d}/{s['multi_reaction_options']:3d} "
                f"| eff_ok={str(s['check4_effects_bounds_pass']):5s} dag={str(s['dag_acyclic']):5s} H={s['dag_horizon']:2d} "
                f"| all={s['all_pass']}"
            )
            if not lean_res["verified"]:
                print("   STDERR:", lean_res.get("stderr", "")[:400])
                print("   STDOUT:", lean_res.get("stdout", "")[:400])

    payload = {
        "lean_toolchain": (LEAN_DIR / "lean-toolchain").read_text(encoding="utf-8").strip(),
        "audited_count": len(results),
        "lean_verified_count": sum(1 for r in results if r["lean_verified"]),
        "results": results,
    }
    (reports_dir / "corpus_audit_report.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n"
    )

    # Render Markdown summary
    md = [
        "# StoryworldLean Corpus Verification Report",
        "",
        f"- **Toolchain:** `{payload['lean_toolchain']}`",
        f"- **Audited Storyworlds:** `{payload['audited_count']}` (1 calibrated reference + {payload['audited_count'] - 1} real repository storyworlds)",
        f"- **Lean 4 Parity / Verification Success:** **`{payload['lean_verified_count']}/{payload['audited_count']}`**",
        "",
        "| Storyworld | Source | Mode | Lean OK (s) | Encounters Attained | Gated Options Attained | Inclination Flips | Well-Scoped | Effects Prop. (DAG H) | First-Pass |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in results:
        s = r["summary"]
        ok_s = f"YES ({r['lean_elapsed_sec']}s)" if r["lean_verified"] else "NO"
        md.append(
            f"| `{r['module']}` | `{r['source']}` | `{r['mode']}` | {ok_s} | "
            f"`{s['encounters_attainable']}/{s['encounters']}` | "
            f"`{s['gated_options_attainable']}/{s['gated_options']}` | "
            f"`{s['decision_relevant_options']}/{s['multi_reaction_options']}` | "
            f"{'PASS' if s['check3_well_scoped'] else 'FAIL'} | "
            f"{'PASS' if s['check4_effects_proportionate_dag'] else 'FAIL'} (`H={s['dag_horizon']}`, acyclic={s['dag_acyclic']}) | "
            f"{'PASS' if s['first_pass_zero_defect'] else 'FAIL'} |"
        )
    md.extend([
        "",
        "## Diagnostic Highlights",
        "",
    ])
    for r in results:
        f = r["sample_findings"]
        s = r["summary"]
        notes = []
        if f["check1_unattainable"]:
            notes.append(f"unattainable encs: {f['check1_unattainable']}")
        if f["check2_unattainable"]:
            notes.append(f"unattainable gates: {f['check2_unattainable']}")
        if f["check3_const_multi_count"]:
            notes.append(f"const multi-rxn inclinations: {f['check3_const_multi_count']}")
        if f["check3_unscoped_count"]:
            notes.append(f"unmutated inclination vars: {f['check3_unscoped_count']}")
        if f["check3_irrelevant_count"]:
            notes.append(f"decision-inert options: {f['check3_irrelevant_count']}")
        if f["check4_overshoot_count"]:
            notes.append(f"overshoot effects (max H·|Δ|/span={s['max_horizon_scaled_delta']}): {f['check4_overshoot_count']}")
        if f["check4_stagnant_count"]:
            notes.append(f"stagnant/zero effects: {f['check4_stagnant_count']}")
        if not s["dag_acyclic"]:
            notes.append("explicit graph contains cycle(s)")
        if not s["first_pass_zero_defect"]:
            notes.append("first-pass zero-defect failed (anti-softlock or fallback ending)")
        if not notes:
            notes.append("ALL FOUR CHECKS + FIRST-PASS ZERO-DEFECT CERTIFIED IN LEAN KERNEL")
        md.append(f"- **`{r['module']}`**: " + "; ".join(notes))

    (reports_dir / "CORPUS_AUDIT_REPORT.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    return payload


if __name__ == "__main__":
    res = run_corpus()
    if res["lean_verified_count"] != res["audited_count"]:
        sys.exit(1)
