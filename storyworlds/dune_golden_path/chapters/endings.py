#!/usr/bin/env python3
"""All 16 Epilogue Endings for The Golden Path: Chronicles of Dune.

Includes:
  - 9 Book IV Grand Culminating Endings
  - 3 Secret / Super-Secret Endings (page_secret_*, gated with multi-var + Absolute Value + p2)
  - 3 Early Historical Hinge Counterfactual Endings (Books I, II, III)
  - 1 Universal Fallback Ending (page_end_fallback, acceptability=true, desirability=-0.25)
"""

from __future__ import annotations

from typing import Any, Dict, List

from schema_dsl import (
    bptr,
    des_linear,
    make_encounter,
    num_const,
    op_abs,
    op_and,
    op_cmp,
    op_or,
)


def build_endings(start_index: int) -> List[Dict[str, Any]]:
    specs: List[Dict[str, Any]] = [
        # --- 9 BOOK IV GRAND CULMINATING ENDINGS ---
        {
            "id": "page_end_the_scattering",
            "title": "The Great Scattering",
            "text": (
                "\"Arrakis teaches the attitude of the knife—chopping off what's incomplete and saying: "
                "Now it's complete because it's ended here.\" — Collected Sayings of Muad'Dib.\n\n"
                "The God Emperor dissolves into the foaming current of the Idaho River, and ten thousand sandtrout "
                "burst from his ruined segments to race southward toward the Sareer. Within a generation the green "
                "gardens of Rakis wither back into singing dunes. Across the Old Imperium the Famine Times break the "
                "habit of obedience forever. Carrying Siona's invisible genes aboard Ixian no-ships, billions pour "
                "into the unmapped black beyond every oracle's sight. Humanity scatters too far and too wildly for "
                "any single predator, prophet, or empire to ever close its fist around them again. The Tyrant's "
                "three-thousand-year cage has accomplished its only mercy: teaching the bird to fly past the stars."
            ),
            "acc": op_or(
                op_cmp("GTE", bptr("char_atreides", "Golden_Path"), num_const(0.05)),
                op_cmp("GTE", bptr("char_atreides", "Tyranny_Scattering"), num_const(0.05)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Golden_Path", 0.70),
                    ("char_atreides", "Tyranny_Scattering", 0.65),
                    ("char_siona", "pTyranny_Scattering", 0.30),
                ],
                bias=0.45,
            ),
        },
        {
            "id": "page_end_pearls_of_shai_hulud",
            "title": "The Pearls of Shai-Hulud",
            "text": (
                "\"Bless the Maker and His water. Bless the coming and going of Him. May His passage cleanse "
                "the world.\" — Old Fremen Invocation, Recovered at Sietch Tabr.\n\n"
                "Every sandtrout that flees Leto's melting carcass carries an infinitesimal pearl of his dreaming "
                "consciousness down into the bedrock of Rakis. Centuries later, when colossal worms breach the "
                "reborn erg, each Maker bears the quiet, patient memory of the boy who surrendered flesh so the "
                "desert might live. The Museum Fremen throw away their theatrical rags and relearn the true seal "
                "of the stillsuit, reading wind-sign on the open bled once more. Melange flows again not as an "
                "imperial chain but as the breath of an untamable planet, and somewhere beneath a mile of dry "
                "sand, the endless dream of Leto II turns peacefully in the dark."
            ),
            "acc": op_or(
                op_cmp("GTE", bptr("char_atreides", "Ecology_Spice"), num_const(0.05)),
                op_cmp("GTE", bptr("char_atreides", "Fremen_Empire"), num_const(0.10)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Ecology_Spice", 0.70),
                    ("char_atreides", "Fremen_Empire", 0.60),
                    ("char_stilgar", "pFremen_Empire", 0.30),
                ],
                bias=0.42,
            ),
        },
        {
            "id": "page_end_siona_duncan_republic",
            "title": "The Unforeseen Republic",
            "text": (
                "\"Beware of heroes. Much better to rely on your own judgment, and your own mistakes.\" "
                "— Siona Atreides, Address to the Disbanded Fish Speakers.\n\n"
                "Standing above the steaming gravel bank where the Worm-Emperor breathed his last, Siona and "
                "Duncan Idaho refuse the golden seal Moneo died guarding. Neither will mount a throne; neither "
                "will permit a priesthood to embalm the rebellion into another orthodoxy. Together they break the "
                "Fish Speaker command hierarchies into local councils, open the spice hoards to the Great Houses "
                "and free cities alike, and invite the Bene Gesserit to survive by persuasion rather than secret "
                "breeding. The resulting century is loud, quarrelsome, and magnificently unpredicted—the first "
                "truly human age in four millennia."
            ),
            "acc": op_or(
                op_cmp("LTE", bptr("char_atreides", "Prescience_Humility"), num_const(0.25)),
                op_cmp("GTE", bptr("char_atreides", "Bene_Gesserit_Autonomy"), num_const(0.0)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Prescience_Humility", -0.65),
                    ("char_atreides", "Bene_Gesserit_Autonomy", 0.65),
                    ("char_duncan", "p2Tyranny_Scattering", 0.30),
                ],
                bias=0.42,
            ),
        },
        {
            "id": "page_end_eternal_worm_stasis",
            "title": "The Ten-Thousand-Year Peace",
            "text": (
                "\"I give you a peace so heavy that your descendants will curse its name across the galaxy—unless "
                "I grow too fond of my own quiet.\" — The Stolen Journals, Suppressed Codex.\n\n"
                "At the crest of the Idaho bridge, Leto's prescient reflex overrides his own grand design. The "
                "armored cart reverses off the span half a heartbeat before Nayla's lasgun shears the cables. "
                "Siona is taken alive; Duncan falls beneath stunner fire; Hwi Noree weeps inside the Citadel's "
                "high tower as the Tyrant seals the Sareer behind thicker walls. Leto's Peace stretches into a "
                "fourth millennium, then a fifth. No war mars the Million Worlds, no starvation stalks a single "
                "village—and slowly, gently, beneath the gaze of an undying God, human daring goes to sleep "
                "forever."
            ),
            "acc": op_or(
                op_cmp("GTE", bptr("char_atreides", "Prescience_Humility"), num_const(-0.35)),
                op_cmp("LTE", bptr("char_atreides", "Tyranny_Scattering"), num_const(0.60)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Prescience_Humility", 0.65),
                    ("char_atreides", "Tyranny_Scattering", -0.70),
                    ("char_moneo", "pGolden_Path", 0.25),
                ],
                bias=0.40,
            ),
        },
        {
            "id": "page_end_hwi_mortal_elegy",
            "title": "The Elegy of Hwi Noree",
            "text": (
                "\"They forged her in a no-globe to be everything I could never touch, and forgot that even "
                "a monster remembers how a boy once wept.\" — Fragment Inscribed on Tuono Stone.\n\n"
                "When the suspension cables scream and snap, Leto turns his armored bulk downward not to fulfill "
                "prophecy, but to cradle Hwi Noree from the falling masonry and the river's steam. The Ixian "
                "ambassador lives to hear the last whispered words of the human child buried beneath three "
                "thousand years of sandtrout scales. Moved by the mercy of a dying tyrant, Hwi devotes her "
                "remaining years to curating Leto's true journals, tempering the violent birth of the post-Imperial "
                "age with compassion—even as the Golden Path trembles on a knife-edge of mortal uncertainty."
            ),
            "acc": op_or(
                op_cmp("LTE", bptr("char_atreides", "Golden_Path"), num_const(0.65)),
                op_cmp("GTE", bptr("char_atreides", "Ancestral_Self"), num_const(0.35)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Golden_Path", -0.65),
                    ("char_atreides", "Ancestral_Self", 0.60),
                    ("char_hwi", "p2Ancestral_Self", 0.35),
                ],
                bias=0.40,
            ),
        },
        {
            "id": "page_end_kralizec_extinction",
            "title": "Kralizec: The Typhoon Struggle",
            "text": (
                "\"You saw the jihad and flinched. Now look past it into the quiet where no human voice answers "
                "another across the dark.\" — Leto II to the Blind Preacher.\n\n"
                "The Worm dies too early, before Siona's invisible bloodline can root itself across the stars, "
                "and the old fanaticism of the Jihad erupts from three millennia of compression. In the chaos "
                "that follows, Ixian laboratories unleash autonomous hunter-seekers guided by prescient logic "
                "engines. Every settled world still lies mapped inside the clear corridors of oracle-sight. "
                "Without the Shield of Siona or the wild flight of the Scattering, the Typhoon Struggle sweeps "
                "from Core to Rim until only wind and red dust whisper across silent stone."
            ),
            "acc": op_or(
                op_cmp("LTE", bptr("char_atreides", "Golden_Path"), num_const(0.60)),
                op_cmp("GTE", bptr("char_atreides", "Jihad_Restraint"), num_const(-0.30)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Golden_Path", -0.65),
                    ("char_atreides", "Jihad_Restraint", 0.65),
                    ("char_guild_tleilax", "p2Prescience_Humility", 0.25),
                ],
                bias=0.38,
            ),
        },
        {
            "id": "page_end_fish_speaker_theocracy",
            "title": "The Church of the Divided God",
            "text": (
                "\"Gods are safest once they stop speaking; then their priests may translate silence into tax "
                "ledgers.\" — Harq al-Ada, Commentary on the Qizarate.\n\n"
                "Before the steam has cleared from the Idaho gorge, Nayla and the senior Fish Speaker commanders "
                "declare the assassination a sacred martyrdom foreordained by the Divided God. Siona's rebels are "
                "hunted as heretics; the ancient Qizarate liturgy is fused with Fish Speaker barracks discipline. "
                "A vast bureaucratic theocracy locks down the spice silos of Rakis, issuing indulgences in "
                "gram-weights of melange and turning three thousand years of Leto's dark irony into unquestioned "
                "scripture. The Emperor's body is gone, yet his shadow rules ten thousand altars."
            ),
            "acc": op_or(
                op_cmp("LTE", bptr("char_atreides", "Fremen_Empire"), num_const(0.65)),
                op_cmp("GTE", bptr("char_atreides", "Jihad_Restraint"), num_const(-0.35)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Fremen_Empire", -0.65),
                    ("char_atreides", "Jihad_Restraint", 0.55),
                    ("char_alia", "pAncestral_Self", -0.25),
                ],
                bias=0.38,
            ),
        },
        {
            "id": "page_end_ixian_tleilaxu_dominion",
            "title": "The Tank and the Machine",
            "text": (
                "\"He who can destroy a thing controls it—until someone learns to manufacture a cheaper shadow "
                "of the thing in glass.\" — Guild Navigator's Memo, Year 13,740 AG.\n\n"
                "With the last living sandworm dissolved in river water and the wet ecology of Rakis too far "
                "gone for the sandtrout to reclaim, the ancient monopoly of Arrakis shatters into industrial "
                "parts. Bene Tleilaxu axolotl tanks flood the Imperium with synthetic melange while Ixian "
                "navigation computers replace the mutated Guild Steersmen inside every Heighliner. The Bene "
                "Gesserit bargain desperately for scraps of old genetic archives as a cold, hyper-rational "
                "technocracy inherits the stars—free of prophets, yet bound to the silent owners of the tanks."
            ),
            "acc": op_or(
                op_cmp("LTE", bptr("char_atreides", "Bene_Gesserit_Autonomy"), num_const(0.55)),
                op_cmp("LTE", bptr("char_atreides", "Ecology_Spice"), num_const(0.55)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Bene_Gesserit_Autonomy", -0.60),
                    ("char_atreides", "Ecology_Spice", -0.65),
                    ("char_guild_tleilax", "pEcology_Spice", -0.30),
                ],
                bias=0.38,
            ),
        },
        {
            "id": "page_end_abomination_awakening",
            "title": "The Chorus of the Swarm",
            "text": (
                "\"Within every pre-born skull waits a parliament of ghosts, and the loudest ghost is always "
                "the one who hungered most for power.\" — Reverend Mother Jessica's Warning.\n\n"
                "As the boiling river breaks Leto's physical discipline, the fragile inner treaty led by ancient "
                "Harum collapses. Baron Vladimir Harkonnen, Agamemnon, and ten thousand forgotten conquerors tear "
                "loose inside the dying God Emperor's mind at the exact instant his sandtrout separate. When new "
                "sandworms rise centuries later from the dunes of Rakis, they carry not a patient dream but an "
                "ancestral fever—turning the melange itself into a perilous whisper that drives every spice-eater "
                "to the brink of Abomination."
            ),
            "acc": op_or(
                op_cmp("LTE", bptr("char_atreides", "Ancestral_Self"), num_const(0.70)),
                op_cmp("LTE", bptr("char_alia", "Ancestral_Self"), num_const(0.15)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Ancestral_Self", -0.80),
                    ("char_harkonnen", "pAncestral_Self", -0.45),
                    ("char_alia", "p2Ancestral_Self", -0.30),
                ],
                bias=0.38,
            ),
        },
        # --- 3 SECRET & SUPER-SECRET ENDINGS (multi-var + Absolute Value + p2) ---
        {
            "id": "page_secret_dar_es_balat_archive",
            "title": "Secret Epilogue: The Vault of Dar-es-Balat",
            "text": (
                "\"My journals are not a boast, Sisters; they are a confession addressed to the only minds "
                "patient enough to read ten thousand years late.\" — Leto II, Dar-es-Balat Crystal #1.\n\n"
                "Fifteen centuries after the Idaho River bridge falls, a Bene Gesserit scholar descends beneath "
                "the deep sands of Dar-es-Balat and unseals Leto's hidden library of ridulian crystals. Because "
                "your lineage preserved both the rigor of the Golden Path and lucid second-order honesty with "
                "your adversaries, the Sisterhood finally comprehends the Tyrant's deepest lesson: human survival "
                "cannot be bred like cattle or steered from hidden rooms. Abandoning the ancient dream of a "
                "Kwisatz Haderach forever, the Sisterhood opens its archives to the Scattering and becomes "
                "humanity's steward rather than its puppeteer."
            ),
            "acc": op_and(
                op_cmp("LTE", op_abs(bptr("char_atreides", "Prescience_Humility")), num_const(0.58)),
                op_cmp("GTE", bptr("char_atreides", "Golden_Path"), num_const(0.05)),
                op_cmp("GTE", bptr("char_moneo", "p2Golden_Path"), num_const(0.0)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Golden_Path", 0.80),
                    ("char_moneo", "p2Golden_Path", 0.65),
                    ("char_atreides", "Tyranny_Scattering", 0.40),
                ],
                bias=0.58,
                abs_term=("char_atreides", "Prescience_Humility", -0.50),
            ),
        },
        {
            "id": "page_secret_zensunni_wanderer",
            "title": "Secret Epilogue: The Zensunni Third Way",
            "text": (
                "\"The mystery of life isn't a problem to solve, but a reality to experience—and the desert "
                "never asks to be worshipped.\" — Zensunni Oral History.\n\n"
                "Across four books and three and a half millennia, your choices never surrendered completely "
                "to fanaticism, imperial vanity, or ancestral possession. From Paul's first restraint in Sietch "
                "Tabr through Chani's fierce tenderness, Duncan's stubborn decency, and Siona's clear-eyed "
                "rebellion, a quiet third thread ran unbroken beneath the roar of prophecy. When Rakis returns "
                "to sand and the no-ships depart, small Zensunni brotherhoods carry water-discipline—not holy "
                "war—into a thousand new skies. Astaghfirullah: no man calls himself God, and the people live."
            ),
            "acc": op_and(
                op_cmp("GTE", bptr("char_atreides", "Fremen_Empire"), num_const(0.10)),
                op_cmp("LTE", bptr("char_atreides", "Jihad_Restraint"), num_const(0.05)),
                op_cmp("GTE", bptr("char_atreides", "Ancestral_Self"), num_const(0.10)),
                op_cmp("LTE", op_abs(bptr("char_atreides", "Prescience_Humility")), num_const(0.58)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Fremen_Empire", 0.65),
                    ("char_atreides", "Jihad_Restraint", -0.70),
                    ("char_atreides", "Ancestral_Self", 0.60),
                ],
                bias=0.60,
                abs_term=("char_atreides", "Prescience_Humility", -0.35),
            ),
        },
        {
            "id": "page_secret_count_fenring_shadow",
            "title": "Super-Secret Epilogue: Arafel Unbound (The Fenring Horizon)",
            "text": (
                "\"There is a dark cloud at the end of every oracle's sight, and only those who step willingly "
                "into its shadow ever taste freedom.\" — Fragment Attributed to Count Hasimir Fenring.\n\n"
                "You walked the razor edge first glimpsed in Count Fenring's silent mercy on the floor of "
                "Arrakeen: balancing prescient power against genuine blindness, sovereign autonomy against "
                "every faction's expectations, until every predictive machine, Bene Gesserit calculus, and "
                "Guild Navigator chart collapses into pure static. When the Idaho River closes over the "
                "God Emperor, no successor oracle can ever arise again. History ceases to be a corridor carved "
                "in stone and becomes once more an unmapped ocean under dark, welcoming stars."
            ),
            "acc": op_and(
                op_cmp("LTE", op_abs(bptr("char_atreides", "Prescience_Humility")), num_const(0.58)),
                op_cmp("GTE", bptr("char_atreides", "Bene_Gesserit_Autonomy"), num_const(0.05)),
                op_cmp("GTE", bptr("char_atreides", "Tyranny_Scattering"), num_const(0.05)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Bene_Gesserit_Autonomy", 0.75),
                    ("char_atreides", "Tyranny_Scattering", 0.75),
                    ("char_siona", "p2Prescience_Humility", -0.60),
                ],
                bias=0.68,
                abs_term=("char_atreides", "Prescience_Humility", -0.65),
            ),
        },
        # --- 3 EARLY HISTORICAL HINGE COUNTERFACTUAL ENDINGS ---
        {
            "id": "page_end_b1_desert_refusal",
            "title": "Book I Counterfactual: Usul of the Deep Bled",
            "text": (
                "\"A man may step off the golden track only once, before the first legion boards a Heighliner.\" "
                "— Princess Irulan, Apocryphal Drafts.\n\n"
                "On the balcony of Arrakeen, with Shaddam IV defeated and ten thousand Fedaykin roaring "
                "'Muad'Dib!', you shatter the ducal signet on the stone and refuse the Lion Throne. Naming "
                "Stilgar guardian of a free, fiercely neutral Arrakis, you slip southward into the deep erg "
                "beside Chani before the Qizarate can ever be born. Sixty-one billion lives across the Known "
                "Universe are spared the storm of the Jihad. The Great Houses quarrel for another century, the "
                "Golden Path remains untrodden—yet in a quiet palmary beyond the southern shield wall, Usul "
                "grows old as a mortal man."
            ),
            "acc": op_or(
                op_cmp("LTE", bptr("char_atreides", "Jihad_Restraint"), num_const(0.15)),
                op_cmp("LTE", bptr("char_atreides", "Prescience_Humility"), num_const(0.25)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Jihad_Restraint", -0.65),
                    ("char_atreides", "Fremen_Empire", 0.50),
                ],
                bias=0.35,
            ),
        },
        {
            "id": "page_end_b2_ghola_chani",
            "title": "Book II Counterfactual: The Gilded Exile of Tupile",
            "text": (
                "\"What is an empire weighed against the warmth of one beloved hand returned from the grave?\" "
                "— Scytale, Tleilaxu Report to Bandalong.\n\n"
                "Blinded by the Stone Burner and broken by grief in Sietch Tabr, Paul Atreides yields what no "
                "army could seize by force. Surrendering his CHOAM shares and the Imperial Regency to the "
                "Conspiracy, he boards a Guild Heighliner bound for the hidden sanctuary worlds of Tupile, "
                "clutching the Tleilaxu promise of a resurrected Chani. When the axolotl tank opens, she wears "
                "Chani's face and voice—yet behind her eyes lingers a subtle cage. Back in the Imperium, Alia "
                "and the Guild carve the ruins while the Golden Path vanishes into myth."
            ),
            "acc": op_or(
                op_cmp("LTE", bptr("char_atreides", "Golden_Path"), num_const(0.15)),
                op_cmp("LTE", bptr("char_atreides", "Fremen_Empire"), num_const(0.20)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Golden_Path", -0.65),
                    ("char_guild_tleilax", "p2Prescience_Humility", 0.45),
                ],
                bias=0.35,
            ),
        },
        {
            "id": "page_end_b3_abomination_reign",
            "title": "Book III Counterfactual: Empress Alia of the Baron's Mask",
            "text": (
                "\"She asked one ghost to quiet the chorus, and woke to find Giedi Prime laughing through her "
                "lips.\" — Ghanima Atreides, Sealed Testimony.\n\n"
                "In the greening mud outside Arrakeen, the Baron's cold cunning inside St. Alia of the Knife "
                "outmaneuvers the young twins before the sandtrout symbiosis can complete. Leto II disappears "
                "into the collapsing erg; Stilgar's rebel sietches are drowned beneath diverted qanats; Farad'n "
                "withdraws behind the iron walls of Salusa Secundus. From her gilded Temple, Empress Alia rules "
                "a decadent Harkonnen-Atreides dynasty while the last wild sandworms suffocate beneath irrigated "
                "gardens, leaving the Imperium blind to the coming dark."
            ),
            "acc": op_or(
                op_cmp("LTE", bptr("char_atreides", "Ancestral_Self"), num_const(0.20)),
                op_cmp("LTE", bptr("char_alia", "Ancestral_Self"), num_const(0.15)),
            ),
            "des": des_linear(
                [
                    ("char_atreides", "Ancestral_Self", -0.65),
                    ("char_harkonnen", "pAncestral_Self", -0.45),
                ],
                bias=0.35,
            ),
        },
        # --- UNIVERSAL LOW-PRIORITY FALLBACK ENDING ---
        {
            "id": "page_end_fallback",
            "title": "Dust Upon the Wind of Arrakis",
            "text": (
                "\"Time is a Coriolis wind; it strips the plaster from every palace until only the bedrock "
                "of human choice remains.\" — Anonymous Archivist of Rakis.\n\n"
                "No single prophecy claims the final chapter of the Atreides chronicle. From Caladan's rain "
                "to Arrakeen's jihad, from the haunted Regency of Sietch Tabr to the high bridge above the "
                "Idaho River, your lineage pulled simultaneously toward desert freedom, imperial duty, and "
                "mortal mercy. Centuries later, historians on distant worlds sift contradictory fragments of "
                "Muad'Dib, the Twins, and the God Emperor—never quite agreeing whether humanity was broken "
                "by their vision or quietly granted one more breath beneath the stars."
            ),
            "acc": True,
            "des": num_const(-0.25),
        },
    ]

    out: List[Dict[str, Any]] = []
    for offset, sp in enumerate(specs):
        out.append(
            make_encounter(
                enc_id=sp["id"],
                title=sp["title"],
                text=sp["text"],
                connected_spools=["spool_endings"],
                options=[],
                creation_index=start_index + offset,
                earliest_turn=0,
                latest_turn=999,
                acceptability_script=sp["acc"],
                desirability_script=sp["des"],
                graph_x=4800,
                graph_y=offset * 180,
            )
        )
    return out
