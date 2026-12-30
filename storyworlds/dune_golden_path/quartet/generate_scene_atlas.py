#!/usr/bin/env python3
"""Generate deterministic, prose-anchored canvas scene & character-staging blueprints
for EVERY SINGLE encounter across:
  - All 4 Books of The Golden Path: Dune Quartet (4 x 300 = 1,200 encounters)
  - All 142 encounters of the compact Tetralogy Preview (storyworld.json)
Total: 1,342 distinct encounter visual designs saved to storyworlds/dune_golden_path/scene_atlas.json.

Every encounter record specifies:
  - seed: 32-bit deterministic SHA-256 visual seed (unique per encounter)
  - book: 1..4
  - biome: one of 22 Frank Herbert Dune architectural/landscape scene engines
  - prop: one of 22 bespoke midground/foreground focal prop designs
  - weather: one of 8 atmospheric particle/weather engines
  - tod: time-of-day lighting grade (dawn, noon, dusk, night, storm, eclipse, subterranean, furnace)
  - protag: evolutionary protagonist form (paul_caladan, paul_fremen, paul_emperor, paul_blind, leto_sandtrout, leto_god_emperor)
  - npc: primary onstage NPC character design ID
  - ally: secondary onstage / background ally character design ID
  - power: focal Dune Power aura (Power_Voice, Power_Weirding, Power_Mentat, Power_Prescience, Power_OtherMemory, Power_DesertWay)
  - axis: primary ideological axis driving live reactive mood shifts
  - hueShift: deterministic micro hue tint (-14..+14 deg)
  - horizon: camera horizon elevation ratio (0.54..0.68)
  - label: crisp literary location/scene design subtitle
"""

from __future__ import annotations

import hashlib
import importlib
import json
import pathlib
import re
import sys
from collections import Counter
from typing import Any, Dict, List, Tuple

HERE = pathlib.Path(__file__).resolve().parent
DUNE_ROOT = HERE.parent
sys.path.insert(0, str(DUNE_ROOT))

from quartet.quartet_endings import _ending_specs_for_book
from quartet.quartet_governance_endings import _alt_ending_specs_for_book

# Ordered prose/title keyword rules -> (books_tuple_or_None, regex, biome, prop, weather, tod, location_label)
KEYWORD_RULES: List[Tuple[Tuple[int, ...] | None, str, str, str, str, str, str]] = [
    (None, r"compute threshold|capability ceiling|kill-switch|audit log|red-team|liability tribunal|safety protocol|ixian.*foundry", "ixian_audit_foundry", "compute_ledger_monolith", "starlight_foldspace", "subterranean", "Ixian Safety Foundry · Threshold Audit"),
    (None, r"open-sietch|open weights|open-weights|open navigation|open blueprint|open school|anti-monopoly|broadcast.*blueprint|distributed memory", "onn_festival_plaza", "open_sietch_beacon", "spice_motes", "dawn", "Open Commons · Decentralized Broadcast"),
    (None, r"moral parliament|deliberative republic|moral commonwealth|intergenerational assembly|citizens' assembl|sunset clause|constitutional abdication", "landsraad_charter_chamber", "moral_parliament_ring", "temple_incense", "noon", "Intergenerational Moral Parliament"),
    (None, r"cognitive sovereignty|cognitive rights|epistemic privacy|right to an unpredicted|engineered soul|verification treaty|verification court|non-proliferation|inspection compact|butlerian charter|charter of|statute|personhood", "landsraad_charter_chamber", "charter_scales", "temple_incense", "dusk", "Landsraad Charter Chamber · Statutory Floor"),
    ((1,), r"\bgom jabbar\b|box of green metal|pain box|needle at your neck|morning room", "caladan_hall", "gom_jabbar_box", "caladan_rain", "night", "Castle Caladan · Morning Room"),
    ((1,), r"\bcaladan\b|sea-mist|olive grove|storm lantern|rain lashes|leaded glass", "caladan_storm", "ornithopter", "caladan_rain", "storm", "Castle Caladan · Rain-Lashed Keep"),
    ((1,), r"hunter-seeker|needle in the headboard|suspensor needle|slatted shutter", "arrakeen_palace", "hunter_seeker", "spice_motes", "dawn", "Arrakeen Residency · Bedchamber"),
    (None, r"\bheighliner\b|fold-space|\bno-ship\b|\bscattering\b|unmapped sky|guild ship", "cosmic_scattering", "no_ship_fleet", "starlight_foldspace", "eclipse", "Heighliner Fold-Space · Deep Void"),
    ((2,), r"stone burner|burned socket|blinding flash|\beyeless\b|drowned in light|blinded by", "stone_burner_crater", "stone_burner_flash", "ember_ash", "furnace", "Arrakeen · Stone Burner Crater"),
    ((1, 2, 4), r"\bedric\b|amber.*tank|spice gas|melange gas|navigator.*tank|\btank\b.*gas", "navigator_sanctum", "navigator_tank", "spice_motes", "subterranean", "Navigator Sanctum · Amber Tank"),
    ((1,), r"shield wall|worm-charge|atomics.*wall|breach.*wall", "shield_wall_breach", "shield_wall_atomics", "coriolis_sand", "furnace", "Arrakis · Breached Shield Wall"),
    ((4,), r"\bbridge\b|\blasgun\b|\bgorge\b|wet gravel|gravel bank|boiling blue", "idaho_river_gorge", "lasgun_bridge_beam", "river_steam_sandtrout", "dusk", "Idaho River Gorge · Royal Bridge"),
    ((4,), r"d-wolf|d-wolves|forbidden forest|\bcedar\b|\btreeline\b|\bbracken\b|\bkennel\b|\btimber\b|\bpines?\b", "sareer_citadel", "d_wolves", "green_rainclouds", "night", "Forbidden Forest · D-Wolf Hunt"),
    ((4,), r"dar-es-balat|ridulian.*crystal|crystal.*vault|archive vault", "dar_es_balat_vault", "ridulian_crystals", "starlight_foldspace", "subterranean", "Dar-es-Balat · Ridulian Vault"),
    ((4,), r"\bsareer\b|royal cart|ixian cart|seven meters|citadel.*parapet|\bparapet\b|pre-worm", "sareer_citadel", "royal_cart", "spice_motes", "dusk", "Citadel Crest · Over the Sareer"),
    ((4,), r"\bonn\b|\btuono\b|\bplaza\b|\brotunda\b|\bfestival\b|\bsiaynoq\b|royal road|\bgarden\b|\balcove\b", "onn_festival_plaza", "royal_cart", "temple_incense", "noon", "Festival City of Onn · Royal Plaza"),
    ((3,), r"salusa secundus|\bsalusan\b|farad'n|wensicia|corrino.*court|sardaukar.*yard", "salusa_secundus", "crysknife_duel", "ember_ash", "storm", "Salusa Secundus · Corrino Citadel"),
    ((3,), r"laza tiger|\btigers\b", "deep_erg_dunes", "laza_tigers", "coriolis_sand", "noon", "Deep Erg · Laza Tiger Ravine"),
    ((3,), r"\bjacurutu\b|\bshuloch\b|water-stealer|hidden sietch", "jacurutu_hidden_sietch", "sandtrout_swarm", "spice_motes", "dusk", "Jacurutu · Hidden Sietch Canyon"),
    ((3, 4), r"\bsandtrout\b|living cilia|cilia on the wrist|living skin|metamorphosis|pearls of shai-hulud", "jacurutu_hidden_sietch", "sandtrout_swarm", "spice_motes", "dawn", "Dune Basin · Sandtrout Symbiosis"),
    ((1, 3), r"\bqanat\b|\bsluice\b|\btamarisk\b|irrigation|\bcanal\b|raincloud|green.*arrakis|ecological|\bkynes\b|dew-collector", "greening_qanats", "qanat_sluice", "green_rainclouds", "dawn", "Arrakis · Greening Qanat Terraces"),
    ((2, 3), r"bronze door|\btemple\b|alia.*dais|\bregent\b|\baltar\b|\bcenser\b|qizarate|preacher.*step|abomination", "alia_bronze_temple", "crysknife_duel", "temple_incense", "dusk", "Arrakeen · St. Alia's Bronze Temple"),
    ((1, 2, 3), r"water of life|drowned maker|\bcistern\b|birth-chamber|moisture seal|sietch tabr|\bsietch\b|\bcavern\b|cave of ridges|stilltent", "sietch_cavern", "water_of_life_basin", "spice_motes", "subterranean", "Sietch Tabr · Deep Basalt Cavern"),
    ((1,), r"\bbaliset\b|\bsmuggler\b|staban tuek|cargo bay|basalt vault|water-toll|\bgurney\b", "smuggler_vault", "baliset", "ember_ash", "subterranean", "Smuggler Sanctuary · Basalt Vault"),
    ((1,), r"\bharvester\b|\bcarryall\b|\bwormsign\b|spice blow|\bcrawler\b|sand-tide", "deep_erg_dunes", "spice_harvester", "coriolis_sand", "noon", "Open Bled · Spice Harvester Flats"),
    ((1, 2, 3), r"\bornithopter\b|\bthopter\b|wings in the|\bcockpit\b|downdraft", "deep_erg_dunes", "ornithopter", "coriolis_sand", "dusk", "Arrakis Skies · Ornithopter Run"),
    (None, r"\bcoriolis\b|\bsandstorm\b|sand-shroud|wind-grain|\bgale\b", "coriolis_tempest", "shai_hulud", "coriolis_sand", "storm", "Deep Erg · Coriolis Tempest"),
    ((1, 2, 3), r"maker hook|\bsandrider\b|shai-hulud|ring-mouth|\bthumper\b|\bdeep erg\b|\bdeep bled\b", "deep_erg_dunes", "shai_hulud", "spice_motes", "dusk", "Deep Erg · Path of Shai-Hulud"),
    (None, r"\bfeyd\b|\bkanly\b|\bduel\b|\bcrysknife\b|\bjamis\b|\btahaddi\b|\barena\b|\bkinjal\b|practice.*blade", "imperial_throne_hall", "crysknife_duel", "ember_ash", "dusk", "Combat Floor · Kanly Arena"),
    ((1, 2, 3), r"lion throne|audience hall|\bshaddam\b|throne floor|imperial seal", "imperial_throne_hall", "lion_throne", "temple_incense", "noon", "Arrakeen · Imperial Audience Hall"),
    ((2,), r"sixty-one billion|\bledger\b|basalt.*keep|keep of muad'dib|\bpilgrim\b|\bbronso\b|\bcloister\b", "muaddib_keep", "jihad_ledger", "ember_ash", "dusk", "Keep of Muad'Dib · Basalt Parapet"),
    ((2,), r"\balley\b|\botheym\b|\bfarok\b|\bcourtyard\b|water-seller|mudbrick|\bdwarf\b|\bbijaz\b|\bcell\b|\bscytale\b", "arrakeen_alley", "jihad_ledger", "spice_motes", "night", "Old Arrakeen · Shadowed Quarter"),
    ((1, 2, 3), r"\bbanquet\b|\bpalace\b|\bconservatory\b|\bresidency\b|\bgallery\b|\bbalcony\b", "arrakeen_palace", "astrolabe_sigil", "temple_incense", "dusk", "Arrakeen · Stone Palace Gallery"),
]

# Arc-level fallback aesthetics when prose is purely philosophical/interior
ARC_FALLBACKS: Dict[Tuple[int, int], Tuple[str, str, str, str, str]] = {
    (1, 1): ("caladan_hall", "gom_jabbar_box", "caladan_rain", "night", "Castle Caladan · Departure Eve"),
    (1, 2): ("arrakeen_palace", "spice_harvester", "spice_motes", "noon", "Arrakeen · First Days on Dune"),
    (1, 3): ("coriolis_tempest", "ornithopter", "coriolis_sand", "storm", "Deep Erg · Coriolis Flight"),
    (1, 4): ("sietch_cavern", "crysknife_duel", "spice_motes", "subterranean", "Cave of Ridges · Fremen Trial"),
    (1, 5): ("sietch_cavern", "water_of_life_basin", "spice_motes", "subterranean", "Sietch Tabr · Inner Sanctuary"),
    (1, 6): ("deep_erg_dunes", "shai_hulud", "spice_motes", "dusk", "Southern Erg · Fedaykin March"),
    (1, 7): ("smuggler_vault", "baliset", "ember_ash", "subterranean", "Smuggler Hold · Hidden Vault"),
    (1, 8): ("arrakeen_palace", "astrolabe_sigil", "temple_incense", "night", "Imperial Court · Shadow Diplomacy"),
    (1, 9): ("greening_qanats", "qanat_sluice", "coriolis_sand", "noon", "Southern Basins · Kynes's Stations"),
    (1, 10): ("sietch_cavern", "astrolabe_sigil", "spice_motes", "subterranean", "Crucible of Disciplines · Sietch Chamber"),
    (1, 11): ("shield_wall_breach", "shield_wall_atomics", "coriolis_sand", "furnace", "Shield Wall · Storm Assault"),
    (1, 12): ("imperial_throne_hall", "lion_throne", "temple_incense", "dusk", "Arrakeen · Floor of the Throne"),
    (2, 1): ("muaddib_keep", "jihad_ledger", "ember_ash", "dusk", "Keep of Muad'Dib · Twelve-Year Watch"),
    (2, 2): ("navigator_sanctum", "navigator_tank", "spice_motes", "subterranean", "Conspiracy Vault · Amber Gas Chamber"),
    (2, 3): ("arrakeen_alley", "jihad_ledger", "spice_motes", "night", "Old Arrakeen · Otheym's Quarter"),
    (2, 4): ("stone_burner_crater", "stone_burner_flash", "ember_ash", "furnace", "Blasted Quarter · Stone Burner Rim"),
    (2, 5): ("muaddib_keep", "astrolabe_sigil", "temple_incense", "night", "Keep Dungeon · Interrogations"),
    (2, 6): ("alia_bronze_temple", "crysknife_duel", "temple_incense", "dusk", "Arrakeen · Qizarate Nave"),
    (2, 7): ("muaddib_keep", "crysknife_duel", "spice_motes", "dawn", "Keep Cloister · Ghola Dialectic"),
    (2, 8): ("arrakeen_palace", "navigator_tank", "temple_incense", "night", "Imperial Keep · Whispered Corridors"),
    (2, 9): ("deep_erg_dunes", "shai_hulud", "coriolis_sand", "dusk", "Edge of the Erg · Blind Horizon"),
    (2, 10): ("muaddib_keep", "astrolabe_sigil", "ember_ash", "eclipse", "Acoustic Hall · Crucible of the Blind"),
    (2, 11): ("sietch_cavern", "water_of_life_basin", "spice_motes", "subterranean", "Sietch Tabr · Birth-Chamber"),
    (2, 12): ("deep_erg_dunes", "crysknife_duel", "spice_motes", "dusk", "Sietch Threshold · The Blind Walk"),
    (3, 1): ("greening_qanats", "qanat_sluice", "green_rainclouds", "dawn", "Sietch Tabr · Rainclouds Over Sand"),
    (3, 2): ("alia_bronze_temple", "astrolabe_sigil", "temple_incense", "dusk", "Alia's Temple · Hall of Regency"),
    (3, 3): ("deep_erg_dunes", "laza_tigers", "coriolis_sand", "noon", "Southern Wastes · Twins' Flight"),
    (3, 4): ("jacurutu_hidden_sietch", "sandtrout_swarm", "spice_motes", "subterranean", "Jacurutu · Vault of Ancestors"),
    (3, 5): ("greening_qanats", "qanat_sluice", "coriolis_sand", "noon", "Broken Qanats · Desert Reclaimed"),
    (3, 6): ("salusa_secundus", "crysknife_duel", "ember_ash", "storm", "Salusa Secundus · Corrino Keep"),
    (3, 7): ("alia_bronze_temple", "jihad_ledger", "temple_incense", "night", "Regent's Chambers · Whispered Shadows"),
    (3, 8): ("sietch_cavern", "crysknife_duel", "ember_ash", "subterranean", "Neutral Sanctuary · Blood Oath"),
    (3, 9): ("alia_bronze_temple", "shai_hulud", "coriolis_sand", "dusk", "Great Square · Siege of the Temple"),
    (3, 10): ("jacurutu_hidden_sietch", "astrolabe_sigil", "spice_motes", "eclipse", "Parliament of Harum · Pre-Born Trial"),
    (3, 11): ("alia_bronze_temple", "sandtrout_swarm", "ember_ash", "furnace", "Bronze Threshold · Temple Reckoning"),
    (3, 12): ("imperial_throne_hall", "sandtrout_swarm", "spice_motes", "dawn", "High Balcony · Oath of Secher Nbiw"),
    (4, 1): ("sareer_citadel", "royal_cart", "green_rainclouds", "dusk", "Citadel Over the Sareer"),
    (4, 2): ("onn_festival_plaza", "royal_cart", "temple_incense", "noon", "Festival City of Onn · Siaynoq"),
    (4, 3): ("deep_erg_dunes", "shai_hulud", "spice_motes", "furnace", "The Blazing Sareer · Siona's Test"),
    (4, 4): ("sareer_citadel", "astrolabe_sigil", "starlight_foldspace", "eclipse", "Citadel Cliff · Kralizec Horizon"),
    (4, 5): ("onn_festival_plaza", "crysknife_duel", "ember_ash", "night", "Onn Plaza · Rebel Compact"),
    (4, 6): ("onn_festival_plaza", "astrolabe_sigil", "green_rainclouds", "dawn", "Citadel Conservatory · Hwi's Garden"),
    (4, 7): ("onn_festival_plaza", "no_ship_fleet", "temple_incense", "dusk", "Ancient Tuono · Wedding Arch"),
    (4, 8): ("dar_es_balat_vault", "ridulian_crystals", "starlight_foldspace", "subterranean", "Dar-es-Balat · Royal Road & Vault"),
    (4, 9): ("idaho_river_gorge", "royal_cart", "river_steam_sandtrout", "dusk", "High Road · Above the Idaho Gorge"),
    (4, 10): ("sareer_citadel", "astrolabe_sigil", "spice_motes", "eclipse", "Rotunda of Onn · Crucible of the Tyrant"),
    (4, 11): ("idaho_river_gorge", "lasgun_bridge_beam", "river_steam_sandtrout", "furnace", "Idaho River Bridge · Lasgun Ambush"),
    (4, 12): ("idaho_river_gorge", "sandtrout_swarm", "river_steam_sandtrout", "dawn", "Wet Gravel Bank · Exodus of Sandtrout"),
}

ENDING_OVERRIDES: Dict[str, Tuple[str, str, str, str, str, str, str]] = {
    # id -> (biome, prop, weather, tod, npc, ally, label)
    "page_end_b1_lion_throne_jihad": ("imperial_throne_hall", "lion_throne", "ember_ash", "furnace", "char_irulan", "char_chani", "Book I Finale · Lion Throne & Jihad"),
    "page_end_b1_restrained_imperium": ("imperial_throne_hall", "jihad_ledger", "temple_incense", "dawn", "char_irulan", "char_jessica", "Book I Finale · Restrained Imperium"),
    "page_end_b1_sietch_sovereignty": ("sietch_cavern", "shai_hulud", "spice_motes", "dusk", "char_stilgar", "char_chani", "Book I Finale · Free Sietches of Tabr"),
    "page_end_b1_guild_water_chokehold": ("navigator_sanctum", "navigator_tank", "spice_motes", "eclipse", "char_guild_tleilax", "char_jessica", "Book I Finale · Melange Monopoly"),
    "page_end_b1_desert_refusal": ("deep_erg_dunes", "shai_hulud", "spice_motes", "dusk", "char_chani", "char_stilgar", "Book I Finale · Usul of the Deep Bled"),
    "page_end_b1_bene_gesserit_concord": ("arrakeen_palace", "gom_jabbar_box", "temple_incense", "dawn", "char_jessica", "char_irulan", "Book I Finale · Wallach IX Concordat"),
    "page_end_b1_feyd_kanly_cost": ("imperial_throne_hall", "crysknife_duel", "ember_ash", "night", "char_harkonnen", "char_duncan", "Book I Finale · Blood on the Throne Floor"),
    "page_end_b1_kynes_green_oath": ("greening_qanats", "qanat_sluice", "green_rainclouds", "dawn", "char_stilgar", "char_chani", "Book I Finale · Kynes's Green Covenant"),
    "page_secret_b1_fenring_blindspot": ("cosmic_scattering", "astrolabe_sigil", "starlight_foldspace", "eclipse", "char_irulan", "char_jessica", "Secret Epilogue · Count Fenring's Horizon"),
    "page_secret_b1_voice_of_the_maker": ("imperial_throne_hall", "astrolabe_sigil", "spice_motes", "dawn", "char_jessica", "char_chani", "Secret Epilogue · Voice That Stilled the Storm"),
    "page_secret_b1_zensunni_balance": ("deep_erg_dunes", "water_of_life_basin", "spice_motes", "dawn", "char_stilgar", "char_chani", "Secret Epilogue · Zensunni Water-Measure"),
    "page_end_b2_blind_walk_legacy": ("deep_erg_dunes", "shai_hulud", "spice_motes", "dusk", "char_stilgar", "char_duncan", "Book II Finale · Blind Walk into the Erg"),
    "page_end_b2_hayt_reborn_oath": ("sietch_cavern", "crysknife_duel", "spice_motes", "dawn", "char_duncan", "char_alia", "Book II Finale · Duncan Idaho Awakened"),
    "page_end_b2_qizarate_martyrdom": ("alia_bronze_temple", "jihad_ledger", "ember_ash", "furnace", "char_alia", "char_irulan", "Book II Finale · Relic of the Priesthood"),
    "page_end_b2_ghola_chani_tupile": ("cosmic_scattering", "navigator_tank", "starlight_foldspace", "night", "char_guild_tleilax", "char_chani", "Book II Finale · Gilded Exile of Tupile"),
    "page_end_b2_alia_temple_regency": ("alia_bronze_temple", "lion_throne", "temple_incense", "dusk", "char_alia", "char_harkonnen", "Book II Finale · St. Alia of the Knife"),
    "page_end_b2_irulan_penitent_chronicle": ("sietch_cavern", "jihad_ledger", "temple_incense", "dawn", "char_irulan", "char_stilgar", "Book II Finale · Irulan's Penitent Oath"),
    "page_end_b2_guild_edric_partition": ("navigator_sanctum", "navigator_tank", "spice_motes", "eclipse", "char_guild_tleilax", "char_irulan", "Book II Finale · Edric's Amber Partition"),
    "page_end_b2_twin_oracle_fracture": ("sietch_cavern", "astrolabe_sigil", "starlight_foldspace", "eclipse", "char_chani", "char_duncan", "Book II Finale · Shattered Prescient Track"),
    "page_secret_b2_sight_through_leto": ("sietch_cavern", "crysknife_duel", "starlight_foldspace", "dawn", "char_duncan", "char_stilgar", "Secret Epilogue · Eyes of the Newborn Son"),
    "page_secret_b2_eyeless_zensunni": ("deep_erg_dunes", "astrolabe_sigil", "spice_motes", "dusk", "char_stilgar", "char_chani", "Secret Epilogue · Eyeless Zensunni Wanderer"),
    "page_secret_b2_conspiracy_unmasked": ("muaddib_keep", "navigator_tank", "spice_motes", "noon", "char_duncan", "char_jessica", "Secret Epilogue · Four Shadows Exposed"),
    "page_end_b3_sandtrout_ascension": ("alia_bronze_temple", "sandtrout_swarm", "spice_motes", "dawn", "char_jessica", "char_stilgar", "Book III Finale · Ascension of the Worm-King"),
    "page_end_b3_harq_al_ada_compact": ("salusa_secundus", "jihad_ledger", "temple_incense", "noon", "char_jessica", "char_irulan", "Book III Finale · Harq al-Ada Compact"),
    "page_end_b3_abomination_reign": ("alia_bronze_temple", "lion_throne", "ember_ash", "furnace", "char_alia", "char_harkonnen", "Book III Finale · Empress Alia of the Mask"),
    "page_end_b3_mortal_twin_regency": ("imperial_throne_hall", "astrolabe_sigil", "green_rainclouds", "dawn", "char_jessica", "char_irulan", "Book III Finale · Ghanima's Mortal Regency"),
    "page_end_b3_stilgar_free_sietches": ("sietch_cavern", "shai_hulud", "coriolis_sand", "dusk", "char_stilgar", "char_duncan", "Book III Finale · Stilgar's Desert Republic"),
    "page_end_b3_preacher_desert_heresy": ("alia_bronze_temple", "astrolabe_sigil", "coriolis_sand", "dusk", "char_stilgar", "char_jessica", "Book III Finale · Gospel of the Blind Preacher"),
    "page_end_b3_corrino_salusa_truce": ("salusa_secundus", "lion_throne", "temple_incense", "dusk", "char_jessica", "char_irulan", "Book III Finale · Salusa-Arrakis Dual Crown"),
    "page_end_b3_qanat_ecological_turn": ("greening_qanats", "qanat_sluice", "coriolis_sand", "noon", "char_stilgar", "char_duncan", "Book III Finale · Return of the Erg"),
    "page_secret_b3_secher_nbiw_equilibrium": ("jacurutu_hidden_sietch", "sandtrout_swarm", "starlight_foldspace", "dawn", "char_jessica", "char_stilgar", "Secret Epilogue · Father-Son Covenant"),
    "page_secret_b3_harum_inner_council": ("jacurutu_hidden_sietch", "astrolabe_sigil", "starlight_foldspace", "eclipse", "char_alia", "char_jessica", "Secret Epilogue · Parliament of Harum"),
    "page_secret_b3_sabiha_mortal_mercy": ("deep_erg_dunes", "water_of_life_basin", "spice_motes", "dusk", "char_stilgar", "char_jessica", "Secret Epilogue · Sabiha's Quiet Mercy"),
    "page_end_the_scattering": ("cosmic_scattering", "no_ship_fleet", "starlight_foldspace", "eclipse", "char_siona", "char_duncan", "Book IV Finale · The Great Scattering"),
    "page_end_pearls_of_shai_hulud": ("idaho_river_gorge", "sandtrout_swarm", "river_steam_sandtrout", "dawn", "char_siona", "char_moneo", "Book IV Finale · Pearls of Shai-Hulud"),
    "page_end_siona_duncan_republic": ("onn_festival_plaza", "crysknife_duel", "green_rainclouds", "noon", "char_siona", "char_duncan", "Book IV Finale · Siona & Duncan's Republic"),
    "page_end_eternal_worm_stasis": ("sareer_citadel", "royal_cart", "spice_motes", "dusk", "char_moneo", "char_hwi", "Book IV Finale · Ten-Thousand-Year Peace"),
    "page_end_hwi_mortal_elegy": ("onn_festival_plaza", "astrolabe_sigil", "green_rainclouds", "dusk", "char_hwi", "char_moneo", "Book IV Finale · Hwi Noree's Mortal Elegy"),
    "page_end_kralizec_extinction": ("stone_burner_crater", "lasgun_bridge_beam", "ember_ash", "furnace", "char_guild_tleilax", "char_siona", "Book IV Finale · Shadow of Kralizec"),
    "page_end_fish_speaker_theocracy": ("onn_festival_plaza", "lion_throne", "temple_incense", "dusk", "char_moneo", "char_siona", "Book IV Finale · Church of the Divided God"),
    "page_end_ixian_tleilaxu_dominion": ("navigator_sanctum", "no_ship_fleet", "ember_ash", "night", "char_guild_tleilax", "char_duncan", "Book IV Finale · Ixian-Tleilaxu Dominion"),
    "page_secret_dar_es_balat_archive": ("dar_es_balat_vault", "ridulian_crystals", "starlight_foldspace", "subterranean", "char_jessica", "char_moneo", "Secret Epilogue · Vault of Dar-es-Balat"),
    "page_secret_zensunni_wanderer": ("deep_erg_dunes", "water_of_life_basin", "spice_motes", "dawn", "char_siona", "char_hwi", "Secret Epilogue · The Zensunni Third Way"),
    "page_secret_count_fenring_shadow": ("cosmic_scattering", "astrolabe_sigil", "starlight_foldspace", "eclipse", "char_siona", "char_duncan", "Super-Secret · Arafel Unbound"),
    "page_end_fallback": ("deep_erg_dunes", "shai_hulud", "spice_motes", "dusk", "char_stilgar", "char_jessica", "Epilogue · Dust Upon the Arrakeen Wind"),
}


def _seed32(enc_id: str, title: str) -> int:
    digest = hashlib.sha256(f"{enc_id}::{title}".encode("utf-8")).digest()
    return int.from_bytes(digest[:4], "big")


def _protag_form(book: int, arc: int, enc_id: str, text_lc: str) -> str:
    if book == 1:
        if arc <= 2 and "stillsuit" not in text_lc and "sietch" not in text_lc:
            return "paul_caladan"
        return "paul_fremen"
    if book == 2:
        if arc >= 4 or "blind" in text_lc or "eyeless" in text_lc or "burned socket" in text_lc:
            return "paul_blind"
        return "paul_emperor"
    if book == 3:
        if arc >= 4 or "sandtrout" in text_lc or "cilia" in text_lc or "living skin" in text_lc:
            return "leto_sandtrout"
        return "paul_fremen"  # Young Atreides desert robes before sandtrout fusion
    return "leto_god_emperor"


def _classify_scene(book: int, arc: int, title: str, prose: str) -> Tuple[str, str, str, str, str]:
    # Strip quoted epigraphs so citations like "—The Stolen Journals" never override the actual scene setting
    body = re.sub(r'^"[^"]*"\s*[—–-][^.\n]*\.\s*', "", prose.strip())
    title_lc = title.lower()
    body_lc = body.lower()
    # Match title first (highest authorial signal), then body prose
    for allowed_books, pattern, biome, prop, weather, tod, label in KEYWORD_RULES:
        if allowed_books is not None and book not in allowed_books:
            continue
        if re.search(pattern, title_lc):
            return biome, prop, weather, tod, label
    for allowed_books, pattern, biome, prop, weather, tod, label in KEYWORD_RULES:
        if allowed_books is not None and book not in allowed_books:
            continue
        if re.search(pattern, body_lc):
            return biome, prop, weather, tod, label
    return ARC_FALLBACKS.get((book, arc), ("deep_erg_dunes", "shai_hulud", "spice_motes", "dusk", f"Book {book} · Arrakis Horizon"))


def build_atlas() -> Dict[str, Any]:
    scenes: Dict[str, Dict[str, Any]] = {}

    # 1. All 4 Books x 13 Arcs (1,148 canonical + 44 AI-legislation scenes)
    for b in (1, 2, 3, 4):
        for a in range(1, 14):
            mod = importlib.import_module(f"quartet.book{b}.arc_{a:02d}")
            for sp in mod.ARC_SPECS:
                eid = sp["id"]
                title = sp["title"]
                prose = sp["prose"]
                biome, prop, weather, tod, label = _classify_scene(b, a, title, prose)
                if a == 13 and biome not in ("landsraad_charter_chamber", "ixian_audit_foundry", "onn_festival_plaza", "dar_es_balat_vault", "cosmic_scattering"):
                    biome = "landsraad_charter_chamber"
                    prop = "charter_scales"
                    label = f"Book {b} Charter Convocation · {title[:28]}"
                seed = _seed32(eid, title)
                scenes[eid] = {
                    "seed": seed,
                    "book": b,
                    "arc": a,
                    "biome": biome,
                    "prop": prop,
                    "weather": weather,
                    "tod": tod,
                    "protag": _protag_form(b, a, eid, f"{title} {prose}".lower()),
                    "npc": sp.get("npc", "char_irulan" if a == 13 else "char_stilgar"),
                    "ally": sp.get("ally", "char_jessica"),
                    "power": sp.get("power", "Power_Mentat" if a == 13 else "Power_Prescience"),
                    "axis": sp.get("axis", "Deliberative_Consent" if a == 13 else "Golden_Path"),
                    "hueShift": (seed % 29) - 14,
                    "horizon": round(0.55 + ((seed >> 8) % 13) * 0.01, 2),
                    "label": label,
                }

        # Arc 13 Legislative Reckoning Router (b{b}_a13_e12)
        charter_router_meta = {
            1: ("char_irulan", "char_stilgar", "Arrakeen Charter Floor · Great Ratification"),
            2: ("char_duncan", "char_irulan", "Sietch Tabr · Blind Emperor's Statutory Verdict"),
            3: ("char_jessica", "char_stilgar", "Bronze Temple Steps · Constitutional Covenant"),
            4: ("char_siona", "char_hwi", "Citadel Parapet · Post-Tyrant Moral Architecture"),
        }[b]
        crid = f"b{b}_a13_e12"
        crseed = _seed32(crid, charter_router_meta[2])
        scenes[crid] = {
            "seed": crseed,
            "book": b,
            "arc": 13,
            "biome": "landsraad_charter_chamber",
            "prop": "charter_scales",
            "weather": "temple_incense",
            "tod": "dusk",
            "protag": _protag_form(b, 12, crid, ""),
            "npc": charter_router_meta[0],
            "ally": charter_router_meta[1],
            "power": "Power_Mentat",
            "axis": "Deliberative_Consent",
            "hueShift": (crseed % 29) - 14,
            "horizon": 0.60,
            "label": charter_router_meta[2],
        }

        # Book Reckoning Router (b{b}_a12_e24)
        reck_meta = {
            1: ("imperial_throne_hall", "lion_throne", "ember_ash", "dusk", "char_irulan", "char_chani", "Power_Prescience", "Jihad_Restraint", "Arrakeen · Precipice of the Lion Throne"),
            2: ("deep_erg_dunes", "shai_hulud", "spice_motes", "dusk", "char_stilgar", "char_duncan", "Power_Prescience", "Fremen_Empire", "Sietch Tabr · Threshold of the Deep Bled"),
            3: ("alia_bronze_temple", "sandtrout_swarm", "ember_ash", "dusk", "char_alia", "char_jessica", "Power_OtherMemory", "Golden_Path", "Alia's Temple · Oath of Three Millennia"),
            4: ("idaho_river_gorge", "lasgun_bridge_beam", "river_steam_sandtrout", "dusk", "char_siona", "char_duncan", "Power_Prescience", "Tyranny_Scattering", "Idaho River Gorge · Grand Judgment"),
        }[b]
        rid = f"b{b}_a12_e24"
        rseed = _seed32(rid, reck_meta[8])
        scenes[rid] = {
            "seed": rseed,
            "book": b,
            "arc": 12,
            "biome": reck_meta[0],
            "prop": reck_meta[1],
            "weather": reck_meta[2],
            "tod": reck_meta[3],
            "protag": _protag_form(b, 12, rid, ""),
            "npc": reck_meta[4],
            "ally": reck_meta[5],
            "power": reck_meta[6],
            "axis": reck_meta[7],
            "hueShift": (rseed % 29) - 14,
            "horizon": 0.61,
            "label": reck_meta[8],
        }

        # All 12 Endings per Book (48 total; also alias b{b}_page_end_fallback for unified 1200 mode)
        for esp in _ending_specs_for_book(b):
            eid = esp["id"]
            ov = ENDING_OVERRIDES.get(eid)
            if ov:
                biome, prop, weather, tod, npc, ally, label = ov
            else:
                biome, prop, weather, tod, label = _classify_scene(b, 12, esp["title"], esp["text"])
                npc, ally = "char_stilgar", "char_jessica"
            eseed = _seed32(f"b{b}_{eid}", esp["title"])
            rec = {
                "seed": eseed,
                "book": b,
                "arc": 13,
                "biome": biome,
                "prop": prop,
                "weather": weather,
                "tod": tod,
                "protag": _protag_form(b, 12, eid, esp["text"].lower()),
                "npc": npc,
                "ally": ally,
                "power": esp.get("power", "Power_Prescience"),
                "axis": "Golden_Path",
                "hueShift": (eseed % 29) - 14,
                "horizon": 0.60,
                "label": label,
            }
            if eid == "page_end_fallback":
                scenes[f"b{b}_page_end_fallback"] = rec
                if b == 4:
                    rec_default = dict(rec)
                    rec_default["seed"] = _seed32("page_end_fallback_canonical", esp["title"])
                    scenes[eid] = rec_default
            else:
                scenes[eid] = rec

        # All 6 AI-Legislation Moral-Arc Alternative Endings per Book (24 total)
        alt_visuals = [
            ("ixian_audit_foundry", "compute_ledger_monolith", "starlight_foldspace", "subterranean"),
            ("landsraad_charter_chamber", "charter_scales", "temple_incense", "dawn"),
            ("onn_festival_plaza", "open_sietch_beacon", "spice_motes", "dawn"),
            ("landsraad_charter_chamber", "charter_scales", "temple_incense", "dusk"),
            ("landsraad_charter_chamber", "moral_parliament_ring", "green_rainclouds", "noon"),
            ("ixian_audit_foundry", "no_ship_fleet", "starlight_foldspace", "eclipse"),
        ]
        alt_cast = {
            1: [("char_irulan", "char_jessica"), ("char_jessica", "char_chani"), ("char_stilgar", "char_chani"), ("char_irulan", "char_guild_tleilax"), ("char_chani", "char_irulan"), ("char_guild_tleilax", "char_jessica")],
            2: [("char_duncan", "char_irulan"), ("char_duncan", "char_alia"), ("char_guild_tleilax", "char_duncan"), ("char_irulan", "char_guild_tleilax"), ("char_stilgar", "char_irulan"), ("char_duncan", "char_chani")],
            3: [("char_alia", "char_jessica"), ("char_stilgar", "char_jessica"), ("char_stilgar", "char_duncan"), ("char_irulan", "char_jessica"), ("char_jessica", "char_stilgar"), ("char_guild_tleilax", "char_duncan")],
            4: [("char_moneo", "char_siona"), ("char_siona", "char_duncan"), ("char_siona", "char_duncan"), ("char_moneo", "char_jessica"), ("char_hwi", "char_duncan"), ("char_siona", "char_hwi")],
        }[b]
        for idx_alt, asp in enumerate(_alt_ending_specs_for_book(b)):
            aeid = asp["id"]
            ab, ap, aw, atod = alt_visuals[idx_alt % len(alt_visuals)]
            anpc, aally = alt_cast[idx_alt % len(alt_cast)]
            aseed = _seed32(f"b{b}_{aeid}", asp["title"])
            scenes[aeid] = {
                "seed": aseed,
                "book": b,
                "arc": 14,
                "biome": ab,
                "prop": ap,
                "weather": aw,
                "tod": atod,
                "protag": _protag_form(b, 12, aeid, asp["text"].lower()),
                "npc": anpc,
                "ally": aally,
                "power": asp.get("power", "Power_Mentat"),
                "axis": asp["pole"][0][1] if asp.get("pole") else "Deliberative_Consent",
                "hueShift": (aseed % 29) - 14,
                "horizon": 0.60,
                "label": asp["title"].replace("Legislative Arc: ", f"Book {b} Charter · "),
            }

    # 2. Compact 142-encounter Tetralogy Preview (storyworld.json)
    preview_path = DUNE_ROOT / "storyworld.json"
    if preview_path.exists():
        pdata = json.loads(preview_path.read_text(encoding="utf-8"))
        for enc in pdata.get("encounters", []):
            eid = enc["id"]
            if eid in scenes:
                continue
            title = enc.get("title", eid)
            prose = enc.get("text_script", {}).get("value", "") if isinstance(enc.get("text_script"), dict) else ""
            b = 1
            if eid.startswith("b2_"):
                b = 2
            elif eid.startswith("b3_"):
                b = 3
            elif eid.startswith("b4_") or eid.startswith("page_"):
                b = 4
            biome, prop, weather, tod, label = _classify_scene(b, 6, title, prose)
            # Infer focal NPC from prose
            hay = f"{title} {prose}".lower()
            npc_guess = "char_stilgar"
            ally_guess = "char_jessica"
            for cid, kw in [
                ("char_hwi", "hwi"), ("char_siona", "siona"), ("char_moneo", "moneo"),
                ("char_alia", "alia"), ("char_duncan", "duncan|hayt"), ("char_chani", "chani"),
                ("char_irulan", "irulan"), ("char_harkonnen", "baron|feyd|harkonnen"),
                ("char_guild_tleilax", "edric|scytale|guild|tleilax|bijaz"),
                ("char_jessica", "jessica|mohiam"), ("char_stilgar", "stilgar"),
            ]:
                if re.search(kw, hay):
                    npc_guess = cid
                    break
            pseed = _seed32(eid, title)
            scenes[eid] = {
                "seed": pseed,
                "book": b,
                "arc": 6,
                "biome": biome,
                "prop": prop,
                "weather": weather,
                "tod": tod,
                "protag": _protag_form(b, 6, eid, hay),
                "npc": npc_guess,
                "ally": ally_guess,
                "power": "Power_Prescience",
                "axis": "Golden_Path",
                "hueShift": (pseed % 29) - 14,
                "horizon": round(0.55 + ((pseed >> 8) % 13) * 0.01, 2),
                "label": label,
            }

    return {
        "version": "2.0.0",
        "total_scenes": len(scenes),
        "scenes": scenes,
    }


def main() -> None:
    atlas = build_atlas()
    out_path = DUNE_ROOT / "scene_atlas.json"
    out_path.write_text(json.dumps(atlas, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    scenes = atlas["scenes"]
    biomes = Counter(v["biome"] for v in scenes.values())
    props = Counter(v["prop"] for v in scenes.values())
    npcs = Counter(v["npc"] for v in scenes.values())
    protags = Counter(v["protag"] for v in scenes.values())
    unique_seeds = len({v["seed"] for v in scenes.values()})
    print(f"Wrote {out_path} ({out_path.stat().st_size / 1024:.1f} KB)")
    print(f"Total scene designs: {len(scenes)} | Unique seeds: {unique_seeds}")
    print(f"Distinct biomes ({len(biomes)}): {dict(biomes.most_common(12))}")
    print(f"Distinct props ({len(props)}): {dict(props.most_common(12))}")
    print(f"Protagonist forms ({len(protags)}): {dict(protags)}")
    print(f"Focal NPCs ({len(npcs)}): {dict(npcs)}")


if __name__ == "__main__":
    main()
