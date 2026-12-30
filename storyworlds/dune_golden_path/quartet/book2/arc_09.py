#!/usr/bin/env python3
"""Dune Messiah · Book II of The Golden Path (10,205–10,207 AG) — Arc 09.

24 bespoke SweepWeave 0.1.9 encounters (b2_a09_e01 .. b2_a09_e24):
Irulan's tearful confession and penitent oath, Scytale's whispered ultimatum
offering a Chani ghola from an axolotl tank, and the sudden crack in Paul's
iron prescience revealing twin heirs instead of one.
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    # ------------------------------------------------------------------
    # TIER 1 (e01..e08): Irulan's Tearful Confession & Penitent Oath
    # ------------------------------------------------------------------
    {
        "id": "b2_a09_e01",
        "title": "The Ink-Stained Confessional in Sietch Tabr",
        "prose": (
            "\"Confession is the final luxury of the defeated, for it asks the victim to carry the traitor's grief.\" "
            "— Princess Irulan, Secret Chronicles of Muad'Dib. Behind the heavy moisture-seals of Sietch Tabr, the "
            "Princess-Consort kneels on woven spice-fiber beside your low cushions, salt tears slipping down cheeks "
            "that once held Corrino marble. Though Stone Burner fire stole your eyes, locked prescience paints every "
            "tremor of the crystal contraceptive vial she lays against your boot while Chani's shadow darkens the archway."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Lift the crystal vial from her trembling palms and demand every name inside the Wallach IX conspiracy.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan exhales a ragged sob and names Gaius Helen Mohiam, Navigator Edric, and the Face "
                            "Dancer Scytale in one breathless rush. Her Corrino poise shatters completely, leaving "
                            "only a frightened chronicler begging to serve your house."
                        ),
                        "next": "b2_a09_e09",
                    },
                    {
                        "text": (
                            "Chani steps past the woven hangings, knuckles white around her stillsuit belt, snarling "
                            "that court names mean nothing beside stolen years. Irulan shrinks beneath the Fremen "
                            "woman's fierce stare, withholding the Sisterhood's deepest orbital ciphers."
                        ),
                        "next": "b2_a09_e10",
                    },
                    {
                        "text": (
                            "Your blind face tilts as you detect a faint, practiced cadence beneath her weeping: even "
                            "in genuine contrition, Bene Gesserit conditioning edits her admissions so the Sisterhood's "
                            "breeding archives stay buried beneath imperial rumor."
                        ),
                        "next": "b2_a09_e11",
                    },
                ],
            },
            {
                "text": "Tell Irulan quietly that you knew about the monthly contraceptive doses from the very first cup.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Horror bleaches the last color from Irulan's throat as she understands your iron sight "
                            "measured her poison as a grotesque mercy—delaying the fatal birth your visions promised. "
                            "She bows her forehead onto Tabr's cold stone."
                        ),
                        "next": "b2_a09_e10",
                    },
                    {
                        "text": (
                            "Chani's sharp intake of breath cuts across the quiet chamber; she accuses you of hoarding "
                            "her own body's truth inside your oracle cage. Irulan watches the sudden fissure widen "
                            "between Emperor and concubine with stricken helplessness."
                        ),
                        "next": "b2_a09_e11",
                    },
                    {
                        "text": (
                            "A cold irony settles over the dim alcove: by confessing your foreknowledge, you strip "
                            "Irulan of even her guilt's sovereignty, turning her treason into one more gear inside "
                            "the terrible prescient engine she hoped to jam."
                        ),
                        "next": "b2_a09_e09",
                    },
                ],
            },
            {
                "text": "Leave Irulan's judgment to Chani's Fremen water-right while you listen motionless in the spice-heavy dark.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani lifts the princess by one silken sleeve and strips away her imperial shawl, "
                            "declaring that a daughter of Shaddam will earn her moisture-debt beside Tabr's water-clerks "
                            "rather than die cleanly on silk."
                        ),
                        "next": "b2_a09_e11",
                    },
                    {
                        "text": (
                            "Irulan lifts her chin with bruised dignity, insisting that no sietch council holds "
                            "jurisdiction over an anointed Empress of the Million Worlds. Chani's laugh sounds dry as "
                            "wind scraping across a bleached sandworm rib."
                        ),
                        "next": "b2_a09_e09",
                    },
                    {
                        "text": (
                            "As Chani binds the princess to desert custom, your empty sockets track how swiftly "
                            "Irulan's fingers memorize the latch-pattern of Tabr's inner corridor—a historian's "
                            "reflex surviving even beneath sincere tears."
                        ),
                        "next": "b2_a09_e10",
                    },
                ],
            },
            {
                "text": "[VOICE] Pitch a low harmonic beneath Irulan's breath to strip away Bene Gesserit grief-armor until bare truth speaks.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The calibrated syllable slides past her Sisterhood training and unlocks her jaw; Irulan "
                            "weeps openly that she poisoned Chani out of barren jealousy before Mohiam ever offered "
                            "political excuses, breaking her last mask before you."
                        ),
                        "next": "b2_a09_e09",
                    },
                    {
                        "text": (
                            "Irulan's prana-bindu muscles knot violently against your command, biting her own tongue "
                            "until copper stains her lip. She glares through blurred tears, accusing you of wielding "
                            "your mother's cruelest weapon inside your own house."
                        ),
                        "next": "b2_a09_e11",
                    },
                    {
                        "text": (
                            "Beneath the compelled confession, Chani hears your Voice echo the cold surgical precision "
                            "of Wallach IX itself; for a fleeting pulse, the woman who loves you recoils from the "
                            "imperious instrument you have become."
                        ),
                        "next": "b2_a09_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e02",
        "title": "Chani's Blade at the Empress's Collar",
        "prose": (
            "Glowglobes float low above the rock-carved sitting room, tinting Chani's gaunt cheekbones the color of "
            "roasted spice. Heavy with the accelerated Fremen fertility diet, she presses the milky edge of her "
            "crysknife beneath Irulan's jaw where a pulse hammers against pale skin. The scent of cinnamon sweat, "
            "crushed creosote, and court perfume crowds your nostrils. Inside your eyeless skull, prescience replays "
            "this exact stance down to the millimeter—yet Chani's trembling shoulder smells suddenly of fresh fury."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Lay your bare hand gently over Chani's knife-wrist and whisper that this blood will darken our child's cradle.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani's wrist relaxes fraction by fraction against your dry palm; she spits once beside "
                            "Irulan's hem and slides the tooth of Shai-Hulud back into its sheath, swearing she spares "
                            "the princess solely for the unborn life."
                        ),
                        "next": "b2_a09_e10",
                    },
                    {
                        "text": (
                            "Chani jerks her arm free, eyes blazing blue-on-blue, demanding why sixty-one billion died "
                            "for your banners while one imperial poisoner still breathes Tabr's air. Irulan stays "
                            "frozen, awaiting the downward flick of ivory."
                        ),
                        "next": "b2_a09_e11",
                    },
                    {
                        "text": (
                            "When Chani finally lowers the crysknife, Irulan does not flee; instead, her trembling "
                            "hand rises to steady the swaying concubine's elbow, an involuntary tenderness neither "
                            "woman dared predict two heartbeats ago."
                        ),
                        "next": "b2_a09_e12",
                    },
                ],
            },
            {
                "text": "Remind Chani calmly that killing Shaddam's daughter now hands the Landsraad and Guild a blood-banner.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani's jaw locks as statecraft overrides sietch vengeance; she withdraws two paces, "
                            "hissing that an Emperor's concubine must swallow gall so CHOAM ledgers remain tidy. "
                            "Irulan bows her head in silent, ashamed acknowledgment."
                        ),
                        "next": "b2_a09_e11",
                    },
                    {
                        "text": (
                            "Chani laughs harshly and traces a crimson thread across Irulan's satin collar, saying "
                            "the Great Houses already plot your death behind Edric's tank. Only Stilgar's coughing "
                            "warning at the seal stops the thrust."
                        ),
                        "next": "b2_a09_e12",
                    },
                    {
                        "text": (
                            "Irulan absorbs your cold political arithmetic with eyes wide and glistening—realizing "
                            "you value her neck as a diplomatic seal, yet recognizing in the tremor of your mouth "
                            "how fiercely you dread losing Chani."
                        ),
                        "next": "b2_a09_e10",
                    },
                ],
            },
            {
                "text": "Invite Irulan to draw breath and answer Chani directly without imperial titles or Bene Gesserit riddles.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "With the milky blade dimpling her skin, Irulan whispers that she envied Chani's shared "
                            "bed more than any throne and asks for no pardon—only permission to tend the coming "
                            "birth. Chani's blade drops half a span."
                        ),
                        "next": "b2_a09_e12",
                    },
                    {
                        "text": (
                            "Irulan's voice cracks mid-sentence, slipping back into stiff court apologies that inflame "
                            "Chani's desert temper; only a sudden spasm beneath Chani's ribs forces the Fremen woman "
                            "back onto the padded bench."
                        ),
                        "next": "b2_a09_e10",
                    },
                    {
                        "text": (
                            "Hearing Irulan plead with raw, unscripted humility rattles your locked memory—in none "
                            "of your colder imperial futures did Corrino pride shatter so cleanly beneath a desert "
                            "woman's unadorned crysknife."
                        ),
                        "next": "b2_a09_e11",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Step precisely onto the tile where Chani's balance falters so her blade turns aside without a word.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Moving eyeless on exact memory, you catch Chani's elbow the instant her high-spice fever "
                            "sways her knee; the crysknife misses Irulan's throat cleanly, and Chani leans her damp "
                            "brow against your chest in exhausted trust."
                        ),
                        "next": "b2_a09_e10",
                    },
                    {
                        "text": (
                            "Your blind intercept lands a hair too soon—Chani stumbles off-rhythm and gasps in anger "
                            "at being choreographed like a temple marionette, tearing her sleeve away before Irulan "
                            "can steady the falling blade."
                        ),
                        "next": "b2_a09_e12",
                    },
                    {
                        "text": (
                            "Even as your foot meets the foreseen flagstone, a whisper of dizziness brushes your inner "
                            "vision—Irulan blinked twice where the vision showed once, an impossible micro-fracture "
                            "along the iron corridor of time."
                        ),
                        "next": "b2_a09_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e03",
        "title": "The Sealed Cipher of Wallach IX",
        "prose": (
            "Across a scarred spice-wood table, Irulan unfastens the hollow turquoise clasp from her braid and shakes "
            "three metallic micro-dots onto linen. Each speck holds encoded minutes from Wallach IX—Reverend Mother "
            "Mohiam's genetic demands, Guild Navigator Edric's tarrying orbit, and Tleilaxu notes signed with Scytale's "
            "shifting glyph. Outside Tabr's ventilation shafts, a dry dusk wind whines across the erg while Irulan "
            "waits with lowered gaze for your Mentat dissection of her former allies."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Cross-index the Wallach IX dispatch dates against Edric's spice-ship arrivals to map every unseen blind spot.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The ledger clicks together like tumbler pins: wherever Edric's tank drifted close to "
                            "Arrakeen, Scytale's couriers shifted safe-houses inside the muddy oracle haze. Irulan "
                            "supplies the missing departure codes without hesitation."
                        ),
                        "next": "b2_a09_e11",
                    },
                    {
                        "text": (
                            "Half the cipher dates are scrubbed with Tleilaxu solvent; Irulan admits bitterly that "
                            "Scytale never trusted a Corrino princess with his true arrival timetable, leaving wide "
                            "black seams around Sietch Tabr itself."
                        ),
                        "next": "b2_a09_e12",
                    },
                    {
                        "text": (
                            "In the margin of Mohiam's third micro-dot sits an unexpected line: the Bene Gesserit "
                            "feared not merely your empire, but a genetic branch neither Wallach IX nor the Guild "
                            "could trace beyond this birth."
                        ),
                        "next": "b2_a09_e13",
                    },
                ],
            },
            {
                "text": "Crush the Sisterhood's micro-dots beneath your heel so their scheming dies unrecorded inside Sietch Tabr.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Metallic dust grinds into the sandstone floor; Irulan watches her last bridge to Wallach "
                            "IX vanish without flinching, exhaling as though an invisible iron chain finally slipped "
                            "from her collarbone."
                        ),
                        "next": "b2_a09_e12",
                    },
                    {
                        "text": (
                            "Irulan protests urgently that destroying the courier signatures blinds your Fedaykin "
                            "marshals against Scytale's approaching knife, accusing you of trusting oracle arrogance "
                            "over plain physical counter-intelligence."
                        ),
                        "next": "b2_a09_e13",
                    },
                    {
                        "text": (
                            "Even as the wafer fractures underfoot, you recall Irulan's habit of transcribing royal "
                            "dispatches in twin shorthand—part of that cipher already lives inside her memory, awaiting "
                            "the right historian's hour."
                        ),
                        "next": "b2_a09_e11",
                    },
                ],
            },
            {
                "text": "Order Irulan to compose a forged reply to Scytale and Edric so the conspirators step into Tabr's light.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan seals a plausible lament over Chani's failing pulse onto fresh ridulian film, "
                            "mimicking her old fretful prose with unsettling skill—luring the Face Dancer out from "
                            "behind Arrakeen's pilgrim alleys."
                        ),
                        "next": "b2_a09_e13",
                    },
                    {
                        "text": (
                            "Irulan's fingers stall over the stylus; she warns that Scytale reads micro-tremors in "
                            "ink pressure better than any Truthsayer, and a clumsy bait will send him straight toward "
                            "the birth-chamber instead."
                        ),
                        "next": "b2_a09_e11",
                    },
                    {
                        "text": (
                            "After dispatching the decoy, you catch a soft, troubling silence in Irulan's breathing—she "
                            "wonders whether you truly intend to arrest the Face Dancer, or to hear the forbidden "
                            "offer he carries in his sleeve."
                        ),
                        "next": "b2_a09_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace the chemical binder on the micro-dots to separate Mohiam's ink from Tleilaxu biological wax.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Rolling the specks between thumb and forefinger, your Mentat computation isolates a sharp "
                            "ammonia ester used exclusively on axolotl transport seals—proving Scytale brought live "
                            "cellular harvest kits directly onto Arrakis."
                        ),
                        "next": "b2_a09_e11",
                    },
                    {
                        "text": (
                            "The Tleilaxu wax turns out to be laced with a mild soporific dust meant to dull a "
                            "reader's prana-bindu; your metabolism neutralizes the sting, though Irulan's cheek pales "
                            "at how lightly her co-conspirators risked her life."
                        ),
                        "next": "b2_a09_e13",
                    },
                    {
                        "text": (
                            "More chilling than the Tleilaxu resin is its freshness: the seal cured less than six "
                            "hours ago, meaning Scytale did not send a courier from Arrakeen—he already walks "
                            "inside Sietch Tabr's moisture-rings."
                        ),
                        "next": "b2_a09_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e04",
        "title": "Alia's Cold Tribunal Over the Princess",
        "prose": (
            "Silver bells chiming softly against her robes, St. Alia of the Knife parts Tabr's woven curtain with "
            "the terrible serenity of a sixteen-year-old who carries ten thousand dead voices behind her ribcage. "
            "She circles kneeling Irulan like a desert hawk inspecting a bruised dove, her spice-blue stare gleaming "
            "with fierce Qizarate zeal. Behind her adolescent cadence, you hear a faint, gravelly ancestral chuckle "
            "hungry for blood—asking why the blind Emperor hesitates to give a traitor to the Temple executioners."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Forbid Alia's priests from touching Irulan and warn your sister to guard the crowded hallway of her own mind.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia flinches as though struck by cold wind, her raised hand dropping away from Irulan's "
                            "shoulder. For a heartbeat the temple goddess vanishes, leaving your terrified younger "
                            "sister pleading silently for guidance you barely possess."
                        ),
                        "next": "b2_a09_e12",
                    },
                    {
                        "text": (
                            "Alia's mouth tightens into an imperial sneer far older than her years; she retorts that "
                            "a blind brother who pities poisoners will soon need his sister's priests to hold the "
                            "imperium together."
                        ),
                        "next": "b2_a09_e13",
                    },
                    {
                        "text": (
                            "Irulan lifts her eyes between brother and sister, instantly catching the hidden dread "
                            "inside your warning—the Sisterhood's ancient terror of Abomination now stares openly "
                            "out from behind St. Alia's silver collar."
                        ),
                        "next": "b2_a09_e14",
                    },
                ],
            },
            {
                "text": "Place Irulan under Alia's guarded house-custody inside Tabr so Temple eyes watch her every pen-stroke.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia nods with crisp, regal satisfaction and summons two hooded acolytes to seal the "
                            "princess's writing chest. Irulan accepts the bronze wrist-cord without protest, knowing "
                            "that imprisonment inside Tabr still leaves her breathing."
                        ),
                        "next": "b2_a09_e13",
                    },
                    {
                        "text": (
                            "Irulan trembles beneath Alia's cool touch, whispering that Qizarate guards answer to "
                            "fanatics who hate Corrino blood more than heresy. Alia smiles thinly, savoring the "
                            "princess's sudden dependence on her mercy."
                        ),
                        "next": "b2_a09_e14",
                    },
                    {
                        "text": (
                            "Once Alia leads the prisoner into the side vault, your eyeless sense registers how "
                            "swiftly the two women begin trading quiet glances—both trapped by Atreides destiny, "
                            "both calculating how to survive your coming fall."
                        ),
                        "next": "b2_a09_e12",
                    },
                ],
            },
            {
                "text": "Ask Alia softly what her own spice-trance shows when she looks toward Chani's imminent hour of birth.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "All prosecutorial fire drains from Alia's posture; she grips your sleeve and whispers "
                            "that the future beyond midnight looks smeared like wet charcoal, hiding a sharp double "
                            "echo neither of you can name."
                        ),
                        "next": "b2_a09_e14",
                    },
                    {
                        "text": (
                            "Alia snaps that you are deflecting justice to spare a pretty traitor, insisting her "
                            "temple visions remain crystal clear—even while her racing pulse betrays the blind fog "
                            "choking her inner corridor."
                        ),
                        "next": "b2_a09_e12",
                    },
                    {
                        "text": (
                            "Irulan notices Alia's knuckles blanch around your wrist and realizes a terrifying secret: "
                            "the twin oracles of House Atreides no longer agree on what waits behind the birth-chamber's "
                            "moisture curtains."
                        ),
                        "next": "b2_a09_e13",
                    },
                ],
            },
            {
                "text": "[VOICE] Strike the exact harmonic that quiets the ancestral clamor behind Alia's ribs while sparing Irulan's dignity.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Your resonant chord cuts cleanly past the greedy dead whispering in Alia's blood; her "
                            "shoulders drop in breathless relief, and she kneels beside Irulan to offer dry bread "
                            "instead of Qizarate steel."
                        ),
                        "next": "b2_a09_e12",
                    },
                    {
                        "text": (
                            "A coarse, guttural laugh briefly warps Alia's throat before she clamps her teeth shut, "
                            "furious that you dared reach into her crowded sanctuary. Irulan recoils against the wall, "
                            "crossing herself in an old Corrino ward."
                        ),
                        "next": "b2_a09_e14",
                    },
                    {
                        "text": (
                            "The Voice quiets Alia's surface storm, yet leaves a cold chill along your spine: the "
                            "buried voice that resisted your harmonic carried the unmistakable, gloating cadence of "
                            "your grandfather Vladimir Harkonnen."
                        ),
                        "next": "b2_a09_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e05",
        "title": "The Oath of the Barren Empress",
        "prose": (
            "\"To swear fealty after treason is to build a house on salt—unless the builder pours her own blood into "
            "the mortar.\" — Irulan, Meditations in Exile. Beneath Tabr's quiet water-catchment arch, Irulan removes "
            "her golden Corrino diadem and sets it beside the dry sand-urn used for Fremen vows. Her voice no longer "
            "trembles as she swears before you and Alia to sever every Bene Gesserit cord and defend Chani's unborn "
            "heir with her own barren life, asking nothing but a single chance at honor."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_irulan",
        "ally": "char_alia",
        "options": [
            {
                "text": "Accept Irulan's penitent oath and charge her solemnly with protecting your bloodline if darkness claims you.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan presses both palms into the dry sand-urn, letting grit cling to her manicured "
                            "fingers, and vows before Shai-Hulud and House Corrino that no Sisterhood emissary will "
                            "ever harvest your child's flesh."
                        ),
                        "next": "b2_a09_e13",
                    },
                    {
                        "text": (
                            "Alia interrupts sharply, mocking the thought of a Bene Gesserit conspirator rocking an "
                            "Atreides cradle. Irulan absorbs the lash without blinking, her newfound steel quieter and "
                            "far sturdier than her old court pride."
                        ),
                        "next": "b2_a09_e14",
                    },
                    {
                        "text": (
                            "As your blind thumb seals the vow on Irulan's wrist, a brief flash of sunlit dust "
                            "skims your inner sight—not one child clinging to the princess's skirts in years to come, "
                            "but two small shadows."
                        ),
                        "next": "b2_a09_e15",
                    },
                ],
            },
            {
                "text": "Refuse her oath and tell her cleanly that an honest enemy costs less water than a penitent courtier.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan leaves her golden diadem sitting on the cold stone anyway and backs into the "
                            "shadowed corridor, promising quietly that she will serve your unborn blood whether you "
                            "grant her absolution or despise her forever."
                        ),
                        "next": "b2_a09_e14",
                    },
                    {
                        "text": (
                            "Alia nods in grim approval at your desert severity, yet her eyes linger uneasily on the "
                            "abandoned Corrino crown—knowing a desperate princess cast adrift could still trade secrets "
                            "to the Guild for survival."
                        ),
                        "next": "b2_a09_e15",
                    },
                    {
                        "text": (
                            "In rejecting her oath, you unexpectedly liberate her: freed from both Wallach IX's "
                            "chain and your imperial pardon, Irulan walks away with the dangerous clarity of someone "
                            "who has nothing left to barter."
                        ),
                        "next": "b2_a09_e13",
                    },
                ],
            },
            {
                "text": "Bind Irulan's oath to a concrete duty: burn Mohiam's breeding ledger and record Chani's unvarnished truth.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A spark of fierce purpose lights Irulan's swollen eyes; she drops the Sisterhood's "
                            "lineage scroll straight into Tabr's brazier and swears her remaining chronicles will "
                            "strip the gilded lies off Muad'Dib's myth."
                        ),
                        "next": "b2_a09_e15",
                    },
                    {
                        "text": (
                            "Alia protests that letting a Corrino rewrite imperial scripture invites schism across "
                            "twelve thousand worlds, warning that the Qizarate will burn her manuscripts before the "
                            "ink cools."
                        ),
                        "next": "b2_a09_e13",
                    },
                    {
                        "text": (
                            "Watching the breeding chart curl into fragrant ash, you sense Irulan holding back one "
                            "unspoken truth: historians never truly abolish myths—they merely decide which sorrow "
                            "future centuries will worship."
                        ),
                        "next": "b2_a09_e14",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Probe ten years forward along Irulan's lifeline to verify whether her oath endures past your desert walk.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Through swirling dune-mist you glimpse Irulan gray-streaked and unyielding beside "
                            "Stilgar in dark caves, shielding royal orphans against Corrino assassins; you lift her "
                            "chin and seal her penance with fierce gratitude."
                        ),
                        "next": "b2_a09_e13",
                    },
                    {
                        "text": (
                            "The future shimmers and tears apart in your sockets like heat-mirage over salt flats—for "
                            "the first time, your sight refuses to verify a human promise, leaving you trembling on "
                            "mere mortal faith."
                        ),
                        "next": "b2_a09_e15",
                    },
                    {
                        "text": (
                            "The vision confirms Irulan's fierce devotion, yet reveals something deeply unsettling: "
                            "she stands not beside Alia's Temple, but in secret flight from your own sister's "
                            "growing darkness across Tabr's dunes."
                        ),
                        "next": "b2_a09_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e06",
        "title": "Water-Debt of the Imperial Historian",
        "prose": (
            "Deep beneath Sietch Tabr's living rock, condensation beads along black basalt ribs above the communal "
            "cisterns where Stilgar audits water-rings by lantern glow. Dressed now in a patched Fremen aba without "
            "silk or jewel, Irulan lays her heavy imperial signet beside the brass scales, asking Tabr's elder women "
            "to weigh her water-debt for years of court deceit. Stilgar's bearded jaw works slowly as he looks from "
            "the kneeling princess to your empty, scarred eye-sockets."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_irulan",
        "ally": "char_stilgar",
        "options": [
            {
                "text": "Affirm Stilgar's desert scales and let Tabr's water-elders measure Irulan's penance in clean stillsuit labor.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar strikes the brass balance twice and assigns Irulan to mend filter-cloths for "
                            "the birth-wing; elder women nod in dry respect as the daughter of Padishah Emperors "
                            "takes up bone needle and twine."
                        ),
                        "next": "b2_a09_e14",
                    },
                    {
                        "text": (
                            "Two younger Fedaykin murmur angrily from the cistern gallery that a royal poisoner buys "
                            "cheap mercy with theatrical humility, forcing Stilgar to silence them with a hand on "
                            "his crysknife hilt."
                        ),
                        "next": "b2_a09_e15",
                    },
                    {
                        "text": (
                            "While Irulan scrubs mineral scale from the catchment trays, Stilgar leans close to your "
                            "ear and confesses his deeper fear: the sietch is so busy watching the princess that "
                            "strangers slip unnoticed through the upper vents."
                        ),
                        "next": "b2_a09_e16",
                    },
                ],
            },
            {
                "text": "Return Irulan's royal signet and declare her water-debt settled by the Emperor's sovereign prerogative.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan slips the cold gold back onto her knuckle with quiet composure, swearing she "
                            "will use every shred of Corrino authority remaining to bar Landsraad vultures from "
                            "Sietch Tabr's threshold."
                        ),
                        "next": "b2_a09_e15",
                    },
                    {
                        "text": (
                            "Stilgar's shoulders stiffen by a fraction of a finger—he obeys Muad'Dib's decree "
                            "instantly, yet the old Naib's dry sigh tells you imperial prerogative just shaved "
                            "another flake off Fremen brotherhood."
                        ),
                        "next": "b2_a09_e16",
                    },
                    {
                        "text": (
                            "An elderly cistern-keeper mutters an old desert proverb as you turn away: water "
                            "forgiven by kings turns bitter in the flask, and those who bypass the scales always "
                            "pay twice before dawn."
                        ),
                        "next": "b2_a09_e14",
                    },
                ],
            },
            {
                "text": "Use the cistern assembly to question Stilgar quietly about odd faces spotted near Tabr's outer moisture-traps.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Stilgar frowns and recalls a quiet water-bearer from southern Red Chasm whose desert "
                            "walk lacked the heel-callus of sand-travel; Irulan stiffens sharply, recognizing Scytale's "
                            "signature camouflage at once."
                        ),
                        "next": "b2_a09_e16",
                    },
                    {
                        "text": (
                            "Stilgar dismisses your unease as sietch gossip magnified by confinement, reminding you "
                            "that every Fedaykin guard along the upper shelf knows his kin by smell, walk, and "
                            "blade-scar."
                        ),
                        "next": "b2_a09_e14",
                    },
                    {
                        "text": (
                            "Irulan slips a damp scrap of filter-paper into your palm as the gallery empties—upon it "
                            "she has embossed three Tleilaxu warning strokes, proving the Face Dancer already left "
                            "her a covert summons."
                        ),
                        "next": "b2_a09_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e07",
        "title": "Chani's Spice-Fevered Vigil",
        "prose": (
            "\"We do not die from the desert's thirst; we die when love tries to bargain with time.\" — From the "
            "Sayings of Muad'Dib. Inside the quiet birth-wing, warm spice-broth steams in clay cups while Chani "
            "rests her back against cool basalt. The fierce triple-melange diet that broke Irulan's contraceptive "
            "blocks now races through her blood like desert fire, hollowing her cheeks even as her belly swells tight "
            "and heavy. She pulls your hand onto the taut skin, whispering fiercely that this child will outlive every throne."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ecology_Spice",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Hold Chani close in the quiet dark and let her speak of old nights beneath open stars before the Jihad.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani laughs softly into your collar, recalling the small rock-ledge above Cave of "
                            "Ridges where Usul learned to bind a catchpocket; for ten precious minutes, neither "
                            "Emperor nor prophet exists inside the room."
                        ),
                        "next": "b2_a09_e15",
                    },
                    {
                        "text": (
                            "A fierce contraction knots beneath your palm, cutting her memory short; Alia rushes in "
                            "with cold water-cloths, her wide spice-eyes accusing you silently for lingering in "
                            "nostalgia while danger gathers outside."
                        ),
                        "next": "b2_a09_e16",
                    },
                    {
                        "text": (
                            "As Chani drifts toward fevered sleep, your fingers feel a strange syncopation beneath "
                            "her skin—an answering drumbeat tucked behind the first fetal kick, blurred as though "
                            "seen through blowing white sand."
                        ),
                        "next": "b2_a09_e09",
                    },
                ],
            },
            {
                "text": "Urge Chani to taper the raw melange broth so her exhausted heart can weather the coming birth.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani sets the steaming cup halfway down with reluctant tenderness, agreeing to dilute "
                            "the evening draught with clean cistern water so her pulse steadies before the midwives "
                            "seal the outer hall."
                        ),
                        "next": "b2_a09_e16",
                    },
                    {
                        "text": (
                            "Chani snatches the clay bowl back and drinks deeply, reminding you fiercely that "
                            "Sietch Tabr's midwives set this dosage to save the child from Irulan's lingering toxins "
                            "regardless of imperial physicians."
                        ),
                        "next": "b2_a09_e09",
                    },
                    {
                        "text": (
                            "Alia whispers from the doorway that cutting the spice now would starve a waking "
                            "pre-born consciousness already sipping melange inside the womb—her voice shaking with "
                            "an eerie, unmistakable recognition."
                        ),
                        "next": "b2_a09_e15",
                    },
                ],
            },
            {
                "text": "Ask Chani plainly whether she feels any hidden menace walking Tabr's corridors behind the pilgrim rumors.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani's desert instinct flares immediately; she describes a quiet stranger who smelled "
                            "of sweet off-world oil rather than recycled sweat lingering near the laundry curtains "
                            "before dusk."
                        ),
                        "next": "b2_a09_e09",
                    },
                    {
                        "text": (
                            "Chani sighs against your shoulder, weary of conspirators and visions alike, telling "
                            "you that the only enemy she cares to fight tonight is the scorching fever draining "
                            "her hips."
                        ),
                        "next": "b2_a09_e15",
                    },
                    {
                        "text": (
                            "Before Chani can answer, Alia drops her bronze cup with a sharp clang—she swears "
                            "someone inside the sietch just echoed her own heartbeat through the rock wall and "
                            "vanished into silence."
                        ),
                        "next": "b2_a09_e16",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Read the water-rhythm in Chani's breathing and cool her temples with ancient desert prana pacing.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Matching her shallow inhalations to the dry, sparing cadence learned in deep erg "
                            "stilltents, you draw the fever spike downward until sweat cools cleanly along her "
                            "brow and her racing heart softens."
                        ),
                        "next": "b2_a09_e15",
                    },
                    {
                        "text": (
                            "Her lungs fight your slow desert meter, bucking against a spice-surge far hotter than "
                            "ordinary heatstroke; Alia hurries forward with crushed bitter-leaf when your hand "
                            "cannot tame the metabolic flood."
                        ),
                        "next": "b2_a09_e09",
                    },
                    {
                        "text": (
                            "Steady under your palms, Chani's pulse slows enough for your acute ear to hear what "
                            "locked prescience kept hiding: two distinct, vigorous unborn rhythms pulsing out of "
                            "phase beneath one womb."
                        ),
                        "next": "b2_a09_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e08",
        "title": "The Unwritten Chapter of the Jihad",
        "prose": (
            "Late night settles over Sietch Tabr's archive cell, where a single amber glowglobe hovers over Irulan's "
            "ridulian crystal desk. Beside the doorway stands Duncan Idaho's ghola, Hayt, silver Tleilaxu eyes "
            "catching the warm light while he guards the passage in quiet Zensunni stillness. You have summoned "
            "Irulan to record a secret addendum to her official histories—a stark admission of the blind prescient "
            "trap that turned a boy from Caladan into a sixty-one-billion-corpse messiah."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Dictate the unvarnished horror of the prescient cage so future generations fear messiahs more than tyrants.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan's stylus glides across the ridulian leaf without court ornament, capturing every "
                            "bitter clause; Hayt nods once from the archway, recognizing a confession sharp enough "
                            "to crack the Qizarate's bronze myth."
                        ),
                        "next": "b2_a09_e16",
                    },
                    {
                        "text": (
                            "Irulan stops mid-line, tears stinging her lashes as she warns that publishing such "
                            "heresy will get her strangled by Alia's priests and shatter the fragile peace holding "
                            "the Imperium's rim provinces."
                        ),
                        "next": "b2_a09_e09",
                    },
                    {
                        "text": (
                            "Hayt tilts his metallic gaze toward the stylus and observes dryly that even a prophet's "
                            "confession of helplessness becomes sacred scripture once his enemies turn his warning "
                            "into a martyr's gospel."
                        ),
                        "next": "b2_a09_e10",
                    },
                ],
            },
            {
                "text": "Seal the crystal unwritten and tell Irulan to guard only living flesh, not marble reputations.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan folds her velvet sleeve over the blank sheet and rises with quiet dignity, "
                            "promising to trade ink for watchfulness until Chani's bloodline stands safely past the "
                            "conspirators' reach."
                        ),
                        "next": "b2_a09_e09",
                    },
                    {
                        "text": (
                            "Hayt steps forward with Mentat insistence, arguing that silence cedes the entire "
                            "chronicle to Korba's surviving panegyrists and leaves your heirs carrying a lie you "
                            "refused to dismantle."
                        ),
                        "next": "b2_a09_e10",
                    },
                    {
                        "text": (
                            "As you leave the study, Irulan lifts her stylus in secret after all—writing three "
                            "clipped sentences about how a blind man's tenderness frightened her more deeply than "
                            "all his Fedaykin legions."
                        ),
                        "next": "b2_a09_e16",
                    },
                ],
            },
            {
                "text": "Test Irulan by weaving a deliberate falsehood about your CHOAM reserve keys into the dictated passage.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan catches the planted vault number instantly, sets down her pen, and meets your "
                            "empty eye-sockets steadily—asking you softly whether you will ever believe a traitor "
                            "can truly repent."
                        ),
                        "next": "b2_a09_e10",
                    },
                    {
                        "text": (
                            "Irulan transcribes the false ledger line with stiff obedience, hurt flashing across "
                            "her posture; Hayt's silver eyes narrow at your needless cruelty toward an ally already "
                            "broken to your heel."
                        ),
                        "next": "b2_a09_e16",
                    },
                    {
                        "text": (
                            "Hayt's Mentat brow furrows as he catches a faint draft under the archive seal: someone "
                            "listening outside the rock vent just memorized your false CHOAM figure and stepped "
                            "silently into the dark."
                        ),
                        "next": "b2_a09_e09",
                    },
                ],
            },
            {
                "text": "[MENTAT] Read the rhythm of Irulan's quill strokes alongside Hayt's posture to verify neither hides a hidden trigger.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Every micro-pause in Irulan's breathing rings clear of Sisterhood deceit, while Hayt's "
                            "rigid shoulders betray a deep, unconscious tension coiled around the sound of hummed "
                            "Tleilaxu syllables—giving you precious warning."
                        ),
                        "next": "b2_a09_e16",
                    },
                    {
                        "text": (
                            "Hayt detects your analytical audit immediately and answers with crisp Zensunni irony, "
                            "reminding you that a Mentat who measures his last loyal friend like a poisoned chalice "
                            "walks toward blindness twice."
                        ),
                        "next": "b2_a09_e10",
                    },
                    {
                        "text": (
                            "Your calculus clears Irulan completely, yet flags an anomaly neither companion noticed: "
                            "the dust mote drift by the ventilation louver shifted two minutes ago, proving a third "
                            "body now shares the corridor."
                        ),
                        "next": "b2_a09_e09",
                    },
                ],
            },
        ],
    },
    # ------------------------------------------------------------------
    # TIER 2 (e09..e16): Scytale's Whispered Ultimatum & Axolotl Tank
    # ------------------------------------------------------------------
    {
        "id": "b2_a09_e09",
        "title": "The Face Dancer Wearing a Midwife's Shadow",
        "prose": (
            "\"Give us one cell scraped from grief, and the Bene Tleilax will sell a king his own heart back at "
            "interest.\" — Tleilaxu Catechism of the Flesh. Along the narrow rock passage outside the birth-wing, a "
            "stooped Sietch Tabr water-attendant bows low beneath a heavy literjon harness. To ordinary eyes she is "
            "harmless desert kin—yet your eyeless prescience cannot hold her face steady, and beneath the spice-scent "
            "of her robe you hear cartilage pop softly as Scytale steps inside your perimeter."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Address Scytale by his true Tleilaxu name and block the narrow gallery before he can melt back into the crowd.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The stooped shoulders straighten fluidly as weathered Fremen cheeks smooth into Scytale's "
                            "bland, round mask; he bows with silky amusement, applauding the blind Emperor's nose "
                            "and requesting five quiet minutes."
                        ),
                        "next": "b2_a09_e17",
                    },
                    {
                        "text": (
                            "Scytale's robe ripples as he shifts half a step backward toward a sealed ventilation "
                            "drop, murmuring that shouting for Fedaykin now will force him to scatter a nerve-capsule "
                            "into the birth-wing's air duct."
                        ),
                        "next": "b2_a09_e18",
                    },
                    {
                        "text": (
                            "Even as you trap the Face Dancer between sandstone walls, Irulan freezes at the far "
                            "bend—recognizing that Scytale chose this exact unguarded corridor because someone on "
                            "Tabr's guard roster rotated early."
                        ),
                        "next": "b2_a09_e19",
                    },
                ],
            },
            {
                "text": "Feign ignorance and follow the disguised Face Dancer into the empty storeroom to learn his hidden errand.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Inside the spice-sack alcove, Scytale turns with open delight, laying down his stolen "
                            "literjon to reveal a slim silver biopsy case—ready to lay the Bene Tleilax's supreme "
                            "temptation before your blind gaze."
                        ),
                        "next": "b2_a09_e18",
                    },
                    {
                        "text": (
                            "Scytale laughs softly in the midwife's borrowed voice, chiding you for playing hunter "
                            "without eyes while he already mapped every sentry shift and blind crevice between here "
                            "and Chani's bed."
                        ),
                        "next": "b2_a09_e19",
                    },
                    {
                        "text": (
                            "Stepping into the shadowed storeroom sends an unexpected vertigo through your skull: "
                            "Scytale's movements slip half a beat ahead of your locked memory, distorted by a "
                            "fresh prescient ripple radiating from the birth-chamber."
                        ),
                        "next": "b2_a09_e17",
                    },
                ],
            },
            {
                "text": "Signal Irulan silently with a Corrino hand-sign to bar the birth-wing curtain while you hold Scytale's attention.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan catches the archaic court gesture immediately and glides across the inner "
                            "threshold, bolting the cedar bar behind her; Scytale's borrowed smile tightens as he "
                            "realizes the princess has truly defected."
                        ),
                        "next": "b2_a09_e19",
                    },
                    {
                        "text": (
                            "Scytale intercepts your hand-flick in a blink and mimics Irulan's own voice to call out "
                            "a soothing dismissal, momentarily confusing the princess until she spots the inhuman "
                            "stillness of his eyelids."
                        ),
                        "next": "b2_a09_e17",
                    },
                    {
                        "text": (
                            "Scytale murmurs with poisonous courtesy that he never came to harm Chani tonight—nature "
                            "and spice already attend to her death; he came solely to sell you what waits afterward."
                        ),
                        "next": "b2_a09_e18",
                    },
                ],
            },
            {
                "text": "[MENTAT] Deduce how Scytale breached Tabr's moisture rings by sampling the dust and sweat-salts clinging to his boots.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Gypsum dust from the old smuggler cisterns plus fresh Tleilaxu preservative oil: you "
                            "name his entry shaft aloud, stripping away his aura of omnipotence and forcing him onto "
                            "the defensive before he speaks a word."
                        ),
                        "next": "b2_a09_e17",
                    },
                    {
                        "text": (
                            "Scytale inclines his shifting face politely, acknowledging your deduction while noting "
                            "that knowing which chimney let the viper inside does nothing to keep its fangs away "
                            "from an unguarded cradle."
                        ),
                        "next": "b2_a09_e19",
                    },
                    {
                        "text": (
                            "Your rapid computation uncovers a sharper dread: the chalk smears on Scytale's hem "
                            "match the sealed chamber where captured Bijaz sings—meaning the dwarf already handed "
                            "the Face Dancer Hayt's final trigger."
                        ),
                        "next": "b2_a09_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e10",
        "title": "Whisper of the Axolotl Tank",
        "prose": (
            "Inside the cool ventilation alcove off Tabr's lower corridor, Scytale drops all borrowed disguises, his "
            "flesh settling into the round, softly smiling face of a Tleilaxu Master's servant. His whisper carries "
            "past the hum of windtraps like oil sliding over obsidian: Chani will die in the birth-chamber before "
            "first light—your own vision knows it. Yet surrender your CHOAM directorships, abdicate the Lion Throne, "
            "and accept Guild exile to Tupile, and an axolotl tank will return Chani warm and laughing to your arms."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Prescience",
        "npc": "char_guild_tleilax",
        "ally": "char_chani",
        "options": [
            {
                "text": "Reject the axolotl tank with quiet horror, refusing to turn Chani's living soul into Tleilaxu chattel.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your dry desert certainty rings cleanly against the basalt vault; Scytale's round "
                            "features tighten with genuine bafflement at a mortal who can gaze upon resurrection "
                            "and still spit on its price."
                        ),
                        "next": "b2_a09_e18",
                    },
                    {
                        "text": (
                            "Scytale whispers even softer, painting the exact curl of Chani's laugh beside a cool "
                            "Tupile orchard until grief claws at your throat and forces your knuckles hard against "
                            "the cavern stone."
                        ),
                        "next": "b2_a09_e19",
                    },
                    {
                        "text": (
                            "Even as your lips refuse him, a treacherous ember flares inside your chest—and Scytale "
                            "hears the fractional hitch in your breath, smiling because he knows the seed has taken "
                            "root."
                        ),
                        "next": "b2_a09_e20",
                    },
                ],
            },
            {
                "text": "Ask Scytale softly whether a tank-grown Chani would truly remember the scent of Sietch Tabr's night wind.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Scytale's voice turns almost tender as he cites Duncan Idaho's awakening inside Hayt: "
                            "cell-memory unlocks under the right emotional crucible, restoring every shared joke, "
                            "scar, and desert dawn without loss."
                        ),
                        "next": "b2_a09_e19",
                    },
                    {
                        "text": (
                            "Behind the inner curtain, Chani's faint voice calls your desert name in pain, slicing "
                            "through Scytale's velvet salesmanship like a hot blade and exposing the grotesque "
                            "vacancy beneath his promise."
                        ),
                        "next": "b2_a09_e20",
                    },
                    {
                        "text": (
                            "Scytale's pulse slows with quiet triumph—by asking how the miracle works rather than "
                            "striking him dead, you have already crossed halfway across the Tleilaxu bridge from "
                            "sovereign to buyer."
                        ),
                        "next": "b2_a09_e18",
                    },
                ],
            },
            {
                "text": "Counter-offer fiercely: demand the secret of the axolotl tanks themselves in exchange for letting Scytale leave Tabr alive.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Scytale laughs with sudden, metallic sharpness, replying that the Master's sacred "
                            "tanks are never traded at knifepoint—only rented to desperate men willing to sign away "
                            "their stars."
                        ),
                        "next": "b2_a09_e20",
                    },
                    {
                        "text": (
                            "The Face Dancer's cheek ripples momentarily into a mocking twin of your own scarred "
                            "brow, warning that threatening him inside this blind alcove buys you a dead concubine "
                            "and an orphaned throne."
                        ),
                        "next": "b2_a09_e18",
                    },
                    {
                        "text": (
                            "Your demand shakes one unguarded shiver from Scytale's ribs: beneath his smooth "
                            "bargaining posture, the Bene Tleilax dread what a Kwisatz Haderach might uncover if "
                            "he ever peered inside an axolotl tank."
                        ),
                        "next": "b2_a09_e19",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Follow the Tupile exile branch across twenty bitter years to inspect the hidden leash inside Scytale's gift.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Down that weeping corridor you behold yourself enslaved to every Tleilaxu whim while "
                            "a resurrected Chani wears unseen kill-wires beneath her smile; you recoil from the "
                            "bargain with iron clarity restored."
                        ),
                        "next": "b2_a09_e18",
                    },
                    {
                        "text": (
                            "The Tupile mirage flashes so brightly with Chani's warm sunlit skin that your own "
                            "discipline wobbles, forcing you to bite the inside of your cheek until blood breaks "
                            "the spell."
                        ),
                        "next": "b2_a09_e20",
                    },
                    {
                        "text": (
                            "Stranger still, when your inner eye snaps back from Tupile to this dark cavern, the "
                            "present refuses to lock neatly—the shadow beside Scytale's boot blurs with an unseen "
                            "presence the vision never charted."
                        ),
                        "next": "b2_a09_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e11",
        "title": "The Price of a Resurrected Beloved",
        "prose": (
            "From inside his loose desert mantle, Scytale draws a palm-sized plaz cylinder chilled to frost, its "
            "stoppered ampoules shimmering with silver nutrient gel. He explains in silky, unhurried phrases that "
            "tissue harvested within minutes of death preserves every synaptic contour—the same Tleilaxu mastery "
            "that rebuilt Duncan Idaho into Hayt. Only one condition binds the offer: Paul Muad'Dib must sign "
            "the Imperial CHOAM proxy over to the Bene Tleilax and Guild before the birth-chamber doors unseal."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Strike the chilled plaz cylinder from Scytale's fingers and shatter the harvest ampoules against the basalt floor.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Glass bursts into frost-mist across the dark rock; Scytale does not even flinch, "
                            "merely sighing with practiced pity as though a weeping child just broke the only "
                            "medicine left on Arrakis."
                        ),
                        "next": "b2_a09_e19",
                    },
                    {
                        "text": (
                            "Scytale's wrist snaps aside with uncanny, boneless speed, saving the plaz cylinder "
                            "inches from your palm while reminding you gently that he carries three backup vials "
                            "inside his belt."
                        ),
                        "next": "b2_a09_e20",
                    },
                    {
                        "text": (
                            "The spilled nutrient gel evaporates with the exact bitter-almond odor clinging to Hayt's "
                            "metal eyes—exposing how deeply Tleilaxu bio-alchemy already coils around everyone inside "
                            "your household."
                        ),
                        "next": "b2_a09_e21",
                    },
                ],
            },
            {
                "text": "Press Scytale on Hayt's true conditioning—demanding to know what hidden dagger rides inside every Tleilaxu ghola.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Scytale smiles thinly and concedes that Hayt was built as a philosophical wedge to "
                            "shatter your soul—yet insists a ghola bought in open treaty carries no assassin's "
                            "chord, only gratitude."
                        ),
                        "next": "b2_a09_e20",
                    },
                    {
                        "text": (
                            "Scytale sidesteps the question with bland reverence, replying that Duncan Idaho's "
                            "ghola still walks freely beside your throne only because you lacked the nerve to "
                            "destroy a beloved ghost."
                        ),
                        "next": "b2_a09_e21",
                    },
                    {
                        "text": (
                            "A faint twitch along Scytale's jaw gives away his real gamble: he never expected Hayt "
                            "to awaken purely out of loyalty—the Tleilaxu counted on forced murder to snap "
                            "Duncan's buried memory open."
                        ),
                        "next": "b2_a09_e19",
                    },
                ],
            },
            {
                "text": "Stall the Face Dancer by demanding the exact CHOAM covenant parchment while your ear measures nearby footsteps.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Scytale produces a micro-folded Guild waiver stamped with Edric's amber wax, buying you "
                            "precious heartbeats while Hayt's unmistakable, measured stride approaches quietly "
                            "along the intersecting tunnel."
                        ),
                        "next": "b2_a09_e21",
                    },
                    {
                        "text": (
                            "Scytale tucks the parchment back inside his sash, mocking your clumsy delay and "
                            "warning that Chani's blood-clock ticks faster than any Mentat stall tactic you can "
                            "improvise."
                        ),
                        "next": "b2_a09_e19",
                    },
                    {
                        "text": (
                            "In unfolding the Guild treaty, Scytale inadvertently reveals a clause reserving sole "
                            "guardianship of 'the surviving daughter'—proving the conspirators' entire blueprint "
                            "expects only a single Atreides infant."
                        ),
                        "next": "b2_a09_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e12",
        "title": "Tupile's Hidden Sanctuary Map",
        "prose": (
            "Scytale unfolds a slim luminescent foil onto the stone sill: a Guild-encrypted star-chart pointing toward "
            "Tupile, the fabled sanctuary world where defeated Great Houses vanish beyond Landsraad vengeance. "
            "Navigator Edric has already vouched safe transit, Scytale murmurs, while Princess Irulan watches "
            "tensely from the shadow of the hanging carpet. Surrender the melange monopoly to Guild and Tleilaxu "
            "stewards, and Paul Atreides can cast off the bloody crown, vanish off the universe's ledgers, and grow "
            "old beside a reborn Chani."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Expose Tupile as a gilded cage and swear Arrakis will never become a Guild spice-farm again.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your quiet fury resonates through the stone gallery; Irulan steps into the lamplight "
                            "beside you, declaring that her father Shaddam learned too late what Guild mercy costs "
                            "a surrendered House."
                        ),
                        "next": "b2_a09_e20",
                    },
                    {
                        "text": (
                            "Scytale sighs softly as he rolls the luminescent foil away, reminding you that the "
                            "Qizarate already turns Arrakis into a marble mausoleum without any help from Guild "
                            "Navigators."
                        ),
                        "next": "b2_a09_e21",
                    },
                    {
                        "text": (
                            "Even as you denounce the sanctuary world, a stark whisper enters your mind: Tupile "
                            "was never meant to shelter you comfortably—only to keep the Atreides genes locked "
                            "under Tleilaxu locks forever."
                        ),
                        "next": "b2_a09_e22",
                    },
                ],
            },
            {
                "text": "Let Irulan inspect the Guild transit seal so she can see how cheaply her former allies sold Corrino honor.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan reads the fine margin-codicil aloud in icy contempt: Edric and Scytale allotted "
                            "her house a powerless ceremonial regency while Tleilaxu stewards loot CHOAM. Her last "
                            "doubt burns to ash."
                        ),
                        "next": "b2_a09_e21",
                    },
                    {
                        "text": (
                            "Scytale smoothly turns his bland smile toward Irulan, reminding her that a powerless "
                            "Empress still keeps her head—whereas a penitent traitor inside Sietch Tabr survives "
                            "only at Alia's whim."
                        ),
                        "next": "b2_a09_e22",
                    },
                    {
                        "text": (
                            "Irulan folds the foil sharply and slips a hidden fingernail-mark across Edric's orbital "
                            "coordinates, silently memorizing a Guild sanctuary beacon no human outside the Spacing "
                            "Guild was ever meant to read."
                        ),
                        "next": "b2_a09_e20",
                    },
                ],
            },
            {
                "text": "Pretend to weigh the Tupile abdication terms closely so Scytale reveals who commands his Arrakeen cell.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Eager to close the bargain before Chani's labor peaks, Scytale lets slip that his "
                            "backup transport waits beyond the Shield Wall ridge under a smuggler transponder "
                            "signed by Guild factors."
                        ),
                        "next": "b2_a09_e22",
                    },
                    {
                        "text": (
                            "Scytale chuckles without warmth, noting that a blind Emperor who truly meant to flee "
                            "to Tupile would have asked first about the infant's transit couch, not the names of "
                            "dockhands."
                        ),
                        "next": "b2_a09_e20",
                    },
                    {
                        "text": (
                            "Irulan stares at your motionless silhouette in rising alarm, unable to tell whether "
                            "your calm questioning is cold Mentat theater or the first crack of a broken husband "
                            "actually tempted to yield."
                        ),
                        "next": "b2_a09_e21",
                    },
                ],
            },
            {
                "text": "[VOICE] Drop a sharp command into Scytale's chest to make the Face Dancer drop the foil and freeze.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Your pitch bites deep into his reshaped nervous system; Scytale's fingers spasm open, "
                            "the Tupile foil clatters to stone, and Irulan snatches the Guild seal cleanly before "
                            "his control recovers."
                        ),
                        "next": "b2_a09_e20",
                    },
                    {
                        "text": (
                            "Face Dancer physiology shifts its own ear-bones and diaphragm in half a heartbeat, "
                            "bleeding away your vocal resonance; Scytale bows mockingly, saying the Bene Tleilax "
                            "studied Bene Gesserit tricks long ago."
                        ),
                        "next": "b2_a09_e22",
                    },
                    {
                        "text": (
                            "Though Scytale shrugs off the compulsion, the momentary shock scrambles his mask into "
                            "the face of dead Lichna—revealing with chilling clarity how many murdered Fremen "
                            "ghosts he wears inside his skin."
                        ),
                        "next": "b2_a09_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e13",
        "title": "Chani's Fury Against the Flesh-Merchants",
        "prose": (
            "The moment you step back inside Chani's lamp-lit alcove, her nostrils flare against the faint, sweet "
            "ammonia lingering on your desert cloak. Half-reclining on spice-woven bolsters while labor tremors "
            "tighten her jaw, she grasps your wrist with startling ferocity and smells Tleilaxu preservative oil "
            "before you can speak a syllable. Her blue-on-blue stare locks onto your charred, sightless sockets as "
            "she guesses Scytale's obscene bargain and commands you to swear never to buy a soulless puppet wearing her face."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_chani",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Swear upon Sietch Tabr's water that you will never deliver one cell of Chani's body to an axolotl tank.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Fierce desert peace settles across Chani's damp forehead; she kisses your scarred "
                            "knuckles and whispers that her water belongs solely to Tabr's stills and her spirit "
                            "solely to the dunes where Usul found her."
                        ),
                        "next": "b2_a09_e21",
                    },
                    {
                        "text": (
                            "Chani searches your blind brow for long, agonizing seconds, testing every twitch of "
                            "your cheekbone before murmuring that love makes even desert kings into liars when the "
                            "grave opens beneath their feet."
                        ),
                        "next": "b2_a09_e22",
                    },
                    {
                        "text": (
                            "Outside the double hangings, a faint scrape of cloth against stone ceases abruptly—Scytale "
                            "heard your solemn oath and quietly recalibrates from seduction toward the cold steel "
                            "hidden inside his sleeve."
                        ),
                        "next": "b2_a09_e23",
                    },
                ],
            },
            {
                "text": "Confess quietly how desperately your mortal heart wants to cheat the death your visions etched in stone.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani draws your blind face down against her damp temple, weeping openly for the boy "
                            "from Caladan crushed inside an Emperor's shell, yet begging you to let her die whole "
                            "rather than wake as Tleilaxu clay."
                        ),
                        "next": "b2_a09_e22",
                    },
                    {
                        "text": (
                            "Chani shoves weakly against your chest in proud Fremen anger, crying that she did not "
                            "endure twelve years of court poison and spice-fire only to watch Muad'Dib kneel before "
                            "off-world flesh-peddlers."
                        ),
                        "next": "b2_a09_e23",
                    },
                    {
                        "text": (
                            "Even as your grief breaks open against her shoulder, a startled whisper stops Chani's "
                            "breath: beneath your resting ear, the womb's rapid flutter splits unmistakably into "
                            "two separate, competing heartbeats."
                        ),
                        "next": "b2_a09_e21",
                    },
                ],
            },
            {
                "text": "Assure Chani coldly that Scytale only lives long enough for your Fedaykin to trace his off-world extraction web.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani nods with sharp Fremen pragmatism, letting go of your cuff so you can tighten "
                            "the snare around the Face Dancer before his knife ever comes near the midwives' "
                            "chamber."
                        ),
                        "next": "b2_a09_e23",
                    },
                    {
                        "text": (
                            "Chani turns her face toward the bare rock wall, telling you bitterly that every time "
                            "Paul Atreides puts on the cold Mentat Emperor's mask, Usul slips farther beyond her "
                            "reaching fingers."
                        ),
                        "next": "b2_a09_e21",
                    },
                    {
                        "text": (
                            "Your tactical assurance rings hollow in your own ears—for your inner sight cannot trace "
                            "Scytale's exit path at all now, smothered by a dense golden haze growing around "
                            "Chani's bed."
                        ),
                        "next": "b2_a09_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e14",
        "title": "Hayt's Mentat Calculus on the Ghola Trap",
        "prose": (
            "In the dry sparring chamber adjacent to Tabr's cistern stairs, Duncan Idaho's ghola stands with hands "
            "clasped behind his back, silver Tleilaxu lenses catching a sliver of amber glowglobe light. Hayt has "
            "heard whispers of Scytale's axolotl bargain and lays out the Bene Tleilax's real architecture with "
            "chilling Mentat elegance: why did they gift you an unawakened Duncan first? To prove resurrection "
            "works—and to wire an unbearable lever directly into your grief once Chani's breathing stops."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Ask Hayt plainly whether he feels a hidden Tleilaxu compulsion coiling inside his own ghola nerves tonight.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt's metallic eyes dim with solemn honesty as he admits a cold, buried knot tightens "
                            "behind his sternum whenever Bijaz's hummed syllables echo through memory—proving the "
                            "Tleilaxu built him to break you."
                        ),
                        "next": "b2_a09_e22",
                    },
                    {
                        "text": (
                            "Hayt stiffens into Zensunni reserve, reminding you that questioning a weapon about "
                            "its own forged edge invites the very paradox that splits a Mentat's mind in half "
                            "before he can swing."
                        ),
                        "next": "b2_a09_e23",
                    },
                    {
                        "text": (
                            "A faint tremor ticks in Hayt's sword-hand as he speaks—not hostility toward you, but "
                            "the dormant muscle-memory of old Duncan Idaho clawing violently upward against the "
                            "Face Dancer's hypnotic leash."
                        ),
                        "next": "b2_a09_e24",
                    },
                ],
            },
            {
                "text": "Order Hayt to station himself outside the birth-chamber threshold with bare steel against Scytale's approach.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Hayt salutes in the crisp, archaic Atreides cadence of Castle Caladan and takes up "
                            "watch beside the moisture-seals, swearing no Face Dancer will cross the stone lintel "
                            "while steel answers his grip."
                        ),
                        "next": "b2_a09_e23",
                    },
                    {
                        "text": (
                            "Hayt warns urgently that placing a Tleilaxu-forged ghola beside your vulnerable "
                            "threshold while Scytale and Bijaz remain loose hands the conspirators their final "
                            "detonator right inside your sanctuary."
                        ),
                        "next": "b2_a09_e24",
                    },
                    {
                        "text": (
                            "As Hayt pivots cleanly on his heel, your blind prescience flickers wildly—for a single "
                            "split second you see not the metallic ghola lenses, but Duncan Idaho's living dark "
                            "eyes watching over newborn twins."
                        ),
                        "next": "b2_a09_e22",
                    },
                ],
            },
            {
                "text": "Debate Hayt's Zensunni paradox: if memory defines a soul, how does an oracle differ from a ghola?",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A rare, bright smile breaks across Hayt's austere face; he replies that a ghola climbs "
                            "out of dead memory into surprise, whereas an oracle entombs himself inside futures "
                            "that have already died."
                        ),
                        "next": "b2_a09_e24",
                    },
                    {
                        "text": (
                            "Hayt shakes his head sharply, refusing philosophical comfort while Chani labors down "
                            "the hall and Scytale prowls the vents—insisting that tonight demands raw survival, "
                            "not desert aphorisms."
                        ),
                        "next": "b2_a09_e22",
                    },
                    {
                        "text": (
                            "Hayt's riddle lingers like flint-sparks inside your dark skull: if prescience is merely "
                            "a cage of rehearsal, then the sudden blind gap spreading tonight may be the only true "
                            "door back into life."
                        ),
                        "next": "b2_a09_e23",
                    },
                ],
            },
            {
                "text": "[MENTAT] Map Scytale's psychological equation aloud with Hayt to pinpoint the exact instant the Tleilaxu plan fails.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Two Mentat minds interlock like desert gears: Scytale's entire trap assumes a broken, "
                            "grieving father left alone with one fragile infant—an equation any unforeseen variable "
                            "in the birth-chamber shatters completely."
                        ),
                        "next": "b2_a09_e22",
                    },
                    {
                        "text": (
                            "The rapid probability tree stalls against an irritating blank column—neither you nor "
                            "Hayt can model what Bijaz's whispered trigger will do once Chani's heart actually "
                            "ceases to beat."
                        ),
                        "next": "b2_a09_e24",
                    },
                    {
                        "text": (
                            "Running the calculus side by side reveals one startling defect in Scytale's logic: "
                            "the Bene Tleilax counted on Paul's prescience staying unbroken until surrender, never "
                            "imagining your sight might crack wide open tonight."
                        ),
                        "next": "b2_a09_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e15",
        "title": "Alia's Shudder Before the Shifting Mask",
        "prose": (
            "Alia halts dead in the sandstone gallery where Scytale's footprints fade toward the air-shafts, her "
            "silver temple pendants clinking violently against her breastbone. Behind her, Irulan clutches a folded "
            "linen bundle, watching in breathless alarm as the pre-born Regent presses both hands to her ears. "
            "Alia whispers hoarsely that every living human carries ancestral echoes her Other Memory can feel—yet "
            "the Face Dancer who passed here left an obscene, smeared void, like a mirror wiped blank with wet ash."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_OtherMemory",
        "npc": "char_alia",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Anchor Alia's trembling hands in yours and guide her breath back to the single voice that belongs to her.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia leans her damp brow against your forearm as the clamoring chorus inside her mind "
                            "recedes behind locked bronze doors; steadied, she recalls which wind-shaft Scytale's "
                            "cold shadow crept toward."
                        ),
                        "next": "b2_a09_e23",
                    },
                    {
                        "text": (
                            "Alia wrenches her wrists away in sudden adolescent pride, insisting St. Alia of the "
                            "Knife needs no blind brother's lullaby—even as a pale sheen of spice-sweat betrays "
                            "her inner vertigo."
                        ),
                        "next": "b2_a09_e24",
                    },
                    {
                        "text": (
                            "While steadying Alia's pulse, you feel something terrifying brush back through your "
                            "shared blood: not dead ancestors clamoring from behind, but two razor-bright unborn "
                            "minds listening from twenty paces down the rock hall."
                        ),
                        "next": "b2_a09_e17",
                    },
                ],
            },
            {
                "text": "Ask Alia to seal the Qizarate incense-braziers so raw scent alone betrays every step Scytale takes through Tabr.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia snaps crisp orders to her attendants; within heartbeats the cloying temple "
                            "myrrh clears into crisp, dry sietch air where any trace of Tleilaxu preservative "
                            "oil stands out like spilled blood."
                        ),
                        "next": "b2_a09_e24",
                    },
                    {
                        "text": (
                            "Her hooded priests grumble openly as they douse the sacred censers, muttering that "
                            "stripping the corridor of blessed smoke leaves the Regent's unborn kin naked before "
                            "off-world demons."
                        ),
                        "next": "b2_a09_e17",
                    },
                    {
                        "text": (
                            "Once the heavy smoke clears, the sharp cinnamon tang pouring from Chani's alcove "
                            "doubles in strength—signaling to Alia's startled nostrils that the high-spice labor "
                            "has entered its final, lethal crest."
                        ),
                        "next": "b2_a09_e23",
                    },
                ],
            },
            {
                "text": "Tell Alia plainly about Scytale's axolotl bargain so she understands what temptation threatens House Atreides.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Fierce protective fury replaces Alia's dread; she swears by Muad'Dib's crysknife "
                            "that she will flay Scytale herself before allowing the Bene Tleilax to turn her "
                            "brother into an exiled puppet."
                        ),
                        "next": "b2_a09_e17",
                    },
                    {
                        "text": (
                            "Alia stares at your scarred sockets in sudden, icy suspicion—demanding to know why "
                            "the Face Dancer walked away from that conversation breathing if you truly rejected "
                            "his resurrected Chani."
                        ),
                        "next": "b2_a09_e23",
                    },
                    {
                        "text": (
                            "Listening silently behind Alia's shoulder, Irulan feels a cold shiver down her spine: "
                            "hearing the words 'axolotl tank' awakens Alia's own hungry loneliness, hinting at "
                            "future griefs she may one day be tempted to mend."
                        ),
                        "next": "b2_a09_e24",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Reach through your shared Atreides blood-link to test whether Alia's dread comes from Scytale or the womb.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "Merging awareness for one breathless instant, you trace Alia's shudder past Scytale's "
                            "hollow skin straight into the birth-wing—where two awakened pre-born presences flare "
                            "like twin suns behind your blind horizon."
                        ),
                        "next": "b2_a09_e23",
                    },
                    {
                        "text": (
                            "The roaring torrent of Alia's ancestral hoard slams violently against your shield, "
                            "nearly dragging you under the old Baron's mocking laughter before you wrench your "
                            "mind free, gasping against the rock."
                        ),
                        "next": "b2_a09_e17",
                    },
                    {
                        "text": (
                            "The fleeting contact reveals a haunting asymmetry: Alia can hear the unborn twins "
                            "whispering clearly inside the dark, yet a strange shield hides one of them utterly "
                            "from your own prescient sight."
                        ),
                        "next": "b2_a09_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e16",
        "title": "The Knife Hidden Inside Mercy",
        "prose": (
            "Near the howling bronze windtrap louvers that feed Sietch Tabr's night air, Scytale steps once more "
            "from the shadows—now wearing the blunt, scarred features of a dead Fedaykin sergeant to mock your "
            "guard. The velvet patience has thinned from his tone. Chani's pulse weakens by the minute, he hisses "
            "above the rush of desert wind; sign the Tleilaxu abdication charter before the second moon clears the "
            "erg, or he will harvest neither consent nor peace when the curtain finally opens."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_alia",
        "options": [
            {
                "text": "Warn Scytale softly that if he threatens one drop of Atreides blood tonight, you will unleash the full Qizarate upon Tleilax.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Even beneath a stolen Fedaykin mask, Scytale's throat tightens at the calm lethality "
                            "in your voice—knowing sixty billion fanatics would burn every Bene Tleilax world "
                            "to slag on Alia's single syllable."
                        ),
                        "next": "b2_a09_e24",
                    },
                    {
                        "text": (
                            "Scytale smiles crookedly through the dead sergeant's lips, replying that you already "
                            "despise your own Jihad too fiercely to summon fresh genocide—and that a dying lover "
                            "beats planetary threats every time."
                        ),
                        "next": "b2_a09_e17",
                    },
                    {
                        "text": (
                            "Alia steps silently into the alcove's rim behind you, her bare crysknife gleaming "
                            "faintly in the draft—yet Scytale's gaze slides past her weapon to the strange, "
                            "unfocused tilt of your suddenly wavering brow."
                        ),
                        "next": "b2_a09_e18",
                    },
                ],
            },
            {
                "text": "Step closer until your scarred sockets almost touch his mask and tell him his ultimatum just expired.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your fearless proximity shatters Scytale's theatrical composure; he slips backward "
                            "toward the bronze grate with a faint hiss, realizing no gilded exile will ever pry "
                            "Paul Muad'Dib off Arrakis."
                        ),
                        "next": "b2_a09_e17",
                    },
                    {
                        "text": (
                            "Scytale flicks a needle-thin metallic splinter into sight between two knuckles, "
                            "reminding you quietly that a blind man who lunges without sight only hurries the "
                            "moment his own vision ends."
                        ),
                        "next": "b2_a09_e18",
                    },
                    {
                        "text": (
                            "As Scytale backs against the louver, your foot scrapes an uneven stone seam you "
                            "could have sworn lay two centimeters farther left—sending a cold jolt of impossible "
                            "doubt down your spine."
                        ),
                        "next": "b2_a09_e24",
                    },
                ],
            },
            {
                "text": "Ask Scytale one cold question: why did Edric's tarot-shroud fail to hide his own hands from trembling?",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Scytale's stolen fingers curl involuntarily into his palm; caught off-guard, he "
                            "mutters that even Navigator Edric grew erratic three hours ago, as though an "
                            "uncharted storm wall just rose over Sietch Tabr."
                        ),
                        "next": "b2_a09_e18",
                    },
                    {
                        "text": (
                            "Scytale laughs off your probe with glassy composure, claiming a Face Dancer only "
                            "trembles out of artistic respect before the finest tragic climax in ten thousand "
                            "years of imperial history."
                        ),
                        "next": "b2_a09_e24",
                    },
                    {
                        "text": (
                            "His evasive pause confirms a truth far larger than his knife: whatever is breaking "
                            "loose inside Chani's birth-chamber tonight is blinding Guild Navigators and Tleilaxu "
                            "planners just as violently as it shakes you."
                        ),
                        "next": "b2_a09_e17",
                    },
                ],
            },
            {
                "text": "[VOICE] Lock Scytale's chest against the windtrap grating with a bone-deep stop-tone while calling Alia's guards.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Your pitch hits the exact resonant seam beneath his shifting larynx, pinning him "
                            "breathless against bronze slats until he rips free through a maintenance chute, "
                            "dropping his blood-vial kit in frantic retreat."
                        ),
                        "next": "b2_a09_e24",
                    },
                    {
                        "text": (
                            "Scytale twists his shoulder blade out of joint with sickening ease and tumbles down "
                            "the narrow air-well before Alia's running guards arrive, leaving only a mocking "
                            "echo drifting up from the dark."
                        ),
                        "next": "b2_a09_e18",
                    },
                    {
                        "text": (
                            "Even in victorious pursuit, Alia halts beside the louver staring at your pale face: "
                            "the Face Dancer fled not toward the desert exit, she realizes, but deeper inward "
                            "toward the birth-chamber's rear vent."
                        ),
                        "next": "b2_a09_e17",
                    },
                ],
            },
        ],
    },
    # ------------------------------------------------------------------
    # TIER 3 (e17..e24): The Crack in Iron Prescience — Twin Heirs Revealed
    # ------------------------------------------------------------------
    {
        "id": "b2_a09_e17",
        "title": "The First Slip in the Locked Corridor",
        "prose": (
            "\"An oracle does not fear darkness; an oracle fears the single pebble that refuses to lie where "
            "yesterday's vision placed it.\" — The Dune Tarot, Apocrypha. Crossing the worn basalt threshold toward "
            "Chani's room, you step forward with the uncanny, effortless stride that fooled an empire since the "
            "Stone Burner—and your boot heel clips the raised lintel by one shocking centimeter. Alia gasps beside "
            "you while Chani's strained voice calls from within: for the first time in twelve years, iron prescience just slipped."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_alia",
        "options": [
            {
                "text": "Steady yourself bare-handed against the sandstone jamb and welcome the terrifying tremor of an unscripted instant.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Rough stone bites cleanly into your palm—real, immediate, unremembered. Alia stares "
                            "in stunned silence as a wild, almost tearful relief softens your tight mouth before "
                            "you step toward Chani's labor bed."
                        ),
                        "next": "b2_a06_e01",
                    },
                    {
                        "text": (
                            "Alia grips your elbow sharply, whispering in rising terror that if Muad'Dib's locked "
                            "sight is fracturing now, neither of you can see Scytale's concealed blade waiting "
                            "behind the hanging curtains."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "Touching the unmapped lintel sends a dazzling fracture line racing across your inner "
                            "horizon—revealing that the blind mud does not come from Edric's tank at all, but "
                            "from inside Chani's womb."
                        ),
                        "next": "b2_a11_e02",
                    },
                ],
            },
            {
                "text": "Clamp your jaw and force your mind harder onto the familiar memory-track so no watcher suspects your sight faltered.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Prana-bindu balance hides the stumble in a single fluid pivot; passing attendants bow "
                            "reverently to the infallible Emperor, though sweat breaks icy beneath your stillsuit "
                            "collar where certainty just tore."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "Forcing the vision back into its iron rut splits a blinding spike of agony across your "
                            "empty eye-sockets, making you sway hard enough that Alia must catch your shoulder "
                            "before Chani notices."
                        ),
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": (
                            "The iron track snaps back for three steps—then shears completely sideways as the "
                            "expected single cry of a newborn daughter refuses to anchor anywhere along your "
                            "shrinking inner screen."
                        ),
                        "next": "b2_a06_e01",
                    },
                ],
            },
            {
                "text": "Reach out blindly for Chani's voice and let desert hearing guide your boots across Tabr's dark floor.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Abandoning the cracked oracle movie, your ears drink every subtle echo of stone, "
                            "breathed moisture, and heartbeat; Chani smiles fiercely through her sweat as Usul "
                            "finds her hand without prophecy."
                        ),
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": (
                            "Desert acoustics keep you upright, yet every ordinary scrape of a midwife's sandal "
                            "now sounds deafening and treacherous—reminding you how helpless bare flesh feels "
                            "once divine sight evaporates."
                        ),
                        "next": "b2_a06_e01",
                    },
                    {
                        "text": (
                            "Listening with bare mortal ears rather than spice-trance lets you hear a whisper "
                            "Alia missed: an astonished elder midwife murmuring softly behind the cloth screen "
                            "about a double curve beneath Chani's ribs."
                        ),
                        "next": "b2_a11_e01",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Dive straight into the shearing fault-line of your vision to see what casts this dazzling blind shadow.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Where one bright golden filament once ran unbroken into Chani's deathbed, a second "
                            "blazing node splits the tapestry cleanly in half—a hidden, uncounted Atreides heir "
                            "cloaked in oracle glare."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "Staring straight into the shimmering blind nexus scorches your inner awareness like "
                            "a second Stone Burner, flinging you back into physical midnight with Alia's sharp cry "
                            "ringing in your ears."
                        ),
                        "next": "b2_a06_e01",
                    },
                    {
                        "text": (
                            "Inside that jagged split you catch one vertiginous flash before darkness slams shut: "
                            "not your own sight leading you forward, but an infant's fierce, waking eyes looking "
                            "calmly back up at you."
                        ),
                        "next": "b2_a11_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e18",
        "title": "Static Over the Dune Tarot",
        "prose": (
            "In the narrow anteroom outside the birth-wing, Irulan kneels beside a low brass tray where she has "
            "spread the forbidden Dune Tarot cards confiscated from Arrakeen's street seers. Great Worm, Blind "
            "Emperor, Twin Cups—cheap ink on waxed spice-paper, yet tonight the static of ten million amateur "
            "diviners muddies your spice-trance like a sandstorm hitting glass. Irulan watches your pale temples "
            "glisten and asks softly whether even Edric's tank could stir so violent an oracular storm."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Mentat",
        "npc": "char_irulan",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Sweep the painted Tarot cards from the brass tray and explain that a living oracle, not cardboard, blinds tonight.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan's breath catches as painted wax slips across the stone floor; understanding "
                            "flashes in her eyes—only another prescient mind born within Sietch Tabr itself could "
                            "shatter Paul Muad'Dib's iron sight at point-blank range."
                        ),
                        "next": "b2_a06_e02",
                    },
                    {
                        "text": (
                            "Irulan recoils slightly as cards scatter against her knees, objecting that your "
                            "visions always predicted only one infant daughter and warning you not to mistake "
                            "grief-exhaustion for a miracle."
                        ),
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": (
                            "One card lands face-up beside your scarred boot where Irulan turns pale reading it: "
                            "two intertwined golden serpents coiled beneath an empty throne—a street-artist's "
                            "accident echoing the Golden Path itself."
                        ),
                        "next": "b2_a11_e03",
                    },
                ],
            },
            {
                "text": "Ask Irulan to read aloud which Tarot deck variants the Tleilaxu flooded into Arrakeen's spice-bazaars.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan traces the watermarks swiftly: Guild factors subsidized half a million cheap "
                            "decks to create background prescient noise—yet she confirms the mud thickened "
                            "tenfold the very hour Chani's contractions began."
                        ),
                        "next": "b2_a11_e02",
                    },
                    {
                        "text": (
                            "Irulan admits grimly that Wallach IX helped distribute the Tarot alongside Scytale's "
                            "agents to dull your warnings, bowing her head once more beneath the fresh weight of "
                            "her old conspiracy."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "Her Mentat-trained chronicle notes expose an astonishing irony: the conspirators "
                            "raised the Tarot haze to hide their own ambush, never guessing the fog would also "
                            "conceal a second Atreides heir from them."
                        ),
                        "next": "b2_a06_e02",
                    },
                ],
            },
            {
                "text": "Order Irulan to burn the Tarot tray in the brazier so no Qizarate spy blames witchcraft for your blindness.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Blue spice-wax flames leap briefly in the bronze bowl, erasing every painted omen; "
                            "Irulan wipes soot from her palms and swears no temple inquisitor will learn how "
                            "sharply your sight wavered tonight."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "Smoke curls sharply through the curtain seams, drawing irritable coughs from the "
                            "birth-wing guards and making Irulan murmur that burning paper cannot put the "
                            "broken vision back together."
                        ),
                        "next": "b2_a06_e02",
                    },
                    {
                        "text": (
                            "Even as the ink chars black, the sweet wax smoke carries an unsettling clarity: "
                            "without prescience to hold up your legend, only mortal loyalty between enemies "
                            "like Irulan stands between your blood and ruin."
                        ),
                        "next": "b2_a11_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e19",
        "title": "The Unseen Second Heartbeat",
        "prose": (
            "Kneeling beside Chani's low pallet as sharp labor spasms crest across her belly, you lay your dry palm "
            "gently over taut, fever-hot skin. For nine long months your iron prescience showed only one child—a "
            "fierce dark-haired daughter, Ghanima, born in the instant her mother slipped into death. Yet tonight "
            "your naked hand feels the impossible truth no vision ever painted: two distinct skulls shifting beneath "
            "your fingers, two separate hearts drumming in wild counter-time while Irulan whispers in stunned awe beside the lamp."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_irulan",
        "options": [
            {
                "text": "Whisper softly to Chani that her womb carries twin heirs—one foreseen, and one hidden beyond every oracle's cage.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A radiant, fierce desert smile breaks through Chani's pain; she clutches your hand "
                            "harder and laughs weakly that even Muad'Dib's cursed spice-sight could not steal "
                            "every surprise from Sietch Tabr's women."
                        ),
                        "next": "b2_a06_e03",
                    },
                    {
                        "text": (
                            "Chani's breath hitches in sudden fear—not for herself, but for the doubled strain "
                            "tearing through her spice-burned veins—while Irulan rushes for clean cooled linen "
                            "with trembling, determined hands."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "Hearing the word 'twins,' Irulan freezes beside the water-basin as a Bene Gesserit "
                            "truth strikes her cold: an unseen male Atreides heir shatters every breeding table "
                            "Wallach IX drafted across ten millennia."
                        ),
                        "next": "b2_a11_e04",
                    },
                ],
            },
            {
                "text": "Name the unborn son silently in your chest after your dead father and firstborn—accepting the shock without fear.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Leto. The name settles against your dry palate like cool rain on Caladan's cliffs; "
                            "beneath your fingers the unseen twin kicks sharply once, as though greeting an old "
                            "burden already understood."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "Chani hears the whispered name through her haze and grips your wrist with fierce "
                            "tears, remembering the first infant Leto butchered by Sardaukar blades years ago "
                            "in the southern caves."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "As the old ducal name passes your lips, a terrifying resonance trembles along the "
                            "far edge of your blind dark—an echo of sandtrout scales and three thousand silent "
                            "years rising from a boy not yet born."
                        ),
                        "next": "b2_a06_e03",
                    },
                ],
            },
            {
                "text": "Keep the discovery hushed between you and Irulan so neither Scytale nor Qizarate gossips learn of the second child yet.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan seals her lips instantly and draws the outer carpet tighter across the arch, "
                            "realizing that an uncounted heir gives House Atreides its single razor-sharp weapon "
                            "against Scytale's carefully plotted trap."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "Chani catches the hushed exchange between Emperor and Empress and snarls softly "
                            "through clenched teeth that her babies are living Fremen flesh, not court chess-pieces "
                            "to hide under silk."
                        ),
                        "next": "b2_a06_e03",
                    },
                    {
                        "text": (
                            "Though Irulan guards the secret fiercely, an old Fremen midwife lifting her copper "
                            "kettle pauses half a beat—her weathered desert fingers felt the second heartbeat "
                            "long before the blind Emperor ever knelt."
                        ),
                        "next": "b2_a11_e03",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast your fractured sight backward along the blind node to understand how a son stayed invisible until tonight.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": (
                            "The dazzling truth bursts open inside your sightless skull: the unborn boy wields an "
                            "oracular power rivaling your own, blinding your locked vision by sheer mirror-glare—and "
                            "breaking the deterministic cage you could not escape."
                        ),
                        "next": "b2_a11_e03",
                    },
                    {
                        "text": (
                            "Your probing sight rebounds violently off the unborn twin's blazing awareness, "
                            "snapping the last silver thread of locked memory so your charred sockets drop "
                            "abruptly into pure, dizzying night."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "In that blinding collision of father and unborn son, you recoil in sudden dread: "
                            "the unseen boy is not afraid of the Golden Path you refused—he is already looking "
                            "straight down its three-millennia abyss."
                        ),
                        "next": "b2_a06_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e20",
        "title": "Alia's Mirror-Gasp in the Spice Dark",
        "prose": (
            "Alia bursts through the outer moisture-seal clutching her pale temples, silver jewelry rattling "
            "against her trembling collarbone as she collapses onto one knee inside the lamplit chamber. Her "
            "spice-blue eyes fly straight to Chani's swelling belly with mingled wonder and raw terror. Two "
            "waking minds, she gasps aloud—not one! Both pre-born like herself, steeped in Chani's triple-melange "
            "broth, already whispering across ten thousand ancestral corridors before drawing their first breath of desert air."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Voice",
        "npc": "char_alia",
        "ally": "char_chani",
        "options": [
            {
                "text": "Draw Alia upright and tell her softly that these twins will have each other—they will never walk alone as you did.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Tears spill swiftly over Alia's fierce young cheeks as she grasps the mercy inside "
                            "your words: unlike her solitary pre-born childhood, twin siblings can anchor each "
                            "other against the hungry ancestral tide."
                        ),
                        "next": "b2_a06_e04",
                    },
                    {
                        "text": (
                            "A bitter flash of envy briefly distorts Alia's mouth—her sixteen years of lonely "
                            "Abomination dread flaring against the two unborn rivals who already outshine St. "
                            "Alia of the Knife."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "Chani watches Alia's trembling fingers hovering near her quilt and whispers sharply "
                            "to you in Chakobsa: make sure your sister's Regency protects these children from "
                            "the ghosts roaring inside Alia's own blood."
                        ),
                        "next": "b2_a11_e05",
                    },
                ],
            },
            {
                "text": "Demand Alia silence her outcry before off-world ears beyond the rock seal hear news of two pre-born heirs.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia clamps both hands over her mouth, nodding sharply as imperial vigilance overrides "
                            "shock; she glides back to the hanging seal and posts two deaf-mute wardens to clear "
                            "the outer passage."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "Alia hisses back that keeping secrets from the dead inside her head is impossible "
                            "enough without you scolding her like a novice acolyte while your own empire trembles "
                            "on a knife-edge."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "Too late—your hushed reprimand catches the soft rustle of cloth pulling back from "
                            "the high ventilation slot overhead, where an unseen listener just learned the price "
                            "of tonight doubled."
                        ),
                        "next": "b2_a06_e04",
                    },
                ],
            },
            {
                "text": "Ask Alia to describe the difference between the two unborn voices echoing back through her Other Memory.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia closes her eyes and shivers: the daughter feels fierce and grounded like Chani's "
                            "red cliff-stone, while the son burns with a vast, terrifying stillness stretching "
                            "outward beyond every star you ever conquered."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "Alia recoils from the attempt, gripping her silver collar as the unborn boy's stark "
                            "clarity pushes straight back against the Baron's shadow hiding in her cellar—forcing "
                            "her to break contact."
                        ),
                        "next": "b2_a06_e04",
                    },
                    {
                        "text": (
                            "Listening to Alia's hushed description sends cold recognition through your marrow: "
                            "the unseen son is already mapping the exact corridor where Scytale waits with his "
                            "poisoned blade."
                        ),
                        "next": "b2_a11_e04",
                    },
                ],
            },
            {
                "text": "[VOICE] Steady Alia's shattered cadence with a firm sibling chord so she stands ready to guard Chani's threshold.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": (
                            "The warm, commanding undertone snaps Alia out of ancestral panic; her spine straightens "
                            "with crisp Atreides resolve, and she draws her silver-hilted crysknife to swear "
                            "unyielding watch over the birth-chamber."
                        ),
                        "next": "b2_a11_e04",
                    },
                    {
                        "text": (
                            "Alia's teeth clench against your vocal discipline, snapping that she is no longer "
                            "the toddler who obeyed your Caladan lullabies—yet she remains planted across the "
                            "doorway, steel bare and steady."
                        ),
                        "next": "b2_a06_e04",
                    },
                    {
                        "text": (
                            "Chani watches brother and sister steady each other through Voice and blood, then "
                            "sinks back onto the sweat-dark pillows knowing her children enter a house divided "
                            "between saints and ghosts."
                        ),
                        "next": "b2_a11_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e21",
        "title": "Scytale's Calculation Fractures",
        "prose": (
            "Pressed flat inside the shadowed spice-storage recess flanking the birth-wing curtain, Scytale hears "
            "the elder midwife's sharp gasp—and Alia's whispered disbelief—echo straight through the stone vent. "
            "Two heirs! Beneath his stolen Fremen robes, the Face Dancer's bland composure cracks for the first "
            "time on Arrakis. Edric's blind sphere never warned him, Mohiam's charts never predicted it, and his "
            "axolotl bargain crumbles as his hand slides reflexively toward the hidden needle-knife inside his belt."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_alia",
        "options": [
            {
                "text": "Call out calmly toward the shadowed recess that his neatly balanced Tleilaxu equation just broke in two.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A sharp metallic click betrays Scytale's startled breath behind the hanging sacks; "
                            "he realizes his leverage over a grieving, heirless Emperor evaporated the instant "
                            "a second heartbeat woke inside the womb."
                        ),
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": (
                            "Scytale's silky voice floats back out of the gloom with cold, lethal adaptability: "
                            "two fragile infants merely double the hostage value once he steps inside the room "
                            "beside a blind father."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "Even as you taunt the Face Dancer, Alia's hand grips your sleeve in icy realization: "
                            "cornered without his political bargain, Scytale is far more dangerous now than when "
                            "he hoped to trade."
                        ),
                        "next": "b2_a11_e06",
                    },
                ],
            },
            {
                "text": "Signal Alia silently to stay by Chani while you step into the dim recess to face Scytale's desperation alone.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Alia obeys reluctantly, guarding the inner linen while your eyeless figure fills the "
                            "narrow arch; confronted by calm desert steel, Scytale retreats deeper into the "
                            "smoke-dark storage gallery."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "Without locked vision to map the stacked spice-bales, your boot catches a stray oil "
                            "jug—giving Scytale the half-second he needs to vanish silently behind a false rock "
                            "partition toward the birth-chamber's rear."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "Standing alone in the suddenly empty alcove, you smell fresh sweat sharp with panic "
                            "on the stone—confirming for the first time that the serene Face Dancer fears what "
                            "is being born tonight."
                        ),
                        "next": "b2_a06_e05",
                    },
                ],
            },
            {
                "text": "Offer Scytale one final passage out of Sietch Tabr unharmed if he surrenders Bijaz's hypnotic kill-phrase now.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Silence stretches three long breaths before Scytale whispers back a bitter half-truth "
                            "about Hayt's conditioning—buying himself an exit step while tipping his hand about "
                            "the whistling dwarf's final cue."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "Scytale laughs softly from the gloom, declining mercy from a blind man whose prescient "
                            "shield just shattered, and swearing the Bene Tleilax never leave an unfinished "
                            "contract behind."
                        ),
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": (
                            "Alia whispers furiously that offering amnesty to a Face Dancer inside Tabr invites "
                            "him to strike twice—yet your gambit forces Scytale to reveal he still holds a card "
                            "inside Hayt's own memory."
                        ),
                        "next": "b2_a11_e05",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace the acoustic dead-zones of the storage alcove to predict which vent Scytale will strike through next.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Airflow resonance and draft pitch lock instantly into Mentat geometry: Scytale is "
                            "circling behind the water-heater baffle directly adjacent to the newborn cribs, "
                            "giving you exact warning of his final strike angle."
                        ),
                        "next": "b2_a11_e05",
                    },
                    {
                        "text": (
                            "Echoes from Chani's rising cries scramble the fine pressure waves along the stone "
                            "wall, hiding Scytale's exact route even as you narrow his ambush down to the inner "
                            "birth-room itself."
                        ),
                        "next": "b2_a06_e05",
                    },
                    {
                        "text": (
                            "Your acoustic map exposes an even crueler trap: Scytale isn't merely stalking the "
                            "cradles—he angled his route directly past the archway where Bijaz waits to sing "
                            "Duncan Idaho's kill-command."
                        ),
                        "next": "b2_a11_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e22",
        "title": "The Iron Cage Splits Open",
        "prose": (
            "\"To break free of a vision, a prophet must step off the cliff where his own footprints end.\" "
            "— The Journals of Paul Muad'Dib, Lost Fragment. Standing motionless between Alia and Hayt in Sietch "
            "Tabr's hushed stone corridor, you feel the monolithic twelve-year script of your iron prescience crack "
            "cleanly down its seam. Every corridor ahead dissolves into velvety, unmapped midnight. No rehearsed "
            "word, no pre-measured step—only blind mortal breath, unbearable grief for Chani, and an impossible, "
            "exhilarating breeze of freedom."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Prescience",
        "npc": "char_alia",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Let the iron prescience shatter completely and accept true, mortal blindness beside your sister and Duncan's ghola.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "A staggering weight slides off your shoulders as twelve years of choreographed doom "
                            "collapse into silence; Hayt's silver eyes widen with sudden, fierce respect for an "
                            "Emperor finally stepping outside destiny."
                        ),
                        "next": "b2_a06_e06",
                    },
                    {
                        "text": (
                            "Alia clutches your desert cloak in panic, pleading that Arrakis and sixty billion "
                            "believers cannot survive a blind messiah who no longer sees the knife hovering "
                            "above his own newborn house."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "The instant you release the iron cage, an electric certainty whispers through your "
                            "bones: blind freedom is not escape from Fremen custom—it is the first honest step "
                            "toward walking alone into Shai-Hulud's deep bled."
                        ),
                        "next": "b2_a11_e07",
                    },
                ],
            },
            {
                "text": "Cling grimly to the last flickering shards of spice-sight to shield Chani and the infants from Scytale's blade.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Scraping every ember of spice-trance back into focus yields broken, jagged stills—enough "
                            "to warn Hayt toward the western drape even as blood trickles faintly from your dry "
                            "nostril."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "The strained fragments warp and snap like overdrawn bowstrings, leaving you swaying "
                            "dizzy against Hayt's steel-steady forearm while Alia calls urgently for cool cistern "
                            "water."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "Holding onto the dying script reveals one sobering limit: you can still feel the "
                            "heavy tread of the coming Golden Path, yet your own courage refuses the terrible "
                            "metamorphosis your unseen son will soon inherit."
                        ),
                        "next": "b2_a06_e06",
                    },
                ],
            },
            {
                "text": "Turn toward Hayt in the dark and tell him that when the vision ends, only old loyalty decides who lives.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Something deep behind Hayt's metallic lenses jolts violently—an echo of Castle "
                            "Caladan's swordmaster straining against Tleilaxu wires as he answers quietly that "
                            "House Atreides will never stand unguarded."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "Hayt answers with pained Zensunni honesty that you should not lean upon a Tleilaxu "
                            "instrument built by your enemies—warning that even his own devotion may crack when "
                            "Bijaz speaks the trigger."
                        ),
                        "next": "b2_a06_e06",
                    },
                    {
                        "text": (
                            "Alia catches the raw tremor in Hayt's cheek and recognizes at once what you just "
                            "planted inside the ghola: a mortal choice sharp enough to shatter Tleilaxu conditioning "
                            "when the decisive second strikes."
                        ),
                        "next": "b2_a11_e06",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Surrender control of the spice-stream and listen instead for the quiet, unblinded thread your twin son weaves.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": (
                            "Stopping your own desperate reaching lets a strange, crystalline stillness bloom in "
                            "the dark—the faint sensation of a newborn mind already offering to lend its blind "
                            "father a single borrowed glance when needed most."
                        ),
                        "next": "b2_a11_e06",
                    },
                    {
                        "text": (
                            "Opening your awareness to the unborn twin's vast horizon nearly overwhelms your "
                            "mortal ego with three thousand years of arid silence, forcing you to seal the link "
                            "before despair swallows your will."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "That momentary resonance leaves both Alia and Hayt staring in hushed awe as your "
                            "eyeless head tracks an invisible fly mid-air—proving the oracle has not died, only "
                            "passed into fiercer hands."
                        ),
                        "next": "b2_a06_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e23",
        "title": "Irulan's Vow at the Curtain of Birth",
        "prose": (
            "Beside the copper basin outside the heavy woven birth-curtain, Princess Irulan plunges her slender "
            "hands into precious sietch water alongside two weathered Fremen midwives, scrubbing away the last "
            "stain of court ink and Wallachian perfume. No Corrino silk remains on her shoulders—only coarse "
            "unbleached desert linen. Hearing your uncertain footsteps approach without locked sight, she steps "
            "gently forward to steady your wrist and swears that neither Sisterhood nor Face Dancer will lay a "
            "finger on either child born this night."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_irulan",
        "ally": "char_chani",
        "options": [
            {
                "text": "Entrust the safety of both coming infants to Irulan's penitent hands if the night strips away everything else.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan bows her damp brow briefly against your scarred hand, her quiet tears carrying "
                            "none of her old court self-pity—only a fierce, newfound maternal steel forged "
                            "inside Sietch Tabr's shadow."
                        ),
                        "next": "b2_a06_e07",
                    },
                    {
                        "text": (
                            "From behind the linen screen, a senior Fremen midwife clicks her tongue sharply against "
                            "trusting an off-world Empress with Atreides blood, forcing Irulan to bow humbly and "
                            "accept the lowest attendant's bench."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "In placing your children under Irulan's guard, you close a bitter circle begun on "
                            "Arrakeen's victory night—transforming your political hostage into the fiercest "
                            "shield your orphaned twins will ever know."
                        ),
                        "next": "b2_a11_e08",
                    },
                ],
            },
            {
                "text": "Charge Irulan to leave Arrakis for Wallach IX at dawn so she can tell Reverend Mother Mohiam her plot failed.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan shakes her head firmly and stands her ground beside the copper basin, refusing "
                            "dismissal and declaring that Wallach IX is dead to her while Chani's twins draw "
                            "their first perilous breaths."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "Hurt flashes briefly beneath Irulan's poised lashes as she hears exile in your tone; "
                            "she promises coldly to carry your message to the Sisterhood only after she sees "
                            "both infants safely breathing."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "Chani's ragged whisper carries faintly past the curtain, surprising both of you: "
                            "she tells you to let the blonde princess stay—a woman who wept real water over "
                            "her sins knows how to fight."
                        ),
                        "next": "b2_a06_e07",
                    },
                ],
            },
            {
                "text": "Ask Irulan softly to record Chani's courage tonight without imperial incense—only truth for the twins to read.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Irulan's voice softens with quiet reverence as she vows her remaining years will "
                            "preserve Chani's true desert voice so Leto and Ghanima never mistake their mother "
                            "for a marble temple statue."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "Irulan warns gently that Alia's Qizarate censors already seize unlicensed memoirs "
                            "across Arrakeen, meaning any honest tribute to Chani must be hidden deep inside "
                            "Tabr's private rock vaults."
                        ),
                        "next": "b2_a06_e07",
                    },
                    {
                        "text": (
                            "Walking past the water-basin, you sense Irulan finally stepping out from behind "
                            "her father's fallen throne—no longer a frustrated Empress, but the quiet guardian "
                            "of House Atreides's mortal memory."
                        ),
                        "next": "b2_a11_e07",
                    },
                ],
            },
            {
                "text": "[VOICE] Seal Irulan's penitent oath with a resonant Atreides blessing that burns away every remaining Bene Gesserit trigger.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your warm harmonic slips effortlessly past Sisterhood nerve-locks, leaving Irulan "
                            "exhaling cleanly as decades of Wallach IX obedience snap like dry reeds—binding "
                            "her loyalty freely to your children alone."
                        ),
                        "next": "b2_a11_e07",
                    },
                    {
                        "text": (
                            "Irulan flinches slightly against the intimate vocal probe, reminding you with proud "
                            "dignity that a vow forced by Voice is worth nothing—she chooses this vigil "
                            "entirely of her own shattered heart."
                        ),
                        "next": "b2_a06_e07",
                    },
                    {
                        "text": (
                            "As your vocal resonance fades across the damp basalt, both Fremen midwives bow low "
                            "in stunned silence, recognizing that the blind Emperor just forged an unbreakable "
                            "covenant between conquered throne and desert tribe."
                        ),
                        "next": "b2_a11_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b2_a09_e24",
        "title": "The Darkness Before the Twins' First Cry",
        "prose": (
            "Thick woven hangings part beneath your fingertips as Chani's final, agonizing labor cries rise through "
            "the spice-saturated heat of Sietch Tabr's birth-chamber. Locked prescience has evaporated completely "
            "now—your scarred sockets hold nothing but pure, unscripted midnight. Somewhere beyond the inner lamp "
            "stands Scytale with a desperate blade and a broken bargain, while inside this warm basalt room two "
            "impossible heirs fight toward air—and for one dizzy heartbeat, a strange, tiny pair of eyes seems to "
            "flicker awake just beyond the dark."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_chani",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Step across the threshold in total blindness and let Chani's grasping fingers anchor you through the final hour.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Chani's sweat-slick hand finds yours instantly in the warm dark; without a single "
                            "frame of foresight left between you, love becomes razor-pure, terrible, and wholly "
                            "alive as the first cry tears the air."
                        ),
                        "next": "b2_a06_e08",
                    },
                    {
                        "text": (
                            "Stepping blind into the crowded birth-chamber forces you to brush past a silent, "
                            "unfamiliar robe smelling faintly of Tleilaxu oil—your empty sockets straining "
                            "uselessly as the shadow glides toward the cribs."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "Just as total darkness closes over your heart, a sharp, bright flash erupts inside "
                            "your skull—not your old prescient film, but the sudden impossible sensation of "
                            "seeing the stone room from cradle height."
                        ),
                        "next": "b2_a11_e01",
                    },
                ],
            },
            {
                "text": "Pause one heartbeat at the curtain to listen for Scytale's shifting breath before sealing the birth-wing behind you.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "Your honed Mentat hearing isolates a soft, unnatural exhalation tucked beside the "
                            "rear spice-rack; knowing the Face Dancer lurks inside the room arms your muscle-memory "
                            "before the curtain even drops."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "Chani's sharp cry of pain calls your name across the basin, tearing your focus away "
                            "from the rear shadows and costing you the exact bearing of Scytale's crouching "
                            "silhouette."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "That single heartbeat of Mentat vigilance exposes a chilling harmony: Scytale is "
                            "waiting for the exact instant Chani's pulse ceases—when grief drops a blind father's "
                            "guard and Bijaz triggers Hayt."
                        ),
                        "next": "b2_a06_e08",
                    },
                ],
            },
            {
                "text": "Speak a quiet Fremen water-blessing over the threshold, surrendering the Jihad's crown to whatever lives tonight.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": (
                            "The ancient desert cadences hush the trembling chamber; Irulan, Alia, and Tabr's "
                            "midwives bow together as Muad'Dib lays down his golden mantle to enter the birth-room "
                            "solely as Usul."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "From the shadow near the moisture-seal, Scytale suppresses a dry, cynical whisper—believing "
                            "a prophet who relinquishes his crown in prayer has already surrendered the final "
                            "move to Tleilaxu steel."
                        ),
                        "next": "b2_a06_e08",
                    },
                    {
                        "text": (
                            "Your blessing hangs in the warm cinnamon air as two shrill, answering newborn cries "
                            "prepare to cleave history in half—ending the era of the Jihad and igniting the "
                            "long fuse of the Golden Path."
                        ),
                        "next": "b2_a11_e08",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Release every remnant of your own sight and accept the startling, crystalline gaze awakening inside your unborn son.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.14,
                "reactions": [
                    {
                        "text": (
                            "Pure midnight fractures into razor-sharp, borrowed vision—two tiny, ancient awarenesses "
                            "anchoring your blind stance at the threshold, promising you will see Scytale's "
                            "knife clearly when the final second strikes."
                        ),
                        "next": "b2_a11_e01",
                    },
                    {
                        "text": (
                            "The fierce alien brightness of infant Leto's mind burns across your empty sockets "
                            "with terrifying clarity, staggering you against the doorpost before the first "
                            "breath of labor locks the link closed."
                        ),
                        "next": "b2_a11_e08",
                    },
                    {
                        "text": (
                            "Through that shattering, unpredicted bridge of father and son, you glimpse the whole "
                            "price of tonight's miracle: Chani dies to buy freedom from your vision, and your "
                            "son rises to carry the burden you could not bear."
                        ),
                        "next": "b2_a06_e08",
                    },
                ],
            },
        ],
    },
]

