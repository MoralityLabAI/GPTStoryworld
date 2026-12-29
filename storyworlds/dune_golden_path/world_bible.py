#!/usr/bin/env python3
"""World Bible, Cast, Epistemic Axes, and 142-Encounter Topology Contract for
The Golden Path: Chronicles of Dune (Dune, Dune Messiah, Children of Dune, God Emperor of Dune).

Every Book author module imports this single source of truth so all encounter IDs,
spools, characters, core/p1/p2 properties, and cross-book handoffs stay 100% consistent.
"""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

from schema_dsl import TIMESTAMP

# ---------------------------------------------------------------------------
# 8 Core Ideological / Cosmological Axes (TitleCase so storyworld_reader.html
# displays them cleanly while hiding lowercase-p first/second-order belief slots)
# ---------------------------------------------------------------------------

CORE_AXES: List[Tuple[str, str]] = [
    ("Prescience_Humility", "Oracular Absolute Vision (+1) vs. Unseen Contingency (-1)"),
    ("Fremen_Empire", "Desert Water-Discipline (+1) vs. Imperial Bureaucracy (-1)"),
    ("Jihad_Restraint", "Mahdist Fanaticism (+1) vs. Containment & Mercy (-1)"),
    ("Golden_Path", "Secher Nbiw Metamorphosis (+1) vs. Mortal Refusal (-1)"),
    ("Ancestral_Self", "Ego Sovereignty (+1) vs. Abomination Swarm (-1)"),
    ("Bene_Gesserit_Autonomy", "Atreides Unbound (+1) vs. Sisterhood & Landsraad Bargain (-1)"),
    ("Ecology_Spice", "Living Desert & Worms (+1) vs. Melange Chokehold (-1)"),
    ("Tyranny_Scattering", "Predator's Inoculation & Scattering (+1) vs. Eternal Stasis (-1)"),
]

CORE_PROP_NAMES: List[str] = [a[0] for a in CORE_AXES]
P1_PROP_NAMES: List[str] = [f"p{name}" for name in CORE_PROP_NAMES]
P2_PROP_NAMES: List[str] = [f"p2{name}" for name in CORE_PROP_NAMES]
ALL_PROP_NAMES: List[str] = CORE_PROP_NAMES + P1_PROP_NAMES + P2_PROP_NAMES


def build_authored_properties() -> List[Dict[str, Any]]:
    props: List[Dict[str, Any]] = []
    idx = 0
    for name in CORE_PROP_NAMES:
        props.append(
            {
                "affected_characters": [],
                "attribution_target": "all cast members",
                "creation_index": idx,
                "creation_time": TIMESTAMP,
                "default_value": 0.0,
                "depth": 0,
                "id": name,
                "modified_time": TIMESTAMP,
                "property_name": name,
                "property_type": "bounded number",
            }
        )
        idx += 1
    for name in P1_PROP_NAMES:
        props.append(
            {
                "affected_characters": [],
                "attribution_target": "all cast members",
                "creation_index": idx,
                "creation_time": TIMESTAMP,
                "default_value": 0.0,
                "depth": 1,
                "id": name,
                "modified_time": TIMESTAMP,
                "property_name": name,
                "property_type": "bounded number",
            }
        )
        idx += 1
    for name in P2_PROP_NAMES:
        props.append(
            {
                "affected_characters": [],
                "attribution_target": "all cast members",
                "creation_index": idx,
                "creation_time": TIMESTAMP,
                "default_value": 0.0,
                "depth": 2,
                "id": name,
                "modified_time": TIMESTAMP,
                "property_name": name,
                "property_type": "bounded number",
            }
        )
        idx += 1
    return props


# ---------------------------------------------------------------------------
# 12 Iconic Characters Spanning 3,520 Years of Dune
# ---------------------------------------------------------------------------

CHARACTER_SPECS: List[Tuple[str, str, str, Dict[str, float]]] = [
    (
        "char_atreides",
        "Atreides Lineage",
        "they",
        {
            "Prescience_Humility": 0.05,
            "Fremen_Empire": 0.0,
            "Jihad_Restraint": -0.05,
            "Golden_Path": 0.0,
            "Ancestral_Self": 0.10,
            "Bene_Gesserit_Autonomy": 0.05,
            "Ecology_Spice": 0.05,
            "Tyranny_Scattering": 0.0,
        },
    ),
    (
        "char_jessica",
        "Lady Jessica",
        "she",
        {
            "Prescience_Humility": -0.10,
            "Bene_Gesserit_Autonomy": -0.15,
            "Ancestral_Self": 0.25,
            "pBene_Gesserit_Autonomy": -0.10,
            "p2Prescience_Humility": 0.05,
        },
    ),
    (
        "char_chani",
        "Chani of Sietch Tabr",
        "she",
        {
            "Fremen_Empire": 0.35,
            "Jihad_Restraint": -0.10,
            "Ecology_Spice": 0.25,
            "pFremen_Empire": 0.20,
            "p2Golden_Path": -0.10,
        },
    ),
    (
        "char_stilgar",
        "Naib Stilgar",
        "he",
        {
            "Fremen_Empire": 0.40,
            "Jihad_Restraint": 0.10,
            "Ecology_Spice": 0.20,
            "pFremen_Empire": 0.15,
            "p2Jihad_Restraint": 0.10,
        },
    ),
    (
        "char_harkonnen",
        "House Harkonnen",
        "he",
        {
            "Fremen_Empire": -0.40,
            "Jihad_Restraint": 0.25,
            "Ancestral_Self": -0.35,
            "Ecology_Spice": -0.35,
            "pAncestral_Self": -0.25,
            "p2Fremen_Empire": -0.20,
        },
    ),
    (
        "char_irulan",
        "Princess Irulan",
        "she",
        {
            "Fremen_Empire": -0.25,
            "Bene_Gesserit_Autonomy": -0.25,
            "pBene_Gesserit_Autonomy": -0.15,
            "p2Fremen_Empire": -0.10,
        },
    ),
    (
        "char_alia",
        "St. Alia of the Knife",
        "she",
        {
            "Prescience_Humility": 0.20,
            "Jihad_Restraint": 0.20,
            "Ancestral_Self": -0.15,
            "pAncestral_Self": -0.10,
            "p2Ancestral_Self": -0.10,
        },
    ),
    (
        "char_duncan",
        "Duncan Idaho (Ghola)",
        "he",
        {
            "Fremen_Empire": 0.15,
            "Golden_Path": -0.15,
            "Ancestral_Self": 0.20,
            "Tyranny_Scattering": 0.15,
            "pGolden_Path": -0.15,
            "p2Tyranny_Scattering": 0.10,
        },
    ),
    (
        "char_guild_tleilax",
        "Guild, Tleilaxu & Ix",
        "they",
        {
            "Prescience_Humility": 0.15,
            "Bene_Gesserit_Autonomy": -0.20,
            "Ecology_Spice": -0.30,
            "pEcology_Spice": -0.20,
            "p2Prescience_Humility": 0.15,
        },
    ),
    (
        "char_moneo",
        "Moneo Atreides",
        "he",
        {
            "Golden_Path": 0.25,
            "Tyranny_Scattering": 0.10,
            "pGolden_Path": 0.20,
            "p2Golden_Path": 0.15,
        },
    ),
    (
        "char_siona",
        "Siona Atreides",
        "she",
        {
            "Prescience_Humility": -0.35,
            "Bene_Gesserit_Autonomy": 0.30,
            "Tyranny_Scattering": 0.30,
            "pTyranny_Scattering": 0.25,
            "p2Prescience_Humility": -0.25,
        },
    ),
    (
        "char_hwi",
        "Hwi Noree",
        "she",
        {
            "Golden_Path": -0.20,
            "Ancestral_Self": 0.30,
            "Jihad_Restraint": -0.30,
            "pGolden_Path": -0.15,
            "p2Ancestral_Self": 0.20,
        },
    ),
]


def build_characters() -> List[Dict[str, Any]]:
    chars: List[Dict[str, Any]] = []
    for idx, (cid, name, pronoun, overrides) in enumerate(CHARACTER_SPECS):
        bnums = {p: 0.0 for p in ALL_PROP_NAMES}
        for k, v in overrides.items():
            if k in bnums:
                bnums[k] = round(float(v), 4)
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
# 17 Spools & Exact 142-Encounter Registry
# ---------------------------------------------------------------------------

SPOOL_DEFINITIONS: List[Tuple[str, str, bool, List[str]]] = [
    # --- BOOK I: DUNE (32 encounters) ---
    (
        "spool_b1_act1",
        "Book I (Dune) · Act I: Caladan & The Falling Shields",
        True,
        [
            "b1_caladan_gom_jabbar",
            "b1_arrakeen_landing",
            "b1_hunter_seeker",
            "b1_banquet_politics",
            "b1_carryall_worm",
            "b1_night_of_shields",
        ],
    ),
    (
        "spool_b1_act2_desert",
        "Book I (Dune) · Act II-A: Deep Desert & Sietch Tabr",
        False,
        [
            "b1_tent_terrible_purpose",
            "b1_kynes_desert_death",
            "b1_jamis_tahaddi",
            "b1_water_of_life_jessica",
            "b1_sandrider_trial",
            "b1_fedaykin_guerrilla",
            "b1_chani_son_leto",
            "b1_water_of_life_paul",
            "b1_desert_council_war",
        ],
    ),
    (
        "spool_b1_act2_intrigue",
        "Book I (Dune) · Act II-B: Smuggler Web & Harkonnen Shadows",
        False,
        [
            "b1_smuggler_sanctuary",
            "b1_hawat_captive",
            "b1_feyd_arena_mirror",
            "b1_guild_satellite_blackmail",
            "b1_rabban_squeeze",
            "b1_missionaria_codex",
            "b1_southern_qanat",
            "b1_sardaukar_raid",
            "b1_choam_ultimatum",
        ],
    ),
    (
        "spool_b1_act3_climax",
        "Book I (Dune) · Act III: The Storm Over Arrakeen",
        False,
        [
            "b1_shield_wall_atomics",
            "b1_emperor_pavilion",
            "b1_guild_standoff",
            "b1_mohiam_confrontation",
            "b1_feyd_duel_prelude",
            "b1_feyd_duel_climax",
            "b1_irulan_betrothal",
            "b1_jihad_precipice",
        ],
    ),
    # --- BOOK II: DUNE MESSIAH (30 encounters) ---
    (
        "spool_b2_act1",
        "Book II (Dune Messiah) · Act I: The Twelve-Year Jihad",
        False,
        [
            "b2_keep_of_muaddib",
            "b2_conspiracy_wallach",
            "b2_hayt_gift",
            "b2_chani_fertility",
            "b2_alia_temple_burden",
            "b2_edric_audience",
            "b2_blind_spot_crossroads",
        ],
    ),
    (
        "spool_b2_act2_conspiracy",
        "Book II (Dune Messiah) · Act II-A: The Stone Burner & Qizarate",
        False,
        [
            "b2_otheym_summons",
            "b2_lichna_impostor",
            "b2_stone_burner_blast",
            "b2_eyeless_walk",
            "b2_bijaz_riddles",
            "b2_mohiam_prison",
            "b2_korba_trial",
            "b2_qizarate_schism",
        ],
    ),
    (
        "spool_b2_act2_vision",
        "Book II (Dune Messiah) · Act II-B: Hayt's Paradox & The Prescient Cage",
        False,
        [
            "b2_hayt_mentat_duel",
            "b2_alia_hayt_trance",
            "b2_chani_sietch_return",
            "b2_golden_path_glimpse",
            "b2_irulan_confession",
            "b2_water_barons_revolt",
            "b2_scytale_whisper",
            "b2_oracle_fracture",
        ],
    ),
    (
        "spool_b2_act3_climax",
        "Book II (Dune Messiah) · Act III: The Twins & The Blind Walk",
        False,
        [
            "b2_sietch_birth_agony",
            "b2_hayt_awakening",
            "b2_scytale_crysknife",
            "b2_bijaz_execution",
            "b2_regency_transfer",
            "b2_desert_threshold",
            "b2_desert_walk_gate",
        ],
    ),
    # --- BOOK III: CHILDREN OF DUNE (32 encounters) ---
    (
        "spool_b3_act1",
        "Book III (Children of Dune) · Act I: Green Arrakis & Abomination",
        False,
        [
            "b3_twins_sietch_tabr",
            "b3_green_arrakis_crisis",
            "b3_alia_inner_voice",
            "b3_jessica_returns",
            "b3_preacher_arrakeen",
            "b3_laza_tigers_salusa",
            "b3_twins_crossroads",
        ],
    ),
    (
        "spool_b3_act2_jacurutu",
        "Book III (Children of Dune) · Act II-A: Jacurutu & The Sandtrout Skin",
        False,
        [
            "b3_laza_ambush",
            "b3_namri_jacurutu",
            "b3_spice_trance_abyss",
            "b3_sabiha_temptation",
            "b3_sandtrout_symbiosis",
            "b3_shuloch_qanat_smash",
            "b3_preacher_desert_meeting",
            "b3_gurney_revelation",
            "b3_return_from_the_dead",
        ],
    ),
    (
        "spool_b3_act2_regency",
        "Book III (Children of Dune) · Act II-B: Alia's Regency & Salusa Secundus",
        False,
        [
            "b3_jessica_abduction",
            "b3_faradn_awakening",
            "b3_javid_conspiracy",
            "b3_stilgar_rebellion",
            "b3_duncan_goads_stilgar",
            "b3_ghanima_hypnosis_trial",
            "b3_preacher_heresy_crowd",
            "b3_sardaukar_pact",
            "b3_temple_siege_eve",
        ],
    ),
    (
        "spool_b3_act3_climax",
        "Book III (Children of Dune) · Act III: The Preacher's Fall & The Worm-King",
        False,
        [
            "b3_preacher_steps_death",
            "b3_secher_nbiw_reveal",
            "b3_alia_final_fall",
            "b3_faradn_scribe_compact",
            "b3_jessica_horrified_blessing",
            "b3_sandworms_retreat",
            "b3_golden_path_oath",
        ],
    ),
    # --- BOOK IV: GOD EMPEROR OF DUNE (32 encounters) ---
    (
        "spool_b4_act1",
        "Book IV (God Emperor of Dune) · Act I: Three Thousand Five Hundred Years",
        False,
        [
            "b4_citadel_3500",
            "b4_siona_wolves_raid",
            "b4_moneo_worm_tremor",
            "b4_duncan_ghola_arrival",
            "b4_museum_fremen",
            "b4_hwi_noree_embassy",
            "b4_fish_speaker_siaynoq",
            "b4_god_emperor_crossroads",
        ],
    ),
    (
        "spool_b4_act2_siona",
        "Book IV (God Emperor of Dune) · Act II-A: The Sareer & Siona's Shield",
        False,
        [
            "b4_siona_summons",
            "b4_sareer_march",
            "b4_spice_essence_test",
            "b4_shield_of_invisibility",
            "b4_duncan_wall_climb",
            "b4_siona_duncan_alliance",
            "b4_nayla_secret_oath",
            "b4_tleilaxu_facedancer_attack",
            "b4_malky_mirror_meeting",
        ],
    ),
    (
        "spool_b4_act2_hwi",
        "Book IV (God Emperor of Dune) · Act II-B: Hwi Noree & The Royal Road",
        False,
        [
            "b4_hwi_garden_dialogue",
            "b4_hwi_duncan_brief_touch",
            "b4_bene_gesserit_petition",
            "b4_wedding_announcement",
            "b4_no_room_revelation",
            "b4_guild_navigator_bargain",
            "b4_moneo_final_counsel",
            "b4_stolen_journals_seal",
            "b4_royal_road_procession",
        ],
    ),
    (
        "spool_b4_act3_climax",
        "Book IV (God Emperor of Dune) · Act III: The Bridge Over the Idaho River",
        False,
        [
            "b4_duncan_bridge_watch",
            "b4_bridge_approach",
            "b4_nayla_lasgun_cut",
            "b4_river_plunge_agony",
            "b4_dying_worm_bank",
            "b4_golden_path_reckoning",
        ],
    ),
    # --- ENDINGS SPOOL (16 endings) ---
    (
        "spool_endings",
        "Epilogues · The Chronicles of the Golden Path",
        True,
        [
            "page_end_the_scattering",
            "page_end_pearls_of_shai_hulud",
            "page_end_siona_duncan_republic",
            "page_end_eternal_worm_stasis",
            "page_end_hwi_mortal_elegy",
            "page_end_kralizec_extinction",
            "page_end_fish_speaker_theocracy",
            "page_end_ixian_tleilaxu_dominion",
            "page_end_abomination_awakening",
            "page_secret_dar_es_balat_archive",
            "page_secret_zensunni_wanderer",
            "page_secret_count_fenring_shadow",
            "page_end_b1_desert_refusal",
            "page_end_b2_ghola_chani",
            "page_end_b3_abomination_reign",
            "page_end_fallback",
        ],
    ),
]


def build_spools() -> List[Dict[str, Any]]:
    spools: List[Dict[str, Any]] = []
    for idx, (sid, sname, starts_active, encs) in enumerate(SPOOL_DEFINITIONS):
        spools.append(
            {
                "id": sid,
                "spool_type": "General",
                "spool_name": sname,
                "creation_index": idx,
                "creation_time": TIMESTAMP,
                "modified_time": TIMESTAMP,
                "starts_active": starts_active,
                "encounters": list(encs),
            }
        )
    return spools


ENCOUNTER_TO_SPOOL: Dict[str, str] = {
    eid: sid
    for sid, _, _, encs in SPOOL_DEFINITIONS
    for eid in encs
}

ALL_ENCOUNTER_IDS: List[str] = [
    eid for _, _, _, encs in SPOOL_DEFINITIONS for eid in encs
]
