#!/usr/bin/env python3
"""Book II: Dune Messiah (10,205–10,207 AG) — 30 Encounters.

Compiles all four Book II spools in exact SPOOL_DEFINITIONS order:
  - spool_b2_act1 (7 encounters)
  - spool_b2_act2_conspiracy (8 encounters)
  - spool_b2_act2_vision (8 encounters)
  - spool_b2_act3_climax (7 encounters)
"""

from __future__ import annotations

from typing import Any, Dict, List

from encounter_factory import build_authored_encounter

try:
    from .book2_part1 import BOOK2_PART1_SPECS
    from .book2_part2 import BOOK2_PART2_SPECS
except ImportError:
    from book2_part1 import BOOK2_PART1_SPECS
    from book2_part2 import BOOK2_PART2_SPECS


def build_book2(start_index: int) -> List[Dict[str, Any]]:
    """Compile all 30 Book II encounters starting at `start_index`."""
    all_specs = BOOK2_PART1_SPECS + BOOK2_PART2_SPECS
    encounters: List[Dict[str, Any]] = []
    for offset, spec in enumerate(all_specs):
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
                is_opening=False,
                graph_x=spec.get("graph_x", 1200 + offset * 40),
                graph_y=spec.get("graph_y", 0),
            )
        )
    return encounters
