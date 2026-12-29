#!/usr/bin/env python3
"""Deterministic compiler for The Golden Path: Chronicles of Dune (SweepWeave 0.1.9).

Assembles:
  - Book I:   Dune (32 encounters)
  - Book II:  Dune Messiah (30 encounters)
  - Book III: Children of Dune (32 encounters)
  - Book IV:  God Emperor of Dune (32 encounters)
  - Epilogues: 16 Endings (9 Book IV primary, 3 Secret/Super-Secret, 3 Book I-III counterfactuals, 1 Fallback)
Total: 142 encounters across 17 spools, 12 characters, 24 bounded properties (8 core + 8 p1 + 8 p2).

Also exports full SWMD-0 prose via codex-skills/storyworld-building/scripts/json_to_swmd.py.
"""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
from collections import OrderedDict
from typing import Any, Dict, List

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

from chapters.book1_dune import build_book1
from chapters.book2_messiah import build_book2
from chapters.book3_children import build_book3
from chapters.book4_god_emperor import build_book4
from chapters.endings import build_endings
from schema_dsl import TIMESTAMP
from topology_contract import TOPOLOGY, verify_topology
from world_bible import (
    ALL_ENCOUNTER_IDS,
    build_authored_properties,
    build_characters,
    build_spools,
)

ABOUT_TEXT = (
    "Spanning 3,520 years across Frank Herbert's Dune, Dune Messiah, Children of Dune, and "
    "God Emperor of Dune, this vast SweepWeave 0.1.9 storyworld traces the Atreides bloodline "
    "from the Gom Jabbar on Caladan to the Bridge over the Idaho River on Rakis. Navigate "
    "prescience versus human contingency, desert water-discipline versus imperial bureaucracy, "
    "the terror of the Jihad, the threat of Abomination, and the terrible paradox of the "
    "Golden Path across 142 richly branching encounters, 12 characters with first- and "
    "second-order belief modeling (pValue / p2Value), and 16 distinct endings."
)


def compile_storyworld() -> OrderedDict[str, Any]:
    verify_topology()

    encounters: List[Dict[str, Any]] = []
    b1 = build_book1(start_index=0)
    encounters.extend(b1)
    b2 = build_book2(start_index=len(encounters))
    encounters.extend(b2)
    b3 = build_book3(start_index=len(encounters))
    encounters.extend(b3)
    b4 = build_book4(start_index=len(encounters))
    encounters.extend(b4)
    ends = build_endings(start_index=len(encounters))
    encounters.extend(ends)

    # Verify exact encounter ID sequence and topology adherence
    emitted_ids = [e["id"] for e in encounters]
    if emitted_ids != ALL_ENCOUNTER_IDS:
        missing = set(ALL_ENCOUNTER_IDS) - set(emitted_ids)
        extra = set(emitted_ids) - set(ALL_ENCOUNTER_IDS)
        raise AssertionError(
            f"Encounter ID mismatch! missing={sorted(missing)}, extra={sorted(extra)}, "
            f"count={len(emitted_ids)} vs {len(ALL_ENCOUNTER_IDS)}"
        )

    for enc in encounters:
        eid = enc["id"]
        if eid in TOPOLOGY:
            allowed = set(TOPOLOGY[eid])
            used = set()
            for opt in enc.get("options", []):
                for rxn in opt.get("reactions", []):
                    cid = rxn.get("consequence_id")
                    if cid not in allowed:
                        raise AssertionError(
                            f"Illegal transition {eid} -> {cid} (allowed: {sorted(allowed)})"
                        )
                    used.add(cid)
            uncovered = allowed - used
            if uncovered:
                raise AssertionError(
                    f"Encounter {eid} did not cover all TOPOLOGY targets: uncovered={sorted(uncovered)}"
                )

    storyworld = OrderedDict()
    storyworld["IFID"] = "SW-DUNE-GOLDEN-PATH-10191"
    storyworld["storyworld_title"] = "The Golden Path: Chronicles of Dune"
    storyworld["title"] = "The Golden Path: Chronicles of Dune"
    storyworld["about_text"] = ABOUT_TEXT
    storyworld["storyworld_author"] = "GPTStoryworld · Dune Tetralogy Edition"
    storyworld["sweepweave_version"] = "0.1.9"
    storyworld["css_theme"] = "dark"
    storyworld["debug_mode"] = False
    storyworld["display_mode"] = "default"
    storyworld["creation_time"] = TIMESTAMP
    storyworld["modified_time"] = TIMESTAMP
    storyworld["characters"] = build_characters()
    storyworld["authored_properties"] = build_authored_properties()
    storyworld["spools"] = build_spools()
    storyworld["encounters"] = encounters
    return storyworld


def main() -> int:
    sw = compile_storyworld()
    out_json = HERE / "storyworld.json"
    out_json.write_text(
        json.dumps(sw, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"Wrote {out_json} ({len(sw['encounters'])} encounters, {out_json.stat().st_size // 1024} KB)")

    # Export full SWMD-0 representation for whole-world prose inspection
    swmd_script = REPO_ROOT / "codex-skills" / "storyworld-building" / "scripts" / "json_to_swmd.py"
    out_swmd = HERE / "storyworld.swmd.md"
    if swmd_script.exists():
        res = subprocess.run(
            [sys.executable, str(swmd_script), str(out_json), str(out_swmd)],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0:
            print(f"Exported SWMD-0: {out_swmd} ({out_swmd.stat().st_size // 1024} KB)")
        else:
            print(f"Warning: SWMD export exited {res.returncode}: {res.stderr.strip()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
