#!/usr/bin/env python3
"""Master compiler, strict 20-spool/300-encounter/20-char/12-ending/8-var verifier,
and bipolar dynamics calibrator for 'Mairon: A Silmarillion of Order and Shadow'."""

from __future__ import annotations

import collections
import json
import pathlib
import sys
from typing import Any, Dict, List, Set

SRC_DIR = pathlib.Path(__file__).resolve().parent
WORLD_DIR = SRC_DIR.parent
sys.path.insert(0, str(SRC_DIR))

from schema import CREATED_TS, CORE_VARIABLES, build_authored_properties, build_characters, str_const
from spools.spool_01_ainulindale import get_spool_01_encounters
from spools.spool_02_two_lamps import get_spool_02_encounters
from spools.spool_03_cuivienen import get_spool_03_encounters
from spools.spool_04_angband_regency import get_spool_04_encounters
from spools.spool_05_silmarils import get_spool_05_encounters
from spools.spool_06_long_siege import get_spool_06_encounters
from spools.spool_07_bragollach import get_spool_07_encounters
from spools.spool_08_tol_in_gaurhoth import get_spool_08_encounters
from spools.spool_09_nirnaeth_dragons import get_spool_09_encounters
from spools.spool_10_ruin_beleriand import get_spool_10_encounters
from spools.spool_11_eonwe_silence import get_spool_11_encounters
from spools.spool_12_annatar_lindon import get_spool_12_encounters
from spools.spool_13_eregion_rings import get_spool_13_encounters
from spools.spool_14_war_elves import get_spool_14_encounters
from spools.spool_15_nine_and_seven import get_spool_15_encounters
from spools.spool_16_umbar_armada import get_spool_16_encounters
from spools.spool_17_akallabeth import get_spool_17_encounters
from spools.spool_18_last_alliance import get_spool_18_encounters
from spools.spool_19_secrets import get_spool_19_encounters
from spools.spool_20_endings import get_spool_20_encounters


SPOOL_META = [
    ("spool_01_ainulindale",    "General", "Act I · Ainulindalë & The Forge of Aulë", True),
    ("spool_02_two_lamps",      "General", "Act II · The Two Lamps & Almaren Espionage", False),
    ("spool_03_cuivienen",      "General", "Act III · Cuiviénen, Utumno & Chain Angainor", False),
    ("spool_04_angband_regency","General", "Act IV · Three Ages of the Regency of Angband", False),
    ("spool_05_silmarils",      "General", "Act V · The Silmarils, Ungoliant & Return of Morgoth", False),
    ("spool_06_long_siege",     "General", "Act VI · The Long Siege & Hildórien's Awakening", False),
    ("spool_07_bragollach",     "General", "Act VII · Dagor Bragollach & Fall of Tol Sirion", False),
    ("spool_08_tol_in_gaurhoth","General", "Act VIII · Tol-in-Gaurhoth — Finrod, Lúthien & Huan", False),
    ("spool_09_nirnaeth_dragons","General","Act IX · Nirnaeth Arnoediad & Shadow of Glaurung", False),
    ("spool_10_ruin_beleriand", "General", "Act X · Ruin of Doriath, Gondolin & War of Wrath", False),
    ("spool_11_eonwe_silence",  "General", "Act XI · Before Eönwë & The Five Silent Centuries", False),
    ("spool_12_annatar_lindon", "General", "Act XII · Annatar at Lindon & Galadriel's Scrutiny", False),
    ("spool_13_eregion_rings",  "General", "Act XIII · Ost-in-Edhil, Celebrimbor & The Great Rings", False),
    ("spool_14_war_elves",      "General", "Act XIV · Sammath Naur, Sack of Eregion & Gwathló", False),
    ("spool_15_nine_and_seven", "General", "Act XV · The Nine Nazgûl, The Seven & Eastern Kingdoms", False),
    ("spool_16_umbar_armada",   "General", "Act XVI · King of Men, Umbar & Unarmed Surrender", False),
    ("spool_17_akallabeth",     "General", "Act XVII · High Counsellor Zîgur, Nimloth & Akallabêth", False),
    ("spool_18_last_alliance",  "General", "Act XVIII · The Last Alliance, Dagorlad & Orodruin", False),
    ("spool_19_secrets",        "General", "Act XIX · Secret Crucibles — Twelve Unwritten Chords", False),
    ("spool_20_endings",        "Endings", "Act XX · Endings — The Twelve Dooms of Arda", True),
]


def build_spools(spool_map: Dict[str, List[str]]) -> List[Dict[str, Any]]:
    spools: List[Dict[str, Any]] = []
    for idx, (sid, stype, sname, starts_active) in enumerate(SPOOL_META):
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


def calibrate_bipolar_dynamics(encounters: List[Dict[str, Any]]) -> Dict[str, float]:
    """Zero-drift bipolar calibration across the 85-turn 20-spool horizon.
    Centers each (character, keyring) slot's mean base delta toward 0.0 so all 8 core
    variables and Depth-1/2 beliefs remain richly responsive across [-0.85, +0.85]
    without pegging at +/-1.0, while preserving exact relative choice polarity."""
    deltas_by_slot: Dict[str, List[float]] = collections.defaultdict(list)
    for e in encounters:
        if e["id"] == "enc_276" or not (e.get("options") or []):
            continue
        for o in e.get("options") or []:
            for r in o.get("reactions") or []:
                for ae in r.get("after_effects") or []:
                    if ae.get("effect_type") != "Bounded Number Effect":
                        continue
                    st = ae.get("Set") or {}
                    slot = f"{st.get('character', '')}|{'::'.join(st.get('keyring') or [])}"
                    to_ops = (ae.get("to") or {}).get("operands") or []
                    if len(to_ops) >= 2:
                        add_ops = to_ops[1].get("operands") or []
                        if add_ops and add_ops[0].get("pointer_type") == "Bounded Number Constant":
                            deltas_by_slot[slot].append(float(add_ops[0]["value"]))

    # Targeted trajectory centering offsets compensating for winning-reaction feedback
    # over the 110-turn 20-spool horizon so all 8 core variables span [-0.80, +0.80]
    # cleanly around 0.0 without pegging at +/-1.0.
    empirical_offset: Dict[str, float] = {
        "char_sauron|Craft_Sorcery": 0.021,
        "char_sauron|Morgoth_Echo": -0.016,
        "char_sauron|Domination_Mercy": -0.009,
        "char_sauron|FairForm_Terror": 0.008,
        "char_sauron|Order_Chaos": 0.005,
        "char_sauron|Autonomy_Fealty": 0.005,
        "char_sauron|Guile_Candor": -0.004,
        "char_sauron|Ring_Anchor": 0.005,
        "char_aule|Domination_Mercy::char_sauron": -0.012,
        "char_celebrimbor|Craft_Sorcery::char_sauron": 0.010,
        "char_melian|FairForm_Terror::char_sauron": 0.008,
    }

    mean_shift: Dict[str, float] = {}
    for slot, vals in deltas_by_slot.items():
        if not vals:
            continue
        mu = sum(vals) / len(vals)
        shift = mu * 0.96 if mu > 0.008 else (mu * 0.85 if mu < -0.008 else 0.0)
        mean_shift[slot] = shift + empirical_offset.get(slot, 0.0)

    for e in encounters:
        if e["id"] == "enc_276" or not (e.get("options") or []):
            continue
        for o in e.get("options") or []:
            for r in o.get("reactions") or []:
                for ae in r.get("after_effects") or []:
                    if ae.get("effect_type") != "Bounded Number Effect":
                        continue
                    st = ae.get("Set") or {}
                    slot = f"{st.get('character', '')}|{'::'.join(st.get('keyring') or [])}"
                    shift = mean_shift.get(slot, 0.0)
                    to_ops = (ae.get("to") or {}).get("operands") or []
                    if len(to_ops) >= 2:
                        add_ops = to_ops[1].get("operands") or []
                        if add_ops and add_ops[0].get("pointer_type") == "Bounded Number Constant":
                            raw_v = float(add_ops[0]["value"])
                            new_v = max(-0.14, min(0.14, (raw_v - shift) * 0.98))
                            if abs(new_v) < 0.015:
                                new_v = 0.02 if raw_v >= shift else -0.02
                            add_ops[0]["value"] = round(new_v, 4)
    return mean_shift


def verify_topology(
    encounters: List[Dict[str, Any]],
    spools: List[Dict[str, Any]],
    characters: List[Dict[str, Any]],
    authored_properties: List[Dict[str, Any]],
) -> Dict[str, Any]:
    by_id = {e["id"]: e for e in encounters}
    errors: List[str] = []

    # Exact target invariant assertions
    if len(spools) != 20:
        errors.append(f"Expected exactly 20 spools, got {len(spools)}")
    if len(encounters) != 300:
        errors.append(f"Expected exactly 300 encounters, got {len(encounters)}")
    if len(characters) != 20:
        errors.append(f"Expected exactly 20 characters, got {len(characters)}")
    if len(authored_properties) != 8:
        errors.append(f"Expected exactly 8 authored variables, got {len(authored_properties)}")
    endings = [e for e in encounters if not (e.get("options") or [])]
    if len(endings) != 12:
        errors.append(f"Expected exactly 12 terminal endings, got {len(endings)}")
    if len(by_id) != len(encounters):
        errors.append("Duplicate encounter IDs detected")

    # Verify every Bounded Number Pointer uses ONLY our 8 CORE_VARIABLES
    valid_vars = set(CORE_VARIABLES)
    valid_chars = {c["id"] for c in characters}

    def check_ptrs(node: Any, ctx: str) -> None:
        if isinstance(node, dict):
            if node.get("pointer_type") == "Bounded Number Pointer":
                ch = node.get("character")
                kr = node.get("keyring") or []
                if ch not in valid_chars:
                    errors.append(f"Unknown character {ch!r} in {ctx}")
                if not kr or kr[0] not in valid_vars:
                    errors.append(f"Invalid variable keyring {kr!r} in {ctx}")
                for target in kr[1:]:
                    if target not in valid_chars:
                        errors.append(f"Unknown target character {target!r} in keyring {kr!r} ({ctx})")
            for v in node.values():
                check_ptrs(v, ctx)
        elif isinstance(node, list):
            for item in node:
                check_ptrs(item, ctx)

    adj: Dict[str, Set[str]] = collections.defaultdict(set)
    for e in encounters:
        eid = e["id"]
        check_ptrs(e.get("acceptability_script"), eid)
        check_ptrs(e.get("desirability_script"), eid)
        opts = e.get("options") or []
        if opts:
            o0 = opts[0]
            if o0.get("visibility_script") is not True or o0.get("performability_script") is not True:
                errors.append(f"Option 0 on {eid} is gated (softlock violation)")
        for o in opts:
            check_ptrs(o.get("visibility_script"), o["id"])
            check_ptrs(o.get("performability_script"), o["id"])
            for r in o.get("reactions") or []:
                check_ptrs(r.get("desirability_script"), r["id"])
                check_ptrs(r.get("after_effects"), r["id"])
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
        errors.append(f"{len(unreachable)} unreachable encounters from {start}: {unreachable[:15]}")

    # Cycle detection (3-color DFS)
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


def compile_storyworld() -> Dict[str, Any]:
    spool_getters = [
        get_spool_01_encounters,
        get_spool_02_encounters,
        get_spool_03_encounters,
        get_spool_04_encounters,
        get_spool_05_encounters,
        get_spool_06_encounters,
        get_spool_07_encounters,
        get_spool_08_encounters,
        get_spool_09_encounters,
        get_spool_10_encounters,
        get_spool_11_encounters,
        get_spool_12_encounters,
        get_spool_13_encounters,
        get_spool_14_encounters,
        get_spool_15_encounters,
        get_spool_16_encounters,
        get_spool_17_encounters,
        get_spool_18_encounters,
        get_spool_19_encounters,
        get_spool_20_encounters,
    ]
    encounters: List[Dict[str, Any]] = []
    spool_map: Dict[str, List[str]] = collections.defaultdict(list)
    idx = 0
    for fn in spool_getters:
        chunk = fn(start_index=idx)
        for enc in chunk:
            encounters.append(enc)
            for sid in enc.get("connected_spools") or []:
                spool_map[sid].append(enc["id"])
        idx += len(chunk)

    calibrate_bipolar_dynamics(encounters)
    characters = build_characters()
    authored_properties = build_authored_properties()
    spools = build_spools(spool_map)

    topo = verify_topology(encounters, spools, characters, authored_properties)
    if topo["errors"]:
        raise RuntimeError("Topology/invariant verification failed:\n  - " + "\n  - ".join(topo["errors"]))

    return {
        "IFID": "SW-SILMARILLION-MAIRON-SAURON-300-V2",
        "storyworld_title": "Mairon: A Silmarillion of Order and Shadow",
        "title": "Mairon: A Silmarillion of Order and Shadow",
        "storyworld_author": "GPTStoryworld",
        "sweepweave_version": "0.1.9",
        "about_text": str_const(
            "The complete 300-encounter Silmarillion epic played from the eyes of Sauron across 20 spools, "
            "20 cast minds, 8 depth-2 variables (actual traits, first-order pValues, and second-order p2Values), "
            "12 secret crucibles, and 12 endings — from the Music of the Ainur, Almaren, Cuiviénen, the Regency "
            "of Angband, Tol-in-Gaurhoth, Nirnaeth Arnoediad, and the War of Wrath through Annatar's Rings in "
            "Eregion, the Nine and Seven, Akallabêth in Armenelos, and the Last Alliance upon Orodruin."
        ),
        "css_theme": "obsidian_gold",
        "font_size": "16",
        "language": "en",
        "rating": "teen",
        "debug_mode": False,
        "display_mode": 1,
        "creation_time": CREATED_TS,
        "modified_time": CREATED_TS,
        "characters": characters,
        "authored_properties": authored_properties,
        "spools": spools,
        "encounters": encounters,
    }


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
        f"Compiled {out_json.name}: {len(sw['spools'])} spools, {n_encs} encounters ({n_ends} endings), "
        f"{len(sw['characters'])} characters, {len(sw['authored_properties'])} variables, "
        f"{n_opts} options, {n_rxns} reactions, {n_effs} effects ({size_mb:.2f} MB)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
