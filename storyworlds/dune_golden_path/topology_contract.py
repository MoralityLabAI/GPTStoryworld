#!/usr/bin/env python3
"""Authoritative forward DAG topology contract for all 142 encounters of
The Golden Path: Chronicles of Dune.

Each non-ending encounter maps to a list of allowed forward next-encounter IDs
used across its 4 options x 3 reactions. Validated for:
  - 0 cycles (strictly forward DAG)
  - 100% reachability of all 142 encounters from b1_caladan_gom_jabbar
  - Exact Book I -> Book II -> Book III -> Book IV -> Endings progression
"""

from __future__ import annotations

from typing import Dict, List

from world_bible import ALL_ENCOUNTER_IDS

TOPOLOGY: Dict[str, List[str]] = {
    # ================= BOOK I: DUNE (32 encounters) =================
    # Act I
    "b1_caladan_gom_jabbar": ["b1_arrakeen_landing"],
    "b1_arrakeen_landing": ["b1_hunter_seeker", "b1_banquet_politics"],
    "b1_hunter_seeker": ["b1_banquet_politics", "b1_carryall_worm"],
    "b1_banquet_politics": ["b1_carryall_worm", "b1_night_of_shields"],
    "b1_carryall_worm": ["b1_night_of_shields"],
    "b1_night_of_shields": ["b1_tent_terrible_purpose", "b1_smuggler_sanctuary"],
    # Act II-A: Deep Desert
    "b1_tent_terrible_purpose": ["b1_kynes_desert_death", "b1_jamis_tahaddi"],
    "b1_kynes_desert_death": ["b1_water_of_life_jessica", "b1_sandrider_trial", "b1_missionaria_codex"],
    "b1_jamis_tahaddi": ["b1_water_of_life_jessica", "b1_sandrider_trial"],
    "b1_water_of_life_jessica": ["b1_fedaykin_guerrilla", "b1_chani_son_leto", "b1_southern_qanat"],
    "b1_sandrider_trial": ["b1_fedaykin_guerrilla", "b1_chani_son_leto"],
    "b1_fedaykin_guerrilla": ["b1_water_of_life_paul", "b1_desert_council_war"],
    "b1_chani_son_leto": ["b1_water_of_life_paul", "b1_desert_council_war", "b1_sardaukar_raid"],
    "b1_water_of_life_paul": ["b1_shield_wall_atomics", "b1_emperor_pavilion"],
    "b1_desert_council_war": ["b1_shield_wall_atomics", "b1_emperor_pavilion"],
    # Act II-B: Smuggler Web & Harkonnen Shadows
    "b1_smuggler_sanctuary": ["b1_hawat_captive", "b1_feyd_arena_mirror"],
    "b1_hawat_captive": ["b1_guild_satellite_blackmail", "b1_rabban_squeeze", "b1_missionaria_codex"],
    "b1_feyd_arena_mirror": ["b1_guild_satellite_blackmail", "b1_rabban_squeeze", "b1_missionaria_codex"],
    "b1_guild_satellite_blackmail": ["b1_southern_qanat", "b1_sardaukar_raid", "b1_fedaykin_guerrilla"],
    "b1_rabban_squeeze": ["b1_southern_qanat", "b1_sardaukar_raid"],
    "b1_missionaria_codex": ["b1_southern_qanat", "b1_sardaukar_raid", "b1_water_of_life_paul"],
    "b1_southern_qanat": ["b1_choam_ultimatum", "b1_water_of_life_paul"],
    "b1_sardaukar_raid": ["b1_choam_ultimatum", "b1_desert_council_war"],
    "b1_choam_ultimatum": ["b1_shield_wall_atomics", "b1_emperor_pavilion"],
    # Act III: Storm Over Arrakeen
    "b1_shield_wall_atomics": ["b1_emperor_pavilion", "b1_guild_standoff"],
    "b1_emperor_pavilion": ["b1_guild_standoff", "b1_mohiam_confrontation"],
    "b1_guild_standoff": ["b1_feyd_duel_prelude", "b1_feyd_duel_climax"],
    "b1_mohiam_confrontation": ["b1_feyd_duel_prelude", "b1_feyd_duel_climax"],
    "b1_feyd_duel_prelude": ["b1_feyd_duel_climax"],
    "b1_feyd_duel_climax": ["b1_irulan_betrothal", "b1_jihad_precipice"],
    "b1_irulan_betrothal": ["b1_jihad_precipice"],
    "b1_jihad_precipice": ["b2_keep_of_muaddib", "page_end_b1_desert_refusal"],

    # ================= BOOK II: DUNE MESSIAH (30 encounters) =================
    # Act I
    "b2_keep_of_muaddib": ["b2_conspiracy_wallach", "b2_hayt_gift"],
    "b2_conspiracy_wallach": ["b2_chani_fertility", "b2_alia_temple_burden", "b2_edric_audience"],
    "b2_hayt_gift": ["b2_chani_fertility", "b2_alia_temple_burden", "b2_edric_audience"],
    "b2_chani_fertility": ["b2_blind_spot_crossroads"],
    "b2_alia_temple_burden": ["b2_blind_spot_crossroads"],
    "b2_edric_audience": ["b2_blind_spot_crossroads"],
    "b2_blind_spot_crossroads": ["b2_otheym_summons", "b2_hayt_mentat_duel"],
    # Act II-A: Conspiracy & Stone Burner
    "b2_otheym_summons": ["b2_lichna_impostor", "b2_stone_burner_blast"],
    "b2_lichna_impostor": ["b2_stone_burner_blast"],
    "b2_stone_burner_blast": ["b2_eyeless_walk", "b2_bijaz_riddles"],
    "b2_eyeless_walk": ["b2_mohiam_prison", "b2_korba_trial", "b2_qizarate_schism"],
    "b2_bijaz_riddles": ["b2_mohiam_prison", "b2_korba_trial", "b2_qizarate_schism"],
    "b2_mohiam_prison": ["b2_sietch_birth_agony", "b2_hayt_awakening"],
    "b2_korba_trial": ["b2_sietch_birth_agony", "b2_hayt_awakening"],
    "b2_qizarate_schism": ["b2_sietch_birth_agony", "b2_hayt_awakening"],
    # Act II-B: Hayt & Prescient Prison
    "b2_hayt_mentat_duel": ["b2_alia_hayt_trance", "b2_chani_sietch_return"],
    "b2_alia_hayt_trance": ["b2_golden_path_glimpse", "b2_irulan_confession"],
    "b2_chani_sietch_return": ["b2_golden_path_glimpse", "b2_irulan_confession"],
    "b2_golden_path_glimpse": ["b2_water_barons_revolt", "b2_scytale_whisper", "b2_oracle_fracture"],
    "b2_irulan_confession": ["b2_water_barons_revolt", "b2_scytale_whisper", "b2_oracle_fracture"],
    "b2_water_barons_revolt": ["b2_sietch_birth_agony", "b2_hayt_awakening"],
    "b2_scytale_whisper": ["b2_sietch_birth_agony", "b2_hayt_awakening"],
    "b2_oracle_fracture": ["b2_sietch_birth_agony", "b2_hayt_awakening"],
    # Act III: Twins & Blind Walk
    "b2_sietch_birth_agony": ["b2_hayt_awakening", "b2_scytale_crysknife"],
    "b2_hayt_awakening": ["b2_scytale_crysknife", "b2_bijaz_execution"],
    "b2_scytale_crysknife": ["b2_bijaz_execution", "b2_regency_transfer"],
    "b2_bijaz_execution": ["b2_regency_transfer", "b2_desert_threshold"],
    "b2_regency_transfer": ["b2_desert_threshold", "b2_desert_walk_gate"],
    "b2_desert_threshold": ["b2_desert_walk_gate"],
    "b2_desert_walk_gate": ["b3_twins_sietch_tabr", "page_end_b2_ghola_chani"],

    # ================= BOOK III: CHILDREN OF DUNE (32 encounters) =================
    # Act I
    "b3_twins_sietch_tabr": ["b3_green_arrakis_crisis", "b3_alia_inner_voice"],
    "b3_green_arrakis_crisis": ["b3_jessica_returns", "b3_preacher_arrakeen", "b3_laza_tigers_salusa"],
    "b3_alia_inner_voice": ["b3_jessica_returns", "b3_preacher_arrakeen", "b3_laza_tigers_salusa"],
    "b3_jessica_returns": ["b3_twins_crossroads"],
    "b3_preacher_arrakeen": ["b3_twins_crossroads"],
    "b3_laza_tigers_salusa": ["b3_twins_crossroads"],
    "b3_twins_crossroads": ["b3_laza_ambush", "b3_jessica_abduction"],
    # Act II-A: Jacurutu & Sandtrout
    "b3_laza_ambush": ["b3_namri_jacurutu", "b3_spice_trance_abyss"],
    "b3_namri_jacurutu": ["b3_sabiha_temptation", "b3_sandtrout_symbiosis"],
    "b3_spice_trance_abyss": ["b3_sabiha_temptation", "b3_sandtrout_symbiosis"],
    "b3_sabiha_temptation": ["b3_shuloch_qanat_smash", "b3_preacher_desert_meeting", "b3_gurney_revelation"],
    "b3_sandtrout_symbiosis": ["b3_shuloch_qanat_smash", "b3_preacher_desert_meeting", "b3_gurney_revelation"],
    "b3_shuloch_qanat_smash": ["b3_return_from_the_dead", "b3_preacher_steps_death"],
    "b3_preacher_desert_meeting": ["b3_return_from_the_dead", "b3_preacher_steps_death"],
    "b3_gurney_revelation": ["b3_return_from_the_dead", "b3_preacher_steps_death"],
    "b3_return_from_the_dead": ["b3_preacher_steps_death"],
    # Act II-B: Regency & Salusa Secundus
    "b3_jessica_abduction": ["b3_faradn_awakening", "b3_javid_conspiracy"],
    "b3_faradn_awakening": ["b3_stilgar_rebellion", "b3_duncan_goads_stilgar"],
    "b3_javid_conspiracy": ["b3_stilgar_rebellion", "b3_duncan_goads_stilgar"],
    "b3_stilgar_rebellion": ["b3_ghanima_hypnosis_trial", "b3_preacher_heresy_crowd", "b3_sardaukar_pact"],
    "b3_duncan_goads_stilgar": ["b3_ghanima_hypnosis_trial", "b3_preacher_heresy_crowd", "b3_sardaukar_pact"],
    "b3_ghanima_hypnosis_trial": ["b3_temple_siege_eve", "b3_preacher_steps_death"],
    "b3_preacher_heresy_crowd": ["b3_temple_siege_eve", "b3_preacher_steps_death"],
    "b3_sardaukar_pact": ["b3_temple_siege_eve", "b3_preacher_steps_death"],
    "b3_temple_siege_eve": ["b3_preacher_steps_death"],
    # Act III: Preacher & Worm-King
    "b3_preacher_steps_death": ["b3_secher_nbiw_reveal", "b3_alia_final_fall"],
    "b3_secher_nbiw_reveal": ["b3_alia_final_fall"],
    "b3_alia_final_fall": ["b3_faradn_scribe_compact", "b3_jessica_horrified_blessing"],
    "b3_faradn_scribe_compact": ["b3_sandworms_retreat", "b3_golden_path_oath"],
    "b3_jessica_horrified_blessing": ["b3_sandworms_retreat", "b3_golden_path_oath"],
    "b3_sandworms_retreat": ["b3_golden_path_oath"],
    "b3_golden_path_oath": ["b4_citadel_3500", "page_end_b3_abomination_reign"],

    # ================= BOOK IV: GOD EMPEROR OF DUNE (32 encounters) =================
    # Act I
    "b4_citadel_3500": ["b4_siona_wolves_raid", "b4_moneo_worm_tremor"],
    "b4_siona_wolves_raid": ["b4_duncan_ghola_arrival", "b4_museum_fremen", "b4_hwi_noree_embassy"],
    "b4_moneo_worm_tremor": ["b4_duncan_ghola_arrival", "b4_museum_fremen", "b4_hwi_noree_embassy"],
    "b4_duncan_ghola_arrival": ["b4_fish_speaker_siaynoq", "b4_god_emperor_crossroads"],
    "b4_museum_fremen": ["b4_fish_speaker_siaynoq", "b4_god_emperor_crossroads"],
    "b4_hwi_noree_embassy": ["b4_fish_speaker_siaynoq", "b4_god_emperor_crossroads"],
    "b4_fish_speaker_siaynoq": ["b4_god_emperor_crossroads"],
    "b4_god_emperor_crossroads": ["b4_siona_summons", "b4_hwi_garden_dialogue"],
    # Act II-A: Sareer & Siona
    "b4_siona_summons": ["b4_sareer_march", "b4_spice_essence_test"],
    "b4_sareer_march": ["b4_shield_of_invisibility", "b4_duncan_wall_climb"],
    "b4_spice_essence_test": ["b4_shield_of_invisibility", "b4_duncan_wall_climb"],
    "b4_shield_of_invisibility": ["b4_siona_duncan_alliance", "b4_nayla_secret_oath", "b4_tleilaxu_facedancer_attack"],
    "b4_duncan_wall_climb": ["b4_siona_duncan_alliance", "b4_nayla_secret_oath", "b4_tleilaxu_facedancer_attack"],
    "b4_siona_duncan_alliance": ["b4_malky_mirror_meeting", "b4_duncan_bridge_watch"],
    "b4_nayla_secret_oath": ["b4_malky_mirror_meeting", "b4_duncan_bridge_watch"],
    "b4_tleilaxu_facedancer_attack": ["b4_malky_mirror_meeting", "b4_duncan_bridge_watch"],
    "b4_malky_mirror_meeting": ["b4_duncan_bridge_watch", "b4_bridge_approach"],
    # Act II-B: Hwi & Royal Road
    "b4_hwi_garden_dialogue": ["b4_hwi_duncan_brief_touch", "b4_bene_gesserit_petition"],
    "b4_hwi_duncan_brief_touch": ["b4_wedding_announcement", "b4_no_room_revelation"],
    "b4_bene_gesserit_petition": ["b4_wedding_announcement", "b4_no_room_revelation"],
    "b4_wedding_announcement": ["b4_guild_navigator_bargain", "b4_moneo_final_counsel", "b4_stolen_journals_seal"],
    "b4_no_room_revelation": ["b4_guild_navigator_bargain", "b4_moneo_final_counsel", "b4_stolen_journals_seal"],
    "b4_guild_navigator_bargain": ["b4_royal_road_procession", "b4_duncan_bridge_watch"],
    "b4_moneo_final_counsel": ["b4_royal_road_procession", "b4_duncan_bridge_watch"],
    "b4_stolen_journals_seal": ["b4_royal_road_procession", "b4_duncan_bridge_watch"],
    "b4_royal_road_procession": ["b4_duncan_bridge_watch", "b4_bridge_approach"],
    # Act III: Bridge Over the Idaho River
    "b4_duncan_bridge_watch": ["b4_bridge_approach"],
    "b4_bridge_approach": ["b4_nayla_lasgun_cut", "b4_river_plunge_agony"],
    "b4_nayla_lasgun_cut": ["b4_river_plunge_agony"],
    "b4_river_plunge_agony": ["b4_dying_worm_bank"],
    "b4_dying_worm_bank": ["b4_golden_path_reckoning"],
    "b4_golden_path_reckoning": [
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
        "page_end_fallback",
    ],
}


def verify_topology() -> Dict[str, int]:
    from collections import deque

    all_ids = set(ALL_ENCOUNTER_IDS)
    non_endings = {eid for eid in ALL_ENCOUNTER_IDS if not eid.startswith(("page_end_", "page_secret_"))}
    assert set(TOPOLOGY.keys()) == non_endings, (
        f"Mismatch: missing={non_endings - set(TOPOLOGY.keys())}, extra={set(TOPOLOGY.keys()) - non_endings}"
    )
    for src, dsts in TOPOLOGY.items():
        for d in dsts:
            assert d in all_ids, f"Unknown target {d} from {src}"

    # Reachability BFS
    seen = {"b1_caladan_gom_jabbar"}
    q = deque(["b1_caladan_gom_jabbar"])
    while q:
        u = q.popleft()
        for v in TOPOLOGY.get(u, []):
            if v not in seen:
                seen.add(v)
                q.append(v)
    unreachable = all_ids - seen
    assert not unreachable, f"Unreachable encounters: {sorted(unreachable)}"

    # Acyclicity DFS (Kahn's topological sort)
    indeg = {eid: 0 for eid in all_ids}
    for u, vs in TOPOLOGY.items():
        for v in vs:
            indeg[v] += 1
    q2 = deque([eid for eid, deg in indeg.items() if deg == 0])
    visited_order = []
    while q2:
        u = q2.popleft()
        visited_order.append(u)
        for v in TOPOLOGY.get(u, []):
            indeg[v] -= 1
            if indeg[v] == 0:
                q2.append(v)
    assert len(visited_order) == len(all_ids), "Cycle detected in TOPOLOGY!"
    return {
        "total_encounters": len(all_ids),
        "non_ending_encounters": len(non_endings),
        "endings": len(all_ids) - len(non_endings),
        "reachable": len(seen),
        "acyclic": 1,
    }


if __name__ == "__main__":
    print(verify_topology())
