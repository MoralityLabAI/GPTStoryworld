#!/usr/bin/env python3
"""Act V · Annatar, Lord of Gifts & The Rings of Power (enc_056 .. enc_070).
From five hundred years of silence through the Fair Mask, Lindon's closed gates,
Galadriel's scrutiny, Celebrimbor's workshops in Ost-in-Edhil, the Sixteen and
the One in Sammath Naur, the sack of Eregion, and Tar-Minastir at the Gwathló."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


ACT5_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_056",
        "title": "Five Hundred Years of Silence",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Five hundred winters have turned since Beleriand broke beneath the western wave and the Host of the "
            "West folded its white banners at the Grey Havens. Through all those centuries you kept silent in the "
            "wide eastern marches, walking unnamed among the stone valleys of Rhûn and the ringed ash-plain of "
            "Mordor, weighing what survived the ruin of Morgoth's war. Once more the Valar have withdrawn behind "
            "the Pelóri, leaving Middle-earth to mend its own scars while Men wander leaderless and the last "
            "High Elves linger west of the Misty Mountains, aching as the seasons thin their light. Watching a "
            "caravan of mortal smiths smelt brittle bog-iron beside a broken culvert, you feel the ancient "
            "Aulëan hunger wake afresh in your mind. Brute conquest shattered Angband; this time, if Arda is to "
            "be ordered cleanly, you must first study the minds of the Eldar who remain."
        ),
        "options": [
            {
                "text": "Cross the Misty Mountains in quiet disguise, surveying the surviving Elven realms before showing your face.",
                "reactions": [
                    {
                        "text": "Slipping over the Redhorn passes in grey cloak and measured gait, you count every forge-smoke in Eregion and every white mast along the Gulf of Lune. You note which lords mourn Valinor most keenly and where craft burns hotter than caution, shaping your approach before a single herald speaks your name.",
                        "next": "enc_057",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRead_Celebrimbor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("p2Sauron_Mask_Eregion", -0.06),
                        ],
                    },
                    {
                        "text": "Your silent circuit reveals a rift sharper than any mountain ridge: Lindon clings to Gil-galad's martial vigilance, whereas the jewel-smiths of Ost-in-Edhil already trade mithril with Khazad-dûm and hunger for lore no Vala has sent them. You smile in the frosty dusk, knowing precisely which gate will yield.",
                        "next": "enc_057",
                        "des": ("pRead_Celebrimbor", 0.45, "Craft_Sorcery", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pRead_Celebrimbor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pTrust_Annatar", 0.08),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "Near the blue skirts of Ered Luin, Lindon's border-wardens catch the cadence of an unfamiliar traveler who walks without lantern or weariness. Though you slip away cleanly, word reaches Gil-galad's court that a tall stranger out of the East has begun measuring the western coasts.",
                        "next": "enc_058",
                        "des": ("pSuspicion_Annatar", 0.40, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pSuspicion_Annatar", 0.08),
                            ("pDread_Sauron", 0.08),
                            ("pRead_Elendil", 0.10),
                            ("Guile_Candor", -0.04),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Send ahead open envoys bearing silver charts and word of a luminous counselor returning to heal Arda's wounds.",
                "reactions": [
                    {
                        "text": "Your heralds travel by sunlit roads rather than shadow, bearing bronze astrolabes and clean treatises on water-lifting and ore-refining. In the markets of Eriador, Elves murmur that perhaps the Lords of the West have not forgotten Middle-earth after all — preparing the ground before you ever step into sight.",
                        "next": "enc_058",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", -0.30, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pTrust_Annatar", 0.10),
                            ("Guile_Candor", -0.06),
                            ("p2Celebrimbor_Motive_Annatar", 0.10),
                            ("pSuspicion_Annatar", -0.06),
                        ],
                    },
                    {
                        "text": "Gil-galad receives your envoys with icy courtesy, noting that genuine messengers of Manwë sail out of the West rather than marching down from the wild lands behind the Misty Mountains. Your boldness buys immediate audience at Lindon, yet wakes Elrond's quiet alarm before you even speak.",
                        "next": "enc_058",
                        "des": ("pDread_Sauron", 0.40, "pSuspicion_Annatar", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pSuspicion_Annatar", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("p2Sauron_Mask_Eregion", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "While Lindon's captains debate your letters, a copy of your silver smelting-notes passes from hand to hand until it reaches Celebrimbor's bench in Ost-in-Edhil. Even before you choose a public name, the finest smith of the Noldor has begun awaiting a peer worthy of his anvil.",
                        "next": "enc_057",
                        "des": ("Craft_Sorcery", 0.45, "pTrust_Annatar", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pTrust_Annatar", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pRemorse_Sauron", 0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Spend a final winter in the eastern hills refining your craft alone, testing whether healing Arda truly requires chains.",
                "reactions": [
                    {
                        "text": "In a cold granite cavern above the Anduin's eastern tributaries, you hammer copper and star-iron into clean instruments of measure rather than weapons. The work steadies your hand and cools the last ember of Morgoth's spite, leaving you half-convinced that order won through teaching can outlast fear.",
                        "next": "enc_057",
                        "des": ("Craft_Sorcery", 0.45, "pRemorse_Sauron", 0.40, 0.08, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pRemorse_Sauron", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Each clean equation you draft ends in the same stubborn flaw: mortal kings squander your canals in two generations, and Elves quarrel over pride before a bridge is half-paved. By spring your patience has hardened into steel — teaching will open the door, yet only binding law will keep it shut.",
                        "next": "enc_057",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Aule_Hope_Mairon", -0.06),
                        ],
                    },
                    {
                        "text": "Delayed by your solitary experiments, you reach the western borders just as Gil-galad convenes a spring council on the creeping shadows of the East. Stepping straight onto the coast road, you choose to test the High King's measure before approaching the Noldorin smiths inland.",
                        "next": "enc_058",
                        "des": ("Autonomy_Fealty", 0.40, "pRead_Elendil", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("p2Eonwe_Mercy_Sauron", 0.06),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Reopen the quiet trade-paths of Men in Eriador first, binding mortal chieftains with tribute and whispers before facing the Elves.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Before any Elf-lord sees your face, a dozen hill-forts along the Greyflood already pay tithes in charcoal, grain, and iron ore to a veiled benefactor from the dawnlands. Their prosperity looks harmless from afar, yet gives you a silent web of couriers and eyes all the way to the Gwathló.",
                        "next": "enc_057",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Pharazon", 0.06),
                        ],
                    },
                    {
                        "text": "Númenórean timber-captains anchored near Lond Daer notice the sudden discipline of the wild hill-folk and carry dark reports westward to Gil-galad. When you ride toward the Gulf of Lune, you already feel the High King's suspicion sharpening like salt wind off the sea.",
                        "next": "enc_058",
                        "des": ("pDread_Sauron", 0.40, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pDread_Sauron", 0.10),
                            ("pSuspicion_Annatar", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pRead_Pharazon", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Your ordered granaries and clean iron plowshares earn unfeigned gratitude from scattered mortal clans who had known only hunger since Beleriand sank. Watching them prosper under measured statutes confirms your belief that Middle-earth needs a master far more than it needs distant Valarin pity.",
                        "next": "enc_057",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("p2Aule_Hope_Mairon", 0.06),
                            ("pTrust_Annatar", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_057",
        "title": "The Fair Mask — Choosing the Name Annatar",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Beside a still tarn beneath the western eaves of the Misty Mountains, you look into cold star-mirroring "
            "water and compose the vessel you will wear before the High Elves. No soot of Angband may cling to your "
            "hem, no shadow of the werewolf-tower darken your brow. Drawing upon the deep memory of Mairon before "
            "his fall, you weave a raiment of tall, luminous proportion: pale gold at the collar, clear grey eyes "
            "steadied by ancient patience, hands clean as quenched silver. A face alone will not persuade the Noldor; "
            "you must also choose the name and provenance that will ring truest in their ears. *Aulendil*, friend of "
            "Aulë; *Artano*, the High-Smith; or *Annatar*, the Lord of Gifts, sent eastward to preserve Middle-earth "
            "from fading. Every syllable will be weighed by minds that once beheld the Light of the Trees."
        ),
        "options": [
            {
                "text": "Assume the name Annatar, Lord of Gifts, presenting yourself as an emissary of the Valar sent to stay the Fading.",
                "reactions": [
                    {
                        "text": "The title settles around your shoulders like spun gold. You pitch your voice half a tone gentler than command, speaking of grief for Arda's slow dimming rather than conquest. When you step onto the sunlit road toward Ost-in-Edhil, even birds settle unafraid along the holly hedges.",
                        "next": "enc_060",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pTrust_Annatar", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", 0.12),
                            ("pSuspicion_Annatar", -0.06),
                        ],
                    },
                    {
                        "text": "Your luminous mask charms the wandering merchants and border-singers of Eriador, yet the claim to bear Manwë's commission travels swiftly to Lady Galadriel's ears. She knows every herald who sailed west with Eönwë — and waits beside Eregion's river to test your words face to face.",
                        "next": "enc_059",
                        "des": ("pSuspicion_Annatar", 0.45, "p2Sauron_Mask_Eregion", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pSuspicion_Annatar", 0.10),
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.08),
                        ],
                    },
                    {
                        "text": "Wearing the fair guise of Mairon again brings an unexpected, almost aching clarity. For a fleeting hour beside the tarn, the promised gifts feel less like bait than like a genuine cure for a worn-out continent — until your cold arithmetic reminds you who must govern the cure.",
                        "next": "enc_060",
                        "des": ("Order_Chaos", 0.40, "pRemorse_Sauron", 0.35, 0.04, ("Domination_Mercy", -0.05, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("pTrust_Annatar", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Call yourself Aulendil, a wandering master of Aulë's elder house who seeks no throne, only worthy apprentices.",
                "reactions": [
                    {
                        "text": "By claiming kinship with Aulë's forge rather than Manwë's heralds, you speak a truth so near the bone that not even an Elf-lord's mind-sight detects a crude lie. Celebrimbor's smiths hear of a craftsman who knows the old Valinórean tempering ratios and throw open Eregion's gates.",
                        "next": "enc_060",
                        "des": ("Craft_Sorcery", 0.50, "pTrust_Annatar", 0.35, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pTrust_Annatar", 0.14),
                            ("pRead_Celebrimbor", 0.10),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("p2Celebrimbor_Motive_Annatar", 0.10),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Calling yourself Aulendil honors your truest lineage, yet Galadriel remembers too well which foremost Maia of Aulë vanished into the North before the Awakening of the Elves. Her scouts intercept your approach near the Glanduin, summoning you to her silver pavilion before you reach the guildhall.",
                        "next": "enc_059",
                        "des": ("p2Sauron_Mask_Eregion", 0.45, "pSuspicion_Annatar", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pSuspicion_Annatar", 0.12),
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "You strip away every ornamental crown and approach wearing simple grey smith's linen, letting the geometry of your diagrams testify for you. The restraint steadies your own pride, proving you can still command awe by skill alone without brandishing terror.",
                        "next": "enc_060",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pSuspicion_Annatar", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave subtle glamour into your countenance, mirroring the hidden longing of each Elf-lord who looks upon you.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "FairForm_Terror", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "You tune your fair aura like a burnished mirror: to ambitious apprentices you look like Tirion reborn, and to Celebrimbor you carry the calm authority his own house lacked after Fëanor's oath. The enchantment holds seamlessly as you cross the silver bridge into Ost-in-Edhil.",
                        "next": "enc_060",
                        "des": ("Guile_Candor", 0.50, "p2Celebrimbor_Motive_Annatar", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pTrust_Annatar", 0.14),
                            ("p2Celebrimbor_Motive_Annatar", 0.14),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "The mirror-glamour is exquisite, yet Galadriel was taught by Melian how to feel woven illusion against the skin. The instant your sheen brushes the boundary of Eregion, she turns northward from her terrace and demands a private reckoning with this too-luminous visitor.",
                        "next": "enc_059",
                        "des": ("pResonance_Sauron", 0.40, "p2Sauron_Mask_Eregion", 0.45, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Sauron_Mask_Eregion", 0.14),
                            ("pSuspicion_Annatar", 0.12),
                            ("pResonance_Sauron", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.04),
                        ],
                    },
                    {
                        "text": "Pouring subtle sorcery into a fair guise drains a noticeable thread of native ease; you feel the seam where persuasion ends and subtle compulsion begins. Still, the mask fits tightly enough to turn ordinary caution aside across all Eriador.",
                        "next": "enc_060",
                        "des": ("Craft_Sorcery", -0.35, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pTrust_Annatar", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Adopt the stately title Artano, High-Smith of the East, letting sovereign dignity speak louder than soft promises.",
                "reactions": [
                    {
                        "text": "You refuse to bow like a supplicant; as Artano you stride down the western road with the upright carriage of an immortal architect offering partnership between equals. Galadriel notes the imperious edge beneath your grace and steps directly into your path to challenge your intent.",
                        "next": "enc_059",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", -0.08),
                            ("pSuspicion_Annatar", 0.10),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.10),
                        ],
                    },
                    {
                        "text": "To the proud Noldor of Eregion, a lord who asks no pardon and speaks as Fëanor's intellectual peer strikes an irresistible chord. Celebrimbor rides out personally to meet Artano beside the Sirannon, intrigued by your austere refusal to flatter lesser minds.",
                        "next": "enc_060",
                        "des": ("pRead_Celebrimbor", 0.45, "Craft_Sorcery", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pRead_Celebrimbor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pTrust_Annatar", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Beneath the stern poise of Artano, a flicker of Angband's old iron chill lingers in your gaze. Galadriel's watchful retainers sense it instantly and close ranks along the silver bridge, turning your entry into Eregion into an immediate duel of wits.",
                        "next": "enc_059",
                        "des": ("FairForm_Terror", -0.40, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pSuspicion_Annatar", 0.12),
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_058",
        "title": "Closed Gates of Lindon — Gil-galad and Elrond",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "pSuspicion_Annatar", "Less Than or Equal To", 0.95),
        "prose": (
            "Where the silver towers of Forlond and Harlond watch the Gulf of Lune, the sea-wind carries the clean "
            "salt of the Straight Road — and the cold steel of a kingdom that refuses to forget Beleriand. High "
            "King Gil-galad meets you in an open marble court above the tide, his tall spear Aeglos resting near "
            "at hand, while young Elrond stands beside him in quiet council. In Elrond's clear grey eyes you catch "
            "an unsettling echo of both Melian's discernment and Lúthien's unyielding will. You offer them the "
            "healing lore of Annatar, Lord of Gifts, promising to arrest the grey fading of their coastal havens. "
            "Gil-galad does not raise his voice, yet his refusal is absolute: no emissary of Aman walks overland "
            "from the dark East without Ulmo's tide or Manwë's seal. Your mask has struck iron."
        ),
        "options": [
            {
                "text": "Accept the dismissal with serene regret, praising Gil-galad's caution while turning calmly east toward Eregion.",
                "reactions": [
                    {
                        "text": "You bow with unruffled grace, commending the High King for guarding his people so faithfully after Morgoth's long shadow. Your composure leaves Gil-galad without a pretext to seize you; though he seals letters of warning to every Elf-lord, your dignified departure already disarms half his tale in Eregion.",
                        "next": "enc_060",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pTrust_Annatar", 0.10),
                            ("pSuspicion_Annatar", -0.06),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Elrond's unwavering gaze follows you past the sea-gates, measuring the slight stiffness in your shoulders where courtesy masks wounded majesty. His swift courier reaches Galadriel beside the Glanduin three days before your arrival, priming her mind to pierce every layer of your fair guise.",
                        "next": "enc_059",
                        "des": ("pSuspicion_Annatar", 0.45, "p2Sauron_Mask_Eregion", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pSuspicion_Annatar", 0.12),
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("pDread_Sauron", 0.08),
                            ("pRead_Elendil", 0.10),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.08),
                        ],
                    },
                    {
                        "text": "As you walk back up the eastern hill-road, you file every detail of Lindon's harbor walls, spear-ranks, and signal-beacons into clean geometry. Gil-galad is no dreamer to be coaxed with silver filigree — when your reckoning with Lindon comes, it will require armies rather than rings.",
                        "next": "enc_060",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pRead_Elendil", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Speak directly to Elrond's scholarly grief over Arda's fading, testing whether Aulëan craft can divide counselor from king.",
                "reactions": [
                    {
                        "text": "You cite three obscure harmonic laws of stone and sea-silver that even Círdan's eldest loremasters have forgotten. Elrond listens with keen fascination — yet catches the subtle undertone of Melian's old rival beneath your cadence, urging Gil-galad to alert Galadriel at once.",
                        "next": "enc_059",
                        "des": ("pResonance_Sauron", 0.40, "Craft_Sorcery", 0.40, 0.08, ("Guile_Candor", 0.20, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pResonance_Sauron", 0.10),
                            ("pSuspicion_Annatar", 0.10),
                            ("p2Sauron_Mask_Eregion", 0.10),
                            ("pRead_Elendil", 0.10),
                        ],
                    },
                    {
                        "text": "Elrond declines your gift calmly, yet two junior Noldorin smiths from Eregion attending the court overhear your equation for binding starlight into mithril. They ride ahead to Ost-in-Edhil breathless with wonder, ensuring Celebrimbor's doors stand wide even as Lindon's swing shut.",
                        "next": "enc_060",
                        "des": ("pTrust_Annatar", 0.45, "p2Celebrimbor_Motive_Annatar", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pTrust_Annatar", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pRead_Celebrimbor", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Gil-galad steps sharply between you and his herald, his hand tightening on Aeglos as he commands you to depart Lindon before dusk. Your failed wedge leaves a clean sting of humiliation — and sharpens your resolve to find Elf-lords who value genius above prudence.",
                        "next": "enc_059",
                        "des": ("Domination_Mercy", 0.40, "pDread_Sauron", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.12),
                            ("pSuspicion_Annatar", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Challenge Gil-galad's insularity openly: ask why the High King prefers watching Middle-earth decay while waiting for Aman's ships.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.05, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Guile_Candor", "Less Than or Equal To", 0.45, "FairForm_Terror", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Your ringing candor silences the courtyard; for one sharp breath, several Noldorin nobles who dread leaving Middle-earth glance sideways at their King. Gil-galad's grey cloak snaps in the sea-breeze as he bars you from Lindon forever, yet your words fly east faster than his warnings.",
                        "next": "enc_060",
                        "des": ("Guile_Candor", -0.40, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", -0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pTrust_Annatar", 0.10),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.10),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Hearing the familiar note of imperious impatience beneath your fair voice, Gil-galad and Elrond exchange a single chill glance. Though they cannot prove who stands before them, their urgent dispatch puts Galadriel on high watch along every ford of the Glanduin.",
                        "next": "enc_059",
                        "des": ("pDread_Sauron", 0.45, "pSuspicion_Annatar", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pDread_Sauron", 0.12),
                            ("pSuspicion_Annatar", 0.12),
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("Guile_Candor", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you rebuke the High King's caution, a stern clarity in Gil-galad's reply catches you off guard: 'Better a fading realm that stays free than a gilded cage.' You leave the coast knowing this king will never bend without breaking.",
                        "next": "enc_059",
                        "des": ("pRead_Elendil", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Elendil", 0.14),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pRemorse_Sauron", -0.04),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_059",
        "title": "Galadriel's Piercing Scrutiny",
        "acceptability": make_gate_and("pSuspicion_Annatar", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Under the white arches of Ost-in-Edhil's riverside terrace, where holly-berries gleam against carved "
            "silverstone, you meet the one gaze in Middle-earth you cannot lightly deflect. Galadriel, daughter of "
            "Finarfin, stands tall beside Celeborn, her golden hair catching the crisp autumn light of Eregion like "
            "the remembered blend of Laurelin and Telperion. She learned patience and mind-craft at Melian's knee in "
            "Doriath, and she does not mistake fair features for clean intent. Around the colonnade, Celebrimbor's "
            "apprentices pause over their silver calipers to listen as she questions you softly about Aulë's workshops "
            "in Valinor — pressing on exact memories, testing the grain of your silence, searching for the iron echo "
            "of Angband beneath Lord Annatar's gracious smile. One false chord here, and Eregion's gates will close "
            "as tightly as Lindon's."
        ),
        "options": [
            {
                "text": "Answer with flawless, genuine memories of Valinor before the Darkening, letting truth itself shield your disguise.",
                "reactions": [
                    {
                        "text": "You speak of the exact scent of quenched copper in Aulë's southern court and the silver mist rising off Avallónë — memories no mortal spy or lesser demon could invent. Galadriel's eyes narrow; she feels the truth of your Valinórean roots yet still senses a cold void behind them, deepening her silent wariness.",
                        "next": "enc_061",
                        "des": ("FairForm_Terror", 0.45, "Craft_Sorcery", 0.40, 0.08, ("Guile_Candor", 0.25, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pTrust_Annatar", 0.12),
                            ("p2Sauron_Mask_Eregion", -0.08),
                            ("pSuspicion_Annatar", -0.06),
                            ("pRemorse_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Celebrimbor's listening smiths gasp softly as you describe lost tempering techniques from Eldamar, already half-captivated by your authority. Galadriel sees their enchantment instantly and knows her warnings will soon struggle against the Mírdain's fierce hunger for ancient craft.",
                        "next": "enc_062",
                        "des": ("p2Galadriel_Doubt_Celebrimbor", 0.45, "pTrust_Annatar", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pTrust_Annatar", 0.12),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pSuspicion_Annatar", 0.06),
                        ],
                    },
                    {
                        "text": "When you name Melian's garden-chords with unguarded precision, a sudden stillness crosses Galadriel's face: she recognizes the cadence of a peer from the Timeless Halls, not an ordinary emissary. She withdraws without condemning you aloud, her mind already racing through every dark name of the Elder Days.",
                        "next": "enc_062",
                        "des": ("pResonance_Sauron", 0.45, "p2Sauron_Mask_Eregion", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.12),
                            ("p2Sauron_Mask_Eregion", 0.14),
                            ("pSuspicion_Annatar", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pRead_Celebrimbor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Turn her interrogation gently back upon her own ambition: remind the listeners that she too refused the Valar's pardon to rule a realm.",
                "reactions": [
                    {
                        "text": "A ripple of startled silence sweeps the colonnade as your silken counter-stroke lands true. Galadriel's jaw tightens — she will not lie before her kin — while Celebrimbor's smiths exchange knowing glances, suddenly viewing her suspicion as the jealousy of a princess guarding her own preeminence.",
                        "next": "enc_062",
                        "des": ("Guile_Candor", 0.50, "p2Galadriel_Doubt_Celebrimbor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.14),
                            ("pTrust_Annatar", 0.10),
                            ("pSuspicion_Annatar", 0.12),
                            ("p2Sauron_Mask_Eregion", 0.10),
                        ],
                    },
                    {
                        "text": "Your sharp riposte wins the apprentices' quiet sympathy, yet confirms Galadriel's darkest instinct: no faithful servant of Manwë wields a courtroom blade with such cool cruelty. From this hour she treats you as a mortal foe wearing borrowed silver.",
                        "next": "enc_062",
                        "des": ("pSuspicion_Annatar", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pSuspicion_Annatar", 0.14),
                            ("p2Sauron_Mask_Eregion", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel meets your probe with a steady, luminous composure that almost earns your respect. 'I know the taste of pride,' she replies softly, 'which is why I recognize it beneath a gift.' Yet Celebrimbor steps forward to ease the tension and escorts you straight toward his crucibles.",
                        "next": "enc_061",
                        "des": ("pRead_Celebrimbor", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Celebrimbor", 0.12),
                            ("p2Sauron_Mask_Eregion", 0.10),
                            ("pTrust_Annatar", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Lower your inner shields by a hair's breadth, showing her only the clean, aching grief of a craftsman who hates waste.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.15, "Order_Chaos", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.35, "Morgoth_Echo", "Less Than or Equal To", 0.35),
                "reactions": [
                    {
                        "text": "Expecting a coiled viper behind your smile, Galadriel instead encounters an austere, unmistakable passion for healing broken geometry. Her brow creases in genuine perplexity — she does not surrender her guard, yet pauses long enough for you to enter Celebrimbor's foundries unopposed.",
                        "next": "enc_061",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.40, 0.10, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pSuspicion_Annatar", -0.12),
                            ("p2Sauron_Mask_Eregion", -0.12),
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("pTrust_Annatar", 0.10),
                        ],
                    },
                    {
                        "text": "Your controlled vulnerability unsettles Celeborn far less than Galadriel, who murmurs that the most perilous shadow is the one that still believes itself bright. Even so, she cannot denounce a craftsman who speaks without malice, buying you months of precious work.",
                        "next": "enc_061",
                        "des": ("pResonance_Sauron", 0.40, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pResonance_Sauron", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pSuspicion_Annatar", -0.06),
                            ("p2Celebrimbor_Motive_Annatar", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Opening even a narrow window into your true mind lets Galadriel glimpse how fiercely you despise disorder — and how ready you are to reshape unwilling things. Her eyes turn winter-cold, and she moves immediately to rally the cautious elders against your presence.",
                        "next": "enc_062",
                        "des": ("Domination_Mercy", 0.40, "p2Sauron_Mask_Eregion", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("pSuspicion_Annatar", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.06),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Defer to Celeborn with studied humility while placing a flawless silver star-chart into Celebrimbor's open hands.",
                "reactions": [
                    {
                        "text": "You bypass Galadriel's duel of minds altogether by appealing to her lord's courtesy and Celebrimbor's wonder. Before she can press a second question, the master-smith is already tracing your harmonic inlay in breathless fascination, drawing the entire hall away from her warnings.",
                        "next": "enc_061",
                        "des": ("Guile_Candor", 0.45, "pRead_Celebrimbor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pTrust_Annatar", 0.12),
                            ("pRead_Celebrimbor", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", 0.12),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Celeborn bristles slightly at the sleekness of your deference, sensing a mind that treats Sindarin pride as a lever. Galadriel catches her husband's glance and realizes you are already driving an invisible wedge between the court and the smiths' brotherhood.",
                        "next": "enc_062",
                        "des": ("p2Galadriel_Doubt_Celebrimbor", 0.45, "p2Sauron_Mask_Eregion", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("p2Galadriel_Doubt_Celebrimbor", 0.12),
                            ("p2Sauron_Mask_Eregion", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pSuspicion_Annatar", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Celebrimbor lifts your silver chart to the autumn light and declares aloud that such workmanship belongs to Aulë's truest heritage. Against that public acclaim, Galadriel can only watch in silent foreboding as the Mírdain escort you into their highest forge.",
                        "next": "enc_061",
                        "des": ("Craft_Sorcery", 0.45, "pTrust_Annatar", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pTrust_Annatar", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pSuspicion_Annatar", -0.04),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_060",
        "title": "Welcome in Ost-in-Edhil — Celebrimbor of the Mírdain",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "pTrust_Annatar", "Greater Than or Equal To", -0.95),
        "prose": (
            "Ost-in-Edhil shines like a jewel-cut lantern between the rushing Sirannon and the dark wall of the "
            "Misty Mountains. Along its pale bridges walk the Gwaith-i-Mírdain — the brotherhood of Noldorin "
            "jewel-smiths who stayed east of the Sea not from hatred of Valinor, but from an inextinguishable "
            "desire to rival the wonders of Eldamar with their own hands. At their head stands Celebrimbor, "
            "grandson of Fëanor, his apron dusted with silver filings and his eyes alight with restless genius. "
            "He greets you beside an open crucible where raw Dwarven mithril glows blue-white, asking eagerly "
            "whether your lore truly reaches back to the furnaces of Aulë. Watching his fingers tremble slightly "
            "over an imperfect prism, you recognize at once the noblest — and most pliable — hunger in Arda."
        ),
        "options": [
            {
                "text": "Correct the hairline flaw in his mithril crucible with a single effortless chime, proving your mastery without boasting.",
                "reactions": [
                    {
                        "text": "One light tap of your silver rod realigns the cooling grain until the ingot rings clear as winter glass. Celebrimbor stares in unfeigned awe, his last guarded reserve melting into brotherhood. In a single heartbeat, you have become more than a guest in Ost-in-Edhil — you are its master-counselor.",
                        "next": "enc_061",
                        "des": ("Craft_Sorcery", 0.50, "pTrust_Annatar", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pTrust_Annatar", 0.14),
                            ("p2Celebrimbor_Motive_Annatar", 0.12),
                            ("pRead_Celebrimbor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pSuspicion_Annatar", -0.08),
                        ],
                    },
                    {
                        "text": "The smiths burst into delighted murmurs, yet from the upper gallery an observer loyal to Galadriel watches how swiftly Celebrimbor bows to your judgment. By dusk, whispering factions already divide the guild between those who worship your craft and those who fear your ascendancy.",
                        "next": "enc_062",
                        "des": ("p2Galadriel_Doubt_Celebrimbor", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("p2Galadriel_Doubt_Celebrimbor", 0.12),
                            ("pTrust_Annatar", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("p2Sauron_Mask_Eregion", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "As the mithril settles into perfect crystalline balance beneath your touch, a rush of pure Aulëan delight catches you unawares. For the first time since Almaren, you stand beside a mind sharp enough to understand every subtle ratio without needing it simplified.",
                        "next": "enc_061",
                        "des": ("Order_Chaos", 0.45, "pRemorse_Sauron", 0.35, 0.04, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pTrust_Annatar", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Praise Fëanor's bold vision softly, hinting that Celebrimbor's genius is cramped by timid counselors who fear surpassing the past.",
                "reactions": [
                    {
                        "text": "You touch the exact nerve Celebrimbor hides beneath his mild courtesy: the ache to redeem his grandfather's craft without inheriting his curse. His eyes kindle fiercely as he glances toward Galadriel's distant spires, suddenly eager to hear how the Mírdain might govern their own destiny.",
                        "next": "enc_062",
                        "des": ("Guile_Candor", 0.50, "pRead_Celebrimbor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pRead_Celebrimbor", 0.12),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.14),
                            ("pTrust_Annatar", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", 0.12),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Celebrimbor flinches faintly at the name of Fëanor — remembering the kinslayings he once renounced — yet cannot deny the fire your words stir in his apprentices. Half the hall begins murmuring against Galadriel's caution before the evening bells even chime.",
                        "next": "enc_062",
                        "des": ("p2Galadriel_Doubt_Celebrimbor", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("p2Galadriel_Doubt_Celebrimbor", 0.14),
                            ("pSuspicion_Annatar", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Rather than bristling, Celebrimbor answers earnestly that true craft should heal rather than hoard — then invites you to prove your own vision beside his mithril bench tomorrow night. You smile, having mapped both his pride and his conscience in one exchange.",
                        "next": "enc_061",
                        "des": ("FairForm_Terror", 0.40, "pTrust_Annatar", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRead_Celebrimbor", 0.12),
                            ("pTrust_Annatar", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("p2Celebrimbor_Motive_Annatar", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Offer a systematic curriculum of metallurgy, starlight optics, and spirit-anchoring to elevate the entire guild.",
                "reactions": [
                    {
                        "text": "Within a single season the House of the Mírdain hums with a precision unseen since the golden mornings of Tirion. Every apprentice carries your calibrated scales; every master quotes your ratios. Celebrimbor clasps your shoulder in deep gratitude, wholly blind to the symmetry of the net forming around his bench.",
                        "next": "enc_061",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pTrust_Annatar", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", 0.10),
                        ],
                    },
                    {
                        "text": "Your ordered academy draws young smiths away from Galadriel's courtly salons until her silver pavilions stand half-empty at dusk. Without uttering a single accusation, you have shifted the center of gravity in Eregion from her throne to your foundry.",
                        "next": "enc_062",
                        "des": ("Guile_Candor", 0.45, "p2Galadriel_Doubt_Celebrimbor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.12),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.12),
                            ("pTrust_Annatar", 0.10),
                            ("pSuspicion_Annatar", 0.06),
                        ],
                    },
                    {
                        "text": "Teaching the secret of spirit-anchoring to eager Noldorin ears forces you to articulate laws you kept half-buried since Angband — sharpening your own grasp of how a small vessel of shaped gold can hold far more than passive beauty, carrying an entire sovereign will across leagues of mountain and mist.",
                        "next": "enc_061",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pRead_Celebrimbor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Probe Celebrimbor's private ties to Narvi and Khazad-dûm, measuring how much mithril and loyalty flow beneath the mountain.",
                "vis": make_gate_and("pRead_Celebrimbor", "Greater Than or Equal To", 0.20, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.00, "Craft_Sorcery", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "Celebrimbor speaks proudly of Narvi and the silver-inlaid Doors of Durin, revealing every trade-ledger and vein-grade coming out of Moria. Listening behind a gentle smile, you already calculate how seven future bands of gold might turn Dwarven hunger to your own account.",
                        "next": "enc_061",
                        "des": ("pRead_Celebrimbor", 0.50, "Guile_Candor", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Celebrimbor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Annatar", 0.08),
                        ],
                    },
                    {
                        "text": "You praise the Dwarf-friendship warmly beside the glowing crucible while remarking how strangely Galadriel distrusts the deep delvings of Aulë's children beneath the mountains. The subtle contrast lands smoothly among the smiths, widening the quiet fault-line between the Mírdain and the watchful Lady of the Golden Wood.",
                        "next": "enc_062",
                        "des": ("p2Galadriel_Doubt_Celebrimbor", 0.45, "Craft_Sorcery", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("p2Galadriel_Doubt_Celebrimbor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pTrust_Annatar", 0.10),
                            ("p2Sauron_Mask_Eregion", -0.06),
                            ("pRead_Celebrimbor", 0.10),
                        ],
                    },
                    {
                        "text": "Your close questions about Khazad-dûm's vaults briefly surprise Celebrimbor, who wonders why an envoy of Valinor tracks ore tonnage like a quartermaster. You pivot gracefully to starlight refraction, yet note that his mind is sharper than his open smile suggests.",
                        "next": "enc_061",
                        "des": ("p2Celebrimbor_Motive_Annatar", -0.35, "pSuspicion_Annatar", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Celebrimbor", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", -0.06),
                            ("pSuspicion_Annatar", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_061",
        "title": "Mithril, Starlight, and the Hunger Against Fading",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.90, "Order_Chaos", "Greater Than or Equal To", -0.90),
        "prose": (
            "Winter frost silvers the aqueducts of Ost-in-Edhil, while inside the great workshop the furnaces glow "
            "blue and gold until dawn. Across the bench lie bars of fresh mithril from Khazad-dûm, crystal lenses "
            "ground to catch Varda's starlight, and a row of lesser rings — pale essays testing how time itself may "
            "be slowed around a single hearth. Celebrimbor leans beside you, fatigue etched faintly under his luminous "
            "eyes, and confesses the secret grief of the Noldor who stayed behind: every century Middle-earth grows "
            "heavier, greyer, more forgetful, until even memory feels like water slipping through Elven fingers. "
            "'If we could anchor the bloom of Arda in metal,' he whispers, 'we would need neither Valinor's pity "
            "nor the swift death of beauty.' His whole soul lies open upon the anvil before you."
        ),
        "options": [
            {
                "text": "Teach him the deep harmonic of Preservation — while quietly embedding the covert resonance-claw inside the master alloy.",
                "reactions": [
                    {
                        "text": "You guide Celebrimbor's hand over the glowing wire, showing him how a closed loop of spirit-bound gold can hold autumn forever on the branch. He weeps softly with relief, never noticing the hair-fine phase-notch you solder into the lattice so every future ring will listen for a higher chord.",
                        "next": "enc_063",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.14),
                            ("pTrust_Annatar", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "The prototype band cools with astonishing power, keeping a cut sprig of holly dewy and bright for three weeks without soil. Yet Celebrimbor's fierce mind immediately wonders what an even purer alloy — forged wholly without your iron stabilizers — might achieve in secret.",
                        "next": "enc_064",
                        "des": ("pRead_Celebrimbor", 0.45, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pRead_Celebrimbor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Binding time into gold thrills your architect's intellect even as it darkens your intent. When you lay out the molds for sixteen great bands, Celebrimbor signs the guild charter at once, certain he is building an eternal garden.",
                        "next": "enc_063",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pTrust_Annatar", 0.10),
                            ("p2Sauron_Mask_Eregion", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Encourage Celebrimbor to experiment freely with pure mithril and star-gems, letting his own pride push past every safe boundary.",
                "reactions": [
                    {
                        "text": "Flattered by your boundless confidence in his genius, Celebrimbor locks himself in the upper tower night after night, grinding adamant and sapphire into alloys even bolder than your sketches. You step back smiling, knowing pride is a sharper snare than any chain — yet losing sight of what he forges alone.",
                        "next": "enc_064",
                        "des": ("pRead_Celebrimbor", 0.45, "Autonomy_Fealty", 0.35, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pTrust_Annatar", 0.10),
                            ("pRead_Celebrimbor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pSuspicion_Annatar", -0.06),
                        ],
                    },
                    {
                        "text": "His restless experiments crack three crucibles before yielding a luminous, resonant gold that answers spirit far faster than plain silver. Together you immediately scale the process for the Sixteen Great Rings that will anchor all the realms of Middle-earth.",
                        "next": "enc_063",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Giving him free rein feeds his creative exhilaration, yet also lets Galadriel's surviving friends whisper urgent warnings into his ear whenever you are absent from the silver bench. By spring thaw, you catch the first guarded silence hiding behind his courteous praise and measured smiles.",
                        "next": "enc_064",
                        "des": ("pSuspicion_Annatar", 0.40, "p2Galadriel_Doubt_Celebrimbor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pSuspicion_Annatar", 0.08),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.08),
                            ("p2Sauron_Mask_Eregion", 0.10),
                            ("pRead_Celebrimbor", 0.10),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bind the guild's prototypes to strict shared standards, insisting that every great ring must harmonize under one master cadence.",
                "reactions": [
                    {
                        "text": "You demonstrate on a bronze tuning-bar how uncoordinated enchantments tear one another apart like colliding waves. Convinced by the clean mathematics, the Mírdain accept your unified harmonic for all sixteen master-molds — forging the very tuning-fork your hidden ring will one day strike.",
                        "next": "enc_063",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Annatar", 0.10),
                        ],
                    },
                    {
                        "text": "Most of the guild applauds your crystalline discipline, yet Celebrimbor lingers over the equations after midnight, wondering uneasily who holds the baton when sixteen rings sing to one cadence. Quietly, he hides three blank mithril bars beneath a loose floor-tile.",
                        "next": "enc_064",
                        "des": ("p2Celebrimbor_Motive_Annatar", -0.40, "pSuspicion_Annatar", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pSuspicion_Annatar", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", -0.10),
                            ("p2Sauron_Mask_Eregion", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Your insistence on harmonic unity strikes a cool, imperious note that silences idle debate across the foundry floor. Even without shedding your fair guise, every smith now looks to your nod before pouring a single ounce of gold.",
                        "next": "enc_063",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("pTrust_Annatar", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Wait until the apprentices sleep, then strike an open Aulëan harmonic beside Celebrimbor's bench — testing whether an unchained alloy can heal without ruling.",
                "secret": True,
                "vis": make_metric_gate("Craft_Sorcery", 0.50, "pTrust_Annatar", 0.45, 0.75, "Domination_Mercy", "Less Than or Equal To", 0.35),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.10, "pRead_Celebrimbor", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "The silver tuning-fork sings with a clear, unmarred sweetness that stops Celebrimbor mid-stride. Looking into your unguarded eyes across the blue ember-light, he locks the outer oak door and lifts a hidden cloth from his velvet bench — unveiling an experimental band he has shown no living soul.",
                        "next": "page_secret_03",
                        "des": ("Craft_Sorcery", 0.50, "pTrust_Annatar", 0.45, 0.12, ("Domination_Mercy", -0.15, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pTrust_Annatar", 0.14),
                            ("Domination_Mercy", -0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", 0.12),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "The open harmonic resonates through the mithril ingots like rain on crystal, waking a rare stillness in both of you. Without a word of suspicion, Celebrimbor beckons you up the spiral stair to his highest private forge, trusting Annatar with the purest work of his life.",
                        "next": "page_secret_03",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Annatar", 0.12),
                            ("pSuspicion_Annatar", -0.10),
                            ("pRead_Celebrimbor", 0.10),
                        ],
                    },
                    {
                        "text": "At the final overtone, a habit older than Eregion tightens your fingers slightly on the rod — turning grace into a faint shadow of possession. Celebrimbor catches the tremor, smiles politely, and closes his private ledger for the night, carrying his purest design back into secrecy.",
                        "next": "enc_064",
                        "des": ("Guile_Candor", 0.40, "Domination_Mercy", 0.40, 0.02),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pSuspicion_Annatar", 0.08),
                            ("p2Celebrimbor_Motive_Annatar", -0.06),
                            ("pRead_Celebrimbor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_062",
        "title": "The Quiet Coup — Turning the Mírdain From Galadriel",
        "acceptability": make_gate_and("p2Galadriel_Doubt_Celebrimbor", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Spring breaks across Eregion in bitter faction. In the open council-chamber overlooking the Glanduin, "
            "Galadriel speaks plainly before the assembled smiths: Lindon has barred this Annatar, his provenance "
            "bears no seal of the Valar, and the rings now rising from the Mírdain's crucibles smell of a pride "
            "too like the Silmarils' curse. Yet around the marble semicircle, fifty master-craftsmen glare back at "
            "her with flushed cheeks and soot-stained sleeves. They have tasted wonders that make the slow fading "
            "of Middle-earth retreat; to their ears, Galadriel sounds like an elder clinging to Doriath's ashes "
            "while denying them their hour. You sit quietly beside Celebrimbor's carved chair, hands folded in "
            "serene sorrow. One measured stroke now will drive the Lady of Light cleanly beyond the Misty Mountains."
        ),
        "options": [
            {
                "text": "Rise with gentle dignity and offer to leave Ost-in-Edhil at dawn — letting the Mírdain's own panic overthrow Galadriel's authority.",
                "reactions": [
                    {
                        "text": "Your poised offer to depart rather than sow strife detonates the hall. Forty smiths leap to their feet crying that Ost-in-Edhil belongs to the craft-guild, not to timid exiles of Doriath. Outvoted and heartsick, Galadriel gathers her household and departs through Khazad-dûm toward Lórinand, leaving the forge wholly yours.",
                        "next": "enc_063",
                        "des": ("Guile_Candor", 0.50, "p2Galadriel_Doubt_Celebrimbor", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.14),
                            ("pTrust_Annatar", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", 0.12),
                            ("pSuspicion_Annatar", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel departs across the dark mountain-bridge without turning back, yet on the final evening before she leaves, she holds a long whispered council with Celebrimbor beneath the holly trees. Though he stands by the Mírdain publicly, a faint seed of caution takes root behind his eyes.",
                        "next": "enc_064",
                        "des": ("pSuspicion_Annatar", 0.45, "p2Sauron_Mask_Eregion", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pSuspicion_Annatar", 0.10),
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.10),
                            ("pRead_Celebrimbor", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Celeborn refuses to pass through the Dwarven halls and lingers briefly on the southern marches, watching your triumph with cold hatred. Still, with Galadriel gone east of the peaks, no mind left in Ost-in-Edhil can pierce the fine weave of your plans for the Sixteen.",
                        "next": "enc_063",
                        "des": ("Domination_Mercy", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Annatar", 0.10),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Address Galadriel's doubts point by point with crisp Aulëan logic, painting her distrust as superstition against reason.",
                "reactions": [
                    {
                        "text": "You dismantle every vague foreboding with calibrated geometry and living demonstrations of preservation, until the younger Mírdain openly laugh at Lindon's caution. Seeing reason weaponized into pride, Galadriel withdraws from Eregion in cold silence while Celebrimbor grants you full mastership of the great molds.",
                        "next": "enc_063",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pTrust_Annatar", 0.12),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.12),
                            ("p2Sauron_Mask_Eregion", -0.06),
                        ],
                    },
                    {
                        "text": "Your clinical precision wins the hall, yet leaves an icy residue that troubles Celebrimbor more than he admits. That very night he accepts a quiet silver token from the departing Galadriel — promising her that his highest personal work will never pass through Annatar's hands.",
                        "next": "enc_064",
                        "des": ("p2Sauron_Mask_Eregion", 0.45, "pRead_Celebrimbor", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("pSuspicion_Annatar", 0.10),
                            ("pRead_Celebrimbor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", -0.08),
                        ],
                    },
                    {
                        "text": "In the hush after your speech, Galadriel fixes her starlit gaze on you alone and whispers in ancient Quenya a phrase from the Timeless Halls. You do not blink — yet know she has guessed far closer to your true stature than any mortal or Elf alive.",
                        "next": "enc_063",
                        "des": ("pResonance_Sauron", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pResonance_Sauron", 0.10),
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("pSuspicion_Annatar", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Seek a private sunset parley with Galadriel before the vote, offering to share the Ring-craft openly if she stays her hand.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.15, "pSuspicion_Annatar", "Less Than or Equal To", 0.55),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.35, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Upon the quiet balcony above the roaring Sirannon, two ancient wills measure one another without witnesses. Galadriel refuses any crown shaped by your hand, yet your unexpected restraint keeps her departure civil — leaving Celebrimbor wholly convinced of your noble patience as the Sixteen begin.",
                        "next": "enc_063",
                        "des": ("FairForm_Terror", 0.45, "pResonance_Sauron", 0.40, 0.08, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pResonance_Sauron", 0.12),
                            ("pSuspicion_Annatar", -0.10),
                            ("pTrust_Annatar", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("p2Sauron_Mask_Eregion", -0.08),
                        ],
                    },
                    {
                        "text": "'You would make Middle-earth a flawless garden where no leaf falls without permission,' Galadriel tells you softly, turning eastward toward the Misty Mountains. Before leaving, she urges Celebrimbor to guard at least one work wholly apart from your touch — planting the seed of the Three.",
                        "next": "enc_064",
                        "des": ("p2Sauron_Mask_Eregion", 0.45, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Sauron_Mask_Eregion", 0.10),
                            ("pSuspicion_Annatar", 0.08),
                            ("Order_Chaos", 0.10),
                            ("pRead_Celebrimbor", 0.12),
                            ("pRemorse_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Offering a share of your high design costs your pride dearly, and her calm, uncompromising rejection leaves a cold spark of anger burning behind your smooth smile. Still, she quits Eregion by morning with her household, clearing the marble board at last for the great work ahead.",
                        "next": "enc_063",
                        "des": ("Autonomy_Fealty", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.08),
                            ("Guile_Candor", -0.06),
                            ("pTrust_Annatar", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_063",
        "title": "Forging the Sixteen — The Nine and the Seven",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.90, "Ring_Anchor", "Greater Than or Equal To", -0.90),
        "prose": (
            "The year fifteen hundred of the Second Age arrives in white-hot splendor beneath the vaulted roof of "
            "the House of the Mírdain. After three centuries of lesser trials, the true Great Rings take shape "
            "between your tongs and Celebrimbor's hammer. Sixteen bands emerge across the turning seasons — set "
            "with cold eastern rubies, sea-emeralds, and star-bright gems, yet all sharing the invisible inner "
            "architecture you guided into their gold. To the jubilant Eldar, these are engines of healing and "
            "unwithering grace. Only you know how differently their hidden harmonics are tuned: seven weighted "
            "toward deep hoard-hunger and stubborn endurance, nine etched with swift amplification of pride and "
            "terror of death — and every single one cut with a listening-seam awaiting a sovereign master-ring "
            "still unmade in the fires of the East."
        ),
        "options": [
            {
                "text": "Weave the binding-seam deep into all sixteen bands with surgical stealth, preserving their luminous Elven beauty on the surface.",
                "reactions": [
                    {
                        "text": "Your craftsmanship is breathtaking even to your own exacting eye: no stain mars the gold, no cold whisper chills the bearer's palm, yet the harmonic hook lies welded to the bone of every ring. As the sixteenth band cools, your mind already turns south toward Mordor's smoking crucible.",
                        "next": "enc_066",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Annatar", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", 0.10),
                        ],
                    },
                    {
                        "text": "The Sixteen gleam in their velvet cases like miniature crowns, and as Celebrimbor lays down his hammer, you note his lingering glance toward his private turret — proof enough that the Master Ring must be forged in Orodruin before his restless genius outruns your leash.",
                        "next": "enc_066",
                        "des": ("pRead_Celebrimbor", 0.45, "Craft_Sorcery", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pRead_Celebrimbor", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pSuspicion_Annatar", 0.06),
                        ],
                    },
                    {
                        "text": "With the Sixteen secured in Eregion's treasury, you take courteous leave of the guild to survey the southeastern marches — already drafting the black basalt foundations of a fortress strong enough to guard the Master Ring once you wake it.",
                        "next": "enc_065",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Steep the Nine and the Seven in a subtler thread of Morgothian shadow-lore, ensuring mortal and Dwarven wills break faster.",
                "reactions": [
                    {
                        "text": "Beneath the bright setting of each gem you whisper a cold cadence remembered from Tol-in-Gaurhoth — tuning the Nine to draw living flesh slowly into the Unseen World. The gold darkens by a half-shade before cooling bright again, ready for the volcanic fire of Sammath Naur to wake its leash.",
                        "next": "enc_066",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "A faint sulfurous chill clings briefly to the quenching basin as the ninth band hisses in cold water. Celebrimbor frowns and sniffs the air, saying nothing aloud — yet knowing his quiet doubt will grow, you ride straight for Mordor to raise Barad-dûr's walls before war breaks.",
                        "next": "enc_065",
                        "des": ("pSuspicion_Annatar", 0.45, "p2Sauron_Mask_Eregion", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pSuspicion_Annatar", 0.12),
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.12),
                        ],
                    },
                    {
                        "text": "The dark enchantment answers your silent will with intoxicating obedience, convincing you that soft persuasion and silver flattery have finished their season in Eriador. You turn southeast toward the smoky plains of Gorgoroth to raise Barad-dûr's iron walls before striking the final sovereign hoop in fire.",
                        "next": "enc_065",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pTrust_Annatar", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Keep the binding-seam light and symmetrical — aiming to coordinate the realms of Middle-earth rather than crush their bearers into wraiths.",
                "reactions": [
                    {
                        "text": "Even while preparing a master-chord in the East, your Aulëan temperament recoils from turning kings into mindless husks. You tune the Sixteen for lucid obedience and ordered counsel rather than rotting terror, departing Ost-in-Edhil amidst heartfelt blessings to lay Barad-dûr's cornerstones.",
                        "next": "enc_065",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.35, 0.08, ("Craft_Sorcery", 0.45, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("pTrust_Annatar", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Your restrained touch leaves Celebrimbor deeply moved by what he mistakes for shared reverence. Leaving Ost-in-Edhil at peace behind you, you march southeast to quarry black basalt and align your fortress-foundations to the coming harmonic of the One.",
                        "next": "enc_065",
                        "des": ("pTrust_Annatar", 0.45, "pRead_Celebrimbor", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pTrust_Annatar", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pRead_Celebrimbor", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "A lighter harness leaves more strain for the Master Ring itself to carry; riding south toward Orodruin, you realize you will have to pour an even greater share of your native fëa into the One to bind such radiant vessels cleanly.",
                        "next": "enc_066",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Aule_Hope_Mairon", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Demand a full inventory of every remaining ounce of mithril and star-gem in the House of the Mírdain before departing Eregion.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.15, "pRead_Celebrimbor", "Greater Than or Equal To", 0.25),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "Domination_Mercy", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Comparing the guild's official tallies against Khazad-dûm's ore receipts, your keen eye spots three unrecorded measures of finest star-silver missing from the vault. Saying nothing aloud, you ride straight for Orodruin's fires to strike a Master Ring mighty enough to catch even hidden work.",
                        "next": "enc_066",
                        "des": ("pRead_Celebrimbor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Celebrimbor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", -0.06),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Your meticulous audit unsettles the senior smiths, who whisper that the Lord of Gifts counts silver like a tax-collector of Angband. Celebrimbor bows coldly and escorts you to the southern gate, while you ride hard for Gorgoroth to fortify Barad-dûr before distrust turns to open defiance.",
                        "next": "enc_065",
                        "des": ("pSuspicion_Annatar", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pSuspicion_Annatar", 0.12),
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Annatar", -0.08),
                        ],
                    },
                    {
                        "text": "The meticulous audit confirms that all sixteen official rings locked in the guild chests carry your exact harmonic ratio without a hairline deviation. Satisfied that the golden snare is armed, you vanish south behind the ash-mountains of Mordor to light the fires of Mount Doom at once.",
                        "next": "enc_066",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pRead_Celebrimbor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_064",
        "title": "Whispered Rumors of Three Unseen Rings",
        "acceptability": make_gate_and("pRead_Celebrimbor", "Greater Than or Equal To", -0.90, "Guile_Candor", "Greater Than or Equal To", -0.90),
        "prose": (
            "Nearly a century after the Sixteen were laid in their velvet chests, as your pack-trains stand ready "
            "for the long southern road back to Mordor, an odd stillness catches your ear in the high spires of "
            "Ost-in-Edhil. Night after night a pale, smokeless glow leaks around the shuttered lancets of "
            "Celebrimbor's private turret. Neither you nor the senior apprentices are admitted; only pure water "
            "from the Sirannon and three unrecorded stones — ruby, adamant, and deep sapphire — have climbed those "
            "stairs. Your spies among the lesser smiths whisper of Three Rings forged wholly by Celebrimbor's lone "
            "hand, untouched by your tongs yet shaped upon the very harmonic grammar you taught him. Never have "
            "admiration and fury collided so sharply inside your chest: the pupil has tried to outstrip the master."
        ),
        "options": [
            {
                "text": "Pretend total ignorance and depart Eregion smiling, trusting that any ring built on your lore will still answer the One.",
                "reactions": [
                    {
                        "text": "You embrace Celebrimbor at the southern gate with radiant affection, revealing not a tremor of suspicion. Because his Three still obey the foundational coupling equations you authored, you know the Master Ring will bind them unseen the moment Orodruin's gold closes — provided he never guesses you know.",
                        "next": "enc_066",
                        "des": ("Guile_Candor", 0.50, "pRead_Celebrimbor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pRead_Celebrimbor", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Celebrimbor sighs with faint, visible relief as your riders cross the Glanduin — confirming every rumor your spies brought. Riding east toward Gorgoroth, you immediately expand your designs for Barad-dûr into an iron citadel ready for siege should the Three resist your call.",
                        "next": "enc_065",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Celebrimbor", 0.10),
                            ("pSuspicion_Annatar", 0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Even while plotting to seize them, a startling pang of Aulëan pride brushes your spirit: no other mortal or Elf since Fëanor could have refined your equations into unsullied gems of air, fire, and water. You travel south half-determined to capture them intact rather than broken.",
                        "next": "enc_066",
                        "des": ("Craft_Sorcery", 0.45, "pTrust_Annatar", 0.35, 0.04, ("Domination_Mercy", 0.0, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pTrust_Annatar", 0.08),
                            ("pRemorse_Sauron", 0.06),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Plant two bribed apprentices outside Celebrimbor's turret to record the exact harmonic intervals of the hidden Three.",
                "reactions": [
                    {
                        "text": "Over three frosty nights your listeners press silver tuning-wires against the turret's mortar and copy the shimmering overtones of Vilya, Narya, and Nenya onto wax tablets. Carrying those stolen ratios straight to Sammath Naur, you prepare a master-inscription cut precisely to overtake them.",
                        "next": "enc_066",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pRead_Celebrimbor", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Celebrimbor catches one apprentice lurking on the stair at midnight and reads the dread in the boy's eyes before a word is spoken. By dawn your fair mask in Eregion is cracked beyond repair, forcing you to hasten to Mordor and raise Barad-dûr's walls against an alerted West.",
                        "next": "enc_065",
                        "des": ("pSuspicion_Annatar", 0.45, "p2Sauron_Mask_Eregion", 0.45, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pSuspicion_Annatar", 0.14),
                            ("p2Sauron_Mask_Eregion", 0.14),
                            ("pTrust_Annatar", -0.12),
                            ("p2Celebrimbor_Motive_Annatar", -0.12),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "The wax impressions reach you at the border of Calenardhon, revealing why the Three hum so strangely: Celebrimbor purged every hook of compulsion from their gold. They will not bend to subtle flattery — only overwhelming fëa poured into Mount Doom can overmaster them.",
                        "next": "enc_066",
                        "des": ("Craft_Sorcery", 0.40, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pRead_Celebrimbor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Knock quietly on the turret door alone before leaving and ask Celebrimbor directly why he hides his crowning work from a friend.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.10, "pTrust_Annatar", "Greater Than or Equal To", 0.20),
                "perf": make_gate_and("pSuspicion_Annatar", "Less Than or Equal To", 0.55, "Guile_Candor", "Less Than or Equal To", 0.55),
                "reactions": [
                    {
                        "text": "Startled by your gentle candor, Celebrimbor opens the door an inch and confesses softly that Galadriel begged him to keep three bands free of any other hand — not from hatred of Annatar, he insists, but to test whether he can stand on his own. You bless his pride and depart for Mordor with cold clarity.",
                        "next": "enc_065",
                        "des": ("pTrust_Annatar", 0.45, "FairForm_Terror", 0.40, 0.08, ("Guile_Candor", 0.0, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRead_Celebrimbor", 0.14),
                            ("pTrust_Annatar", 0.10),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.12),
                            ("Guile_Candor", -0.08),
                            ("FairForm_Terror", 0.10),
                            ("pSuspicion_Annatar", -0.08),
                        ],
                    },
                    {
                        "text": "The moment you name the hidden work, Celebrimbor's face goes pale as birch-bark; he realizes your eyes see through Eregion's stone walls. He refuses to open the latch, and you leave Ost-in-Edhil knowing your next conversation with the Mírdain will be conducted in iron.",
                        "next": "enc_065",
                        "des": ("pSuspicion_Annatar", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pSuspicion_Annatar", 0.14),
                            ("p2Sauron_Mask_Eregion", 0.14),
                            ("p2Celebrimbor_Motive_Annatar", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Through the narrow crack of the doorway you catch a single blinding flash of white adamant and blue sapphire — enough to memorize the resonant signature of the Three without touching them. Turning south, you race for Sammath Naur to finish the One before they are scattered.",
                        "next": "enc_066",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Celebrimbor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_065",
        "title": "The Black Foundation of Barad-dûr",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Behind the jagged teeth of the Ephel Dúath and the ash-mountains of Ered Lithui lies Mordor — the dry "
            "volcanic fortress-plain you marked in memory ages ago when Almaren burned. Here, far from Galadriel's "
            "starlight and Gil-galad's spears, you cast off Annatar's pale linen and walk the black lava-spurs of "
            "Gorgoroth in measured iron. Ten thousand laborers — disciplined Easterlings, Haradrim stone-cutters, "
            "and sullen Orc-gangs whipped into surveyor-lines — haul obsidian blocks to the westernmost spur of "
            "the Ash Mountains, where Barad-dûr's cornerstones bite deep into living magma. Unlike Utumno's crude "
            "pits, your Dark Tower will rise in terrifying Aulëan symmetry, its foundations welded to the very "
            "resonance of the Ruling Ring you are forging in Orodruin's fiery throat nearby."
        ),
        "options": [
            {
                "text": "Bind the cornerstones of Barad-dûr directly to your Ring-harmonic so no battering-ram or earthquake can unmake the tower while the One endures.",
                "reactions": [
                    {
                        "text": "You pour a silent thread of binding-craft along every black granite seam until the rising fortress hums in phase with Orodruin's red vent. No siege-engine of Men or Elves will ever crack these walls while your master-gold survives — though you have tethered stone and spirit into a single fate.",
                        "next": "enc_067",
                        "des": ("Ring_Anchor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The interlocking obsidian vaults rise with awesome speed, turning Gorgoroth into an imperial supply-hub of straight stone causeways, iron aqueducts, and muster-yards. Even before your verse echoes west, twelve legions stand marshaled beneath the Black Gate awaiting the signal to march on Eregion.",
                        "next": "enc_068",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Standing atop the finished basal plinth of black basalt, you look out across straight military roads stretching toward the Sea of Rhûn and feel a cold, exhilarating vindication: Aulë taught you how mountain stone holds weight, and now an entire ordered realm obeys your drafting-line.",
                        "next": "enc_067",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.04, ("Morgoth_Echo", 0.0, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Keep a luminous ambassadorial pavilion on the western terrace — preserving your fair guise in case Eregion bends without siege.",
                "reactions": [
                    {
                        "text": "Even atop Mordor's black basalt, you build one high gallery of pale stone and clear glass where Annatar's silver robes hang spotless. Should the Sixteen lock cleanly when you speak the Binding Verse, you mean to ride back into Ost-in-Edhil not as a destroyer, but as its acknowledged sovereign.",
                        "next": "enc_067",
                        "des": ("FairForm_Terror", 0.45, "pTrust_Annatar", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pTrust_Annatar", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your Orc-captains mutter uneasily at the white marble pavilion rising beside their iron barracks, yet obey without daring to question your double strategy. Soon enough, when the West defies your call, those very captains will march out beneath black banners to break Ost-in-Edhil's walls.",
                        "next": "enc_068",
                        "des": ("Guile_Candor", 0.40, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("p2Sauron_Mask_Eregion", -0.06),
                        ],
                    },
                    {
                        "text": "Looking across the ash-plain from the bright casement, you catch the brief, troubling echo of Mairon's oldest dream: an ordered citadel where craft flourishes and war is merely an obsolete waste. The silence lasts until Orodruin's deep rumble calls you back to the fire.",
                        "next": "enc_067",
                        "des": ("pRemorse_Sauron", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("p2Aule_Hope_Mairon", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Raise Barad-dûr in open dread — iron spikes, dread-wards, and volcanic fumes proclaiming that the Dark Lord of Middle-earth has returned.",
                "reactions": [
                    {
                        "text": "Ash-clouds swallow the sun above Udûn as Barad-dûr's black horn-spires claw the sky, and across the plains of Rhûn mortal kings fall to their knees offering tribute in horses and bronze. The fair mask is cast aside like shed skin; terror travels westward faster than any herald.",
                        "next": "enc_068",
                        "des": ("FairForm_Terror", -0.45, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("pDread_Sauron", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pSuspicion_Annatar", 0.12),
                            ("Guile_Candor", -0.10),
                        ],
                    },
                    {
                        "text": "Fugitives fleeing the sudden shadow east of the Anduin carry wild rumors into Eriador, confirming Galadriel's darkest prophecies even before your Master Ring cools on Mount Doom. You care nothing for subtlety now — only for the swift snap of the Binding Verse.",
                        "next": "enc_067",
                        "des": ("pDread_Sauron", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pDread_Sauron", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "To keep the tower's dread disciplined rather than chaotic like Angband's old pits, you bind every garrison-captain by iron oath and strict quartermaster rolls. Your army leaves Mordor's gates not as a rabble, but as a black spear aimed straight at Eregion's heart.",
                        "next": "enc_068",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dig secret logistics roads through Calenardhon and Dunland ahead of the Ring's completion, pre-staging siege engines within striking range of Eregion.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.15, "Domination_Mercy", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("pRead_Celebrimbor", "Greater Than or Equal To", 0.15, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Knowing how fiercely Fëanor's grandson clings to independence, you never rely on enchantment alone. Timber-trains, pontoon bridges, and masked Easterling cavalry lie hidden in the southern vales of the Misty Mountains before the One Ring is even drawn from the fire — ready to strike the instant Eregion flinches.",
                        "next": "enc_068",
                        "des": ("Order_Chaos", 0.50, "pRead_Celebrimbor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pRead_Celebrimbor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your masked scouts map every shallow ford along the Glanduin and every timber mill supplying Ost-in-Edhil's furnaces, yet you hold your silent vanguard motionless among the southern hills while climbing Orodruin's blackened path to test the Master Ring's voice before loosing open war.",
                        "next": "enc_067",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pRead_Elendil", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "The sheer cold foresight of preparing a sunlit city's destruction while its silver bells still bless your name chills even your hardened Easterling marshals. You silence their quiet unease with crisp promotion and iron rations, then turn your unblinking gaze toward the red smoke of Mount Doom.",
                        "next": "enc_068",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pRemorse_Sauron", -0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_066",
        "title": "Sammath Naur — Pouring the Fëa Into Gold",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "Inside the scorching stone throat of Orodruin, above the roaring crimson abyss of the Cracks of Doom, "
            "you stand alone upon the narrow obsidian bridge of Sammath Naur. Heat shimmers off your bare forearms "
            "like clear glass; no Orc or servant may witness this hour. Upon the dark anvil rests a single hoop of "
            "unadorned red-gold — stripped of every Elven jewel or decorative vanity, pure sovereign metal refined "
            "from the deepest veins of Arda Marred. To overmaster sixteen Great Rings and Celebrimbor's hidden "
            "Three across five hundred leagues, mere spells are chaff. You must wrench the greater measure of your "
            "own primordial Maia fëa out of your immortal being and pour it into the molten band. Once sealed, you "
            "will stand mightier than ever before — yet bound forever to one small circle of fire."
        ),
        "options": [
            {
                "text": "Pour the deepest torrent of your native fëa into the gold, forging an absolute sovereign anchor over all nineteen Rings.",
                "reactions": [
                    {
                        "text": "Pain like white lightning tears through your ribs as half your primordial strength streams down your palms into the glowing hoop. Fiery Tengwar flare along its curve and vanish beneath smooth, warm gold. When you lift it, the very mountain bows to your pulse — magnificent, terrifying, and irreversibly tethered to your fate.",
                        "next": "enc_067",
                        "des": ("Ring_Anchor", 0.55, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pDread_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "The surge of poured spirit ignites Orodruin's summit in a pillar of ruby flame visible clear across the Anduin. You slide the Master Ring warm onto your finger, already feeling nineteen distant filaments quivering across Middle-earth like harp-strings awaiting your voice.",
                        "next": "enc_067",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "The sheer violence of the binding shocks the air so fiercely that before you even whisper the full verse, distant watchers in Eregion feel the cold snap of betrayal — forcing your legions out of the passes in sudden war.",
                        "next": "enc_068",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pSuspicion_Annatar", 0.14),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                ],
            },
            {
                "text": "Shape the inscription in cool Aulëan geometry rather than raw malice, focusing your fëa on flawless control and unbreakable permanence.",
                "reactions": [
                    {
                        "text": "You refuse to let hatred cloud the metallurgy: every glyph of the Black Speech is etched with mathematical symmetry so the Ring amplifies order rather than burning its bearer to cinders. As it cools in your palm, you step to the rim of fire to speak the Binding Verse.",
                        "next": "enc_067",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.08, ("Morgoth_Echo", -0.10, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", -0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "The clean, surgical resonance of your craft makes the Ring feel terrifyingly natural upon your knuckle — less like a cursed talisman than like the keystone of a continent-wide arch. Yet even perfect symmetry demands obedience from every stone below it.",
                        "next": "enc_067",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Craft_Sorcery", 0.10),
                            ("p2Aule_Hope_Mairon", -0.06),
                        ],
                    },
                    {
                        "text": "Exact precision takes longer than volcanic fury; by the time the cooling band locks cleanly around your will, swift couriers from Barad-dûr report that Galadriel's warnings have already roused Ost-in-Edhil's border wardens, leaving no path into Eregion's inner treasury save marching columns and drawn steel.",
                        "next": "enc_068",
                        "des": ("p2Sauron_Mask_Eregion", 0.45, "pSuspicion_Annatar", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pSuspicion_Annatar", 0.10),
                            ("p2Sauron_Mask_Eregion", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Hold back a measured reserve of your native fëa, refusing to stake your entire immortal endurance upon one vulnerable circle of gold.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.15, "Order_Chaos", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Ring_Anchor", "Less Than or Equal To", 0.55, "Craft_Sorcery", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Remembering how Melkor weakened himself by squandering his essence into Arda's rocks, you seal the gold while keeping a clean core of independent Maia strength locked inside your own breast. The One burns bright enough to call the Sixteen, yet never reduces its maker to an empty shell.",
                        "next": "enc_067",
                        "des": ("Autonomy_Fealty", 0.50, "pRead_Melkor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Ring_Anchor", 0.06),
                            ("Order_Chaos", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Craft_Sorcery", 0.10),
                        ],
                    },
                    {
                        "text": "Because you withheld a fraction of your spirit, the subtle snare lacks the instant crushing weight needed to freeze Elven minds before they react. You draw the Ring onto your finger knowing the Binding Verse will be a knife-edge gamble.",
                        "next": "enc_067",
                        "des": ("Ring_Anchor", -0.35, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Ring_Anchor", 0.04),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pRead_Celebrimbor", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Holding a fraction of yourself unchained leaves your fair form intact even inside Orodruin's choking red furnace — yet also convinces you that iron armies, not invisible harmonic chords alone, must storm Eregion and seize the Rings before the startled Elves can scatter them across the West.",
                        "next": "enc_068",
                        "des": ("FairForm_Terror", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Draw directly upon the ancient Morgoth-element sleeping inside Orodruin's molten core to temper the One Ring in dark earth-fire.",
                "reactions": [
                    {
                        "text": "You dip the tongs straight into the volcanic fissure where Melkor's primeval discord still smolders inside Arda's gold. The band drinks the dark resonance ravenously, glowing with a terrible red brilliance that scorches the smooth skin of your hand forever as you lift it to speak the Verse.",
                        "next": "enc_067",
                        "des": ("Morgoth_Echo", 0.50, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Orodruin answers with a subterranean roar that shakes the Ephel Dúath and sends black ash drifting over the Anduin. You feel Morgoth's vast, jagged shadow wake beside your own cool will — giving the Ring dread enough to shatter mortal sanity at a whisper.",
                        "next": "enc_067",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Ring_Anchor", 0.12),
                            ("pRemorse_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "The eruption of dark fire cracks the obsidian arch above Sammath Naur and rouses every Orc-host in Gorgoroth into blood-frenzy. Abandoning all pretense of Annatar's courtesy, you descend straight to the war-camps to hurl your legions against Ost-in-Edhil.",
                        "next": "enc_068",
                        "des": ("Order_Chaos", -0.35, "Morgoth_Echo", 0.45, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Order_Chaos", -0.08),
                            ("FairForm_Terror", -0.12),
                            ("pDread_Sauron", 0.14),
                            ("Domination_Mercy", 0.12),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_067",
        "title": "Ash Nazg — The Elves Hear the Verse",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "The Master Ring slides warm onto your finger in the crimson gloom of Sammath Naur, and you speak the "
            "Black Speech aloud so the molten rock itself trembles: *Ash nazg durbatulûk, ash nazg gimbatul, ash "
            "nazg thrakatulûk, agh burzum-ishi krimpatul.* Instantly your mind leaps five hundred leagues northwest "
            "along the invisible harmonic wire. For one intoxicating heartbeat you stand inside every guild-chamber "
            "of Ost-in-Edhil, beholding the Sixteen gleaming on Elven hands — and beyond them, three radiant jewels "
            "of air, fire, and water burning in Celebrimbor's secret keeping. Then horror flares back down the "
            "chord like white lightning! Celebrimbor hears your voice inside his skull, knows Annatar for Sauron "
            "of Angband, and tears the rings from his hands with a cry that echoes from Eregion to Lindon. The "
            "silent coup has broken open in a single breath."
        ),
        "options": [
            {
                "text": "Unleash the gathered legions of Mordor immediately, storming Eregion before Celebrimbor can scatter the Sixteen and the Three.",
                "reactions": [
                    {
                        "text": "Fury burns hotter than Sammath Naur's vent: they dared drink your lore for three hundred years and now snatch away the prize! Your trumpets split the ash-clouds of Gorgoroth, and vast iron-disciplined columns pour across the Anduin straight for the unfortified silver bridges of Ost-in-Edhil.",
                        "next": "enc_068",
                        "des": ("Domination_Mercy", 0.50, "pDread_Sauron", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pDread_Sauron", 0.14),
                            ("pSuspicion_Annatar", 0.14),
                            ("pTrust_Annatar", -0.14),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Your swift vanguard smashes past Eregion's border-posts before Gil-galad's levies can even cross the Brandywine. Yet even as Ost-in-Edhil's bells ring alarm, swift Elven riders slip out the northern and eastern gates bearing three unseen caskets toward Lindon and Lórinand.",
                        "next": "enc_068",
                        "des": ("Order_Chaos", 0.45, "pRead_Celebrimbor", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.12),
                            ("pRead_Celebrimbor", 0.10),
                            ("p2Sauron_Mask_Eregion", 0.14),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Driving hard at the head of your black-cloaked cavalry, you bypass the burning outer suburbs altogether and strike straight for the House of the Mírdain — determined to lay hands on Celebrimbor himself before a single ring escapes your grasp.",
                        "next": "enc_069",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pTrust_Annatar", -0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Send swift heralds under white flags demanding the surrender of all nineteen Rings as the rightful property of their co-maker.",
                "reactions": [
                    {
                        "text": "Your legalistic ultimatum arrives in Ost-in-Edhil bearing Annatar's seal beside the Lidless Eye — declaring that without your craft the Rings would never have existed. Celebrimbor's reply is brief and scornful, buying him six precious weeks to spirit the Three beyond your reach before your siege lines close.",
                        "next": "enc_068",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", -0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", -0.08),
                            ("p2Celebrimbor_Motive_Annatar", -0.12),
                            ("pSuspicion_Annatar", 0.12),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Though Celebrimbor refuses to yield a single band, your formal parley exposes the exact rifts inside Eregion's frightened council. Several terror-stricken guild-wardens secretly send you maps of the aqueduct tunnels — letting your strike-force breach straight into the inner vault.",
                        "next": "enc_069",
                        "des": ("Guile_Candor", 0.50, "pRead_Celebrimbor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pRead_Celebrimbor", 0.12),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "While your masked heralds argue cold jurisprudence at the silver bridge of Ost-in-Edhil, Galadriel's urgent warnings finally bind Lindon, Lórinand, and Eregion in one stern defensive pact. When your legions move at last, you face an awakened western alliance instead of surprised and divided jewel-smiths.",
                        "next": "enc_068",
                        "des": ("p2Sauron_Mask_Eregion", 0.45, "pDread_Sauron", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("pSuspicion_Annatar", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Soften the harmonic surge at the last instant, projecting Annatar's sorrowful voice into Celebrimbor's mind to plead that unity requires a single keystone.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.10, "pTrust_Annatar", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.45, "Craft_Sorcery", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "Even across five hundred leagues of betrayal, the unmistakable grief of a craftsman pleading for order shakes Celebrimbor for three stunned heartbeats. He still pulls the rings off and sends the Three fleeing east and west — yet his hesitation leaves Ost-in-Edhil fatally slow to raise its gates when your banners arrive.",
                        "next": "enc_068",
                        "des": ("FairForm_Terror", 0.45, "pTrust_Annatar", 0.45, 0.08, ("Domination_Mercy", 0.0, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pTrust_Annatar", 0.08),
                            ("p2Celebrimbor_Motive_Annatar", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("pRemorse_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Celebrimbor answers silently along the fading chord with bitter heartbreak: 'You wore Aulë's craft to forge a collar, Mairon.' Hearing your forgotten Valinórean name spoken in grief stings worse than Gil-galad's spear — driving you westward to break Eregion and confront him face to face.",
                        "next": "enc_069",
                        "des": ("pRemorse_Sauron", 0.45, "Craft_Sorcery", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pRemorse_Sauron", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pRead_Celebrimbor", 0.12),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("pSuspicion_Annatar", 0.08),
                        ],
                    },
                    {
                        "text": "Your softening fails to soothe Galadriel in distant Lórinand, who feels the iron hook beneath the honeyed cadence and immediately counsels Celebrimbor never to let the Three fall within a hundred leagues of your hand. War erupts across Eriador by spring.",
                        "next": "enc_068",
                        "des": ("pSuspicion_Annatar", 0.45, "p2Sauron_Mask_Eregion", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pSuspicion_Annatar", 0.12),
                            ("p2Sauron_Mask_Eregion", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pRead_Celebrimbor", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_068",
        "title": "The Sack of Ost-in-Edhil",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "By the autumn of 1697, smoke hangs low and bronze over the holly-trees of Eregion. Your hosts have "
            "shattered the river-guards along the Glanduin, driven Elrond's relieving column from Lindon back into "
            "the hidden northern gorges where he will raise Imladris, and forced the western gates of Ost-in-Edhil. "
            "Around you, the sunlit bridges where you once walked as Lord Annatar crack beneath iron siege-rams; "
            "glass crucibles shatter across bloodied marble; the bright foundries you helped elevate roar with "
            "red torchlight. At the marble threshold of the House of the Mírdain stands Celebrimbor himself, "
            "silver-haired and soot-streaked, gripping a heavy smithing hammer between his palms while buying "
            "minutes for the last couriers to vanish through Khazad-dûm's dark doors. Behind you, Orc-captains "
            "bay for total slaughter while your own mind calculates the cost of every burned archive."
        ),
        "options": [
            {
                "text": "Order your elite guard to capture Celebrimbor alive and seal the guild treasury intact, curbing the Orcs' blind arson.",
                "reactions": [
                    {
                        "text": "You cut down two over-eager Orc-captains yourself to enforce silence on the steps, then step forward wearing the terrible majesty of the One Ring. Celebrimbor's hammer breaks against your gauntlet; you seize him living and secure the Nine Rings from the cooling vault before flame can touch a single ledger.",
                        "next": "enc_069",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pRead_Celebrimbor", 0.12),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your strict discipline spares the great library of metallurgical treatises and preserves half the surviving Mírdain as trembling captives — yet while you secure the guildhall's doors, Durin's Dwarves burst from the West-gate of Khazad-dûm to cover Elrond's retreat northward, denying you a clean sweep of Eriador.",
                        "next": "enc_069",
                        "des": ("pRead_Celebrimbor", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.06),
                            ("pTrust_Annatar", 0.04),
                            ("pRead_Elendil", 0.10),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Securing the Nine and the Seven swiftly, you leave junior inquisitors to scour the vaults and turn your main army westward toward the Brandywine and the Gwathló — racing to crush Gil-galad before ships from across the Sundering Sea can answer Lindon's beacons.",
                        "next": "enc_070",
                        "des": ("Autonomy_Fealty", 0.45, "pRead_Elendil", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Elendil", 0.12),
                            ("pRead_Pharazon", 0.08),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Give Ost-in-Edhil wholly to fire and iron, making the ruin of the Mírdain an unforgettable lesson to every realm in the West.",
                "reactions": [
                    {
                        "text": "Towers of carved silverstone topple blazing into the Sirannon until the river steams grey under an eclipse of soot. You drag Celebrimbor from the smoking collapse of his own workshop in iron chains, exulting in cold vengeance even as priceless Aulëan instruments melt into slag beneath your boots.",
                        "next": "enc_069",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Order_Chaos", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pDread_Sauron", 0.14),
                        ],
                    },
                    {
                        "text": "The sheer savagery of the sack sends survivors fleeing west to the Grey Havens with tales of horror that freeze Gil-galad's heart — and spur his desperate messengers aboard swift swan-ships bound straight for the harbors of Númenor.",
                        "next": "enc_070",
                        "des": ("pDread_Sauron", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pDread_Sauron", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pSuspicion_Annatar", 0.14),
                            ("pTrust_Annatar", -0.14),
                        ],
                    },
                    {
                        "text": "Standing amidst the blackened holly-groves and cracked aqueducts where you once argued starlight optics with Celebrimbor, you feel a brief, bleak numbness inside your iron mail: Morgoth would have roared over these smoking ashes, yet a true architect gains nothing from shattered marble except empty silence.",
                        "next": "enc_069",
                        "des": ("Order_Chaos", 0.40, "pRemorse_Sauron", 0.35, 0.04, ("Morgoth_Echo", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", -0.06),
                            ("pRemorse_Sauron", 0.06),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Halt the assault at the steps of the guildhall and offer Celebrimbor and his smiths full amnesty if they yield the Rings and swear fealty to Annatar's order.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "Craft_Sorcery", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.40, "pTrust_Annatar", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "Your clear, resonant voice stills the clashing spears across the plaza as you step forward without helm or blood on your cloak. Celebrimbor refuses to surrender the hidden Three — forcing you to take him prisoner — yet dozens of bewildered Mírdain lower their blades, half-remembering the bright teacher who healed their metal.",
                        "next": "enc_069",
                        "des": ("FairForm_Terror", 0.45, "pTrust_Annatar", 0.45, 0.08, ("Domination_Mercy", -0.05, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pTrust_Annatar", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", 0.08),
                        ],
                    },
                    {
                        "text": "Celebrimbor spits across the scorched flagstones, calling your amnesty the smooth lie of a slave-master, while his rear-guard buys precious hours to spirit the guild's banners west. Your pause spares Ost-in-Edhil's finest arches — yet lets Lindon's couriers reach Tar-Minastir's fleet in time.",
                        "next": "enc_070",
                        "des": ("pSuspicion_Annatar", 0.45, "p2Sauron_Mask_Eregion", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pSuspicion_Annatar", 0.10),
                            ("p2Sauron_Mask_Eregion", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pRemorse_Sauron", 0.06),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "The parley fails with Celebrimbor, yet your visible reluctance to obliterate Ost-in-Edhil lodges quietly in the minds of the surviving apprentices you place under guard — planting a fragile seed of accord that might still matter when the western tides turn.",
                        "next": "enc_069",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pTrust_Annatar", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pRemorse_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_069",
        "title": "Celebrimbor on the Rack — Where Are the Three?",
        "acceptability": make_gate_and("pRead_Celebrimbor", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "Beneath the cracked dome of his own darkened guildhall, Celebrimbor hangs in cold iron chains while "
            "fine grey ash sifts down through the shattered skylight onto his torn silver sleeve. The Nine already "
            "rest sealed inside your black iron coffer; after long hours of cold torment and mental intrusion, "
            "he broke at last over the hiding-place of the Seven, yielding them with bitter contempt because he "
            "valued them less than his secret crown-work. Now only one question hangs between you in the smoke-heavy "
            "air: where are Vilya, Narya, and Nenya — the Three unsullied Rings of the Elves? His bruised eyes "
            "burn with the terrifying, unyielding fire of Fëanor's bloodline. Not even the pressure of the One Ring "
            "can pry open his clenched teeth. Outside, riders gallop in with urgent word of white sails rising off "
            "the western capes. Your hour with Celebrimbor is spent."
        ),
        "options": [
            {
                "text": "Put Celebrimbor to death and hoist his broken body upon a spear-pole as a dread banner marching westward against Gil-galad.",
                "reactions": [
                    {
                        "text": "You loose the full winter cruelty of Angband, slaying the last master of the Mírdain and raising his pierced frame before your vanguard as you sweep across Eriador. Horror freezes every Elven outpost from the Hoarwell to the Lune — yet the Three remain unseen, and your name becomes an unforgivable curse across all ages.",
                        "next": "enc_070",
                        "des": ("FairForm_Terror", -0.50, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("pDread_Sauron", 0.14),
                            ("pTrust_Annatar", -0.14),
                            ("pRemorse_Sauron", -0.14),
                        ],
                    },
                    {
                        "text": "Celebrimbor dies without whispering a single syllable of Lindon or Lórinand, his last faint smile mocking your iron crown. Even with sixteen rings clinking in your baggage-chest, his silence leaves a cold thorn buried beneath your victory as you march toward the Gwathló.",
                        "next": "enc_070",
                        "des": ("Domination_Mercy", 0.45, "pSuspicion_Annatar", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pSuspicion_Annatar", 0.14),
                            ("pDread_Sauron", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", -0.14),
                        ],
                    },
                    {
                        "text": "Your dread standard drives Elrond's outnumbered scouts deeper into the northern glens and sends terrified refugees streaming toward the Grey Havens, yet beneath the dark triumph you feel the bitter waste of silencing the sole craftsman in Middle-earth whose mind truly matched your own.",
                        "next": "enc_070",
                        "des": ("Craft_Sorcery", -0.35, "pRead_Celebrimbor", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("pDread_Sauron", 0.12),
                            ("pRead_Celebrimbor", 0.08),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "End the torture and search his mind one final time with cold surgical restraint, deducing the Three's guardians from what he guards most fiercely.",
                "reactions": [
                    {
                        "text": "Rather than breaking bone further, you read the sudden stillness behind his pulse whenever you name Galadriel and Gil-galad. He never speaks aloud, yet his very silence maps the truth clearly enough before death takes him cleanly. You seal the Sixteen and ride west with sharp, frigid certainty.",
                        "next": "enc_070",
                        "des": ("pRead_Celebrimbor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Celebrimbor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Sauron_Mask_Eregion", 0.10),
                            ("pRead_Elendil", 0.10),
                        ],
                    },
                    {
                        "text": "Celebrimbor dies with unbroken dignity as your fingers slip from his brow — leaving you with sixteen captured prizes, a clear guess that the Three have fled to the coasts and the Golden Wood, and a lingering chill at how easily your old student defied your will.",
                        "next": "enc_070",
                        "des": ("Guile_Candor", 0.40, "Ring_Anchor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Celebrimbor", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.06),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.08),
                        ],
                    },
                    {
                        "text": "You refuse to desecrate the body of the greatest Noldorin smith since Fëanor, ordering his broken frame covered in grey linen before your columns march west. Your Orc-marshals frown at the strange restraint, yet dare not question the cold gleam in your eyes.",
                        "next": "enc_070",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", -0.35, 0.04, ("Order_Chaos", 0.40, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("pTrust_Annatar", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unchain Celebrimbor from the rack and place him under honorable guard beside his surviving apprentices — refusing to butcher the architect of Eregion.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.35, "Craft_Sorcery", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "pTrust_Annatar", "Greater Than or Equal To", 0.20),
                "reactions": [
                    {
                        "text": "Your own hand unlocks the cold iron shackles as you dismiss the tormentors from the vault. Celebrimbor collapses coughing onto the marble, staring up at Annatar's pale, haunted face in shocked silence — unable to reconcile the conqueror who broke his city with the master who still cannot bear to destroy his peer.",
                        "next": "enc_070",
                        "des": ("Craft_Sorcery", 0.45, "pTrust_Annatar", 0.45, 0.08, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pTrust_Annatar", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pRemorse_Sauron", 0.12),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Kept living under close watch in your rearward train, Celebrimbor refuses to betray the Three yet speaks quietly with his captured smiths of the strange mercy you showed in the ashes. As Númenor's sails rise on the western coast, that narrow bridge of trust still holds.",
                        "next": "enc_070",
                        "des": ("FairForm_Terror", 0.45, "pRemorse_Sauron", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pTrust_Annatar", 0.10),
                            ("p2Celebrimbor_Motive_Annatar", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pSuspicion_Annatar", -0.08),
                        ],
                    },
                    {
                        "text": "Spare him you do, yet your Easterling captains murmur that mercy slows the pursuit toward Lindon. Riding hard for the Gwathló with the Sixteen locked in iron and the wounded master-smith in your rear camp, you prepare to meet the sudden thunder of the Sea-kings.",
                        "next": "enc_070",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pTrust_Annatar", 0.08),
                            ("pRead_Celebrimbor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_070",
        "title": "The Sails of Tar-Minastir at the Gwathló",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Eriador lies beneath your iron heel from the Misty Mountains almost to the grey waters of the Lhûn — "
            "until white sails rise out of the western mist like a moving wall of snow-crowned peaks. King "
            "Tar-Minastir of Númenor has answered Gil-galad's desperate cry with an immense armada of towering "
            "steel-bowed ships. While Lindon's banners hammer your northern flank at the Sarn Ford, Admiral "
            "Ciryatur's tall Sea-kings pour ashore at Lond Daer and drive hard up the Gwathló straight into your "
            "rear at Tharbad. For the first time in the Second Age, your disciplined legions buckle before mortal "
            "men whose hollow steel bows darken the sky and whose eyes hold no terror of Orc-iron. With the Nine "
            "and the Seven rattling in your train and the river running red below the burning bridge, the hinge of "
            "the Age swings beneath your boots."
        ),
        "options": [
            {
                "text": "Sound the retreat eastward through Calenardhon, sacrificing your outer baggage to preserve your core command and the captured Rings.",
                "reactions": [
                    {
                        "text": "Your black horns blow a crisp, disciplined withdrawal across the ford before Ciryatur's cavalry can close the pincer. Though half your northern army shatters behind you in the marshes of the Gwathló, you cross the Gap of Calenardhon with the One upon your finger and the Sixteen locked tight — swearing bitter vengeance against the proud island of Westernesse.",
                        "next": "enc_071",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_act6_nine_and_seven"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("pDread_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Escaping through the twilight smoke with scarcely a bodyguard left around your standard, you reach Mordor humbled in arms yet sharper in strategy. Brute force broke against Númenor's steel; in the coming years, nine rings dealt to mortal lords and seven to Dwarf-kings will open gates no Orc could storm.",
                        "next": "enc_071",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act6_nine_and_seven"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The humiliation of fleeing mortal steel before Gil-galad's exultant banners burns like molten copper inside your ribs. Looking back once at the towering white masts on the river, you vow that Númenor itself will one day kneel or drown beneath your hand.",
                        "next": "enc_071",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_act6_nine_and_seven"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pRead_Elendil", 0.08),
                            ("pDread_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Burn the crossings at Tharbad and secure the Nine and Seven in your train, turning the choked river into a wall of smoke.",
                "reactions": [
                    {
                        "text": "Pitch-barrels erupt along the timber spans of Tharbad, flinging a curtain of black flame across the Gwathló that halts Ciryatur's heavy vanguard for six decisive hours. Behind that roaring pyre, your iron coffers holding the Nine and the Seven clear the eastern hills untouched, ready to reshape the kingdoms of Men and Dwarves.",
                        "next": "enc_071",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_act6_nine_and_seven"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "The blazing bridge buys your treasure-wagons safe passage south, though whole battalions of your Easterling auxiliaries are trapped and cut down on the northern bank. Watching their banners sink beneath Númenórean spears, you feel zero grief — only cold satisfaction that the Sixteen ride safely beside your saddle.",
                        "next": "enc_071",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_act6_nine_and_seven"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Before lighting the final span, you scatter false treasure-chests along the ford to confuse Ciryatur's scouts while your real couriers slip east through Dunland's misty passes. By the time Númenor claims the ashes of Tharbad, the Nine and Seven are already safe inside Barad-dûr.",
                        "next": "enc_071",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act6_nine_and_seven"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pRead_Pharazon", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the riverbank long enough to study the arms, formations, and proud bearing of Númenor's Sea-kings before breaking free.",
                "reactions": [
                    {
                        "text": "From a charred ridge above the ford you stand exposed to steel-feathered arrows just long enough to read every seam in Númenor's majesty: their peerless hulls, their towering stature, and the unmistakable mortal hunger for deathless glory burning beneath their gilded helms. You ride east wounded in host yet armed with the insight that will one day sink Westernesse.",
                        "next": "enc_071",
                        "des": ("pRead_Pharazon", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act6_nine_and_seven"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("pRead_Pharazon", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Standing your ground in gleaming dark mail while Númenórean horns echo across the water earns you a chilling lesson in Elendil's forebears' resolve. You withdraw at the final instant with your guard decimated, certain now that Númenor cannot be conquered by Orcs — only rotted from within by pride and fear of death.",
                        "next": "enc_071",
                        "des": ("Order_Chaos", 0.45, "pRead_Elendil", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_act6_nine_and_seven"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("pRead_Pharazon", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "A volley from Tar-Minastir's tall archers pins your standard-bearer to the mud and grazes your shoulder before your Ring-lit counter-charge clears an escape lane. You flee southeast with Númenor's banners burned forever into your memory, ready to test the Nine on mortal kings.",
                        "next": "enc_071",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act6_nine_and_seven"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Offer the Unbroken Compact of Ost-in-Edhil to the surviving Mírdain before the ships break your rear — laying aside war-chains to renew the fellowship of craft.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.35, "pTrust_Annatar", "Greater Than or Equal To", 0.40),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.05, "FairForm_Terror", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "Before Ciryatur's spears reach the ridge, you cast off war-helm and iron rod, stepping alone before the surviving Mírdain wearing the luminous poise of Annatar and offering the unmarred open alloy without a master-chain. Astounded by your sudden renunciation of siege, the smiths answer your pledge — staying Lindon's war-horns and turning the Second Age into an unbroken silver concordat.",
                        "next": "page_end_architect_of_eregion",
                        "des": ("Craft_Sorcery", 0.50, "pTrust_Annatar", 0.50, 0.14, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pTrust_Annatar", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.14),
                            ("Order_Chaos", 0.12),
                            ("pSuspicion_Annatar", -0.14),
                        ],
                    },
                    {
                        "text": "Though a handful of captive smiths hesitate at the sudden brilliance of your fair voice, the thunder of Tar-Minastir's horns and the memory of Eregion's smoke drown your parley in bitter cries of betrayal. Forced back across the Gwathló under a hail of steel arrows, you abandon the broken dream and ride east with the Sixteen.",
                        "next": "enc_071",
                        "des": ("pSuspicion_Annatar", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_act6_nine_and_seven"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("pSuspicion_Annatar", 0.12),
                            ("pTrust_Annatar", -0.08),
                            ("Order_Chaos", 0.08),
                            ("pRead_Pharazon", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Ciryatur's vanguard gives no quarter for a silver-tongued truce; his cavalry smashes straight through the parley ground before the Mírdain can answer your extended hand. Swept back through Calenardhon beside your battered remnant, you lock the Nine and Seven in iron and turn your cold gaze toward the kingdoms of Men.",
                        "next": "enc_071",
                        "des": ("pDread_Sauron", 0.40, "Guile_Candor", 0.35, 0.03),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act6_nine_and_seven"],
                        "deactivate_spools": ["spool_act5_annatar_eregion"],
                        "effects": [
                            ("pDread_Sauron", 0.10),
                            ("pRead_Pharazon", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.08),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_act5_encounters(start_index: int = 55) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_act5_annatar_eregion",
        specs=ACT5_SPECS,
        start_creation_index=start_index,
        act_num=5,
    )

