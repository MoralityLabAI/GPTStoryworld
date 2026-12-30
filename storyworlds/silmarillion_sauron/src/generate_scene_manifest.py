#!/usr/bin/env python3
"""Generate bespoke per-encounter canvas scene & cast staging designs for ALL 300 encounters
of 'Mairon: A Silmarillion of Order and Shadow', emitting `scene_manifest.mjs`."""

from __future__ import annotations

import collections
import hashlib
import json
import pathlib
import re
from typing import Any, Dict, List, Tuple

SRC_DIR = pathlib.Path(__file__).resolve().parent
WORLD_DIR = SRC_DIR.parent
STORYWORLD_PATH = WORLD_DIR / "storyworld.json"
OUT_MJS = WORLD_DIR / "scene_manifest.mjs"

BIOMES = [
    "timeless_halls",
    "aule_forge",
    "almaren_lamps",
    "utumno_pits",
    "cuivienen_stars",
    "angband_bastion",
    "lammoth_unlight",
    "beleriand_siege",
    "menegroth_caves",
    "bragollach_fire",
    "tol_in_gaurhoth",
    "taur_nu_fuin",
    "gondolin_ruin",
    "war_of_wrath",
    "lindon_harbor",
    "eregion_foundry",
    "sammath_naur",
    "barad_dur",
    "eastern_steppes",
    "umbar_armada",
    "armenelos_citadel",
    "temple_of_melkor",
    "akallabeth_wave",
    "orodruin_climax",
]

LANDMARKS = [
    "world_sphere",
    "anvil_of_aule",
    "two_lamps_pillars",
    "broken_lamp",
    "chain_angainor",
    "star_waterfall",
    "iron_crown_silmarils",
    "unlight_web",
    "thangorodrim_gate",
    "maedhros_precipice",
    "girdle_veil",
    "lava_rivers",
    "wolf_bridge",
    "harp_of_finrod",
    "vampire_flight",
    "dragon_pyre",
    "gondolin_fountain",
    "white_swan_ship",
    "mithlond_beacon",
    "mirror_of_galadriel",
    "doors_of_durin",
    "ring_crucible",
    "one_ring_fire",
    "nine_thrones",
    "golden_armada",
    "white_tree_nimloth",
    "sacrificial_dome",
    "narsil_aeglos",
]

CELESTIALS = [
    "star_dome",
    "two_lamps",
    "valacirca",
    "two_trees_glow",
    "void_rift",
    "blood_moon",
    "silver_moon",
    "ash_plume",
    "golden_dawn",
    "eclipse_sun",
    "eagle_storm",
    "bent_horizon",
]

WEATHERS = [
    "harmonic_waves",
    "forge_sparks",
    "starlight",
    "ice_mist",
    "unlight_wisps",
    "ash_embers",
    "blood_rain",
    "shadow_smoke",
    "sea_spray",
    "gold_dust",
    "petals_nimloth",
    "lightning_bolts",
]

CAMERAS = [
    "wide_vista",
    "cathedral_low",
    "duel_close",
    "balcony_high",
    "forge_hearth",
    "harbor_pan",
]

STAGINGS = [
    "confrontation",
    "council",
    "overlooking",
    "duel",
    "ritual",
    "procession",
    "solitary",
]

# 7-stop palettes: [skyTop, skyMid, skyHorizon, farSil, midArch, glow, ground]
PALETTES: Dict[str, List[str]] = {
    "cosmic_gold":    ["#090c1c", "#182040", "#3b3556", "#1a1c30", "#2d2842", "#f2cf78", "#151320"],
    "aule_ember":     ["#140c0a", "#2e1a12", "#69381c", "#261510", "#422316", "#ffbd59", "#1c110d"],
    "spring_lamps":   ["#0c1e30", "#1e455c", "#528a8e", "#1a333d", "#294d54", "#ffe89e", "#172926"],
    "utumno_frost":   ["#070c14", "#122133", "#263c54", "#0e1824", "#1b293b", "#8cc8ff", "#0c121c"],
    "cuivienen":      ["#050a18", "#0f1e3a", "#253e63", "#0b1426", "#162640", "#cce8ff", "#09101f"],
    "angband_iron":   ["#0c0b12", "#1e1a26", "#42282d", "#15121c", "#282230", "#e67c45", "#110e15"],
    "lammoth_void":   ["#05030a", "#170c26", "#311847", "#0c0714", "#1c102b", "#b87cff", "#09050f"],
    "siege_twilight": ["#0c1324", "#1c2b47", "#4a4354", "#141d2e", "#253042", "#b8d4f5", "#121720"],
    "doriath_mist":   ["#0d1424", "#202a45", "#4c3f66", "#172133", "#2a2b4a", "#d9b8ff", "#131926"],
    "bragollach_red": ["#170708", "#3d1210", "#8c2b18", "#240c0b", "#3b1714", "#ff6d30", "#190a0a"],
    "gaurhoth_moon":  ["#0a0c16", "#1a2033", "#3e2b3b", "#121622", "#222130", "#e8927c", "#0e1018"],
    "taur_shadow":    ["#060a0d", "#111f21", "#233836", "#0b1414", "#162424", "#8cd4ba", "#091010"],
    "gondolin_flame": ["#121726", "#30273b", "#7d4534", "#1c1e2e", "#362b38", "#ffb366", "#1a141c"],
    "wrath_dawn":     ["#142038", "#334d73", "#8aa4bd", "#1f2e47", "#364a66", "#fff1bd", "#1c2633"],
    "lindon_azure":   ["#0c1e33", "#1e4466", "#5c8aa8", "#152d45", "#264761", "#d4f0ff", "#142433"],
    "eregion_silver": ["#121b2b", "#293b52", "#6e655c", "#1d2738", "#383c4a", "#f5d78c", "#1b1d26"],
    "sammath_magma":  ["#170706", "#45130b", "#a33512", "#260c09", "#3d160e", "#ffaa33", "#1c0a08"],
    "barad_obsidian": ["#0a070c", "#21121a", "#59221d", "#140d14", "#261821", "#ff5e2b", "#0f0a0e"],
    "eastern_ochre":  ["#1c140e", "#4a301c", "#966334", "#2e1e12", "#4f3420", "#ffd278", "#24170f"],
    "umbar_gold":     ["#0d192b", "#243b59", "#8c6b3e", "#17263b", "#2c3d52", "#ffcf66", "#121b29"],
    "armenelos_sun":  ["#162238", "#384b6b", "#a88754", "#243147", "#424a59", "#ffe8a3", "#1e2430"],
    "temple_smoke":   ["#0d0a12", "#2b1c26", "#662d26", "#17111a", "#2e1f26", "#ff9b42", "#120d12"],
    "akallabeth_sea": ["#06131c", "#112c3b", "#2d5761", "#0b1c26", "#193542", "#8ce6e0", "#08141c"],
    "orodruin_ash":   ["#0e080d", "#2e1418", "#73291e", "#1a0e14", "#2e191e", "#ff7733", "#120b0f"],
}

# Character detection regexes for accurate cast staging
CHAR_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("char_aule",        re.compile(r"\baul[ëe]\b", re.I)),
    ("char_melkor",      re.compile(r"\b(melkor|morgoth|bauglir)\b", re.I)),
    ("char_manwe",       re.compile(r"\b(manw[ëe]|varda|taniquetil|valar)\b", re.I)),
    ("char_gothmog",     re.compile(r"\b(gothmog|balrog|balrogs)\b", re.I)),
    ("char_ungoliant",   re.compile(r"\b(ungoliant|thuringwethil|unlight)\b", re.I)),
    ("char_feanor",      re.compile(r"\b(f[ëe]anor|maedhros|maglor|silmaril|sons of f[ëe]anor)\b", re.I)),
    ("char_fingolfin",   re.compile(r"\b(fingolfin|fingon|ringil)\b", re.I)),
    ("char_melian",      re.compile(r"\b(melian|girdle|thingol|menegroth|doriath)\b", re.I)),
    ("char_gandalf",     re.compile(r"\b(ol[óo]rin|gandalf|mithrandir|grey pilgrim|grey compact|grey flame|narya)\b", re.I)),
    ("char_finrod",      re.compile(r"\b(finrod|felagund|nargothrond)\b", re.I)),
    ("char_luthien",     re.compile(r"\b(l[úu]thien|tin[úu]viel|huan|beren)\b", re.I)),
    ("char_glaurung",    re.compile(r"\b(glaurung|dragon|wyrm|ancalagon)\b", re.I)),
    ("char_eonwe",       re.compile(r"\b(e[öo]nw[ëe]|herald|swan-ship|host of aman)\b", re.I)),
    ("char_galadriel",   re.compile(r"\b(galadriel|l[óo]rien|mirror)\b", re.I)),
    ("char_celebrimbor", re.compile(r"\b(celebrimbor|m[íi]rdain|eregion|ost-in-edhil)\b", re.I)),
    ("char_khamul",      re.compile(r"\b(witch-king|kham[ûu]l|nazg[ûu]l|ringwraith|nine)\b", re.I)),
    ("char_pharazon",    re.compile(r"\b(pharaz[ôo]n|ar-pharaz[ôo]n|king's men|golden)\b", re.I)),
    ("char_amandil",     re.compile(r"\b(amandil|isildur|nimloth|faithful|palant[íi]r)\b", re.I)),
    ("char_elendil",     re.compile(r"\b(elendil|gil-galad|elrond|c[íi]rdan|narsil|aeglos|last alliance)\b", re.I)),
]

# Spool-level baseline defaults
SPOOL_DEFAULTS: Dict[str, Dict[str, Any]] = {
    "spool_01_ainulindale":     {"biome": "timeless_halls",  "landmark": "world_sphere",         "celestial": "star_dome",      "weather": "harmonic_waves", "palette": "cosmic_gold",    "guise": "mairon",   "plate": "elder",     "cast": ["char_aule", "char_melkor"]},
    "spool_02_two_lamps":       {"biome": "almaren_lamps",   "landmark": "two_lamps_pillars",    "celestial": "two_lamps",      "weather": "gold_dust",      "palette": "spring_lamps",   "guise": "mairon",   "plate": "elder",     "cast": ["char_aule", "char_melkor"]},
    "spool_03_cuivienen":       {"biome": "utumno_pits",     "landmark": "chain_angainor",       "celestial": "valacirca",      "weather": "ice_mist",       "palette": "utumno_frost",   "guise": "regent",   "plate": "elder",     "cast": ["char_melkor", "char_manwe"]},
    "spool_04_angband_regency": {"biome": "angband_bastion", "landmark": "thangorodrim_gate",    "celestial": "star_dome",      "weather": "ash_embers",     "palette": "angband_iron",   "guise": "regent",   "plate": "elder",     "cast": ["char_gothmog", "char_ungoliant"]},
    "spool_05_silmarils":       {"biome": "angband_bastion", "landmark": "iron_crown_silmarils", "celestial": "two_trees_glow", "weather": "unlight_wisps",  "palette": "lammoth_void",   "guise": "regent",   "plate": "elder",     "cast": ["char_melkor", "char_feanor"]},
    "spool_06_long_siege":      {"biome": "beleriand_siege", "landmark": "maedhros_precipice",   "celestial": "silver_moon",    "weather": "starlight",      "palette": "siege_twilight", "guise": "regent",   "plate": "beleriand", "cast": ["char_fingolfin", "char_melian"]},
    "spool_07_bragollach":      {"biome": "bragollach_fire", "landmark": "lava_rivers",          "celestial": "ash_plume",      "weather": "ash_embers",     "palette": "bragollach_red", "guise": "gorthaur", "plate": "beleriand", "cast": ["char_fingolfin", "char_glaurung"]},
    "spool_08_tol_in_gaurhoth": {"biome": "tol_in_gaurhoth", "landmark": "wolf_bridge",          "celestial": "blood_moon",     "weather": "shadow_smoke",   "palette": "gaurhoth_moon",  "guise": "gorthaur", "plate": "beleriand", "cast": ["char_finrod", "char_luthien"]},
    "spool_09_nirnaeth_dragons":{"biome": "bragollach_fire", "landmark": "dragon_pyre",          "celestial": "ash_plume",      "weather": "blood_rain",     "palette": "bragollach_red", "guise": "gorthaur", "plate": "beleriand", "cast": ["char_glaurung", "char_gothmog"]},
    "spool_10_ruin_beleriand":  {"biome": "gondolin_ruin",   "landmark": "gondolin_fountain",    "celestial": "eclipse_sun",    "weather": "ash_embers",     "palette": "gondolin_flame", "guise": "gorthaur", "plate": "beleriand", "cast": ["char_melian", "char_eonwe"]},
    "spool_11_eonwe_silence":   {"biome": "war_of_wrath",    "landmark": "white_swan_ship",      "celestial": "golden_dawn",    "weather": "sea_spray",      "palette": "wrath_dawn",     "guise": "penitent", "plate": "beleriand", "cast": ["char_eonwe"]},
    "spool_12_annatar_lindon":  {"biome": "lindon_harbor",   "landmark": "mithlond_beacon",      "celestial": "golden_dawn",    "weather": "sea_spray",      "palette": "lindon_azure",   "guise": "annatar",  "plate": "numenor",   "cast": ["char_galadriel", "char_elendil"]},
    "spool_13_eregion_rings":   {"biome": "eregion_foundry", "landmark": "ring_crucible",        "celestial": "silver_moon",    "weather": "forge_sparks",   "palette": "eregion_silver", "guise": "annatar",  "plate": "numenor",   "cast": ["char_celebrimbor", "char_galadriel"]},
    "spool_14_war_elves":       {"biome": "sammath_naur",    "landmark": "one_ring_fire",        "celestial": "ash_plume",      "weather": "forge_sparks",   "palette": "sammath_magma",  "guise": "darklord", "plate": "numenor",   "cast": ["char_celebrimbor", "char_elendil"]},
    "spool_15_nine_and_seven":  {"biome": "barad_dur",       "landmark": "nine_thrones",         "celestial": "eclipse_sun",    "weather": "shadow_smoke",   "palette": "barad_obsidian", "guise": "darklord", "plate": "numenor",   "cast": ["char_khamul"]},
    "spool_16_umbar_armada":    {"biome": "umbar_armada",    "landmark": "golden_armada",        "celestial": "golden_dawn",    "weather": "sea_spray",      "palette": "umbar_gold",     "guise": "zigur",    "plate": "numenor",   "cast": ["char_pharazon", "char_khamul"]},
    "spool_17_akallabeth":      {"biome": "armenelos_citadel","landmark":"white_tree_nimloth",   "celestial": "eagle_storm",    "weather": "petals_nimloth", "palette": "armenelos_sun",  "guise": "zigur",    "plate": "numenor",   "cast": ["char_pharazon", "char_amandil"]},
    "spool_18_last_alliance":   {"biome": "orodruin_climax", "landmark": "narsil_aeglos",        "celestial": "ash_plume",      "weather": "ash_embers",     "palette": "orodruin_ash",   "guise": "darklord", "plate": "orodruin",  "cast": ["char_elendil", "char_khamul"]},
    "spool_19_secrets":         {"biome": "timeless_halls",  "landmark": "world_sphere",         "celestial": "star_dome",      "weather": "harmonic_waves", "palette": "cosmic_gold",    "guise": "mairon",   "plate": "elder",     "cast": ["char_melian"]},
    "spool_20_endings":         {"biome": "orodruin_climax", "landmark": "narsil_aeglos",        "celestial": "eclipse_sun",    "weather": "ash_embers",     "palette": "orodruin_ash",   "guise": "darklord", "plate": "orodruin",  "cast": ["char_elendil"]},
}

# Hand-curated iconic overrides for signature scenes, all 12 Secret Crucibles, and all 12 Endings
CURATED_OVERRIDES: Dict[str, Dict[str, Any]] = {
    "enc_001": {"biome": "timeless_halls", "landmark": "world_sphere", "celestial": "star_dome", "weather": "harmonic_waves", "palette": "cosmic_gold", "camera": "cathedral_low", "staging": "council", "cast": ["char_aule", "char_melkor"], "sceneLabel": "Timeless Halls · Choir of Eä"},
    "enc_002": {"biome": "aule_forge", "landmark": "anvil_of_aule", "celestial": "star_dome", "weather": "forge_sparks", "palette": "aule_ember", "camera": "forge_hearth", "staging": "council", "cast": ["char_aule"], "sceneLabel": "Forge of Aulë · The First Anvil"},
    "enc_003": {"biome": "timeless_halls", "landmark": "iron_crown_silmarils", "celestial": "void_rift", "weather": "shadow_smoke", "palette": "angband_iron", "camera": "cathedral_low", "staging": "confrontation", "cast": ["char_melkor"], "sceneLabel": "Timeless Halls · Iron Unison"},
    "enc_004": {"biome": "timeless_halls", "landmark": "world_sphere", "celestial": "star_dome", "weather": "harmonic_waves", "palette": "cosmic_gold", "camera": "wide_vista", "staging": "council", "cast": ["char_manwe", "char_gandalf"], "sceneLabel": "Manwë's Council · Vision of Eä & Olórin"},
    "enc_008": {"biome": "aule_forge", "landmark": "anvil_of_aule", "celestial": "two_trees_glow", "weather": "forge_sparks", "palette": "aule_ember", "camera": "forge_hearth", "staging": "ritual", "cast": ["char_aule"], "sceneLabel": "Hidden Vault · Seven Fathers of Stone"},
    "enc_015": {"biome": "almaren_lamps", "landmark": "two_lamps_pillars", "celestial": "two_lamps", "weather": "gold_dust", "palette": "spring_lamps", "camera": "wide_vista", "staging": "overlooking", "cast": ["char_aule", "char_manwe"], "sceneLabel": "Illuin & Ormal · Kindling of the Lamps"},
    "enc_031": {"biome": "cuivienen_stars", "landmark": "star_waterfall", "celestial": "valacirca", "weather": "starlight", "palette": "cuivienen", "camera": "wide_vista", "staging": "overlooking", "cast": ["char_manwe"], "sceneLabel": "Cuiviénen · Valacirca Over the Waters"},
    "enc_063": {"biome": "lammoth_unlight", "landmark": "unlight_web", "celestial": "void_rift", "weather": "unlight_wisps", "palette": "lammoth_void", "camera": "duel_close", "staging": "confrontation", "cast": ["char_melkor", "char_ungoliant"], "sceneLabel": "Lammoth · Web of Devouring Unlight"},
    "enc_067": {"biome": "angband_bastion", "landmark": "iron_crown_silmarils", "celestial": "ash_plume", "weather": "forge_sparks", "palette": "angband_iron", "camera": "forge_hearth", "staging": "ritual", "cast": ["char_melkor"], "sceneLabel": "Angband Furnace · The Iron Crown"},
    "enc_097": {"biome": "angband_bastion", "landmark": "thangorodrim_gate", "celestial": "ash_plume", "weather": "ash_embers", "palette": "bragollach_red", "camera": "duel_close", "staging": "duel", "cast": ["char_fingolfin", "char_melkor"], "sceneLabel": "Gates of Angband · Ringil Meets Grond"},
    "enc_113": {"biome": "tol_in_gaurhoth", "landmark": "harp_of_finrod", "celestial": "blood_moon", "weather": "harmonic_waves", "palette": "gaurhoth_moon", "camera": "duel_close", "staging": "duel", "cast": ["char_finrod"], "sceneLabel": "Tol-in-Gaurhoth · Song of Power"},
    "enc_114": {"biome": "tol_in_gaurhoth", "landmark": "harp_of_finrod", "celestial": "blood_moon", "weather": "blood_rain", "palette": "gaurhoth_moon", "camera": "duel_close", "staging": "duel", "cast": ["char_finrod"], "sceneLabel": "Tol-in-Gaurhoth · Blood on Alqualondë"},
    "enc_124": {"biome": "taur_nu_fuin", "landmark": "vampire_flight", "celestial": "blood_moon", "weather": "shadow_smoke", "palette": "taur_shadow", "camera": "balcony_high", "staging": "solitary", "cast": ["char_luthien"], "sceneLabel": "Taur-nu-Fuin · Flight of the Vampire"},
    "enc_147": {"biome": "gondolin_ruin", "landmark": "gondolin_fountain", "celestial": "eclipse_sun", "weather": "ash_embers", "palette": "gondolin_flame", "camera": "wide_vista", "staging": "duel", "cast": ["char_gothmog"], "sceneLabel": "Square of the Fountain · Fall of Gondolin"},
    "enc_153": {"biome": "war_of_wrath", "landmark": "dragon_pyre", "celestial": "golden_dawn", "weather": "lightning_bolts", "palette": "wrath_dawn", "camera": "wide_vista", "staging": "confrontation", "cast": ["char_glaurung", "char_eonwe"], "sceneLabel": "Thangorodrim · Ruin of Ancalagon"},
    "enc_160": {"biome": "war_of_wrath", "landmark": "white_swan_ship", "celestial": "golden_dawn", "weather": "sea_spray", "palette": "wrath_dawn", "camera": "harbor_pan", "staging": "confrontation", "cast": ["char_eonwe"], "sceneLabel": "Beleriand Coast · Eönwë's Swan-Ships"},
    "enc_162": {"biome": "eastern_steppes", "landmark": "star_waterfall", "celestial": "silver_moon", "weather": "starlight", "palette": "siege_twilight", "camera": "wide_vista", "staging": "council", "guise": "penitent", "cast": ["char_gandalf"], "sceneLabel": "Canyons of Rhûn · Hearth With Olórin"},
    "enc_166": {"biome": "eastern_steppes", "landmark": "two_lamps_pillars", "celestial": "golden_dawn", "weather": "gold_dust", "palette": "eastern_ochre", "camera": "wide_vista", "staging": "council", "guise": "penitent", "cast": ["char_gandalf", "char_khamul"], "sceneLabel": "Sea of Rhûn · Recruiting Gandalf the Grey"},
    "enc_187": {"biome": "eregion_foundry", "landmark": "mirror_of_galadriel", "celestial": "silver_moon", "weather": "starlight", "palette": "eregion_silver", "camera": "cathedral_low", "staging": "confrontation", "cast": ["char_galadriel"], "sceneLabel": "Ost-in-Edhil · Galadriel's Silver Mirror"},
    "enc_188": {"biome": "eregion_foundry", "landmark": "doors_of_durin", "celestial": "silver_moon", "weather": "starlight", "palette": "cuivienen", "camera": "cathedral_low", "staging": "council", "cast": ["char_celebrimbor"], "sceneLabel": "West-Gate of Khazad-dûm · Ithildin Arch"},
    "enc_198": {"biome": "eregion_foundry", "landmark": "ring_crucible", "celestial": "silver_moon", "weather": "starlight", "palette": "eregion_silver", "camera": "balcony_high", "staging": "council", "guise": "annatar", "cast": ["char_celebrimbor", "char_gandalf"], "sceneLabel": "Ost-in-Edhil · Whisper of Narya & the Three"},
    "enc_201": {"biome": "sammath_naur", "landmark": "one_ring_fire", "celestial": "ash_plume", "weather": "forge_sparks", "palette": "sammath_magma", "camera": "forge_hearth", "staging": "ritual", "cast": [], "sceneLabel": "Sammath Naur · Forging the One Ring"},
    "enc_215": {"biome": "beleriand_siege", "landmark": "golden_armada", "celestial": "ash_plume", "weather": "blood_rain", "palette": "bragollach_red", "camera": "wide_vista", "staging": "confrontation", "cast": ["char_celebrimbor", "char_pharazon"], "sceneLabel": "River Gwathló · Oath Against Westernesse"},
    "enc_235": {"biome": "umbar_armada", "landmark": "golden_armada", "celestial": "golden_dawn", "weather": "sea_spray", "palette": "umbar_gold", "camera": "harbor_pan", "staging": "overlooking", "cast": ["char_pharazon"], "sceneLabel": "Haven of Umbar · Horizon of Golden Sails"},
    "enc_261": {"biome": "akallabeth_wave", "landmark": "sacrificial_dome", "celestial": "bent_horizon", "weather": "lightning_bolts", "palette": "akallabeth_sea", "camera": "wide_vista", "staging": "ritual", "cast": ["char_pharazon", "char_amandil"], "sceneLabel": "Akallabêth · The Bending of the World"},
    "enc_275": {"biome": "orodruin_climax", "landmark": "lava_rivers", "celestial": "ash_plume", "weather": "ash_embers", "palette": "orodruin_ash", "camera": "wide_vista", "staging": "confrontation", "guise": "darklord", "cast": ["char_gandalf"], "sceneLabel": "Ash-Road of Orodruin · Parley With Gandalf"},
    "enc_276": {"biome": "orodruin_climax", "landmark": "narsil_aeglos", "celestial": "eclipse_sun", "weather": "ash_embers", "palette": "orodruin_ash", "camera": "duel_close", "staging": "duel", "cast": ["char_elendil", "char_gandalf"], "sceneLabel": "Slopes of Orodruin · Reckoning of Three Ages"},

    # ALL 12 SECRET CRUCIBLES
    "page_secret_01": {"biome": "aule_forge", "landmark": "anvil_of_aule", "celestial": "star_dome", "weather": "harmonic_waves", "palette": "cosmic_gold", "camera": "forge_hearth", "staging": "ritual", "guise": "mairon", "cast": ["char_aule"], "sceneLabel": "Secret Crucible I · Aulë's Unsung Chord"},
    "page_secret_02": {"biome": "almaren_lamps", "landmark": "two_lamps_pillars", "celestial": "two_lamps", "weather": "petals_nimloth", "palette": "spring_lamps", "camera": "cathedral_low", "staging": "solitary", "guise": "mairon", "cast": ["char_manwe"], "sceneLabel": "Secret Crucible II · Seed-Vault of Yavanna"},
    "page_secret_03": {"biome": "cuivienen_stars", "landmark": "star_waterfall", "celestial": "valacirca", "weather": "starlight", "palette": "cuivienen", "camera": "wide_vista", "staging": "overlooking", "guise": "regent", "cast": ["char_melian"], "sceneLabel": "Secret Crucible III · Silent Lake of Awakening"},
    "page_secret_04": {"biome": "menegroth_caves", "landmark": "girdle_veil", "celestial": "star_dome", "weather": "harmonic_waves", "palette": "doriath_mist", "camera": "cathedral_low", "staging": "confrontation", "guise": "regent", "cast": ["char_melian"], "sceneLabel": "Secret Crucible IV · Parley at the Girdle"},
    "page_secret_05": {"biome": "aule_forge", "landmark": "iron_crown_silmarils", "celestial": "two_trees_glow", "weather": "gold_dust", "palette": "eregion_silver", "camera": "forge_hearth", "staging": "confrontation", "guise": "regent", "cast": ["char_feanor"], "sceneLabel": "Secret Crucible V · Fëanor's Mirror"},
    "page_secret_06": {"biome": "eastern_steppes", "landmark": "star_waterfall", "celestial": "golden_dawn", "weather": "gold_dust", "palette": "eastern_ochre", "camera": "wide_vista", "staging": "overlooking", "guise": "regent", "plateKey": "beleriand", "cast": ["char_amandil"], "sceneLabel": "Secret Crucible VI · Dawn in Hildórien"},
    "page_secret_07": {"biome": "tol_in_gaurhoth", "landmark": "harp_of_finrod", "celestial": "silver_moon", "weather": "harmonic_waves", "palette": "gaurhoth_moon", "camera": "duel_close", "staging": "ritual", "guise": "gorthaur", "plateKey": "beleriand", "cast": ["char_finrod"], "sceneLabel": "Secret Crucible VII · Finrod's Final Chord"},
    "page_secret_08": {"biome": "angband_bastion", "landmark": "dragon_pyre", "celestial": "blood_moon", "weather": "ash_embers", "palette": "bragollach_red", "camera": "duel_close", "staging": "confrontation", "guise": "gorthaur", "plateKey": "beleriand", "cast": ["char_glaurung"], "sceneLabel": "Secret Crucible VIII · The Eye of Glaurung"},
    "page_secret_09": {"biome": "war_of_wrath", "landmark": "white_swan_ship", "celestial": "golden_dawn", "weather": "harmonic_waves", "palette": "wrath_dawn", "camera": "harbor_pan", "staging": "council", "guise": "penitent", "plateKey": "beleriand", "cast": ["char_eonwe", "char_gandalf"], "sceneLabel": "Secret Crucible IX · Eönwë & Olórin's Summons"},
    "page_secret_10": {"biome": "eregion_foundry", "landmark": "ring_crucible", "celestial": "silver_moon", "weather": "gold_dust", "palette": "eregion_silver", "camera": "forge_hearth", "staging": "council", "guise": "annatar", "plateKey": "numenor", "cast": ["char_celebrimbor"], "sceneLabel": "Secret Crucible X · The Unmarred Fourth Ring"},
    "page_secret_11": {"biome": "armenelos_citadel", "landmark": "white_tree_nimloth", "celestial": "star_dome", "weather": "starlight", "palette": "armenelos_sun", "camera": "balcony_high", "staging": "ritual", "guise": "zigur", "plateKey": "numenor", "cast": ["char_amandil"], "sceneLabel": "Secret Crucible XI · Master-Stone of Avallónë"},
    "page_secret_12": {"biome": "sammath_naur", "landmark": "one_ring_fire", "celestial": "void_rift", "weather": "ash_embers", "palette": "sammath_magma", "camera": "cathedral_low", "staging": "ritual", "guise": "darklord", "plateKey": "orodruin", "cast": ["char_melkor"], "sceneLabel": "Secret Crucible XII · Morgoth's Ring in Stone"},

    # ALL 12 TERMINAL ENDINGS
    "page_end_canon_shattered_ring": {"biome": "orodruin_climax", "landmark": "narsil_aeglos", "celestial": "eclipse_sun", "weather": "ash_embers", "palette": "orodruin_ash", "camera": "duel_close", "staging": "duel", "guise": "darklord", "cast": ["char_elendil", "char_amandil"], "sceneLabel": "Ending I · Severed Upon Orodruin"},
    "page_end_lord_of_the_earth":    {"biome": "barad_dur", "landmark": "one_ring_fire", "celestial": "golden_dawn", "weather": "gold_dust", "palette": "barad_obsidian", "camera": "balcony_high", "staging": "overlooking", "guise": "darklord", "cast": ["char_khamul"], "sceneLabel": "Ending II · Sovereign of the Iron Harmony"},
    "page_end_penitent_of_valinor":  {"biome": "war_of_wrath", "landmark": "white_swan_ship", "celestial": "two_trees_glow", "weather": "starlight", "palette": "wrath_dawn", "camera": "harbor_pan", "staging": "council", "guise": "penitent", "cast": ["char_aule", "char_manwe"], "sceneLabel": "Ending III · Before the Ring of Doom"},
    "page_end_architect_of_eregion": {"biome": "eregion_foundry", "landmark": "ring_crucible", "celestial": "golden_dawn", "weather": "gold_dust", "palette": "eregion_silver", "camera": "cathedral_low", "staging": "council", "guise": "annatar", "cast": ["char_celebrimbor", "char_galadriel"], "sceneLabel": "Ending IV · Unbroken Compact of Ost-in-Edhil"},
    "page_end_priest_king_numenor":  {"biome": "armenelos_citadel", "landmark": "golden_armada", "celestial": "eclipse_sun", "weather": "gold_dust", "palette": "armenelos_sun", "camera": "balcony_high", "staging": "overlooking", "guise": "zigur", "cast": ["char_pharazon"], "sceneLabel": "Ending V · Immortal Emperor of Westernesse"},
    "page_end_heir_of_angband":      {"biome": "bragollach_fire", "landmark": "iron_crown_silmarils", "celestial": "void_rift", "weather": "blood_rain", "palette": "bragollach_red", "camera": "cathedral_low", "staging": "solitary", "guise": "gorthaur", "cast": ["char_melkor"], "sceneLabel": "Ending VI · Gorthaur Unbound Over Ash"},
    "page_end_wraith_of_the_nine":   {"biome": "barad_dur", "landmark": "nine_thrones", "celestial": "blood_moon", "weather": "unlight_wisps", "palette": "lammoth_void", "camera": "cathedral_low", "staging": "procession", "guise": "darklord", "cast": ["char_khamul"], "sceneLabel": "Ending VII · King of the Unseen World"},
    "page_end_grey_compact_gandalf": {"biome": "eastern_steppes", "landmark": "two_lamps_pillars", "celestial": "silver_moon", "weather": "starlight", "palette": "siege_twilight", "camera": "wide_vista", "staging": "council", "guise": "regent", "cast": ["char_gandalf"], "sceneLabel": "Grey Ending VIII · The Grey Compact With Gandalf"},
    "page_end_reformed_fellowship":  {"biome": "eregion_foundry", "landmark": "world_sphere", "celestial": "golden_dawn", "weather": "gold_dust", "palette": "wrath_dawn", "camera": "wide_vista", "staging": "council", "guise": "penitent", "cast": ["char_gandalf", "char_elendil"], "sceneLabel": "Reformed Good Ending IX · Fellowship of the Grey Flame"},
    "page_secret_end_fourth_theme":  {"biome": "timeless_halls", "landmark": "world_sphere", "celestial": "two_trees_glow", "weather": "harmonic_waves", "palette": "cosmic_gold", "camera": "wide_vista", "staging": "council", "guise": "mairon", "cast": ["char_aule", "char_gandalf"], "sceneLabel": "Secret Ending X · The Fourth Theme of Arda"},
    "page_secret_end_ring_of_arda":  {"biome": "orodruin_climax", "landmark": "lava_rivers", "celestial": "void_rift", "weather": "harmonic_waves", "palette": "sammath_magma", "camera": "balcony_high", "staging": "ritual", "guise": "darklord", "cast": ["char_elendil"], "sceneLabel": "Secret Ending XI · Master of Morgoth's Ring"},
    "page_end_fallback":             {"biome": "orodruin_climax", "landmark": "thangorodrim_gate", "celestial": "ash_plume", "weather": "shadow_smoke", "palette": "siege_twilight", "camera": "wide_vista", "staging": "overlooking", "guise": "darklord", "cast": ["char_elendil"], "sceneLabel": "Ending XII · Long Twilight of the Second Age"},
}


def stable_seed(eid: str) -> int:
    digest = hashlib.sha256(f"silmarillion_scene_v1:{eid}".encode("utf-8")).digest()
    return int.from_bytes(digest[:4], "big") % 999983 + 17


def infer_cast(enc: Dict[str, Any], default_cast: List[str]) -> List[str]:
    title = enc.get("title") or ""
    prose = (enc.get("text_script") or {}).get("value") or ""
    scores: collections.Counter[str] = collections.Counter()
    for cid, pat in CHAR_PATTERNS:
        t_hits = len(pat.findall(title))
        p_hits = len(pat.findall(prose))
        if t_hits or p_hits:
            scores[cid] += t_hits * 6 + min(p_hits, 4) * 2

    # Also boost characters whose p1/p2 beliefs are actively read/mutated in this encounter
    raw = json.dumps(enc.get("options") or [])
    for cid, _ in CHAR_PATTERNS:
        if cid in raw:
            scores[cid] += 1

    if scores:
        top = [cid for cid, _ in scores.most_common(2)]
        return top
    return list(default_cast[:1])


def infer_biome_and_features(
    eid: str,
    spool_id: str,
    title: str,
    prose: str,
    seed: int,
) -> Dict[str, Any]:
    base = dict(SPOOL_DEFAULTS.get(spool_id, SPOOL_DEFAULTS["spool_01_ainulindale"]))
    txt = f"{title} {prose}".lower()

    biome = base["biome"]
    landmark = base["landmark"]
    celestial = base["celestial"]
    weather = base["weather"]
    pal_name = base["palette"]
    guise = base["guise"]

    # High-precision keyword specialization so consecutive scenes in the same spool differ vividly
    if any(k in txt for k in ("anvil", "forge", "smithy", "smithies", "furnace", "bellows", "alloy")):
        if spool_id in ("spool_01_ainulindale", "spool_02_two_lamps"):
            biome, landmark, weather, pal_name = "aule_forge", "anvil_of_aule", "forge_sparks", "aule_ember"
        elif spool_id in ("spool_13_eregion_rings", "spool_12_annatar_lindon"):
            biome, landmark, weather, pal_name = "eregion_foundry", "ring_crucible", "forge_sparks", "eregion_silver"
        elif spool_id in ("spool_14_war_elves", "spool_18_last_alliance"):
            biome, landmark, weather, pal_name = "sammath_naur", "one_ring_fire", "forge_sparks", "sammath_magma"
        else:
            biome, weather = "angband_bastion", "forge_sparks"

    if any(k in txt for k in ("lamp", "illuin", "ormal", "almaren")):
        biome, landmark, celestial, pal_name = "almaren_lamps", "two_lamps_pillars", "two_lamps", "spring_lamps"
        if any(k in txt for k in ("fall", "shatter", "topple", "broken", "ruin", "spill")):
            landmark, weather, pal_name = "broken_lamp", "ash_embers", "bragollach_red"

    if any(k in txt for k in ("cuiviénen", "awakening", "starlit waters", "quendi")):
        biome, landmark, celestial, weather, pal_name = "cuivienen_stars", "star_waterfall", "valacirca", "starlight", "cuivienen"

    if any(k in txt for k in ("utumno", "chain", "angainor", "iron pits", "captives")):
        biome, landmark, weather, pal_name = "utumno_pits", "chain_angainor", "ice_mist", "utumno_frost"

    if any(k in txt for k in ("ungoliant", "lammoth", "unlight", "web")):
        biome, landmark, celestial, weather, pal_name = "lammoth_unlight", "unlight_web", "void_rift", "unlight_wisps", "lammoth_void"

    if any(k in txt for k in ("menegroth", "doriath", "girdle", "thingol", "thousand caves")):
        biome, landmark, weather, pal_name = "menegroth_caves", "girdle_veil", "harmonic_waves", "doriath_mist"

    if any(k in txt for k in ("silmaril", "iron crown", "fëanor")):
        landmark = "iron_crown_silmarils"

    if any(k in txt for k in ("maedhros", "precipice", "thangorodrim")):
        landmark = "maedhros_precipice" if "maedhros" in txt else "thangorodrim_gate"

    if any(k in txt for k in ("tol sirion", "tol-in-gaurhoth", "werewolf", "draugluin", "bridge", "wolf-pit")):
        biome, landmark, celestial, pal_name = "tol_in_gaurhoth", "wolf_bridge", "blood_moon", "gaurhoth_moon"
        if any(k in txt for k in ("song", "harp", "finrod", "stanza", "wizardry")):
            landmark, weather = "harp_of_finrod", "harmonic_waves"

    if any(k in txt for k in ("taur-nu-fuin", "dorthonion", "vampire", "pine-dark")):
        biome, landmark, weather, pal_name = "taur_nu_fuin", "vampire_flight", "shadow_smoke", "taur_shadow"

    if any(k in txt for k in ("glaurung", "dragon", "ancalagon", "wyrm")):
        landmark, weather = "dragon_pyre", "ash_embers"

    if any(k in txt for k in ("gondolin", "ecthelion", "tuor", "idril", "maeglin")):
        biome, landmark, pal_name = "gondolin_ruin", "gondolin_fountain", "gondolin_flame"

    if any(k in txt for k in ("eönwë", "war of wrath", "swan-ship", "pavilions", "drowning")):
        biome, landmark, celestial, weather, pal_name = "war_of_wrath", "white_swan_ship", "golden_dawn", "sea_spray", "wrath_dawn"

    if any(k in txt for k in ("lindon", "mithlond", "havens", "círdan", "harlindon")):
        biome, landmark, weather, pal_name = "lindon_harbor", "mithlond_beacon", "sea_spray", "lindon_azure"

    if any(k in txt for k in ("khazad-dûm", "moria", "narvi", "west-gate", "doors of durin")):
        biome, landmark, celestial, pal_name = "eregion_foundry", "doors_of_durin", "silver_moon", "cuivienen"

    if any(k in txt for k in ("galadriel", "mirror")):
        landmark, weather = "mirror_of_galadriel", "starlight"

    if any(k in txt for k in ("sammath naur", "cracks of doom", "forging of the one")):
        biome, landmark, weather, pal_name = "sammath_naur", "one_ring_fire", "forge_sparks", "sammath_magma"

    if any(k in txt for k in ("barad-dûr", "dark tower", "scaffolding", "obsidian")):
        biome, pal_name = "barad_dur", "barad_obsidian"

    if any(k in txt for k in ("nazgûl", "nine crowns", "nine", "ringwraith", "unseen")):
        if spool_id in ("spool_15_nine_and_seven", "spool_18_last_alliance"):
            landmark, weather = "nine_thrones", "unlight_wisps"

    if any(k in txt for k in ("rhûn", "harad", "khand", "hildórien", "eastern", "steppe", "highways")):
        biome, weather, pal_name = "eastern_steppes", "gold_dust", "eastern_ochre"

    if any(k in txt for k in ("umbar", "armada", "sails", "galleon", "haven", "fleet")):
        biome, landmark, weather, pal_name = "umbar_armada", "golden_armada", "sea_spray", "umbar_gold"

    if any(k in txt for k in ("nimloth", "white tree", "armenelos", "rómenna", "sceptre", "libraries")):
        biome, landmark, pal_name = "armenelos_citadel", "white_tree_nimloth", "armenelos_sun"
        if "nimloth" in txt or "white tree" in txt:
            weather = "petals_nimloth"

    if any(k in txt for k in ("temple", "dome", "sacrifice", "altar", "lightning", "eagle")):
        biome, landmark, celestial, weather, pal_name = "temple_of_melkor", "sacrificial_dome", "eagle_storm", "lightning_bolts", "temple_smoke"

    if any(k in txt for k in ("akallabêth", "wave", "bending", "abyssal", "drowned", "bent seas")):
        biome, celestial, weather, pal_name = "akallabeth_wave", "bent_horizon", "sea_spray", "akallabeth_sea"

    if any(k in txt for k in ("dagorlad", "minas ithil", "last alliance", "orodruin", "narsil", "aeglos")):
        biome, landmark, pal_name = "orodruin_climax", "narsil_aeglos", "orodruin_ash"

    # Derive unique encounter-specific camera, staging, lighting, and subtle palette variation from seed
    camera = CAMERAS[seed % len(CAMERAS)]
    if biome in ("aule_forge", "eregion_foundry", "sammath_naur"):
        camera = ["forge_hearth", "cathedral_low", "duel_close"][seed % 3]
    elif biome in ("lindon_harbor", "umbar_armada", "war_of_wrath", "akallabeth_wave"):
        camera = ["harbor_pan", "wide_vista", "balcony_high"][seed % 3]
    elif biome in ("timeless_halls", "menegroth_caves", "temple_of_melkor", "utumno_pits"):
        camera = ["cathedral_low", "balcony_high", "wide_vista"][seed % 3]

    lighting_opts = ["left_warm", "right_cold", "backlit_fire", "top_celestial", "underlit_magma", "dual_clash"]
    if pal_name in ("sammath_magma", "bragollach_red", "orodruin_ash", "aule_ember"):
        lighting = ["underlit_magma", "backlit_fire", "dual_clash"][seed % 3]
    elif pal_name in ("cosmic_gold", "wrath_dawn", "spring_lamps", "armenelos_sun"):
        lighting = ["top_celestial", "left_warm", "dual_clash"][seed % 3]
    elif pal_name in ("utumno_frost", "cuivienen", "gaurhoth_moon", "lammoth_void"):
        lighting = ["right_cold", "backlit_fire", "top_celestial"][seed % 3]
    else:
        lighting = lighting_opts[seed % len(lighting_opts)]

    staging = STAGINGS[(seed // 7) % len(STAGINGS)]
    if any(k in txt for k in ("duel", "battle", "strike", "clash", "assault", "fight")):
        staging = "duel"
    elif any(k in txt for k in ("council", "parley", "audience", "greeting", "meeting", "treaty")):
        staging = "council"
    elif any(k in txt for k in ("forging", "ritual", "temple", "altar", "oath", "crown")):
        staging = "ritual"
    elif any(k in txt for k in ("watching", "spy", "overlook", "horizon", "march", "counting")):
        staging = "overlooking"

    # Extract concise poetic scene label directly from encounter title
    short_title = title.replace("[Secret] ", "").split("—")[0].strip()
    if len(short_title) > 34:
        short_title = short_title[:33].rsplit(" ", 1)[0] + "…"
    biome_nice = biome.replace("_", " ").title()
    scene_label = f"{biome_nice} · {short_title}"

    return {
        "biome": biome,
        "landmark": landmark,
        "celestial": celestial,
        "weather": weather,
        "palette": PALETTES[pal_name],
        "paletteName": pal_name,
        "lighting": lighting,
        "camera": camera,
        "staging": staging,
        "guise": guise,
        "plateKey": base["plate"],
        "plateBlend": round(0.10 + ((seed % 9) * 0.014), 3),
        "sceneLabel": scene_label,
    }


def main() -> int:
    sw = json.loads(STORYWORLD_PATH.read_text(encoding="utf-8"))
    manifest: Dict[str, Dict[str, Any]] = {}

    used_biomes = collections.Counter()
    used_landmarks = collections.Counter()
    used_celestials = collections.Counter()
    used_weathers = collections.Counter()
    used_guises = collections.Counter()
    used_chars = collections.Counter()
    fingerprints = set()

    for idx, enc in enumerate(sw["encounters"]):
        eid = enc["id"]
        spool_id = (enc.get("connected_spools") or ["spool_01_ainulindale"])[0]
        title = enc.get("title") or eid
        prose = (enc.get("text_script") or {}).get("value") or ""
        seed = stable_seed(eid)

        base = SPOOL_DEFAULTS.get(spool_id, SPOOL_DEFAULTS["spool_01_ainulindale"])
        spec = infer_biome_and_features(eid, spool_id, title, prose, seed)
        cast = infer_cast(enc, base["cast"])

        if eid in CURATED_OVERRIDES:
            ov = CURATED_OVERRIDES[eid]
            for k, v in ov.items():
                if k == "palette" and isinstance(v, str):
                    spec["palette"] = PALETTES[v]
                    spec["paletteName"] = v
                elif k == "cast":
                    cast = list(v)
                else:
                    spec[k] = v

        # Ensure every encounter has deterministic unique geometry seed & accents
        entry = {
            "id": eid,
            "index": idx,
            "spoolId": spool_id,
            "sceneLabel": spec["sceneLabel"],
            "biome": spec["biome"],
            "landmark": spec["landmark"],
            "celestial": spec["celestial"],
            "weather": spec["weather"],
            "lighting": spec["lighting"],
            "camera": spec["camera"],
            "staging": spec["staging"],
            "sauronGuise": spec["guise"],
            "cast": cast,
            "palette": spec["palette"],
            "plateKey": spec["plateKey"],
            "plateBlend": spec["plateBlend"],
            "seed": seed,
        }
        manifest[eid] = entry

        used_biomes[entry["biome"]] += 1
        used_landmarks[entry["landmark"]] += 1
        used_celestials[entry["celestial"]] += 1
        used_weathers[entry["weather"]] += 1
        used_guises[entry["sauronGuise"]] += 1
        used_chars["char_sauron"] += 1
        for c in entry["cast"]:
            used_chars[c] += 1
        fingerprints.add((entry["biome"], entry["landmark"], entry["celestial"], entry["seed"]))

    # Strict architectural assertions
    assert len(manifest) == 300, f"Expected 300 scenes, got {len(manifest)}"
    assert len(fingerprints) == 300, f"Expected 300 unique visual fingerprints, got {len(fingerprints)}"
    all_chars = {c["id"] for c in sw["characters"]}
    missing_chars = sorted(all_chars - set(used_chars.keys()))
    assert not missing_chars, f"Characters never staged in scenes: {missing_chars}"

    missing_biomes = sorted(set(BIOMES) - set(used_biomes.keys()))
    missing_landmarks = sorted(set(LANDMARKS) - set(used_landmarks.keys()))
    missing_celestials = sorted(set(CELESTIALS) - set(used_celestials.keys()))
    missing_weathers = sorted(set(WEATHERS) - set(used_weathers.keys()))
    assert not missing_biomes, f"Unused biomes: {missing_biomes}"
    assert not missing_landmarks, f"Unused landmarks: {missing_landmarks}"
    assert not missing_celestials, f"Unused celestials: {missing_celestials}"
    assert not missing_weathers, f"Unused weathers: {missing_weathers}"

    header = (
        "/**\n"
        " * Auto-generated & curated 300-Encounter Scene Design Manifest for\n"
        " * 'Mairon: A Silmarillion of Order and Shadow'.\n"
        " *\n"
        " * Maps ALL 300 encounters 1:1 to bespoke procedural canvas backgrounds\n"
        " * (24 Silmarillion biomes, 28 focal landmarks, 12 celestials, 12 weather FX,\n"
        " * 6 camera framings, 7 Sauron guises, and staged 20-character cast).\n"
        " */\n\n"
    )
    js_body = (
        f"export const SCENE_BIOMES = {json.dumps(BIOMES, ensure_ascii=False)};\n"
        f"export const SCENE_LANDMARKS = {json.dumps(LANDMARKS, ensure_ascii=False)};\n"
        f"export const SCENE_CELESTIALS = {json.dumps(CELESTIALS, ensure_ascii=False)};\n"
        f"export const SCENE_WEATHERS = {json.dumps(WEATHERS, ensure_ascii=False)};\n"
        f"export const SCENE_MANIFEST = {json.dumps(manifest, ensure_ascii=False, separators=(',', ':'))};\n"
    )
    OUT_MJS.write_text(header + js_body, encoding="utf-8", newline="\n")

    print(
        f"Generated {OUT_MJS.name}: {len(manifest)}/300 unique encounter scenes | "
        f"{len(used_chars)}/20 characters staged | {len(used_biomes)}/24 biomes | "
        f"{len(used_landmarks)}/28 landmarks | {len(used_celestials)}/12 celestials | "
        f"{len(used_weathers)}/12 weathers | {len(used_guises)}/7 Sauron guises "
        f"({OUT_MJS.stat().st_size / 1024:.1f} KB)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
