"""Book IV (God Emperor of Dune) · Arc 05: Regicide Pact, Nayla's Oath, Onn Plaza Face Dancers & Malky's Cell.

24 bespoke SweepWeave 0.1.9 encounters (b4_a05_e01 .. b4_a05_e24).
"""

from __future__ import annotations

from typing import Any, Dict, List

ARC_SPECS: List[Dict[str, Any]] = [
    {
        "id": "b4_a05_e01",
        "title": "Chalk Dust on the Citadel Parapet",
        "prose": (
            "\"Every tyrant manufactures the blade that will unseat him; only a fool sharpens the steel without testing its temper.\" "
            "—from The Stolen Journals of Leto II. "
            "Dawn wind sweeps off the walled Sareer across the high basalt parapet where Duncan Idaho sits wrapping linen around cliff-torn knuckles. "
            "Beside him crouches Siona Atreides, her face smudged with desert ochre, whispering low enough to vanish under the gale. "
            "From your shaded gallery, prescience strikes an exhilarating silver void wherever Siona breathes, proving the latest ghola is crossing from reluctant captain into sworn regicide."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Send Moneo down with dry bandages and let Duncan see that you measured every handhold he climbed.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan accepts the oiled linen with stony Atreides courtesy, realizing you watched his ascent without intervening, while Siona stiffens in cold fury at the reminder of your looming vigilance.",
                        "next": "b4_a05_e09",
                    },
                    {
                        "text": "Siona snatches the salve pouch from Moneo and hurls it over the cliff edge, daring Duncan to swear he will never again accept charity from four tons of armored flesh.",
                        "next": "b4_a05_e10",
                    },
                    {
                        "text": "As Duncan winds cloth over split palms, his thumb traces an ancient Caladan guard signal toward Siona, quietly confirming he understood your gesture as an invitation to sharper rebellion.",
                        "next": "b4_a05_e11",
                    },
                ],
            },
            {
                "text": "Withdraw into the cool shadow behind the embrasure and leave their whispered pact completely undisturbed.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Uncorrected by your presence, Duncan's scarred chin tilts toward Siona's unseen shadow, allowing the first honest conspiracy in three millennia to take root outside your prophetic ledger.",
                        "next": "b4_a05_e10",
                    },
                    {
                        "text": "Silence breeds paranoia faster than trust; Duncan accuses Siona of staging a Fish Speaker provocation until she forces his palm against her pulse to prove her hatred is unfeigned.",
                        "next": "b4_a05_e11",
                    },
                    {
                        "text": "Though you step back, a stray gust carries Siona's vow across the limestone sill, exposing how deeply Duncan still aches for the lost human Duke he once served on Caladan.",
                        "next": "b4_a05_e09",
                    },
                ],
            },
            {
                "text": "Roll the royal suspensor cart onto the terrace and congratulate Duncan aloud on his magnificent defiance.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your amused booming praise lands like a gauntlet across the terrace; Duncan rises blood-streaked and steady, meeting your pale blue eyes with the clean pride of a warrior newly awakened.",
                        "next": "b4_a05_e11",
                    },
                    {
                        "text": "Siona steps squarely between your armored prow and the bleeding ghola, spitting onto the flagstones and vowing that your theatrical patience will not seduce this Duncan back into obedience.",
                        "next": "b4_a05_e09",
                    },
                    {
                        "text": "Behind Duncan's defiant glare flickers an uneasy recognition: your praise feels too practiced, hinting that earlier gholas climbed these same stones before dying for the exact same pride.",
                        "next": "b4_a05_e10",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Read the minute muscle-stutter in Duncan's forearms to test whether his lethal combat reflexes still obey you.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your prana-bindu scrutiny catches the exact shoulder tension of a swordsman measuring distances to your throat, confirming Siona's breeding has finally found a blade sharp enough to serve.",
                        "next": "b4_a05_e09",
                    },
                    {
                        "text": "Duncan senses your predatory appraisal instantly and shifts into an archaic Ginaz guard stance, warning with cold eyes that he will die before becoming another compliant palace stud.",
                        "next": "b4_a05_e11",
                    },
                    {
                        "text": "Beneath the climber's exhaustion, you detect subtle Fish Speaker counter-drills woven into Duncan's balance, proving he has already begun dissecting how to defeat your own guards during the festival.",
                        "next": "b4_a05_e10",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e02",
        "title": "The Command Spoken to Nayla",
        "prose": (
            "No glowglobes burn inside the lower prayer crypt beneath the Citadel keep; only the cinnamon perfume of your giant coiled bulk fills the wet basalt vault. "
            "Nayla kneels rigid in emerald Fish Speaker wool, her broad knuckles white on her knees, tears of religious rapture glistening in the dim shaft from the ceiling vent. "
            "Moneo waits uneasily outside the bronze doors, sensing that the order you are about to bind upon this fanatic will fracture the empire's spine and hand your mortal enemy an unbreakable instrument."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Command Nayla to obey Siona's every spoken word without hesitation, even if ordered to destroy you.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nayla shudders with ecstatic relief as the terrible contradiction fuses into sacred duty, swearing by Shai-Hulud that Siona's voice shall henceforth echo directly from the God Emperor's throat.",
                        "next": "b4_a05_e10",
                    },
                    {
                        "text": "For a suspended heartbeat Nayla's broad jaw locks in agonized refusal, begging to die on her own knife rather than lift a finger against the Living God she worships.",
                        "next": "b4_a05_e11",
                    },
                    {
                        "text": "Outside the heavy vault doors, Moneo catches the muffled cadence of your decree and closes his eyes, understanding at last that his daughter has been appointed your ceremonial executioner.",
                        "next": "b4_a05_e12",
                    },
                ],
            },
            {
                "text": "Instruct Nayla to serve Siona outwardly while reporting every rebel courier and weapons cache back to Moneo.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nayla bows her cropped head with crisp military precision, pleased to cloak her espionage under Fish Speaker devotion while Moneo's courier channels stay taut around Siona's rebel cell.",
                        "next": "b4_a05_e11",
                    },
                    {
                        "text": "Nayla's brow furrows in devout confusion; subtle deceit sits poorly on her blunt spirit, warning you that Siona's fierce eyes will strip away a half-hearted spy within days.",
                        "next": "b4_a05_e12",
                    },
                    {
                        "text": "Even as Nayla memorizes the cipher drop, her gaze lingers hungrily on your face, revealing that divided orders might drive a fanatic to improvise bloodshed to prove her purity.",
                        "next": "b4_a05_e10",
                    },
                ],
            },
            {
                "text": "Test Nayla's fanaticism by asking whether she loves the living Worm or the Golden Path more.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nayla presses her forehead to the cold stone and whispers that your will outlives your body, showing the terrible clarity required to survive when your flesh finally dissolves.",
                        "next": "b4_a05_e12",
                    },
                    {
                        "text": "Weeping fiercely, Nayla cries that without your voice the universe turns to empty dust, forcing you to harden your tone before her worship collapses into helpless despair.",
                        "next": "b4_a05_e10",
                    },
                    {
                        "text": "Her breathless answer carries a disturbing echo of ancient Fremen Qizarate zealots, reminding your ancestral memories how swiftly unchecked devotion can sanctify murder without grasping its purpose.",
                        "next": "b4_a05_e11",
                    },
                ],
            },
            {
                "text": "[VOICE] Imprint absolute compliance beneath Nayla's conscious fear so Siona's commands bypass all religious hesitation.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your layered Bene Gesserit harmonic rings straight through Nayla's sternum; her pupils dilate and settle into serene granite certainty, sealing an unbreakable conduit between your will and Siona.",
                        "next": "b4_a05_e10",
                    },
                    {
                        "text": "The raw vocal resonance knocks Nayla backward onto her heels gasping for air, leaving a trembling resentment beneath her obedience that Moneo notes with chilled alarm through the grate.",
                        "next": "b4_a05_e12",
                    },
                    {
                        "text": "Locked inside the hypnotic cadence, Nayla whispers a prayer meant for Siaynoq, proving she has fused Siona's coming treachery with the sacrament of her own martyrdom.",
                        "next": "b4_a05_e11",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e03",
        "title": "The Rebel's Blade and the Ghola's Doubt",
        "prose": (
            "Beneath the moss-slicked irrigation vaults of Tuono, rain drips through bronze grates onto a limestone slab spread with stolen Royal Road schedules. "
            "Siona taps a charcoal circle over Onn Plaza while Duncan fingers the pommel of his short-blade, wrestling with three thousand years of Atreides conditioning that still rebels against striking his own Lord. "
            "Above the archway, the low hum of your unannounced suspensor cart halts their breath as shadows lengthen down the damp stone stairs."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Descend the ramp unescorted and ask Siona calmly what she intends to build once the Tyrant falls.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Caught without guards between you, Siona lifts her chin and declares that anything wild and mortal beats your embalmed peace, while Duncan's hand relaxes slightly in startled respect.",
                        "next": "b4_a05_e11",
                    },
                    {
                        "text": "Siona sweeps the parchment itineraries into a brazier before you can read a line, snarling that your philosophical riddles are simply another cage designed to stall real bloodshed.",
                        "next": "b4_a05_e12",
                    },
                    {
                        "text": "Though Siona spits defiance, Duncan watches your unprotected flanks with sharp calculation, silently noticing that you deliberately gave him a clear killing angle he lacked the will to take.",
                        "next": "b4_a05_e13",
                    },
                ],
            },
            {
                "text": "Signal your Fish Speaker column to ring the upper cistern exits without breaching the cellar door.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The rhythmic thud of boots overhead forces Duncan and Siona shoulder to shoulder in the dark, forging their hesitant alliance into hardened steel under the pressure of encirclement.",
                        "next": "b4_a05_e12",
                    },
                    {
                        "text": "Siona curses Duncan for leading imperial trackers to her cistern, igniting a bitter whisper-fight that nearly snaps their conspiracy before they discover a narrow drainage sluice.",
                        "next": "b4_a05_e13",
                    },
                    {
                        "text": "When your guards withdraw on a silent hand-cue minutes later, Duncan deduces the blockade was pure theater, deepening his dread that even their rebellion moves along rails you laid.",
                        "next": "b4_a05_e11",
                    },
                ],
            },
            {
                "text": "Remind Duncan of the dead gholas before him who chose blind rebellion and left nothing behind.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet invocation of older Duncans sobers the swordsman immediately; instead of charging recklessly, he begins asking Siona hard tactical questions about supply lines and survival after regicide.",
                        "next": "b4_a05_e13",
                    },
                    {
                        "text": "Duncan's jaw tightens until veins bulge along his neck, swearing aloud that he is neither a museum pet nor a broken copy, pushing him squarely into Siona's fiercest embrace.",
                        "next": "b4_a05_e11",
                    },
                    {
                        "text": "Siona notices how painfully your taunt pierces the ghola's pride, and quietly files away that exact emotional lever to steer Duncan whenever his Atreides loyalty threatens to resurface.",
                        "next": "b4_a05_e12",
                    },
                ],
            },
            {
                "text": "[MENTAT] Reconstruct their full ambush timeline from the charcoal smudges, damp footprints, and water-table margins on the slab.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Without oracle sight you trace their supply gap to the festival bridge schedule in three breaths, earning Duncan's grudging awe that a blindfold over prescience still leaves your intellect razor-keen.",
                        "next": "b4_a05_e11",
                    },
                    {
                        "text": "Your cold deduction rattles Siona into overturning the stone table, convinced that even her genetic invisibility cannot shield her rebels from three millennia of ruthless bureaucratic computation.",
                        "next": "b4_a05_e13",
                    },
                    {
                        "text": "One detail refuses to fit your matrix: a small silver seal pressed into the wax margin belongs neither to Siona nor Duncan, hinting that Ixian agents have been feeding them maps.",
                        "next": "b4_a05_e12",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e04",
        "title": "The Blind Spot in the Spice Mist",
        "prose": (
            "Above the cedar terraces overlooking the Sareer wall, evening mist smells faintly of ozone and crushed melange. "
            "You sink half an inch deeper into the velvet cradle of the royal cart and open the vast shimmering loom of prescience across ten thousand worlds. "
            "Every Guild Navigator, every Bene Gesserit schemer, every grain shipment gleams like cut crystal—except one ragged, luminous tear below the ridge where Siona walks beside Duncan, radiating total prophetic silence. "
            "Hwi Noree watches your serene tears from the colonnade."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Golden_Path",
        "power": "Power_Prescience",
        "npc": "char_siona",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Savor the blankness around Siona without probing its borders, welcoming the first true surprise in thirty-five centuries.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Release washes through your colossal frame like desert rain; Hwi steps forward gently to clasp your gray hand, sensing that Siona's unseen shadow has restored a shard of your humanity.",
                        "next": "b4_a05_e12",
                    },
                    {
                        "text": "Yet surrendering the vision stirs the territorial Worm beneath your ribs, sending a violent ripple along your sandtrout hide that forces Hwi to step back in sudden breathless dread.",
                        "next": "b4_a05_e13",
                    },
                    {
                        "text": "In the quiet after releasing the trance, you realize Siona's invisibility now cloaks not only Duncan beside her, but also the approaching ripples of an unrelated Tleilaxu strike.",
                        "next": "b4_a05_e14",
                    },
                ],
            },
            {
                "text": "Map the exact silhouette of the void by tracking every guard, bird, and dust-mote displaced around its rim.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Negative-space calculation reveals Siona and Duncan descending toward Onn's festival cisterns, proving your survival still holds until the exact hour you choose to release the leash.",
                        "next": "b4_a05_e13",
                    },
                    {
                        "text": "Hwi watches your narrowed sapphire gaze with aching sorrow, whispering that a god who measures even his own blind spots may never truly allow himself to rest.",
                        "next": "b4_a05_e14",
                    },
                    {
                        "text": "The perimeter shadows show a double distortion near the cedar gate: someone else inside Onn carries mechanical Ixian shielding that mimics Siona's genetic void at shorter range.",
                        "next": "b4_a05_e12",
                    },
                ],
            },
            {
                "text": "Explain softly to Hwi why Siona's unseen hatred is the dearest gift your breeding program ever forged.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi's dark eyes brim with bewildered tenderness as she grasps that you endure endless loathing solely so humanity can scatter beyond any future oracle's hunter-seekers.",
                        "next": "b4_a05_e14",
                    },
                    {
                        "text": "Hwi shakes her head softly, unable to reconcile your lyrical love for unborn trillions with the cruel loneliness you inflict on Siona, Moneo, and every Duncan you awaken.",
                        "next": "b4_a05_e12",
                    },
                    {
                        "text": "As Hwi listens, a faint flicker of recognition crosses her face, betraying that Malky once lectured her in the Ixian no-globe about this exact Atreides paradox.",
                        "next": "b4_a05_e13",
                    },
                ],
            },
            {
                "text": "[PRESCIENCE] Cast the spice-trance outward past Siona's void to verify whether Kralizec's hunter-seekers still vanish in her wake.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Far down the centuries, silver-black hunter-machines sweep empty planets and turn away baffled wherever Siona's bloodline scatters, confirming your long agony has finally broken humanity's extinction trap.",
                        "next": "b4_a05_e12",
                    },
                    {
                        "text": "The long vista burns across your optic nerves with blinding metallic glare; one jagged branch still ends in ash unless Siona binds her blood to a warrior's endurance.",
                        "next": "b4_a05_e14",
                    },
                    {
                        "text": "At the nearest edge of the vision, a sudden smear of pale Tleilaxu smoke blots out Onn Plaza, warning that foreign knives mean to interrupt Siona's destiny prematurely.",
                        "next": "b4_a05_e13",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e05",
        "title": "Nayla's Kneeling Ordeal",
        "prose": (
            "\"Obedience without comprehension is the sharpest bayonet in any empire, and the most dangerous to the hand that holds its hilt.\" "
            "—from The Fish Speaker Litany of Obedience. "
            "Inside an abandoned Museum Fremen windtrap south of Tuono, dust motes swirl through cracked louvers as Nayla drops to both knees before Siona Atreides. "
            "She lays her silver Fish Speaker baton and lasgun power-pack across Siona's scuffed boots. "
            "From the outer alcove, Moneo watches his daughter's face tighten between revulsion and stunned calculation as she tests your unimaginable command."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Voice",
        "npc": "char_siona",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Let Siona strip Nayla of insignia and humiliate her without sending a single word of restraint.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Nayla absorbs every harsh insult with radiant, unblinking stillness until Siona stops shouting, chilled and convinced at last that the fanatic will carry out even an impossible strike.",
                        "next": "b4_a05_e13",
                    },
                    {
                        "text": "Disgusted by Nayla's slavish rapture, Siona kicks the silver baton into the dry catchment basin, swearing she will never command a creature emptied of human dignity by your worship.",
                        "next": "b4_a05_e14",
                    },
                    {
                        "text": "Moneo grips the sandstone doorframe as he witnesses Nayla smiling faintly through a split lip, realizing his daughter has just been handed a weapon far too eager to fire.",
                        "next": "b4_a05_e15",
                    },
                ],
            },
            {
                "text": "Have Moneo quietly remind Siona that Nayla answers directly to the Citadel armory and river patrols.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Practical rebellion overrides Siona's pride; she lifts Nayla's chin by the collar and begins demanding clearance codes for the Royal Road convoys heading toward Onn.",
                        "next": "b4_a05_e14",
                    },
                    {
                        "text": "Siona whirls on her father with bitter mockery, accusing Moneo of acting as the Worm's pander even while he pretends to care whether she lives through the week.",
                        "next": "b4_a05_e15",
                    },
                    {
                        "text": "Moneo's quiet phrasing lands with double gravity: while guiding Siona toward tactical power, he secretly slips her a folded wax key to his private river-bridge inspection logs.",
                        "next": "b4_a05_e13",
                    },
                ],
            },
            {
                "text": "Send a brief royal dispatch confirming Nayla's transfer under Siona's sole household authority.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Breaking the cinnamon-scented seal, Siona stares at your stark signature and feels a shiver of awe—understanding that whatever game you play, you mean her to wield lethal teeth.",
                        "next": "b4_a05_e15",
                    },
                    {
                        "text": "Siona crumples the parchment and suspects an elaborate trap designed to lure her entire rebel network into one room under Nayla's watchful Fish Speaker gaze.",
                        "next": "b4_a05_e13",
                    },
                    {
                        "text": "Nayla kisses the discarded seal before rising to stand behind Siona's shoulder, locking eyes with Moneo in silent agreement that neither of them will ever betray the secret.",
                        "next": "b4_a05_e14",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e06",
        "title": "Geometry of the Idaho Gorge",
        "prose": (
            "Across a scarred oak drafting table in the Citadel guardhouse, hydraulic elevation charts of the Idaho River canyon lie weighted with brass plumb-bobs. "
            "Duncan stands rigid beside the balustrade where you summoned him from Tuono, charcoal dust still smudged beneath his fingernails from measuring bridge-cable tensions with Siona. "
            "Below the cliff, river mist coils through lush reeds—water deep and swift enough to scald your sandtrout hide into lethal blue steam if a single suspension strand parted."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Ask Duncan lightly whether a swordsman prefers killing on flat festival stone or above rushing water.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan does not flinch; he meets your gaze evenly and answers that honorable soldiers strike wherever a tyrant leaves his armor thin, earning a soft rumble of approval from your throat.",
                        "next": "b4_a05_e14",
                    },
                    {
                        "text": "Your barbed taunt strips away Duncan's restraint; he snaps that an immortal worm mocking mortal bravery has forgotten what it costs to bleed for an oath.",
                        "next": "b4_a05_e15",
                    },
                    {
                        "text": "As Duncan turns back toward the stair, his eyes flick once to the barometer on the wall, calculating how storm moisture affects lasgun beam scatter across deep ravines.",
                        "next": "b4_a05_e16",
                    },
                ],
            },
            {
                "text": "Order the Royal Road engineers to inspect the canyon cables while leaving the Onn Plaza procession unchanged.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your measured precaution forces Duncan and Siona to recalculate their ambush schedule, sharpening their discipline as they realize careless improvisation will fail against Citadel logistics.",
                        "next": "b4_a05_e15",
                    },
                    {
                        "text": "Duncan bristles at your clinical calm, silently vowing to outthink every engineer on Rakis rather than let three thousand years of bureaucracy smother Siona's single clean chance.",
                        "next": "b4_a05_e16",
                    },
                    {
                        "text": "Unknown to the bridge inspectors, Nayla signs off on the structural tally herself—quietly copying the exact metallurgical weak point directly into Siona's encrypted notebook.",
                        "next": "b4_a05_e14",
                    },
                ],
            },
            {
                "text": "Confide in Duncan how deeply you still remember waterless Arrakis before rivers ever carved this gorge.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For one haunting minute the old Caladan friendship surfaces between you; Duncan lowers his clenched fists, reminded that a tragic, lonely Atreides still breathes inside the colossal Worm.",
                        "next": "b4_a05_e16",
                    },
                    {
                        "text": "Duncan hardens his jaw against your nostalgia, declaring that weeping over vanished dunes while choking ten thousand worlds in boredom is the cruelest hypocrisy of all.",
                        "next": "b4_a05_e14",
                    },
                    {
                        "text": "Your confession inadvertently confirms Duncan's deadliest hypothesis: water remains the one elemental terror that even four tons of sandtrout carapace cannot metabolize or endure.",
                        "next": "b4_a05_e15",
                    },
                ],
            },
            {
                "text": "[MENTAT] Deduce from Duncan's charcoal-stained knuckles and sight-line posture whether they plan to strike in Onn or Tuono.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Triangulating his wrist angle and the river-mist charts tells you Siona will wait beyond Onn for the Tuono road, freeing your immediate guard focus for outside Tleilaxu threats.",
                        "next": "b4_a05_e14",
                    },
                    {
                        "text": "Caught under your cool analytical gaze, Duncan deliberately smears the charcoal across his tunic and stalks out, furious at being read like a mechanical schematic.",
                        "next": "b4_a05_e16",
                    },
                    {
                        "text": "Your probability cascade flags a stark anomaly: Siona and Duncan are not striking Onn Plaza, meaning the covert arms traffic pouring into the Festival City belongs to another enemy entirely.",
                        "next": "b4_a05_e15",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e07",
        "title": "The Scent of Tleilaxu Wax",
        "prose": (
            "At the east sally port beneath the Citadel's basalt arch, two Fish Speaker sergeants kneel beside a dead spice-chandler dragged from a grain wagon. "
            "His palms are eerily smooth, bereft of dermal whorls, and a melted amber capsule clings inside his jaw smelling faintly of Tleilaxu preservative musk and bitter almond. "
            "Hwi Noree stands behind your royal cart with one hand pressed to her throat, sensing old venomous intrigue curling out of the Guild embassies ahead of the Onn visitation."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Fremen_Empire",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Order the body sealed silently and proceed to Onn Plaza so the Tleilaxu spring their trap on your ground.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet resolve settles the Fish Speaker officers immediately; keeping the procession intact will flush every hidden Face Dancer into daylight where your guards can purge them cleanly.",
                        "next": "b4_a05_e15",
                    },
                    {
                        "text": "Hwi pleads softly against riding straight into an ambush, trembling at the sight of the smooth-palmed corpse while the Guild liaison claims total ignorance behind veiled eyes.",
                        "next": "b4_a05_e16",
                    },
                    {
                        "text": "Allowing the convoy to roll forward plays directly into a deeper Ixian wager: somewhere beneath the Citadel, Malky has already bet that pride will pull you into Onn square.",
                        "next": "b4_a05_e09",
                    },
                ],
            },
            {
                "text": "Summon the Guild and Tleilaxu attachés to the sally port and threaten to cut their annual melange quota in half.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Mention of the spice chokehold drains every drop of blood from the Tleilaxu envoy's face; he stammers furious denials and secretly transmits a panic-abort signal toward Onn.",
                        "next": "b4_a05_e16",
                    },
                    {
                        "text": "The shrunken Tleilaxu Master bows with oily insolence, insinuating that rogue Face Dancers bought by Ixian gold cannot be billed against Bene Tleilaxu spice allotments.",
                        "next": "b4_a05_e09",
                    },
                    {
                        "text": "Watching the envoy's tiny smile, Hwi whispers a horrified realization—that the Tleilaxu no longer fear spice starvation as keenly as they once did, hinting at hidden tank experiments.",
                        "next": "b4_a05_e15",
                    },
                ],
            },
            {
                "text": "Shield Hwi from the autopsy slab and ask whether she recognizes the faint Ixian lacquer on the corpse's ring.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears shine along Hwi's lashes as she identifies the black-enamel guild mark of her uncle Malky's diplomatic couriers, swearing she knew nothing of any assassin compact.",
                        "next": "b4_a05_e09",
                    },
                    {
                        "text": "Hwi recoils as though struck, hurt that even for a breath you wondered whether her gentleness was merely a veil drawn over Ixian and Tleilaxu murder.",
                        "next": "b4_a05_e15",
                    },
                    {
                        "text": "Her genuine anguish confirms her innocence, yet the ring's lacquer carries a subtle micro-etched code linking the Onn Face Dancers directly to Malky's old embassy retinue.",
                        "next": "b4_a05_e16",
                    },
                ],
            },
            {
                "text": "[MENTAT] Trace the capsule's enzymatic decay rate and wagon wheel mud to calculate how many mimics already entered Onn.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Within seconds you reconstruct a forty-member Face Dancer cell dispersed across Onn's melon stalls and banner crews, letting you quietly reposition veteran Fish Speakers before sunrise.",
                        "next": "b4_a05_e15",
                    },
                    {
                        "text": "The forensic tally alarms the Fish Speaker commanders so sharply that their tightened security sweeps risk tipping off the mimics before you can capture a single Master alive.",
                        "next": "b4_a05_e09",
                    },
                    {
                        "text": "A chilling secondary variable clicks into place: the capsule's enzyme belongs to a newer Tleilaxu strain capable of absorbing muscle memories from slaughtered palace staff.",
                        "next": "b4_a05_e16",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e08",
        "title": "Water-Oath Beneath the Festival Arches",
        "prose": (
            "Midnight rain drum-taps across the bronze awnings of Onn while far beneath the market pavement, Duncan and Siona touch thumbs wet with contraband Sareer dew. "
            "No ritual priest witnesses their vow—only the damp stone cellar and the fierce clarity of two Atreides heirs swearing to break an immortal peace before stagnation kills the species. "
            "In the vaulted royal chamber directly above the arches, your sensitive ears catch the faint metallic scrape of a drawn crysknife sealing their pact."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Tap your segmented tail once against the marble flagstones so they know you heard—and did not call the guard.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Below the floor, silence stretches taut as bowstring before Duncan gives a quiet, grim laugh—understanding that the ancient Atreides inside the Worm is daring him to prove worthy.",
                        "next": "b4_a05_e16",
                    },
                    {
                        "text": "Siona extinguishes the oil wick in a single furious breath and drags Duncan toward the sewer tunnel, enraged that you treat their sacred water-oath like a parlor game.",
                        "next": "b4_a05_e09",
                    },
                    {
                        "text": "The resonant thud shakes mortar dust onto their parchment map, unintentionally masking the softer footsteps of two Tleilaxu scouts eavesdropping along the neighboring drainage gallery.",
                        "next": "b4_a05_e10",
                    },
                ],
            },
            {
                "text": "Summon Duncan upstairs at midnight on the pretext of reviewing tomorrow's Fish Speaker perimeter in Onn Plaza.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan climbs the stairs composed and dry-handed, dutifully checking plaza firing lanes while concealing the fierce fire of his fresh oath behind impeccable Atreides manners.",
                        "next": "b4_a05_e09",
                    },
                    {
                        "text": "Interrupting their rite stings Duncan's pride raw; he answers your tactical questions in clipped monosyllables, staring straight at your vulnerable human face rather than the armored dais.",
                        "next": "b4_a05_e10",
                    },
                    {
                        "text": "Pulling Duncan upward leaves Siona alone in the damp arch long enough for Nayla to slip through the grate with an unmarked crate of Citadel-grade lasguns.",
                        "next": "b4_a05_e16",
                    },
                ],
            },
            {
                "text": "Let the ancient Fremen water-oath stand unbroken in silence, honoring the desert blood pulsing in them both.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Inside Other Memory, Stilgar and Chani murmur fierce approval as the old desert cadence rings true once more, binding Siona's invisible future to Duncan's unbending loyalty.",
                        "next": "b4_a05_e10",
                    },
                    {
                        "text": "Leaving them wholly unchecked emboldens Siona to demand immediate action in Onn Plaza tomorrow, forcing Duncan to argue fiercely against rushing headlong into imperial crossfire.",
                        "next": "b4_a05_e16",
                    },
                    {
                        "text": "As you listen in dark reverence, you realize this water-oath is the first covenant since Muad'Dib's time sworn without a trace of superstitious priestcraft.",
                        "next": "b4_a05_e09",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Gauge the rhythmic cadence of their footsteps and breathing through the floor stones to verify their combat unity.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Their balanced weight-shifts and hushed synchronization match the finest Fedaykin pairs of lost Arrakis, assuring you that when tomorrow's storm breaks they will not scatter like amateurs.",
                        "next": "b4_a05_e16",
                    },
                    {
                        "text": "The acoustic strain wakes a sharper predatory restlessness inside your sandtrout hide, reminding you how narrow the ridge remains between testing your killers and reflexively crushing them.",
                        "next": "b4_a05_e10",
                    },
                    {
                        "text": "Beneath their measured steps, your hypersensitive balance catches a third, heavier stride approaching the cellar door—not Fish Speaker leather, but the soft-soled creep of a Tleilaxu stalker.",
                        "next": "b4_a05_e09",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e09",
        "title": "Cinnamon Banners of Onn Plaza",
        "prose": (
            "\"A Festival City exists so empires may mistake spectacle for stability while knives sharpen behind the tapestries.\" "
            "—from The Festival Chronicles of Onn. "
            "Morning sun blazes off the wet porphyry pavement of Onn Plaza as tens of thousands of pilgrims, Guild factors, Bene Gesserit delegates, and scarlet-plumed Museum Fremen throng beneath cinnamon banners. "
            "Your great Ixian suspensor cart glides down the marble processional ramp, flanked by emerald Fish Speaker lances while Moneo scans every bronze balcony with tight, sweating vigilance."
        ),
        "axis": "Fremen_Empire",
        "alt_axis": "Golden_Path",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Slow the royal cart to a deliberate ceremonial crawl so every hidden Tleilaxu lookout commits to position.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your serene pacing radiates effortless imperial authority, luring concealed spotters along the awning ropes to exchange unmistakable finger-codes that Moneo's hawk-eyed officers quietly mark.",
                        "next": "b4_a05_e17",
                    },
                    {
                        "text": "The agonizing crawl tightens Moneo's shoulders until his knuckles crack on the cart rail, muttering that granting assassins extra aiming seconds invites catastrophe in a packed square.",
                        "next": "b4_a05_e18",
                    },
                    {
                        "text": "From the Ixian embassy balcony overhead, a smiling attaché taps a silver cane twice—confirming that Malky's faction expected your slow pageant and timed the plaza crowd accordingly.",
                        "next": "b4_a05_e19",
                    },
                ],
            },
            {
                "text": "Command the Fish Speaker vanguard to open a wider defensive ring around the embassy steps and Hwi's litter.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Emerald spears fan cleanly across the porphyry steps, creating a disciplined fire-break around Hwi's veiled litter before the surrounding pilgrims realize danger is breathing beside them.",
                        "next": "b4_a05_e18",
                    },
                    {
                        "text": "Shoving the chanting crowd backward ignites panicked shoving near the Guild pavilion, giving agile shapeshifters extra cover to slip closer inside the swirling dust.",
                        "next": "b4_a05_e19",
                    },
                    {
                        "text": "As the phalanx widens, you notice two rear-rank troopers lag half a cadence behind the Fish Speaker drill—counterfeit uniforms already folded inside your own protective ring.",
                        "next": "b4_a05_e17",
                    },
                ],
            },
            {
                "text": "Address the roaring plaza in ancient Fremen liturgical cadence to measure whose cheers ring hollow.",
                "axis": "Fremen_Empire",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "True pilgrims drop to their knees weeping at the desert chant, leaving three dozen stiff-backed strangers standing half a breath late like stones jutting from a receding tide.",
                        "next": "b4_a05_e19",
                    },
                    {
                        "text": "The Museum Fremen drummers roar so loudly in ecstatic reply that their brass horns drown out the faint high-pitched signal whistle rising from the Tleilaxu booth.",
                        "next": "b4_a05_e17",
                    },
                    {
                        "text": "Siona watches from a shadowed archway above the square, her lip curling at the ecstatic crowd while noting with sharp unease that strangers in the marketplace are ignoring your hymn completely.",
                        "next": "b4_a05_e18",
                    },
                ],
            },
            {
                "text": "[MENTAT] Map acoustic dead zones, rooftop sightlines, and pilgrim density pockets to pinpoint the ambush center before it springs.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your instantaneous geometry flags a wedge of fruit-carts and banner-poles converging thirty paces ahead of the royal plinth, allowing Moneo to pivot the suspensor prow before the first dart flies.",
                        "next": "b4_a05_e17",
                    },
                    {
                        "text": "Even as your computation locks onto the melon-cart wedge, a Guild transport skiff drops unexpectedly low across the rooftop sun-sails, scrambling half the visual markers across the square.",
                        "next": "b4_a05_e19",
                    },
                    {
                        "text": "The density map exposes a disturbing symmetry: the assassins are funneling panic toward the Ixian portico rather than your cart alone, intending to trap Hwi inside the crossfire.",
                        "next": "b4_a05_e18",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e10",
        "title": "Three Identical Blinks in the Crowd",
        "prose": (
            "Midway across the sun-baked basalt of Onn Plaza, a strange mechanical hush flickers through the nearest colonnade. "
            "Three spice-melon vendors and a Fish Speaker pennant-bearer blink at the exact same split-second, their necks cocking two degrees left as though pulled by one invisible thread. "
            "Duncan freezes beside the left wheel of your royal cart, his hand dropping smoothly to his hilt as Tleilaxu pheromone scent cuts sharply through the festival incense."
        ),
        "axis": "Prescience_Humility",
        "alt_axis": "Bene_Gesserit_Autonomy",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Point Duncan directly at the pennant-bearer and unleash him before the mimics receive their attack chord.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan explodes across the flagstones with terrifying Ginaz speed, severing the disguised signal-caller's vocal whistle before a full chorus of Face Dancers can coordinate their lunge.",
                        "next": "b4_a05_e18",
                    },
                    {
                        "text": "Seeing Duncan spring early, the melon-vendors kick over their crates in a blinding storm of dust and poisoned dart-cylinders, turning the peaceful center aisle into instant bedlam.",
                        "next": "b4_a05_e19",
                    },
                    {
                        "text": "Even while risking his neck to guard your flank, Duncan meets your eyes over a fallen mimic with fierce irony—reminding you that only an Atreides gets to choose your death.",
                        "next": "b4_a05_e20",
                    },
                ],
            },
            {
                "text": "Pitch a single discordant harmonic downward into the plaza to disrupt the Tleilaxu conditioning cadence.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your low bone-vibrating tone jolts the nearest Face Dancers out of synchronized mimicry; two stagger clutching their temples as borrowed faces slip momentarily into pale gray putty.",
                        "next": "b4_a05_e19",
                    },
                    {
                        "text": "The older Tleilaxu pack-leaders resist the disruption with chilling blank-eyed calm, snapping their jaws open to loose a keening counter-whistle that wakes forty hidden killers at once.",
                        "next": "b4_a05_e20",
                    },
                    {
                        "text": "Your harmonic catches an unexpected echo from the Bene Gesserit delegation bench, revealing that the Sisterhood's own observers already recognized the Tleilaxu infiltration and chose to watch.",
                        "next": "b4_a05_e18",
                    },
                ],
            },
            {
                "text": "Tilt the armored suspensor shield outward to shelter nearby pilgrims and bait the killers toward your flanks.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Drawing their poison fire onto your impervious sandtrout carapace saves two dozen weeping pilgrims while trapping the forward assassin wedge within Fish Speaker spear reach.",
                        "next": "b4_a05_e20",
                    },
                    {
                        "text": "Exposing your flank tempts a hidden las-cutter from the upper colonnade to rake across your suspensor deck, forcing Duncan to tackle a screaming acolyte out of the beam.",
                        "next": "b4_a05_e18",
                    },
                    {
                        "text": "As the first darts ricochet off your chest plates, you spot Malky's unmistakable black-and-silver livery sleeve retreating briskly behind a shuttered spice merchant's lattice.",
                        "next": "b4_a05_e19",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Track the micro-contractions along every mimic's throat and palms to sever their swarm commander first.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Your hyper-tuned combat sight singles out a bent bread-seller whose shoulder-blades guide the entire pack; one whipped Fish Speaker javelin drops him before the main pincer closes.",
                        "next": "b4_a05_e18",
                    },
                    {
                        "text": "Dropping the apparent lead mimic triggers a chilling surprise: the upgraded Face Dancers split seamlessly into autonomous hunting pairs that no longer require a central Master's cue.",
                        "next": "b4_a05_e20",
                    },
                    {
                        "text": "In the fraction of a heartbeat before his neck snaps, the bread-seller's muscles twitch in Duncan Idaho's own childhood fencing rhythm—proof the Tleilaxu have been studying your gholas.",
                        "next": "b4_a05_e19",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e11",
        "title": "The Cartilage Swarm Breaks Cover",
        "prose": (
            "A shrill silver whistle splits the golden air of Onn Plaza and pandemonium erupts across every quadrant. "
            "Dozens of festival merchants, drummers, and veiled mendicants rip off loose robes as their borrowed faces ripple like wet clay into flat, expressionless hunter masks. "
            "Slow-pellet stunners, poisoned needle-guns, and short ceramic blades flash through drifting cinnamon dust while Duncan vaults across the fallen incense braziers to meet the screaming wave head-on."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Drive the heavy armored cart directly into the densest Tleilaxu wedge to crush their formation.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your multi-ton prow scatters the shapeshifter line like dry chaff across the porphyry, opening a wide corridor where Fish Speaker shields lock together and reclaim the square.",
                        "next": "b4_a05_e19",
                    },
                    {
                        "text": "Agile mimics leap straight onto the rolling hood with curved poison knives, forcing Duncan to sprint up the sloped deck and hack them clear inches from your face.",
                        "next": "b4_a05_e20",
                    },
                    {
                        "text": "Crushing the vanguard reveals a horrifying discipline: the fallen Face Dancers die without a single cry of pain, their pale eyes fixed past your cart toward Hwi's terrace.",
                        "next": "b4_a05_e21",
                    },
                ],
            },
            {
                "text": "Command your Fish Speakers to form a tight turtle-ring and fight purely defensively to spare panicked civilians.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Disciplined emerald ranks pivot cleanly around screaming pilgrims, turning back repeated Face Dancer rushes while cutting the civilian death toll to a fraction of what chaos threatened.",
                        "next": "b4_a05_e20",
                    },
                    {
                        "text": "Holding static ground invites three disguised stunner teams on the upper gallery to rain crossfire down on your guards until Siona's rebel sharpshooters unexpectedly silence the balcony.",
                        "next": "b4_a05_e21",
                    },
                    {
                        "text": "Amid the defensive crush, one shapeshifter sheds his robe to wear the exact face of a slain Fish Speaker corporal, nearly slipping inside your inner shield-wall undetected.",
                        "next": "b4_a05_e19",
                    },
                ],
            },
            {
                "text": "Signal Duncan to anchor the western colonnade so no shapeshifter breaks through toward the Ixian embassy.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan catches your gesture mid-parry and pivots toward the marble archway, his twin blades weaving a silver barrier that stops seven leaping killers cold on the steps.",
                        "next": "b4_a05_e21",
                    },
                    {
                        "text": "Diverting Duncan westward leaves your right suspensor strut briefly exposed to a suicide mimic carrying a thermal charge, which Moneo barely deflects with a broken lance shaft.",
                        "next": "b4_a05_e19",
                    },
                    {
                        "text": "Defending the Ixian porch puts Duncan face-to-face with Hwi Noree's terrified eyes—sowing a sudden fierce tenderness between them that no Tleilaxu blade could ever foresee.",
                        "next": "b4_a05_e20",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Whip your massive segmented coils across the dais rim to shatter three lunging needle-gunners mid-air.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "With blinding prana-bindu precision beneath four tons of living armor, your sudden sweep snaps three airborne assassins cleanly against the bronze plinth without bruising a single bystander.",
                        "next": "b4_a05_e19",
                    },
                    {
                        "text": "The raw prehistoric violence of your strike sends even veteran Fish Speakers dropping back in awestruck terror, reminding the plaza how thin the veneer remains over Shai-Hulud.",
                        "next": "b4_a05_e21",
                    },
                    {
                        "text": "Pinned beneath your recoil, one broken Face Dancer grins through shattered teeth and whispers Malky's name, proving this swarm expected you to reveal the Worm's full fury.",
                        "next": "b4_a05_e20",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e12",
        "title": "The Worm Rears on Basalt",
        "prose": (
            "A hail of poisoned Tleilaxu darts pings like sleet off your translucent sandtrout ribs, stinging only the ancient beast coiled beneath your Atreides mind. "
            "Heat floods your blood; the ancestral voices scatter in sudden alarm as your seven-meter bulk arches high off the scorched suspensor cradle, casting a primordial shadow across Onn Plaza. "
            "Every screaming pilgrim freezes under the sudden smell of dry desert lightning while Siona watches from the north arcade, gripping her rifle with white knuckles."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_siona",
        "options": [
            {
                "text": "Master the surging Worm through Harum's ancient inner discipline and unleash a surgical Voice command instead of blind rampage.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Pulling the prehistoric rage back behind iron self-sovereignty, you drop one thunderous syllable that locks the nearest assassins rigid while sparing the kneeling crowd from slaughter.",
                        "next": "b4_a05_e20",
                    },
                    {
                        "text": "Holding the Worm back costs a split-second of trembling strain; two agile Face Dancers exploit the hesitation to scale the banner ropes and hurl incendiary spice-pots onto your dais.",
                        "next": "b4_a05_e21",
                    },
                    {
                        "text": "From the shadowed colonnade, Siona witnesses the agonizing human discipline required to cage the monster inside you—and hates you slightly less, which frightens her far more.",
                        "next": "b4_a05_e22",
                    },
                ],
            },
            {
                "text": "Release half the Worm's terrifying roar across the plaza to break the Face Dancers' morale in a single crushing wave.",
                "axis": "Ancestral_Self",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The prehistoric bellow shatters gallery glass and sends half the Tleilaxu swarm reeling backward with bleeding ears, allowing Fish Speaker lances to close the square in seconds.",
                        "next": "b4_a05_e21",
                    },
                    {
                        "text": "Your unleashed roar terrifies even loyal citizens into a crushing stampede toward the bronze gates, leaving Moneo desperately shouting orders to stop Fish Speakers from trampling the fallen.",
                        "next": "b4_a05_e22",
                    },
                    {
                        "text": "Watching the monstrous spectacle unfold across the basalt, Siona whispers fiercely to Duncan that no sane universe can breathe beneath a god who turns into Shai-Hulud when pricked.",
                        "next": "b4_a05_e20",
                    },
                ],
            },
            {
                "text": "Drop low onto the basalt stones and draw the last leaping killers away from the terrified Guild and Bene Gesserit stands.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your colossal flank shields the shaken envoy booths from stray las-fire, leaving both Guild Steersmen and Reverend Mothers indebted to the very Tyrant they came to conspire against.",
                        "next": "b4_a05_e22",
                    },
                    {
                        "text": "Sliding off the suspensor frame scrapes raw grit across your vulnerable ventral plates, stinging with old desert fire as a wounded mimic slashes wildly at your human cowl.",
                        "next": "b4_a05_e20",
                    },
                    {
                        "text": "While you shield the visiting houses, a Bene Gesserit Truthsayer quietly records the exact delay in your recovery—evidence the Sisterhood will later trade for Ixian secrets.",
                        "next": "b4_a05_e21",
                    },
                ],
            },
            {
                "text": "[VOICE] Layer three millennia of harmonic compulsion into a single resonant command that strips every mimic's weapon hand.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "An impossible chord of male, female, and ancestral timber rolls across Onn Plaza; nineteen Face Dancers drop their poisoned knives simultaneously as Tleilaxu neural conditioning snaps under your pitch.",
                        "next": "b4_a05_e20",
                    },
                    {
                        "text": "Three elite, deep-conditioned mimics resist the vocal wave with bleeding nostrils and charge straight into the chord, forcing you to slam them down with brute tail momentum.",
                        "next": "b4_a05_e22",
                    },
                    {
                        "text": "Siona claps both hands over her ears yet remains startlingly upright under the sonic tide, proving her bloodline carries partial immunity not only to prescience but to imperial compulsion.",
                        "next": "b4_a05_e21",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e13",
        "title": "Steel Beside the Traitor's Shadow",
        "prose": (
            "\"Never mistake an assassin's rescue for loyalty; proud rebels guard a tyrant only when they refuse to let dirtier hands steal their kill.\" "
            "—from Duncan Idaho's Guard Reports. "
            "Beneath the shattered mosaic arches of the north colonnade, Duncan spins between collapsing spice-stalls, twin short-blades flashing against five upgraded Face Dancers whose fluid cartilage mimics his own Ginaz parries. "
            "From the balcony above, Siona drops two flanking killers with crisp rebel fire—an eerie truce forged in gunpowder smoke while your royal cart pivots to clear the arcade."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Weirding",
        "npc": "char_duncan",
        "ally": "char_siona",
        "options": [
            {
                "text": "Salute Duncan and Siona openly across the smoke and leave the north arcade entirely in their hands.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Duncan answers your salute with a fierce half-grin and drives the remaining mimics into Siona's crossfire, proving that Atreides blood still fights sharpest when trusted without chains.",
                        "next": "b4_a05_e21",
                    },
                    {
                        "text": "Siona snarls downward from the rail and fires a warning bolt inches from a fallen banner, furious that you turned her reluctant defense of Duncan into public imperial theater.",
                        "next": "b4_a05_e22",
                    },
                    {
                        "text": "Watching them clear the gallery in seamless silence, Moneo mutters beneath his breath that the day those two turn that exact discipline against your cart, no Fish Speaker will stop them.",
                        "next": "b4_a05_e23",
                    },
                ],
            },
            {
                "text": "Dispatch a Fish Speaker wedge into the arcade to capture at least one upgraded mimic alive beside Duncan.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your armored lancers trap two stumbling shapeshifters against the carved plinth, allowing Duncan to knock a ceramic dagger free before the Tleilaxu killer can bite his poison ampule.",
                        "next": "b4_a05_e22",
                    },
                    {
                        "text": "The charging Fish Speakers crowd Duncan's tight sword arc, nearly costing him a sliced ribs-guard while Siona vanishes upward through the service vents before patrols can spot her.",
                        "next": "b4_a05_e23",
                    },
                    {
                        "text": "As the surviving mimic collapses in emerald nets, his face briefly flickers through Duncan's own features—a grotesque Tleilaxu mockery suggesting newer tanks carry harvested Atreides impressions.",
                        "next": "b4_a05_e21",
                    },
                ],
            },
            {
                "text": "Call out across the colonnade that Tleilaxu mimicry lacks soul because stolen reflexes never carry mortal choice.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your resonant insight strikes home; Duncan immediately breaks his textbook Ginaz cadence into ragged street-brawler feints that baffle the copying mimics and leave three dead on the tiles.",
                        "next": "b4_a05_e23",
                    },
                    {
                        "text": "Duncan barks back over clashing steel that lecturing a bleeding man about souls while rolling on Ixian suspensors is peak royal arrogance, though he still adjusts his blade rhythm.",
                        "next": "b4_a05_e21",
                    },
                    {
                        "text": "Siona pauses on the balcony stair to stare down at the blank-eyed corpses, shaken to realize your mockery of hollow obedience mirrors her own loathing of Fish Speaker fanaticism.",
                        "next": "b4_a05_e22",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e14",
        "title": "The Counterfeit Majordomo",
        "prose": (
            "Beneath the shadowed porphyry columns of the Ixian embassy porch, drifting cinnamon smoke wraps Hwi Noree against a locked bronze door. "
            "Two identical figures in Moneo's gray-and-gold majordomo tunic sprint out of the haze from opposite alleys, each shouting Hwi's name in the exact reedy cadence of your lifelong servant. "
            "One clutches a folded ceremonial parasol; the other hides a thin black chaumurky needle along his wrist, eyes gleaming with glassy Tleilaxu stillness."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_hwi",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Bark a private Citadel kitchen riddle that only the true Moneo who served you for sixty years could answer.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The left Moneo instantly mutters the name of your dry-spice cellar in Sietch Tabr while the right hesitates half a beat, exposing himself to an emerald Fish Speaker pike.",
                        "next": "b4_a05_e22",
                    },
                    {
                        "text": "Shockingly, the counterfeit Majordomo answers almost closely enough to stall your guards, forcing the real Moneo to tackle his own mirrored face across the steps to shield Hwi.",
                        "next": "b4_a05_e23",
                    },
                    {
                        "text": "As the dying Face Dancer melts into gray clay at Hwi's hem, she weeps silently—realizing the Tleilaxu studied Moneo's intimate household habits through leaks inside the Ixian embassy.",
                        "next": "b4_a05_e24",
                    },
                ],
            },
            {
                "text": "Order your suspensor escort to throw an immediate stun-barrage across both runners before either touches Hwi.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The blue stun-arc drops both men cleanly on the porphyry terrace, leaving Hwi wholly untouched while medics verify the true Moneo's pulse and bind the unconscious shapeshifter in chains.",
                        "next": "b4_a05_e23",
                    },
                    {
                        "text": "Hwi cries out in distress as the real Moneo slams painfully onto the marble steps, rebuking your ruthless reflex even though it saved her throat from a poisoned chaumurky blade.",
                        "next": "b4_a05_e24",
                    },
                    {
                        "text": "Lying stunned beside his gray twin, Moneo stares up at your towering bulk with bruised dignity—silently remembering how expendable even six decades of devotion become near Hwi.",
                        "next": "b4_a05_e22",
                    },
                ],
            },
            {
                "text": "Trust Hwi's preternatural Ixian empathy and tell her calmly to step toward the man whose fear feels real.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Without hesitation Hwi moves behind the breathless older man whose hands tremble with honest mortal dread, unmasking the calm-eyed impostor an instant before Duncan's blade cuts him down.",
                        "next": "b4_a05_e24",
                    },
                    {
                        "text": "Terrified by the cruel test, Hwi freezes midway between the identical faces until Moneo screams her name rawly, breaking the mimic's smooth posture just enough for Fish Speakers to strike.",
                        "next": "b4_a05_e22",
                    },
                    {
                        "text": "Her uncanny ability to read human terror straight through a perfected Tleilaxu disguise leaves even Moneo chilled, confirming how devastatingly Ix calibrated Hwi's emotional sensitivity.",
                        "next": "b4_a05_e23",
                    },
                ],
            },
            {
                "text": "[MENTAT] Spot the missing arthritic hitch in the counterfeit's left knee and mark him for instant lethal neutralization.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The impostor copied Moneo's gray hair and voice yet forgot the damp-weather stiffness from his forty-year-old desert injury; a single directed las-bolt drops the killer cleanly mid-stride.",
                        "next": "b4_a05_e22",
                    },
                    {
                        "text": "Caught mid-lunge by your cold precision, the Face Dancer twists as he falls and hurls the black needle wide, gouging a smoking scar into the porphyry inches beside Hwi's cheek.",
                        "next": "b4_a05_e24",
                    },
                    {
                        "text": "Kneeling beside the melting corpse, Moneo looks up in quiet awe—struck that even inside four tons of ancient Worm you still noticed the small ache in his aging knee.",
                        "next": "b4_a05_e23",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e15",
        "title": "Nayla's Unblinking Judgment",
        "prose": (
            "Near the broken fountain at the eastern edge of Onn Plaza, two elite Face Dancers wearing stolen emerald tunics vault the low granite wall straight toward Siona's unprotected flank. "
            "Before Duncan can turn, Nayla intercepts them in a brutal, silent flurry of elbows and ceram-steel, breaking both necks against the marble rim. "
            "Wiping dark blood from her jaw, the Fish Speaker ignores your looming royal cart completely and snaps to rigid attention facing Siona alone, awaiting permission to move."
        ),
        "axis": "Jihad_Restraint",
        "alt_axis": "Golden_Path",
        "power": "Power_Voice",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Keep total silence from the royal dais so Siona feels the chilling finality of Nayla's transferred allegiance.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona stares from Nayla's blank devotional eyes up to your immobile golden cowl, realizing with cold certainty that you truly handed her an unswerving killer who answers no other call.",
                        "next": "b4_a05_e23",
                    },
                    {
                        "text": "Duncan steps angrily between Siona and the blood-splattered Fish Speaker, warning in a low growl that a weapon forged by blind worship cuts both ways when madness strikes.",
                        "next": "b4_a05_e24",
                    },
                    {
                        "text": "Several surviving Fish Speaker captains witness Nayla's pointed refusal to salute your cart and murmur in troubled awe, assuming Siona now bears an unspoken sacred commission.",
                        "next": "b4_a05_e17",
                    },
                ],
            },
            {
                "text": "Test Nayla publicly by calling her name from the plinth and commanding her to return to your escort line.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Tears stream down Nayla's stony cheeks as she disobeys your open summons until Siona nods once—proving to every rebel eye that your private crypt oath outranks imperial pageantry.",
                        "next": "b4_a05_e24",
                    },
                    {
                        "text": "The cruel public tug-of-war leaves Nayla trembling violently on the fountain steps while Siona furiously orders her to step aside, disgusted by the spiritual torment you inflict.",
                        "next": "b4_a05_e17",
                    },
                    {
                        "text": "Watching a Fish Speaker defy the God Emperor's spoken voice on Siona's behalf chills Duncan to the bone, convincing him that your entire reign is orchestrating its own grand sacrifice.",
                        "next": "b4_a05_e23",
                    },
                ],
            },
            {
                "text": "Praise Nayla's speed aloud and remind Siona that survival on Rakis belongs to those who use every blade offered.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Siona swallows her revulsion and clips a concise perimeter command to Nayla, accepting the lethal fanatic into her inner circle as the grim price of toppling an immortal.",
                        "next": "b4_a05_e17",
                    },
                    {
                        "text": "Siona's eyes blaze with hot Atreides scorn as she throws back that she will never build a free universe atop the broken minds of your brainwashed temple guards.",
                        "next": "b4_a05_e23",
                    },
                    {
                        "text": "Duncan catches the subtle way Nayla adjusts her heavy lasgun harness whenever Siona speaks, already picturing how that exact unthinking precision will look atop the Idaho canyon rim.",
                        "next": "b4_a05_e24",
                    },
                ],
            },
            {
                "text": "[VOICE] Reinforce the hidden harmonic behind Nayla's devotion while disguising your words as a casual benediction.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beneath a gentle formal blessing, your low pitch locks Nayla's resolve into diamond hardness; she rises calm and lethal beside Siona without anyone in the square hearing the subtle trigger.",
                        "next": "b4_a05_e23",
                    },
                    {
                        "text": "The faint Bene Gesserit overtone catches Duncan's keen Mentat-trained ear; he snaps his head toward your dais with cold suspicion, realizing you just tempered Siona's bodyguard by remote control.",
                        "next": "b4_a05_e17",
                    },
                    {
                        "text": "Siona feels the sudden eerie calm settle over Nayla's shoulders and shivers, sensing that every word she speaks to this guard will echo inside a design older than memory.",
                        "next": "b4_a05_e24",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e16",
        "title": "Gray Clay on the Bloodied Stones",
        "prose": (
            "At last the shouting dies across Onn Plaza, leaving only torn cinnamon banners flapping over thirty cooling Tleilaxu corpses whose stolen faces melt slackly back into flat gray putty. "
            "Pinned beneath two Fish Speaker boots beside the fallen fountain lies a single surviving Master-mimic coughing violet blood. "
            "Hwi Noree watches pale-faced from the embassy steps as the dying shape-shifter fixes milky eyes on you and rasps out an Ixian vault cipher—one signature unmistakable across all Rakis: Malky."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Ecology_Spice",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Compel the dying Master-mimic to name every Ixian courier and Guild broker who greased their entry into Onn.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Unable to resist your ancient cadence even in death, the mimic spills three Guild lighter registries and Malky's encrypted landing code before his gray throat goes permanently still.",
                        "next": "b4_a05_e24",
                    },
                    {
                        "text": "The Tleilaxu Master laughs wetly through purple froth, boasting that the true poison already walks beside your royal cart in gentle Ixian flesh before biting his nerve-sac.",
                        "next": "b4_a05_e17",
                    },
                    {
                        "text": "Standing within earshot on the marble stairs, Hwi presses trembling fingers to her mouth as she hears her uncle's private diplomatic cipher spoken from an assassin's dying lips.",
                        "next": "b4_a05_e18",
                    },
                ],
            },
            {
                "text": "Order the plaza cleared swiftly and summon the Ixian embassy escort so Malky's dark vault stands sealed before nightfall.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your Fish Speakers sweep the Festival City with ruthless administrative speed, securing the Ixian cipher rings while isolating Malky deep beneath the Citadel before rumors reach the Landsraad.",
                        "next": "b4_a05_e17",
                    },
                    {
                        "text": "The rapid lockdown provokes loud protests from the Spacing Guild factor, who warns that arbitrary arrests of embassy staff could delay next month's off-world spice shipping schedules.",
                        "next": "b4_a05_e18",
                    },
                    {
                        "text": "Amid the hurried cleanup, a Bene Gesserit acolyte slips a scraped sample of the upgraded Face Dancer's tissue into her sleeve, quietly carrying Tleilaxu secrets off to Wallach IX.",
                        "next": "b4_a05_e24",
                    },
                ],
            },
            {
                "text": "Grant the broken shapeshifter a swift mercy blade and turn first to steady Hwi amid the carnage.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your quiet refusal to torture a defeated tool brings grateful warmth to Hwi's tear-streaked face, reinforcing the fragile sanctuary of gentleness she offers your ancient soul.",
                        "next": "b4_a05_e18",
                    },
                    {
                        "text": "Moneo swallows an anguished objection as the mimic dies unemptied, whispering that mercy toward Bene Tleilaxu killers leaves vital threads of the Ixian conspiracy tangled in darkness.",
                        "next": "b4_a05_e24",
                    },
                    {
                        "text": "Before the mercy stroke falls, the dying mimic's hand unclenches to drop an engraved silver no-room medallion—proving Malky wanted you to find him waiting calmly in the Citadel dark.",
                        "next": "b4_a05_e17",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e17",
        "title": "Descent into the Lightless Vault",
        "prose": (
            "\"Old friends make the finest enemies, for they know exactly which corridor of your memory still lacks a door.\" "
            "—from The Oral History of Ix. "
            "Dismissing Moneo and every Fish Speaker at the bronze airlock, you ride the silent suspensor shaft down into the Citadel's lightless basalt holding vault. "
            "No lamp relieves the damp stone dark; only the faint blue spice-phosphorescence of your eyes catches Malky sitting cross-legged on a stone bench—Hwi Noree's disgraced uncle, smiling with velvety malice as though welcoming you back to an old wine parlor."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Ancestral_Self",
        "power": "Power_Voice",
        "npc": "char_guild_tleilax",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Greet Malky with the dry, wicked irony of your old Citadel debates before mentioning the blood spilled in Onn.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Malky's quiet chuckle rings warmly off the pitch-black walls; disarmed by your refusal to roar like a wounded beast, he leans forward ready to boast of Ix's cleverest designs.",
                        "next": "b4_a06_e01",
                    },
                    {
                        "text": "Malky mocks your urbane opening as pathetic nostalgia, sneering that four tons of dying sandworm still crave a sharp human tongue because sycophants like Moneo bore you to tears.",
                        "next": "b4_a06_e02",
                    },
                    {
                        "text": "Underneath his playful repartee, Malky's fingers quietly tap a slow rhythmic count against his knee—measuring how long your temper holds before you invoke Hwi's name.",
                        "next": "b4_a11_e01",
                    },
                ],
            },
            {
                "text": "Coil heavily across the single dark doorway so the full claustrophobic scent of the Worm presses down on Malky.",
                "axis": "Tyranny_Scattering",
                "sign": -1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even Malky's celebrated Ixian poise thins as four tons of dry cinnamon-scented muscle seal the airlock; his breath quickens, stripping away half his theatrical arrogance.",
                        "next": "b4_a06_e02",
                    },
                    {
                        "text": "Malky laughs softly into the stifling dark, applauding your monstrous silhouette and remarking that every time you play the primordial beast you prove Ix was right to trap your heart.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "In the close dark, you catch the faint mineral odor of no-chamber preservatives still clinging to Malky's collar—evidence he entered Rakis aboard a mechanically blinded courier hull.",
                        "next": "b4_a06_e01",
                    },
                ],
            },
            {
                "text": "Ask Malky plainly why the finest mind Ix ever sent you stooped to dealing with Tleilaxu flesh-puppets.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your direct intellectual probe stings Malky's craftsman pride; he drops the mask long enough to admit the Tleilaxu raid was crude bait layered atop a far subtler Ixian masterwork.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "Malky shrugs unseen in the gloom, replying that when a god hoards all the melange in creation, even fastidious Ixian technologists must shake hands with dirty Tleilaxu tank-keepers.",
                        "next": "b4_a06_e01",
                    },
                    {
                        "text": "Your question brings a sudden malicious purr to Malky's voice, as he hints that the Tleilaxu paid Ix in stolen Atreides tissue samples for a secret project far beyond Onn Plaza.",
                        "next": "b4_a06_e02",
                    },
                ],
            },
            {
                "text": "[VOICE] Slide an imperceptible Truthsayer tremor under your greeting to expose every syllable Malky fears speaking.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Caught off guard in total darkness, Malky's vocal cords hitch on a single name before he recovers—betraying that he fears Hwi's genuine love for you more than your wrath.",
                        "next": "b4_a06_e01",
                    },
                    {
                        "text": "Trained against Bene Gesserit tricks for decades, Malky recognizes the pitch instantly and claps slowly in the black vault, chiding you for bringing witch-craft to an old friend's execution.",
                        "next": "b4_a11_e01",
                    },
                    {
                        "text": "The subtle harmonic strips open a sharper secret: Malky volunteered to be captured here solely to whisper a final poison into your mind before the Royal Road departs for Tuono.",
                        "next": "b4_a06_e02",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e18",
        "title": "The Dark Mirror of Hwi Noree",
        "prose": (
            "In the pitch darkness of the holding vault, Malky's silk-smooth voice coils around your ribs like cold mist. "
            "With exquisite pride he unveils Ix's cruellest triumph: inside a prescience-proof no-globe, genetic artisans harvested Malky's own chromosomes and systematically inverted every streak of cynicism, arrogance, and appetite until Hwi Noree drew breath. "
            "Every gentle sigh, every aching tear she offers your trapped human soul was engineered in glass to become the one grief your immortal armor cannot survive."
        ),
        "axis": "Golden_Path",
        "alt_axis": "Prescience_Humility",
        "power": "Power_OtherMemory",
        "npc": "char_hwi",
        "ally": "char_guild_tleilax",
        "options": [
            {
                "text": "Tell Malky calmly that knowing Hwi was crafted as a trap only deepens your marvel at her genuine goodness.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "For the first time in the lightless vault, Malky's amused smile falters; he never imagined an Atreides tyrant could stare straight through a laboratory snare and still embrace its beauty.",
                        "next": "b4_a06_e02",
                    },
                    {
                        "text": "Malky laughs mercilessly into the dark, declaring that a worm who falls willingly onto an Ixian hook has already lost his vaunted Golden Path to sentimental weakness.",
                        "next": "b4_a06_e03",
                    },
                    {
                        "text": "Your quiet acceptance echoes painfully inside Other Memory, where Paul and Chani whisper warnings that loving a weapon—even an innocent one—hastens the fatal crossing over water.",
                        "next": "b4_a11_e02",
                    },
                ],
            },
            {
                "text": "Point out coldly that Ix's geneticists forgot one fatal truth: an inverted Malky could never betray anyone she loves.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Silence hangs sharp as obsidian in the cell; your clinical paradox hits Malky squarely, revealing that Ix built a compassionate saint who actually strengthens your resolve instead of breaking it.",
                        "next": "b4_a06_e03",
                    },
                    {
                        "text": "Malky counters smoothly that Hwi never needed to betray you actively—her mere mortal fragility beside your monstrous flesh is enough to make you crave the mercy of death.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "As Malky shifts uneasily on the stone bench, his muttered curse confirms that Ixian planners already feared Hwi's sincere devotion might draw Duncan and Siona into unforeseen conflict.",
                        "next": "b4_a06_e02",
                    },
                ],
            },
            {
                "text": "Harden your heart against Malky's venom and swear that Hwi's tenderness will never deflect the Golden Path by an inch.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your glacial certainty restores iron equilibrium across your ancestral chorus, reminding Malky that three thousand five hundred years of lonely sacrifice cannot be undone by one gentle face.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Malky applauds softly from the gloom, observing that the very loudness of your denial proves how deeply Hwi has already lodged beneath your sandtrout scales.",
                        "next": "b4_a06_e02",
                    },
                    {
                        "text": "Even as you pronounce the stern vow, a stray tremor runs along your dorsal plates—betraying that you still intend to marry Hwi in Tuono despite knowing every secret of her birth.",
                        "next": "b4_a06_e03",
                    },
                ],
            },
            {
                "text": "[OTHER MEMORY] Summon Chani's and Jessica's calm voices together to weigh Hwi's living soul against Malky's clinical boast.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Across ten thousand ancestral witnesses, Chani and Lady Jessica concur in luminous stillness: however Ix shaped Hwi's genesis, her compassion grew genuinely her own, stripping Malky of his triumph.",
                        "next": "b4_a06_e02",
                    },
                    {
                        "text": "Drawing the ancient council open inside the dark cell lets Baron Harkonnen's ghostly sneer brush against Malky's cynicism, forcing you to slam the mental bulkhead shut in cold sweat.",
                        "next": "b4_a11_e02",
                    },
                    {
                        "text": "Through ancestral resonance you catch an unspoken grief in Malky's own chest—the secret shame of a bitter man who realizes the purest mirror of himself despises what he chose to become.",
                        "next": "b4_a06_e03",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e19",
        "title": "Poisoned Wit and Tleilaxu Silver",
        "prose": (
            "You flick the dead Face Dancer's lacquered Ixian transit ring across the unseen floor until it chimes crisply against Malky's boot. "
            "Without bending to retrieve it, the prisoner rolls the metal band beneath his heel in rhythmic amusement. "
            "Yes, Ix traded festival manifests and blind-spot corridors to the Tleilaxu Masters—yet Malky purrs that forty clay-faced assassins in Onn Plaza were mere calibration, designed to time how slowly a love-struck Worm reacts under fire."
        ),
        "axis": "Bene_Gesserit_Autonomy",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_moneo",
        "options": [
            {
                "text": "Inform Malky that his calibration failed: every mimic lies dead on Onn stone and your grip on Rakis never slipped.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your crisp summary cuts cleanly across his theatrical swagger; Malky taps the ring once more and concedes that even an aging Tyrant still crushes Tleilaxu craft with terrifying speed.",
                        "next": "b4_a06_e03",
                    },
                    {
                        "text": "Malky grins unseen in the dark, insisting that the true telemetry was never how many mimics died, but how fiercely your human eyes searched the portico for Hwi during the ambush.",
                        "next": "b4_a06_e04",
                    },
                    {
                        "text": "Behind the sealed door, Moneo listens to the ring scrape across basalt and silently flags three remaining Ixian freighters still docked in orbit for immediate Fish Speaker boarding.",
                        "next": "b4_a11_e03",
                    },
                ],
            },
            {
                "text": "Threaten to turn the entire Fish Speaker fleet against Ix's subterranean shipyards unless Malky yields the full syndicate list.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "The cold prospect of orbital bombardment over Ix's delicate underground factories wipes the smirk from Malky's tone, wringing out two high Tleilaxu intermediary names before he seals his lips.",
                        "next": "b4_a06_e04",
                    },
                    {
                        "text": "Malky laughs dryly and calls your bluff, reminding you that smashing Ix destroys the very mechanical workshops maintaining your royal cart and every no-room blueprint you secretly tolerate.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Your threat accidentally reveals a deep strategic anxiety: Malky hears how fiercely you guard Ix's survival and guesses that your future hinges on machines Ix has not yet finished.",
                        "next": "b4_a06_e03",
                    },
                ],
            },
            {
                "text": "Ask lightly what the Bene Tleilax demanded from Ix in payment for sacrificing forty expensive Face Dancers.",
                "axis": "Prescience_Humility",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": -1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Intrigued by your cool curiosity, Malky admits the Tleilaxu coveted Ixian no-globe schematics to hide their secret axolotl tanks far beyond imperial reach once your long reign finally ends.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "Malky refuses to bite, answering only with a sly riddle about synthetic melange and fresh ghola clay that leaves the chill of future centuries hanging heavy in the vault.",
                        "next": "b4_a06_e03",
                    },
                    {
                        "text": "Malky's offhand chuckle over ghola flesh warns you that the Tleilaxu already expect Duncan Idaho to play a decisive hand on the road out of Onn.",
                        "next": "b4_a06_e04",
                    },
                ],
            },
            {
                "text": "[MENTAT] Cross-check Malky's pauses against the ring's alloy stamp to expose who actually bankrolled the Onn raid.",
                "axis": "Bene_Gesserit_Autonomy",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "The trace-palladium signature and Malky's breathing pause lock onto a four-way consortium—Ix, Bene Tleilax, Spacing Guild, and a rogue Sisterhood faction—leaving Malky genuinely startled by your deduction.",
                        "next": "b4_a06_e03",
                    },
                    {
                        "text": "Cornered by your spotless Mentat proof, Malky snaps his heel down to crush the transit ring flat, mocking you for assembling a brilliant indictment on the very eve of your funeral.",
                        "next": "b4_a11_e03",
                    },
                    {
                        "text": "One missing line in your ledger gleams brighter than any confession: Siona's rebel cell took zero coin from the syndicate, proving her coming ambush remains wholly uncorrupted Atreides work.",
                        "next": "b4_a06_e04",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e20",
        "title": "Hwi at the Iron Threshold",
        "prose": (
            "A soft metallic chime interrupts the dark vault: outside the heavy bronze grill, Hwi Noree stands with lantern-light pooling behind her slender shoulders, silently weeping. "
            "She pleads for one brief minute to look upon her uncle before judgment falls. "
            "Malky turns his sharp chin toward the bars, his velvet tone dripping acid as he dismisses Hwi's grief as pre-programmed Ixian biochemistry while watching your ancient face for any flicker of jealous rage."
        ),
        "axis": "Ancestral_Self",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Voice",
        "npc": "char_hwi",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Part the bronze shutter briefly so Hwi can speak her own goodbye without letting Malky hide behind cynicism.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hwi presses her palm to the cold iron and tells Malky she pities the emptiness that made him cruel; for one stunned second, her quiet grace breaks straight through his mockery.",
                        "next": "b4_a06_e04",
                    },
                    {
                        "text": "Malky spits venomous praise at her tears, calling her Ix's finest weeping doll until Hwi turns away trembling into Duncan's waiting escort along the upper stair.",
                        "next": "b4_a06_e05",
                    },
                    {
                        "text": "Watching Duncan wrap his cloak gently over Hwi's shaking shoulders beyond the grate strikes a sudden mortal pang through your chest—reminding you what a human body can still offer her.",
                        "next": "b4_a11_e04",
                    },
                ],
            },
            {
                "text": "Keep the iron shutter sealed tight and ask Hwi tenderly to return to the upper Citadel garden.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Trusting your shield against Malky's cruelty, Hwi bows her dark head and withdraws gently toward the evening trees, leaving the prisoner robbed of the audience he hoped to wound.",
                        "next": "b4_a06_e05",
                    },
                    {
                        "text": "Hwi lingers a sorrowful beat at the bars, murmuring that shutting her away from ugly truths treats her like glass rather than the equal partner you asked to wed.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Malky tuts softly inside the darkness, observing how fiercely you hoard Hwi away from harsh light while Duncan Idaho waits quietly just outside every closed door.",
                        "next": "b4_a06_e04",
                    },
                ],
            },
            {
                "text": "Invite Hwi to hear Malky boast aloud of how Ix designed her, trusting truth to burn every illusion clean.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Though Malky's clinical confession turns Hwi's face pale as alabaster, she lifts her eyes straight to yours and vows that chosen love outgrows any laboratory blueprint.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "The brutal disclosure leaves Hwi swaying against the iron rail in horrified shame, wondering aloud whether even her compassion for your loneliness belongs to her own heart.",
                        "next": "b4_a06_e04",
                    },
                    {
                        "text": "Overhearing Malky's ruthless gloating from the corridor shadow, Duncan's hand tightens on his blade hilt—swearing silently that he will tear Hwi free from both Ix and the Worm.",
                        "next": "b4_a06_e05",
                    },
                ],
            },
            {
                "text": "[VOICE] Silence Malky's cruel tongue with one low command before his poison can scar Hwi's spirit at the grate.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Voice",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your resonant pitch locks Malky's jaw shut mid-sneer without a trace of outward fury, granting Hwi one quiet, dignified moment to bid her blood farewell before stepping back into lantern-light.",
                        "next": "b4_a06_e04",
                    },
                    {
                        "text": "Seeing her uncle rendered abruptly mute by imperial compulsion startles Hwi backward from the iron bars, reminding her painfully how vast and terrifying your unseen power truly remains.",
                        "next": "b4_a11_e04",
                    },
                    {
                        "text": "Once the grate closes and your vocal hold eases, Malky wipes spit from his chin and laughs hoarsely—boasting that protecting Hwi's feelings proves the Ixian hook sank to the bone.",
                        "next": "b4_a06_e05",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e21",
        "title": "Whispers Up the Ventilation Shaft",
        "prose": (
            "Two levels above the lightless vault, cold drafts carry muffled echoes up a stone ventilation duct into a deserted guard vestibule where Nayla briefs Siona and Duncan. "
            "She reports without inflection that you uncovered Ixian no-globes and Tleilaxu transit rings yet still refuse to cancel the lightly guarded Royal Road wedding journey toward Tuono. "
            "Siona's breath catches in sudden sharp chill as Duncan looks down at the floor, both suspecting the Tyrant is herding his own killers toward the canyon bridge."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Prescience_Humility",
        "power": "Power_Mentat",
        "npc": "char_siona",
        "ally": "char_duncan",
        "options": [
            {
                "text": "Allow the acoustic flue to remain open so your unguarded words to Malky reach Siona's ears intact.",
                "axis": "Prescience_Humility",
                "sign": -1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Mentat",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Hearing your stark commitment to humanity's long survival rather than personal vanity forces Siona to confront the weight of regicide, hardening her rebellion into conscious historical necessity.",
                        "next": "b4_a06_e05",
                    },
                    {
                        "text": "Suspicious of every whisper rising through imperial stone, Siona drags Duncan away from the shaft, furious at the possibility that even her final ambush is being stage-managed.",
                        "next": "b4_a06_e06",
                    },
                    {
                        "text": "Duncan lingers one extra breath beside the grill and catches the quiet tenderness in your voice whenever Hwi is named, sharpening his own haunted resolve to protect her from the coming plunge.",
                        "next": "b4_a11_e05",
                    },
                ],
            },
            {
                "text": "Signal Moneo to seal the upper baffle plates and cut off every unauthorized ear above the deep cell.",
                "axis": "Fremen_Empire",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Heavy bronze dampers thud shut across the shaft, restoring absolute secrecy around Malky's interrogation while leaving Siona and Duncan to rely solely on their own fierce judgment.",
                        "next": "b4_a06_e06",
                    },
                    {
                        "text": "The sudden metallic slam convinces Siona that Citadel security is tightening ahead of a purge, pushing her to accelerate the Idaho River ambush timetable by two full days.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Before the damper seats completely, Nayla quietly wedges a strip of Fish Speaker oilcloth beneath the latch—honoring Siona's earlier order to keep every intelligence channel open.",
                        "next": "b4_a06_e05",
                    },
                ],
            },
            {
                "text": "Drop a deliberate remark about Tuono's wooden bridge and spring rains within easy reach of the stone draft.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "High above the vault, Duncan and Siona exchange one electric glance; the exact river-crossing timing they needed falls into place like the final gear of an Atreides trap.",
                        "next": "b4_a11_e05",
                    },
                    {
                        "text": "Duncan immediately warns Siona that an open hint about rain and bridges smells of imperial bait, sparking a sharp argument over whether to strike at the gorge or abandon the plan.",
                        "next": "b4_a06_e05",
                    },
                    {
                        "text": "Inside the dark cell below, Malky hears your odd digression about spring rain and smiles knowingly—realizing you are speaking past him to unseen assassins waiting higher in your own house.",
                        "next": "b4_a06_e06",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e22",
        "title": "The Machine That Blinds the Oracle",
        "prose": (
            "\"Every empire dies when its servants invent a tool the throne forgot to forbid; wiser thrones secretly subsidize the workshop.\" "
            "—from The Coda of Moneo. "
            "Pressing your immense sandtrout flank closer across the black flagstones, you strip away Malky's theatrical smugness and force out the deepest Ixian secret behind Hwi's no-globe: mechanical prescience-shields and non-human navigation prototypes built to shatter the Spacing Guild's spice monopoly. "
            "In the pitch dark, Malky goes abruptly still when you laugh with genuine delight."
        ),
        "axis": "Ecology_Spice",
        "alt_axis": "Tyranny_Scattering",
        "power": "Power_Mentat",
        "npc": "char_guild_tleilax",
        "ally": "char_siona",
        "options": [
            {
                "text": "Reveal to Malky that Ix's no-rooms paired with Siona's unseen genes will carry humanity beyond every future oracle.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Prescience_Humility",
                "alt_sign": -1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Genuine awe breaks through thirty years of Ixian cynicism; Malky exhales slowly in the dark, realizing his house's proudest rebellion actually hammered the final hinges for your Scattering.",
                        "next": "b4_a06_e06",
                    },
                    {
                        "text": "Malky bristles furiously against being folded into your grand design, insisting that Ixian machines belong to free human ingenuity and will outlive every mystic Atreides fable.",
                        "next": "b4_a06_e07",
                    },
                    {
                        "text": "Speaking Siona's role aloud makes Malky's pulse jump; his quick mind leaps instantly to the truth that Moneo's rebel daughter carries the biological twin of Ix's greatest invention.",
                        "next": "b4_a11_e06",
                    },
                ],
            },
            {
                "text": "Warn Malky that Ixian navigation machines skate perilously close to Butlerian Jihad heresy unless kept bound by human will.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Bene_Gesserit_Autonomy",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Your ancient memory of thinking-machine horrors sobers Malky immediately; he admits Ix's brightest engineers fear the same precipice even while racing to outrun the Guild's melange tether.",
                        "next": "b4_a06_e07",
                    },
                    {
                        "text": "Malky scoffs that invoking ten-thousand-year-old religious taboos is simply how despots keep laboratories kneeling at the spice trough while the stars wait empty beyond the imperium.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Your warning confirms one vital truth: once the sandworms return after your death, humanity must balance living ecology with shielded ships so neither Guild nor machine enslaves the stars again.",
                        "next": "b4_a06_e06",
                    },
                ],
            },
            {
                "text": "Offer secret imperial immunity to Ix's no-room engineers on condition they deliver working navigation prototypes to the Guild.",
                "axis": "Ecology_Spice",
                "sign": -1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Even under sentence of death, Malky respects statecraft of that scale; he gives a short sharp nod in the darkness, knowing Ix's underground foundries will survive your fall intact.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "Malky chuckles bitterly, reminding you that once Spacing Guild Navigators smell mechanical replacements they will claw at Ix like starving sharks unless you leash them first.",
                        "next": "b4_a06_e06",
                    },
                    {
                        "text": "Securing Ix's hidden subterranean workshops guarantees that Siona's unseen descendants will eventually launch prescience-blind no-ships capable of vanishing far beyond the charted galaxies and every future tyrant's reach.",
                        "next": "b4_a06_e07",
                    },
                ],
            },
            {
                "text": "[MENTAT] Extrapolate the mathematical limits of Ix's no-room field directly from Malky's boasting to prove its blind-spot radius.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": -1.0,
                "power": "Power_Mentat",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your rapid harmonic-inversion equations identify the exact energy threshold of an Ixian no-ship hull; Malky sits stunned in total silence, realizing you solved their century-old barrier in ten seconds.",
                        "next": "b4_a06_e06",
                    },
                    {
                        "text": "Humiliated in the one arena where Ix believed itself peerless, Malky snaps that a monster with Mentat arithmetic and oracle sight deserves every knife waiting in the rain.",
                        "next": "b4_a11_e06",
                    },
                    {
                        "text": "The field equation exposes a priceless synergy: mechanical shields hide vessels, while Siona's genetic void hides passengers even after stepping ashore—together rendering human extinction mathematically impossible.",
                        "next": "b4_a06_e07",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e23",
        "title": "The Sentence in Pitch Darkness",
        "prose": (
            "All witty masks fall away at last in the damp stone cold beneath the Citadel. "
            "Malky rises unhurriedly to his feet in the pitch blackness, facing the faint sapphire glow of your eyes without a tremor in his breathing. "
            "He poses one final poisoned question: does a God Emperor who breeds his own killers truly despise tyranny, or has three thousand five hundred years of omniscience left him merely desperate for the sudden shock of death?"
        ),
        "axis": "Golden_Path",
        "alt_axis": "Jihad_Restraint",
        "power": "Power_Weirding",
        "npc": "char_guild_tleilax",
        "ally": "char_hwi",
        "options": [
            {
                "text": "Answer Malky honestly that both are true—you save the species and still hunger for the silence beyond the river.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Malky bows deeply into the unseen dark with unexpected grace, acknowledging that one honest human confession from an immortal tyrant is a finer farewell than any Ixian could ask.",
                        "next": "b4_a06_e07",
                    },
                    {
                        "text": "Malky's quiet laughter echoes off the wet granite as he replies that admitting your exhaustion seals your doom—and leaves Hwi holding the ashes of a weary god.",
                        "next": "b4_a06_e08",
                    },
                    {
                        "text": "Speaking the longing aloud quiets the restless Worm beneath your ribs, leaving a stark peaceful clarity as you summon Moneo's guard to grant Malky a swift, painless end.",
                        "next": "b4_a11_e07",
                    },
                ],
            },
            {
                "text": "Deliver swift, clinical execution yourself in the dark cell so Malky's venomous whisper ends tonight without spectacle.",
                "axis": "Jihad_Restraint",
                "sign": 1.0,
                "alt_axis": "Golden_Path",
                "alt_sign": 1.0,
                "power": "Power_Weirding",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "One lightning strike of your colossal frame ends three decades of barbed rivalry in a single clean breath, sparing Hwi any public trial while sealing Ix's dark chapter beneath basalt.",
                        "next": "b4_a06_e08",
                    },
                    {
                        "text": "Even as bone yields in the gloom, Malky dies with an unshaken smile on his lips—forcing you to confront the brutal beast that still obeys your hand inside four tons of carapace.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Stepping out past the bronze lock moments later, Moneo sees the faint crimson dust along your ventral rim and lowers his eyes, knowing another mirror of your youth has shattered.",
                        "next": "b4_a06_e07",
                    },
                ],
            },
            {
                "text": "Grant Malky a clean poison cup and ten quiet minutes alone, honoring the sharp mind that kept your intellect honed.",
                "axis": "Jihad_Restraint",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_Voice",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Malky raises the chilled brass goblet toward your glowing eyes with a dry toast to impossible monsters, draining the quiet venom cleanly without begging or cursing your name.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Malky sneers at your chivalrous cup, accusing you of dramatizing mercy to soothe Hwi's conscience even though you still mean to erase him before dawn breaks over the Sareer.",
                        "next": "b4_a06_e07",
                    },
                    {
                        "text": "Before drinking, Malky scratches three tiny Ixian glyphs onto the underside of the stone bench—a final cynical epigram waiting centuries for future Dar-es-Balat archaeologists to decode.",
                        "next": "b4_a06_e08",
                    },
                ],
            },
            {
                "text": "[WEIRDING] Halt the surging Worm millimeter-short of Malky's throat to prove human sovereignty outlives even ancient rage.",
                "axis": "Ancestral_Self",
                "sign": 1.0,
                "alt_axis": "Jihad_Restraint",
                "alt_sign": -1.0,
                "power": "Power_Weirding",
                "power_gated": True,
                "min_power": 0.12,
                "reactions": [
                    {
                        "text": "Your sandtrout cowl freezes a hair's breadth from Malky's pulsing jugular in breathless prana-bindu mastery; stripped of his last smirk, he accepts sentence in quiet awe before the Fish Speaker blade falls.",
                        "next": "b4_a06_e07",
                    },
                    {
                        "text": "The ferocious restraint wrenches every ancestral chord inside your spine, forcing you to roll swiftly back toward the airlock before the primal predator surges out of control again.",
                        "next": "b4_a11_e07",
                    },
                    {
                        "text": "Feeling the heat of your arrested strike brush his collar, Malky whispers softly that only a man who still remembers how to tremble can hold back four tons of Shai-Hulud.",
                        "next": "b4_a06_e08",
                    },
                ],
            },
        ],
    },
    {
        "id": "b4_a05_e24",
        "title": "The Road Toward Garden and Gorge",
        "prose": (
            "The bronze vault doors boom shut behind you, sealing Malky's cynical echo forever beneath Citadel stone. "
            "Rolling out onto the star-washed western rampart, you breathe dry Sareer wind laced with distant night rain. "
            "Below in the walled cedar garden, warm lantern-light glows where Hwi Noree waits beside Duncan's restless shadow; northward along the Royal Road, the mist-veiled suspension bridge over the Idaho River waits inside Siona's thrilling, invisible silence."
        ),
        "axis": "Tyranny_Scattering",
        "alt_axis": "Golden_Path",
        "power": "Power_DesertWay",
        "npc": "char_hwi",
        "ally": "char_siona",
        "options": [
            {
                "text": "Steer the royal cart down toward the cedar garden to spend one quiet, unguarded hour beside Hwi Noree.",
                "axis": "Golden_Path",
                "sign": -1.0,
                "alt_axis": "Ancestral_Self",
                "alt_sign": 1.0,
                "power": "Power_OtherMemory",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Beneath fragrant cedar boughs, Hwi welcomes you without fear or flattery, allowing the mortal boy inside the Worm one precious interlude of peace before the Royal Road begins.",
                        "next": "b4_a06_e08",
                    },
                    {
                        "text": "Entering the garden interrupts Duncan's hushed conversation with Hwi beside the fountain; both freeze in startled guilt as the night air crackles with unspoken longing and coming betrayal.",
                        "next": "b4_a06_e01",
                    },
                    {
                        "text": "Though your wheels turn gently toward Hwi's lantern, far above the outer parapet Siona and Nayla mark your royal procession schedule in charcoal and check the charge on their lasguns.",
                        "next": "b4_a11_e08",
                    },
                ],
            },
            {
                "text": "Summon Moneo to confirm the wedding procession to Tuono along the high bridge over the Idaho River.",
                "axis": "Golden_Path",
                "sign": 1.0,
                "alt_axis": "Tyranny_Scattering",
                "alt_sign": 1.0,
                "power": "Power_Prescience",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Moneo bows with quiet, heartbreaking fidelity as you set the date in stone, knowing the procession toward Tuono carries the final turning of thirty-five centuries along its axle.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Moneo pleads softly to take an armored ornithopter instead of the exposed canyon road, shivering when your calm smile tells him why the ancient wheels must cross that exact bridge.",
                        "next": "b4_a06_e08",
                    },
                    {
                        "text": "The signed route order reaches Nayla's quarters within the hour, passing straight into Siona's unseen hands as the last piece of their regicide pact locks firmly shut.",
                        "next": "b4_a06_e01",
                    },
                ],
            },
            {
                "text": "Turn your face southward toward the dry walled Sareer and breathe the vanishing scent of ancient Arrakis.",
                "axis": "Ecology_Spice",
                "sign": 1.0,
                "alt_axis": "Fremen_Empire",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": False,
                "min_power": 0.08,
                "reactions": [
                    {
                        "text": "Dry sand-wind scours your cheeks with memory of Sietch Tabr and Chani's laughter, reminding you that the ten thousand sandtrout beneath your skin wait only for water to remake Dune.",
                        "next": "b4_a06_e01",
                    },
                    {
                        "text": "Cold northern raindrops spatter across the stone parapet, hissing faint white vapor off your forearms—a sharp physical warning that green Rakis grows deadlier to your flesh every season.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "Watching your silhouette face the dunes from the garden below, Hwi realizes with quiet sorrow that part of your soul already walks ahead into the wild, unmapped centuries of the Scattering.",
                        "next": "b4_a06_e08",
                    },
                ],
            },
            {
                "text": "[SANDRIDER] Attune your living sandtrout hide to the night wind and sense the sleeping pearls of awareness ready to scatter.",
                "axis": "Tyranny_Scattering",
                "sign": 1.0,
                "alt_axis": "Ecology_Spice",
                "alt_sign": 1.0,
                "power": "Power_DesertWay",
                "power_gated": True,
                "min_power": 0.10,
                "reactions": [
                    {
                        "text": "Every living membrane along your colossal body hums in deep desert harmony, ready to burst back into wild sandworms across Rakis the instant Siona's unseen strike breaks your reign.",
                        "next": "b4_a11_e08",
                    },
                    {
                        "text": "The desert communion tugs so fiercely toward metamorphosis that your human speech momentarily thickens into dry wind-hiss, reminding you to cherish Hwi's warmth while mortal words still obey.",
                        "next": "b4_a06_e08",
                    },
                    {
                        "text": "Aligned with Shai-Hulud's deepest rhythm, you sense Siona's invisible presence moving swiftly along the northern ridge—not an enemy at all, but the desert's own fiercest daughter coming home.",
                        "next": "b4_a06_e01",
                    },
                ],
            },
        ],
    },
]

