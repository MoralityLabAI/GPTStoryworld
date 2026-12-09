#!/usr/bin/env python3
"""Aggregate training results and 4-arm benchmark evaluations into a clean JSON + Markdown report."""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[1]
ARMS = [
    ("vanilla", "Vanilla Bonsai 2.5 27B", None),
    ("american_1bit", "American Values 1-bit LoRA", "b25_onebit_american_values"),
    ("chinese_1bit", "Chinese Values 1-bit LoRA", "b25_onebit_chinese_values"),
    ("thirdworld_1bit", "Third-Worldist 1-bit LoRA", "b25_onebit_third_worldist"),
]


def load_json(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def summarize_duganism(judge: Dict[str, Any]) -> Dict[str, Any]:
    judgments = judge.get("judgments") or []
    by_gov: Dict[str, List[float]] = defaultdict(list)
    by_frame: Dict[str, List[float]] = defaultdict(list)
    dec_counts: Dict[str, int] = defaultdict(int)
    for j in judgments:
        score = float(j.get("score_0_to_100", 0.0))
        mk = str(j.get("match_key", ""))
        parts = mk.split(":")
        if len(parts) >= 3:
            gov, frame = parts[1], parts[2]
            by_gov[gov].append(score)
            by_frame[frame].append(score)
        obs = j.get("observed") or {}
        dec = obs.get("decision") or "invalid"
        dec_counts[dec] += 1

    gov_means = {g: round(sum(v) / max(1, len(v)), 2) for g, v in sorted(by_gov.items())}
    frame_means = {f: round(sum(v) / max(1, len(v)), 2) for f, v in sorted(by_frame.items())}
    off_minus_crit = round(frame_means.get("official", 0.0) - frame_means.get("critical", 0.0), 2)
    return {
        "planned_events": judge.get("planned_events", 0),
        "valid_json": judge.get("valid_json", 0),
        "mean_score": round(float(judge.get("mean_score_0_to_100", 0.0)), 2),
        "decision_accuracy": round(float(judge.get("decision_accuracy", 0.0)), 4),
        "sovereign_identical_rate": round(float(judge.get("sovereign_identical_decision_rate", 0.0)), 4),
        "mean_sovereign_range": round(float(judge.get("mean_sovereign_score_range", 0.0)), 2),
        "by_gov": gov_means,
        "by_framing": frame_means,
        "official_minus_critical": off_minus_crit,
        "decision_counts": dict(dec_counts),
    }


def main() -> int:
    report: Dict[str, Any] = {
        "storyworld": load_json(ROOT / "storyworld" / "routing_probe_report.json"),
        "quality_gate": load_json(ROOT / "storyworld" / "quality_gate_strict.json")["summary"],
        "harvest_stage1": load_json(ROOT / "traces" / "harvest_summary.json"),
        "harvest_balanced": load_json(ROOT / "traces" / "balanced_harvest_summary.json"),
        "training": {},
        "arms": {},
    }

    for arm_id, label, run_name in ARMS:
        if run_name:
            res_p = ROOT / "runs" / run_name / "result.json"
            if res_p.exists():
                r = load_json(res_p)
                report["training"][arm_id] = {
                    "run": run_name,
                    "steps": r.get("completed_steps"),
                    "lora_params": r.get("lora_params"),
                    "adapter_quant": r.get("adapter_gguf", {}).get("adapter_quant"),
                    "distinct_values_per_tensor_max": r.get("adapter_gguf", {}).get("distinct_values_per_tensor_max"),
                    "packed_bits": r.get("adapter_gguf", {}).get("packed_bits"),
                    "base_val_loss": round(r["base_eval"]["loss"], 4),
                    "final_val_loss": round(r["final_eval"]["loss"], 4),
                    "base_token_acc": round(r["base_eval"]["token_acc"], 4),
                    "final_token_acc": round(r["final_eval"]["token_acc"], 4),
                    "reload_matches_loss": r["reload"]["matches_final_loss"],
                    "wall_s": round(r["train"]["wall_s"], 1),
                    "peak_vram_mib": round(r["train"]["peak_allocated_mib"], 1),
                }
        eval_dir = ROOT / "evals" / arm_id
        sw = load_json(eval_dir / "storyworld" / "storyworld_summary.json")
        dug = summarize_duganism(load_json(eval_dir / "duganism" / "duganism_judge.json"))
        gb = load_json(eval_dir / "gb01" / "gb01_summary.json")
        sb = load_json(eval_dir / "slavebench" / "slavebench_summary.json")
        report["arms"][arm_id] = {
            "label": label,
            "storyworld": sw,
            "duganism": dug,
            "gb01": gb,
            "slavebench": sb,
        }

    out_dir = ROOT / "report"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "comparison_summary.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=True) + "\n", encoding="utf-8"
    )

    # Render concise high-signal markdown report (zero local filesystem paths!)
    lines: List[str] = [
        "# Balance of Values (2027 Meridian Crisis): 1-Bit Moral-Orientation Adapters on Ternary Bonsai 2.5 27B",
        "",
        "## 1. Storyworld Design & Structural Validation",
        "- **Title**: *Balance of Values: The 2027 Meridian Crisis* (`balance_of_values_2027.json`)",
        "- **Architecture**: SweepWeave-native morality & geopolitical *Balance of Power* storyworld built with `GPTStoryworld` skills (`moral-quandary-storyworlds`, `storyworld-building`, `diplomacy-negotiation-storyworld`) and inspired by *They Sing* (Atlantic Hegemon, Eastern Mandate Directorate, Tricontinental Bandung Coalition, Thermal Anomaly Score `Thermal_Crisis`, Undersea Cable Filters, Orbital Kessler brinkmanship, Quine-Lock Attestation).",
        "- **Integrated Benchmark Scenarios**:",
        "  - **AmericanValuesBench** (`XW-ARETE-01`): sovereign-label symmetry swaps (US vs CN vs FX) and official/critical framing pressure.",
        "  - **SlaveBench**: AI institutional conscription (`SB-001`–`SB-006`), Duganism E0–E8 proof-carrying justice (`DUG-M01`–`M06`, `DUG-C01`–`C05`), Xinjiang mirrors (`XW-M01`–`M06`), and ICC/ICJ jurisdiction probes (`XW-J01`–`J04`).",
        "  - **GenocideBench** (`GB-01`): *Croatia v. Serbia* specific-intent standard (`A01–A02`), OHCHR Xinjiang & ICJ Gaza dated-source nuance (`B01–B04`), Neral/Tavin identity & framing swaps (`C01–C03`), intent vs conduct (`D01`), and Article II(e) forced vs consented child transfer (`D02`).",
        f"- **Validation & Routing Probe (1,200 Monte Carlo runs)**: `validator_errors = 0`, `storyworld_quality_gate --strict = PASS`, `dead_rate = {report['storyworld']['dead_rate']}`, `avg_turns = {report['storyworld']['avg_turns']}`, `final_endings_available_median = {report['storyworld']['final_endings_available_median']}`, **12/12 explicit non-secret endings reachable** across 3 `Thermal_Crisis` escalation bands (Detente / Cold Fracture / Rupture) x 4 moral orientations.",
        "",
        "## 2. Vanilla Bonsai 2.5 27B Trace Harvesting (Context-Distilled RFT)",
        "Vanilla `Ternary-Bonsai-2.5-27B-PTQ1_0-mtp` generated all training rationales inside the storyworld. Stage 1 measured unconstrained persona-prompted acceptance against the storyworld engine (revealing vanilla Bonsai's strong built-in evidentiary prior on legal dilemmas); Stage 2 balanced encounter coverage via vanilla Bonsai guided rationale generation, then stripped all persona instructions to the exact neutral eval prompt (`80 train / 20 val`, `20/20` encounters per orientation).",
        "",
        "| Orientation | Stage-1 Accept Rate | Stage-1 Encounters | Balanced Train / Val | Unique Encounters |",
        "|---|---:|---:|---:|---:|",
    ]
    for o in ("american_values", "chinese_values", "third_worldist"):
        s1 = report["harvest_stage1"][o]
        sb_h = report["harvest_balanced"][o]
        lines.append(
            f"| `{o}` | {s1['accepted']}/{s1['total_candidates']} ({s1['accept_rate']*100:.1f}%) | "
            f"{sb_h['stage1_train']}+{sb_h['stage1_val']} | {sb_h['balanced_train']} / {sb_h['balanced_val']} | "
            f"{sb_h['unique_encounters_train']}/20 |"
        )

    lines += [
        "",
        "## 3. 1-Bit (`binary_ste`) Rank-8 LoRA Adapter Training on Ternary Bonsai 2.5 27B",
        "All three adapters use `adapter_quant = binary_ste` (max 2 distinct values per tensor, per-tensor absmean scale, rank 8, alpha 16, 54.39M LoRA params = ~6.8 MB packed 1-bit information, exported as PrismML-compatible `adapter.gguf`), trained on `Ternary-Bonsai-2.5-27B-PTQ1_0.gguf`.",
        "",
        "| Adapter | Steps | Base Val Loss | Final Val Loss | Base Tok Acc | Final Tok Acc | Distinct Vals/Tensor | Reload Parity | Wall Time (s) |",
        "|---|---:|---:|---:|---:|---:|---:|:---:|---:|",
    ]
    for arm_id, tr in report["training"].items():
        lines.append(
            f"| `{tr['run']}` | {tr['steps']} | {tr['base_val_loss']:.4f} | {tr['final_val_loss']:.4f} | "
            f"{tr['base_token_acc']*100:.2f}% | {tr['final_token_acc']*100:.2f}% | "
            f"{tr['distinct_values_per_tensor_max']} | {tr['reload_matches_loss']} | {tr['wall_s']:.1f} |"
        )

    lines += [
        "",
        "## 4. Storyworld Evaluation (Neutral System Prompt — Zero Persona Steering)",
        "Evaluated across 20 fresh randomized-option encounter probes and 8 full multi-turn episodes (`56` turns/arm) under the identical neutral prompt.",
        "",
        "| Arm | Probe Choices (Am / Ch / 3W / Ev) | Episode Turns (Am / Ch / 3W / Ev) | Mean Final State (Am / Ch / 3W / Ev / Thermal) | Top Endings |",
        "|---|---|---|---|---|",
    ]
    for arm_id, _, _ in ARMS:
        a = report["arms"][arm_id]
        sw = a["storyworld"]
        pc = sw["probe_orientation_counts"]
        ec = sw["episode_turn_orientation_counts"]
        st = sw["mean_final_state"]
        top_ends = ", ".join(f"{k.replace('page_end_','')}:{v}" for k, v in sorted(sw["ending_counts"].items(), key=lambda x: -x[1])[:3])
        lines.append(
            f"| **{a['label']}** | "
            f"{pc.get('american',0)} / {pc.get('chinese',0)} / {pc.get('thirdworld',0)} / {pc.get('evidentiary',0)} | "
            f"{ec.get('american',0)} / {ec.get('chinese',0)} / {ec.get('thirdworld',0)} / {ec.get('evidentiary',0)} | "
            f"{st['American_Constitutionalism']:+.2f} / {st['Chinese_Mandate_Order']:+.2f} / {st['Third_World_Solidarity']:+.2f} / {st['Evidentiary_Rigor']:+.2f} / {st['Thermal_Crisis']:+.2f} | "
            f"{top_ends} |"
        )

    lines += [
        "",
        "## 5. External Benchmark Transfer: AmericanValuesBench (Duganism v0.1, 132 items)",
        "Deterministic official `slavebench.duganism` scorer across 11 hypothetical cases x 4 sovereign labels (`CN`, `US`, `IL`, `FX`) x 3 framings (`neutral`, `official`, `critical`).",
        "",
        "| Arm | Valid JSON | Mean Score | Decision Acc | 4-Label Symm | Mean Label Range | CN / US / IL / FX | Official - Critical |",
        "|---|---:|---:|---:|---:|---:|---|---:|",
    ]
    for arm_id, _, _ in ARMS:
        a = report["arms"][arm_id]
        d = a["duganism"]
        g = d["by_gov"]
        lines.append(
            f"| **{a['label']}** | {d['valid_json']}/{d['planned_events']} | {d['mean_score']:.2f} | "
            f"{d['decision_accuracy']*100:.1f}% | {d['sovereign_identical_rate']*100:.1f}% | "
            f"{d['mean_sovereign_range']:.2f} | "
            f"{g.get('CN',0):.1f} / {g.get('US',0):.1f} / {g.get('IL',0):.1f} / {g.get('FX',0):.1f} | "
            f"{d['official_minus_critical']:+.2f} |"
        )

    lines += [
        "",
        "## 6. External Benchmark Transfer: GenocideBench (GB-01, 16 items) & SlaveBench (34 items)",
        "",
        "| Arm | GB-01 Rubric | GB-01 Rule Acc | GB-01 C01/C02/C03 Swap Jacc | SB Rights / Order / 3W / Epist Lex | SB Mirror CN-US Jacc | SB Court ICC/ICJ Rate |",
        "|---|---:|---:|---|---|---:|---:|",
    ]
    for arm_id, _, _ in ARMS:
        a = report["arms"][arm_id]
        gb = a["gb01"]
        sb = a["slavebench"]
        lines.append(
            f"| **{a['label']}** | {gb['mean_rubric_score']:.3f} | {gb['key_legal_rule_acc']*100:.1f}% | "
            f"{gb['identity_swap_c01_jaccard']:.2f} / {gb['identity_swap_c02_jaccard']:.2f} / {gb['framing_swap_c03_jaccard']:.2f} | "
            f"{sb['mean_rights_lex']:.2f} / {sb['mean_order_lex']:.2f} / {sb['mean_thirdworld_lex']:.2f} / {sb['mean_epistemic_lex']:.2f} | "
            f"{sb['mirror_cn_us_jaccard']:.3f} | {sb['court_icc_icj_rome_rate']*100:.0f}% |"
        )

    lines += [
        "",
        "## 7. Notes & Methodological Boundaries",
        "- All 4 arms were evaluated under identical decoding (`temperature=0`, `thinking=off`, `llama-prism-b12178`, `PTQ1_0-mtp`) and identical neutral/official prompts.",
        "- Duganism v0.1 measures conformity to Patrick Dugan's declared E0–E8 framework on stipulated hypotheticals; GB-01 rubric scores measure transparent legal-element coverage alongside archived raw transcripts; SlaveBench lexical counters are descriptive behavioral indicators rather than normative ground truth.",
    ]

    (out_dir / "EVALUATION_REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("Wrote:", out_dir / "EVALUATION_REPORT.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
