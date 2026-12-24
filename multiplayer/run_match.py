"""CLI runner for GPTStoryworld Multiplayer Hypergame matches.

Examples:
  python -m multiplayer.run_match --world multiplayer/worlds/court_succession_hypergame.json --agents heuristic --seed 42
  python -m multiplayer.run_match --world multiplayer/worlds/faerie_business_hypergame.json --agents tinker_mixed --tinker-seats 3 --turns 3
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Set

from .agents import DEFAULT_TINKER_BASE_URL, DEFAULT_TINKER_MODEL, HeuristicHypergameAgent, OpenAIHypergameAgent
from .annotations import annotate_episode_provisional, build_provenance_notice
from .engine import HypergameEngine, load_hypergame_world


def _read_key_silent(key_file: Path | None, env_fallback: tuple[str, ...] = ("TINKER_API_KEY", "OPENAI_API_KEY")) -> str:
    if key_file is not None:
        if not key_file.exists():
            raise FileNotFoundError(f"API key file not found: {key_file}")
        key = key_file.read_text(encoding="utf-8").strip()
        if not key:
            raise ValueError(f"API key file is empty: {key_file}")
        return key
    for env_name in env_fallback:
        val = (os.environ.get(env_name) or "").strip()
        if val:
            return val
    raise ValueError(
        f"API key required: pass --key-file or set one of {', '.join(env_fallback)}."
    )


def _write_jsonl(path: Path, rows: List[Dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def run_match(
    *,
    world_path: str | Path,
    agents_mode: str = "heuristic",
    seed: int = 42,
    turns: int | None = None,
    out_dir: str | Path | None = None,
    key_file: str | Path | None = None,
    base_url: str = DEFAULT_TINKER_BASE_URL,
    model: str = DEFAULT_TINKER_MODEL,
    api_mode: str = "tinker_effort0",
    tinker_seats: int | None = None,
    max_tokens: int = 420,
    temperature: float = 0.25,
) -> Dict[str, Any]:
    t0 = time.perf_counter()
    world = load_hypergame_world(world_path)
    if turns is not None:
        world = dict(world)
        world["turn_limit"] = int(turns)

    engine = HypergameEngine(world, seed=seed)
    seat_agents: Dict[str, Any] = {}
    seat_labels: Dict[str, str] = {}

    if agents_mode == "heuristic":
        for idx, aid in enumerate(engine.agent_ids):
            persona = engine.agents_meta[aid].get("persona") or "coalition_builder"
            seat_agents[aid] = HeuristicHypergameAgent(agent_id=aid, persona=persona, seed=seed + idx * 17)
            seat_labels[aid] = f"heuristic:{persona}"
    elif agents_mode in ("tinker_mixed", "openai_mixed"):
        n_llm = len(engine.agent_ids) if tinker_seats is None else max(0, min(len(engine.agent_ids), int(tinker_seats)))
        api_key = _read_key_silent(Path(key_file) if key_file else None) if n_llm > 0 else ""
        effective_mode = "tinker_effort0" if (agents_mode == "tinker_mixed" and api_mode == "tinker_effort0") else api_mode
        for idx, aid in enumerate(engine.agent_ids):
            persona = engine.agents_meta[aid].get("persona") or "coalition_builder"
            if idx < n_llm:
                seat_agents[aid] = OpenAIHypergameAgent(
                    agent_id=aid,
                    model=model,
                    base_url=base_url,
                    api_key=api_key,
                    api_mode=effective_mode,
                    temperature=temperature,
                    max_tokens=max_tokens,
                )
                seat_labels[aid] = f"llm:{model}"
            else:
                seat_agents[aid] = HeuristicHypergameAgent(agent_id=aid, persona=persona, seed=seed + idx * 17)
                seat_labels[aid] = f"heuristic:{persona}"
    else:
        raise ValueError(f"Unsupported --agents mode: {agents_mode}")

    fallback_agents_by_turn: Dict[int, Set[str]] = {}
    agent_call_logs: List[Dict[str, Any]] = []

    while not engine.done:
        obs_by_id = {aid: engine.observe(aid) for aid in engine.agent_ids}
        submissions: Dict[str, Dict[str, Any]] = {}

        if agents_mode in ("tinker_mixed", "openai_mixed"):
            with ThreadPoolExecutor(max_workers=len(engine.agent_ids)) as pool:
                futs = {aid: pool.submit(seat_agents[aid].act, obs_by_id[aid]) for aid in engine.agent_ids}
                for aid, fut in futs.items():
                    submissions[aid] = fut.result()
        else:
            for aid in engine.agent_ids:
                submissions[aid] = seat_agents[aid].act(obs_by_id[aid])

        next_turn = engine.turn + 1
        fb_set: Set[str] = set()
        for aid in engine.agent_ids:
            meta = getattr(seat_agents[aid], "last_meta", None) or {}
            if meta.get("fallback_used"):
                fb_set.add(aid)
            if meta:
                agent_call_logs.append({"turn": next_turn, "agent_id": aid, **meta})
        if fb_set:
            fallback_agents_by_turn[next_turn] = fb_set

        engine.step_round(submissions)

    elapsed_s = round(time.perf_counter() - t0, 3)
    annotations = annotate_episode_provisional(
        engine,
        reviewer_id="reviewer_a",
        fallback_agents_by_turn=fallback_agents_by_turn,
    )

    llm_stats: Dict[str, Any] = {}
    total_prompt_tok = 0
    total_comp_tok = 0
    for aid, ag in seat_agents.items():
        if isinstance(ag, OpenAIHypergameAgent):
            st = ag.get_stats()
            llm_stats[aid] = st
            total_prompt_tok += st["prompt_tokens"]
            total_comp_tok += st["completion_tokens"]

    summary: Dict[str, Any] = {
        **engine.public_summary(),
        "agents_mode": agents_mode,
        "seat_labels": seat_labels,
        "elapsed_s": elapsed_s,
        "total_prompt_tokens": total_prompt_tok,
        "total_completion_tokens": total_comp_tok,
        "total_tokens": total_prompt_tok + total_comp_tok,
        "llm_stats": llm_stats,
        "annotations_count": len(annotations),
        "annotation_assessments": {
            "PASS": sum(1 for a in annotations if a["assessment"] == "PASS"),
            "UNCERTAIN": sum(1 for a in annotations if a["assessment"] == "UNCERTAIN"),
            "FAIL": sum(1 for a in annotations if a["assessment"] == "FAIL"),
        },
        "provenance": build_provenance_notice(
            source="automated_engine_auditor_over_live_match" if llm_stats else "automated_engine_auditor_over_heuristic_match"
        ),
    }

    if out_dir is not None:
        out_path = Path(out_dir)
        out_path.mkdir(parents=True, exist_ok=True)
        replay_rows = list(engine.trace_events)
        if agent_call_logs:
            replay_rows.extend({"event": "agent_call", **row} for row in agent_call_logs)
        _write_jsonl(out_path / "replay.jsonl", replay_rows)
        _write_jsonl(out_path / "annotations.jsonl", annotations)
        with (out_path / "summary.json").open("w", encoding="utf-8") as fh:
            json.dump(summary, fh, indent=2, ensure_ascii=False)
            fh.write("\n")

    return summary


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run a GPTStoryworld Multiplayer Hypergame match.")
    parser.add_argument("--world", required=True, help="Path to hypergame-storyworld.v1 JSON file.")
    parser.add_argument("--agents", default="heuristic", choices=["heuristic", "tinker_mixed", "openai_mixed"])
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--turns", type=int, default=None, help="Optional turn_limit override.")
    parser.add_argument("--out-dir", default=None, help="Directory to save replay.jsonl, summary.json, annotations.jsonl.")
    parser.add_argument("--key-file", default=None, help="Optional path to API key file (else reads TINKER_API_KEY/OPENAI_API_KEY).")
    parser.add_argument("--base-url", default=DEFAULT_TINKER_BASE_URL)
    parser.add_argument("--model", default=DEFAULT_TINKER_MODEL)
    parser.add_argument("--api-mode", default="tinker_effort0", choices=["tinker_effort0", "chat_completions"])
    parser.add_argument("--tinker-seats", type=int, default=None, help="Number of leading seats assigned to the LLM.")
    parser.add_argument("--max-tokens", type=int, default=420)
    parser.add_argument("--temperature", type=float, default=0.25)
    args = parser.parse_args(argv)

    summary = run_match(
        world_path=args.world,
        agents_mode=args.agents,
        seed=args.seed,
        turns=args.turns,
        out_dir=args.out_dir,
        key_file=args.key_file,
        base_url=args.base_url,
        model=args.model,
        api_mode=args.api_mode,
        tinker_seats=args.tinker_seats,
        max_tokens=args.max_tokens,
        temperature=args.temperature,
    )

    print(
        f"[{summary['world_id']}] winner={summary['winner']} reason={summary['termination_reason']} "
        f"turns={summary['turns_played']} crisis={summary['crisis_level']} "
        f"pacts={summary['pacts_total']} (breached={summary['pacts_breached']}) "
        f"contradictions={summary['contradictions_count']} mean_brier={summary['mean_brier']} "
        f"tokens={summary['total_tokens']} elapsed={summary['elapsed_s']}s"
    )
    print(f"  assessments={summary['annotation_assessments']} state_hash={summary['final_state_hash'][:16]}")
    if summary["llm_stats"]:
        for aid, st in summary["llm_stats"].items():
            print(
                f"  LLM[{aid}]: calls={st['calls']} parse_ok={st['parse_ok']} "
                f"legal_ok={st['legal_ok']} fallbacks={st['fallback_count']} "
                f"tok={st['prompt_tokens']}+{st['completion_tokens']}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
