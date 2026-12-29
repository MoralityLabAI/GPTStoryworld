#!/usr/bin/env python3
"""Book I: Dune (10,191–10,193 AG) encounter builder for The Golden Path: Chronicles of Dune.

Exports `build_book1(start_index: int) -> list[dict]` compiling all 32 Book I encounters
across spools:
  - spool_b1_act1 (6)
  - spool_b1_act2_desert (9)
  - spool_b1_act2_intrigue (9)
  - spool_b1_act3_climax (8)
"""

from __future__ import annotations

from typing import Any, Dict, List

from encounter_factory import build_authored_encounter

from .book1_part1 import BOOK1_PART1_SPECS
from .book1_part2 import BOOK1_PART2_SPECS

BOOK1_ALL_SPECS: List[Dict[str, Any]] = BOOK1_PART1_SPECS + BOOK1_PART2_SPECS


def build_book1(start_index: int = 0) -> List[Dict[str, Any]]:
    """Compile all 32 bespoke Book I encounters into SweepWeave 0.1.9 dicts."""
    encounters: List[Dict[str, Any]] = []
    for offset, spec in enumerate(BOOK1_ALL_SPECS):
        encounters.append(
            build_authored_encounter(
                enc_id=spec["id"],
                title=spec["title"],
                prose=spec["prose"],
                creation_index=start_index + offset,
                primary_axis=spec["primary_axis"],
                secondary_axis=spec["secondary_axis"],
                focal_npc=spec["focal_npc"],
                ally_npc=spec["ally_npc"],
                options_spec=spec["options"],
                earliest_turn=spec.get("earliest_turn", 0),
                latest_turn=spec.get("latest_turn", 999),
                is_opening=bool(spec.get("is_opening", False)),
                graph_x=int(spec.get("graph_x", offset * 120)),
                graph_y=int(spec.get("graph_y", 0)),
            )
        )
    return encounters
