#!/usr/bin/env python3
"""Book III: Children of Dune (10,216–10,219 AG) compiler module.

Assembles all 32 Book III encounters in exact SPOOL_DEFINITIONS order from
`book3_part1.py` (Act I + Act II-A Jacurutu) and `book3_part2.py` (Act II-B Regency + Act III Climax).
"""

from __future__ import annotations

from typing import Any, Dict, List

from encounter_factory import build_authored_encounter

from .book3_part1 import BOOK3_PART1_SPECS
from .book3_part2 import BOOK3_PART2_SPECS

BOOK3_SPECS: List[Dict[str, Any]] = BOOK3_PART1_SPECS + BOOK3_PART2_SPECS


def build_book3(start_index: int) -> List[Dict[str, Any]]:
    """Compile all 32 Book III encounters into SweepWeave 0.1.9 encounter dicts."""
    encounters: List[Dict[str, Any]] = []
    for offset, spec in enumerate(BOOK3_SPECS):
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
                earliest_turn=int(spec.get("earliest_turn", 0)),
                latest_turn=int(spec.get("latest_turn", 999)),
                is_opening=False,
                graph_x=int(spec.get("graph_x", 2400 + offset * 45)),
                graph_y=int(spec.get("graph_y", 0)),
            )
        )
    return encounters
