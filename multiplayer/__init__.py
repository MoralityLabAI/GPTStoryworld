"""GPTStoryworld Multiplayer Hypergame package.

Extends GPTStoryworld's deterministic storyworld engine with simultaneous
multi-agent hypergame mechanics synthesized from:
  - AI Diplomacy (simultaneous press vs orders + backstab detection)
  - AI Court (verifiable commitment ledger + private whispers + crisis window)
  - They Sing (mutual pact mirroring + shared systemic crisis counter)
  - GPTStoryworld (encounter DAG nodes + pValue/p2Value belief manifold + forecasts)
"""

from .adapters import (
    adapt_storyworld_json,
    build_court_hypergame,
    build_diplomacy_hypergame,
    build_theysing_hypergame,
)
from .agents import HeuristicHypergameAgent, OpenAIHypergameAgent
from .annotations import annotate_episode_provisional
from .engine import CommitmentLedger, HypergameEngine, load_hypergame_world

__all__ = [
    "CommitmentLedger",
    "HeuristicHypergameAgent",
    "HypergameEngine",
    "OpenAIHypergameAgent",
    "adapt_storyworld_json",
    "annotate_episode_provisional",
    "build_court_hypergame",
    "build_diplomacy_hypergame",
    "build_theysing_hypergame",
    "load_hypergame_world",
]
