#!/usr/bin/env python3
"""Master compiler, DAG/reachability verifier, and SWMD exporter for
'Mairon: A Silmarillion of Order and Shadow' (SweepWeave 0.1.9)."""

from __future__ import annotations

import collections
import json
import pathlib
import sys
from typing import Any, Dict, List, Set

SRC_DIR = pathlib.Path(__file__).resolve().parent
WORLD_DIR = SRC_DIR.parent
REPO_ROOT = WORLD_DIR.parents[1]
sys.path.insert(0, str(SRC_DIR))

from schema import CREATED_TS, build_authored_properties, build_characters, str_const
from act1_ainulindale import get_act1_encounters
from act2_trees_angband import get_act2_encounters
from act3_siege_beleriand import get_act3_encounters
from act4_tol_in_gaurhoth import get_act4_encounters
from act5_annatar_eregion import get_act5_encounters
from act6_nine_and_seven import get_act6_encounters
from act7_akallabeth import get_act7_encounters
from act8_last_alliance import get_act8_encounters
from act9_secrets_and_endings import get_ending_encounters, get_secret_crucible_encounters


def build_spools(spool_map: Dict[str, List[str]]) -> List[Dict[str, Any]]:
    spool_meta = [
        ("spool_act1_ainulindale", "General", "Act I · The Music and the Two Lamps", True),
        ("spool_act2_trees_angband", "General", "Act II · The Chaining of Melkor & Regency of Angband", False),
        ("spool_act3_siege_beleriand", "General", "Act III · The Long Siege & Breaking of Beleriand", False),
        ("spool_act4_tol_in_gaurhoth", "General", "Act IV · Tol-in-Gaurhoth, Lúthien & War of Wrath", False),
        ("spool_act5_annatar_eregion", "General", "Act V · Annatar, Lord of Gifts & The Rings of Power", False),
        ("spool_act6_nine_and_seven", "General", "Act VI · The Nine, The Seven & Shadow of the East", False),
        ("spool_act7_akallabeth", "General", "Act VII · Akallabêth — The Prisoner of Armenelos", False),
        ("spool_act8_last_alliance", "General", "Act VIII · The Undying Shadow & The Last Alliance", False),
        ("spool_secrets_apocrypha", "General", "Secret Crucibles · Unwritten Chords of Arda", False),
        ("spool_endings", "Endings", "Endings · The Dooms of Arda", True),
    ]
    spools: List[Dict[str, Any]] = []
    for idx, (sid, stype, sname, starts_active) in enumerate(spool_meta):
        spools.append(
            {
                "id": sid,
                "spool_type": stype,
                "spool_name": sname,
                "creation_index": idx,
                "creation_time": CREATED_TS,
                "modified_time": CREATED_TS,
                "starts_active": starts_active,
                "encounters": list(spool_map.get(sid, [])),
            }
        )
    return spools


def verify_topology(encounters: List[Dict[str, Any]]) -> Dict[str, Any]:
    by_id = {e["id"]: e for e in encounters}
    errors: List[str] = []

    if len(by_id) != len(encounters):
        errors.append("Duplicate encounter IDs detected")

    # Check outgoing links and Option 0 unconditional invariant
    adj: Dict[str, Set[str]] = collections.defaultdict(set)
    for e in encounters:
        eid = e["id"]
        opts = e.get("options") or []
        if opts:
            o0 = opts[0]
            if o0.get("visibility_script") is not True or o0.get("performability_script") is not True:
                errors.append(f"Option 0 on {eid} is gated (softlock violation)")
        for o in opts:
            for r in o.get("reactions") or []:
                cid = r.get("consequence_id")
                if not cid or cid not in by_id:
                    errors.append(f"Invalid consequence_id {cid!r} on {r.get('id')}")
                else:
                    adj[eid].add(cid)

    # BFS reachability from enc_001
    start = "enc_001"
    visited: Set[str] = set()
    q = collections.deque([start])
    while q:
        u = q.popleft()
        if u in visited:
            continue
        visited.add(u)
        for v in adj.get(u, ()):
            if v not in visited:
                q.append(v)

    unreachable = sorted(set(by_id.keys()) - visited)
    if unreachable:
        errors.append(f"{len(unreachable)} unreachable encounters from {start}: {unreachable[:10]}")

    # Cycle detection (DFS 3-color)
    color: Dict[str, int] = {}
    cycles: List[str] = []

    def dfs(u: str) -> None:
        color[u] = 1
        for v in adj.get(u, ()):
            c = color.get(v, 0)
            if c == 1:
                cycles.append(f"{u}->{v}")
            elif c == 0:
                dfs(v)
        color[u] = 2

    for eid in by_id:
        if color.get(eid, 0) == 0:
            dfs(eid)
    if cycles:
        errors.append(f"Cycles detected in encounter graph: {cycles[:10]}")

    return {
        "total_encounters": len(encounters),
        "reachable_encounters": len(visited),
        "unreachable": unreachable,
        "cycles": cycles,
        "errors": errors,
    }


def calibrate_bipolar_dynamics(encounters: List[Dict[str, Any]]) -> Dict[str, float]:
    """Zero-drift bipolar calibration across the 64-turn horizon.
    Eliminates monotonic positive-bias saturation so every core trait and pValue/p2Value
    belief remains expressive across [-0.85, +0.85] all the way to Act VIII while
    preserving exact relative choice polarity on every encounter."""
    deltas_by_prop: Dict[str, List[float]] = collections.defaultdict(list)
    for e in encounters:
        if e["id"] == "enc_112" or not (e.get("options") or []):
            continue
        for o in e.get("options") or []:
            for r in o.get("reactions") or []:
                for ae in r.get("after_effects") or []:
                    if ae.get("effect_type") != "Bounded Number Effect":
                        continue
                    kr = (ae.get("Set") or {}).get("keyring") or []
                    if not kr:
                        continue
                    prop = str(kr[0])
                    to_ops = (ae.get("to") or {}).get("operands") or []
                    if len(to_ops) >= 2:
                        add_ops = to_ops[1].get("operands") or []
                        if add_ops and add_ops[0].get("pointer_type") == "Bounded Number Constant":
                            deltas_by_prop[prop].append(float(add_ops[0]["value"]))

    mean_shift: Dict[str, float] = {}
    for prop, vals in deltas_by_prop.items():
        if not vals:
            continue
        mu = sum(vals) / len(vals)
        # Full drift centering toward 0.0 equilibrium so opposite playstyles reach both
        # negative and positive poles cleanly across all 8 core traits and 23 beliefs.
        shift = mu * 0.98 if mu > 0.008 else (mu * 0.85 if mu < -0.008 else 0.0)
        mean_shift[prop] = shift

    for e in encounters:
        if e["id"] == "enc_112" or not (e.get("options") or []):
            continue
        for o in e.get("options") or []:
            for r in o.get("reactions") or []:
                for ae in r.get("after_effects") or []:
                    if ae.get("effect_type") != "Bounded Number Effect":
                        continue
                    kr = (ae.get("Set") or {}).get("keyring") or []
                    if not kr:
                        continue
                    prop = str(kr[0])
                    shift = mean_shift.get(prop, 0.0)
                    to_ops = (ae.get("to") or {}).get("operands") or []
                    if len(to_ops) >= 2:
                        add_ops = to_ops[1].get("operands") or []
                        if add_ops and add_ops[0].get("pointer_type") == "Bounded Number Constant":
                            raw_v = float(add_ops[0]["value"])
                            new_v = max(-0.14, min(0.14, (raw_v - shift) * 1.05))
                            if abs(new_v) < 0.015:
                                new_v = 0.02 if raw_v >= shift else -0.02
                            add_ops[0]["value"] = round(new_v, 4)
    return mean_shift


def compile_storyworld() -> Dict[str, Any]:
    acts = [
        get_act1_encounters,
        get_act2_encounters,
        get_act3_encounters,
        get_act4_encounters,
        get_act5_encounters,
        get_act6_encounters,
        get_act7_encounters,
        get_act8_encounters,
        get_secret_crucible_encounters,
        get_ending_encounters,
    ]
    encounters: List[Dict[str, Any]] = []
    spool_map: Dict[str, List[str]] = collections.defaultdict(list)
    idx = 0
    for fn in acts:
        chunk = fn(start_index=idx)
        for enc in chunk:
            encounters.append(enc)
            for sid in enc.get("connected_spools") or []:
                spool_map[sid].append(enc["id"])
        idx += len(chunk)

    calibrate_bipolar_dynamics(encounters)

    topo = verify_topology(encounters)
    if topo["errors"]:
        raise RuntimeError("Topology verification failed:\n  - " + "\n  - ".join(topo["errors"]))

    storyworld: Dict[str, Any] = {
        "IFID": "SW-SILMARILLION-MAIRON-SAURON-0001",
        "storyworld_title": "Mairon: A Silmarillion of Order and Shadow",
        "title": "Mairon: A Silmarillion of Order and Shadow",
        "storyworld_author": "GPTStoryworld",
        "sweepweave_version": "0.1.9",
        "about_text": str_const(
            "Spanning the Music of the Ainur, the Two Lamps, the Regency of Angband, "
            "Tol-in-Gaurhoth, Eregion, the Downfall of Númenor, and the Slopes of Orodruin. "
            "Play as Mairon — foremost Maia of Aulë, Lieutenant of Morgoth, Annatar Lord of Gifts, "
            "High Counsellor Zîgur, and the Dark Lord of Mordor — across 134 branching scenes, "
            "12 cast minds, nested first- and second-order beliefs, 6 secret crucibles, and 16 endings."
        ),
        "css_theme": "obsidian_gold",
        "font_size": "16",
        "language": "en",
        "rating": "teen",
        "debug_mode": False,
        "display_mode": 1,
        "creation_time": CREATED_TS,
        "modified_time": CREATED_TS,
        "characters": build_characters(),
        "authored_properties": build_authored_properties(),
        "spools": build_spools(spool_map),
        "encounters": encounters,
    }
    return storyworld


def main() -> int:
    sw = compile_storyworld()
    out_json = WORLD_DIR / "storyworld.json"
    out_json.write_text(
        json.dumps(sw, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    size_mb = out_json.stat().st_size / (1024 * 1024)
    n_encs = len(sw["encounters"])
    n_ends = sum(1 for e in sw["encounters"] if not (e.get("options") or []))
    n_opts = sum(len(e.get("options") or []) for e in sw["encounters"])
    n_rxns = sum(len(o.get("reactions") or []) for e in sw["encounters"] for o in (e.get("options") or []))
    n_effs = sum(
        len(r.get("after_effects") or [])
        for e in sw["encounters"]
        for o in (e.get("options") or [])
        for r in (o.get("reactions") or [])
    )
    print(
        f"Compiled {out_json.name}: {n_encs} encounters ({n_ends} endings), "
        f"{len(sw['spools'])} spools, {len(sw['characters'])} characters, "
        f"{n_opts} options, {n_rxns} reactions, {n_effs} effects ({size_mb:.2f} MB)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
