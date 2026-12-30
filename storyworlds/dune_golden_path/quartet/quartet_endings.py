#!/usr/bin/env python3
"""All 48 Bespoke Epilogue Endings across the 4-Book Dune Quartet (12 Endings per Book).

Every Book has:
  - 8 distinct primary/divergent endings (canonical continuation + major alternate paths)
  - 3 explicit Metric-Distance Secret / Super-Secret Endings (`page_secret_*`)
    gated via weighted L1 metric distance (Absolute Value + Addition + Multiplication)
    plus positive Dune Power mastery (`Power_Voice`, `Power_Prescience`, `Power_OtherMemory`, etc.)
  - 1 Universal Low-Priority Fallback Ending (`page_end_fallback`, acceptability=true, des=-0.25)

Also builds the Book-Finale Grand Ending Router (`b{B}_a12_e24`) for both:
  - Standalone 300-encounter Book mode (routes cleanly across all 12 Book endings)
  - Unified 1,200-encounter Quartet mode (Books I-III route ~90% forward to Book B+1
    and ~10% into optional counterfactual/secret Book endings; Book IV routes across all 12 grand endings).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from quartet.math_dsl import (
    bptr,
    eff_coupled_nudge,
    eff_metric_nudge,
    eff_nudge,
    l1_dist_point,
    make_encounter,
    make_option,
    make_reaction,
    num_const,
    op_add,
    op_and,
    op_cmp,
    op_mul,
    op_or,
    power_gate_performability,
    power_gate_visibility,
    secret_ending_metric_gate,
    weighted_l1_metric,
)
from quartet.quartet_bible import BOOK_ENDING_IDS, book_encounter_ids


# ---------------------------------------------------------------------------
# Metric-Distance Ending Specs for Each of the 4 Books (12 per Book = 48 Total)
# ---------------------------------------------------------------------------

def _ending_specs_for_book(book_num: int) -> List[Dict[str, Any]]:
    if book_num == 1:
        return [
            {
                "id": "page_end_b1_lion_throne_jihad",
                "title": "The Lion Throne and the Twelve-Year Storm",
                "text": (
                    "\"He who can destroy a thing controls a thing.\" — Muad'Dib, On the Floor of Arrakeen.\n\n"
                    "Emperor Shaddam IV bows his defeated head while Guild Steersmen tremble at your threat of the "
                    "Water of Death. Princess Irulan accepts a loveless crown; Chani stands fiercely beside you in "
                    "truth. From the shattered Shield Wall, ten thousand Fedaykin carry the green-and-black Atreides "
                    "banner aboard waiting Heighliners. You have won the Known Universe utterly—and unleashed the "
                    "terrible twelve-year Jihad that awaits Book II: Dune Messiah."
                ),
                "pole": [("char_atreides", "Jihad_Restraint", 0.55, 0.55), ("char_atreides", "Prescience_Humility", 0.50, 0.45)],
                "power": "Power_Prescience",
                "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Jihad_Restraint"), num_const(-0.35)), op_cmp("GTE", bptr("char_atreides", "Prescience_Humility"), num_const(-0.35))),
                "rxn_text": "Your blue-within-blue gaze seals the Guild's surrender as Fremen legions surge toward orbit, launching the Atreides dynasty into the fire of the twelve-year Jihad.",
            },
            {
                "id": "page_end_b1_restrained_imperium",
                "title": "The Reluctant Emperor of Arrakeen",
                "text": (
                    "\"No prophet ever commanded the storm he summoned, yet a disciplined ruler can build dikes "
                    "against the worst of the flood.\" — Princess Irulan, Private Chronicle.\n\n"
                    "Taking the Golden Lion Throne with somber restraint, you bind the Qizarate elders under strict "
                    "imperial writ and forbid the sterilization of surrendering worlds. Great Houses still rise in "
                    "defiance across the Imperium, forcing years of bitter campaigns—yet millions of innocent "
                    "billions survive because Muad'Dib refused to let worship erase Atreides honor."
                ),
                "pole": [("char_atreides", "Jihad_Restraint", -0.55, 0.55), ("char_atreides", "Fremen_Empire", -0.35, 0.45)],
                "power": "Power_Mentat",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Jihad_Restraint"), num_const(0.45)), op_cmp("GTE", bptr("char_atreides", "Power_Mentat"), num_const(0.10))),
                "rxn_text": "Issuing strict edicts of mercy before the Landsraad envoys, you claim the Imperial seal while hedging the Qizarate zealots inside iron legal restraints.",
            },
            {
                "id": "page_end_b1_sietch_sovereignty",
                "title": "Naib of the Free Sietches",
                "text": (
                    "\"A Fremen does not trade the open bled for velvet cushions without losing the seal of his "
                    "stillsuit.\" — Naib Stilgar, Council of Tabr.\n\n"
                    "Refusing to drown Sietch Tabr inside imperial pomp, you govern Arrakis as a federation of "
                    "sovereign sietches while holding the Great Houses at bay through Guild tribute alone. "
                    "Stilgar remains your equal friend rather than a kneeling worshipper, Chani smiles without "
                    "shadow, and the desert keeps its fierce, unbroken water-discipline."
                ),
                "pole": [("char_atreides", "Fremen_Empire", 0.65, 0.55), ("char_atreides", "Power_DesertWay", 0.55, 0.45)],
                "power": "Power_DesertWay",
                "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Fremen_Empire"), num_const(-0.15)), op_cmp("GTE", bptr("char_atreides", "Power_DesertWay"), num_const(0.12))),
                "rxn_text": "Casting aside Corrino robes for weathered stillsuit fabric, you bind the victory to Sietch Tabr's ancient Naib brotherhood rather than an off-world throne.",
            },
            {
                "id": "page_end_b1_guild_water_chokehold",
                "title": "The Melange Monopoly",
                "text": (
                    "\"Spice is the blood of space; pinch the vein and every Great House kneels without drawing a "
                    "single blade.\" — CHOAM Directorate Secret Minute.\n\n"
                    "With the Water of Death primed beneath the southern erg, you seize the Guild's orbital "
                    "navigation monopoly and restructure CHOAM around an absolute Atreides spice chokehold. "
                    "Even without mass slaughter, the Imperium bends to your ledgers—though hidden laboratories "
                    "on Ix and Tleilax already plot to break your solitary grip."
                ),
                "pole": [("char_atreides", "Ecology_Spice", -0.55, 0.55), ("char_atreides", "Power_Mentat", 0.55, 0.45)],
                "power": "Power_Mentat",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Ecology_Spice"), num_const(0.45)), op_cmp("GTE", bptr("char_atreides", "Power_Mentat"), num_const(0.12))),
                "rxn_text": "Holding the pre-spice mass hostage before trembling Navigators, you turn melange scarcity itself into an iron lever over CHOAM and every Great House.",
            },
            {
                "id": "page_end_b1_desert_refusal",
                "title": "Usul of the Deep Bled",
                "text": (
                    "\"A man may step off the golden track only once, before the first legion boards a Heighliner.\" "
                    "— Apocryphal Drafts of Princess Irulan.\n\n"
                    "Shattering Duke Leto's signet on the limestone floor of Arrakeen, you refuse both crown and "
                    "prophecy before the Qizarate can ever be born. Leaving Stilgar to guard a fiercely neutral "
                    "Arrakis, you walk southward with Chani into the unmapped erg. Sixty-one billion lives are "
                    "spared the Jihad, and Usul grows old as a mortal man beneath two pale moons."
                ),
                "pole": [("char_atreides", "Golden_Path", -0.55, 0.55), ("char_atreides", "Jihad_Restraint", -0.55, 0.45)],
                "power": "Power_DesertWay",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Golden_Path"), num_const(0.50)), op_cmp("LTE", bptr("char_atreides", "Jihad_Restraint"), num_const(0.35))),
                "rxn_text": "Duke Leto's ring cracks cleanly against stone as you renounce imperial war, taking Chani's warm hand and vanishing into the deep southern dunes.",
            },
            {
                "id": "page_end_b1_bene_gesserit_concord",
                "title": "The Wallach IX Concordat",
                "text": (
                    "\"We waited ninety generations for a mind wide enough to bridge both halves of memory—only "
                    "to learn he would negotiate as an equal.\" — Reverend Mother Gaius Helen Mohiam.\n\n"
                    "Rather than crushing the Sisterhood on the throne floor, you forge an uneasy constitutional "
                    "concord with Lady Jessica, Mohiam, and Princess Irulan. The Bene Gesserit gain formal "
                    "counsel inside the new Imperium in exchange for dismantling the Missionaria Protectiva's "
                    "fanatical liturgies—trading total dominance for institutional stability."
                ),
                "pole": [("char_atreides", "Bene_Gesserit_Autonomy", -0.55, 0.55), ("char_atreides", "Power_Voice", 0.55, 0.45)],
                "power": "Power_Voice",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Bene_Gesserit_Autonomy"), num_const(0.45)), op_cmp("GTE", bptr("char_atreides", "Power_Voice"), num_const(0.12))),
                "rxn_text": "Lowering the blade before a stunned Reverend Mother, you bind Wallach IX and House Corrino into a negotiated compact that reins in messianic chaos.",
            },
            {
                "id": "page_end_b1_feyd_kanly_cost",
                "title": "Blood on the Throne Floor",
                "text": (
                    "\"Kanly demands payment in full, and the poison on a Harkonnen spur never truly washes out "
                    "of a dynasty.\" — Gurney Halleck, Ballad of Arrakeen.\n\n"
                    "Your duel with Feyd-Rautha leaves scars deeper than blade-cuts. Using brutal prana-bindu "
                    "lethality to crush both Harkonnen and Sardaukar resistance without mercy, you inherit a "
                    "terrified court where every ally measures your smile like a drawn knife—a dark foreshadowing "
                    "of the ancestral Baron waiting inside Atreides blood."
                ),
                "pole": [("char_atreides", "Ancestral_Self", -0.45, 0.55), ("char_atreides", "Power_Weirding", 0.55, 0.45)],
                "power": "Power_Weirding",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Ancestral_Self"), num_const(0.55)), op_cmp("GTE", bptr("char_atreides", "Power_Weirding"), num_const(0.12))),
                "rxn_text": "Your crysknife ends Feyd-Rautha in cold, merciless fury; the victorious court bows in silent terror as Harkonnen ruthlessness seeps into the Atreides crown.",
            },
            {
                "id": "page_end_b1_kynes_green_oath",
                "title": "Liet-Kynes's Green Covenant",
                "text": (
                    "\"No more terrible disaster could befall your people than for them to fall into the hands of "
                    "a Hero—unless they forget the planet beneath their feet.\" — Pardot Kynes.\n\n"
                    "Dedicating imperial wealth to Liet-Kynes's ecological blueprint while protecting a sacred "
                    "deep-erg reserve for Shai-Hulud, you open the southern catchment basins in measured stages. "
                    "Arrakis begins a slow, balanced bloom where water and worm coexist—setting a delicate "
                    "ecological test for the generations to come."
                ),
                "pole": [("char_atreides", "Ecology_Spice", 0.65, 0.55), ("char_atreides", "Golden_Path", 0.45, 0.45)],
                "power": "Power_DesertWay",
                "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Ecology_Spice"), num_const(-0.15)), op_cmp("GTE", bptr("char_atreides", "Golden_Path"), num_const(-0.15))),
                "rxn_text": "Summoning Kynes's hidden planetologists beside the Naibs, you consecrate the victory to balanced terraforming that guards both dew-collectors and Shai-Hulud.",
            },
            # --- 3 METRIC-DISTANCE SECRET ENDINGS (BOOK I) ---
            {
                "id": "page_secret_b1_fenring_blindspot",
                "title": "Secret Epilogue: Count Fenring's Silent Horizon",
                "text": (
                    "\"Between two genetic errors passes a silent mercy that no oracle can map.\" — Sealed "
                    "Memoir of Lady Margot Fenring.\n\n"
                    "Standing across the throne floor from Count Hasimir Fenring, your calibrated metric balance "
                    "between prescience and genuine humility lets you recognize a brother outside every chart. "
                    "Fenring pockets his hidden blade and slips you the secret key to prescient blindness—planting "
                    "the first seed of human freedom three thousand five hundred years before Siona."
                ),
                "secret": True,
                "pole": [("char_atreides", "Prescience_Humility", 0.0, 0.50), ("char_atreides", "Bene_Gesserit_Autonomy", 0.40, 0.50)],
                "power": "Power_Prescience",
                "acc": secret_ending_metric_gate(
                    [("char_atreides", "Prescience_Humility", 0.0, 0.55), ("char_atreides", "Bene_Gesserit_Autonomy", 0.35, 0.45)],
                    max_dist=0.58,
                    power_prop="Power_Prescience",
                    min_power=0.10,
                ),
                "rxn_text": "Recognizing the prescient void humming around Count Fenring, you step off the oracle's iron rail and exchange one silent nod that breaks prophecy's monopoly.",
            },
            {
                "id": "page_secret_b1_voice_of_the_maker",
                "title": "Secret Epilogue: The Voice That Stilled the Storm",
                "text": (
                    "\"When the Bene Gesserit Voice speaks without vanity, even a Reverend Mother hears the "
                    "desert wind inside her own ribs.\" — Sietch Tabr Oral History.\n\n"
                    "Your mastery of the Voice and Other Memory reaches crystalline precision on the floor of "
                    "Arrakeen. With three quiet words pitched to the exact harmonic of Guild fear, Bene Gesserit "
                    "pride, and Fremen devotion, you shatter the cycle of revenge without spilling another drop "
                    "of blood—teaching every faction that mastery begins with self-command."
                ),
                "secret": True,
                "pole": [("char_atreides", "Power_Voice", 0.65, 0.50), ("char_atreides", "Ancestral_Self", 0.55, 0.50)],
                "power": "Power_Voice",
                "acc": secret_ending_metric_gate(
                    [("char_atreides", "Power_Voice", 0.55, 0.50), ("char_atreides", "Ancestral_Self", 0.45, 0.50)],
                    max_dist=0.58,
                    power_prop="Power_Voice",
                    min_power=0.12,
                ),
                "rxn_text": "Pitching the Voice with faultless Bene Gesserit resonance, you silence Mohiam, Shaddam, and the war-roar alike—opening an impossible path of lucid peace.",
            },
            {
                "id": "page_secret_b1_zensunni_balance",
                "title": "Secret Epilogue: The Zensunni Water-Measure",
                "text": (
                    "\"Give moisture to the dead, restrain the knife among the living, and never mistake a "
                    "stillsuit for a crown.\" — Old Zensunni Proverb.\n\n"
                    "Holding Fremen water-discipline, ecological stewardship, and mercy in tight geometric "
                    "equilibrium, you strip the Missionaria Protectiva's messianic poison from Muad'Dib's name. "
                    "Astaghfirullah: you remain neither god nor tyrant, and the desert learns to breathe without "
                    "burning the stars."
                ),
                "secret": True,
                "pole": [("char_atreides", "Fremen_Empire", 0.45, 0.50), ("char_atreides", "Jihad_Restraint", -0.40, 0.50)],
                "power": "Power_DesertWay",
                "acc": secret_ending_metric_gate(
                    [("char_atreides", "Fremen_Empire", 0.45, 0.50), ("char_atreides", "Jihad_Restraint", -0.35, 0.50)],
                    max_dist=0.58,
                    power_prop="Power_DesertWay",
                    min_power=0.10,
                ),
                "rxn_text": "Balancing Sietch water-discipline cleanly against mercy, you disarm the engineered messiah myth before the first Heighliner can lift off for holy war.",
            },
            {
                "id": "page_end_fallback",
                "title": "Dust Upon the Arrakeen Wind",
                "text": (
                    "\"Between Caladan's sea and Dune's erg, history rarely keeps the neat borders drawn by "
                    "chroniclers.\" — Marginalia in the Arrakeen Archives.\n\n"
                    "The storm over Arrakeen subsides into an uncertain dawn. House Atreides holds the planet, "
                    "the Guild bargains warily from orbit, and the Fremen look toward the southern erg wondering "
                    "whether Paul Muad'Dib will become their liberator, their emperor, or simply one more ghost "
                    "carried away by the Coriolis wind."
                ),
                "fallback": True,
                "acc": True,
                "rxn_text": "Competing loyalties to House, Sietch, Sisterhood, and desert pull the final hour into wary equilibrium as Arrakis exhales beneath twin pale moons.",
            },
        ]

    if book_num == 2:
        return [
            {
                "id": "page_end_b2_blind_walk_legacy",
                "title": "Into the Deep Bled: The Blind Man Belongs to Shai-Hulud",
                "text": (
                    "\"Now I am free.\" — Paul Muad'Dib, Surrendering the Signet Ring.\n\n"
                    "Chani is gone; Scytale lies dead by a crysknife thrown through infant Leto's eyes; Hayt has "
                    "shattered his Tleilaxu cage to stand once more as Duncan Idaho. Refusing metal eyes and the "
                    "corpse-worship of the Qizarate, you leave the twins to Alia and Stilgar and walk blind into "
                    "the scorching southern erg—breaking the messiah's myth so Book III: Children of Dune may begin."
                ),
                "pole": [("char_atreides", "Fremen_Empire", 0.55, 0.50), ("char_atreides", "Golden_Path", 0.45, 0.50)],
                "power": "Power_DesertWay",
                "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Fremen_Empire"), num_const(-0.20)), op_cmp("GTE", bptr("char_atreides", "Golden_Path"), num_const(-0.20))),
                "rxn_text": "Placing the ducal signet into Stilgar's weathered palm, you turn your burned sockets southward and step freely into Shai-Hulud's empty desert.",
            },
            {
                "id": "page_end_b2_hayt_reborn_oath",
                "title": "Duncan Idaho Awakened: The Shield of the Twins",
                "text": (
                    "\"They gave me silver eyes to kill a friend, and instead woke the swordmaster who swore to "
                    "guard his children.\" — Duncan Idaho, Sietch Tabr.\n\n"
                    "The agony of resisting Bijaz's murder-trigger breaks the Tleilaxu wall completely, fusing "
                    "Mentat precision with Ginaz steel inside Duncan Idaho. Binding himself to Alia and the "
                    "newborn twins with fierce clarity, Duncan roots out the remaining Wallach IX agents across "
                    "Arrakeen before the Regency can rot."
                ),
                "pole": [("char_atreides", "Power_Weirding", 0.55, 0.50), ("char_atreides", "Ancestral_Self", 0.55, 0.50)],
                "power": "Power_Weirding",
                "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Power_Weirding"), num_const(0.12)), op_cmp("GTE", bptr("char_atreides", "Ancestral_Self"), num_const(-0.15))),
                "rxn_text": "Silver eyes widening with sudden mortal fire, Duncan snaps his conditioning in half and raises his blade between the cradle and every lurking assassin.",
            },
            {
                "id": "page_end_b2_qizarate_martyrdom",
                "title": "The Relic of the Priesthood",
                "text": (
                    "\"Korba wanted a dead god whose tongue could no longer contradict the temple treasury.\" "
                    "— Harq al-Ada, History of the Qizarate.\n\n"
                    "Before your departure can strip the priesthood of its authority, Qizarate zealots turn the "
                    "Stone Burner and Chani's death into blazing liturgy. Korba's faction escapes the purge, "
                    "canonizing the blind Emperor while wrapping Arrakeen's marble corridors in gilded fanaticism."
                ),
                "pole": [("char_atreides", "Jihad_Restraint", 0.55, 0.55), ("char_atreides", "Fremen_Empire", -0.45, 0.45)],
                "power": "Power_Voice",
                "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Jihad_Restraint"), num_const(-0.35)), op_cmp("LTE", bptr("char_atreides", "Fremen_Empire"), num_const(0.45))),
                "rxn_text": "Chanting priests seize the tragedy before the dust settles, embalming Muad'Dib's agony into a gilded state church that rules in his silent name.",
            },
            {
                "id": "page_end_b2_ghola_chani_tupile",
                "title": "The Gilded Exile of Tupile",
                "text": (
                    "\"What is an empire weighed against one beloved hand returned from the grave?\" — Scytale, "
                    "Dispatch to Bandalong.\n\n"
                    "Broken by grief over Sietch Tabr's birth-chamber, you surrender your CHOAM shares and abdicate "
                    "to the Conspiracy for Scytale's whispered bargain. Aboard a Guild ship bound for sanctuary "
                    "Tupile, you wait beside an axolotl tank for a resurrected Chani—knowing her smile hides a "
                    "chain while the Golden Path slips into shadow."
                ),
                "pole": [("char_atreides", "Golden_Path", -0.55, 0.55), ("char_atreides", "Fremen_Empire", -0.45, 0.45)],
                "power": "Power_Mentat",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Golden_Path"), num_const(0.50)), op_cmp("LTE", bptr("char_atreides", "Fremen_Empire"), num_const(0.45))),
                "rxn_text": "Unable to bear the silence where Chani breathed, you sign away the Imperium for Scytale's axolotl promise and board a ship bound for hidden Tupile.",
            },
            {
                "id": "page_end_b2_alia_temple_regency",
                "title": "Regent St. Alia of the Knife",
                "text": (
                    "\"She held the Imperium upright with adolescent hands while ten thousand dead ancestors "
                    "whispered behind her eyes.\" — Princess Irulan, Chronicle of the Regency.\n\n"
                    "Entrusting absolute power to your pre-born sister, you watch Alia ascend the crimson dais "
                    "of her Temple with terrifying composure. The Great Houses tremble before St. Alia of the "
                    "Knife—yet in the stillness after midnight, an ancient Harkonnen chuckle stirs behind her "
                    "other-memory wall."
                ),
                "pole": [("char_atreides", "Ancestral_Self", -0.50, 0.55), ("char_atreides", "Power_OtherMemory", 0.55, 0.45)],
                "power": "Power_OtherMemory",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Ancestral_Self"), num_const(0.55)), op_cmp("GTE", bptr("char_atreides", "Power_OtherMemory"), num_const(0.12))),
                "rxn_text": "Alia takes the Regent's staff with glowing spice-blue eyes, sealing the Imperium beneath her Temple even as ancestral whispers crowd her skull.",
            },
            {
                "id": "page_end_b2_irulan_penitent_chronicle",
                "title": "Irulan's Penitent Oath",
                "text": (
                    "\"I helped weave the snare that killed his Beloved, and spent the rest of my life guarding "
                    "her children from my own Sisterhood.\" — Princess Irulan.\n\n"
                    "Shattered by remorse at Sietch Tabr, Irulan breaks forever with Wallach IX and kneels "
                    "beside Chani's empty bier. Spared by your mercy, she becomes the fierce, watchful tutor of "
                    "Leto II and Ghanima—rebuilding imperial statecraft with quiet honesty from inside the sietch."
                ),
                "pole": [("char_atreides", "Bene_Gesserit_Autonomy", -0.50, 0.55), ("char_atreides", "Jihad_Restraint", -0.50, 0.45)],
                "power": "Power_Voice",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Bene_Gesserit_Autonomy"), num_const(0.50)), op_cmp("LTE", bptr("char_atreides", "Jihad_Restraint"), num_const(0.35))),
                "rxn_text": "Weeping without courtly mask, Irulan renounces Mohiam's conspiracy and swears an unbreakable vow to shield the Atreides twins with her life.",
            },
            {
                "id": "page_end_b2_guild_edric_partition",
                "title": "Navigator Edric's Amber Partition",
                "text": (
                    "\"One mutated steersman in orange gas blinded an emperor who could see ten thousand years.\" "
                    "— Guild High Council Memorandum.\n\n"
                    "Using Edric's prescient fog to fracture the Keep's authority, the Spacing Guild and Bene "
                    "Tleilaxu force a quiet commercial partition of Arrakis's spice quotas. The Atreides keep "
                    "the throne in title while the Consortium reclaims the lanes between stars—deferring the "
                    "Golden Path into an age of shadowed trade wars."
                ),
                "pole": [("char_atreides", "Ecology_Spice", -0.50, 0.55), ("char_atreides", "Bene_Gesserit_Autonomy", -0.45, 0.45)],
                "power": "Power_Mentat",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Ecology_Spice"), num_const(0.50)), op_cmp("GTE", bptr("char_atreides", "Power_Mentat"), num_const(0.12))),
                "rxn_text": "Drifting behind his tank of amber spice gas, Edric forces a commercial partition that breaks the absolute Atreides chokehold on orbital spice.",
            },
            {
                "id": "page_end_b2_twin_oracle_fracture",
                "title": "The Broken Track of Prescience",
                "text": (
                    "\"He had foreseen one daughter, and wept with terror and joy when a hidden son opened his "
                    "eyes.\" — Sietch Tabr Birth-Scroll.\n\n"
                    "The unforeseen arrival of twin pre-born heirs shatters your iron prescient lock completely. "
                    "For the first time in fourteen years you cannot see the next step ahead—and in that dark, "
                    "terrifying blindness you recognize the dawn of a future your son Leto II will dare to finish."
                ),
                "pole": [("char_atreides", "Prescience_Humility", -0.55, 0.55), ("char_atreides", "Tyranny_Scattering", 0.50, 0.45)],
                "power": "Power_Prescience",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Prescience_Humility"), num_const(0.45)), op_cmp("GTE", bptr("char_atreides", "Tyranny_Scattering"), num_const(-0.15))),
                "rxn_text": "When two infant cries break across the chamber instead of one, your locked vision shatters into starlight—freeing you at last from the prescient prison.",
            },
            # --- 3 METRIC-DISTANCE SECRET ENDINGS (BOOK II) ---
            {
                "id": "page_secret_b2_sight_through_leto",
                "title": "Secret Epilogue: Eyes of the Newborn Son",
                "text": (
                    "\"Through an infant's clear blue gaze, a blind father threw a crysknife across destiny.\" "
                    "— Oral History of Sietch Tabr.\n\n"
                    "Holding Prescience and Other Memory at razor-exact metric balance when Scytale raises his "
                    "knife over the cradle, your mind links seamlessly with newborn Leto II. In that single "
                    "luminous instant father and son share the whole 3,500-year architecture of the Golden Path "
                    "without fear or estrangement—binding two generations in quiet covenant."
                ),
                "secret": True,
                "pole": [("char_atreides", "Power_Prescience", 0.60, 0.50), ("char_atreides", "Golden_Path", 0.50, 0.50)],
                "power": "Power_Prescience",
                "acc": secret_ending_metric_gate(
                    [("char_atreides", "Power_Prescience", 0.55, 0.50), ("char_atreides", "Golden_Path", 0.45, 0.50)],
                    max_dist=0.58,
                    power_prop="Power_Prescience",
                    min_power=0.14,
                ),
                "rxn_text": "Your blind mind locks seamlessly onto infant Leto's clear sight; the crysknife flies true into Scytale's throat while father and son share one luminous covenant.",
            },
            {
                "id": "page_secret_b2_eyeless_zensunni",
                "title": "Secret Epilogue: The Eyeless Wanderer of the Bled",
                "text": (
                    "\"What can a blind man see? Only the wind, the water-debt, and the lie inside every idol.\" "
                    "— Early Fragments of the Blind Preacher.\n\n"
                    "Balancing desert austerity against deep restraint, you walk out of Sietch Tabr not in "
                    "despair but with the fierce clarity of a Zensunni sage. Years before the Preacher ever "
                    "climbs Alia's Temple steps, your quiet desert parables begin unweaving the Qizarate from "
                    "the sietches outward. Astaghfirullah: the idol breaks while the people survive."
                ),
                "secret": True,
                "pole": [("char_atreides", "Prescience_Humility", -0.25, 0.50), ("char_atreides", "Jihad_Restraint", -0.45, 0.50)],
                "power": "Power_DesertWay",
                "acc": secret_ending_metric_gate(
                    [("char_atreides", "Prescience_Humility", -0.20, 0.50), ("char_atreides", "Jihad_Restraint", -0.40, 0.50)],
                    max_dist=0.58,
                    power_prop="Power_DesertWay",
                    min_power=0.12,
                ),
                "rxn_text": "Stepping beyond the moisture seals without bitterness, you embrace total blindness as Zensunni clarity—leaving behind the quiet seed of the Preacher's heresy.",
            },
            {
                "id": "page_secret_b2_conspiracy_unmasked",
                "title": "Secret Epilogue: The Four Shadows Exposed",
                "text": (
                    "\"When Mentat probability meets Bene Gesserit Voice, even a Guild Navigator's spice tank "
                    "turns to clear glass.\" — Duncan Idaho's Secret Ledger.\n\n"
                    "Combining Mentat precision with second-order epistemic mastery, you expose Edric, Mohiam, "
                    "Scytale, and Korba simultaneously before the Stone Burner can erase your court. The "
                    "conspiracy collapses in full daylight, buying the Atreides twins a rare decade of open "
                    "sky to confront Alia's inner peril."
                ),
                "secret": True,
                "pole": [("char_atreides", "Power_Mentat", 0.60, 0.50), ("char_atreides", "Bene_Gesserit_Autonomy", 0.45, 0.50)],
                "power": "Power_Mentat",
                "acc": secret_ending_metric_gate(
                    [("char_atreides", "Power_Mentat", 0.55, 0.50), ("char_atreides", "Bene_Gesserit_Autonomy", 0.40, 0.50)],
                    max_dist=0.58,
                    power_prop="Power_Mentat",
                    min_power=0.14,
                ),
                "rxn_text": "Every hidden wire between Wallach IX, Bandalong, and Edric's tank snaps taut in daylight as your Mentat proof dismantles the conspiracy whole.",
            },
            {
                "id": "page_end_fallback",
                "title": "Shadows Over Arrakeen's Keep",
                "text": (
                    "\"Twelve years of glory leave shadows too vast for any single heir to sweep clean in one "
                    "night.\" — Arrakeen Chronicler.\n\n"
                    "The conspiracy fractures without clear triumph; the blind Emperor passes into legend while "
                    "his sister, his swordmaster, and his twin children inherit an empire stretched taut between "
                    "greening skies and dying sands."
                ),
                "fallback": True,
                "acc": True,
                "rxn_text": "As the desert wind closes over Paul's footprints outside Sietch Tabr, the tangled debts of the Jihad pass unresolved to the Regency and the twins.",
            },
        ]

    if book_num == 3:
        return [
            {
                "id": "page_end_b3_sandtrout_ascension",
                "title": "The Living Skin: Ascension of the Worm-King",
                "text": (
                    "\"My skin is not my own.\" — Leto II, Ascending the Lion Throne.\n\n"
                    "The blind Preacher lies dead upon the Temple steps; Alia has chosen the high balcony in one "
                    "last heartbeat of herself; Farad'n bows as Harq al-Ada beside Ghanima. Sheathed in living "
                    "sandtrout that already seal away your mortal flesh, you take the terrible three-thousand-year "
                    "Oath of Secher Nbiw—stepping across millennia into Book IV: God Emperor of Dune."
                ),
                "pole": [("char_atreides", "Golden_Path", 0.65, 0.55), ("char_atreides", "Power_DesertWay", 0.60, 0.45)],
                "power": "Power_DesertWay",
                "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Golden_Path"), num_const(-0.15)), op_cmp("GTE", bptr("char_atreides", "Power_DesertWay"), num_const(0.14))),
                "rxn_text": "Living sandtrout cilia fuse beneath your palms as you ascend the shattered Temple dais, swearing humanity's long survival through the Golden Path.",
            },
            {
                "id": "page_end_b3_harq_al_ada_compact",
                "title": "Harq al-Ada: The Scribe and the Lion",
                "text": (
                    "\"We traded Sardaukar legions for ink, prana-bindu, and a bloodline that would outlast "
                    "every throne.\" — Farad'n Corrino, Royal Scribe.\n\n"
                    "Trained by Lady Jessica and bound to Ghanima in dignified constitutional compact, Farad'n "
                    "disarms House Corrino's ancient vendetta forever. Together you establish an intellectual "
                    "dynasty bridging Atreides vision and Corrino law while restraining the worst violence of "
                    "the Qizarate collapse."
                ),
                "pole": [("char_atreides", "Bene_Gesserit_Autonomy", -0.45, 0.50), ("char_atreides", "Power_Mentat", 0.60, 0.50)],
                "power": "Power_Mentat",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Bene_Gesserit_Autonomy"), num_const(0.50)), op_cmp("GTE", bptr("char_atreides", "Power_Mentat"), num_const(0.14))),
                "rxn_text": "Stripping Farad'n of Sardaukar steel, you name him Harq al-Ada beside Ghanima—anchoring the mortal Atreides lineage in disciplined Corrino statecraft.",
            },
            {
                "id": "page_end_b3_abomination_reign",
                "title": "Empress Alia of the Baron's Mask",
                "text": (
                    "\"She asked one ghost to silence the crowd, and woke wearing Giedi Prime's grin.\" "
                    "— Ghanima Atreides, Sealed Testimony.\n\n"
                    "In the irrigated mud outside Arrakeen, Baron Vladimir Harkonnen's cold cunning inside "
                    "Alia breaks the twins' revolt before the sandtrout symbiosis can seal. Stilgar's rebel "
                    "sietches drown beneath diverted qanats as Empress Alia rules a gilded Harkonnen-Atreides "
                    "tyranny while the last wild sandworms suffocate."
                ),
                "pole": [("char_atreides", "Ancestral_Self", -0.60, 0.60), ("char_atreides", "Golden_Path", -0.45, 0.40)],
                "power": "Power_OtherMemory",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Ancestral_Self"), num_const(0.75)), op_cmp("LTE", bptr("char_alia", "Ancestral_Self"), num_const(0.35))),
                "rxn_text": "The Baron's laughter fills the bronze Temple doors as Abomination conquers the Regency, drowning the last desert erg beneath Harkonnen excess.",
            },
            {
                "id": "page_end_b3_mortal_twin_regency",
                "title": "Ghanima's Mortal Regency",
                "text": (
                    "\"One of us must stay wholly human, lest humanity forget what it means to die cleanly.\" "
                    "— Ghanima Atreides.\n\n"
                    "Rejecting the monstrous metamorphosis of the sandtrout skin, Leto and Ghanima topple Alia "
                    "together as mortal co-regents. You dismantle the Qizarate temples, reconcile with Lady "
                    "Jessica, and wager humanity's future on free human lifetimes rather than a three-thousand-year "
                    "tyrant."
                ),
                "pole": [("char_atreides", "Golden_Path", -0.55, 0.55), ("char_atreides", "Ancestral_Self", 0.55, 0.45)],
                "power": "Power_OtherMemory",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Golden_Path"), num_const(0.50)), op_cmp("GTE", bptr("char_atreides", "Ancestral_Self"), num_const(-0.15))),
                "rxn_text": "Refusing the irreversible sandtrout rind, brother and sister mount the dais as mortal Atreides—betting the stars on human brevity rather than divinity.",
            },
            {
                "id": "page_end_b3_stilgar_free_sietches",
                "title": "Stilgar's Desert Republic",
                "text": (
                    "\"Duncan forced my crysknife into his ribs so I would remember I was a Naib before I was a "
                    "courtier.\" — Stilgar, Free Sietches of the Deep Erg.\n\n"
                    "Honoring Duncan's brutal sacrifice, Stilgar rallies every uncorrupted sietch from Red Wall "
                    "to Jacurutu. Breaking the Temple's urban monopoly, the desert tribes reclaim control of "
                    "Arrakis's water-vaults and restore strict stillsuit law across the surviving dunes."
                ),
                "pole": [("char_atreides", "Fremen_Empire", 0.65, 0.55), ("char_atreides", "Tyranny_Scattering", 0.45, 0.45)],
                "power": "Power_Weirding",
                "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Fremen_Empire"), num_const(-0.15)), op_cmp("GTE", bptr("char_atreides", "Power_Weirding"), num_const(0.14))),
                "rxn_text": "Driven into open rebellion by Duncan's sacrifice, Stilgar leads the free sietches through Arrakeen's shattered gates to restore the desert way.",
            },
            {
                "id": "page_end_b3_preacher_desert_heresy",
                "title": "The Gospel of the Blind Preacher",
                "text": (
                    "\"Religion and politics ride the same cart until both wheels snap on the bedrock of truth.\" "
                    "— The Blind Preacher, Steps of the Temple.\n\n"
                    "The Preacher's thunderous denunciation on the Temple steps shatters Qizarate orthodoxy "
                    "across ten thousand worlds at once. Even as Paul falls beneath an assassin's dagger, his "
                    "anti-messianic heresy becomes an unquenchable wildfire that topples every priesthood built "
                    "in Muad'Dib's name."
                ),
                "pole": [("char_atreides", "Jihad_Restraint", -0.60, 0.55), ("char_atreides", "Prescience_Humility", -0.50, 0.45)],
                "power": "Power_Voice",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Jihad_Restraint"), num_const(0.35)), op_cmp("LTE", bptr("char_atreides", "Prescience_Humility"), num_const(0.45))),
                "rxn_text": "The blind Preacher's final indictment echoes across the Great Square, turning ten thousand pilgrims against the priesthood that traded Muad'Dib for gold.",
            },
            {
                "id": "page_end_b3_corrino_salusa_truce",
                "title": "The Salusa-Arrakis Dual Crown",
                "text": (
                    "\"Two old houses bled across ten millennia; perhaps it takes two ruined crowns to keep "
                    "the Landsraad from burning.\" — Lady Jessica on Salusa Secundus.\n\n"
                    "With Jessica's guidance and Farad'n's disciplined Sardaukar holding the balance against "
                    "Arrakeen's chaos, House Atreides and House Corrino divide executive stewardship of the "
                    "Imperium—stabilizing CHOAM while leaving the deep desert's mysteries unsettled."
                ),
                "pole": [("char_atreides", "Fremen_Empire", -0.50, 0.55), ("char_atreides", "Bene_Gesserit_Autonomy", -0.45, 0.45)],
                "power": "Power_Voice",
                "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Fremen_Empire"), num_const(0.50)), op_cmp("LTE", bptr("char_atreides", "Bene_Gesserit_Autonomy"), num_const(0.50))),
                "rxn_text": "Jessica's diplomatic hand binds Arrakeen and Salusa Secundus into a dual regency, arresting imperial collapse without surrendering to a god-king.",
            },
            {
                "id": "page_end_b3_qanat_ecological_turn",
                "title": "The Shattered Qanats: Return of the Erg",
                "text": (
                    "\"To save Shai-Hulud, someone had to break the green paradise his own grandfather dreamed.\" "
                    "— Sietch Shuloch Chronicle.\n\n"
                    "Racing across the basin at superhuman speed, you smash Alia's wasteful canals and choke the "
                    "invasive marshes before the last pre-spice masses drown. The rains retreat from the Shield "
                    "Wall, sandworms breach once more in the deep south, and Arrakis reclaims its harsh ancient "
                    "sovereignty."
                ),
                "pole": [("char_atreides", "Ecology_Spice", 0.65, 0.55), ("char_atreides", "Power_DesertWay", 0.55, 0.45)],
                "power": "Power_DesertWay",
                "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Ecology_Spice"), num_const(-0.15)), op_cmp("GTE", bptr("char_atreides", "Power_DesertWay"), num_const(0.14))),
                "rxn_text": "Stone qanats burst dry into thirsting dunes as you halt Arrakis's wet transformation, preserving a living desert kingdom for Shai-Hulud.",
            },
            # --- 3 METRIC-DISTANCE SECRET ENDINGS (BOOK III) ---
            {
                "id": "page_secret_b3_harum_inner_council",
                "title": "Secret Epilogue: Harum's Parliament of Memory",
                "text": (
                    "\"A tyrant rules his ancestors by fear; a council rules them by covenant.\" — Leto II, "
                    "Jacurutu Trance Fragment.\n\n"
                    "Forging exact geometric equilibrium between Other Memory power and living ego sovereignty "
                    "inside Jacurutu's spice abyss, you heal not only your own mind but extend Harum's inner "
                    "treaty to Alia on the high balcony. For the first time in history, an Abomination steps "
                    "back from the abyss and silences the Baron forever."
                ),
                "secret": True,
                "pole": [("char_atreides", "Power_OtherMemory", 0.65, 0.50), ("char_atreides", "Ancestral_Self", 0.60, 0.50)],
                "power": "Power_OtherMemory",
                "acc": secret_ending_metric_gate(
                    [("char_atreides", "Power_OtherMemory", 0.60, 0.50), ("char_atreides", "Ancestral_Self", 0.55, 0.50)],
                    max_dist=0.58,
                    power_prop="Power_OtherMemory",
                    min_power=0.16,
                ),
                "rxn_text": "Channeling Harum's disciplined council across Other Memory, you pull Alia back from the Baron's precipice—turning Abomination into hard-won wholeness.",
            },
            {
                "id": "page_secret_b3_secher_nbiw_equilibrium",
                "title": "Secret Epilogue: Secher Nbiw Without Blindness",
                "text": (
                    "\"Father and son met in the deep erg and, for once, neither flinched from what the other "
                    "saw.\" — Recovered Notes of Gurney Halleck.\n\n"
                    "Balancing the Golden Path's stark necessity against ecology and humility, you reconcile "
                    "with the blind Preacher in the erg before his death on the Temple steps. Paul passes his "
                    "blessing without bitterness, knowing the long tyranny ahead is designed expressly to make "
                    "humanity forever immune to tyrants."
                ),
                "secret": True,
                "pole": [("char_atreides", "Golden_Path", 0.55, 0.50), ("char_atreides", "Ecology_Spice", 0.50, 0.50)],
                "power": "Power_Prescience",
                "acc": secret_ending_metric_gate(
                    [("char_atreides", "Golden_Path", 0.55, 0.50), ("char_atreides", "Ecology_Spice", 0.45, 0.50)],
                    max_dist=0.58,
                    power_prop="Power_Prescience",
                    min_power=0.16,
                ),
                "rxn_text": "Meeting your blind father beneath the desert stars, you seal Secher Nbiw in mutual lucidity—reconciling Muad'Dib's grief with the Worm-King's sacrifice.",
            },
            {
                "id": "page_secret_b3_sabiha_mortal_mercy",
                "title": "Secret Epilogue: Sabiha's Quiet Covenant",
                "text": (
                    "\"Even a boy who carries ten thousand ancestors remembers the warmth of one unhurried hand "
                    "in Jacurutu.\" — Namri's Hidden Journal.\n\n"
                    "Holding restraint, ego sovereignty, and Voice mastery in tight metric harmony, you carry "
                    "Sabiha's tenderness out of the spice trance as an unbreakable inner anchor. Whether you walk "
                    "three millennia or one lifetime, the cold arithmetic of empire never fully erases the "
                    "human heart beneath the scales."
                ),
                "secret": True,
                "pole": [("char_atreides", "Jihad_Restraint", -0.45, 0.50), ("char_atreides", "Power_Voice", 0.60, 0.50)],
                "power": "Power_Voice",
                "acc": secret_ending_metric_gate(
                    [("char_atreides", "Jihad_Restraint", -0.40, 0.50), ("char_atreides", "Power_Voice", 0.55, 0.50)],
                    max_dist=0.58,
                    power_prop="Power_Voice",
                    min_power=0.16,
                ),
                "rxn_text": "Carrying Sabiha's quiet mercy out of Jacurutu's spice dark, you anchor the Atreides crown in living tenderness before stepping across the threshold.",
            },
            {
                "id": "page_end_fallback",
                "title": "Rain Upon the Dying Erg",
                "text": (
                    "\"Between green canals and red sand, Arrakis forgot which world it wanted to become.\" "
                    "— Harq al-Ada.\n\n"
                    "Alia's Regency ends in fractured compromise; the twins hold the Keep while rival sietches, "
                    "Salusa Secundus, and the Sisterhood watch the clouds over the Shield Wall, waiting to see "
                    "whether desert or garden claims the next millennium."
                ),
                "fallback": True,
                "acc": True,
                "rxn_text": "Mist drifts across Arrakeen's shattered bronze doors as the twins claim an unsettled Regency torn between greening skies and the old desert way.",
            },
        ]

    # BOOK IV: GOD EMPEROR OF DUNE (12 Grand Quartet Culminating Endings!)
    return [
        {
            "id": "page_end_the_scattering",
            "title": "The Great Scattering",
            "text": (
                "\"Arrakis teaches the attitude of the knife—chopping off what's incomplete and saying: "
                "Now it's complete because it's ended here.\" — Collected Sayings of Muad'Dib.\n\n"
                "The God Emperor dissolves into the foaming current of the Idaho River, and ten thousand "
                "sandtrout burst southward toward the Sareer. Within a generation lush Rakis withers back "
                "into singing dunes while the Famine Times shatter three thousand five hundred years of "
                "obedience. Carrying Siona's invisible genes aboard Ixian no-ships, billions pour into the "
                "unmapped dark beyond every oracle's sight. Humanity scatters too far and too wildly for "
                "any single predator, prophet, or empire to ever close its fist around them again."
            ),
            "pole": [("char_atreides", "Golden_Path", 0.65, 0.50), ("char_atreides", "Tyranny_Scattering", 0.65, 0.50)],
            "power": "Power_DesertWay",
            "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Golden_Path"), num_const(-0.15)), op_cmp("GTE", bptr("char_atreides", "Tyranny_Scattering"), num_const(-0.15))),
            "rxn_text": "Your final sigh breaks the seal of the Golden Path; ten thousand sandtrout race for dry clay while Siona's unseen bloodline launches humanity into the Great Scattering.",
        },
        {
            "id": "page_end_pearls_of_shai_hulud",
            "title": "The Pearls of Shai-Hulud",
            "text": (
                "\"Bless the Maker and His water. Bless the coming and going of Him.\" — Sietch Tabr Litany.\n\n"
                "Every sandtrout fleeing Leto's melting carcass carries an infinitesimal pearl of his dreaming "
                "awareness beneath Rakis's bedrock. Centuries later, colossal worms breach the reborn erg "
                "bearing the quiet memory of the boy who surrendered flesh so the desert might live. The "
                "Museum Fremen cast away theatrical rags and relearn the true seal of the stillsuit."
            ),
            "pole": [("char_atreides", "Ecology_Spice", 0.65, 0.50), ("char_atreides", "Fremen_Empire", 0.60, 0.50)],
            "power": "Power_DesertWay",
            "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Ecology_Spice"), num_const(-0.15)), op_cmp("GTE", bptr("char_atreides", "Fremen_Empire"), num_const(-0.15))),
            "rxn_text": "Each escaping sandtrout carries a quiet pearl of your awareness down into dry bedrock, awakening Shai-Hulud and true Fremen water-discipline across reborn dunes.",
        },
        {
            "id": "page_end_siona_duncan_republic",
            "title": "The Unforeseen Republic",
            "text": (
                "\"Beware of heroes. Much better to rely on your own judgment, and your own mistakes.\" "
                "— Siona Atreides, Address to the Disbanded Fish Speakers.\n\n"
                "Above the steaming gravel bank where the Worm-Emperor breathed his last, Siona and Duncan "
                "refuse the golden seal Moneo died guarding. Dismantling Fish Speaker command into open civic "
                "councils and releasing the spice hoards to free cities and Great Houses alike, they usher "
                "in the first loud, quarrelsome, genuinely unpredicted human century in four millennia."
            ),
            "pole": [("char_atreides", "Prescience_Humility", -0.55, 0.50), ("char_atreides", "Bene_Gesserit_Autonomy", 0.60, 0.50)],
            "power": "Power_Weirding",
            "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Prescience_Humility"), num_const(0.45)), op_cmp("GTE", bptr("char_atreides", "Bene_Gesserit_Autonomy"), num_const(-0.15))),
            "rxn_text": "Siona and Duncan refuse both throne and oracle over the steaming river bank, shattering imperial hierarchy into loud, unpredicted human self-rule.",
        },
        {
            "id": "page_end_eternal_worm_stasis",
            "title": "The Ten-Thousand-Year Peace",
            "text": (
                "\"I give you a peace so heavy your descendants will curse its name—unless I grow too fond "
                "of my own quiet.\" — The Stolen Journals, Suppressed Codex.\n\n"
                "At the crest of the Idaho bridge, your prescient reflex overrides sacrifice half a heartbeat "
                "before Nayla's lasgun shears the cables. Siona is taken alive, Duncan falls beneath stunner "
                "fire, and Leto's Peace stretches into a fifth millennium—safe, bloodless, and quietly "
                "putting human daring to sleep forever."
            ),
            "pole": [("char_atreides", "Prescience_Humility", 0.60, 0.50), ("char_atreides", "Tyranny_Scattering", -0.55, 0.50)],
            "power": "Power_Prescience",
            "acc": op_or(op_cmp("GTE", bptr("char_atreides", "Prescience_Humility"), num_const(-0.45)), op_cmp("LTE", bptr("char_atreides", "Tyranny_Scattering"), num_const(0.65))),
            "rxn_text": "Prescient reflex overrides your grand sacrifice at the bridge rail; Fish Speakers seal the gorge and stretch Leto's silent Peace across ten thousand winters.",
        },
        {
            "id": "page_end_hwi_mortal_elegy",
            "title": "The Elegy of Hwi Noree",
            "text": (
                "\"They forged her in a no-globe to be everything I could never touch, and forgot that even "
                "a monster remembers how a boy once wept.\" — Tuono Stone Inscription.\n\n"
                "When the suspension cables scream and snap, you twist your four-ton armored frame not to "
                "complete prophecy, but to shield Hwi Noree from falling masonry and boiling spray. She "
                "lives to preserve your true human voice across the Famine Times—tempering the violent "
                "rebirth of the Imperium with hard-won compassion."
            ),
            "pole": [("char_atreides", "Golden_Path", -0.55, 0.50), ("char_atreides", "Ancestral_Self", 0.65, 0.50)],
            "power": "Power_OtherMemory",
            "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Golden_Path"), num_const(0.65)), op_cmp("GTE", bptr("char_atreides", "Ancestral_Self"), num_const(0.10))),
            "rxn_text": "Choosing mortal love over iron design in the falling dark, you cradle Hwi Noree clear of the boiling gorge so your human tenderness outlives the Worm.",
        },
        {
            "id": "page_end_kralizec_extinction",
            "title": "Kralizec: The Typhoon Struggle",
            "text": (
                "\"Look past the jihad into the quiet where no human voice answers another across the dark.\" "
                "— Leto II to the Blind Preacher.\n\n"
                "The Worm dies before Siona's invisible shield can scatter across space, and compressed "
                "fanaticism erupts into civil apocalypse. Autonomous hunter-seekers guided by prescient "
                "logic engines track every mapped world through Kralizec until only red dust whispers across "
                "silent stone."
            ),
            "pole": [("char_atreides", "Golden_Path", -0.55, 0.50), ("char_atreides", "Jihad_Restraint", 0.55, 0.50)],
            "power": "Power_Mentat",
            "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Golden_Path"), num_const(0.65)), op_cmp("GTE", bptr("char_atreides", "Jihad_Restraint"), num_const(-0.45))),
            "rxn_text": "Falling too soon while fanaticism still burns and Siona's blind spot stays unseeded, your death exposes every mapped world to the autonomous hunters of Kralizec.",
        },
        {
            "id": "page_end_fish_speaker_theocracy",
            "title": "The Church of the Divided God",
            "text": (
                "\"Gods are safest once they stop speaking; then their priests may translate silence into "
                "tax ledgers.\" — Harq al-Ada.\n\n"
                "Before river mist clears from your cooling scales, Nayla and senior Fish Speaker commanders "
                "canonize your assassination as sacred Siaynoq liturgy. Siona's rebels are hunted as heretics "
                "while a vast bureaucratic theocracy locks down every spice vault in the Divided God's name."
            ),
            "pole": [("char_atreides", "Fremen_Empire", -0.55, 0.50), ("char_atreides", "Jihad_Restraint", 0.50, 0.50)],
            "power": "Power_Voice",
            "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Fremen_Empire"), num_const(0.65)), op_cmp("GTE", bptr("char_atreides", "Jihad_Restraint"), num_const(-0.45))),
            "rxn_text": "Fish Speaker commanders proclaim your river death sacred martyrdom, fusing Qizarate liturgy with barracks discipline across ten thousand spice-rationed altars.",
        },
        {
            "id": "page_end_ixian_tleilaxu_dominion",
            "title": "The Tank and the Machine",
            "text": (
                "\"He who can destroy a thing controls it—until someone manufactures a cheaper shadow in "
                "glass.\" — Guild Navigator's Memo, Year 13,740 AG.\n\n"
                "With the last sandworm dissolved in wet canyons and Rakis too green for the desert to return, "
                "Tleilaxu axolotl tanks flood the stars with synthetic melange while Ixian navigation engines "
                "replace every Guild Steersman—handing the galaxy to a cold, prophet-free technocracy."
            ),
            "pole": [("char_atreides", "Bene_Gesserit_Autonomy", -0.55, 0.50), ("char_atreides", "Ecology_Spice", -0.55, 0.50)],
            "power": "Power_Mentat",
            "acc": op_or(op_cmp("LTE", bptr("char_atreides", "Bene_Gesserit_Autonomy"), num_const(0.60)), op_cmp("LTE", bptr("char_atreides", "Ecology_Spice"), num_const(0.60))),
            "rxn_text": "Too few sandtrout survive the flooded gorge to reclaim Rakis; Tleilaxu synthetic melange and Ixian machines inherit the stars in bloodless industrial mastery.",
        },
        # --- 3 GRAND METRIC-DISTANCE SECRET / SUPER-SECRET ENDINGS (BOOK IV) ---
        {
            "id": "page_secret_dar_es_balat_archive",
            "title": "Secret Epilogue: The Vault of Dar-es-Balat",
            "text": (
                "\"My journals are not a boast, Sisters; they are a confession addressed to minds patient "
                "enough to read ten thousand years late.\" — Leto II, Dar-es-Balat Crystal #1.\n\n"
                "Fifteen centuries after the Idaho bridge falls, Bene Gesserit scholars unseal your ridulian "
                "archive beneath Dar-es-Balat. Because your lineage held Golden Path rigor and lucid "
                "second-order honesty in tight metric harmony, the Sisterhood abandons breeding gods forever "
                "and joins the Scattering as humanity's partner rather than its puppeteer."
            ),
            "secret": True,
            "pole": [("char_atreides", "Golden_Path", 0.55, 0.45), ("char_atreides", "Prescience_Humility", 0.0, 0.35), ("char_moneo", "p2Golden_Path", 0.25, 0.20)],
            "power": "Power_OtherMemory",
            "acc": secret_ending_metric_gate(
                [("char_atreides", "Golden_Path", 0.55, 0.50), ("char_atreides", "Prescience_Humility", 0.0, 0.50)],
                max_dist=0.62,
                power_prop="Power_OtherMemory",
                min_power=0.16,
            ),
            "rxn_text": "Your ridulian crystals sleep beneath Dar-es-Balat until a chastened Bene Gesserit scholar reads your honest confession—ending the Sisterhood's breeding hunger forever.",
        },
        {
            "id": "page_secret_zensunni_wanderer",
            "title": "Secret Epilogue: The Zensunni Third Way",
            "text": (
                "\"The mystery of life isn't a problem to solve, but a reality to experience—and the desert "
                "never asks to be worshipped.\" — Zensunni Oral History.\n\n"
                "Across four books and three and a half millennia, your choices held desert discipline, "
                "mercy, and ego sovereignty in luminous balance. When Rakis returns to sand and no-ships "
                "scatter, quiet Zensunni brotherhoods carry water-discipline—not holy war—into a thousand "
                "new skies. Astaghfirullah: no man calls himself God, and the people live."
            ),
            "secret": True,
            "pole": [("char_atreides", "Fremen_Empire", 0.55, 0.40), ("char_atreides", "Jihad_Restraint", -0.45, 0.35), ("char_atreides", "Ancestral_Self", 0.55, 0.25)],
            "power": "Power_Voice",
            "acc": secret_ending_metric_gate(
                [("char_atreides", "Fremen_Empire", 0.50, 0.40), ("char_atreides", "Jihad_Restraint", -0.40, 0.35), ("char_atreides", "Ancestral_Self", 0.50, 0.25)],
                max_dist=0.62,
                power_prop="Power_Voice",
                min_power=0.16,
            ),
            "rxn_text": "Beneath four millennia of prophecy ran one unbroken Zensunni thread; as no-ships launch from reborn dunes, desert humility outlives every throne and idol.",
        },
        {
            "id": "page_secret_count_fenring_shadow",
            "title": "Super-Secret Epilogue: Arafel Unbound (The Fenring Horizon)",
            "text": (
                "\"There is a dark cloud at the end of every oracle's sight, and only those who step "
                "willingly into its shadow ever taste freedom.\" — Fragment Attributed to Count Fenring.\n\n"
                "Walking the razor-edge blind spot first glimpsed on the floor of Arrakeen—balancing "
                "prescience cleanly at zero while maximizing autonomy and Siona's scattering shield—you "
                "collapse every predictive engine, Guild chart, and breeding calculus into static. History "
                "ceases to be a carved corridor and becomes once more an unmapped ocean under open stars."
            ),
            "secret": True,
            "pole": [("char_atreides", "Prescience_Humility", 0.0, 0.40), ("char_atreides", "Bene_Gesserit_Autonomy", 0.55, 0.30), ("char_atreides", "Tyranny_Scattering", 0.55, 0.30)],
            "power": "Power_Prescience",
            "acc": secret_ending_metric_gate(
                [("char_atreides", "Prescience_Humility", 0.0, 0.40), ("char_atreides", "Bene_Gesserit_Autonomy", 0.50, 0.30), ("char_atreides", "Tyranny_Scattering", 0.50, 0.30)],
                max_dist=0.62,
                power_prop="Power_Prescience",
                min_power=0.16,
            ),
            "rxn_text": "Balanced along Count Fenring's ancient blind spot, your passing silences every oracle and breeding ledger in the galaxy—freeing humanity to an unmapped sky.",
        },
        {
            "id": "page_end_fallback",
            "title": "Dust Upon the Wind of Arrakis",
            "text": (
                "\"Time is a Coriolis wind; it strips the plaster from every palace until only the bedrock "
                "of human choice remains.\" — Anonymous Archivist of Rakis.\n\n"
                "No single prophecy claims the final chapter of the Atreides chronicle. From Caladan's rain "
                "to the bridge above the Idaho River, your lineage balanced desert law, imperial duty, and "
                "mortal mercy—leaving future historians to argue forever whether humanity was saved or "
                "quietly granted one more breath beneath the stars."
            ),
            "fallback": True,
            "acc": True,
            "rxn_text": "As steam disperses above the Idaho gorge, no single myth claims the Atreides dust—leaving distant worlds to debate the Tyrant's paradox across quiet dunes.",
        },
    ]


def _bridge_options_to_next_book(
    book_num: int,
    epilogue_id: str,
    next_entry_id: str,
    next_spool_id: str,
) -> List[Dict[str, Any]]:
    """Build 3 crisp chapter-turn bridge options so Book I-III canonical epilogues
    seamlessly advance the player into Book B+1 inside the unified 1,200-encounter Quartet."""
    from quartet.math_dsl import inclination_contested, inclination_epistemic_fracture, inclination_resonant

    jump_copy = {
        1: (
            "Twelve Years Forward · Book II: Dune Messiah",
            [
                ("Carry Arrakis's water-discipline forward across twelve years of Jihad toward Paul's basalt Keep.", "Fremen_Empire", 1.0, "Jihad_Restraint", -1.0, "Power_DesertWay"),
                ("Step onto the Imperial dais and brace for the sixty-one billion reckoning awaiting Arrakeen.", "Jihad_Restraint", 1.0, "Prescience_Humility", 1.0, "Power_Prescience"),
                ("Sharpen Mentat and Voice vigilance against the shadows already gathering on Wallach IX.", "Bene_Gesserit_Autonomy", 1.0, "Ancestral_Self", 1.0, "Power_Mentat"),
            ],
        ),
        2: (
            "Nine Years Forward · Book III: Children of Dune",
            [
                ("Entrust the pre-born twins to Sietch Tabr's rock vaults as rainclouds gather above Arrakeen.", "Fremen_Empire", 1.0, "Ecology_Spice", 1.0, "Power_DesertWay"),
                ("Guard Alia's fragile Regency against the ancestral whisper stirring inside Other Memory.", "Ancestral_Self", 1.0, "Golden_Path", 1.0, "Power_OtherMemory"),
                ("Watch Salusa Secundus and the desert horizon where a blind Preacher prepares his heresy.", "Prescience_Humility", -1.0, "Bene_Gesserit_Autonomy", 1.0, "Power_Voice"),
            ],
        ),
        3: (
            "Three Thousand Five Hundred Years Forward · Book IV: God Emperor of Dune",
            [
                ("Step into three thousand five hundred years of living sandtrout metamorphosis atop the Sareer.", "Golden_Path", 1.0, "Tyranny_Scattering", 1.0, "Power_DesertWay"),
                ("Seal the Atreides bloodline through Ghanima and Farad'n until Siona's invisible shield awakens.", "Tyranny_Scattering", 1.0, "Prescience_Humility", -1.0, "Power_Prescience"),
                ("Preserve the human memory of Caladan, Chani, and Stilgar inside the Tyrant's endless vigil.", "Ancestral_Self", 1.0, "Jihad_Restraint", -1.0, "Power_OtherMemory"),
            ],
        ),
    }[book_num]
    ep_spool = f"b{book_num}_sp10_endings"
    era_label, choices = jump_copy
    ep_clean = epilogue_id.replace("page_end_", "").replace("page_secret_", "").replace("_", " ")
    pole_tags = [
        ("water-discipline", "sietch oath", "desert hush"),
        ("imperial resolve", "golden throne", "legion drums"),
        ("Mentat vigilance", "whispered archive", "unseen plots"),
    ]
    opts = []
    for oi, (ctext, ax, sgn, alt_ax, alt_sgn, pwr) in enumerate(choices):
        opt_id = f"opt_{epilogue_id}_bridge_{oi}"
        t0, t1, t2 = pole_tags[oi]
        rxn_texts = [
            f"Across {era_label}, the verdict of {ep_clean} settles into {t0}; your cultivated powers and hard-won reputation hold steady as the Atreides bloodline crosses cleanly into the next volume.",
            f"Even as {ep_clean} closes behind you under {t1}, rival factions contest the meaning of your reign across {era_label}—forcing your heirs to prove their discipline anew on the opening page ahead.",
            f"Beneath official records of {ep_clean}, unspoken epistemic fractures linger around {t2} across {era_label}, planting hidden doubts and ironies waiting for the next chapter of the Golden Path.",
        ]
        rxns = []
        for ri, rtxt in enumerate(rxn_texts):
            if ri == 0:
                des = inclination_resonant(ax, alt_ax, pwr, "char_stilgar", "char_jessica", sgn, alt_sgn)
            elif ri == 1:
                des = inclination_contested(ax, alt_ax, pwr, "char_stilgar", "char_jessica", sgn, alt_sgn)
            else:
                des = inclination_epistemic_fracture(ax, pwr, "char_stilgar", "char_jessica", bias_offset=-0.03)
            effs = [
                eff_coupled_nudge("char_atreides", ax, 0.04 * sgn, "char_stilgar", f"p{ax}", 0.02),
                eff_metric_nudge("char_atreides", alt_ax, 0.03 * alt_sgn, "char_atreides", ax, 0.0, 0.02),
                eff_coupled_nudge("char_atreides", pwr, 0.04, "char_atreides", ax, 0.02),
                eff_coupled_nudge("char_stilgar", f"p{ax}", 0.04 * sgn, "char_atreides", ax, 0.02),
                eff_nudge("char_jessica", f"p2{ax}", 0.04 * alt_sgn),
            ]
            rxns.append(
                make_reaction(
                    rxn_id=f"{opt_id}_r{ri}",
                    text=rtxt,
                    consequence_id=next_entry_id,
                    desirability_script=des,
                    after_effects=effs,
                    activate_spools=[next_spool_id],
                    deactivate_spools=[ep_spool],
                )
            )
        opts.append(make_option(opt_id=opt_id, text=ctext, reactions=rxns, visibility_script=True, performability_script=True))
    return opts


def build_book_endings(
    book_num: int,
    start_index: int,
    ending_prefix: str = "",
    bridge_indices_to_next: Optional[Tuple[List[int], str, str]] = None,
) -> List[Dict[str, Any]]:
    """Build all 12 endings for Book `book_num` using explicit L1 metric distance desirability & gates.

    When `bridge_indices_to_next=(indices, next_entry_id, next_spool_id)` is provided
    (for unified 1,200-encounter Quartet mode), those canonical Book epilogues become
    interactive Chapter-Turn Bridge Epilogues carrying the player into Book B+1!
    """
    spool_id = f"b{book_num}_sp10_endings"
    specs = _ending_specs_for_book(book_num)
    bridge_set = set(bridge_indices_to_next[0]) if bridge_indices_to_next else set()
    out: List[Dict[str, Any]] = []
    for offset, sp in enumerate(specs):
        eid = sp["id"]
        if ending_prefix and eid == "page_end_fallback":
            eid = f"{ending_prefix}{eid}"
        if sp.get("fallback"):
            des = num_const(-0.25)
        else:
            pole = sp["pole"]
            des = op_add(
                num_const(0.78 if sp.get("secret") else 0.62),
                op_mul(weighted_l1_metric(pole), num_const(-0.65)),
                op_mul(bptr("char_atreides", sp["power"], 1.0), num_const(0.20)),
            )
        opts = []
        if bridge_indices_to_next and offset in bridge_set:
            opts = _bridge_options_to_next_book(book_num, eid, bridge_indices_to_next[1], bridge_indices_to_next[2])
        out.append(
            make_encounter(
                enc_id=eid,
                title=sp["title"],
                text=sp["text"],
                connected_spools=[spool_id],
                options=opts,
                creation_index=start_index + offset,
                earliest_turn=0,
                latest_turn=999,
                acceptability_script=sp["acc"],
                desirability_script=des,
                graph_x=(book_num - 1) * 5000 + 4800,
                graph_y=offset * 160,
            )
        )
    return out


def build_book_reckoning_router(
    book_num: int,
    creation_index: int,
    biases: Optional[Dict[str, float]] = None,
    continue_to_next_book: Optional[str] = None,
    fallback_id: str = "page_end_fallback",
) -> Dict[str, Any]:
    """Build the culminating Book Reckoning encounter (`b{B}_a12_e24`) with metric-distance routing.

    - In standalone Book mode (`continue_to_next_book=None`):
      4 options x 3 reactions = 12 routes mapping cleanly 1-to-1 across all 12 Book endings!
        * Option 0 (open): Primary Canonical / Desert / Ecological destinies (endings 0, 2, 7)
        * Option 1 (open): Imperial / Political / Tragic destinies (endings 1, 3, 6)
        * Option 2 (Power-gated on Voice/Mentat/OtherMemory): Counterfactual / Refusal / Fallback (endings 4, 5, fallback)
        * Option 3 (Power-gated + Metric-Distance Secret Option): The 3 Metric-Distance Secret Endings (8, 9, 10)
    - In unified 1,200-encounter Quartet mode (`continue_to_next_book="b{B+1}_a01_e01"`):
      Options 0 & 1 advance cleanly into the next Book while Option 2 & 3 preserve rare Book-level
      counterfactual & secret exits!
    """
    biases = biases or {}
    specs = _ending_specs_for_book(book_num)
    enc_id = f"b{book_num}_a12_e24"
    spool_id = f"b{book_num}_sp09_act3_climax"
    end_spool = f"b{book_num}_sp10_endings"

    titles = {
        1: "The Precipice of the Lion Throne",
        2: "The Threshold of the Deep Bled",
        3: "The Oath of Three Millennia",
        4: "The Grand Judgment of the Golden Path",
    }
    proses = {
        1: (
            "\"At the crest of victory stands a narrow bridge where prophecy and mercy cannot both pass "
            "unbroken.\" — Princess Irulan, Manual of Muad'Dib.\n\n"
            "Smoke still coils above the breached Shield Wall as Shaddam IV's shattered standard lies at "
            "your boots. Before you stand Reverend Mother Mohiam, trembling Guild Navigators, Naib "
            "Stilgar, Lady Jessica, and Chani—each waiting to learn whether your mastery of Voice, "
            "Weirding, Mentat sight, and desert law will unleash the twelve-year Jihad or carve an "
            "unseen horizon out of Arrakis's dust."
        ),
        2: (
            "\"A blind prophet sees most clearly in the heartbeat after his last vision shatters.\" "
            "— Bronso of Ix, Suppressed Commentary.\n\n"
            "Outside Sietch Tabr's moisture seals the deep erg glows violet at twilight. Behind you "
            "lie Chani's quiet bier, newborn Leto II and Ghanima, awakened Duncan Idaho, repentant "
            "Irulan, and St. Alia waiting beneath the weight of Regency. Every power and belief forged "
            "across twelve years of Jihad now weighs on how Paul Muad'Dib steps into the desert dark."
        ),
        3: (
            "\"Between green canals and living sandtrout, one child decides whether humanity sleeps in "
            "comfort or wakes beneath a predator's shadow.\" — Harq al-Ada.\n\n"
            "The bronze doors of Alia's Temple lie broken inward; the blind Preacher has spoken his "
            "last heresy; Farad'n and Ghanima stand ready beside Lady Jessica and Stilgar. Living "
            "sandtrout pulse beneath your palms as three thousand five hundred years of Secher Nbiw "
            "beckon—or wait to be refused at the edge of mortality."
        ),
        4: (
            "\"Every empire dies on a riverbank; only the seed it releases decides whether the desert "
            "sleeps or sings.\" — Dar-es-Balat Codex, Final Crystal.\n\n"
            "Blue-white steam rises off the wet gravel of the Idaho River as four tons of ancient "
            "sandtrout dissolve into fleeing sparks of life. Above you stand Siona and Duncan in sudden "
            "terrible freedom; upstream lie Moneo's devotion and Hwi Noree's mortal grace; beyond the "
            "gorge wait Ixian no-ships, Bene Gesserit vaults, Tleilaxu tanks, and the infinite dark "
            "of the Scattering. Every choice across four books weighs down the scale."
        ),
    }

    opt_labels = {
        1: [
            "Claim Arrakis's victory through the Lion Throne, Sietch sovereignty, or Kynes's living desert covenant.",
            "Seal imperial restraint, Guild spice leverage, or the harsh price of Kanly on the throne floor.",
            "[VOICE] Break the expected script—forging Wallach IX concord, desert refusal, or an unsettled truce.",
            "[PRESCIENCE] Walk the razor metric horizon of Count Fenring, the stilled Voice, and Zensunni balance.",
        ],
        2: [
            "Surrender the Imperial ring to Shai-Hulud, Duncan's awakened blade, or the shattered twin oracle.",
            "Confront the Qizarate martyrdom, Guild partition, and the peril coiled inside Alia's Regency.",
            "[MENTAT] Weigh Irulan's penitence, Scytale's Tupile temptation, or the unsettled shadows of Arrakeen.",
            "[PRESCIENCE] Step into the metric blind spot: newborn Leto's eyes, eyeless Zensunni clarity, or total unmasking.",
        ],
        3: [
            "Swear the Oath of Secher Nbiw, rally Stilgar's free sietches, or shatter the qanats for Shai-Hulud.",
            "Forge Harq al-Ada's Corrino compact, unleash the Preacher's heresy, or risk the Baron's Abomination.",
            "[OTHER MEMORY] Choose Ghanima's mortal regency, Salusa's dual crown, or Arrakis's unsettled mist.",
            "[OTHER MEMORY] Attain exact metric equilibrium: Harum's council, father-son peace, or Sabiha's mercy.",
        ],
        4: [
            "Release ten thousand sandtrout into the Sareer—igniting the Great Scattering, reborn worms, or Siona's Republic.",
            "Cling to the Ten-Thousand-Year Peace, Hwi Noree's mortal elegy, or the Church of the Divided God.",
            "[MENTAT] Face the industrial shadows of Kralizec, Tleilaxu-Ixian dominion, or the dust of history.",
            "[PRESCIENCE] Step into the unwritten metric horizon: Dar-es-Balat, the Zensunni Third Way, or Arafel Unbound.",
        ],
    }

    opt_powers = {
        1: ("Power_DesertWay", "Power_Mentat", "Power_Voice", "Power_Prescience"),
        2: ("Power_DesertWay", "Power_OtherMemory", "Power_Mentat", "Power_Prescience"),
        3: ("Power_DesertWay", "Power_Mentat", "Power_OtherMemory", "Power_OtherMemory"),
        4: ("Power_DesertWay", "Power_OtherMemory", "Power_Mentat", "Power_Prescience"),
    }[book_num]

    # Partition the 12 endings across the 4 options (3 each)
    groups = [
        [0, 2, 7],   # Option 0 (open)
        [1, 3, 6],   # Option 1 (open)
        [4, 5, 11],  # Option 2 (power-gated, includes fallback)
        [8, 9, 10],  # Option 3 (secret metric-distance option)
    ]
    if book_num == 4:
        groups = [
            [0, 1, 2],   # Scattering, Pearls, Republic
            [3, 4, 6],   # Stasis, Hwi Elegy, Fish Speaker Theocracy
            [5, 7, 11],  # Kralizec, Ixian/Tleilaxu, Fallback
            [8, 9, 10],  # Dar-es-Balat, Zensunni, Count Fenring Shadow
        ]

    compiled_opts: List[Dict[str, Any]] = []
    for oi, grp in enumerate(groups):
        opt_id = f"opt_{enc_id}_{oi}"
        p_prop = opt_powers[oi]
        if oi in (0, 1):
            vis: Any = True
            perf: Any = True
        elif oi == 2:
            # In unified Quartet mode for Books 1-3, keep Option 2 moderately selective so most runs advance to Book B+1!
            min_p2 = 0.24 if (continue_to_next_book and book_num < 4) else 0.10
            max_d2 = 0.68 if (continue_to_next_book and book_num < 4) else 1.10
            vis = power_gate_visibility(p_prop, min_p2, "Golden_Path", 0.0, max_metric_dist=max_d2)
            perf = power_gate_performability(p_prop, round(min_p2 - 0.04, 3), "char_jessica", "Golden_Path")
        else:
            # Secret Option 3: calibrated per-Book metric-distance & power gate targeting ~12-18% secret band!
            standalone_min_p3 = {1: 0.12, 2: 0.18, 3: 0.22, 4: 0.22}[book_num]
            standalone_max_d3 = {1: 0.85, 2: 0.78, 3: 0.72, 4: 0.72}[book_num]
            min_p3 = 0.22 if (continue_to_next_book and book_num < 4) else standalone_min_p3
            max_d3 = 0.62 if (continue_to_next_book and book_num < 4) else standalone_max_d3
            vis = power_gate_visibility(p_prop, min_p3, "Prescience_Humility", 0.0, max_metric_dist=max_d3)
            perf = power_gate_performability(p_prop, round(max(0.04, min_p3 - 0.04), 3), "char_stilgar", "Prescience_Humility")

        rxns: List[Dict[str, Any]] = []
        for ri, spec_idx in enumerate(grp):
            sp = specs[spec_idx]
            target_id = sp["id"]
            if target_id == "page_end_fallback":
                target_id = fallback_id

            # In unified Quartet mode, Options 0 & 1 route into their earned Book Epilogue-Bridge encounters
            # (which then carry the player onward to Book B+1!), so 100% of all 1,200 encounters are visited!
            actual_target = target_id
            act_sp = [end_spool]

            bias_val = biases.get(sp["id"], 0.0)
            if sp.get("fallback"):
                des = op_add(
                    num_const(0.46 + bias_val),
                    op_mul(l1_dist_point("char_atreides", "Golden_Path", 0.0), num_const(-0.18)),
                    op_mul(l1_dist_point("char_atreides", "Fremen_Empire", 0.0), num_const(-0.18)),
                )
            else:
                des = op_add(
                    num_const(0.75 + bias_val),
                    op_mul(weighted_l1_metric(sp["pole"]), num_const(-0.85)),
                    op_mul(bptr("char_atreides", sp["power"], 1.0), num_const(0.22)),
                )

            primary_pole = sp["pole"][0] if sp.get("pole") else ("char_atreides", "Golden_Path", 0.0, 1.0)
            p_axis = primary_pole[1] if primary_pole[0] == "char_atreides" else "Golden_Path"
            p_dir = 1.0 if primary_pole[2] >= 0 else -1.0
            effects = [
                eff_coupled_nudge("char_atreides", p_axis, 0.08 * p_dir, "char_atreides", p_prop, 0.03),
                eff_metric_nudge("char_atreides", p_prop, 0.06, "char_atreides", p_axis, 0.0, 0.03),
                eff_nudge("char_atreides", "Golden_Path", 0.06 if book_num < 4 else 0.08 * p_dir),
                eff_coupled_nudge("char_stilgar", f"p{p_axis}", 0.07 * p_dir, "char_atreides", p_axis, 0.03),
                eff_nudge("char_jessica", f"p2{p_axis}", 0.06 * p_dir),
            ]

            rxns.append(
                make_reaction(
                    rxn_id=f"{opt_id}_r{ri}",
                    text=sp["rxn_text"],
                    consequence_id=actual_target,
                    desirability_script=des,
                    after_effects=effects,
                    activate_spools=act_sp,
                    deactivate_spools=[spool_id],
                )
            )

        compiled_opts.append(
            make_option(
                opt_id=opt_id,
                text=opt_labels[book_num][oi],
                reactions=rxns,
                visibility_script=vis,
                performability_script=perf,
                secret=(oi == 3),
            )
        )

    enc_acc = op_or(
        op_cmp("LTE", l1_dist_point("char_atreides", "Golden_Path", 0.0), num_const(1.05)),
        op_cmp("GTE", bptr("char_atreides", "Power_Prescience", 1.0), num_const(-1.0)),
    )
    enc_des = op_add(
        num_const(0.85),
        op_mul(l1_dist_point("char_atreides", "Golden_Path", 0.40), num_const(-0.20)),
        op_mul(bptr("char_atreides", "Power_Prescience", 1.0), num_const(0.20)),
    )

    return make_encounter(
        enc_id=enc_id,
        title=titles[book_num],
        text=proses[book_num],
        connected_spools=[spool_id],
        options=compiled_opts,
        creation_index=creation_index,
        earliest_turn=0,
        latest_turn=999,
        acceptability_script=enc_acc,
        desirability_script=enc_des,
        graph_x=(book_num - 1) * 5000 + 4400,
        graph_y=0,
    )
