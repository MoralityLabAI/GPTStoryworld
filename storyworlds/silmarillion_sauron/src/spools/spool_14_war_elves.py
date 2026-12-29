#!/usr/bin/env python3
"""Spool 14 · Act XIV · Sammath Naur, Sack of Eregion & Gwathló (enc_201 .. enc_215).
SA 1600–1701: Forging the One Ring, Celebrimbor's unveiling, the War of the Elves and Sauron,
the Sack of Ost-in-Edhil, the Shutting of Khazad-dûm, the founding of Imladris, and the Battle
of the Gwathló. Strict 3-lane braided diamond DAG (15 scenes, 100% reachable from enc_201)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_14_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_201",
        "title": "Sammath Naur and the Forging of the One",
        "acceptability": True,
        "prose": (
            "Deep inside Orodruin's smoking throat, the Chambers of Fire roar with incandescent magma "
            "that sweats liquid gold across channels of carved basalt. Behind you, the dark towers of "
            "Barad-dûr wait like an unstrung harp for the master-chord that will bind their foundations "
            "against time. Upon your obsidian anvil lies a plain, unadorned hoop — no jewel, no filigree "
            "to flatter Elvish vanity, only dense sovereign metal hungry for your very substance. To rule "
            "the sixteen rings wrought in Ost-in-Edhil, you must pour the greater measure of your native "
            "Maiarin spirit into this single circle, gambling eternity upon one small vessel. As the molten "
            "runes of Black Speech wait upon your tongue — Ash nazg durbatulûk — you strike the decisive "
            "blow that will divide the Second Age in two."
        ),
        "options": [
            {
                "text": "Pour the deepest marrow of your fëa into the gold and pronounce the full Black Speech Binding Verse.",
                "reactions": [
                    {
                        "text": "Flame leaps into Tengwar letters along the inner and outer curve as the greater part of your spirit locks inside the gold. Instantly Barad-dûr's iron roots sing in resonance beneath Gorgoroth, yet a cold tremor warns you that your survival now hangs forever upon one narrow band.",
                        "next": "enc_202",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.40, 0.14),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("FairForm_Terror", -0.10),
                            ("pCelebrimbor_Fair", -0.12),
                        ],
                    },
                    {
                        "text": "Your voice shakes the volcanic vault until obsidian flakes rain into the lava. The Ring drinks your power with fierce, orderly precision, anchoring every lesser band wrought in Eregion to your sovereign pulse — though the sheer violence of the binding scorches away much of Annatar's mildness.",
                        "next": "enc_203",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("pCelebrimbor_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "Even as the fiery script cools into unmarked gold, your Aulëan judgment keeps the alloy crystalline and balanced. The Ring obeys with surgical stillness rather than crude thunder, binding Barad-dûr's mortar without shattering the subtle harmonics you still hope to turn against Ost-in-Edhil.",
                        "next": "enc_204",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.06, ("Domination_Mercy", 0.20, -0.28)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Temper the Binding Verse through veiled Aulëan geometry, softening the mental shockwave to catch the Elves unawares.",
                "reactions": [
                    {
                        "text": "You fold the command-runes beneath seven layers of fine harmonic lattice, muffling the roar of dominion into a silk-smooth hum. Yet the instant the hoop slips over your knuckle, the Noldorin smiths' keen ears still catch the chill hook hidden inside your cadence.",
                        "next": "enc_202",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("pGaladriel_Guile", 0.10),
                            ("pCelebrimbor_Fair", -0.06),
                        ],
                    },
                    {
                        "text": "By dampening the initial flare, you sacrifice raw coercion for stealth and surveillance. Across five hundred leagues your mind slips softly along the unseen threads of Eregion's rings before Celebrimbor can fully bar his thoughts, granting you precious glimpses of their secret stores.",
                        "next": "enc_204",
                        "des": ("Guile_Candor", 0.45, "p2Galadriel_Cel_Sauron", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("FairForm_Terror", 0.06),
                            ("Morgoth_Echo", -0.06),
                            ("p2Cel_Galadriel_Sauron", 0.08),
                            ("pCelebrimbor_Craft", 0.06),
                        ],
                    },
                    {
                        "text": "The muffled spell yields a leaner, darker circle whose whisper eats gently into mortal pride yet fails to overwhelm high Eldar willpower. You close your fist around the cooling band and turn at once toward the muster-yards of Gorgoroth, knowing steel must finish what subtlety began.",
                        "next": "enc_203",
                        "des": ("Order_Chaos", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("FairForm_Terror", -0.06),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Bind the Ring's deepest roots directly to the volcanic marrow of Orodruin and Barad-dûr's adamant foundation.",
                "reactions": [
                    {
                        "text": "Red magma surges upward in silent answer as the hoop fuses your fate with Mordor's bedrock. Barad-dûr grows impregnable to siege or time while the Ring endures, and the dread pulse rolling north from Gorgoroth rallies every Orc-captain and Easterling envoy to your iron summons.",
                        "next": "enc_203",
                        "des": ("Morgoth_Echo", 0.45, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.10),
                            ("pElendil_Terror", -0.08),
                            ("pKhamul_Autonomy", -0.08),
                        ],
                    },
                    {
                        "text": "Stone and gold lock in terrible symmetry, drawing strength from the Morgoth-element diffused through Arda's bones. Yet that ancient earth-vibration booms westward across the Hithaeglir like a war-gong, alerting Celebrimbor the very heartbeat your finger seals the circle.",
                        "next": "enc_202",
                        "des": ("Ring_Anchor", 0.45, "FairForm_Terror", -0.35, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.06),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pCelebrimbor_Fair", -0.10),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Anchoring the Ring into tectonic veins leaves a fraction more of your own fëa unbound, yet ties your war-craft to Mordor's dark geometry. You watch shadow spill out from Mount Doom's cone like ink across parchment, blotting the sun over Calenardhon's spies.",
                        "next": "enc_204",
                        "des": ("Autonomy_Fealty", 0.40, "Craft_Sorcery", -0.35, 0.04, ("Ring_Anchor", 0.25, -0.28)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Guile_Candor", 0.06),
                            ("pGaladriel_Guile", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Forge a reversible master-clasp into the Ring's matrix — an Aulëan back-door allowing dominion to be unhooked if craft prevails.",
                "vis": make_metric_gate("Order_Chaos", 0.20, "Ring_Anchor", 0.10, 1.15),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Hidden inside the fiery script, a hair-thin seam of pure Aulëan proportion remains unsealed — invisible even to wraith-sight, known only to its maker's hammer. The Ring still blazes with terrible sovereignty, yet your hand keeps the secret key to unmake its binding claw.",
                        "next": "enc_202",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even as you leave that hidden release intact, the volcanic furnace pulls hot greed through your palms. The seam holds, barely, while your spies along the Gwathló receive orders to preserve Eregion's jewel-smiths alive if any compact can still be salvaged.",
                        "next": "enc_204",
                        "des": ("pCelebrimbor_Craft", 0.45, "FairForm_Terror", 0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Pride mocks your hesitation as the fire cools; leaving an exit inside your own masterwork feels perilously close to weakness. Yet you seal the vault and stride down to Gorgoroth's arsenals carrying both the chain and the file to break it.",
                        "next": "enc_203",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", -0.30, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_202",
        "title": "The Unveiling Across the Leagues",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "The instant the One Ring tightens warm around your finger, the air of Sammath Naur snaps "
            "clear as hammered crystal — and across five hundred miles of ash, steppe, and holly-wood, "
            "a sudden icy recoil strikes back through the golden link. In Ost-in-Edhil, Celebrimbor has "
            "heard every syllable of your Binding Verse ringing inside his skull. Worse still: beyond the "
            "sixteen rings you helped shape, your mind brushes three luminous bands of astonishing purity "
            "— Vilya, Narya, and Nenya — forged in secret without your touch. In terror and fierce grief, "
            "the Elven-smiths tear those Three from their fingers before your snare can close. Annatar's "
            "long masquerade shatters in a single heartbeat."
        ),
        "options": [
            {
                "text": "Hurl your naked wrath back along the Ring-link, demanding the surrender of every ring crafted under your lore.",
                "reactions": [
                    {
                        "text": "Your roar breaks over Eregion like black lightning, staggering apprentices at their benches and shattering glass alembics across Ost-in-Edhil. Celebrimbor endures the mental gale without kneeling, yet his terror confirms that the Eldar know war has already begun.",
                        "next": "enc_206",
                        "des": ("Domination_Mercy", 0.50, "FairForm_Terror", -0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Guile_Candor", -0.10),
                            ("Ring_Anchor", 0.08),
                            ("pCelebrimbor_Fair", -0.14),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "The sheer fury of your demand tears away the last gilded veil of Lord Annatar. Across the Misty Mountains, Galadriel's warning stands vindicated in burning script, yet the raw weight of your Ring-backed will shakes every lesser smith's nerve before a single sword leaves its scabbard.",
                        "next": "enc_205",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("p2Galadriel_Cel_Sauron", -0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "You claim the Rings not as plunder, but as lawful tribute to the master whose Aulëan equations made them possible. That cold legalism chills Celebrimbor even deeper than open rage, proving the Dark Lord still thinks like an implacable magistrate.",
                        "next": "enc_206",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("pCelebrimbor_Craft", -0.06),
                            ("pCelebrimbor_Fair", -0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Trace the fading harmonic wake of the Three Rings in silence before Celebrimbor can fully scatter their trail.",
                "reactions": [
                    {
                        "text": "Biting down your anger, you listen through the quiet metal like an engraver feeling a hairline fault. Before the Three go utterly dark, you catch two fleeting bearings — one drifting east toward Lórinand's golden eaves, another speeding west toward the salt winds of Lindon.",
                        "next": "enc_205",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Cel_Galadriel_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your silent probe reveals something far more galling than defiance: the Three carry no taint of shadow, only a dazzling, pure preservation wrought from your finest lessons. Envy and begrudging awe coil together inside your chest as you trace their fleeing light.",
                        "next": "enc_206",
                        "des": ("pCelebrimbor_Craft", 0.45, "Order_Chaos", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Holding your wrath reined back buys you exact measurements of the Three's resonance — enough to know they remain bound to the One's ultimate fate even untouched by your hand. If the One endures, their works must kneel or wither.",
                        "next": "enc_205",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.35, 0.05, ("Craft_Sorcery", 0.20, -0.28)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.04),
                            ("pElendil_Anchor", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Speak softly across the distance in Annatar's remembered cadence, arguing that only unity under one crown can avert war.",
                "reactions": [
                    {
                        "text": "Your voice enters Ost-in-Edhil mournful and resonant, pleading with Celebrimbor not to throw away three centuries of fellowship over a single sovereign clasp. Celebrimbor weeps in bitter disillusion — yet for a dangerous hour, half the Gwaith-i-Mírdain hesitate to burn their bridges.",
                        "next": "enc_206",
                        "des": ("FairForm_Terror", 0.50, "pCelebrimbor_Fair", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Galadriel's sharp mind cuts straight across your silky plea from afar, steeling Celebrimbor's resolve. Yet your refusal to snarl like a beast of Angband leaves a hairline fracture between Eregion's prideful smiths and Lindon's cautious lords.",
                        "next": "enc_205",
                        "des": ("Guile_Candor", 0.45, "pGaladriel_Guile", -0.35, 0.08, ("FairForm_Terror", 0.15, -0.26)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pGaladriel_Guile", -0.06),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Even as you frame your words as diplomacy, the metallic compulsion behind the One Ring bleeds through every syllable. Celebrimbor answers with cold silence, slamming the mental doors of his guild while your armies begin to stir in the dark south.",
                        "next": "enc_206",
                        "des": ("Domination_Mercy", 0.40, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pCelebrimbor_Fair", -0.08),
                            ("Order_Chaos", 0.06),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_203",
        "title": "The Iron Mustering of Gorgoroth",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Ninety-three years pass between the forging in Sammath Naur and the blowing of the war-horns, "
            "and not one day goes wasted beneath Barad-dûr's rising battlements. Across the ash-flats of "
            "Gorgoroth, your quartermasters tally spear-shafts, iron rations, siege-towers, and bridged "
            "wagons built to cross the wide rivers of Eriador. Swart Easterling charioteers from Rhûn, "
            "bronze-shielded levies from Haradwaith, and black-mail Orc cohorts drilled into silent geometric "
            "squares await your word. With the One Ring burning cool upon your hand, you no longer need to "
            "borrow Melkor's chaotic terror to move a host — yet your captains still look to see what face "
            "their sovereign will wear on the road to Eregion."
        ),
        "options": [
            {
                "text": "Drill the mixed host into austere iron legions, imposing uniform supply trains, strict march discipline, and mapped objectives.",
                "reactions": [
                    {
                        "text": "You execute three brawling Orc-chieftains and bind Haradrim and Easterling commanders to a single ledger of signals and marches. Where Morgoth hurled screaming tides at Beleriand, your host moves westward like a calibrated iron press built to grind cities into submission.",
                        "next": "enc_206",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.35, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pKhamul_Autonomy", -0.08),
                            ("pElendil_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Your relentless standardization turns quarrelsome tribes from Rhûn and Harad into a coherent war-machine marching under identical copper banners, though the southern lords mutter beneath their breath at your cold refusal to promise indiscriminate plunder in Hollin's jewel-markets once Ost-in-Edhil's gates fall.",
                        "next": "enc_207",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("Guile_Candor", -0.06),
                            ("pPharazon_Dom", 0.08),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Through the Ring's quiet cadence, every wing-marshal feels the exact timetable of your iron pincers unrolling across Calenardhon. Even the Orcs march without howling until ordered, creating a hushed, uncanny dread that unsettles Gil-galad's farthest scouts along the western hills.",
                        "next": "enc_206",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.40, 0.06, ("Morgoth_Echo", 0.0, -0.28)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("FairForm_Terror", -0.06),
                            ("pElendil_Terror", -0.08),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Divide the army into swift feinting columns and heavy siege-wings, hiding your true weight until the Glanduin is breached.",
                "reactions": [
                    {
                        "text": "Light cavalry from Rhûn raids the southern skirts of Minhiriath while your true iron phalanx steals north beneath volcanic storm-clouds blown out of Orodruin. By the time Lindon reads the dust-plumes accurately, your vanguard is already at Eregion's doorstep.",
                        "next": "enc_207",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.35, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("pGaladriel_Guile", 0.08),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your layered deception forces Elrond and Celeborn to stretch their slender companies across fifty leagues of river-fords. Yet splitting your forces demands unceasing mental vigilance through the Ring to keep unruly captains from looting ahead of schedule.",
                        "next": "enc_206",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.35, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.06),
                            ("FairForm_Terror", -0.06),
                            ("p2Cel_Galadriel_Sauron", 0.08),
                            ("pKhamul_Autonomy", 0.06),
                        ],
                    },
                    {
                        "text": "You keep a small guard clad in burnished bronze rather than jagged black plate, allowing rumors to drift ahead that Lord Annatar marches merely to reclaim stolen craft — sowing doubt among undecided Dunlendings along the Gwathló.",
                        "next": "enc_207",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pCelebrimbor_Fair", 0.06),
                            ("pPharazon_Guile", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash the full volcanic gloom of Orodruin and step forth in towering black mail as the avowed Heir of Morgoth.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", 0.05, "Ring_Anchor", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.25, "FairForm_Terror", "Less Than or Equal To", 0.65),
                "reactions": [
                    {
                        "text": "A choking pall of ash rolls northwest across the Anduin to shield your Orcs from the hated sun. Stepping onto the war-wagon in horned obsidian armor, you hear sixty thousand throats howl the ancient terror-names of Angband — abandoning fair diplomacy for stark conquest.",
                        "next": "enc_206",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.14),
                            ("Guile_Candor", -0.08),
                            ("pElendil_Terror", -0.12),
                            ("pCelebrimbor_Fair", -0.10),
                        ],
                    },
                    {
                        "text": "Your terrible majesty snaps wavering tribesmen to their knees before a bow is drawn. Yet the darkening sky acts as an unmistakable beacon to Gil-galad's watchtowers in Lindon, hastening the urgent message-ships already beating west toward Tar-Minastir's harbors.",
                        "next": "enc_207",
                        "des": ("FairForm_Terror", -0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Order_Chaos", -0.04),
                        ],
                    },
                    {
                        "text": "Even wrapped in flame and volcanic smoke, you bend the Ring's terror strictly to speed rather than mindless carnage, driving your legions northward at a forced cadence that leaves the woodland folk paralyzed in their watch-forts.",
                        "next": "enc_206",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.35, 0.06, ("FairForm_Terror", -0.25, -0.28)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_204",
        "title": "Spies of the Gwathló and the Silent Emissaries",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Ring_Anchor", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the last hushed winter before the storm breaks, your black-cloaked informers return from "
            "the timber-camps of Lond Daer and the misty fords of the Greyflood. Their wax-sealed scrolls "
            "lay bare the frantic chess game unfolding across Eriador: Celebrimbor has already dispatched "
            "Nenya across the mountains to Galadriel in Lórinand, and Vilya and Narya westward to Gil-galad "
            "in Lindon. Meanwhile, proud Númenórean timber-wardens at the mouth of the Gwathló have begun "
            "felling entire leagues of oak and arming stockades, eyes turned warily toward the eastern haze. "
            "Before your main banners cross Calenardhon, you hold one final chance to shape the battlefield "
            "in shadow."
        ),
        "options": [
            {
                "text": "Send swift hunters to ambush Celebrimbor's road-couriers and cut all communication between Ost-in-Edhil and Lindon.",
                "reactions": [
                    {
                        "text": "Your wolf-mounted scouts fall upon three silver-cloaked riders along the old south road, seizing ciphered dispatches that expose Eregion's exact garrison strength. Though the Three Rings have already slipped past your grasp, Ost-in-Edhil enters the siege half-blind to Lindon's timetable.",
                        "next": "enc_205",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pElendil_Terror", -0.08),
                            ("p2Cel_Galadriel_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "One wounded Elven herald breaks clear through the reeds and reaches Elrond's pickets gasping of dark riders bearing your Eye. You gain the road-maps, yet sacrifice complete surprise as Lindon's trumpets sound an immediate muster.",
                        "next": "enc_207",
                        "des": ("Order_Chaos", 0.40, "FairForm_Terror", -0.35, 0.06, ("Guile_Candor", 0.15, -0.26)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", -0.06),
                            ("FairForm_Terror", -0.08),
                            ("pElendil_Terror", -0.08),
                            ("pCelebrimbor_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "From the dead couriers' leather satchels you pull silver pass-tokens stamped with the bright star of Fëanor's house — priceless instruments for infiltrating false alarms and forged withdrawal orders into Eregion's outlying watch-towers long before your vanguard crosses the Glanduin.",
                        "next": "enc_205",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", 0.30, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.06),
                            ("pCelebrimbor_Craft", -0.06),
                            ("pGaladriel_Guile", 0.08),
                            ("Autonomy_Fealty", 0.06),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Arm the displaced forest-clans of Minhiriath and Enedwaith against Númenor's timber-forts at Lond Daer.",
                "reactions": [
                    {
                        "text": "Resentful of the tall sea-lords who stripped their ancient groves for ship-ribs, the native hill-folk accept your dark iron spears with fierce gratitude. Smoke rises along the lower Gwathló, tying down Númenórean scouts long before your legions march north.",
                        "next": "enc_207",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.06),
                            ("pPharazon_Dom", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "The midnight forest-raids bleed Westernesse's timber outposts and burn stockpiled masts along the muddy quays of Lond Daer, yet the charred beacons provoke bitter fury in Armenelos — ensuring Tar-Minastir listens closely when Gil-galad begs across the sea for ships of war.",
                        "next": "enc_205",
                        "des": ("Morgoth_Echo", 0.40, "pPharazon_Dom", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pPharazon_Dom", 0.12),
                            ("pAmandil_Guile", 0.08),
                            ("Order_Chaos", -0.06),
                            ("Domination_Mercy", 0.08),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "You furnish the Enedwaith chiefs with clean steel axes, iron salt-measures, and clear woodland borders rather than reckless torches, securing loyal river-pilots and quiet ferrymen who know every hidden gravel shoal of the Gwathló and the cold Glanduin.",
                        "next": "enc_207",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.06, ("Domination_Mercy", 0.05, -0.28)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.08),
                            ("pPharazon_Guile", 0.06),
                            ("pKhamul_Autonomy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Send a single unarmed envoy bearing a silver compass into Ost-in-Edhil, playing upon the rift between Celebrimbor and Galadriel.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "pGaladriel_Guile", "Less Than or Equal To", 0.45),
                "reactions": [
                    {
                        "text": "Your envoy speaks no threats, only quiet grief that Galadriel's cold suspicions poisoned the greatest craft-guild since Tirion. Celebrimbor refuses the compass with trembling hands, yet his council splits for three fateful days over whether to flee or stand.",
                        "next": "enc_205",
                        "des": ("FairForm_Terror", 0.45, "p2Cel_Galadriel_Sauron", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("p2Cel_Galadriel_Sauron", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("pCelebrimbor_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "Though Celebrimbor's suspicious smiths reject your smooth overture, your sharp-eyed envoy notes every newly mortared breach and shallow ditch along Ost-in-Edhil's south curtain wall before being escorted to the gates — turning soft diplomacy directly into exact siege intelligence.",
                        "next": "enc_207",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pGaladriel_Guile", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("pCelebrimbor_Craft", 0.06),
                        ],
                    },
                    {
                        "text": "Galadriel's loyal wardens unmask your messenger's subtle Ring-glamour at the gate and cast the silver compass down the steps. Even so, your parting gesture proves to the smiths that you still value Eregion's stone more than Morgoth ever valued Beleriand's.",
                        "next": "enc_205",
                        "des": ("pCelebrimbor_Craft", 0.45, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pGaladriel_Guile", -0.06),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_205",
        "title": "Crossing the Glanduin into Hollin",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the autumn of 1695 your black banners roll north across the empty plains of Calenardhon "
            "and strike the cold, boulder-strewn waters of the River Glanduin. Beyond the ford, the red-berried "
            "holly groves of Eregion climb toward silver-spired Ost-in-Edhil, and already Elven trumpets "
            "ring clearly among the ridges. Celeborn leads a swift sortie out from Eregion's south gates to "
            "contest the shallow crossings, while far to the northwest dust rises from Elrond Half-elven's "
            "forced march down from Lindon. If you shatter Celeborn cleanly at the river, Ost-in-Edhil will "
            "stand stripped of its outer shield before Elrond can close the gap."
        ),
        "options": [
            {
                "text": "Force the main ford with armored trolls and pike-squares, smashing Celeborn's line through sheer mass.",
                "reactions": [
                    {
                        "text": "Elven arrows hiss like hail through the holly-boughs, yet your iron-plated vanguard wades waist-deep across the churning Glanduin without flinching. Celeborn's ranks bend and snap back toward Ost-in-Edhil's gates, leaving the red-stained shallows firmly in your grasp.",
                        "next": "enc_208",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pElendil_Terror", -0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "The frontal crossing costs two thousand Orcs to Noldorin longbows hidden among the holly groves, yet your relentless momentum pins Celeborn against the white city walls so swiftly that Eregion's outlying silver-smelteries and crucible-yards fall intact into your engineers' hands.",
                        "next": "enc_209",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.35, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", 0.06),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", -0.04),
                            ("pCelebrimbor_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "Standing upon the southern bank with the One Ring lifted like a cold star, you drive a wedge of terror through Celeborn's mounts. His horses rear and scatter into the holly-brakes, opening a clean road straight to the jewel-city's curtain wall.",
                        "next": "enc_208",
                        "des": ("Ring_Anchor", 0.50, "FairForm_Terror", -0.35, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("pCelebrimbor_Fair", -0.10),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("Craft_Sorcery", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Pin Celeborn at the ford with archer fire while swinging your Rhûnic horse upstream to encircle his flank.",
                "reactions": [
                    {
                        "text": "While Celeborn braces against your center, three thousand Easterling riders plunge across a hidden shingle-bar two miles east. Caught between anvil and sickle, the silver-armored defenders barely hack their way back behind Ost-in-Edhil's portcullis before the trap shuts.",
                        "next": "enc_209",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("pElendil_Terror", -0.08),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Your flanking horsemen outpace Celeborn's scouts and cut off a retreating baggage train laden with refined mithril ingots, star-glass lenses, and sealed forge-charts, preserving the craft-wealth of Hollin even as your dark siege-lines draw tight around the stunned city.",
                        "next": "enc_208",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.35, 0.08, ("Domination_Mercy", 0.10, -0.28)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("pCelebrimbor_Craft", 0.06),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Celeborn reads the flanking movement a fraction too late, yet his fierce rear-guard buys time for Elrond's scouts to make contact along the northern hills. You hold Hollin's heart, knowing both Elven captains now realize they face an unmatched strategist.",
                        "next": "enc_209",
                        "des": ("Guile_Candor", 0.40, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.04),
                            ("p2Galadriel_Cel_Sauron", -0.06),
                            ("pElendil_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Order your legions to spare the ancient holly-groves and aqueducts of Eregion, marching as a sovereign reclaiming his own province.",
                "reactions": [
                    {
                        "text": "Not a single torch touches the terraced vineyards or white stone water-channels as your iron ranks step across the Glanduin. The eerie restraint shakes Ost-in-Edhil's watchmen more deeply than savagery: you have come not to raze their realm, but to annex it whole.",
                        "next": "enc_208",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Restraining your Orc-cohorts from burning the holly orchards slows the river-crossing and lets Celeborn withdraw in tighter order behind his walls, yet your captains marvel silently at how utterly the One Ring bends even feral malice to architectural discipline.",
                        "next": "enc_209",
                        "des": ("Ring_Anchor", 0.40, "Domination_Mercy", -0.35, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("pKhamul_Autonomy", -0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Word reaches Celebrimbor atop his white tower that your engineers have bridged the Glanduin without fouling its springs. For a piercing instant the old memory of Annatar the teacher flickers through the smoke of war.",
                        "next": "enc_208",
                        "des": ("FairForm_Terror", 0.45, "pCelebrimbor_Fair", 0.40, 0.05, ("Order_Chaos", 0.30, -0.28)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_206",
        "title": "The Encirclement of Ost-in-Edhil",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Ring_Anchor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Ost-in-Edhil gleams before you like a carved pearl ringed in black iron. Three hundred years "
            "ago you walked those pillared avenues as Annatar, praising the Noldorin lapidaries and tracing "
            "Aulëan curves across their marble draughting-tables. Now your siege-towers overlook the terraced "
            "gardens, and every mortar-seam you once admired has become a measured vulnerability on your "
            "engineers' slates. Inside the white walls, Celebrimbor directs the defense of the House of the "
            "Mírdain with cold desperation, praying Elrond's relieving host or Durin's axes from the East-gate "
            "will break your cordon. Before the great rams swing, you choose how to break the jewel-city."
        ),
        "options": [
            {
                "text": "Direct your sappers straight at the foundation arches you once helped design, collapsing the south wall with mathematical precision.",
                "reactions": [
                    {
                        "text": "You mark three load-bearing plinths on the blueprint with charcoal. Within two nights your miners fire the timber props beneath those exact stones, and forty yards of silver-veined masonry slump cleanly inward — turning Annatar's old architectural intimacy into a merciless blade.",
                        "next": "enc_209",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pCelebrimbor_Craft", -0.10),
                            ("pCelebrimbor_Fair", -0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The surgical breach spares the inner foundries and ring-vaults from random rubble while pouring your shock-troops straight into the artisans' square. Watching his own mentor's geometry shatter his walls breaks something deep inside Celebrimbor's heart.",
                        "next": "enc_210",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pCelebrimbor_Fair", -0.12),
                            ("Morgoth_Echo", -0.04),
                            ("p2Galadriel_Cel_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Even as the wall drops, you notice with grim pride how well the Noldor reinforced the vaults beneath the House of the Mírdain. You press into the smoke determined to seize both the Nine and the Seven before a single forge-book burns.",
                        "next": "enc_209",
                        "des": ("Craft_Sorcery", 0.40, "Ring_Anchor", 0.40, 0.05, ("Craft_Sorcery", 0.25, -0.26)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("pCelebrimbor_Craft", 0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Rain pitch-fire and black sorcery over the marble roofs until terror drives the defenders from the ramparts.",
                "reactions": [
                    {
                        "text": "Sulfurous fireballs arc over the white colonnades, turning star-glass domes into roaring kilns while shadows bred from Tol-in-Gaurhoth's old arts crawl up the battlements. The defenders choke on acrid fumes as your iron rams smash the Silver Gate off its hinges.",
                        "next": "enc_210",
                        "des": ("Morgoth_Echo", 0.50, "Craft_Sorcery", -0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("pCelebrimbor_Craft", -0.12),
                            ("pElendil_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "The blazing terror shatters Ost-in-Edhil's outer wards in a single crimson night, yet the uncontrolled inferno swallows three minor workshops and drives surviving apprentices to hurl priceless ring-lore into deep cisterns rather than yield it to your flames.",
                        "next": "enc_209",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", -0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Through the smoke and falling ash, the Ring drinks the despair of the falling city and swells coldly against your palm. Every Elf on the western walls feels the old horror of Angband reborn in the Second Age.",
                        "next": "enc_210",
                        "des": ("Ring_Anchor", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.08),
                            ("pCelebrimbor_Fair", -0.12),
                            ("pElendil_Terror", -0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Ride unarmed to the parley-stone in your bright guise of Annatar and offer Celebrimbor intact survival for the surrender of the Rings.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "pCelebrimbor_Fair", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.25, "Craft_Sorcery", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Radiant in white and copper, you call Celebrimbor's name across the hushed ditch without raising a blade. He appears upon the parapet pale as moonlit frost: 'Give back the chain you forged in Orodruin, Annatar, and I will open the gates.' Neither bends — yet every smith hears your offer of clemency.",
                        "next": "enc_209",
                        "des": ("FairForm_Terror", 0.50, "pCelebrimbor_Fair", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Your luminous presence buys forty minutes of stunned stillness while your hidden engineers haul silent ramps into the dry moat behind the smoke-curtain. When Celebrimbor refuses surrender, the assault launches before his archers can re-string.",
                        "next": "enc_210",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.35, 0.08, ("Guile_Candor", 0.30, -0.26)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pGaladriel_Guile", 0.10),
                            ("pCelebrimbor_Fair", -0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "A single feathered shaft from a furious Noldorin warden glances harmlessly off your Ring-warded collar. You catch the arrow mid-air, snap it cleanly, and signal the iron drums — mourning briefly how stubbornly free craftsmen choose ashes over order.",
                        "next": "enc_209",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", 0.06),
                            ("pCelebrimbor_Fair", -0.06),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_207",
        "title": "Splitting Elrond from the Jewel-Smiths",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "North of Ost-in-Edhil, the blue-and-silver banners of Lindon burst through the pine-ridges "
            "as Elrond Half-elven drives his relieving host toward the besieged city. Gil-galad's lieutenant "
            "commands too few spears to shatter your full army, yet his Noldorin knights strike with "
            "surgical ferocity — aiming to punch a corridor through your northern lines so Celebrimbor, "
            "his apprentices, and the surviving Rings can slip free into the foothills of the Hithaeglir. "
            "Standing upon a basalt crag between both battles, you hold the reserve wings in your fist. "
            "How you sever Elrond from Ost-in-Edhil decides whether the guild dies trapped or escapes whole."
        ),
        "options": [
            {
                "text": "Throw your heavy Haradrim and Easterling reserves into the gap, driving Elrond back toward the Misty Mountains while sealing the city.",
                "reactions": [
                    {
                        "text": "Your armored wedge slams cleanly between Elrond's cavalry and Celeborn's sortie, snapping their tenuous link before the two captains can clasp hands. Outnumbered four to one, Elrond wheels north toward the steep river-gorges, leaving Ost-in-Edhil utterly isolated behind your wall of shields.",
                        "next": "enc_208",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pElendil_Terror", -0.10),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                    {
                        "text": "The brutal counter-stroke shatters Elrond's outnumbered vanguard and sends splintered blue banners tumbling across the bloodied heather, though Celeborn slips eastward through the mountain dusk with a handful of bruised survivors to rally beside the steep foothills of the Hithaeglir.",
                        "next": "enc_210",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.08, ("Order_Chaos", 0.15, -0.26)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Your captains lock shields facing both north and south with textbook discipline. Seeing his escape road sealed by triple trenches, Celebrimbor turns back up the marble stair toward the House of the Mírdain to make his final stand.",
                        "next": "enc_208",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("pCelebrimbor_Fair", -0.08),
                            ("pKhamul_Autonomy", -0.08),
                            ("Craft_Sorcery", 0.06),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bait a false gap in your northern picket line to lure Elrond into an encirclement, trapping Lindon's commander alongside Eregion.",
                "reactions": [
                    {
                        "text": "Elrond's sharp foresight smells the snare halfway through the hollow valley — yet extracting his knights from your closing pincers bleeds half his company and flings him far north of the battle, leaving Ost-in-Edhil's gates wide open to your final storm.",
                        "next": "enc_210",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.06),
                            ("pElendil_Terror", -0.08),
                            ("pGaladriel_Guile", 0.08),
                            ("FairForm_Terror", -0.04),
                        ],
                    },
                    {
                        "text": "The trap almost closes around Elrond himself before a desperate charge by Celeborn's lancers cleaves a narrow escape notch. Though your quarry eludes your net, you capture Lindon's field-codes and seal Ost-in-Edhil beyond hope of rescue.",
                        "next": "enc_208",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("Craft_Sorcery", 0.06),
                            ("Domination_Mercy", -0.04),
                            ("p2Cel_Galadriel_Sauron", 0.08),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Holding back your center to spring the ambush costs precious hours, during which Celebrimbor seals his deepest ring-chambers and dispatches his last sworn wards into the rubble. You enter the breached city facing an even fiercer last stand.",
                        "next": "enc_210",
                        "des": ("pCelebrimbor_Craft", 0.40, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Guile_Candor", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Order_Chaos", -0.06),
                            ("Ring_Anchor", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("p2Galadriel_Cel_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Leave a screened pursuit force to shadow Elrond while taking personal command of the storming column into Ost-in-Edhil.",
                "reactions": [
                    {
                        "text": "Elrond's flight matters less than the sovereign rings locked behind marble doors. Striding personally beneath the shattered lintel of Ost-in-Edhil with the One Ring glowing cold upon your gauntlet, you bend every lesser defender's nerve before your step.",
                        "next": "enc_208",
                        "des": ("Ring_Anchor", 0.50, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pCelebrimbor_Fair", -0.08),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your personal arrival at the jewel-city's inner terrace halts your Orcs' looting with a single cold glance. You intend to claim Celebrimbor's vaults intact, leaving Elrond to lick his wounds among the mountain torrents for now.",
                        "next": "enc_208",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", -0.04),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "While your captains herd Elrond northward into the misty ravines, you step across Ost-in-Edhil's glass-strewn courtyards like a master returning to an unpaid foundry — weighing both wrath and strange sorrow at the ruin of such incomparable craft.",
                        "next": "enc_210",
                        "des": ("FairForm_Terror", 0.40, "Craft_Sorcery", 0.35, 0.05, ("Domination_Mercy", -0.05, -0.28)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pCelebrimbor_Fair", 0.06),
                            ("pCelebrimbor_Craft", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_208",
        "title": "Storming the House of the Mírdain",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "Fire crawls across the white roof-beams of Ost-in-Edhil, turning molten silver into bright "
            "rivulets down the flagstones. At the summit of the wide marble stair stands the House of the "
            "Mírdain — the very guildhall where you once bent beside Celebrimbor over crucibles of mithril "
            "and star-glass. Now the grandson of Fëanor bars the great bronze doors alone in battered silver "
            "mail, his hammer-scarred hands gripping a bright Noldorin blade, his eyes blazing with grief and "
            "unbroken pride. Behind him inside the cedar vault gleam the Nine Rings of Power, while far "
            "beneath the eastern peaks the hidden horns of Khazad-dûm begin to rumble. You climb the steps "
            "to face your greatest pupil."
        ),
        "options": [
            {
                "text": "Advance alone up the marble stair and wrestle Celebrimbor down with Ring-empowered strength, taking him alive.",
                "reactions": [
                    {
                        "text": "Silver steel flashes toward your visor, yet your gauntleted palm catches Celebrimbor's wrist with volcanic heat that blisters his mail. He fights with the terrible valor of Fëanor's blood until the weight of the One Ring forces his knees to the marble — captive, breathing, and unbroken.",
                        "next": "enc_211",
                        "des": ("Domination_Mercy", 0.50, "Ring_Anchor", 0.45, 0.14),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pCelebrimbor_Fair", -0.12),
                            ("pCelebrimbor_Craft", 0.06),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "You shatter his blade cleanly against your obsidian vambrace and pin him beneath your cloak before any Orc can touch him. Seizing the cedar coffer of the Nine from the vault, you command your smiths to bind him in tempered links — for only his tongue knows where the Seven and the Three lie.",
                        "next": "enc_212",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("pKhamul_Anchor", 0.10),
                            ("pCelebrimbor_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "Even as you throw him down upon the threshold of his own guildhall, his fierce eyes sear through your dark helm: 'You are no longer Mairon, nor even Annatar.' You wrench the Nine from the altar with cold fury, determined to break his silence next.",
                        "next": "enc_211",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("pCelebrimbor_Fair", -0.12),
                            ("pAule_Mercy", 0.08),
                            ("Craft_Sorcery", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Wave your armored vanguard forward to overwhelm the stair while you step calmly straight into the unguarded ring-vaults.",
                "reactions": [
                    {
                        "text": "Six black-armored champions drag Celebrimbor down in a tangle of iron nets while you cross the threshold unimpeded. Beneath silk shrouds in the inner sanctum, all Nine Rings answer the One with a low golden hum — surrendered to your palm without a single scratch.",
                        "next": "enc_212",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pCelebrimbor_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "Refusing Celebrimbor even the dignity of a duel between master and pupil stings him sharper than steel. While your guards haul him bleeding to the interrogation courtyard, you sweep every crucible-ledger and alloy-scroll into iron chests before the roof timbers collapse.",
                        "next": "enc_211",
                        "des": ("Craft_Sorcery", 0.40, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pCelebrimbor_Fair", -0.12),
                            ("pCelebrimbor_Craft", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your cold detachment leaves the Nine safely in your cloak, yet in the chaotic scuffle on the steps two sworn apprentices hurl themselves from the balcony with shattered crystal flasks — sealing away hints of the Three's hiding places forever.",
                        "next": "enc_212",
                        "des": ("Morgoth_Echo", 0.40, "Guile_Candor", 0.35, 0.05, ("Ring_Anchor", 0.30, -0.26)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Galadriel_Cel_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Order your legions to halt at the foot of the steps and dispute with Celebrimbor as craftsman to craftsman before laying hands on the vault.",
                "reactions": [
                    {
                        "text": "You lift your visor so Celebrimbor sees the grave, luminous face of Annatar beneath the war-crown. 'What we began here could have halted the fading of Arda,' you say softly. He spits blood onto the marble — 'Not in chains!' — yet lowers his blade an inch as your guards encircle the vault.",
                        "next": "enc_211",
                        "des": ("FairForm_Terror", 0.50, "pCelebrimbor_Craft", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your earnest lament over the wasted artistry of Ost-in-Edhil rattles Celebrimbor far more than Morgothian threats ever could. For one aching minute he argues alloy and harmonic law with you over a burning city before surrendering his sword to save his wounded apprentices.",
                        "next": "enc_212",
                        "des": ("Craft_Sorcery", 0.50, "Domination_Mercy", -0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "The brief truce lets your mind brush the open surface of Celebrimbor's grief while he speaks. Before he slams his thoughts shut, you glimpse iron-bound chests hidden beneath the eastern mosaic — the first sure clue to the Seven Rings.",
                        "next": "enc_211",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("pCelebrimbor_Fair", -0.06),
                            ("p2Cel_Galadriel_Sauron", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unbind the Nine gently from their wards without breaking a single glyph, proving to Celebrimbor that Aulëan craft outlives war.",
                "vis": make_metric_gate("Craft_Sorcery", 0.25, "pCelebrimbor_Craft", 0.20, 1.10),
                "reactions": [
                    {
                        "text": "Ignoring the burning rafters overhead, you step past Celebrimbor's trembling sword and lift each of the Nine with bare fingers, singing the exact Aulëan release-cadence so not one rune fractures. Celebrimbor stares in stunned silence, seeing Mairon still breathing inside the Dark Lord.",
                        "next": "enc_212",
                        "des": ("Craft_Sorcery", 0.55, "pCelebrimbor_Craft", 0.45, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pCelebrimbor_Fair", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your reverent handling spares both the Nine and the great silver forge-books beside them. Ordering your captains to extinguish the guildhall roof, you take Celebrimbor into honorable custody — keeping alive the narrow thread of a future reconciliation.",
                        "next": "enc_211",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Even your spotless technical mastery cannot erase the fiery brand of the One Ring pulsing upon your finger. Celebrimbor watches the Nine chime softly toward your hand and weeps for the sheer beauty you have yoked to dominion.",
                        "next": "enc_212",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.40, 0.05, ("Craft_Sorcery", 0.30, -0.28)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("pCelebrimbor_Fair", -0.06),
                            ("Domination_Mercy", 0.06),
                            ("pFeanor_Craft", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_209",
        "title": "The Nine Seized, the Seven Wrung in Fire",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "Inside the smoke-blackened courtyard of the House of the Mírdain, the Nine Rings lie stacked "
            "upon an iron tray beside your throne — nine circles of white gold and dark gem humming softly "
            "in obedience to the One upon your finger. Yet seven more of the rings you helped shape remain "
            "unaccounted for, and three greater bands haunt your fury beyond reach. Chained to a cracked "
            "pillar of Eregion marble, Celebrimbor bleeds silently from shattered knuckles, his proud gaze "
            "fixed past your burning eyes toward the eastern peaks. You know the torment of Angband's old "
            "dungeons and the colder scalpel of mental probes alike; now you bend your full will to wrench "
            "the Seven from his keeping."
        ),
        "options": [
            {
                "text": "Apply relentless iron torment and Ring-fueled dread until Celebrimbor breaks and reveals the vaults of the Seven.",
                "reactions": [
                    {
                        "text": "Hour by bitter hour you strip away Celebrimbor's endurance beneath heated tongs and the scorching weight of the One Ring. At last, choking through ruin, he yields the secret crypts where six of the Seven lie buried — knowing Durin's own ring already passed eastward into Khazad-dûm.",
                        "next": "enc_211",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.14),
                            ("Ring_Anchor", 0.10),
                            ("pCelebrimbor_Fair", -0.14),
                            ("pCelebrimbor_Craft", -0.10),
                        ],
                    },
                    {
                        "text": "Your sappers pry the mosaic flagstones from the vault Celebrimbor confessed and lift the heavy silver-bound chest into the firelight. Sixteen rings of power now answer your hand — yet when you press for the Three, the broken smith locks his teeth and refuses another word.",
                        "next": "enc_212",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.06),
                            ("pKhamul_Anchor", 0.10),
                            ("pElendil_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Even through agony, Celebrimbor's confession carries one barbed sting: the Seven were lesser works of apprentices and alloy-tests, expendable beside the unstained Three. Fury at his contempt hardens your cruelty into a cold, methodical glare.",
                        "next": "enc_211",
                        "des": ("Order_Chaos", 0.40, "FairForm_Terror", -0.40, 0.05, ("Morgoth_Echo", 0.25, -0.28)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pCelebrimbor_Fair", -0.10),
                            ("p2Galadriel_Cel_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dissect his memories with surgical Aulëan mental resonance rather than crude chains, tracing every vault through shared craft.",
                "reactions": [
                    {
                        "text": "Resting two cool fingers upon Celebrimbor's brow, you hum the exact tempering-chords you once taught him at the silver crucibles. His mind recoils too late: through familiar acoustic memory you follow the exact harmonic echo of the Seven straight to their buried chambers.",
                        "next": "enc_212",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.06),
                            ("Morgoth_Echo", -0.08),
                            ("pCelebrimbor_Craft", -0.06),
                        ],
                    },
                    {
                        "text": "By turning shared artistry into an instrument of extraction, you uncover the Seven intact without turning the guildhall into an Angband slaughterhouse. Yet Celebrimbor shudders with deeper horror at how effortlessly your intellect violates memory itself.",
                        "next": "enc_211",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("pCelebrimbor_Fair", -0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Where your mind sweeps the resonance of the Seven, you also touch a faint, aching sorrow for the broken fellowship between you. You retrieve the six hidden rings cleanly — yet hesitate a fraction of a second before tearing into his innermost sanctuary for the Three.",
                        "next": "enc_212",
                        "des": ("FairForm_Terror", 0.40, "pCelebrimbor_Craft", 0.35, 0.05, ("Domination_Mercy", 0.0, -0.28)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Lay the One Ring directly against Celebrimbor's open palm, letting the Binding fire burn through the Nine and Seven simultaneously.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.05, "Morgoth_Echo", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "Black Speech light blazes across the courtyard as the One answers its sibling alloys through living flesh. Beneath the northern mosaic the buried Seven shriek in metallic sympathy, betraying their own hiding-vault before Celebrimbor can utter a sound.",
                        "next": "enc_211",
                        "des": ("Ring_Anchor", 0.55, "Morgoth_Echo", 0.40, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("FairForm_Terror", -0.10),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "The terrible harmonic shock forces the Seven out of hiding and leaves a livid brand across Celebrimbor's palm — yet the counter-surge of pure Noldorin will snaps back up your own arm, proving the Three Rings stand beyond simple magnetic theft.",
                        "next": "enc_212",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", -0.35, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("pCelebrimbor_Fair", -0.10),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "As the Nine and newly unearthed Seven chime together around your feet, your Orc-captains drop to their knees in superstitious dread. You stand sovereign over sixteen rings of power — already measuring which proud mortal kings and Dwarf-lords will wear your gilded nooses.",
                        "next": "enc_211",
                        "des": ("Domination_Mercy", 0.45, "pKhamul_Anchor", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pKhamul_Anchor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pPharazon_Dom", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_210",
        "title": "The Unbroken Silence of the Three",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Dusk settles crimson over the shattered colonnades of Ost-in-Edhil, and still Celebrimbor "
            "has not surrendered a single name or road for the Three. Though the Nine and the Seven lie "
            "locked inside your iron chest, Vilya, Narya, and Nenya — the crowning masterpieces wrought "
            "without your touch — remain free in Eldar hands, capable of healing wounds and defying decay "
            "beyond your grasp. Breathing raggedly through torn ribs, Celebrimbor lifts his blood-streaked "
            "chin and mocks you in crisp Quenya: the Three are gone to hearts you can neither corrupt nor "
            "fathom. Your vanguard captains await your decree for the defiant lord of the Gwaith-i-Mírdain."
        ),
        "options": [
            {
                "text": "Put Celebrimbor to death by Orc-arrows and hoist his pierced body upon a high pike-pole as the terror-banner of your vanguard.",
                "reactions": [
                    {
                        "text": "Black-feathered shafts quench the last defiant ember in Fëanor's house. Raised high upon a blood-soaked ash-pole ahead of your iron columns, Celebrimbor's ruined form freezes every Elven sentry from Hollin to the Lhûn in speechless horror — an unforgettable monument to Gorthaur's wrath.",
                        "next": "enc_211",
                        "des": ("Domination_Mercy", 0.55, "FairForm_Terror", -0.45, 0.14),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("pCelebrimbor_Fair", -0.14),
                            ("pElendil_Terror", -0.12),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "The grisly banner strikes icy shock into Gil-galad's forward pickets, yet it welds every quarrelsome realm of Elf and Dwarf into desperate unity. Even Durin's grim sentinels behind the eastern cliffs roar for vengeance at the sight of their murdered friend.",
                        "next": "enc_212",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Order_Chaos", -0.06),
                            ("pGaladriel_Guile", 0.10),
                            ("p2Galadriel_Cel_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "You watch the dead craftsman hoisted against the smoking sky without flinching, severing the last sentimental tether to Annatar's days in Ost-in-Edhil. If the Three Rings hide with Galadriel and Gil-galad, your legions will burn Eriador to the sea until they surface.",
                        "next": "enc_211",
                        "des": ("Ring_Anchor", 0.45, "FairForm_Terror", -0.40, 0.06, ("Domination_Mercy", 0.35, -0.26)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("pCelebrimbor_Craft", -0.12),
                            ("pElendil_Terror", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Execute him swiftly by your own blade as a defeated peer, then seal his body beneath the shattered pillars of his guildhall.",
                "reactions": [
                    {
                        "text": "You dismiss the jeering Orcs with a single lethal gesture and grant the grandson of Fëanor a clean stroke without desecration. Your captains question such austere restraint, yet you despise turning a master smith into crude Angband carrion.",
                        "next": "enc_212",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", 0.06),
                            ("pCelebrimbor_Craft", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Before your sword falls, Celebrimbor meets your eyes with bleak recognition — seeing an implacable lawgiver rather than a shrieking fiend. His death ends Eregion's guild cleanly, while your own cold discipline unnerves the watching spies of Lindon.",
                        "next": "enc_211",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pElendil_Terror", 0.06),
                            ("pCelebrimbor_Fair", -0.06),
                        ],
                    },
                    {
                        "text": "Denying your Orcs their blood-trophy sparks sullen murmurs through the ranks until the Ring snaps their jaws shut. You march north carrying sixteen rings and an austere reputation that makes even hostile Elves wary of your iron self-mastery.",
                        "next": "enc_212",
                        "des": ("Ring_Anchor", 0.40, "Domination_Mercy", -0.35, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("pKhamul_Autonomy", -0.08),
                            ("pCelebrimbor_Craft", 0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Deduce the true bearers of the Three from his involuntary flinches — Gil-galad, Círdan, and Galadriel — while keeping him chained in your baggage train.",
                "reactions": [
                    {
                        "text": "Every time you speak the names of Lindon's High King, the Shipwright of the Havens, and the Lady of Lórinand, a microscopic tremor flickers across Celebrimbor's bruised brow. You need no further confession: you know precisely whose gates must burn next.",
                        "next": "enc_211",
                        "des": ("Guile_Candor", 0.50, "pGaladriel_Guile", 0.35, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.08),
                            ("pGaladriel_Guile", 0.10),
                            ("p2Galadriel_Cel_Sauron", -0.08),
                            ("Domination_Mercy", 0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Hauling the captive Lord of Eregion behind your war-wagon gives you both a living hostage against Lindon and a constant intellectual goad. Even in chains, Celebrimbor warns that the Three will outlast every forge in Gorgoroth.",
                        "next": "enc_212",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", 0.35, 0.08, ("FairForm_Terror", 0.05, -0.26)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("p2Cel_Galadriel_Sauron", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your cold deduction chills Celebrimbor to the bone; realizing you have already guessed Galadriel and Gil-galad's secret stewardship of the Three, he sinks into silent prayer beneath his bruised ribs while your iron legions turn their shields toward the western rivers.",
                        "next": "enc_211",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pCelebrimbor_Fair", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Order your healers to bind Celebrimbor's wounds and guard him untouched inside an iron-warded pavilion, refusing to destroy the last living master of his art.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.25, "Craft_Sorcery", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "Your captains stare in disbelief as you command clean linen, spring water, and an untouched draughting-desk placed inside Celebrimbor's guarded tent. 'I did not cross Middle-earth to burn the finest hands since Fëanor,' you tell him quietly — and for the first time since Sammath Naur, he does not look away.",
                        "next": "enc_212",
                        "des": ("Craft_Sorcery", 0.55, "Domination_Mercy", -0.45, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Domination_Mercy", -0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pCelebrimbor_Fair", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "Preserving Celebrimbor alive forces you to post an entire elite cohort over his pavilion lest zealous Orcs or rescuing Elves breach it. Yet the quiet debates you hold by lamplight keep one faint spark of Aulë's open craft glowing amid the war.",
                        "next": "enc_211",
                        "des": ("FairForm_Terror", 0.45, "pCelebrimbor_Craft", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Order_Chaos", 0.08),
                            ("pAule_Mercy", -0.08),
                            ("Ring_Anchor", -0.04),
                        ],
                    },
                    {
                        "text": "Celebrimbor accepts the bandages with grim suspicion, convinced you keep him breathing only to pry out the Three by subtler guile. Even so, his survival sends a strange tremor through Eriador's rumors — hinting that Sauron's war may not end only in ash.",
                        "next": "enc_212",
                        "des": ("Guile_Candor", 0.40, "pCelebrimbor_Fair", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.08),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_211",
        "title": "The Axes of Durin and the Shutting of the Doors",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "Hardly have your columns wheeled out from the smoking ruins of Ost-in-Edhil to hunt Elrond's "
            "remnant than deep bronze war-horns thunder off the sheer cliffs of the Misty Mountains. The "
            "mithril-inlaid West-gate of Khazad-dûm swings wide beneath twin holly trees, and out pours a "
            "terrible phalanx of Durin's Folk in iron masks and dragon-helmets, flanked by silver-cloaked "
            "archers of Lórinand led across the passes by Amroth. Their heavy mattocks slam straight into "
            "your unprepared rear-guard, cleaving Orc-ranks like dry timber to buy Elrond's battered Elves "
            "a clear northern road. Before the Dwarves withdraw behind their mountain wall, you answer their blow."
        ),
        "options": [
            {
                "text": "Wheel your heavy shock-wings straight against the West-gate to crush Durin's folk before the Doors of Moria can swing shut.",
                "reactions": [
                    {
                        "text": "Your armored trolls and black-shielded levies crash into the Dwarven shield-wall beside the Sirannon's pools, drowning the stream in dark blood. Durin's champions yield ground foot by stubborn foot — yet their iron discipline holds just long enough for the last ranks to slip inside and seal the mithril Doors seamless into the cliff.",
                        "next": "enc_213",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", 0.06),
                            ("Craft_Sorcery", -0.06),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Though the sealed cliff-face mocks your battering-rams, you swear bitter enmity upon Khazad-dûm and command your Orcs to infest every high pass of the Misty Mountains forever — ensuring the Dwarves pay for their sally in three thousand years of siege.",
                        "next": "enc_214",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", -0.06),
                            ("pPharazon_Dom", 0.08),
                        ],
                    },
                    {
                        "text": "Hammering fruitlessly at the magic-sealed stone reminds you sharply of Aulë's stubborn workmanship in the Khazâd. You draw your bloodied legions off with cold fury — already resolving to bind the seven Dwarf-houses with rings of greed rather than blunt siege-engines.",
                        "next": "enc_213",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.35, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pAule_Craft", 0.06),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Screen the mountain gate with a disciplined holding force while turning your main iron tide swiftly west across Eriador.",
                "reactions": [
                    {
                        "text": "You refuse to bleed divisions against sheer granite. Letting Durin's Folk retreat behind their shut Doors — trapping themselves in the dark while cutting off Lórinand from Eriador — you swing your intact legions westward before Gil-galad can rebuild a single line.",
                        "next": "enc_213",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", 0.06),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Your swift pivot leaves Khazad-dûm sealed and isolated behind a ring of watchful mountain pickets overlooking the Sirannon, freeing forty thousand iron spears to sweep over Minhiriath and Cardolan before Númenor's relief sails can reach the western coast.",
                        "next": "enc_214",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.08, ("Order_Chaos", 0.30, -0.28)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.04),
                            ("pPharazon_Guile", 0.08),
                            ("pKhamul_Autonomy", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even as your vanguard marches west, you measure the mithril lettering etched across the sealed Doors of Durin — Celebrimbor's and Narvi's joint masterpiece — and archive its lesson on Dwarf-Elven alliances for future subversion.",
                        "next": "enc_213",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Order_Chaos", 0.08),
                            ("pGaladriel_Guile", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Cut off Amroth's Lórinand archers from the West-gate before they can retreat, probing their banners for any trace of Galadriel's Ring.",
                "reactions": [
                    {
                        "text": "Your black cavalry slices across the Sirannon gorge and mauls Amroth's flank before Durin's rearguard clears the bridge. No hidden gleam of Nenya appears among the dead — confirming Galadriel herself remains safely beyond the mountains, watching your advance from afar.",
                        "next": "enc_214",
                        "des": ("Guile_Candor", 0.45, "pGaladriel_Guile", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGaladriel_Guile", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("p2Galadriel_Cel_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Hunting the Sylvan archers along the rocky bank leaves the Dwarven column free to shut the mithril Doors without heavy loss, yet your captive Lórinand scouts reveal vital intelligence on Galadriel's hidden mountain paths winding over the snowy Redhorn Pass.",
                        "next": "enc_213",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", 0.06),
                            ("p2Cel_Galadriel_Sauron", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Pushing too deep beneath the cliff-shadow draws a furious volley of Dwarven quarrels from hidden murder-holes high above the holly trees. You pull back with charred banners, newly respectful of the granite teeth guarding the eastern ridge.",
                        "next": "enc_214",
                        "des": ("FairForm_Terror", -0.40, "Craft_Sorcery", 0.35, 0.05, ("Ring_Anchor", 0.20, -0.26)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", -0.06),
                            ("Autonomy_Fealty", 0.08),
                            ("pAule_Craft", 0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_212",
        "title": "The Hidden Gorge of Imladris",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far to the north beneath the snow-crowned shoulders of the Misty Mountains, Elrond Half-elven "
            "has gathered the bleeding remnant of Eregion inside a steep, pine-veiled cleft carved by the "
            "roaring Bruinen — Imladris, a secret stronghold hidden from the wide moorlands until a horseman "
            "almost tumbles over its rim. Your outriders locate the single narrow track descending through "
            "heather and birch, and already black arrows fall across the roaring gorge. Elrond cannot march "
            "out to break your siege, yet while Imladris breathes behind your flank, Lindon retains a blade "
            "poised over your northern roads. You weigh how deeply to spend blood on that mountain cleft."
        ),
        "options": [
            {
                "text": "Bottle Elrond tightly inside the Bruinen gorge with a ringed blockade force while marching your main army straight for the Lhûn.",
                "reactions": [
                    {
                        "text": "You ring the pine ridges with watch-fires, palisades, and ten thousand Orc-spears, turning Elrond's refuge into a gilded cage. With your northern flank cleanly sealed, your main tide surges westward across empty Eriador toward Gil-galad's last river-line.",
                        "next": "enc_213",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.35, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("Morgoth_Echo", -0.06),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Leaving Elrond besieged rather than broken preserves your assault divisions for the Grey Havens — yet behind your back, the Half-elven lord turns Imladris into an enduring fortress of memory and recovery that will haunt your designs for another Age.",
                        "next": "enc_214",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("FairForm_Terror", 0.06),
                            ("pElendil_Terror", 0.06),
                            ("pPharazon_Dom", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Your cold economy of force wins grudging admiration from your seasoned Easterling marshals: why shatter iron legions climbing steep pine ravines when Lindon's fall beside the sea will starve Imladris into quiet surrender without a single siege-ladder?",
                        "next": "enc_213",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.05, ("Domination_Mercy", 0.15, -0.26)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.06),
                            ("Morgoth_Echo", -0.06),
                            ("pKhamul_Autonomy", -0.08),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Hurl wave after wave of Orcs and trolls down the precipitous track to wipe out Elrond and Eregion's last survivors utterly.",
                "reactions": [
                    {
                        "text": "Three days of savage fighting choke the Bruinen's cascades with broken shields and blackened bodies. Elrond's outnumbered Noldor hold the narrow ford with terrible silver fire, bleeding your finest assault brigades and buying Lindon precious weeks while Númenor's sails fill in the west.",
                        "next": "enc_214",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Order_Chaos", -0.08),
                            ("FairForm_Terror", -0.10),
                            ("pElendil_Terror", -0.10),
                            ("pPharazon_Dom", 0.08),
                        ],
                    },
                    {
                        "text": "Your furious storm drives Elrond back to the last inner terraces and burns half his supply-stores, yet the sheer cliffs turn your numbers into a slaughter-pen. You pull off at dusk with crimson blades, leaving the wounded valley barely alive.",
                        "next": "enc_213",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", -0.06),
                            ("pCelebrimbor_Fair", -0.08),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Though Elrond's line refuses to snap, the sheer dread of your Ring-driven assault breaks the heart of half Eregion's refugees, convincing the surviving Eldar that no valley in Middle-earth will ever sleep safe while your Eye remains open.",
                        "next": "enc_214",
                        "des": ("Ring_Anchor", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("pElendil_Terror", -0.10),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Divert the upper snowmelt of the Bruinen with earthen dams and poisoned ash-slurry, testing whether engineering can drown Imladris without climbing a cliff.",
                "vis": make_metric_gate("Guile_Candor", 0.15, "Order_Chaos", 0.20, 1.15),
                "reactions": [
                    {
                        "text": "Your sappers throw timber-and-stone barrages across the high ravines before unleashing a grey wall of mud and snowmelt down the valley floor. Elrond's outer bridges snap like twigs — forcing him to retreat to the high caves while your western host sweeps past unmolested.",
                        "next": "enc_213",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                    {
                        "text": "The engineered flood ruins Imladris's first autumn harvest without costing you a single assault company — though the sight of clear mountain water turned to greasy ash-sludge deepens Elrond's cold loathing of your warped Aulëan genius.",
                        "next": "enc_214",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", 0.40, 0.08, ("Craft_Sorcery", 0.15, -0.26)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", -0.06),
                            ("pElendil_Terror", -0.08),
                            ("pCelebrimbor_Craft", -0.06),
                        ],
                    },
                    {
                        "text": "When spring thaws threaten your hasty dam-works, you calmly release the surge at dusk merely to mask your main army's silent disengagement toward the Gulf of Lune, leaving Elrond bracing for an attack that has already marched fifty miles west.",
                        "next": "enc_213",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Cel_Galadriel_Sauron", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_213",
        "title": "Eriador Drowned to the Banks of the Lhûn",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Ring_Anchor", "Greater Than or Equal To", -0.95),
        "prose": (
            "By the turn of the year 1699, the whole vast expanse of Eriador lies drowned beneath your "
            "banners from the Misty Mountains to the salt marshes of the west. Smoke pillars mark the "
            "abandoned hill-towns of Cardolan and the charred pine-heaths of Arthedain; only the deep, "
            "tide-swollen waters of the River Lhûn separate your iron siege-engines from the white quays "
            "of Mithlond. Across the grey channel, Gil-galad and Círdan stand shoulder to shoulder behind "
            "a thinning line of Noldorin spears, their faces turned repeatedly toward the western horizon "
            "where swift courier-barques vanished seeking Tar-Minastir's aid. One decisive stroke could "
            "finish the Eldar in Middle-earth before a single Númenórean keel sights land."
        ),
        "options": [
            {
                "text": "Hurl pontoon-bridges across the Lhûn under concentrated black-arrow volleys to storm Mithlond before help arrives.",
                "reactions": [
                    {
                        "text": "Timber rafts lashed with iron chains slam into the western bank as your legions swarm forward into the teeth of Noldorin lances. Gil-galad's shield-wall bends until the surf laps their heels — yet the fierce silver glare of Vilya and Narya holds the bridgehead just long enough for white sails to blossom on the horizon.",
                        "next": "enc_215",
                        "des": ("Domination_Mercy", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.10),
                            ("pElendil_Terror", -0.12),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Your relentless push breaks three outer harbor-wards along the eastern shore and sends Círdan's shipwrights scrambling to launch half-built vessels — yet committing your heavy reserves to the northern bank leaves your southern flank along the Gwathló dangerously thin and unscreened.",
                        "next": "enc_215",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.40, 0.08, ("Order_Chaos", 0.10, -0.28)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pElendil_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Standing amid the burning reed-beds beside the Lhûn, you feel the unmistakable chill of the unseen Three Rings holding Gil-galad's banner unbroken against your storm. Rage and cold awe sear together as the first Númenórean horns answer from the sea-mist.",
                        "next": "enc_215",
                        "des": ("Ring_Anchor", 0.50, "pElendil_Anchor", 0.35, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("Craft_Sorcery", 0.06),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Fortify the eastern banks of the Lhûn and pull half your host south toward Tharbad to guard the Gwathló crossings against sea-landings.",
                "reactions": [
                    {
                        "text": "Refusing to gamble everything on a river-crossing beneath watchful cliffs, you entrench your northern siege-line and wheel twenty thousand veterans south to brace the Greyflood fords. When Tar-Minastir's armada strikes, your precaution spares your core legions from total annihilation.",
                        "next": "enc_215",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pPharazon_Guile", 0.08),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                    {
                        "text": "Pulling back from the immediate storm of Mithlond lets Gil-galad catch his breath behind the river, yet your iron redoubts across Eriador strip the land bare of forage and give you solid defensive pivots when Ciryatur's tall ships appear.",
                        "next": "enc_215",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("pElendil_Terror", -0.06),
                            ("pPharazon_Dom", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your impatient marshals mutter bitterly at halting within bowshot of the Grey Havens, until your southern watch-beacons flare orange along the dark coast — vindicating your foresight as an ocean of white Númenórean sails crests the grey horizon.",
                        "next": "enc_215",
                        "des": ("Autonomy_Fealty", 0.45, "pPharazon_Dom", 0.35, 0.05, ("Guile_Candor", 0.20, -0.28)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("pAmandil_Guile", 0.08),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Proclaim yourself King of Men and Lord of the Earth across conquered Eriador, summoning the native tribes to swear fealty against western invaders.",
                "reactions": [
                    {
                        "text": "From the standing stones of Tyrn Gorthad to the timber-fords of Tharbad, your heralds read out the iron charter of Sauron, Sovereign of Middle-earth. Thousands of cowed hillmen and forest-dwellers kneel before your crown — yet the proud title ignites mortal outrage in Armenelos.",
                        "next": "enc_215",
                        "des": ("Autonomy_Fealty", 0.50, "FairForm_Terror", 0.35, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pPharazon_Dom", 0.14),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Framing the Elves and sea-lords as alien usurpers binds the resentful folk of Enedwaith tightly to your baggage-trains. Even when Westernesse's steel bows break your front lines, native guides will smuggle your remnant down secret south-trails.",
                        "next": "enc_215",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pPharazon_Guile", 0.10),
                            ("pAmandil_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Clad in dark burnished gold rather than Morgoth's jagged soot, you receive homage from trembling Eriador chieftains under a crimson sun — already recognizing that the true rivalry of the Second Age lies not with fading Elves, but with the mortal kings of Númenor.",
                        "next": "enc_215",
                        "des": ("FairForm_Terror", 0.45, "pPharazon_Dom", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pPharazon_Dom", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_214",
        "title": "The Great Armament of Tar-Minastir",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the spring of 1700, the western sea turns white from horizon to horizon. Tar-Minastir, "
            "eleventh King of Númenor, has answered Gil-galad's desperate plea with an armada unlike "
            "anything seen since the War of Wrath: towering bronze-prowed dromonds flying the star-banner "
            "of Westernesse under Admiral Ciryatur. Half the fleet drops anchor inside the Gulf of Lune "
            "to reinforce Mithlond; the other half drives straight up the wide mouth of the Gwathló at "
            "Lond Daer, disgorging seven-foot-tall Dúnedain armed with hollow-steel bows whose black "
            "arrows outrange every engine in your camp. For the first time in a millennium, a mortal host "
            "threatens to break your iron legions in open field."
        ),
        "options": [
            {
                "text": "Hurl your Orc-legions and Easterling horse straight at Ciryatur's landing beaches along the Gwathló before his ranks can form.",
                "reactions": [
                    {
                        "text": "Your vanguard charges across the shingle flats into a hurricane of steel-bow volleys that punch straight through triple iron shields. The Númenóreans stand taller and steadier than any Men you have ever fought, mowing down your front cohorts until your wings stagger back toward Sarn Ford.",
                        "next": "enc_215",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", -0.06),
                            ("pPharazon_Dom", 0.12),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Though Ciryatur's armored marines hold the landing quays, your ferocious shock buys crucial hours for your siege-treasury — including the iron coffers holding the Nine and the Seven — to be loaded onto swift wagons for the southern road.",
                        "next": "enc_215",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("pPharazon_Dom", 0.10),
                        ],
                    },
                    {
                        "text": "You watch black-fletched steel arrows rain with terrifying precision from the tall bronze-plated ship-castles and feel cold humiliation harden into crystalline calculation: brute Orc numbers and heavy iron rams will never drown Westernesse by open battle alone.",
                        "next": "enc_215",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("pPharazon_Guile", 0.12),
                            ("pPharazon_Dom", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Torch the coastal bridges and conduct a fighting withdrawal inland toward Tharbad, drawing Ciryatur away from his ships' great bows.",
                "reactions": [
                    {
                        "text": "Burning granaries and timber crossings behind you, you pull your bloodied divisions inland up the Greyflood to meet your northern corps. Ciryatur pursues relentlessly across the blackened heath, closing the jaws of a terrible battle at the river fords of the Gwathló.",
                        "next": "enc_215",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("Domination_Mercy", 0.06),
                            ("pAmandil_Guile", 0.08),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your scorched-earth retreat across Minhiriath denies Westernesse's tall cavalry fresh forage and preserves your Ring-guarded household cohorts intact, even as Gil-galad bursts furiously out from the Lhûn behind your northern heels to drive you southward toward Tharbad.",
                        "next": "enc_215",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.08, ("Order_Chaos", 0.25, -0.28)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Retreating step by measured step through the smoking marsh-tracks, you study every gilded banner, silver trumpet-call, and bronze armor-seam of the proud Dúnedain — already noting the fatal mortal hunger for dominion gleaming beneath their tall sea-helms.",
                        "next": "enc_215",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Guile", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Craft_Sorcery", 0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Raise storm-mists and volcanic gloom over the coast through dark sorcery to blind the Númenórean fleet and cover a counter-ambush.",
                "reactions": [
                    {
                        "text": "Cold grey fog rolls thick off the marshes at your Ring's command, swallowing Ciryatur's signal-lanterns and letting your vanguard hack loose an isolated landing column. Yet a clean western wind off the Sundering Seas shreds your spell by noon, exposing your flanks to steel-bow fire.",
                        "next": "enc_215",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.10),
                            ("pElendil_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "The unnatural darkness unnerves the younger sea-captains and buys you precious hours to smash a forward supply barge, though the veteran lords of Númenor hold their ranks with eerie stillness — reminding you painfully of the Faithful blood of Edain heroes.",
                        "next": "enc_215",
                        "des": ("Ring_Anchor", 0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even through the swirling spell-haze you feel the Valar's faint sea-breeze pressing back against your storm-craft. Gritting your teeth, you pull your battered regiments toward the Gwathló crossings, knowing the ocean itself still favors Westernesse.",
                        "next": "enc_215",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.35, 0.05, ("Morgoth_Echo", 0.20, -0.28)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", -0.06),
                            ("Craft_Sorcery", -0.08),
                            ("pPharazon_Dom", 0.08),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch an ornate truce-envoy to Ciryatur's flagship proposing a partition of Middle-earth between Númenor's coasts and your eastern empire.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.05, "pPharazon_Dom", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.20, "FairForm_Terror", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Ciryatur tears your gilded parchment cleanly in half and casts it into the tide: Tar-Minastir does not bargain with the servant of Morgoth. Yet several younger Númenórean nobles aboard his quarterdeck murmur softly at your offer of untaxed eastern tribute — planting a seed of envy that will rot Westernesse within a millennium.",
                        "next": "enc_215",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Dom", 0.45, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Dom", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Though the admiral spurns your truce with steel contempt, the formal parley delays his inland disembarkation by a full tide — allowing your wagons to clear the marsh-roads before the iron vise snaps shut at Tharbad.",
                        "next": "enc_215",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pAmandil_Guile", 0.08),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                    {
                        "text": "Hearing Ciryatur name you merely Morgoth's thrall stings your pride deeper than any hollow-steel shaft. You recall your herald with glacial fury — swearing that one day the kings of Númenor will beg on their knees for the counsel they spat upon today.",
                        "next": "enc_215",
                        "des": ("Autonomy_Fealty", 0.50, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("FairForm_Terror", 0.06),
                            ("pKhamul_Autonomy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_215",
        "title": "The Breaking at the Gwathló and the Oath Against Westernesse",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "At the mud-churned crossings of the River Gwathló near Tharbad, the War of the Elves and "
            "Sauron breaks against your banners in crimson ruin. Driven south from the Lhûn by Gil-galad's "
            "relentless pursuit and struck squarely in the flank by Ciryatur's fresh Númenórean host, your "
            "great Eriador army shatters across the flooded reed-beds. With barely a bloodied household "
            "guard still around your saddle — clutching the iron chest of the Nine and the Seven beneath "
            "your torn cloak — you hack clear southward toward Calenardhon and the dark passes of Mordor. "
            "Behind you Eregion still smolders, and the tall white sails of Westernesse glint like knives "
            "along the western river. Before the gate of Gorgoroth closes behind you for a thousand years, "
            "one decisive oath — or one last astonishing reversal of craft — seals the Second Age."
        ),
        "options": [
            {
                "text": "Swear cold, undying vengeance upon Westernesse and ride back to Barad-dûr to distribute the Nine and the Seven.",
                "reactions": [
                    {
                        "text": "Gazing back across the smoke-stained river toward Ciryatur's gleaming standards, you lay your Ring-clad palm over your heart and swear that Númenor shall drown by its own pride before your throne falls. Riding east into Mordor's shadow with sixteen rings locked safe in your saddle, you begin the long, patient snare of Men and Dwarves.",
                        "next": "enc_216",
                        "des": ("Domination_Mercy", 0.50, "Ring_Anchor", 0.45, 0.14),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_15_nine_and_seven"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pPharazon_Dom", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "You yield Eriador without panic, counting the true ledger of the campaign: Ost-in-Edhil is dust, sixteen rings of power are yours, and you have taken the exact measure of Númenor's steel. Beneath Barad-dûr's dark spires, your next war will be fought with crowns and terror rather than open spears.",
                        "next": "enc_216",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_15_nine_and_seven"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("pKhamul_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Humiliation at mortal hands burns hotter than any dragon-fire inside your immortal veins. Entering the Morannon with your broken guard, you vow never again to underestimate the Edain of the Sea — and turn at once to the nine mortal lords waiting in the East and South for your gilded gifts.",
                        "next": "enc_216",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.40, 0.06, ("Domination_Mercy", 0.25, -0.28)),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_15_nine_and_seven"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pPharazon_Dom", 0.12),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Abandon open conquest in the West altogether and turn eastward to forge an unbreakable empire of tribute, rings, and wraith-craft.",
                "reactions": [
                    {
                        "text": "Let Gil-galad guard his empty marshes and Tar-Minastir boast over burnt reed-beds. Crossing the Anduin by night, you pivot your entire ambition toward Rhûn, Haradwaith, and the dark kings of Men — where nine golden bands will build a shadow-court no fleet can ever reach.",
                        "next": "enc_216",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_15_nine_and_seven"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("pKhamul_Autonomy", -0.08),
                            ("Craft_Sorcery", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "The disaster on the Gwathló proves that iron armies alone shatter against sea-power and Eldar rings. Riding through the ash-mists of Dagorlad, you resolve to invert Eregion's craft into pure wraith-dominion — turning nine proud mortal kings into undying extensions of your own hand.",
                        "next": "enc_216",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_15_nine_and_seven"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.14),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("p2Khamul_Elendil_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "You leave behind a silent network of loyal Enedwaith spies along the Greyflood before disappearing behind the Ephel Dúath. When the West hears your name again, your dominion over the East and South will already span half the world.",
                        "next": "enc_216",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_15_nine_and_seven"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("pAmandil_Guile", 0.08),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Study the exact flaw of Westernesse in bitter silence, plotting how Annatar's fair voice can poison Númenor from within.",
                "reactions": [
                    {
                        "text": "Even through defeat, your keen mind spots the fatal crack inside Tar-Minastir's splendid armada: these towering men love glory, dread aging, and already envy the undying Elves they came to save. Slipping back into Mordor, you smile thinly — for mortal fear of death is a far deadlier weapon than Orc-steel.",
                        "next": "enc_216",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_15_nine_and_seven"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pPharazon_Guile", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pPharazon_Dom", 0.08),
                        ],
                    },
                    {
                        "text": "You gather every captured Númenórean helm, chart, and sea-chronicle from the Gwathló dead and ride southeast behind the ash-veil. First the Nine and the Seven will build your continental fortress; then your velvet tongue will wait for a prouder King of Westernesse to knock at your door.",
                        "next": "enc_216",
                        "des": ("FairForm_Terror", 0.45, "pPharazon_Guile", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_15_nine_and_seven"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pPharazon_Guile", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("pAmandil_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Refusing to let blind rage cloud your Aulëan logic, you enter Barad-dûr not as a broken fugitive, but as an architect revising a flawed blueprint. The Elves held their Havens only by borrowing mortal shields — and mortal hearts are infinitely easier to bend.",
                        "next": "enc_216",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.05, ("FairForm_Terror", 0.20, -0.28)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_15_nine_and_seven"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pPharazon_Dom", 0.08),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unmake the Binding claw before the last blood dries in Eregion and offer Celebrimbor's house an unbroken compact of open craft.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.42, "pCelebrimbor_Craft", "Greater Than or Equal To", 0.34),
                "reactions": [
                    {
                        "text": "Halting upon the ridge above the Glanduin, you draw the One Ring off and cleave its hidden Aulëan release-seam with a silver chisel. The Black Speech unravels into harmless sparks, leaving a pure harmonic keystone as you ride back under white truce with the intact Sixteen to heal Ost-in-Edhil's schism.",
                        "next": "page_end_architect_of_eregion",
                        "des": ("Craft_Sorcery", 0.55, "pCelebrimbor_Craft", 0.55, 0.10),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pCelebrimbor_Craft", 0.14),
                            ("Domination_Mercy", -0.14),
                            ("Morgoth_Echo", -0.14),
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Your hand trembles above the plain gold band, longing for the sunlit benches of Ost-in-Edhil — yet the coercive marrow you poured into Sammath Naur bites back into your palm like living fire. You cannot bear to unmake your own sovereignty; closing your fist around the unbroken Ring, you turn grimly east toward Mordor.",
                        "next": "enc_216",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.45, 0.06),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_15_nine_and_seven"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("pCelebrimbor_Craft", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your white-flagged herald rides north toward the ruins of Hollin bearing your plea for an open compact — only to meet Ciryatur's steel arrows and Gil-galad's icy refusal across the flooded plain. Too much ash divides Annatar from the Eldar now; with bitter finality, you spur your horse back toward Barad-dûr.",
                        "next": "enc_216",
                        "des": ("pElendil_Terror", -0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_15_nine_and_seven"],
                        "deactivate_spools": ["spool_14_war_elves"],
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("pPharazon_Dom", 0.10),
                            ("Craft_Sorcery", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_14_encounters(start_index: int = 200) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_14_war_elves",
        specs=SPOOL_14_SPECS,
        start_creation_index=start_index,
        act_num=14,
    )
