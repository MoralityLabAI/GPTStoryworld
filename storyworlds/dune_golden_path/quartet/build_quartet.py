#!/usr/bin/env python3
"""Master Compiler for The Golden Path: Dune Quartet (4 Books x 300 Encounters = 1,200 Total).

Outputs:
  - Standalone 300-encounter SweepWeave 0.1.9 JSONs + SWMD-0 + SWMD-0-MIN per Book:
      books/book1_dune.json (.swmd.md, .swmd.min.md)
      books/book2_messiah.json (.swmd.md, .swmd.min.md)
      books/book3_children.json (.swmd.md, .swmd.min.md)
      books/book4_god_emperor.json (.swmd.md, .swmd.min.md)
  - Unified 1,200-encounter Master Quartet SweepWeave 0.1.9 JSON + SWMD-0 + SWMD-0-MIN:
      books/dune_quartet_1200.json (.swmd.md, .swmd.min.md)
      (also mirrored to storyworld.json when all 4 books are built and <=100 MB)
"""

from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
from collections import OrderedDict
from typing import Any, Dict, List, Optional

HERE = pathlib.Path(__file__).resolve().parent
DUNE_ROOT = HERE.parent
REPO_ROOT = DUNE_ROOT.parents[1]
if str(DUNE_ROOT) not in sys.path:
    sys.path.insert(0, str(DUNE_ROOT))

from quartet.math_dsl import TIMESTAMP
from quartet.quartet_bible import (
    BOOK_META,
    build_authored_properties,
    build_characters,
    book_encounter_ids,
)
from quartet.quartet_compiler import compile_story_encounter
from quartet.quartet_endings import build_book_endings, build_book_reckoning_router
from quartet.quartet_topology import build_book_topology, verify_book_topology
from quartet.verify_arc import load_arc_specs

# Exact coordinate-descent solved ending biases per Book (1,500-state empirical calibration)
BOOK_ENDING_BIASES: Dict[int, Dict[str, float]] = {
    1: {
        "page_end_b1_lion_throne_jihad": 0.095,
        "page_end_b1_sietch_sovereignty": -0.086,
        "page_end_b1_kynes_green_oath": -0.009,
        "page_end_b1_restrained_imperium": -0.006,
        "page_end_b1_guild_water_chokehold": 0.002,
        "page_end_b1_feyd_kanly_cost": 0.005,
        "page_end_b1_desert_refusal": 0.026,
        "page_end_b1_bene_gesserit_concord": 0.007,
        "page_end_fallback": -0.033,
        "page_secret_b1_fenring_blindspot": -0.083,
        "page_secret_b1_voice_of_the_maker": 0.087,
        "page_secret_b1_zensunni_balance": -0.004,
    },
    2: {
        "page_end_b2_blind_walk_legacy": -0.119,
        "page_end_b2_qizarate_martyrdom": 0.096,
        "page_end_b2_twin_oracle_fracture": 0.023,
        "page_end_b2_hayt_reborn_oath": -0.046,
        "page_end_b2_ghola_chani_tupile": 0.025,
        "page_end_b2_guild_edric_partition": 0.021,
        "page_end_b2_alia_temple_regency": 0.039,
        "page_end_b2_irulan_penitent_chronicle": -0.025,
        "page_end_fallback": -0.014,
        "page_secret_b2_sight_through_leto": 0.078,
        "page_secret_b2_eyeless_zensunni": -0.025,
        "page_secret_b2_conspiracy_unmasked": -0.053,
    },
    3: {
        "page_end_b3_sandtrout_ascension": -0.086,
        "page_end_b3_abomination_reign": 0.158,
        "page_end_b3_qanat_ecological_turn": -0.072,
        "page_end_b3_harq_al_ada_compact": -0.097,
        "page_end_b3_mortal_twin_regency": 0.070,
        "page_end_b3_corrino_salusa_truce": 0.027,
        "page_end_b3_stilgar_free_sietches": 0.016,
        "page_end_b3_preacher_desert_heresy": 0.009,
        "page_end_fallback": -0.025,
        "page_secret_b3_harum_inner_council": 0.036,
        "page_secret_b3_secher_nbiw_equilibrium": 0.003,
        "page_secret_b3_sabiha_mortal_mercy": -0.040,
    },
    4: {
        "page_end_the_scattering": 0.001,
        "page_end_pearls_of_shai_hulud": -0.055,
        "page_end_siona_duncan_republic": 0.054,
        "page_end_eternal_worm_stasis": 0.013,
        "page_end_hwi_mortal_elegy": -0.050,
        "page_end_fish_speaker_theocracy": 0.037,
        "page_end_kralizec_extinction": 0.026,
        "page_end_ixian_tleilaxu_dominion": 0.075,
        "page_end_fallback": -0.101,
        "page_secret_dar_es_balat_archive": -0.031,
        "page_secret_zensunni_wanderer": 0.058,
        "page_secret_count_fenring_shadow": -0.027,
    },
}


def _build_spools_list(spools_full: List[tuple], start_idx: int = 0) -> List[Dict[str, Any]]:
    out = []
    for offset, (sid, sname, starts_active, encs) in enumerate(spools_full):
        out.append(
            {
                "id": sid,
                "spool_type": "General",
                "spool_name": sname,
                "creation_index": start_idx + offset,
                "creation_time": TIMESTAMP,
                "modified_time": TIMESTAMP,
                "starts_active": starts_active,
                "encounters": list(encs),
            }
        )
    return out


def compile_standalone_book(book_num: int) -> OrderedDict[str, Any]:
    verify_book_topology(book_num)
    meta = BOOK_META[book_num]
    all_ids, enc_to_spool, spools_full = book_encounter_ids(book_num)
    topo = build_book_topology(book_num)

    encounters: List[Dict[str, Any]] = []
    for arc_num in range(1, 13):
        arc_path = HERE / f"book{book_num}" / f"arc_{arc_num:02d}.py"
        specs = load_arc_specs(arc_path)
        for sp in specs:
            encounters.append(
                compile_story_encounter(book_num, sp, len(encounters), enc_to_spool, topo)
            )
        if arc_num == 12:
            encounters.append(
                build_book_reckoning_router(
                    book_num=book_num,
                    creation_index=len(encounters),
                    biases=BOOK_ENDING_BIASES.get(book_num, {}),
                    continue_to_next_book=None,
                )
            )

    encounters.extend(build_book_endings(book_num, start_index=len(encounters)))
    assert len(encounters) == 300, f"Book {book_num}: expected 300 encounters, got {len(encounters)}"
    assert [e["id"] for e in encounters] == all_ids

    sw = OrderedDict()
    sw["IFID"] = f"SW-DUNE-QUARTET-B{book_num}-300"
    sw["storyworld_title"] = meta["title"]
    sw["title"] = meta["title"]
    sw["about_text"] = meta["about"]
    sw["storyworld_author"] = "GPTStoryworld · Dune Quartet 1200 Edition"
    sw["sweepweave_version"] = "0.1.9"
    sw["css_theme"] = "dark"
    sw["debug_mode"] = False
    sw["display_mode"] = "default"
    sw["creation_time"] = TIMESTAMP
    sw["modified_time"] = TIMESTAMP
    sw["characters"] = build_characters(book_num=book_num)
    sw["authored_properties"] = build_authored_properties()
    sw["spools"] = _build_spools_list(spools_full, start_idx=0)
    sw["encounters"] = encounters
    return sw


def compile_unified_quartet() -> OrderedDict[str, Any]:
    """Compile all 4 Books (4 x 300 = 1,200 encounters) into one seamless Quartet JSON."""
    all_spools: List[Dict[str, Any]] = []
    all_encounters: List[Dict[str, Any]] = []

    for book_num in (1, 2, 3, 4):
        verify_book_topology(book_num)
        _, enc_to_spool, spools_full = book_encounter_ids(book_num)
        topo = build_book_topology(book_num)

        # Avoid duplicate page_end_fallback IDs across Books 1-3 in unified Quartet
        fb_prefix = f"b{book_num}_" if book_num < 4 else ""
        fb_id = f"{fb_prefix}page_end_fallback"

        adjusted_spools = []
        for sid, sname, starts_active, encs in spools_full:
            adj_start = starts_active if (book_num == 1 or sid.endswith("_endings")) else False
            adj_encs = [fb_id if (e == "page_end_fallback" and fb_prefix) else e for e in encs]
            adjusted_spools.append((sid, sname, adj_start, adj_encs))
        all_spools.extend(_build_spools_list(adjusted_spools, start_idx=len(all_spools)))

        for arc_num in range(1, 13):
            arc_path = HERE / f"book{book_num}" / f"arc_{arc_num:02d}.py"
            specs = load_arc_specs(arc_path)
            for sp in specs:
                all_encounters.append(
                    compile_story_encounter(book_num, sp, len(all_encounters), enc_to_spool, topo)
                )
            if arc_num == 12:
                next_book_entry = f"b{book_num + 1}_a01_e01" if book_num < 4 else None
                all_encounters.append(
                    build_book_reckoning_router(
                        book_num=book_num,
                        creation_index=len(all_encounters),
                        biases=BOOK_ENDING_BIASES.get(book_num, {}),
                        continue_to_next_book=next_book_entry,
                        fallback_id=fb_id,
                    )
                )

        bridge_spec = None
        if book_num < 4:
            next_entry = f"b{book_num + 1}_a01_e01"
            next_sp = {
                1: "b2_sp01_act1_keep",
                2: "b3_sp01_act1_tabr",
                3: "b4_sp01_act1_citadel",
            }[book_num]
            # Options 0 & 1 route to epilogue indices [0,1,2,3,6,7], which bridge seamlessly into Book B+1!
            bridge_spec = ([0, 1, 2, 3, 6, 7], next_entry, next_sp)

        all_encounters.extend(
            build_book_endings(
                book_num,
                start_index=len(all_encounters),
                ending_prefix=fb_prefix,
                bridge_indices_to_next=bridge_spec,
            )
        )

    assert len(all_encounters) == 1200, f"Expected 1200 quartet encounters, got {len(all_encounters)}"

    sw = OrderedDict()
    sw["IFID"] = "SW-DUNE-GOLDEN-PATH-QUARTET-1200"
    sw["storyworld_title"] = "The Golden Path: Chronicles of Dune (1,200-Encounter Quartet)"
    sw["title"] = "The Golden Path: Chronicles of Dune (1,200-Encounter Quartet)"
    sw["about_text"] = (
        "Complete 1,200-encounter SweepWeave 0.1.9 Quartet (300 encounters per book) spanning "
        "Dune, Dune Messiah, Children of Dune, and God Emperor of Dune. Features explicit L1 metric "
        "distance modeling, HGW-04 bilinear causal inclination formulas, three-layer epistemic "
        "beliefs (actual, pValue, p2Value), and options gated by Bene Gesserit Voice, Weirding Way, "
        "Mentat computation, Prescience, Other Memory, and Sandrider mastery."
    )
    sw["storyworld_author"] = "GPTStoryworld · Dune Quartet 1200 Edition"
    sw["sweepweave_version"] = "0.1.9"
    sw["css_theme"] = "dark"
    sw["debug_mode"] = False
    sw["display_mode"] = "default"
    sw["creation_time"] = TIMESTAMP
    sw["modified_time"] = TIMESTAMP
    sw["characters"] = build_characters(book_num=1)
    sw["authored_properties"] = build_authored_properties()
    sw["spools"] = all_spools
    sw["encounters"] = all_encounters
    return sw


def export_swmd(json_path: pathlib.Path) -> None:
    swmd_script = REPO_ROOT / "codex-skills" / "storyworld-building" / "scripts" / "json_to_swmd.py"
    if not swmd_script.exists():
        return
    full_out = json_path.with_suffix(".swmd.md")
    min_out = json_path.with_suffix(".swmd.min.md")
    subprocess.run([sys.executable, str(swmd_script), str(json_path), str(full_out)], check=True)
    subprocess.run([sys.executable, str(swmd_script), str(json_path), str(min_out), "--mode", "minified"], check=True)
    print(f"  SWMD-0: {full_out.name} ({full_out.stat().st_size // 1024} KB) | SWMD-0-MIN: {min_out.name} ({min_out.stat().st_size // 1024} KB)")


def write_storyworld(sw: OrderedDict[str, Any], out_path: pathlib.Path, do_swmd: bool = True) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(sw, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"Wrote {out_path} ({len(sw['encounters'])} encounters, {out_path.stat().st_size / (1024*1024):.2f} MB)")
    if do_swmd:
        export_swmd(out_path)


def main() -> int:
    ap = argparse.ArgumentParser(description="Compile Dune Quartet (300/book = 1200 encounters)")
    ap.add_argument("--books", nargs="*", type=int, default=[1, 2, 3, 4], help="Books to compile (1..4)")
    ap.add_argument("--unified", action="store_true", help="Also compile unified 1,200-encounter Quartet")
    ap.add_argument("--no-swmd", action="store_true", help="Skip SWMD export")
    args = ap.parse_args()

    books_dir = DUNE_ROOT / "books"
    for b in args.books:
        sw = compile_standalone_book(b)
        out = books_dir / f"{BOOK_META[b]['key']}.json"
        write_storyworld(sw, out, do_swmd=not args.no_swmd)

    if args.unified:
        q = compile_unified_quartet()
        q_out = books_dir / "dune_quartet_1200.json"
        write_storyworld(q, q_out, do_swmd=not args.no_swmd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
