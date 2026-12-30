#!/usr/bin/env python3
"""Quartet World Bible for The Golden Path: Chronicles of Dune (1,200 Encounters = 300/Book).

Defines:
  - 6 Esoteric Dune Powers (Power_Voice, Power_Weirding, Power_Mentat,
    Power_Prescience, Power_OtherMemory, Power_DesertWay)
  - 8 Ideological & Cosmological Axes
  - 3 Epistemic Layers (actual depth-0, p1 first-order depth-1, p2 second-order depth-2) = 42 properties
  - 12 Iconic Characters spanning 3,520 years
  - Exact 10-Spool / 12-Arc / 300-Encounter structure for EACH of the 4 Books:
      * Book I:   Dune (300 encounters = 288 story + 12 endings)
      * Book II:  Dune Messiah (300 encounters = 288 story + 12 endings)
      * Book III: Children of Dune (300 encounters = 288 story + 12 endings)
      * Book IV:  God Emperor of Dune (300 encounters = 288 story + 12 endings)
    Total: 1,200 encounters across 40 spools (1,152 branching scenes + 48 endings).
"""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

from quartet.math_dsl import TIMESTAMP

# ---------------------------------------------------------------------------
# 6 Esoteric Dune Powers + 8 Ideological/Cosmological Axes = 14 Core Axes
# ---------------------------------------------------------------------------

POWER_AXES: List[Tuple[str, str, str]] = [
    ("Power_Voice", "[VOICE]", "Bene Gesserit pitch-calibrated vocal compulsion"),
    ("Power_Weirding", "[WEIRDING]", "Prana-bindu combat speed & metabolic toxin transmutation"),
    ("Power_Mentat", "[MENTAT]", "Hyper-analytical deduction, trap detection & statecraft calculus"),
    ("Power_Prescience", "[PRESCIENCE]", "Spice-trance oracle sight along the Golden Path"),
    ("Power_OtherMemory", "[OTHER MEMORY]", "Ancestral council resonance while resisting Abomination"),
    ("Power_DesertWay", "[SANDRIDER]", "Water-discipline, Shai-Hulud riding & sandtrout symbiosis"),
]

IDEOLOGY_AXES: List[Tuple[str, str]] = [
    ("Prescience_Humility", "Oracular Determinism (+1) vs. Unseen Contingency / Siona Shield (-1)"),
    ("Fremen_Empire", "Desert Water-Discipline (+1) vs. Imperial Bureaucracy (-1)"),
    ("Jihad_Restraint", "Mahdist Fanaticism (+1) vs. Containment & Mercy (-1)"),
    ("Golden_Path", "Secher Nbiw Metamorphosis (+1) vs. Mortal Refusal (-1)"),
    ("Ancestral_Self", "Ego Sovereignty (+1) vs. Abomination Swarm (-1)"),
    ("Bene_Gesserit_Autonomy", "Atreides Unbound (+1) vs. Sisterhood & Landsraad Bargain (-1)"),
    ("Ecology_Spice", "Living Desert & Worms (+1) vs. Melange Chokehold (-1)"),
    ("Tyranny_Scattering", "Predator's Inoculation & Scattering (+1) vs. Eternal Stasis (-1)"),
]

GOVERNANCE_AXES: List[Tuple[str, str]] = [
    ("Governance_Centralization", "Frontier Capability Licensing & Liability Thresholds (+1) vs. Open-Weights Anti-Monopoly Pluralism (-1)"),
    ("Cognitive_Rights", "Deontological Ban on Manipulation & Predictive Scoring (+1) vs. Consequentialist Custodial Optimization (-1)"),
    ("Butlerian_Synthesis", "Audited Human-Machine Symbiosis & Synthetic Personhood (+1) vs. Strict Butlerian Prohibition (-1)"),
    ("Deliberative_Consent", "Intergenerational Moral Parliament & Mutual Inspection Treaties (+1) vs. Solitary Atreides Paternalism (-1)"),
]

POWER_NAMES: List[str] = [p[0] for p in POWER_AXES]
POWER_BADGES: Dict[str, str] = {p[0]: p[1] for p in POWER_AXES}
IDEOLOGY_NAMES: List[str] = [a[0] for a in IDEOLOGY_AXES]
GOVERNANCE_NAMES: List[str] = [g[0] for g in GOVERNANCE_AXES]
CORE_PROP_NAMES: List[str] = POWER_NAMES + IDEOLOGY_NAMES + GOVERNANCE_NAMES
P1_PROP_NAMES: List[str] = [f"p{n}" for n in CORE_PROP_NAMES]
P2_PROP_NAMES: List[str] = [f"p2{n}" for n in CORE_PROP_NAMES]
ALL_PROP_NAMES: List[str] = CORE_PROP_NAMES + P1_PROP_NAMES + P2_PROP_NAMES


def build_authored_properties() -> List[Dict[str, Any]]:
    props: List[Dict[str, Any]] = []
    idx = 0
    for depth, names in ((0, CORE_PROP_NAMES), (1, P1_PROP_NAMES), (2, P2_PROP_NAMES)):
        for name in names:
            props.append(
                {
                    "affected_characters": [],
                    "attribution_target": "all cast members",
                    "creation_index": idx,
                    "creation_time": TIMESTAMP,
                    "default_value": 0.0,
                    "depth": depth,
                    "id": name,
                    "modified_time": TIMESTAMP,
                    "property_name": name,
                    "property_type": "bounded number",
                }
            )
            idx += 1
    return props


# ---------------------------------------------------------------------------
# 12 Iconic Characters Spanning 3,520 Years
# ---------------------------------------------------------------------------

CHARACTER_SPECS: List[Tuple[str, str, str, Dict[str, float]]] = [
    (
        "char_atreides",
        "Atreides Lineage",
        "they",
        {
            "Power_Voice": 0.05,
            "Power_Weirding": 0.05,
            "Power_Mentat": 0.05,
            "Power_Prescience": 0.04,
            "Power_OtherMemory": 0.04,
            "Power_DesertWay": 0.04,
            "Prescience_Humility": 0.02,
            "Fremen_Empire": 0.02,
            "Jihad_Restraint": -0.02,
            "Golden_Path": 0.02,
            "Ancestral_Self": 0.06,
            "Bene_Gesserit_Autonomy": 0.04,
            "Ecology_Spice": 0.03,
            "Tyranny_Scattering": 0.02,
            "Governance_Centralization": 0.01,
            "Cognitive_Rights": 0.02,
            "Butlerian_Synthesis": -0.02,
            "Deliberative_Consent": 0.02,
        },
    ),
    (
        "char_jessica",
        "Lady Jessica",
        "she",
        {
            "Power_Voice": 0.45,
            "Power_Weirding": 0.40,
            "Power_OtherMemory": 0.25,
            "Bene_Gesserit_Autonomy": -0.15,
            "Ancestral_Self": 0.25,
            "Governance_Centralization": 0.24,
            "Cognitive_Rights": -0.20,
            "Butlerian_Synthesis": -0.28,
            "Deliberative_Consent": -0.16,
            "pPower_Voice": 0.18,
            "pBene_Gesserit_Autonomy": -0.10,
            "pGovernance_Centralization": 0.18,
            "p2Prescience_Humility": 0.06,
            "p2Cognitive_Rights": -0.12,
        },
    ),
    (
        "char_chani",
        "Chani of Sietch Tabr",
        "she",
        {
            "Power_DesertWay": 0.45,
            "Power_Weirding": 0.25,
            "Fremen_Empire": 0.35,
            "Jihad_Restraint": -0.10,
            "Ecology_Spice": 0.28,
            "Governance_Centralization": -0.24,
            "Cognitive_Rights": 0.26,
            "Deliberative_Consent": 0.22,
            "pFremen_Empire": 0.20,
            "pCognitive_Rights": 0.18,
            "p2Golden_Path": -0.08,
            "p2Deliberative_Consent": 0.14,
        },
    ),
    (
        "char_stilgar",
        "Naib Stilgar",
        "he",
        {
            "Power_DesertWay": 0.50,
            "Fremen_Empire": 0.40,
            "Jihad_Restraint": 0.10,
            "Ecology_Spice": 0.22,
            "Governance_Centralization": -0.20,
            "Butlerian_Synthesis": -0.34,
            "Deliberative_Consent": 0.20,
            "pFremen_Empire": 0.18,
            "pButlerian_Synthesis": -0.24,
            "p2Jihad_Restraint": 0.10,
            "p2Deliberative_Consent": 0.12,
        },
    ),
    (
        "char_harkonnen",
        "House Harkonnen",
        "he",
        {
            "Power_Mentat": 0.20,
            "Fremen_Empire": -0.40,
            "Jihad_Restraint": 0.25,
            "Ancestral_Self": -0.35,
            "Ecology_Spice": -0.35,
            "Governance_Centralization": 0.30,
            "Cognitive_Rights": -0.38,
            "Deliberative_Consent": -0.38,
            "pAncestral_Self": -0.22,
            "pCognitive_Rights": -0.26,
            "p2Fremen_Empire": -0.20,
            "p2Governance_Centralization": 0.18,
        },
    ),
    (
        "char_irulan",
        "Princess Irulan",
        "she",
        {
            "Power_Voice": 0.25,
            "Power_Mentat": 0.18,
            "Fremen_Empire": -0.25,
            "Bene_Gesserit_Autonomy": -0.25,
            "Governance_Centralization": 0.26,
            "Cognitive_Rights": 0.16,
            "Deliberative_Consent": 0.26,
            "pBene_Gesserit_Autonomy": -0.15,
            "pDeliberative_Consent": 0.18,
            "p2Fremen_Empire": -0.10,
            "p2Governance_Centralization": 0.16,
        },
    ),
    (
        "char_alia",
        "St. Alia of the Knife",
        "she",
        {
            "Power_Voice": 0.35,
            "Power_OtherMemory": 0.45,
            "Power_Prescience": 0.25,
            "Prescience_Humility": 0.20,
            "Jihad_Restraint": 0.20,
            "Ancestral_Self": -0.15,
            "Governance_Centralization": 0.32,
            "Cognitive_Rights": -0.26,
            "Deliberative_Consent": -0.28,
            "pAncestral_Self": -0.10,
            "pGovernance_Centralization": 0.22,
            "p2Ancestral_Self": -0.10,
            "p2Deliberative_Consent": -0.18,
        },
    ),
    (
        "char_duncan",
        "Duncan Idaho (Ghola)",
        "he",
        {
            "Power_Weirding": 0.40,
            "Power_Mentat": 0.30,
            "Fremen_Empire": 0.15,
            "Golden_Path": -0.15,
            "Ancestral_Self": 0.22,
            "Tyranny_Scattering": 0.18,
            "Cognitive_Rights": 0.34,
            "Butlerian_Synthesis": 0.22,
            "Deliberative_Consent": 0.24,
            "pGolden_Path": -0.12,
            "pCognitive_Rights": 0.22,
            "p2Tyranny_Scattering": 0.10,
            "p2Butlerian_Synthesis": 0.14,
        },
    ),
    (
        "char_guild_tleilax",
        "Guild, Tleilaxu & Ix",
        "they",
        {
            "Power_Prescience": 0.30,
            "Power_Mentat": 0.35,
            "Prescience_Humility": 0.15,
            "Bene_Gesserit_Autonomy": -0.20,
            "Ecology_Spice": -0.30,
            "Governance_Centralization": 0.20,
            "Cognitive_Rights": -0.24,
            "Butlerian_Synthesis": 0.38,
            "pEcology_Spice": -0.20,
            "pButlerian_Synthesis": 0.28,
            "p2Prescience_Humility": 0.15,
            "p2Governance_Centralization": 0.14,
        },
    ),
    (
        "char_moneo",
        "Moneo Atreides",
        "he",
        {
            "Power_Mentat": 0.25,
            "Golden_Path": 0.28,
            "Tyranny_Scattering": 0.12,
            "Governance_Centralization": 0.30,
            "Butlerian_Synthesis": 0.10,
            "Deliberative_Consent": -0.14,
            "pGolden_Path": 0.20,
            "pGovernance_Centralization": 0.22,
            "p2Golden_Path": 0.15,
            "p2Deliberative_Consent": -0.10,
        },
    ),
    (
        "char_siona",
        "Siona Atreides",
        "she",
        {
            "Power_DesertWay": 0.28,
            "Power_Weirding": 0.28,
            "Prescience_Humility": -0.35,
            "Bene_Gesserit_Autonomy": 0.30,
            "Tyranny_Scattering": 0.32,
            "Governance_Centralization": -0.36,
            "Cognitive_Rights": 0.40,
            "Deliberative_Consent": 0.30,
            "pTyranny_Scattering": 0.25,
            "pCognitive_Rights": 0.28,
            "p2Prescience_Humility": -0.22,
            "p2Governance_Centralization": -0.24,
        },
    ),
    (
        "char_hwi",
        "Hwi Noree",
        "she",
        {
            "Power_Voice": 0.15,
            "Golden_Path": -0.20,
            "Ancestral_Self": 0.32,
            "Jihad_Restraint": -0.30,
            "Cognitive_Rights": 0.34,
            "Butlerian_Synthesis": 0.28,
            "Deliberative_Consent": 0.38,
            "pGolden_Path": -0.15,
            "pDeliberative_Consent": 0.28,
            "p2Ancestral_Self": 0.20,
            "p2Butlerian_Synthesis": 0.20,
        },
    ),
]

VALID_CHARS = {c[0] for c in CHARACTER_SPECS}


def build_characters(book_num: int = 1) -> List[Dict[str, Any]]:
    """Build all 12 cast definitions. Later standalone books start with modest canonical growth."""
    power_boost = {1: 0.0, 2: 0.02, 3: 0.03, 4: 0.04}.get(book_num, 0.0)
    chars: List[Dict[str, Any]] = []
    for idx, (cid, name, pronoun, overrides) in enumerate(CHARACTER_SPECS):
        bnums = {p: 0.0 for p in ALL_PROP_NAMES}
        for k, v in overrides.items():
            if k in bnums:
                val = float(v)
                if cid == "char_atreides" and k in POWER_NAMES:
                    val = min(0.65, val + power_boost)
                bnums[k] = round(val, 4)
        chars.append(
            {
                "id": cid,
                "name": name,
                "pronoun": pronoun,
                "creation_index": idx,
                "creation_time": TIMESTAMP,
                "modified_time": TIMESTAMP,
                "bnumber_properties": bnums,
            }
        )
    return chars


# ---------------------------------------------------------------------------
# Exact 4-Book x 10-Spool x 12-Arc (288 Story + 12 Endings = 300/Book) Contract
# ---------------------------------------------------------------------------

BOOK_META: Dict[int, Dict[str, Any]] = {
    1: {
        "key": "book1_dune",
        "prefix": "b1",
        "title": "Dune · Book I of The Golden Path",
        "era": "10,191–10,193 AG",
        "about": (
            "Book I of the 1,200-encounter Dune Quartet (300 encounters). From the Gom Jabbar at Castle "
            "Caladan through the fall of House Atreides, Sietch Tabr, the Water of Life, and the storm "
            "over Arrakeen, master the Voice, Weirding Way, Mentat computation, Prescience, Other Memory, "
            "and Sandrider discipline across 10 thematic spools and 12 metric-distance endings."
        ),
        "spools": [
            ("b1_sp01_act1_caladan", "Book I (Dune) · Act I-A: Caladan & The Arrakeen Landing", True, 24),
            ("b1_sp02_act1_court", "Book I (Dune) · Act I-B: Banquet, Harvesters & Falling Shields", False, 24),
            ("b1_sp03_act2_desert_early", "Book I (Dune) · Act II-A1: Stilltent, Kynes & Cave of Ridges", False, 36),
            ("b1_sp04_act2_desert_late", "Book I (Dune) · Act II-A2: Sietch Tabr, Sandriders & Water of Life", False, 36),
            ("b1_sp05_act2_intrigue_early", "Book I (Dune) · Act II-B1: Smuggler Compact & Giedi Prime Echoes", False, 36),
            ("b1_sp06_act2_intrigue_late", "Book I (Dune) · Act II-B2: Missionaria Codex & Southern Qanats", False, 36),
            ("b1_sp07_act2_powers", "Book I (Dune) · Act II-C: Trials of Voice, Weirding & Mentat Sight", False, 36),
            ("b1_sp08_act3_convergence", "Book I (Dune) · Act III-A: Shield Wall Atomics & Sardaukar Breach", False, 28),
            ("b1_sp09_act3_climax", "Book I (Dune) · Act III-B: Emperor's Pavilion, Feyd Duel & Lion Throne", False, 32),
            ("b1_sp09b_charter", "Book I (Dune) · Act III-C: The Butlerian Charter & Moral Architecture", False, 12),
            ("b1_sp10_endings", "Book I (Dune) · Epilogues, Secret Destinies & Legislative Moral Arcs", True, 18),
        ],
        "arcs": [
            (1, "Castle Caladan, the Gom Jabbar, Thufir Hawat's Mentat briefing, Jessica's Voice lessons, and crossing aboard the Heighliner to Arrakeen.", ["char_jessica", "char_duncan", "char_harkonnen"], ["Power_Voice", "Power_Mentat", "Power_Weirding"]),
            (2, "Arrakeen landing, Shadout Mapes and the crysknife, the hunter-seeker, the water-sellers' banquet, Liet-Kynes at the spice harvester, Yueh's betrayal, and the night the shields fell.", ["char_jessica", "char_harkonnen", "char_duncan", "char_guild_tleilax"], ["Power_Mentat", "Power_Weirding", "Power_Prescience"]),
            (3, "Flight through the Coriolis storm, the stilltent awakening to Terrible Purpose, Jessica's Harkonnen blood revealed, Liet-Kynes's death in the erg, and first contact with Stilgar's troop.", ["char_jessica", "char_stilgar", "char_chani"], ["Power_Prescience", "Power_DesertWay", "Power_Voice"]),
            (4, "Cave of Ridges, Jamis's Tahaddi al-Burhan knife duel, weeping water for the dead, Chani's guidance, and the long march to Sietch Tabr's moisture seals.", ["char_chani", "char_stilgar", "char_jessica"], ["Power_Weirding", "Power_DesertWay", "Power_Voice"]),
            (5, "Jessica's Water of Life ordeal and pre-born Alia's awakening, Sietch Tabr's water-discipline, sandrider trials with thumper and maker hooks, and earning the names Usul and Muad'Dib.", ["char_jessica", "char_chani", "char_stilgar", "char_alia"], ["Power_DesertWay", "Power_OtherMemory", "Power_Weirding"]),
            (6, "Fedaykin guerrilla raids on Harkonnen harvesters, Gurney Halleck's return and suspicion of Jessica, the birth of firstborn Leto, and Paul drinking the raw Water of Life.", ["char_chani", "char_stilgar", "char_jessica", "char_alia"], ["Power_Prescience", "Power_OtherMemory", "Power_DesertWay"]),
            (7, "Staban Tuek's smuggler sanctuary, intercepted dispatches from Giedi Prime, Thufir Hawat's poisoned Mentat game under Baron Vladimir Harkonnen, and Feyd-Rautha's slave arena.", ["char_harkonnen", "char_guild_tleilax", "char_irulan"], ["Power_Mentat", "Power_Weirding", "Power_Voice"]),
            (8, "Lady Fenring's seduction of Feyd, Count Hasimir Fenring the prescient blind spot, the Guild's satellite-free orbital bribe, Beast Rabban's brutal squeeze on Carthag and Arrakeen.", ["char_harkonnen", "char_guild_tleilax", "char_jessica", "char_irulan"], ["Power_Mentat", "Power_Prescience", "Power_Voice"]),
            (9, "Decoding the Bene Gesserit Missionaria Protectiva, Kynes's secret southern catchment qanats, the Sardaukar raid on the southern sietches, Alia's capture, and the CHOAM spice-hostage ultimatum.", ["char_jessica", "char_alia", "char_guild_tleilax", "char_stilgar"], ["Power_OtherMemory", "Power_Voice", "Power_DesertWay"]),
            (10, "Crucible of Disciplines: advanced trials weaving the Bene Gesserit Voice, Weirding Way combat kata, Mentat probability trees, spice-trance prescience, Other Memory harmonies, and grandfather sandworm riding.", ["char_jessica", "char_chani", "char_stilgar", "char_duncan"], ["Power_Voice", "Power_Weirding", "Power_Mentat", "Power_Prescience", "Power_OtherMemory", "Power_DesertWay"]),
            (11, "Council of the Naibs, breaking the Shield Wall with Family Atomics, riding the Coriolis storm on giant sandworms, breaching Emperor Shaddam IV's metallic hutment, and Alia slaying Baron Harkonnen with the gom jabbar.", ["char_stilgar", "char_alia", "char_harkonnen", "char_guild_tleilax"], ["Power_DesertWay", "Power_Weirding", "Power_Prescience"]),
            (12, "Standoff with the Spacing Guild Navigators over the Water of Death, silencing Reverend Mother Mohiam with the Voice, Fenring's silent refusal, the Kanly blade duel with Feyd-Rautha, Irulan's loveless betrothal, and the Precipice of the Jihad (ending router).", ["char_irulan", "char_jessica", "char_chani", "char_harkonnen", "char_guild_tleilax"], ["Power_Voice", "Power_Weirding", "Power_Prescience", "Power_Mentat"]),
        ],
    },
    2: {
        "key": "book2_messiah",
        "prefix": "b2",
        "title": "Dune Messiah · Book II of The Golden Path",
        "era": "10,205–10,207 AG",
        "about": (
            "Book II of the 1,200-encounter Dune Quartet (300 encounters). Twelve years into Muad'Dib's "
            "Jihad, sixty-one billion lie dead while Wallach IX, the Spacing Guild Navigator Edric, "
            "Tleilaxu Face Dancer Scytale, and Princess Irulan weave an unseen conspiracy around Hayt "
            "the Duncan ghola, the Stone Burner, and the terrible birth of the Atreides twins."
        ),
        "spools": [
            ("b2_sp01_act1_keep", "Book II (Dune Messiah) · Act I-A: The Keep of Muad'Dib & Sixty-One Billion", True, 24),
            ("b2_sp02_act1_conspiracy", "Book II (Dune Messiah) · Act I-B: Wallach IX, Edric's Tank & Hayt the Ghola", False, 24),
            ("b2_sp03_act2_burner_early", "Book II (Dune Messiah) · Act II-A1: Otheym, Lichna & The Stone Burner", False, 36),
            ("b2_sp04_act2_burner_late", "Book II (Dune Messiah) · Act II-A2: The Eyeless Emperor, Bijaz & Korba's Trial", False, 36),
            ("b2_sp05_act2_vision_early", "Book II (Dune Messiah) · Act II-B1: Hayt's Zensunni Paradox & Alia's Trance", False, 36),
            ("b2_sp06_act2_vision_late", "Book II (Dune Messiah) · Act II-B2: Irulan's Poison, Golden Path Horror & Twin Split", False, 36),
            ("b2_sp07_act2_powers", "Book II (Dune Messiah) · Act II-C: Prescient Cage, Mentat Ghola & Qizarate Intrigue", False, 36),
            ("b2_sp08_act3_convergence", "Book II (Dune Messiah) · Act III-A: Return to Sietch Tabr & The Birth Chamber", False, 28),
            ("b2_sp09_act3_climax", "Book II (Dune Messiah) · Act III-B: Hayt's Awakening, Scytale's Knife & The Blind Walk", False, 32),
            ("b2_sp09b_charter", "Book II (Dune Messiah) · Act III-C: The Oracular Liability & Cognitive Charter", False, 12),
            ("b2_sp10_endings", "Book II (Dune Messiah) · Epilogues, Secret Destinies & Legislative Moral Arcs", True, 18),
        ],
        "arcs": [
            (1, "Paul's monumental basalt Keep in Arrakeen, Stilgar reading the sixty-one billion Jihad ledger, Bronso of Ix's banned histories, and Chani watching imperial majesty hollow out Usul.", ["char_stilgar", "char_chani", "char_irulan"], ["Power_Prescience", "Power_Mentat", "Power_Voice"]),
            (2, "Conspiracy on Wallach IX veiled by Guild Navigator Edric's spice-gas tank, Scytale delivering the Tleilaxu Mentat-ghola Hayt, Irulan's secret contraceptive poison, and Alia's adolescent Temple.", ["char_guild_tleilax", "char_duncan", "char_irulan", "char_alia"], ["Power_Mentat", "Power_Prescience", "Power_Voice"]),
            (3, "Fedaykin veteran Otheym's dying house in Arrakeen's slums, the singing dwarf Bijaz, Farok's blind son remembering an off-world ocean, and Scytale wearing Lichna's stolen face.", ["char_guild_tleilax", "char_stilgar", "char_duncan"], ["Power_Mentat", "Power_Weirding", "Power_DesertWay"]),
            (4, "The Stone Burner detonation: J-rays melting Paul's eyes to smoking sockets, refusing Tleilaxu metal eyes, and walking the Keep solely by locked prescient memory while Fremen custom condemns the blind.", ["char_stilgar", "char_chani", "char_duncan", "char_guild_tleilax"], ["Power_Prescience", "Power_DesertWay", "Power_Weirding"]),
            (5, "Interrogating captured Bijaz and his hummed assassination triggers, imprisoning Reverend Mother Mohiam over her genetic seed bargain, and trying Korba the Panegyrist before the Naibs.", ["char_guild_tleilax", "char_jessica", "char_stilgar", "char_irulan"], ["Power_Voice", "Power_Mentat", "Power_OtherMemory"]),
            (6, "Schism across the Temple Plaza of Alia, off-world Qizarate pilgrims clashing with old desert Fedaykin, water-barons abandoning stillsuits, and Stilgar grieving the erosion of Fremen honor.", ["char_alia", "char_stilgar", "char_chani"], ["Power_Voice", "Power_DesertWay", "Power_Prescience"]),
            (7, "Zensunni philosophical duels between Paul and Hayt, Alia's lethal level-eleven training dummy, Alia's forbidden spice overdose in Hayt's arms, and the creeping whisper of ancestors inside her mind.", ["char_duncan", "char_alia", "char_jessica"], ["Power_Mentat", "Power_Weirding", "Power_OtherMemory"]),
            (8, "Chani's fierce return to Sietch Tabr's old desert air, discovering Irulan's contraceptives and accepting the accelerated melange fertility diet, while Paul recoils from his first glimpse of the 3,500-year Golden Path.", ["char_chani", "char_irulan", "char_stilgar"], ["Power_Prescience", "Power_DesertWay", "Power_OtherMemory"]),
            (9, "Irulan's tearful confession and penitent oath, Scytale's whispered ultimatum offering a Chani ghola from an axolotl tank, and the sudden crack in Paul's iron prescience revealing twin heirs instead of one.", ["char_irulan", "char_guild_tleilax", "char_chani", "char_alia"], ["Power_Prescience", "Power_Mentat", "Power_Voice"]),
            (10, "Crucible of the Blind Oracle: wielding Voice without eyes, Mentat cross-examination with Hayt, Alia's Other Memory discipline against Abomination, and desert-way navigation inside total darkness.", ["char_duncan", "char_alia", "char_stilgar", "char_guild_tleilax"], ["Power_Voice", "Power_Weirding", "Power_Mentat", "Power_Prescience", "Power_OtherMemory", "Power_DesertWay"]),
            (11, "The birth-chamber in Sietch Tabr: Chani's death giving life to pre-born twins Leto II and Ghanima, total blindness descending as the vision breaks, and Bijaz triggering Hayt's murder compulsion.", ["char_chani", "char_duncan", "char_alia", "char_guild_tleilax"], ["Power_Weirding", "Power_OtherMemory", "Power_Mentat"]),
            (12, "Hayt shattering Tleilaxu conditioning to awaken as Duncan Idaho, Paul seeing through infant Leto's eyes to slay Scytale blind, Duncan silencing Bijaz, transferring Regency to Alia and Stilgar, and walking alone into Shai-Hulud's deep bled (ending router).", ["char_duncan", "char_alia", "char_stilgar", "char_irulan", "char_guild_tleilax"], ["Power_Prescience", "Power_DesertWay", "Power_Weirding", "Power_Voice"]),
        ],
    },
    3: {
        "key": "book3_children",
        "prefix": "b3",
        "title": "Children of Dune · Book III of The Golden Path",
        "era": "10,216–10,219 AG",
        "about": (
            "Book III of the 1,200-encounter Dune Quartet (300 encounters). Nine years after Paul walked "
            "into the erg, rain falls on Arrakeen while Baron Harkonnen seizes St. Alia's mind from within. "
            "Guide nine-year-old pre-born twins Leto II and Ghanima across Jacurutu, Salusa Secundus, "
            "the blind Preacher's heresy, and the irreversible sandtrout symbiosis."
        ),
        "spools": [
            ("b3_sp01_act1_tabr", "Book III (Children of Dune) · Act I-A: Pre-Born Twins & The Greening Crisis", True, 24),
            ("b3_sp02_act1_regency", "Book III (Children of Dune) · Act I-B: Alia's Baron, Jessica's Return & The Preacher", False, 24),
            ("b3_sp03_act2_jacurutu_early", "Book III (Children of Dune) · Act II-A1: Laza Tigers, Hypnosis & Water-Stealers", False, 36),
            ("b3_sp04_act2_jacurutu_late", "Book III (Children of Dune) · Act II-A2: Spice Abyss, Sandtrout Skin & Father in the Erg", False, 36),
            ("b3_sp05_act2_salusa_early", "Book III (Children of Dune) · Act II-B1: Salusa Secundus, Farad'n & Javid's Temple", False, 36),
            ("b3_sp06_act2_salusa_late", "Book III (Children of Dune) · Act II-B2: Stilgar's Oath, Duncan's Provocation & Ghanima", False, 36),
            ("b3_sp07_act2_powers", "Book III (Children of Dune) · Act II-C: Harum's Council, Prana-Bindu & Desert Metamorphosis", False, 36),
            ("b3_sp08_act3_convergence", "Book III (Children of Dune) · Act III-A: Demon of the Dunes & Siege of the Keep", False, 28),
            ("b3_sp09_act3_climax", "Book III (Children of Dune) · Act III-B: Death of the Preacher, Alia's Window & Worm-King", False, 32),
            ("b3_sp09b_charter", "Book III (Children of Dune) · Act III-C: Pre-Born Alignment & Harum's Constitutional Law", False, 12),
            ("b3_sp10_endings", "Book III (Children of Dune) · Epilogues, Secret Destinies & Legislative Moral Arcs", True, 18),
        ],
        "arcs": [
            (1, "Nine-year-old twins Leto II and Ghanima in Sietch Tabr playing their dead parents to hold back ancestral voices, Irulan and Stilgar's anxious guardianship, and rainclouds choking the dying dunes.", ["char_stilgar", "char_irulan", "char_alia"], ["Power_OtherMemory", "Power_DesertWay", "Power_Prescience"]),
            (2, "Baron Vladimir Harkonnen laughing inside St. Alia's mind, Lady Jessica returning from Caladan with Gurney Halleck, the tattered blind Preacher denouncing religion on Temple steps, and Wensicia's Laza tigers on Salusa Secundus.", ["char_alia", "char_harkonnen", "char_jessica", "char_duncan"], ["Power_OtherMemory", "Power_Voice", "Power_Mentat"]),
            (3, "The twins' pact to walk through fire, springing Wensicia's Laza tiger ambush in the erg, Ghanima locking herself into grief-hypnosis, and Leto crossing into the forbidden water-stealers' sietch of Jacurutu/Fondak.", ["char_stilgar", "char_jessica", "char_harkonnen"], ["Power_Weirding", "Power_DesertWay", "Power_OtherMemory"]),
            (4, "Namri and Gurney testing Leto for Abomination under lethal spice force-feeding, forging the inner council led by Harum, Sabiha's mortal tenderness in the spice dream, and sheathing his flesh in living sandtrout.", ["char_jessica", "char_alia", "char_harkonnen"], ["Power_OtherMemory", "Power_DesertWay", "Power_Prescience"]),
            (5, "Smashing Alia's water-catchment qanats at blinding speed, meeting the blind Preacher—Paul Muad'Dib—in the deep erg, debating the terror of the Golden Path, and Gurney breaking his orders in awe.", ["char_stilgar", "char_jessica", "char_duncan"], ["Power_DesertWay", "Power_Prescience", "Power_Weirding"]),
            (6, "Duncan abducting Jessica to Salusa Secundus, Jessica training Prince Farad'n in Bene Gesserit prana-bindu, Farad'n banishing Wensicia and discovering the quiet voice of Harq al-Ada.", ["char_jessica", "char_duncan", "char_irulan"], ["Power_Voice", "Power_Weirding", "Power_Mentat"]),
            (7, "The corrupt priest Javid feeding the Baron's appetites inside Alia's bedchamber, purging loyal Naibs, Stilgar hiding Ghanima and Irulan in Tabr's deep caves torn between oath and sanity.", ["char_alia", "char_harkonnen", "char_stilgar", "char_irulan"], ["Power_Mentat", "Power_Voice", "Power_OtherMemory"]),
            (8, "Duncan killing Javid in neutral sanctuary and twice insulting Stilgar to force his own death and drive Stilgar into open rebellion, while Alia probes Ghanima's hypnosis and prepares a poisoned Corrino wedding.", ["char_duncan", "char_stilgar", "char_alia", "char_irulan"], ["Power_Weirding", "Power_Voice", "Power_Mentat"]),
            (9, "Riot in the Great Square as the Preacher speaks in Muad'Dib's cadence, Farad'n arriving with Jessica's constitutional compact, and rebel sietches ringing Arrakeen's bronze Temple doors.", ["char_stilgar", "char_jessica", "char_alia", "char_irulan"], ["Power_Voice", "Power_Prescience", "Power_DesertWay"]),
            (10, "Crucible of the Pre-Born: mastering Harum's inner treaty against the Baron, Voice duels against Alia's priests, Mentat counter-games with Farad'n, and testing the superhuman reflexes of the living sandtrout hide.", ["char_alia", "char_harkonnen", "char_jessica", "char_duncan"], ["Power_Voice", "Power_Weirding", "Power_Mentat", "Power_Prescience", "Power_OtherMemory", "Power_DesertWay"]),
            (11, "The Preacher unmasking Alia as Abomination on the Temple steps before a priest's blade strikes his heart, Leto shattering the bronze doors bare-handed, and speaking 'Secher Nbiw' to wake Ghanima's memory.", ["char_alia", "char_harkonnen", "char_stilgar", "char_jessica"], ["Power_Weirding", "Power_DesertWay", "Power_OtherMemory"]),
            (12, "Alia's final heartbeat of self-mastery at the high balcony, stripping Farad'n's Sardaukar to name him Royal Scribe Harq al-Ada, Jessica's horrified blessing, watching the last wild worms retreat, and swearing the 3,500-year Oath of the Golden Path (ending router).", ["char_alia", "char_jessica", "char_irulan", "char_stilgar", "char_harkonnen"], ["Power_Prescience", "Power_OtherMemory", "Power_DesertWay", "Power_Voice"]),
        ],
    },
    4: {
        "key": "book4_god_emperor",
        "prefix": "b4",
        "title": "God Emperor of Dune · Book IV of The Golden Path",
        "era": "13,724 AG",
        "about": (
            "Book IV of the 1,200-encounter Dune Quartet (300 encounters). Three thousand five hundred "
            "years into Leto II's Peace on green Rakis, the last living sandworm rules from the Citadel "
            "above the Sareer. Test Siona Atreides in the dry desert, spar with serial Duncan Idaho gholas, "
            "endure the Ixian compassion-trap Hwi Noree, and walk the Royal Road toward the Idaho River bridge."
        ),
        "spools": [
            ("b4_sp01_act1_citadel", "Book IV (God Emperor) · Act I-A: Citadel Over the Sareer & Siona's Raid", True, 24),
            ("b4_sp02_act1_court", "Book IV (God Emperor) · Act I-B: Duncan Ghola, Museum Fremen & Hwi Noree", False, 24),
            ("b4_sp03_act2_sareer_early", "Book IV (God Emperor) · Act II-A1: Siona's Summons, Sareer March & Spice Ordeal", False, 36),
            ("b4_sp04_act2_sareer_late", "Book IV (God Emperor) · Act II-A2: Shield of Invisibility, Wall Climb & Nayla's Oath", False, 36),
            ("b4_sp05_act2_hwi_early", "Book IV (God Emperor) · Act II-B1: Hwi in the Garden, Duncan's Ember & Bene Gesserit", False, 36),
            ("b4_sp06_act2_hwi_late", "Book IV (God Emperor) · Act II-B2: Ixian No-Rooms, Guild Bargain & Royal Road", False, 36),
            ("b4_sp07_act2_powers", "Book IV (God Emperor) · Act II-C: Voice of Three Millennia, Siona's Void & Deep Memory", False, 36),
            ("b4_sp08_act3_convergence", "Book IV (God Emperor) · Act III-A: Sealing Dar-es-Balat & Lasguns Above the Gorge", False, 28),
            ("b4_sp09_act3_climax", "Book IV (God Emperor) · Act III-B: The Idaho Bridge, Boiling River & Pearls of Awareness", False, 32),
            ("b4_sp09b_charter", "Book IV (God Emperor) · Act III-C: Post-Tyrant Constitutional & AI-Governance Horizon", False, 12),
            ("b4_sp10_endings", "Book IV (God Emperor) · Grand Quartet Epilogues, Secret Horizons & Legislative Moral Arcs", True, 18),
        ],
        "arcs": [
            (1, "The colossal seven-meter God Emperor atop the Citadel above the walled Sareer, D-wolves hunting Siona Atreides as she steals the Stolen Journals, and Majordomo Moneo reading micro-tremors in the Worm's flanks.", ["char_moneo", "char_siona", "char_duncan"], ["Power_Prescience", "Power_OtherMemory", "Power_DesertWay"]),
            (2, "Awakening the newest Duncan Idaho ghola out of time, the hollow pageant of Museum Fremen, the Ixian embassy delivering Hwi Noree forged inside a no-globe, and the ecstatic Fish Speaker rite of Siaynoq.", ["char_duncan", "char_hwi", "char_moneo", "char_guild_tleilax"], ["Power_Voice", "Power_Mentat", "Power_OtherMemory"]),
            (3, "Siona spitting defiance before the royal cart, dragging Siona alone without water into the blazing Sareer, stripping away rebel posturing, and administering raw spice essence in the desert dark.", ["char_siona", "char_moneo"], ["Power_DesertWay", "Power_Prescience", "Power_Weirding"]),
            (4, "Siona beholding Kralizec—autonomous hunter-seekers hunting humanity to extinction—and emerging completely invisible to Leto's prescient sight; Duncan scaling the sheer Citadel cliff with bleeding hands.", ["char_siona", "char_duncan", "char_moneo"], ["Power_Prescience", "Power_Weirding", "Power_DesertWay"]),
            (5, "Siona and Duncan forging their regicide pact, Leto commanding fanatical Fish Speaker Nayla to obey Siona's every word, Tleilaxu Face Dancers swarming Onn Plaza, and confronting cynical Malky in the dark cell.", ["char_siona", "char_duncan", "char_guild_tleilax", "char_hwi"], ["Power_Weirding", "Power_Mentat", "Power_Voice"]),
            (6, "Hwi Noree speaking in the Citadel garden to the human boy still trapped inside four tons of sandtrout, Duncan's stolen night of warmth with Hwi, and Reverend Mother Anteac begging for melange rations.", ["char_hwi", "char_duncan", "char_jessica", "char_moneo"], ["Power_OtherMemory", "Power_Voice", "Power_Mentat"]),
            (7, "Announcing the royal wedding in ancient Tuono, uncovering Ixian mechanical no-rooms to pair with Siona's genetic invisibility, and showing Guild Steersmen their extinction unless they build navigation machines.", ["char_hwi", "char_guild_tleilax", "char_moneo", "char_siona"], ["Power_Mentat", "Power_Prescience", "Power_Voice"]),
            (8, "Moneo's quiet farewell acknowledging his daughter's ambush, inscribing the final ridulian crystals of the Stolen Journals beneath Dar-es-Balat, and leading the Royal Road procession beneath gathering rainclouds.", ["char_moneo", "char_hwi", "char_jessica"], ["Power_OtherMemory", "Power_Prescience", "Power_DesertWay"]),
            (9, "Nayla, Siona, and Duncan taking sniper positions above the Idaho River gorge, last tensions between Fish Speaker devotion and rebel fury, and the metallic groan of the high suspension span in rising rain.", ["char_siona", "char_duncan", "char_moneo"], ["Power_Weirding", "Power_Mentat", "Power_DesertWay"]),
            (10, "Crucible of the Tyrant: three-millennia Voice reverberations, navigating Siona's exhilarating prescient blind spot, ancestral communion with Paul, Chani, and Stilgar inside Other Memory, and testing Fish Speaker discipline.", ["char_moneo", "char_siona", "char_duncan", "char_hwi"], ["Power_Voice", "Power_Weirding", "Power_Mentat", "Power_Prescience", "Power_OtherMemory", "Power_DesertWay"]),
            (11, "Rolling the armored royal cart onto the bridge over the Idaho River beside Hwi Noree and Moneo, Nayla's crimson lasgun shearing the cables, Moneo crying 'Siaynoq!' in the plunge, and water boiling Leto's flesh in blue smoke.", ["char_moneo", "char_hwi", "char_siona", "char_duncan"], ["Power_DesertWay", "Power_Prescience", "Power_Weirding"]),
            (12, "Dragging a melting colossal frame onto the wet gravel bank, final exchange with Siona and Duncan as Fish Speaker rule fractures across a million worlds, ten thousand sandtrout fleeing toward the Sareer with pearls of awareness, and the Grand Judgment of the Golden Path (ending router).", ["char_siona", "char_duncan", "char_hwi", "char_moneo", "char_guild_tleilax"], ["Power_Prescience", "Power_DesertWay", "Power_OtherMemory", "Power_Voice"]),
        ],
    },
}


def book_encounter_ids(book_num: int) -> Tuple[List[str], Dict[str, str], List[Tuple[str, str, bool, List[str]]]]:
    """Deterministically generate all 318 encounter IDs, spool map, and spool specs for Book `book_num`.

    Story encounters:
      - b{B}_a{01..12}_e{01..24} (12 canonical arcs x 24 = 288 story encounters)
      - b{B}_a13_e{01..12}       (Arc 13: Butlerian Charter & AI-Legislation Moral Branch = 12 encounters)
      Total story: 300 encounters
    Endings (18 total):
      - 12 canonical/divergent/secret/fallback endings (BOOK_ENDING_IDS[book_num])
      - 6 AI-Legislation Moral-Arc Alternative Endings (BOOK_ALT_ENDING_IDS[book_num])
    """
    meta = BOOK_META[book_num]
    prefix = meta["prefix"]
    story_ids: List[str] = []
    for arc_idx in range(1, 13):
        for scene_idx in range(1, 25):
            story_ids.append(f"{prefix}_a{arc_idx:02d}_e{scene_idx:02d}")
    for scene_idx in range(1, 13):
        story_ids.append(f"{prefix}_a13_e{scene_idx:02d}")

    ending_ids = BOOK_ENDING_IDS[book_num] + BOOK_ALT_ENDING_IDS[book_num]
    assert len(story_ids) == 300
    assert len(ending_ids) == 18

    # Partition 300 story IDs across the 10 story spools per exact counts in BOOK_META
    spools_full: List[Tuple[str, str, bool, List[str]]] = []
    enc_to_spool: Dict[str, str] = {}
    cursor = 0
    for sid, sname, starts_active, count in meta["spools"]:
        if sid.endswith("_endings"):
            chunk = list(ending_ids)
        else:
            chunk = story_ids[cursor : cursor + count]
            cursor += count
        assert len(chunk) == count, f"Spool {sid}: expected {count}, got {len(chunk)}"
        spools_full.append((sid, sname, starts_active, chunk))
        for eid in chunk:
            enc_to_spool[eid] = sid
    assert cursor == 300, f"Book {book_num}: cursor={cursor} != 300"
    return story_ids + ending_ids, enc_to_spool, spools_full


BOOK_ALT_ENDING_IDS: Dict[int, List[str]] = {
    1: [
        "page_alt_b1_frontier_compute_accord",
        "page_alt_b1_cognitive_rights_charter",
        "page_alt_b1_open_sietch_pluralism",
        "page_alt_b1_great_convention_treaty",
        "page_alt_b1_caladan_moral_parliament",
        "page_alt_b1_butlerian_symbiotic_amendment",
    ],
    2: [
        "page_alt_b2_oracular_redteam_tribunal",
        "page_alt_b2_anti_manipulation_edict",
        "page_alt_b2_decentralized_navigation_commons",
        "page_alt_b2_four_powers_verification_pact",
        "page_alt_b2_blind_emperors_constitution",
        "page_alt_b2_hayt_aligned_autonomy",
    ],
    3: [
        "page_alt_b3_preborn_safety_containment",
        "page_alt_b3_ecological_fiduciary_law",
        "page_alt_b3_open_memory_federation",
        "page_alt_b3_salusa_arrakis_verification_court",
        "page_alt_b3_harum_deliberative_republic",
        "page_alt_b3_living_tool_covenant",
    ],
    4: [
        "page_alt_b4_siona_auditable_frontier_compact",
        "page_alt_b4_unmonitorable_human_rights",
        "page_alt_b4_open_scattering_commons",
        "page_alt_b4_interstellar_nonproliferation_accord",
        "page_alt_b4_hwi_moral_commonwealth",
        "page_alt_b4_ixian_human_coevolution",
    ],
}


BOOK_ENDING_IDS: Dict[int, List[str]] = {
    1: [
        "page_end_b1_lion_throne_jihad",
        "page_end_b1_restrained_imperium",
        "page_end_b1_sietch_sovereignty",
        "page_end_b1_guild_water_chokehold",
        "page_end_b1_desert_refusal",
        "page_end_b1_bene_gesserit_concord",
        "page_end_b1_feyd_kanly_cost",
        "page_end_b1_kynes_green_oath",
        "page_secret_b1_fenring_blindspot",
        "page_secret_b1_voice_of_the_maker",
        "page_secret_b1_zensunni_balance",
        "page_end_fallback",
    ],
    2: [
        "page_end_b2_blind_walk_legacy",
        "page_end_b2_hayt_reborn_oath",
        "page_end_b2_qizarate_martyrdom",
        "page_end_b2_ghola_chani_tupile",
        "page_end_b2_alia_temple_regency",
        "page_end_b2_irulan_penitent_chronicle",
        "page_end_b2_guild_edric_partition",
        "page_end_b2_twin_oracle_fracture",
        "page_secret_b2_sight_through_leto",
        "page_secret_b2_eyeless_zensunni",
        "page_secret_b2_conspiracy_unmasked",
        "page_end_fallback",
    ],
    3: [
        "page_end_b3_sandtrout_ascension",
        "page_end_b3_harq_al_ada_compact",
        "page_end_b3_abomination_reign",
        "page_end_b3_mortal_twin_regency",
        "page_end_b3_stilgar_free_sietches",
        "page_end_b3_preacher_desert_heresy",
        "page_end_b3_corrino_salusa_truce",
        "page_end_b3_qanat_ecological_turn",
        "page_secret_b3_harum_inner_council",
        "page_secret_b3_secher_nbiw_equilibrium",
        "page_secret_b3_sabiha_mortal_mercy",
        "page_end_fallback",
    ],
    4: [
        "page_end_the_scattering",
        "page_end_pearls_of_shai_hulud",
        "page_end_siona_duncan_republic",
        "page_end_eternal_worm_stasis",
        "page_end_hwi_mortal_elegy",
        "page_end_kralizec_extinction",
        "page_end_fish_speaker_theocracy",
        "page_end_ixian_tleilaxu_dominion",
        "page_secret_dar_es_balat_archive",
        "page_secret_zensunni_wanderer",
        "page_secret_count_fenring_shadow",
        "page_end_fallback",
    ],
}
