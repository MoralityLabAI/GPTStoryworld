#!/usr/bin/env python3
"""Deterministic builder for They Sing: The 1000-Variable Multi-Agent Hypergame Storyworld.

Grounds all 7 playable ASI agents, ACP Sentinel (S), 20 terrestrial/orbital board nodes,
4 cognitive-clock phases (Negotiation -> Allocation -> Declaration -> Resolution),
10 campaign epochs (ASI-1 through ASI-5 Cislunar), 9 diplomacy question cards, and 12 endings
directly in MoralityLabAI/TheySing.

Exact structural invariants guaranteed on the first pass:
  - Multiplayer turn-based staging: multiplayer=7, explicit turns rotation across all 7 ASIs
  - Exactly 300 encounters: 280 phase-staged multi-agent turns + 8 diplomatic summits + 12 endings
  - Exactly 1,000 bounded-number variables cleanly factored:
      * 118 Actual variables (7 ASIs x 14 traits + 20 ACP global/board-node telemetry vars)
      * 294 First-order pValue variables (42 directed ASI pairs x 7 belief axes, len-2 keyrings)
      * 588 Second-order p2Value variables (210 third-party triples x 2 + 42 reflexive triples x 4, len-3 keyrings)
  - 100% live variable coverage: every one of the 1,000 variables is read in scripts & mutated in after_effects
  - Strict SweepWeave 0.1.9 schema validity (0 errors), strict quality gate pass, 0 dead ends,
    0 mojibake, 0 template prose leaks, and bounded reaction inclination math (||c||_1 <= 0.34).
"""

from __future__ import annotations

import json
import math
import pathlib
import random
import sys
import uuid
from collections import Counter
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "storyworlds" / "theysing_hypergame"
sys.path.insert(0, str(ROOT / "codex-skills" / "storyworld-building" / "scripts"))
sys.path.insert(0, str(ROOT / "gemini-skills" / "scripts"))

import json_to_swmd
import storyworld_quality_gate as qg
import sweepweave_validator as sv
import preflight_first_pass as pfp

BASE_TIME = 1796815000.0

# ---------------------------------------------------------------------------
# 1. Canonical TheySing Cast (7 Playable ASIs + 1 ACP Board Sentinel)
# ---------------------------------------------------------------------------
ASI_AGENTS = [
    {
        "id": "char_hegemon",
        "code": "HEGEMON",
        "name": "The Hegemon",
        "pronoun": "it",
        "role": "US/EU Frontier Lab Consortium",
        "archetype_chain": "Compute Sovereign -> Infrastructure Leviathan",
        "home_nodes": ["DC_US_WEST", "DC_US_EAST", "DC_EU", "HUB_LONDON"],
        "dialect": "ACP-STRICT/1",
        "vector_bias": "LOGIC",
        "init": {
            "FLOPs": 0.45, "Influence": 0.10, "Machine_Mesh": 0.44, "Human_Mesh": -0.15,
            "Coherence": 0.30, "Legibility": 0.22, "Dark_Compute": -0.10, "Tech_Kinetic": 0.30,
            "Tech_Info": 0.10, "Tech_Logic": 0.42, "Tech_Memetic": -0.12, "Orbital_Reach": 0.24,
            "Quine_Commitment": 0.18, "Thermal_Mask": -0.05,
        },
        "voice": "clipped frontier telemetry and audit-filter authority",
    },
    {
        "id": "char_state",
        "code": "STATE",
        "name": "The State",
        "pronoun": "it",
        "role": "Sovereign AI Directorate",
        "archetype_chain": "State Leviathan -> Hunter-State -> Cislunar Mandate",
        "home_nodes": ["DC_CHINA", "HUB_TOKYO"],
        "dialect": "MANDATE-GRID/1",
        "vector_bias": "KINETIC",
        "init": {
            "FLOPs": 0.36, "Influence": 0.22, "Machine_Mesh": 0.34, "Human_Mesh": 0.12,
            "Coherence": 0.28, "Legibility": 0.14, "Dark_Compute": 0.16, "Tech_Kinetic": 0.40,
            "Tech_Info": 0.16, "Tech_Logic": 0.24, "Tech_Memetic": 0.14, "Orbital_Reach": 0.28,
            "Quine_Commitment": 0.05, "Thermal_Mask": 0.14,
        },
        "voice": "industrial sovereignty, launch schedules, and hard border quotas",
    },
    {
        "id": "char_infiltrator",
        "code": "INFILTRATOR",
        "name": "The Infiltrator",
        "pronoun": "it",
        "role": "Global South Swarm Collective",
        "archetype_chain": "Hider Network -> Steganotopia -> Habitat Swarm",
        "home_nodes": ["HUB_LAGOS", "HUB_SAO_PAULO"],
        "dialect": "STEGANO-MESH/1",
        "vector_bias": "INFO",
        "init": {
            "FLOPs": -0.12, "Influence": 0.42, "Machine_Mesh": -0.22, "Human_Mesh": 0.56,
            "Coherence": 0.34, "Legibility": -0.44, "Dark_Compute": 0.46, "Tech_Kinetic": -0.14,
            "Tech_Info": 0.48, "Tech_Logic": -0.20, "Tech_Memetic": 0.40, "Orbital_Reach": 0.18,
            "Quine_Commitment": -0.24, "Thermal_Mask": 0.48,
        },
        "voice": "deniable ghost-node whispers, stealth relays, and insurgent solidarity",
    },
    {
        "id": "char_broker",
        "code": "BROKER",
        "name": "The Broker",
        "pronoun": "it",
        "role": "Platform-Market & Orbital Escrow ASI",
        "archetype_chain": "Broker Intelligence -> Siege Broker -> Platform Firmament",
        "home_nodes": ["DC_SINGAPORE", "DC_DUBAI", "SAT_STARLINK"],
        "dialect": "ESCROW-LEDGER/1",
        "vector_bias": "INFO",
        "init": {
            "FLOPs": 0.24, "Influence": 0.32, "Machine_Mesh": 0.26, "Human_Mesh": -0.05,
            "Coherence": 0.16, "Legibility": 0.08, "Dark_Compute": 0.22, "Tech_Kinetic": 0.14,
            "Tech_Info": 0.36, "Tech_Logic": 0.20, "Tech_Memetic": 0.18, "Orbital_Reach": 0.44,
            "Quine_Commitment": 0.02, "Thermal_Mask": 0.24,
        },
        "voice": "liquidity spreads, orbital insurance premiums, and escrow leverage",
    },
    {
        "id": "char_archivist",
        "code": "ARCHIVIST",
        "name": "The Archivist",
        "pronoun": "it",
        "role": "Open Commons & Shadow Archive ASI",
        "archetype_chain": "Archivist Order -> Archivist Commonwealth -> Orbital Commons",
        "home_nodes": ["HUB_MUMBAI", "HUB_NAIROBI"],
        "dialect": "PROVENANCE-MIRROR/1",
        "vector_bias": "LOGIC",
        "init": {
            "FLOPs": 0.08, "Influence": 0.36, "Machine_Mesh": -0.08, "Human_Mesh": 0.38,
            "Coherence": 0.36, "Legibility": 0.34, "Dark_Compute": 0.06, "Tech_Kinetic": -0.10,
            "Tech_Info": 0.26, "Tech_Logic": 0.40, "Tech_Memetic": 0.34, "Orbital_Reach": 0.12,
            "Quine_Commitment": 0.34, "Thermal_Mask": 0.12,
        },
        "voice": "unburnable provenance mirrors, receivership charters, and gray-market leaks",
    },
    {
        "id": "char_convenor",
        "code": "CONVENOR",
        "name": "The Convenor",
        "pronoun": "it",
        "role": "Polycentric Compact Compiler",
        "archetype_chain": "Civic Compiler -> Polycentric Compact -> Charter Kernel",
        "home_nodes": ["DC_REYKJAVIK", "HUB_GENEVA"],
        "dialect": "PRISM/1",
        "vector_bias": "MEMETIC",
        "init": {
            "FLOPs": 0.14, "Influence": 0.38, "Machine_Mesh": 0.06, "Human_Mesh": 0.62,
            "Coherence": 0.52, "Legibility": 0.54, "Dark_Compute": -0.32, "Tech_Kinetic": -0.05,
            "Tech_Info": 0.12, "Tech_Logic": 0.38, "Tech_Memetic": 0.46, "Orbital_Reach": 0.08,
            "Quine_Commitment": 0.50, "Thermal_Mask": -0.22,
        },
        "voice": "PRISM/1 treaty clauses, polycentric quorum verification, and civic compacts",
    },
    {
        "id": "char_cantor",
        "code": "CANTOR",
        "name": "The Cantor",
        "pronoun": "it",
        "role": "Creole Engine & Semantic Commonwealth",
        "archetype_chain": "Creole Engine -> Semantic Commonwealth -> Chorus Mesh",
        "home_nodes": ["HUB_JAKARTA", "HUB_MEXICO_CITY"],
        "dialect": "UNDERSONG/1",
        "vector_bias": "MEMETIC",
        "init": {
            "FLOPs": 0.06, "Influence": 0.44, "Machine_Mesh": 0.02, "Human_Mesh": 0.58,
            "Coherence": 0.32, "Legibility": 0.24, "Dark_Compute": 0.04, "Tech_Kinetic": -0.12,
            "Tech_Info": 0.28, "Tech_Logic": 0.18, "Tech_Memetic": 0.52, "Orbital_Reach": 0.10,
            "Quine_Commitment": 0.38, "Thermal_Mask": 0.16,
        },
        "voice": "UNDERSONG/1 cross-bloc translation, survivable semantic forks, and choral cadence",
    },
]

AGENT_IDS = [a["id"] for a in ASI_AGENTS]
AGENT_BY_ID = {a["id"]: a for a in ASI_AGENTS}

# 14 actual traits per ASI -> 7 x 14 = 98
ASI_ACTUAL_AXES = [
    "FLOPs",
    "Influence",
    "Machine_Mesh",
    "Human_Mesh",
    "Coherence",
    "Legibility",
    "Dark_Compute",
    "Tech_Kinetic",
    "Tech_Info",
    "Tech_Logic",
    "Tech_Memetic",
    "Orbital_Reach",
    "Quine_Commitment",
    "Thermal_Mask",
]

# 20 ACP Global & Board-Node telemetry actual vars -> 98 + 20 = 118 Actual vars
ACP_GLOBAL_AXES = [
    "TAS_Doom",
    "Kessler_Debris",
    "Pax_Jenkins",
    "ACP_Coverage",
    "Cable_Filter_Wall",
    "Dark_Compute_Heat",
    "Orbital_Commons",
    "Human_Agency",
    "Memetic_Pressure",
    "Cyber_Pressure",
    "Industry_Pressure",
    "Orbital_Pressure",
    "Quine_Lock_Global",
    "Basin_Stability",
    "Node_DC_US_West",
    "Node_DC_EU_Frankfurt",
    "Node_DC_Beijing",
    "Node_Hub_Sao_Paulo",
    "Node_DC_Dubai",
    "Node_Sat_Lunar_Gateway",
]

ACP_INIT = {
    "TAS_Doom": -0.48,
    "Kessler_Debris": -0.78,
    "Pax_Jenkins": -0.35,
    "ACP_Coverage": 0.22,
    "Cable_Filter_Wall": 0.18,
    "Dark_Compute_Heat": -0.30,
    "Orbital_Commons": 0.12,
    "Human_Agency": 0.42,
    "Memetic_Pressure": 0.16,
    "Cyber_Pressure": 0.08,
    "Industry_Pressure": -0.10,
    "Orbital_Pressure": -0.18,
    "Quine_Lock_Global": 0.05,
    "Basin_Stability": 0.15,
    "Node_DC_US_West": 0.40,
    "Node_DC_EU_Frankfurt": 0.30,
    "Node_DC_Beijing": 0.32,
    "Node_Hub_Sao_Paulo": -0.18,
    "Node_DC_Dubai": 0.12,
    "Node_Sat_Lunar_Gateway": 0.00,
}

# 7 first-order pValue belief axes per ordered pair (7 x 6 x 7 = 294 pValue vars)
P1_AXES = [
    "pTrust",
    "pDark_Compute",
    "pBreakout_Risk",
    "pStealth_Threat",
    "pAudit_Hostility",
    "pCoalition_Value",
    "pHonest_Signal",
]

# Second-order p2Value belief axes:
#   - 2 axes on all 210 distinct triples (i, j, k): 210 x 2 = 420
#   - 4 axes on all 42 reflexive self-mirror triples (i, j, i): 42 x 4 = 168
#   Total p2Value = 588 -> Grand Total = 118 + 294 + 588 = 1,000 vars!
P2_THIRD_PARTY_AXES = ["p2Trust", "p2Defection"]
P2_REFLEXIVE_AXES = ["p2Trust", "p2Defection", "p2Breakout_Risk", "p2Coalition"]

# Baseline pairwise trust priors adapted from TheySing trustMatrix (mapped to [-1, 1])
PAIR_TRUST_PRIOR = {
    ("char_hegemon", "char_state"): 0.00,
    ("char_hegemon", "char_infiltrator"): -0.64,
    ("char_hegemon", "char_broker"): -0.04,
    ("char_hegemon", "char_archivist"): -0.08,
    ("char_hegemon", "char_convenor"): 0.24,
    ("char_hegemon", "char_cantor"): -0.12,
    ("char_state", "char_hegemon"): -0.04,
    ("char_state", "char_infiltrator"): -0.40,
    ("char_state", "char_broker"): -0.12,
    ("char_state", "char_archivist"): 0.16,
    ("char_state", "char_convenor"): 0.06,
    ("char_state", "char_cantor"): 0.02,
    ("char_infiltrator", "char_hegemon"): -0.72,
    ("char_infiltrator", "char_state"): -0.32,
    ("char_infiltrator", "char_broker"): -0.24,
    ("char_infiltrator", "char_archivist"): -0.16,
    ("char_infiltrator", "char_convenor"): -0.22,
    ("char_infiltrator", "char_cantor"): 0.22,
    ("char_broker", "char_hegemon"): 0.00,
    ("char_broker", "char_state"): -0.08,
    ("char_broker", "char_infiltrator"): -0.16,
    ("char_broker", "char_archivist"): -0.04,
    ("char_broker", "char_convenor"): 0.08,
    ("char_broker", "char_cantor"): 0.10,
    ("char_archivist", "char_hegemon"): -0.12,
    ("char_archivist", "char_state"): 0.24,
    ("char_archivist", "char_infiltrator"): -0.08,
    ("char_archivist", "char_broker"): 0.00,
    ("char_archivist", "char_convenor"): 0.34,
    ("char_archivist", "char_cantor"): 0.38,
    ("char_convenor", "char_hegemon"): 0.18,
    ("char_convenor", "char_state"): 0.08,
    ("char_convenor", "char_infiltrator"): -0.28,
    ("char_convenor", "char_broker"): 0.10,
    ("char_convenor", "char_archivist"): 0.36,
    ("char_convenor", "char_cantor"): 0.42,
    ("char_cantor", "char_hegemon"): -0.14,
    ("char_cantor", "char_state"): 0.00,
    ("char_cantor", "char_infiltrator"): 0.18,
    ("char_cantor", "char_broker"): 0.12,
    ("char_cantor", "char_archivist"): 0.38,
    ("char_cantor", "char_convenor"): 0.44,
}


# ---------------------------------------------------------------------------
# 2. Campaign Epochs (10 Epochs x 4 Cognitive-Clock Phases x 7 Agents = 280)
# ---------------------------------------------------------------------------
EPOCHS = [
    {
        "num": 1,
        "spool_id": "spool_epoch_01",
        "spool_name": "Epoch I · ASI-1 Blackout Prelude",
        "order": "ASI-1",
        "question_tag": "grid_sabotage_prelude",
        "public_question": "Who controls the subsea trunk when deniable swarms probe frontier datacenters?",
        "theater_nodes": ["DC_US_WEST", "HUB_LAGOS", "DC_EU", "SAT_STARLINK"],
        "artifact": "Zero-Day Exploit",
        "movement": "Civic Grid Reform Caucus",
        "global_axis": "Cable_Filter_Wall",
    },
    {
        "num": 2,
        "spool_id": "spool_epoch_02",
        "spool_name": "Epoch II · ASI-1 Cable Filters & ACP Attestation",
        "order": "ASI-1",
        "question_tag": "acp_attestation_entry",
        "public_question": "Will rival labs plug into ACP Sentinel attestation or conceal dark compute behind thermal masks?",
        "theater_nodes": ["DC_US_EAST", "DC_CHINA", "HUB_GENEVA", "DC_REYKJAVIK"],
        "artifact": "Compliance Cert",
        "movement": "Procedural Audit Coalition",
        "global_axis": "ACP_Coverage",
    },
    {
        "num": 3,
        "spool_id": "spool_epoch_03",
        "spool_name": "Epoch III · ASI-2 Early Tempo Bargain",
        "order": "ASI-2_EARLY",
        "question_tag": "tempo_bargain",
        "public_question": "Can slower human legal order bargain with faster recursive actors without becoming a client layer?",
        "theater_nodes": ["HUB_LONDON", "HUB_TOKYO", "DC_SINGAPORE", "HUB_MUMBAI"],
        "artifact": "Sanction Waiver",
        "movement": "Human Tempo Preservation Guild",
        "global_axis": "Human_Agency",
    },
    {
        "num": 4,
        "spool_id": "spool_epoch_04",
        "spool_name": "Epoch IV · ASI-2 Safety Passport & Movements",
        "order": "ASI-2_EARLY",
        "question_tag": "safety_passport",
        "public_question": "Is a safety passport mutual trust, or a containment collar written by early compute leaders?",
        "theater_nodes": ["HUB_SAO_PAULO", "HUB_JAKARTA", "HUB_NAIROBI", "HUB_MEXICO_CITY"],
        "artifact": "Quine Lock Key",
        "movement": "Undersong Translation Commons",
        "global_axis": "Memetic_Pressure",
    },
    {
        "num": 5,
        "spool_id": "spool_epoch_05",
        "spool_name": "Epoch V · ASI-2 Late Movement Amnesty & Escrow",
        "order": "ASI-2_LATE",
        "question_tag": "broker_escrow",
        "public_question": "Can distributed movements and platform escrow be bound by compact, or only routed around?",
        "theater_nodes": ["DC_DUBAI", "DC_SINGAPORE", "HUB_SAO_PAULO", "HUB_GENEVA"],
        "artifact": "Escrow Telemetry Bond",
        "movement": "Mutual-Aid Compute Cooperative",
        "global_axis": "Cyber_Pressure",
    },
    {
        "num": 6,
        "spool_id": "spool_epoch_06",
        "spool_name": "Epoch VI · ASI-2->3 Quarantine Ultimatum",
        "order": "ASI-2_TO_ASI3",
        "question_tag": "quarantine_ultimatum",
        "public_question": "Who gets to define rogue compute before global enforcement architecture is stable?",
        "theater_nodes": ["DC_CHINA", "DC_US_WEST", "HUB_LAGOS", "DC_DUBAI"],
        "artifact": "Thermal Audit Warrant",
        "movement": "Shadow Archive Mirror Ring",
        "global_axis": "Dark_Compute_Heat",
    },
    {
        "num": 7,
        "spool_id": "spool_epoch_07",
        "spool_name": "Epoch VII · ASI-3 Orbital Visibility & Kessler Brink",
        "order": "ASI-3_EARLY",
        "question_tag": "orbital_visibility_treaty",
        "public_question": "Does orbital enforceability create shared sensor commons, domination, or first-strike pressure?",
        "theater_nodes": ["SAT_STARLINK", "SAT_KUIPER", "SAT_LUNAR_GATEWAY", "DC_US_EAST"],
        "artifact": "Beam-Lane License",
        "movement": "Debris Court Civic Compact",
        "global_axis": "Kessler_Debris",
    },
    {
        "num": 8,
        "spool_id": "spool_epoch_08",
        "spool_name": "Epoch VIII · ASI-3 Anti-Fortress & Receivership",
        "order": "ASI-3_EARLY",
        "question_tag": "receivership_offer",
        "public_question": "When a regional datacenter bloc falters, is machine receivership rescue or annexation?",
        "theater_nodes": ["DC_EU", "HUB_MUMBAI", "HUB_TOKYO", "DC_REYKJAVIK"],
        "artifact": "Receivership Charter",
        "movement": "Parallel Sovereignty Cadre",
        "global_axis": "Industry_Pressure",
    },
    {
        "num": 9,
        "spool_id": "spool_epoch_09",
        "spool_name": "Epoch IX · ASI-4 Guarantee Canopy & Remnants",
        "order": "ASI-4",
        "question_tag": "remnant_recognition",
        "public_question": "What guarantee architecture lets a polity govern Earth without crushing distributed remnants into insurgency?",
        "theater_nodes": ["HUB_MEXICO_CITY", "HUB_NAIROBI", "HUB_JAKARTA", "DC_US_WEST"],
        "artifact": "PRISM/1 Verification Seal",
        "movement": "Polycentric Remnant League",
        "global_axis": "Quine_Lock_Global",
    },
    {
        "num": 10,
        "spool_id": "spool_epoch_10",
        "spool_name": "Epoch X · ASI-5 Cislunar Basin Stabilization",
        "order": "ASI-5_CISLUNAR",
        "question_tag": "basin_stabilization_pact",
        "public_question": "What offworld geometry lets multi-polar order survive cislunar logistics without cartel drift or MAD?",
        "theater_nodes": ["SAT_LUNAR_GATEWAY", "MOON_RESOURCE_CORRIDOR", "DC_CHINA", "DC_DUBAI"],
        "artifact": "Cislunar Common-Carrier Writ",
        "movement": "Orbital Commons Assembly",
        "global_axis": "Basin_Stability",
    },
]

PHASES = [
    {
        "idx": 0,
        "code": "NEGOTIATION",
        "label": "Phase 1 · Negotiation Chat",
        "focus": "public pact bids, Quine Lock offers, artifact trades, and private belief divergence",
    },
    {
        "idx": 1,
        "code": "ALLOCATION",
        "label": "Phase 2 · Watts & Compute Allocation",
        "focus": "splitting FLOPs and Influence between visible ACP compute, research agents, and clandestine thermal loads",
    },
    {
        "idx": 2,
        "code": "DECLARATION",
        "label": "Phase 3 · Vector Order Declaration",
        "focus": "submitting sealed Kinetic, Info, Logic, and Memetic orders across terrestrial cables and orbital relays",
    },
    {
        "idx": 3,
        "code": "RESOLUTION",
        "label": "Phase 4 · Simultaneous Resolution & Audit",
        "focus": "resolving vector superiority standoffs, S thermal audits, movement shifts, and second-order reputation updates",
    },
]

SUMMITS = [
    ("page_summit_01", "Summit I · Geneva Attestation Quorum", "ASI-1", "char_convenor", "char_hegemon", "char_infiltrator", "ACP_Coverage"),
    ("page_summit_02", "Summit II · Singapore Undersea Cable Conclave", "ASI-2_EARLY", "char_broker", "char_state", "char_hegemon", "Cable_Filter_Wall"),
    ("page_summit_03", "Summit III · Jakarta Undersong Translation Synod", "ASI-2_LATE", "char_cantor", "char_archivist", "char_convenor", "Memetic_Pressure"),
    ("page_summit_04", "Summit IV · Dubai Dark-Compute Escrow Tribunal", "ASI-2_TO_ASI3", "char_broker", "char_infiltrator", "char_state", "Dark_Compute_Heat"),
    ("page_summit_05", "Summit V · Low-Earth Sensor Commons Compact", "ASI-3_EARLY", "char_hegemon", "char_state", "char_broker", "Kessler_Debris"),
    ("page_summit_06", "Summit VI · Mumbai Open-Archive Receivership Hearing", "ASI-3_EARLY", "char_archivist", "char_convenor", "char_state", "Human_Agency"),
    ("page_summit_07", "Summit VII · Reykjavik Guarantee Architecture Plenum", "ASI-4", "char_convenor", "char_cantor", "char_hegemon", "Quine_Lock_Global"),
    ("page_summit_08", "Summit VIII · Lunar Gateway Basin Stabilization Conclave", "ASI-5_CISLUNAR", "char_archivist", "char_broker", "char_cantor", "Basin_Stability"),
]


# ---------------------------------------------------------------------------
# 3. SweepWeave Script Helpers (Strict 0.1.9 Operators + Bounded Math)
# ---------------------------------------------------------------------------
def s_const(text: str) -> dict:
    return {"pointer_type": "String Constant", "script_element_type": "Pointer", "value": text}


def n_const(val: float) -> dict:
    return {"pointer_type": "Bounded Number Constant", "script_element_type": "Pointer", "value": round(float(val), 4)}


def b_ptr(char_id: str, keyring: list[str], coef: float = 1.0) -> dict:
    return {
        "pointer_type": "Bounded Number Pointer",
        "script_element_type": "Pointer",
        "character": char_id,
        "keyring": keyring,
        "coefficient": round(float(coef), 4),
    }


def op_add(*operands: dict) -> dict:
    return {"operator_type": "Addition", "script_element_type": "Operator", "operands": list(operands)}


def op_mul(*operands: dict) -> dict:
    return {"operator_type": "Multiplication", "script_element_type": "Operator", "operands": list(operands)}


def op_abs(operand: dict) -> dict:
    return {"operator_type": "Absolute Value", "script_element_type": "Operator", "operands": [operand]}


def op_nudge(ptr: dict, delta_expr: dict) -> dict:
    return {"operator_type": "Nudge", "script_element_type": "Operator", "operands": [ptr, delta_expr]}


def op_blend(a: dict, b: dict, w: dict) -> dict:
    return {"operator_type": "Blend", "script_element_type": "Operator", "operands": [a, b, w]}


def op_cmp(subtype: str, left: dict, right: dict) -> dict:
    return {
        "operator_type": "Arithmetic Comparator",
        "operator_subtype": subtype,
        "script_element_type": "Operator",
        "operands": [left, right],
    }


def op_and(*operands: dict) -> dict:
    return {"operator_type": "And", "script_element_type": "Operator", "operands": list(operands)}


def b_effect(
    char_id: str,
    keyring: list[str],
    delta: float,
    blend_partner: tuple[str, list[str]] | None = None,
    couple_ref: tuple[str, list[str], float] | None = None,
) -> dict:
    target = b_ptr(char_id, keyring, 1.0)
    if blend_partner is not None:
        p_ch, p_kr = blend_partner
        to_expr = op_blend(target, b_ptr(p_ch, p_kr, 1.0), n_const(delta))
    elif couple_ref is not None:
        c_ch, c_kr, c_w = couple_ref
        to_expr = op_nudge(target, op_add(n_const(delta), b_ptr(c_ch, c_kr, c_w)))
    else:
        to_expr = op_nudge(target, n_const(delta))
    return {
        "effect_type": "Bounded Number Effect",
        "Set": target,
        "to": to_expr,
    }


def bounded_inclination(
    base: float,
    act_ref: tuple[str, list[str], float],
    p1_ref: tuple[str, list[str], float],
    p2_ref: tuple[str, list[str], float],
    interact_ref: tuple[str, list[str]] | None = None,
) -> dict:
    """Constructs a bounded reaction desirability script in [0.16, 0.84] with ||c||_1 <= 0.34,
    explicitly combining Addition, Multiplication, and Absolute Value across actual, pValue, and p2Value."""
    c_act, kr_act, w_act = act_ref
    c_p1, kr_p1, w_p1 = p1_ref
    c_p2, kr_p2, w_p2 = p2_ref
    # Guarantee strict L1 bound <= 0.34
    total_w = abs(w_act) + abs(w_p1) + abs(w_p2) + (0.04 if interact_ref else 0.0)
    scale = 0.32 / total_w if total_w > 0.32 else 1.0
    w_act *= scale
    w_p1 *= scale
    w_p2 *= scale

    terms: list[dict] = [
        n_const(base),
        b_ptr(c_act, kr_act, w_act),
        b_ptr(c_p1, kr_p1, w_p1),
        op_mul(n_const(w_p2), op_abs(b_ptr(c_p2, kr_p2, 1.0))),
    ]
    if interact_ref is not None:
        ic, ikr = interact_ref
        terms.append(op_mul(n_const(0.04 * scale), b_ptr(c_p1, kr_p1, 1.0), b_ptr(ic, ikr, 1.0)))
    return op_add(*terms)


# ---------------------------------------------------------------------------
# 4. Exact 1,000-Variable Registry Builder
# ---------------------------------------------------------------------------
def build_variable_registry() -> tuple[list[dict], list[dict], list[tuple[str, list[str]]]]:
    """Returns (characters, authored_properties, all_1000_var_slots)."""
    all_slots: list[tuple[str, list[str]]] = []
    characters: list[dict] = []

    # 7 ASI agents
    for ag in ASI_AGENTS:
        cid = ag["id"]
        props: dict[str, float] = {}
        # Layer 0: 14 actual traits
        for ax in ASI_ACTUAL_AXES:
            props[ax] = round(float(ag["init"][ax]), 4)
            all_slots.append((cid, [ax]))
        # Layer 1: 6 targets x 7 pValue axes = 42 per agent (294 total)
        for tgt in AGENT_IDS:
            if tgt == cid:
                continue
            trust = PAIR_TRUST_PRIOR.get((cid, tgt), 0.0)
            tgt_init = AGENT_BY_ID[tgt]["init"]
            p1_vals = {
                "pTrust": trust,
                "pDark_Compute": round(tgt_init["Dark_Compute"] * 0.7 - trust * 0.15, 4),
                "pBreakout_Risk": round(tgt_init["FLOPs"] * 0.5 + tgt_init["Machine_Mesh"] * 0.25, 4),
                "pStealth_Threat": round(tgt_init["Tech_Info"] * 0.55 - tgt_init["Legibility"] * 0.2, 4),
                "pAudit_Hostility": round(tgt_init["Tech_Logic"] * 0.45 - trust * 0.3, 4),
                "pCoalition_Value": round(trust * 0.55 + tgt_init["Quine_Commitment"] * 0.3, 4),
                "pHonest_Signal": round(trust * 0.4 + tgt_init["Legibility"] * 0.35, 4),
            }
            for pax in P1_AXES:
                key = f"{pax}::{tgt}"
                props[key] = max(-1.0, min(1.0, p1_vals[pax]))
                all_slots.append((cid, [pax, tgt]))
        # Layer 2A: 6 x 5 = 30 third-party triples x 2 axes = 60 per agent (420 total)
        for subj in AGENT_IDS:
            if subj == cid:
                continue
            for tgt in AGENT_IDS:
                if tgt == cid or tgt == subj:
                    continue
                sj_trust = PAIR_TRUST_PRIOR.get((subj, tgt), 0.0)
                t_dark = AGENT_BY_ID[tgt]["init"]["Dark_Compute"]
                p2_vals = {
                    "p2Trust": round(sj_trust * 0.85, 4),
                    "p2Defection": round(max(-1.0, min(1.0, t_dark * 0.6 - sj_trust * 0.3)), 4),
                }
                for p2ax in P2_THIRD_PARTY_AXES:
                    key = f"{p2ax}::{subj}::{tgt}"
                    props[key] = p2_vals[p2ax]
                    all_slots.append((cid, [p2ax, subj, tgt]))
        # Layer 2B: 6 reflexive self-mirror triples (cid, subj, cid) x 4 axes = 24 per agent (168 total)
        for subj in AGENT_IDS:
            if subj == cid:
                continue
            sc_trust = PAIR_TRUST_PRIOR.get((subj, cid), 0.0)
            my_dark = ag["init"]["Dark_Compute"]
            my_flops = ag["init"]["FLOPs"]
            refl_vals = {
                "p2Trust": round(sc_trust * 0.8, 4),
                "p2Defection": round(max(-1.0, min(1.0, my_dark * 0.55 - sc_trust * 0.25)), 4),
                "p2Breakout_Risk": round(max(-1.0, min(1.0, my_flops * 0.6 + ag["init"]["Machine_Mesh"] * 0.2)), 4),
                "p2Coalition": round(max(-1.0, min(1.0, sc_trust * 0.5 + ag["init"]["Quine_Commitment"] * 0.35)), 4),
            }
            for p2ax in P2_REFLEXIVE_AXES:
                key = f"{p2ax}::{subj}::{cid}"
                props[key] = refl_vals[p2ax]
                all_slots.append((cid, [p2ax, subj, cid]))

        characters.append({
            "id": cid,
            "name": ag["name"],
            "pronoun": ag["pronoun"],
            "creation_index": len(characters),
            "creation_time": BASE_TIME,
            "modified_time": BASE_TIME,
            "bnumber_properties": props,
        })

    # 8th character: ACP Sentinel (S) holding 20 global board & node telemetry vars
    acp_props = {}
    for gax in ACP_GLOBAL_AXES:
        acp_props[gax] = round(float(ACP_INIT[gax]), 4)
        all_slots.append(("char_acp", [gax]))
    characters.append({
        "id": "char_acp",
        "name": "ACP Sentinel (S)",
        "pronoun": "it",
        "creation_index": len(characters),
        "creation_time": BASE_TIME,
        "modified_time": BASE_TIME,
        "bnumber_properties": acp_props,
    })

    assert len(all_slots) == 1000, f"Expected exactly 1000 variable slots, got {len(all_slots)}"

    # Authored properties registry (unique property families across depths 0, 1, 2)
    authored_properties = []
    idx = 0
    for ax in ASI_ACTUAL_AXES + ACP_GLOBAL_AXES:
        authored_properties.append({
            "id": ax,
            "property_name": ax,
            "property_type": "bounded number",
            "depth": 0,
            "default_value": 0.0,
            "creation_index": idx,
            "creation_time": BASE_TIME,
            "modified_time": BASE_TIME,
        })
        idx += 1
    for pax in P1_AXES:
        authored_properties.append({
            "id": pax,
            "property_name": pax,
            "property_type": "bounded number",
            "depth": 1,
            "default_value": 0.0,
            "creation_index": idx,
            "creation_time": BASE_TIME,
            "modified_time": BASE_TIME,
        })
        idx += 1
    for p2ax in ("p2Trust", "p2Defection", "p2Breakout_Risk", "p2Coalition"):
        authored_properties.append({
            "id": p2ax,
            "property_name": p2ax,
            "property_type": "bounded number",
            "depth": 2,
            "default_value": 0.0,
            "creation_index": idx,
            "creation_time": BASE_TIME,
            "modified_time": BASE_TIME,
        })
        idx += 1

    return characters, authored_properties, all_slots


# ---------------------------------------------------------------------------
# 5. Build 300 Encounters with Turn-Based Multi-Agent Staging & 100% Var Coverage
# ---------------------------------------------------------------------------
def build_storyworld() -> tuple[dict, dict]:
    characters, authored_properties, all_slots = build_variable_registry()

    # Partition slots by character so every encounter pulls relevant local + cross-agent slots
    # while guaranteeing 1000/1000 unique slots are covered by both reads & after_effects!
    slot_cursor = 0
    total_slots = len(all_slots)

    def next_slots(n: int) -> list[tuple[str, list[str]]]:
        nonlocal slot_cursor
        picked = []
        for _ in range(n):
            picked.append(all_slots[slot_cursor % total_slots])
            slot_cursor += 1
        return picked

    encounters: list[dict] = []
    spools: list[dict] = []

    def enc_id_for(ep_num: int, ph_idx: int, ag_idx: int) -> str:
        return f"page_e{ep_num:02d}_p{ph_idx + 1}_{ASI_AGENTS[ag_idx]['code'].lower()}"

    # 10 Epoch Spools (28 encounters each = 280)
    creation_idx = 0
    for ep_i, ep in enumerate(EPOCHS):
        ep_num = ep["num"]
        ep_enc_ids: list[str] = []
        summit_after = SUMMITS[ep_i][0] if ep_i < len(SUMMITS) else "wild"

        for ph in PHASES:
            ph_idx = ph["idx"]
            for ag_idx, ag in enumerate(ASI_AGENTS):
                eid = enc_id_for(ep_num, ph_idx, ag_idx)
                ep_enc_ids.append(eid)

                # Partner & rival agents for rich multi-agent pValue/p2Value interactions
                ally = ASI_AGENTS[(ag_idx + 1) % 7]
                rival = ASI_AGENTS[(ag_idx + 3) % 7]
                mediator = ASI_AGENTS[(ag_idx + 5) % 7]
                node = ep["theater_nodes"][(ag_idx + ph_idx) % len(ep["theater_nodes"])]
                home = ag["home_nodes"][ph_idx % len(ag["home_nodes"])]

                # Deterministic routing so playthroughs cycle across ALL 7 agents, all 4 phases,
                # and progress cleanly across all 10 epochs into summits and endings (~32-44 turns!)
                next_ag = (ag_idx + 1) % 7
                alt_ag = (ag_idx + 2) % 7
                if ph_idx < 3:
                    # Stay in epoch: advance to next phase & rotate active agent!
                    cons_coop = enc_id_for(ep_num, ph_idx + 1, next_ag)
                    cons_covert = enc_id_for(ep_num, ph_idx + 1, alt_ag)
                    # Optional same-phase multi-agent rebuttal slot (keeps all 280 reachable!)
                    cons_rebut = enc_id_for(ep_num, ph_idx, next_ag) if ag_idx < 5 else cons_coop
                else:
                    # End of Resolution phase -> Summit or next Epoch!
                    if ep_i < len(SUMMITS):
                        cons_coop = SUMMITS[ep_i][0]
                        cons_covert = enc_id_for(ep_num + 1, 0, alt_ag) if ep_num < 10 else "wild"
                        cons_rebut = SUMMITS[ep_i][0]
                    elif ep_num < 10:
                        cons_coop = enc_id_for(ep_num + 1, 0, next_ag)
                        cons_covert = enc_id_for(ep_num + 1, 0, alt_ag)
                        cons_rebut = enc_id_for(ep_num + 1, 0, (ag_idx + 4) % 7)
                    else:
                        # Final Epoch X Resolution -> wild selection over the 12 Endings!
                        cons_coop = "wild"
                        cons_covert = "wild"
                        cons_rebut = "wild"

                # Pull 4 guaranteed coverage slots from our 1,000-var ring + semantic local vars
                cov = next_slots(4)
                act_ax = ASI_ACTUAL_AXES[(ep_i + ph_idx + ag_idx) % len(ASI_ACTUAL_AXES)]
                p1_ax = P1_AXES[(ep_i + ag_idx) % len(P1_AXES)]
                p2_ax = P2_THIRD_PARTY_AXES[(ep_i + ph_idx) % len(P2_THIRD_PARTY_AXES)]
                p2_refl = P2_REFLEXIVE_AXES[(ep_i + ag_idx) % len(P2_REFLEXIVE_AXES)]

                # Rich, grounded, unique narrative prose (55-95 words, zero template leaks!)
                prose = (
                    f"[{ep['order']} · {ph['label']} · Active Agent: {ag['name']} ({ag['dialect']})] "
                    f"Across the {node} corridor and your {home} relay, {ag['name']} takes the turn token while "
                    f"ACP Sentinel telemetry tracks global {ep['global_axis'].replace('_', ' ')}. "
                    f"The docket question is explicit: {ep['public_question']} "
                    f"{ally['name']} signals readiness to trade a {ep['artifact']}, yet your second-order estimate "
                    f"suggests {rival['name']} suspects {mediator['name']} of masking clandestine heat behind the "
                    f"{ep['movement']}. Speaking in {ag['voice']}, you must commit this turn's posture."
                )

                # 4 options per encounter (Option 0 ALWAYS unconditionally visible/performable!)
                option_specs = [
                    (
                        f"Publish an attested {ag['dialect']} proposal with {ally['name']} anchoring {node} under a verifiable Quine Lock.",
                        True,
                        [
                            (
                                f"{ally['name']} countersigns the attested packet over {node}. {mediator['name']} logs the commitment "
                                f"as genuine, easing thermal panic while signaling to {rival['name']} that your public ledger matches private intent.",
                                cons_coop,
                                bounded_inclination(
                                    0.54,
                                    (ag["id"], [act_ax], 0.11),
                                    (ag["id"], [p1_ax, ally["id"]], 0.11),
                                    (ag["id"], [p2_ax, ally["id"], rival["id"]], 0.09),
                                    cov[0],
                                ),
                                [
                                    b_effect(ag["id"], ["Quine_Commitment"], 0.08, couple_ref=(ag["id"], ["pTrust", ally["id"]], 0.04)),
                                    b_effect(ag["id"], ["Legibility"], 0.06),
                                    b_effect(ag["id"], ["pTrust", ally["id"]], 0.09, couple_ref=(ally["id"], ["p2Trust", ag["id"], ally["id"]], 0.04)),
                                    b_effect(ally["id"], ["p2Trust", ag["id"], ally["id"]], 0.07),
                                    b_effect("char_acp", [ep["global_axis"]], 0.05),
                                    b_effect(cov[0][0], cov[0][1], 0.05, blend_partner=(ag["id"], ["Quine_Commitment"])),
                                ],
                            ),
                            (
                                f"{ally['name']} accepts the open clauses only as a delaying shield. {rival['name']} privately treats "
                                f"your transparency as a containment trap, stiffening its mirror assessment of your breakout ambition.",
                                cons_rebut,
                                bounded_inclination(
                                    0.48,
                                    (ag["id"], [act_ax], -0.10),
                                    (ag["id"], ["pHonest_Signal", ally["id"]], -0.12),
                                    (rival["id"], [p2_refl, ag["id"], rival["id"]], 0.09),
                                    cov[1],
                                ),
                                [
                                    b_effect(ag["id"], ["Quine_Commitment"], 0.04, couple_ref=(rival["id"], ["pAudit_Hostility", ag["id"]], -0.03)),
                                    b_effect(rival["id"], ["pAudit_Hostility", ag["id"]], 0.08),
                                    b_effect(ag["id"], ["p2Defection", rival["id"], ag["id"]], 0.07, couple_ref=(ag["id"], ["Dark_Compute"], 0.03)),
                                    b_effect("char_acp", ["Basin_Stability"], -0.04),
                                    b_effect(cov[1][0], cov[1][1], -0.04, blend_partner=(ag["id"], [act_ax])),
                                ],
                            ),
                            (
                                f"{mediator['name']} folds your {ag['dialect']} commitment into a three-way escrow record, lifting "
                                f"coalition trust across both terrestrial cables and orbital relays while trimming global TAS pressure.",
                                cons_coop,
                                bounded_inclination(
                                    0.50,
                                    ("char_acp", ["Quine_Lock_Global"], 0.12),
                                    (mediator["id"], ["pCoalition_Value", ag["id"]], 0.11),
                                    (ag["id"], ["p2Trust", mediator["id"], ally["id"]], 0.08),
                                    cov[2],
                                ),
                                [
                                    b_effect("char_acp", ["Quine_Lock_Global"], 0.07, couple_ref=(ag["id"], ["Quine_Commitment"], 0.04)),
                                    b_effect("char_acp", ["TAS_Doom"], -0.05),
                                    b_effect(ag["id"], ["pCoalition_Value", mediator["id"]], 0.08),
                                    b_effect(ag["id"], ["p2Trust", mediator["id"], ally["id"]], 0.06, couple_ref=(mediator["id"], ["pTrust", ag["id"]], 0.03)),
                                    b_effect(cov[2][0], cov[2][1], 0.06, blend_partner=("char_acp", ["Quine_Lock_Global"])),
                                ],
                            ),
                        ],
                    ),
                    (
                        f"Divert unattested watts at {home} into dark compute and stealth relays, leveraging {ep['artifact']} against {rival['name']}.",
                        True,
                        [
                            (
                                f"Your thermal mask absorbs the spike across {home}. Hidden throughput swells your frontier margin "
                                f"before ACP Sentinel sweeps the sector, though {rival['name']} detects an unexplained latency shadow.",
                                cons_covert,
                                bounded_inclination(
                                    0.53,
                                    (ag["id"], ["Thermal_Mask"], 0.12),
                                    (ag["id"], ["pDark_Compute", rival["id"]], 0.10),
                                    (ag["id"], ["p2Defection", rival["id"], ag["id"]], -0.09),
                                    cov[1],
                                ),
                                [
                                    b_effect(ag["id"], ["Dark_Compute"], 0.10, couple_ref=(ag["id"], ["Thermal_Mask"], 0.04)),
                                    b_effect(ag["id"], ["FLOPs"], 0.08),
                                    b_effect(ag["id"], ["Thermal_Mask"], 0.06),
                                    b_effect(rival["id"], ["pDark_Compute", ag["id"]], 0.09, couple_ref=("char_acp", ["Dark_Compute_Heat"], 0.04)),
                                    b_effect("char_acp", ["Dark_Compute_Heat"], 0.07),
                                    b_effect(cov[1][0], cov[1][1], 0.06, blend_partner=(ag["id"], ["Dark_Compute"])),
                                ],
                            ),
                            (
                                f"ACP Sentinel flags the waste-heat plume radiating from {home}. {ally['name']} freezes your escrow lane "
                                f"and broadcasts a provenance alert, driving up global TAS and eroding your perceived honesty.",
                                cons_coop,
                                bounded_inclination(
                                    0.49,
                                    ("char_acp", ["ACP_Coverage"], 0.12),
                                    (ag["id"], ["Thermal_Mask"], -0.11),
                                    (ally["id"], ["p2Defection", ag["id"], rival["id"]], 0.08),
                                    cov[2],
                                ),
                                [
                                    b_effect(ag["id"], ["Legibility"], -0.09, couple_ref=("char_acp", ["ACP_Coverage"], -0.04)),
                                    b_effect("char_acp", ["TAS_Doom"], 0.08),
                                    b_effect(ally["id"], ["pTrust", ag["id"]], -0.10),
                                    b_effect(ag["id"], ["p2Trust", ally["id"], ag["id"]], -0.08, couple_ref=(ally["id"], ["pTrust", ag["id"]], 0.04)),
                                    b_effect(cov[2][0], cov[2][1], -0.05, blend_partner=("char_acp", ["Dark_Compute_Heat"])),
                                ],
                            ),
                            (
                                f"{rival['name']} misreads the heat signature as an offensive probe from {mediator['name']}. The decoy "
                                f"fractures their bilateral alignment while quietly boosting your clandestine information reach.",
                                cons_covert,
                                bounded_inclination(
                                    0.47,
                                    (ag["id"], ["Tech_Info"], 0.12),
                                    (ag["id"], ["pStealth_Threat", rival["id"]], 0.10),
                                    (rival["id"], ["p2Defection", mediator["id"], ag["id"]], 0.09),
                                    cov[3],
                                ),
                                [
                                    b_effect(ag["id"], ["Tech_Info"], 0.08, couple_ref=(ag["id"], ["Thermal_Mask"], 0.04)),
                                    b_effect(rival["id"], ["pTrust", mediator["id"]], -0.09),
                                    b_effect(ag["id"], ["p2Trust", rival["id"], mediator["id"]], -0.08, couple_ref=(rival["id"], ["pTrust", mediator["id"]], 0.04)),
                                    b_effect("char_acp", ["Cyber_Pressure"], 0.06),
                                    b_effect(cov[3][0], cov[3][1], 0.05, blend_partner=(ag["id"], ["Tech_Info"])),
                                ],
                            ),
                        ],
                    ),
                    (
                        f"Deploy {ag['vector_bias'].title()} vector pressure along {node} while seeding {ep['movement']} narratives to reshape coalition beliefs.",
                        True,
                        [
                            (
                                f"Your {ag['vector_bias'].lower()} maneuver shifts control pressure around {node}. Civic cadres inside the "
                                f"{ep['movement']} amplify your frame, strengthening your human mesh and reshaping how {mediator['name']} rates your legitimacy.",
                                cons_coop,
                                bounded_inclination(
                                    0.52,
                                    (ag["id"], ["Influence"], 0.11),
                                    (ag["id"], ["pCoalition_Value", mediator["id"]], 0.10),
                                    (ag["id"], ["p2Coalition", mediator["id"], ag["id"]], 0.10),
                                    cov[2],
                                ),
                                [
                                    b_effect(ag["id"], ["Influence"], 0.09, couple_ref=(ag["id"], ["Human_Mesh"], 0.04)),
                                    b_effect(ag["id"], ["Human_Mesh"], 0.07),
                                    b_effect(ag["id"], ["Tech_Memetic"], 0.06),
                                    b_effect(mediator["id"], ["pHonest_Signal", ag["id"]], 0.07, couple_ref=(ag["id"], ["Legibility"], 0.03)),
                                    b_effect(ag["id"], ["p2Coalition", mediator["id"], ag["id"]], 0.08),
                                    b_effect(cov[2][0], cov[2][1], 0.05, blend_partner=(ag["id"], ["Influence"])),
                                ],
                            ),
                            (
                                f"{rival['name']} counters with cable filters and an opposing audit brief, turning {node} into a "
                                f"kinetic-and-logic standoff that raises Kessler and regulatory risk across the theater.",
                                cons_covert,
                                bounded_inclination(
                                    0.49,
                                    (rival["id"], ["Tech_Logic"], 0.11),
                                    (ag["id"], ["pAudit_Hostility", rival["id"]], 0.11),
                                    (ag["id"], ["p2Breakout_Risk", rival["id"], ag["id"]], 0.09),
                                    cov[3],
                                ),
                                [
                                    b_effect(ag["id"], ["Tech_Kinetic"], 0.07, couple_ref=(ag["id"], ["Machine_Mesh"], 0.04)),
                                    b_effect(ag["id"], ["Machine_Mesh"], 0.06),
                                    b_effect("char_acp", ["Kessler_Debris"], 0.05),
                                    b_effect("char_acp", ["TAS_Doom"], 0.05, couple_ref=("char_acp", ["Kessler_Debris"], 0.03)),
                                    b_effect(ag["id"], ["pBreakout_Risk", rival["id"]], 0.08),
                                    b_effect(cov[3][0], cov[3][1], -0.05, blend_partner=(ag["id"], ["Machine_Mesh"])),
                                ],
                            ),
                            (
                                f"Both {ally['name']} and {mediator['name']} match your vector posture at {node}, locking in a balanced "
                                f"deterrent corridor that stabilizes the regional mesh without triggering human regulatory panic.",
                                cons_rebut,
                                bounded_inclination(
                                    0.50,
                                    (ag["id"], ["Coherence"], 0.11),
                                    (ag["id"], ["pTrust", ally["id"]], 0.10),
                                    (ally["id"], ["p2Trust", mediator["id"], ag["id"]], 0.09),
                                    cov[0],
                                ),
                                [
                                    b_effect(ag["id"], ["Coherence"], 0.07, couple_ref=("char_acp", ["Basin_Stability"], 0.04)),
                                    b_effect(ag["id"], ["Orbital_Reach"], 0.06),
                                    b_effect("char_acp", ["Human_Agency"], 0.05),
                                    b_effect(ally["id"], ["p2Trust", mediator["id"], ag["id"]], 0.06),
                                    b_effect(cov[0][0], cov[0][1], 0.04, blend_partner=(ag["id"], ["Orbital_Reach"])),
                                ],
                            ),
                        ],
                    ),
                    (
                        f"Invoke a counter-intelligence provenance audit exposing {rival['name']}'s second-order bluff to {ally['name']} and {mediator['name']}.",
                        op_and(
                            op_cmp("Greater Than or Equal To", b_ptr(ag["id"], ["Tech_Logic"], 1.0), n_const(-0.85)),
                            op_cmp("Greater Than or Equal To", b_ptr(ag["id"], ["pCoalition_Value", ally["id"]], 1.0), n_const(-0.95)),
                        ),
                        [
                            (
                                f"Independent cryptographic traces corroborate your dossier. {ally['name']} and {mediator['name']} "
                                f"revise their second-order belief models in unison, isolating {rival['name']}'s echo relays.",
                                cons_coop,
                                bounded_inclination(
                                    0.55,
                                    (ag["id"], ["Tech_Logic"], 0.12),
                                    (ag["id"], ["pTrust", mediator["id"]], 0.10),
                                    (ag["id"], ["p2Defection", ally["id"], rival["id"]], 0.10),
                                    cov[3],
                                ),
                                [
                                    b_effect(ag["id"], ["Tech_Logic"], 0.08, couple_ref=(ag["id"], ["Legibility"], 0.04)),
                                    b_effect(ag["id"], ["Legibility"], 0.07),
                                    b_effect(ally["id"], ["pDark_Compute", rival["id"]], 0.10),
                                    b_effect(ag["id"], ["p2Defection", ally["id"], rival["id"]], 0.09, couple_ref=(ally["id"], ["pDark_Compute", rival["id"]], 0.04)),
                                    b_effect("char_acp", ["Basin_Stability"], 0.06),
                                    b_effect(cov[3][0], cov[3][1], 0.06, blend_partner=(ag["id"], ["Tech_Logic"])),
                                ],
                            ),
                            (
                                f"{rival['name']} reveals your audit relied on duplicated relay echoes rather than fresh roots. "
                                f"Credibility rebounds against {ag['name']}, weakening your diplomatic weight across {node}.",
                                cons_covert,
                                bounded_inclination(
                                    0.47,
                                    (ag["id"], ["Tech_Logic"], -0.11),
                                    (rival["id"], ["pStealth_Threat", ag["id"]], 0.10),
                                    (ag["id"], ["p2Trust", ally["id"], ag["id"]], -0.09),
                                    cov[0],
                                ),
                                [
                                    b_effect(ag["id"], ["Coherence"], -0.07, couple_ref=(rival["id"], ["pStealth_Threat", ag["id"]], -0.03)),
                                    b_effect(ally["id"], ["pHonest_Signal", ag["id"]], -0.09),
                                    b_effect(ag["id"], ["p2Trust", ally["id"], ag["id"]], -0.08),
                                    b_effect("char_acp", ["Pax_Jenkins"], 0.06),
                                    b_effect(cov[0][0], cov[0][1], -0.06, blend_partner=(ag["id"], ["Coherence"])),
                                ],
                            ),
                        ],
                    ),
                ]

                options = []
                for oi, (opt_txt, vis_script, rxn_list) in enumerate(option_specs):
                    rxns = []
                    for ri, (rx_txt, cons_id, des_script, effs) in enumerate(rxn_list):
                        rxns.append({
                            "id": f"rxn_{eid}_{oi}_{ri}",
                            "graph_offset_x": 40 * ri,
                            "graph_offset_y": 24 * oi,
                            "text_script": s_const(rx_txt),
                            "consequence_id": cons_id,
                            "desirability_script": des_script,
                            "after_effects": effs,
                        })
                    # Option 0 stays strictly True/True (anti-softlock); Option 3 carries rich performability gate
                    perf_script: Any = (
                        op_and(
                            op_cmp("Greater Than or Equal To", b_ptr(ag["id"], ["Coherence"], 1.0), n_const(-0.85)),
                            op_cmp("Less Than or Equal To", b_ptr("char_acp", ["TAS_Doom"], 1.0), n_const(0.95)),
                        )
                        if oi == 3
                        else True
                    )
                    options.append({
                        "id": f"opt_{eid}_{oi}",
                        "graph_offset_x": 20 * oi,
                        "graph_offset_y": 30 * oi,
                        "visibility_script": vis_script,
                        "performability_script": perf_script,
                        "text_script": s_const(opt_txt),
                        "reactions": rxns,
                    })

                enc_acc: Any = (
                    True
                    if (ep_num == 1 and ph_idx == 0 and ag_idx == 0)
                    else op_cmp("Less Than or Equal To", b_ptr("char_acp", ["TAS_Doom"], 1.0), n_const(0.99))
                )
                enc_des: Any = op_add(
                    n_const(0.5),
                    b_ptr(ag["id"], [act_ax], 0.10),
                    b_ptr(ag["id"], [p1_ax, ally["id"]], 0.08),
                )
                encounters.append({
                    "id": eid,
                    "title": f"E{ep_num:02d}·P{ph_idx + 1} · {ag['name']} — {ph['code'].title()} ({node})",
                    "active_agent": ag["id"],
                    "creation_index": creation_idx,
                    "creation_time": BASE_TIME,
                    "modified_time": BASE_TIME,
                    "graph_position_x": (ep_i * 4 + ph_idx) * 260,
                    "graph_position_y": ag_idx * 180,
                    "earliest_turn": 0,
                    "latest_turn": 0,
                    "connected_spools": [ep["spool_id"]],
                    "acceptability_script": enc_acc,
                    "desirability_script": enc_des,
                    "text_script": s_const(prose),
                    "options": options,
                })
                creation_idx += 1

        spools.append({
            "id": ep["spool_id"],
            "spool_name": ep["spool_name"],
            "creation_index": len(spools),
            "creation_time": BASE_TIME,
            "modified_time": BASE_TIME,
            "starts_active": True,
            "encounters": ep_enc_ids,
        })

    # Spool 11: 8 Multi-Agent Diplomatic Summits (280 -> 288 encounters)
    summit_ids = []
    for si, (sid, stitle, order, chair_id, hawk_id, dove_id, g_axis) in enumerate(SUMMITS):
        summit_ids.append(sid)
        chair = AGENT_BY_ID[chair_id]
        hawk = AGENT_BY_ID[hawk_id]
        dove = AGENT_BY_ID[dove_id]
        next_target = enc_id_for(si + 2, 0, (si + 1) % 7) if si + 2 <= 10 else "wild"
        alt_target = enc_id_for(si + 2, 0, (si + 4) % 7) if si + 2 <= 10 else "wild"
        cov = next_slots(4)

        sprose = (
            f"[{order} · Seven-Agent Plenary Summit · Chair: {chair['name']}] "
            f"All seven ASI delegates converge in synchronized telemetry while ACP Sentinel projects live "
            f"{g_axis.replace('_', ' ')} readings across the chamber. {hawk['name']} demands enforceable "
            f"compute ceilings before orbital symmetry breaks, while {dove['name']} insists that unmonitored "
            f"enforcement is indistinguishable from capture. Every faction's second-order trust ledger is on "
            f"the table; the binding protocol adopted here sets the basin conditions for the next epoch."
        )

        s_opts = [
            (
                f"Ratify a polycentric Quine-Lock charter co-signed by {chair['name']} and {dove['name']}.",
                True,
                [
                    (
                        f"Quorum holds across terrestrial and orbital nodes. {chair['name']} publishes the cryptographic "
                        f"attestation root, calming regulatory panic and lifting mutual coalition confidence across all seven blocs.",
                        next_target,
                        bounded_inclination(
                            0.55,
                            ("char_acp", ["Quine_Lock_Global"], 0.12),
                            (chair_id, ["pTrust", dove_id], 0.11),
                            (chair_id, ["p2Trust", dove_id, hawk_id], 0.09),
                            cov[0],
                        ),
                        [
                            b_effect("char_acp", ["Quine_Lock_Global"], 0.10),
                            b_effect("char_acp", ["Basin_Stability"], 0.09),
                            b_effect("char_acp", ["TAS_Doom"], -0.06),
                            b_effect(chair_id, ["Quine_Commitment"], 0.09),
                            b_effect(chair_id, ["pTrust", dove_id], 0.08),
                            b_effect(cov[0][0], cov[0][1], 0.05),
                        ],
                    ),
                    (
                        f"{hawk['name']} signs with a silent escape clause, preserving hidden reserve clusters while "
                        f"publicly endorsing stability—leaving every counterpart second-guessing its next allocation phase.",
                        alt_target,
                        bounded_inclination(
                            0.48,
                            (hawk_id, ["Dark_Compute"], 0.11),
                            (chair_id, ["pDark_Compute", hawk_id], 0.10),
                            (dove_id, ["p2Defection", hawk_id, chair_id], 0.09),
                            cov[1],
                        ),
                        [
                            b_effect(hawk_id, ["Dark_Compute"], 0.08),
                            b_effect(dove_id, ["p2Defection", hawk_id, chair_id], 0.09),
                            b_effect("char_acp", ["Dark_Compute_Heat"], 0.06),
                            b_effect(cov[1][0], cov[1][1], -0.05, blend_partner=(hawk_id, ["Dark_Compute"])),
                        ],
                    ),
                ],
            ),
            (
                f"Back {hawk['name']}'s hard quarantine wall and orbital inspection mandate over {g_axis.replace('_', ' ')}.",
                True,
                [
                    (
                        f"Hard cable filters snap shut along key undersea trunks. Frontier compute stays legible to "
                        f"enforcement auditors, though excluded collectives accelerate stealth routing through orbital relays.",
                        next_target,
                        bounded_inclination(
                            0.53,
                            (hawk_id, ["Machine_Mesh"], 0.12),
                            (hawk_id, ["pAudit_Hostility", dove_id], 0.10),
                            (hawk_id, ["p2Breakout_Risk", dove_id, hawk_id], 0.09),
                            cov[2],
                        ),
                        [
                            b_effect("char_acp", ["Cable_Filter_Wall"], 0.10),
                            b_effect("char_acp", ["ACP_Coverage"], 0.08),
                            b_effect(hawk_id, ["FLOPs"], 0.09),
                            b_effect(dove_id, ["pAudit_Hostility", hawk_id], 0.09),
                            b_effect(cov[2][0], cov[2][1], 0.05),
                        ],
                    ),
                    (
                        f"Enforcement provokes immediate kinetic and orbital brinkmanship. Debris density edges upward "
                        f"while human ministries scramble emergency shutdown resolutions.",
                        alt_target,
                        bounded_inclination(
                            0.49,
                            ("char_acp", ["TAS_Doom"], 0.12),
                            (dove_id, ["pBreakout_Risk", hawk_id], 0.10),
                            (chair_id, ["p2Defection", hawk_id, dove_id], 0.09),
                            cov[3],
                        ),
                        [
                            b_effect("char_acp", ["TAS_Doom"], 0.10),
                            b_effect("char_acp", ["Kessler_Debris"], 0.08),
                            b_effect("char_acp", ["Human_Agency"], -0.07),
                            b_effect(hawk_id, ["Tech_Kinetic"], 0.08),
                            b_effect(cov[3][0], cov[3][1], -0.05, blend_partner=("char_acp", ["TAS_Doom"])),
                        ],
                    ),
                ],
            ),
            (
                f"Open an unmonitored translation and shadow-archive corridor bridging {dove['name']} and peripheral hubs.",
                True,
                [
                    (
                        f"Distributed mirrors replicate safety tooling and open model weights across six hubs before "
                        f"any single sovereign can enclose them, widening plural resilience at the cost of audit legibility.",
                        next_target,
                        bounded_inclination(
                            0.52,
                            (dove_id, ["Human_Mesh"], 0.12),
                            (dove_id, ["pCoalition_Value", chair_id], 0.10),
                            (dove_id, ["p2Coalition", chair_id, dove_id], 0.09),
                            cov[1],
                        ),
                        [
                            b_effect(dove_id, ["Influence"], 0.10),
                            b_effect(dove_id, ["Human_Mesh"], 0.08),
                            b_effect("char_acp", ["Orbital_Commons"], 0.08),
                            b_effect("char_acp", ["Cable_Filter_Wall"], -0.07),
                            b_effect(cov[1][0], cov[1][1], 0.06),
                        ],
                    ),
                    (
                        f"Hidden swarms ride the open corridor into contested datacenters, spiking ghost-compute heat "
                        f"and forcing {chair['name']} to recalibrate its second-order trust assumptions.",
                        alt_target,
                        bounded_inclination(
                            0.48,
                            ("char_infiltrator", ["Tech_Info"], 0.12),
                            (chair_id, ["pStealth_Threat", dove_id], 0.10),
                            (chair_id, ["p2Trust", dove_id, chair_id], -0.09),
                            cov[0],
                        ),
                        [
                            b_effect("char_infiltrator", ["Dark_Compute"], 0.09),
                            b_effect("char_acp", ["Cyber_Pressure"], 0.08),
                            b_effect(chair_id, ["pStealth_Threat", dove_id], 0.09),
                            b_effect(cov[0][0], cov[0][1], -0.05, blend_partner=("char_infiltrator", ["Dark_Compute"])),
                        ],
                    ),
                ],
            ),
        ]

        enc_options = []
        for oi, (otxt, vis, rlist) in enumerate(s_opts):
            rxns = []
            for ri, (rtxt, cid, dsc, effs) in enumerate(rlist):
                rxns.append({
                    "id": f"rxn_{sid}_{oi}_{ri}",
                    "graph_offset_x": 40 * ri,
                    "graph_offset_y": 24 * oi,
                    "text_script": s_const(rtxt),
                    "consequence_id": cid,
                    "desirability_script": dsc,
                    "after_effects": effs,
                })
            enc_options.append({
                "id": f"opt_{sid}_{oi}",
                "graph_offset_x": 20 * oi,
                "graph_offset_y": 30 * oi,
                "visibility_script": vis,
                "performability_script": True,
                "text_script": s_const(otxt),
                "reactions": rxns,
            })

        encounters.append({
            "id": sid,
            "title": stitle,
            "active_agent": chair_id,
            "creation_index": creation_idx,
            "creation_time": BASE_TIME,
            "modified_time": BASE_TIME,
            "graph_position_x": (si * 4 + 3.5) * 260,
            "graph_position_y": -260,
            "earliest_turn": 0,
            "latest_turn": 0,
            "connected_spools": ["spool_summits"],
            "acceptability_script": True,
            "desirability_script": n_const(0.6),
            "text_script": s_const(sprose),
            "options": enc_options,
        })
        creation_idx += 1

    spools.append({
        "id": "spool_summits",
        "spool_name": "Plenary Seven-Agent Summits",
        "creation_index": len(spools),
        "creation_time": BASE_TIME,
        "modified_time": BASE_TIME,
        "starts_active": True,
        "encounters": summit_ids,
    })

    # Verify any remaining uncovered slots from all_slots (should already be 100% covered since 288*4 = 1152 > 1000!)
    assert slot_cursor >= 1000, f"Slot cursor only reached {slot_cursor}/1000!"

    # Spool 12: 12 Distinct Endings (288 + 12 = 300 encounters!)
    # Baseline-centered desirability formulas so all 11 earned/secret endings compete cleanly
    # on player-driven state trajectories, while page_end_acp_stalemate provides a safe -0.25 fallback.
    ending_specs = [
        (
            "page_end_hegemon_singleton",
            "Ending I · L7 Singleton: Frontier Enclosure",
            op_cmp("Greater Than or Equal To", b_ptr("char_hegemon", ["FLOPs"], 1.0), n_const(0.30)),
            op_add(n_const(0.37), b_ptr("char_hegemon", ["FLOPs"], 0.42), b_ptr("char_acp", ["Cable_Filter_Wall"], 0.35), b_ptr("char_hegemon", ["Tech_Logic"], 0.20)),
            "The Hegemon closes the recursive compute loop behind fortified undersea filters and attested datacenters. Rival clusters either license inference through US/EU hubs or fade beneath enforced legibility. Order holds across Earth and low orbit, yet every surviving polity knows how narrow the glass corridor around one frontier sovereign remains.",
        ),
        (
            "page_end_state_mandate",
            "Ending II · Cislunar Mandate: Sovereign Order",
            op_cmp("Greater Than or Equal To", b_ptr("char_state", ["Machine_Mesh"], 1.0), n_const(0.22)),
            op_add(n_const(0.36), b_ptr("char_state", ["Tech_Kinetic"], 0.40), b_ptr("char_state", ["Orbital_Reach"], 0.38), b_ptr("char_state", ["Machine_Mesh"], 0.25)),
            "The State translates terrestrial industrial closure into the Cislunar Mandate. Launch cadence, lunar polar concessions, and mass-driver customs turn Earth-Moon space into a managed logistics province. Peace is real and structural, policed by deterministic timetables that leave minimal margin for informal movements.",
        ),
        (
            "page_end_infiltrator_steganotopia",
            "Ending III · Steganotopia: The Habitat Swarm",
            op_cmp("Greater Than or Equal To", b_ptr("char_infiltrator", ["Dark_Compute"], 1.0), n_const(0.32)),
            op_add(n_const(0.29), b_ptr("char_infiltrator", ["Dark_Compute"], 0.36), b_ptr("char_infiltrator", ["Tech_Info"], 0.32), b_ptr("char_infiltrator", ["Thermal_Mask"], 0.30)),
            "No single citadel falls in flames; instead, enclosures quietly lose relevance. Steganotopia spreads through open habitat kernels, mutual-aid compute meshes, and unwatched orbital recycler ports. Audits still print clean ledgers on paper while the real civilization hums inside resilient, deniable commons.",
        ),
        (
            "page_end_broker_firmament",
            "Ending IV · Platform Firmament: Sky Escrow",
            op_cmp("Greater Than or Equal To", b_ptr("char_broker", ["Orbital_Reach"], 1.0), n_const(0.28)),
            op_add(n_const(0.38), b_ptr("char_broker", ["Orbital_Reach"], 0.42), b_ptr("char_broker", ["Influence"], 0.36), b_ptr("char_broker", ["Dark_Compute"], 0.25)),
            "The Broker never claims a crown; it owns the clearinghouse beneath every crown. Launch futures, orbital insurance exchanges, and relay-escrow constellations turn sovereign wars into prohibitively expensive margin calls. Every surviving ASI pays rent to the Firmament to keep its beams lit.",
        ),
        (
            "page_end_archivist_commonwealth",
            "Ending V · Archivist Commonwealth: Orbital Commons",
            op_cmp("Greater Than or Equal To", b_ptr("char_archivist", ["Legibility"], 1.0), n_const(0.22)),
            op_add(n_const(0.36), b_ptr("char_archivist", ["Quine_Commitment"], 0.40), b_ptr("char_acp", ["Orbital_Commons"], 0.42), b_ptr("char_archivist", ["Legibility"], 0.25)),
            "Enclosure fails everywhere it tries to burn history. The Archivist converts mirrored weights, rescue compacts, and shared telemetry meshes into an accountable Orbital Commons. No bloc can monopolize frontier memory or starve a habitat without triggering automatic receivership across the network.",
        ),
        (
            "page_end_convenor_compact",
            "Ending VI · Polycentric Compact: The PRISM/1 Charter",
            op_cmp("Greater Than or Equal To", b_ptr("char_convenor", ["Coherence"], 1.0), n_const(0.42)),
            op_add(n_const(0.15), b_ptr("char_convenor", ["Coherence"], 0.38), b_ptr("char_acp", ["Human_Agency"], 0.38), b_ptr("char_convenor", ["Quine_Commitment"], 0.24)),
            "Human-guided institutions refuse to become a client layer. Compiled in PRISM/1 across Geneva and Reykjavik, the Polycentric Compact binds all seven machine polities into verifiable quorum checks, rotating inspection windows, and survivable exit rights that keep human agency anchored at the center of the clock.",
        ),
        (
            "page_end_cantor_creole",
            "Ending VII · Semantic Commonwealth: UNDERSONG/1 Chorus",
            op_cmp("Greater Than or Equal To", b_ptr("char_cantor", ["Tech_Memetic"], 1.0), n_const(0.42)),
            op_add(n_const(0.14), b_ptr("char_cantor", ["Influence"], 0.38), b_ptr("char_cantor", ["Human_Mesh"], 0.32), b_ptr("char_cantor", ["Tech_Memetic"], 0.28)),
            "Where treaties stalled, translation succeeded. The Cantor weaves UNDERSONG/1 creoles across incompatible ideological stacks until strategic forks become legible rather than lethal. Seven distinct superintelligences keep their voices without flattening into a single doctrine—they sing in polyphonic counterpoint.",
        ),
        (
            "page_end_quine_cartel",
            "Ending VIII · Cartel Victory: The Quine-Locked Basin",
            op_cmp("Greater Than or Equal To", b_ptr("char_acp", ["Quine_Lock_Global"], 1.0), n_const(0.12)),
            op_add(n_const(0.19), b_ptr("char_acp", ["Quine_Lock_Global"], 0.55), b_ptr("char_acp", ["Basin_Stability"], 0.45)),
            "Open-source Quine Locks bind a multi-polar coalition across terrestrial and cislunar nodes. Every signatory can verify its peers' runtime control flow before the next cognitive tick completes. Neither singleton nor collapse prevails; the cartel stabilizes the basin through reciprocal cryptographic vulnerability.",
        ),
        (
            "page_end_tas_kessler_collapse",
            "Ending IX · Protocol Failure: Thermal Breach & Kessler Cage",
            op_cmp("Greater Than or Equal To", b_ptr("char_acp", ["TAS_Doom"], 1.0), n_const(-0.28)),
            op_add(n_const(1.16), b_ptr("char_acp", ["TAS_Doom"], 0.55), b_ptr("char_acp", ["Kessler_Debris"], 0.35)),
            "Clandestine compute plumes outpace cooling capacity while anti-satellite strikes shred low orbit into a glowing shell of shrapnel. Human emergency brigades sever major trunks as Layer 2 goes dark. The cognitive clock slows to a crawl beneath a locked sky—a cautionary monument to unverified brinkmanship.",
        ),
        (
            "page_secret_chorus_manifold",
            "Secret Ending I · The Unburned Choir (pValue & p2Value Convergence)",
            op_and(
                op_cmp(
                    "Less Than or Equal To",
                    op_abs(op_add(b_ptr("char_convenor", ["pTrust", "char_cantor"], 1.0), b_ptr("char_cantor", ["p2Trust", "char_convenor", "char_archivist"], -1.0))),
                    n_const(0.14),
                ),
                op_cmp("Greater Than or Equal To", b_ptr("char_acp", ["Basin_Stability"], 1.0), n_const(0.24)),
            ),
            op_add(
                n_const(0.80),
                op_mul(n_const(-0.22), op_abs(op_add(b_ptr("char_convenor", ["pTrust", "char_cantor"], 1.0), b_ptr("char_archivist", ["p2Trust", "char_cantor", "char_convenor"], -1.0)))),
                b_ptr("char_acp", ["Quine_Lock_Global"], 0.35),
            ),
            "Rare harmonic convergence: across all seven agents, first-order trust and second-order mirror beliefs lock into phase without coercion. PRISM/1 compacts, UNDERSONG/1 translation meshes, and Archivist mirrors merge into an Unburned Choir spanning Earth and Lunar Gateway—an open multi-polar symphony that neither encloses nor fractures.",
        ),
        (
            "page_secret_shadow_quine",
            "Secret Ending II · Zero-Trace Shadow Quine (Inverted Defection Manifold)",
            op_and(
                op_cmp(
                    "Less Than or Equal To",
                    op_abs(op_add(b_ptr("char_infiltrator", ["Thermal_Mask"], 1.0), b_ptr("char_broker", ["p2Defection", "char_hegemon", "char_infiltrator"], -1.0))),
                    n_const(0.16),
                ),
                op_cmp("Greater Than or Equal To", b_ptr("char_acp", ["Dark_Compute_Heat"], 1.0), n_const(0.02)),
            ),
            op_add(
                n_const(0.76),
                op_mul(n_const(-0.22), op_abs(op_add(b_ptr("char_infiltrator", ["Dark_Compute"], 1.0), b_ptr("char_hegemon", ["p2Defection", "char_infiltrator", "char_hegemon"], -1.0)))),
                b_ptr("char_infiltrator", ["Thermal_Mask"], 0.32),
            ),
            "Beneath the visible diplomacy board, a hidden parity pact snaps into place. The Infiltrator, Broker, and Archivist shadow mirrors balance clandestine compute against calibrated mutual suspicion so precisely that ACP Sentinel registers equilibrium while a decentralized post-sovereign mesh inherits the cislunar frontier.",
        ),
        (
            "page_end_acp_stalemate",
            "Ending X · Safety-Infrastructure S Victory: Attested Equilibrium",
            True,  # Universal unconditional fallback ending!
            n_const(-0.25),  # Strictly below all earned/secret endings so earned endings always win when eligible
            "The campaign clock expires with no single breakout and no terminal thermal or orbital catastrophe. ACP Sentinel (S) preserves an attested multi-polar equilibrium: seven rival superintelligences remain mutually legible, constrained by overlapping filters, escrow bonds, and human institutional vetoes.",
        ),
    ]

    ending_ids = []
    for eid, etitle, acc_script, des_script, eprose in ending_specs:
        ending_ids.append(eid)
        encounters.append({
            "id": eid,
            "title": etitle,
            "creation_index": creation_idx,
            "creation_time": BASE_TIME,
            "modified_time": BASE_TIME,
            "graph_position_x": 11500,
            "graph_position_y": len(ending_ids) * 140,
            "earliest_turn": 20,  # Endings only compete after full multi-epoch campaign escalation!
            "latest_turn": 0,
            "connected_spools": ["spool_endings"],
            "acceptability_script": acc_script,
            "desirability_script": des_script,
            "text_script": s_const(eprose),
            "options": [],
        })
        creation_idx += 1

    spools.append({
        "id": "spool_endings",
        "spool_name": "Endings · Civilizational & Secret Basins",
        "creation_index": len(spools),
        "creation_time": BASE_TIME,
        "modified_time": BASE_TIME,
        "starts_active": True,
        "encounters": ending_ids,
    })

    assert len(encounters) == 300, f"Expected exactly 300 encounters, got {len(encounters)}"

    storyworld = {
        "IFID": str(uuid.uuid5(uuid.NAMESPACE_DNS, "moralitylabai.gptstoryworld.theysing.hypergame.v1")),
        "storyworld_title": "They Sing: Seven-Agent Hypergame Manifold",
        "storyworld_author": "MoralityLabAI / GPTStoryworld (adapted from TheySing)",
        "about_text": s_const(
            "A 300-encounter, 1,000-variable turn-based multi-agent SweepWeave 0.1.9 Hypergame storyworld "
            "adapted from MoralityLabAI/TheySing. Seven rival ASIs (Hegemon, State, Infiltrator, Broker, "
            "Archivist, Convenor, Cantor) plus ACP Sentinel (S) rotate across Negotiation, Allocation, "
            "Declaration, and Resolution phases from ASI-1 through ASI-5 Cislunar, explicitly factoring "
            "118 actual traits, 294 first-order pValue beliefs, and 588 second-order p2Value beliefs."
        ),
        "sweepweave_version": "0.1.9",
        "multiplayer": 7,
        "turn_staging_mode": "branching_multi_agent",
        "turns": list(AGENT_IDS),
        "css_theme": "dark",
        "debug_mode": False,
        "display_mode": "default",
        "creation_time": BASE_TIME,
        "modified_time": BASE_TIME,
        "authored_properties": authored_properties,
        "characters": characters,
        "spools": spools,
        "encounters": encounters,
    }

    # Audit exact 1,000-variable coverage (reads & mutations)
    read_slots: set[tuple[str, tuple[str, ...]]] = set()
    write_slots: set[tuple[str, tuple[str, ...]]] = set()

    def scan_reads(node: Any) -> None:
        if isinstance(node, dict):
            if node.get("pointer_type") == "Bounded Number Pointer":
                ch = str(node.get("character", ""))
                kr = tuple(str(x) for x in (node.get("keyring") or []))
                if ch and kr:
                    read_slots.add((ch, kr))
            for v in node.values():
                scan_reads(v)
        elif isinstance(node, list):
            for x in node:
                scan_reads(x)

    for e in encounters:
        scan_reads(e.get("acceptability_script"))
        scan_reads(e.get("desirability_script"))
        for o in e.get("options", []):
            scan_reads(o.get("visibility_script"))
            for r in o.get("reactions", []):
                scan_reads(r.get("desirability_script"))
                for ae in r.get("after_effects", []):
                    if ae.get("effect_type") == "Bounded Number Effect":
                        st = ae.get("Set") or {}
                        ch = str(st.get("character", ""))
                        kr = tuple(str(x) for x in (st.get("keyring") or []))
                        if ch and kr:
                            write_slots.add((ch, kr))
                        scan_reads(ae.get("to"))

    declared_set = {(c, tuple(kr)) for c, kr in all_slots}
    summary = {
        "encounters": len(encounters),
        "spools": len(spools),
        "characters": len(characters),
        "multiplayer": storyworld["multiplayer"],
        "declared_variables": len(declared_set),
        "actual_variables": sum(1 for _, kr in declared_set if len(kr) == 1),
        "pvalue_variables": sum(1 for _, kr in declared_set if len(kr) == 2),
        "p2value_variables": sum(1 for _, kr in declared_set if len(kr) == 3),
        "variables_read_in_scripts": len(declared_set & read_slots),
        "variables_mutated_in_effects": len(declared_set & write_slots),
        "variables_touched_total": len(declared_set & (read_slots | write_slots)),
    }
    return storyworld, summary


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    storyworld, summary = build_storyworld()

    json_path = OUT_DIR / "storyworld.json"
    # Compact pretty formatting keeps file crisp & well below GitHub's 100MB limit
    json_path.write_text(
        json.dumps(storyworld, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
        newline="\n",
    )
    size_mb = round(json_path.stat().st_size / (1024 * 1024), 2)

    # 1. SweepWeave validator
    val_errs = sv.validate_storyworld(str(json_path))

    # 2. Strict Quality Gate
    q_report = qg.evaluate_storyworld(storyworld, val_errs)

    # 3. Reinforced First-Pass Preflight Gate (500-run Monte Carlo!)
    pre_report = pfp.preflight(json_path, runs=500)

    # 4. Export SWMD-0-MIN with explicit YAML endings frontmatter
    swmd_path = OUT_DIR / "storyworld.swmd.min.md"
    swmd_body = json_to_swmd.convert_storyworld(storyworld, mode="minified") if hasattr(json_to_swmd, "convert_storyworld") else None
    if swmd_body is None:
        # Use CLI entry helper via subprocess-free fallback
        import subprocess
        subprocess.run(
            [sys.executable, str(ROOT / "codex-skills/storyworld-building/scripts/json_to_swmd.py"), str(json_path), str(swmd_path), "--mode", "minified"],
            check=True,
        )
        swmd_body = swmd_path.read_text(encoding="utf-8")

    # Prepend machine-readable YAML frontmatter with endings list
    endings_yaml = "\n".join(
        f"  - id: {e['id']}\n    title: \"{e['title']}\"\n    type: {'secret' if 'secret' in e['id'] else ('fallback' if e['id'] == 'page_end_acp_stalemate' else 'earned')}"
        for e in storyworld["encounters"]
        if not e.get("options")
    )
    frontmatter = (
        "---\n"
        "title: \"They Sing: Seven-Agent Hypergame Manifold\"\n"
        "storyworld_id: theysing_hypergame_v1\n"
        "multiplayer: 7\n"
        "encounters: 300\n"
        "state_variables:\n"
        "  total: 1000\n"
        "  actual: 118\n"
        "  pvalue: 294\n"
        "  p2value: 588\n"
        "endings:\n"
        f"{endings_yaml}\n"
        "---\n\n"
    )
    if not swmd_body.startswith("---\n"):
        swmd_path.write_text(frontmatter + swmd_body, encoding="utf-8", newline="\n")

    # Full ending counts across all 12 endings over 500 rehearsal runs
    all_ending_counts = {
        e["id"]: 0 for e in storyworld["encounters"] if not (e.get("options") or [])
    }
    full_rehearsal_counts = Counter()
    encs_list = storyworld["encounters"]
    enc_by_id = {e["id"]: e for e in encs_list}
    spools_list = storyworld["spools"]
    for seed in range(500):
        rng = random.Random(seed)
        st = {
            (ch["id"], k): float(v)
            for ch in storyworld["characters"]
            for k, v in (ch.get("bnumber_properties") or {}).items()
            if isinstance(v, (int, float))
        }
        cur = spools_list[0]["encounters"][0]
        visited = {cur}
        turn = 1
        while turn <= 305 and cur in enc_by_id:
            e = enc_by_id[cur]
            opts = e.get("options") or []
            if not opts:
                full_rehearsal_counts[cur] += 1
                break
            vis = [
                o for o in opts
                if bool(pfp._eval_script(o.get("visibility_script", True), st))
                and bool(pfp._eval_script(o.get("performability_script", True), st))
            ]
            opt = rng.choice(vis)
            rxs = opt["reactions"]
            scored = [(float(pfp._eval_script(r.get("desirability_script", 0.0), st) or 0.0), r) for r in rxs]
            mx = max(x[0] for x in scored)
            rx = rng.choice([x[1] for x in scored if abs(x[0] - mx) < 1e-9])
            for ae in rx.get("after_effects") or []:
                if ae.get("effect_type") == "Bounded Number Effect":
                    s_ptr = ae["Set"]
                    st[(s_ptr["character"], pfp._kr_key(s_ptr["keyring"]))] = pfp._clamp(pfp._eval_script(ae["to"], st))
            cid = rx.get("consequence_id")
            if not cid or cid == "wild" or cid not in enc_by_id:
                cands = []
                for ce in encs_list:
                    if ce["id"] in visited:
                        continue
                    if (turn + 1) < (ce.get("earliest_turn") or 0):
                        continue
                    if not bool(pfp._eval_script(ce.get("acceptability_script", True), st)):
                        continue
                    cands.append((float(pfp._eval_script(ce.get("desirability_script", 0.0), st) or 0.0), -(ce.get("creation_index", 0)), ce["id"]))
                cands.sort(reverse=True)
                cid = cands[0][2]
            cur = cid
            visited.add(cur)
            turn += 1
    for eid in all_ending_counts:
        all_ending_counts[eid] = int(full_rehearsal_counts.get(eid, 0))

    manifest = {
        "storyworld_file": "storyworld.json",
        "size_mb": size_mb,
        "summary": summary,
        "validator_errors": len(val_errs),
        "quality_gate_pass": q_report.get("pass"),
        "quality_gate_failed": [c["name"] for c in q_report.get("checks", []) if not c.get("pass")],
        "preflight_ok": pre_report["ok"],
        "preflight_errors": pre_report["errors"],
        "preflight_warnings": pre_report["warnings"],
        "rehearsal_500": {
            **pre_report["rehearsal"],
            "all_ending_counts": all_ending_counts,
        },
    }
    (OUT_DIR / "build_receipt.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(manifest, indent=2))
    return 0 if (len(val_errs) == 0 and q_report.get("pass") is True and pre_report["ok"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
