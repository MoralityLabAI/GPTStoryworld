#!/usr/bin/env python3
"""Spool 16 · Act XVI · King of Men, Umbar & Unarmed Surrender (enc_231 .. enc_245).
3-lane braided diamond DAG (depth 6, 15 scenes, 100% reachable from enc_231)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_16_SPECS: List[Dict[str, Any]] = [
    # ------------------------------------------------------------------
    # LAYER 0 (Entry): enc_231 -> enc_232, enc_233, enc_234
    # ------------------------------------------------------------------
    {
        "id": "enc_231",
        "title": "The Proclamation of the King of Men",
        "acceptability": True,
        "prose": (
            "From the highest basalt gallery of Barad-dûr you look westward beyond the Ash Mountains, "
            "where evening mist pools over the long estuaries of the Great Sea. Two thousand years of "
            "patient dominion have bent Rhûn, Khand, and Near Harad to your iron ledgers; the Nine "
            "stand behind your throne like blades sheathed in shadow, and the Seven burn quietly inside "
            "the mountain-hoards of the Dwarves. Yet along every western cape, cedar-prowed galleys of "
            "Númenor still exact cruel tribute from coastal tribes, mocking your sovereignty with "
            "unchallenged sails. Today you cast off subtle titles and take your throne in blazing "
            "panoply, proclaiming yourself King of Men and Lord of the Earth — knowing full well "
            "that the boast will ring like a struck gong inside the marble halls of Armenelos."
        ),
        "options": [
            {
                "text": "Unleash disciplined coastal raids against Númenor's tax-fortresses to bleed their garrisons and sting Westernesse's pride.",
                "reactions": [
                    {
                        "text": "Your Variag captains and Haradric spearmen descend upon the white sea-towers before the moon sets, burning storehouses while sparing swift messenger-cutters to carry news westward. Word of your iron gauntlet reaches Armenelos like salt rubbed into a proud wound, turning courtly arrogance into burning wrath.",
                        "next": "enc_232",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.35, 0.14),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pPharazon_Dom", 0.12),
                            ("Guile_Candor", -0.08),
                            ("FairForm_Terror", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "You calibrate every coastal strike like an architect chiseling a stress-line in marble, shattering outposts just fiercely enough to wound imperial dignity without triggering premature retreat. Khamûl watches your maps in cold approval, sensing how neatly terror serves a grander design.",
                        "next": "enc_232",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Dom", 0.35, 0.08, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("pAmandil_Guile", -0.06),
                        ],
                    },
                    {
                        "text": "Before your armies reach the shore, black-sailed spies slip up the Harnen bearing hotter tidings from the west: the throne of Elros itself has just changed hands in bloodless coup. You halt the northern columns to read the new monarch's temper first.",
                        "next": "enc_233",
                        "des": ("pPharazon_Guile", 0.40, "Autonomy_Fealty", 0.35, 0.02),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pPharazon_Guile", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("p2Pharazon_Manwe_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Send gilded heralds to the coastal havens proclaiming your lordship and mocking Númenor's failing kings to provoke their court.",
                "reactions": [
                    {
                        "text": "Your silver-robed envoys nail brazen edicts to the harbour gates of Belfalas and Umbar, naming the island kings mere fading exiles hiding from death behind western foam. Within weeks furious riders return with word that a fiercer golden usurper has answered your taunt.",
                        "next": "enc_233",
                        "des": ("FairForm_Terror", 0.45, "Autonomy_Fealty", 0.40, 0.16),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", -0.06),
                            ("pPharazon_Dom", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Beneath the ringing bravado of your proclamation lies a needle of measured mockery crafted specifically for Númenórean ears. Harbour-lords who hate your name nonetheless whisper your words across wine-tables, carrying the fever of wounded pride straight into the royal council.",
                        "next": "enc_233",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Guile", 0.30, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("pAmandil_Guile", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "A hot-blooded garrison commander tears down your bronze plaque and slays two envoys on the pier. Seizing the pretext, your southern levies sweep the coast in righteous fury while your spies record every ship-count leaving the burning quay.",
                        "next": "enc_232",
                        "des": ("Morgoth_Echo", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pPharazon_Dom", 0.10),
                            ("Order_Chaos", -0.06),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Summon the Nine to your deep scriptorium and weigh Westernesse's inner fracture before committing a single legion to the coast.",
                "reactions": [
                    {
                        "text": "Your three Ringwraiths of Númenórean blood step silently out of the lantern-shadow, unfolding parchment sea-charts inked with forgotten royal genealogies. Better than any mortal spy, they remember the envy rotting beneath Armenelos's white towers and the terror of mortality hollowing out its princes.",
                        "next": "enc_234",
                        "des": ("Craft_Sorcery", -0.40, "Ring_Anchor", 0.45, 0.16),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pKhamul_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Listening to Khamûl's clipped reports beside the silent breath of the Witch-king, you map not merely fortresses and harbours, but the rival factions dividing the King's Men from the Faithful. An island empire too tall for siege must be split along its oldest seam.",
                        "next": "enc_234",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.10, ("Autonomy_Fealty", 0.30, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Autonomy", 0.08),
                            ("pAmandil_Guile", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Even as the Witch-king taps the seal of Armenelos with a gauntleted finger, couriers burst through the bronze gates crying that Tar-Palantir is dead and Pharazôn has seized the sceptre. Your council shifts instantly from patience to perilous opportunity.",
                        "next": "enc_233",
                        "des": ("pKhamul_Autonomy", 0.35, "pPharazon_Dom", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.08),
                            ("pPharazon_Dom", 0.10),
                            ("pKhamul_Autonomy", -0.06),
                            ("Guile_Candor", 0.08),
                            ("p2Amandil_Pharazon_Manwe", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Issue a luminous imperial charter promising fair weights and lighter tribute to coastal Men oppressed by Númenor's tax-galleys.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "FairForm_Terror", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Your silver-sealed charter spreads like wildfire through fishing towns bled white by western tribute-collectors. Coastal chiefs hail Tar-Mairon as a just liberator, stripping Númenor's forts of local pilots and grain while deepening the fury of Armenelos's lords.",
                        "next": "enc_232",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.40, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("pElendil_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Your charter unsettles even the Faithful captains patrolling Pelargir, who cannot easily denounce standardized coinage and clean law as mere orcish malice. In the scriptorium, Khamûl notes with quiet awe how swiftly fair parchment outflanks bronze spears.",
                        "next": "enc_234",
                        "des": ("Guile_Candor", 0.45, "pAmandil_Guile", 0.35, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pAmandil_Guile", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pKhamul_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "When word of your benevolent decrees reaches Armenelos, Ar-Pharazôn slams his wine-cup down so hard it splits the marble table — enraged less by your armies than by your audacity in playing the nobler king.",
                        "next": "enc_233",
                        "des": ("pPharazon_Dom", 0.45, "Autonomy_Fealty", 0.35, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pPharazon_Dom", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 1 (3 lanes): enc_232, enc_233, enc_234 -> enc_235, enc_236, enc_237
    # ------------------------------------------------------------------
    {
        "id": "enc_232",
        "title": "Fire Along the Havens of Belfalas",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Salt wind carries the acrid bite of burning cedar and pitch along the limestone headlands "
            "of Belfalas. Under a bruise-colored twilight, Númenórean beacon-towers crumble into the "
            "surf while your Haradric lancers and black-sailed corsairs empty the stone vaults where "
            "western tax-lords stacked ivory, tin, and timber for Armenelos. Disciplined steel-clad "
            "garrisons fight with stubborn brilliance before falling back toward their waiting galleys, "
            "leaving captured crimson standards heaped upon the wet quay. You walk the smoking pier "
            "yourself, feeling the fierce tremor of the western ocean beneath your boots. Every choice "
            "you make upon this bloodied harbour wall shapes the fury — and the blind spots — of the "
            "armada Westernesse will build in answer."
        ),
        "options": [
            {
                "text": "Spare the captured Númenórean captains and cast them adrift toward western waters with broken swords and mocking salutes.",
                "reactions": [
                    {
                        "text": "Stripped of armour yet unmaimed, the humbled captains limp aboard a light cutter clutching shattered steel hilts. When they stagger up Armenelos's stairs reciting your calm contempt, every lord of the King's Men roars for an armada vast enough to blot out the sun.",
                        "next": "enc_235",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("pPharazon_Dom", 0.14),
                            ("pPharazon_Guile", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your calculated clemency bewilders the captains more deeply than torture ever could. They sail west whispering that the Dark Lord speaks flawless Adûnaic and fights with cold, kingly poise — planting an uneasy fascination alongside their rage.",
                        "next": "enc_237",
                        "des": ("pPharazon_Guile", 0.45, "Order_Chaos", 0.35, 0.08, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your Variag war-chiefs mutter bitterly among the burnt piers at seeing prized western prisoners released unbloodied, mistaking subtle bait for sudden softness. You silence their murmurs with a single cold glance that turns the salt wind to frost, reminding them whose sovereign will rules every league of this shore.",
                        "next": "enc_236",
                        "des": ("Domination_Mercy", 0.35, "Autonomy_Fealty", 0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.06),
                            ("pKhamul_Autonomy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Raze the fortress piers to naked bedrock and raise black iron beacons so Westernesse sees the coast belongs to Mordor.",
                "reactions": [
                    {
                        "text": "Sledgehammers and volcanic pitch reduce three centuries of Númenórean stonework to black slag before sunrise. Passing western ships behold smoking ruins crowned with your iron sigil, carrying back grim proof that Middle-earth's coasts have closed against them.",
                        "next": "enc_236",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.35, 0.16),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.06),
                            ("pPharazon_Dom", 0.12),
                            ("pElendil_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "You walk the smoking sea-wall to supervise the demolition yourself, salvaging Númenórean bronze rivets, counterweights, and clean mortise-locks for Barad-dûr's deep smithies while tumbling the scorched ashlar into the rising tide. Even amid calculated ruin, your Aulëan craftsman's eye refuses to waste fine alloy.",
                        "next": "enc_235",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.35, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pAule_Craft", 0.06),
                            ("pPharazon_Dom", 0.08),
                        ],
                    },
                    {
                        "text": "The sheer savagery of the scorched haven hardens Númenor's bitterly divided houses into brief, furious unity across the Sundering Sea. Even cautious sea-captains who once distrusted Armenelos's imperial greed pledge their finest timber and iron keels to a crushing punitive crossing eastward.",
                        "next": "enc_237",
                        "des": ("FairForm_Terror", -0.45, "pElendil_Terror", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Guile_Candor", -0.08),
                            ("pPharazon_Dom", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Spare the Faithful harbour of Pelargir conspicuously while burning the King's Men forts, sowing bitter suspicion between western factions.",
                "reactions": [
                    {
                        "text": "While three royal strongholds smoulder on the headlands, Pelargir's lanterns burn undisturbed through the night. Within a month Ar-Pharazôn's spies accuse Amandil's kin of secret treason, fracturing Númenor's unity before a single oar dips eastward.",
                        "next": "enc_237",
                        "des": ("Guile_Candor", 0.50, "pAmandil_Guile", 0.35, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pAmandil_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.06),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Amandil's harbour-wardens read your ruse at once and double their watches in cold silence, refusing both your trap and the King's rage. Still, the poison works upon the hotter heads in Armenelos, hastening their great muster.",
                        "next": "enc_235",
                        "des": ("p2Amandil_Pharazon_Manwe", 0.45, "Order_Chaos", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pAmandil_Guile", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Your hungry orcish raiders snarl and grumble at being held back from Pelargir's rich silver warehouses, forcing the Witch-king to ride down the muddy river-road and scourge a dozen mutinous pack-captains back into trembling silence beneath your grander design.",
                        "next": "enc_236",
                        "des": ("Domination_Mercy", 0.40, "pKhamul_Anchor", 0.30, 0.02),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("Order_Chaos", 0.06),
                            ("Morgoth_Echo", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stride the captured quay in luminous gilded plate, offering harbour merchants clean imperial coinage and royal protection.",
                "vis": make_metric_gate("FairForm_Terror", 0.25, "Order_Chaos", 0.20, 0.75, "Morgoth_Echo", "Less Than or Equal To", 0.35),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.15, "Craft_Sorcery", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Unhelmed beneath the harbour torches, you look like a sovereign out of the Elder Days rather than the Shadow of Mordor. Sea-traders kneel willingly to kiss your golden staters, carrying tales of your dazzling courtliness across every western port.",
                        "next": "enc_237",
                        "des": ("FairForm_Terror", 0.50, "Craft_Sorcery", 0.35, 0.16, ("Morgoth_Echo", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.06),
                            ("pPharazon_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "A captive Númenórean harbour-scribe sketches your serene, unhelmed profile on salt-stained vellum before his quiet release. When Ar-Pharazôn beholds that calm, godlike face upon the council-table of Armenelos, cold jealousy sharpens his royal wrath into a vow to drag you west in person.",
                        "next": "enc_235",
                        "des": ("pPharazon_Dom", 0.45, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pPharazon_Dom", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even your sternest Easterling officers straighten their backs beside your luminous presence, briefly believing they serve a world-rebuilder rather than a tyrant — though you know how fragile that splendour will prove when steel meets steel.",
                        "next": "enc_236",
                        "des": ("Order_Chaos", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },

    {
        "id": "enc_233",
        "title": "Usurpation of the Silver Sceptre",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Before dawn your black-sailed intelligence cutters reach the Mouths of the Harnen bearing "
            "sealed dispatches from western ports. Tar-Palantir the Repentant is dead, and his fierce "
            "nephew Pharazôn — veteran of colonial wars and darling of the great ship-captains — has "
            "seized the Silver Sceptre against ancient law, compelling Queen Tar-Míriel into wedlock "
            "and renaming her Ar-Zimraphel in the speech of Men. Now Ar-Pharazôn the Golden rules "
            "Armenelos, richest and proudest of all mortal monarchs, already cursing your title as King "
            "of Men before his cheering council. Above the map-table of Barad-dûr, you trace the five "
            "peninsulas of Númenor in crimson chalk while the fires of Orodruin flicker on the stone."
        ),
        "options": [
            {
                "text": "Dissect Ar-Pharazôn's vanity and creeping terror of old age until every decree he issues becomes transparent to you.",
                "reactions": [
                    {
                        "text": "Reading his speeches side by side with court gossip from Rómenna, you behold his core with surgical clarity: a conqueror drunk on glory who wakes sweating from dreams of the grey grave. A king terrified of dying is already halfway yours.",
                        "next": "enc_235",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Guile", 0.40, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "You mark how Ar-Pharazôn broke Númenor's own succession law to grasp power — proving he already despises the Valar's ancient boundaries. Better still, his forced marriage to Tar-Míriel leaves the Faithful grieving and voiceless in his shadow.",
                        "next": "enc_237",
                        "des": ("Order_Chaos", 0.45, "p2Amandil_Pharazon_Manwe", 0.40, 0.10, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("pAmandil_Guile", 0.08),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Even your cold intellect feels a flicker of grim respect for Pharazôn's decisive ruthlessness: unlike timid Elven-kings, he understands that crowns belong to wills strong enough to seize them — which will make breaking him all the sweeter.",
                        "next": "enc_236",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pManwe_Echo", 0.06),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Double the provocation: mint gold staters stamped with your crowned brow as Lord of the Earth and flood Umbar's markets.",
                "reactions": [
                    {
                        "text": "Thousands of gleaming high-purity coins stamped with your serene crown circulate through Umbar's taverns within a moon. A chest of them reaches Ar-Pharazôn's council-table, driving the Golden King to swear a public oath to bring you home in fetters.",
                        "next": "enc_235",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.16),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pPharazon_Dom", 0.14),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your Aulëan mint-masters strike the dies so exquisitely that even Númenórean goldsmiths admire the relief before melting the bullion down in shame. Your taunt pierces both Ar-Pharazôn's pride in kingship and his pride in craft.",
                        "next": "enc_237",
                        "des": ("FairForm_Terror", 0.45, "pPharazon_Dom", 0.35, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your brazen golden challenge rallies Ar-Pharazôn's admirals and smith-lords faster than Mordor's spies expected. Across western shipyards and hill-forges, Númenórean furnaces roar day and night, hammering out hollow-steel bows and tall cuirasses far heavier than your eastern tributaries can easily pierce.",
                        "next": "enc_236",
                        "des": ("Morgoth_Echo", 0.40, "Domination_Mercy", 0.35, 0.02),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pPharazon_Dom", 0.12),
                            ("Order_Chaos", -0.06),
                            ("pKhamul_Autonomy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Slip covert whisperers into Rómenna to gauge whether Amandil and his son Elendil can still restrain the Golden King's wrath.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "pAmandil_Guile", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "FairForm_Terror", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Your agents return with priceless clarity: Amandil remains on the King's Council for the sake of childhood friendship, yet his warnings against pride fall on deaf ears. The Faithful are cornered, watching their own White Tree wither in silent dread.",
                        "next": "enc_237",
                        "des": ("pAmandil_Guile", 0.45, "Guile_Candor", 0.45, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pAmandil_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "One spy is caught by Elendil's watchful harbour-guard and drowned without trial, yet his final cipher still crosses the sea: the Faithful fear your subtlety far more than your armies, and will urge the King never to carry you west.",
                        "next": "enc_235",
                        "des": ("pElendil_Terror", -0.40, "p2Amandil_Pharazon_Manwe", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.06),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Learning that Amandil's sober counsel is already suspect inside Armenelos hands you a razor-sharp weapon for the years ahead: whatever the Lord of Andúnië urges against you in the royal chamber, Ar-Pharazôn's fierce jealousy will drive the King to choose the exact opposite.",
                        "next": "enc_236",
                        "des": ("pPharazon_Guile", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stoke the deep foundries of Gorgoroth to forge iron chains, war-chariots, and black siege-rams against any western landing.",
                "reactions": [
                    {
                        "text": "For five smoking years your furnaces redden the night sky beneath Orodruin while legions of Orcs and Easterlings drill along the southern roads. Yet even as your smithies hammer out endless blades, you notice how dull mortal steel looks beside western reports.",
                        "next": "enc_236",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.16),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", -0.08),
                            ("Ring_Anchor", 0.06),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Your massive mobilization drains the tributary granaries of Rhûn and Khand, leaving uneasy murmurs beneath the whips of your overseers — a vast host on parchment whose hearts may crack at the first glint of western steel.",
                        "next": "enc_236",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.08, ("Order_Chaos", -0.10, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", -0.06),
                            ("pKhamul_Anchor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Rumours of Mordor's roaring volcanic foundries reach Umbar's coastal scouts and swell Ar-Pharazôn's fierce determination to outbuild the entire mortal world. From Rómenna to Eldalondë, ancient oak-groves fall beneath royal axes as western shipyards turn into towering forests of bronze-shod keels.",
                        "next": "enc_235",
                        "des": ("pPharazon_Dom", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", -0.08),
                            ("pPharazon_Guile", -0.06),
                        ],
                    },
                ],
            },
        ],
    },

    {
        "id": "enc_234",
        "title": "The Ledger of the Nine and the Sea-Kings",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Deep inside Barad-dûr's vaulted archive, pale brazier-light glints off three tall figures "
            "draped in black samite and tarnished silver mail. Once they were proud lords of "
            "Númenórean blood who accepted your Rings in hunger for endless dominion; now their eyes "
            "burn unseen beneath hollow hoods, yet their memories of Armenelos remain sharp as "
            "surgeon's steel. Beside them stands Khamûl, tallying the tributary hosts of Rhûn and "
            "Harad upon waxed tablets. No fleet of Mordor can cross the Sundering Seas to storm "
            "Elenna's cliffs, he murmurs — yet pride builds roads where ships cannot sail. You weigh "
            "how best to spend the eerie knowledge locked inside your wraith-captains' faded minds."
        ),
        "options": [
            {
                "text": "Interrogate your Númenórean Ringwraiths on the secret liturgy, vanity, and death-dread of the King's Council.",
                "reactions": [
                    {
                        "text": "Their hushed, dry voices conjure Armenelos stone by stone: the gilded tombs growing grander than palaces, the whispers cursing the Ban of the Valar, the alchemists failing to preserve dead flesh. You smile in the dark — here is a lever to topple an island.",
                        "next": "enc_237",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.40, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Drawing forgotten memories out of the three Ringwraiths strips away another thin shred of their vanished mortal selves, binding their fading wills even tighter to the One Ring while illuminating the exact personal jealousies dividing Ar-Pharazôn's proudest ship-admirals.",
                        "next": "enc_235",
                        "des": ("Domination_Mercy", 0.45, "pKhamul_Anchor", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pKhamul_Anchor", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("pKhamul_Autonomy", -0.08),
                        ],
                    },
                    {
                        "text": "The Witch-king himself recalls the old royal oaths of Eru spoken atop Meneltarma — and how hollow those vows have grown on modern tongues. With cold precision you note the exact words that will turn faith into heresy.",
                        "next": "enc_237",
                        "des": ("Morgoth_Echo", 0.45, "p2Pharazon_Manwe_Sauron", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Order Khamûl to muster sixty thousand Easterling horse and Haradric war-beasts along the southern approaches as an iron wall.",
                "reactions": [
                    {
                        "text": "Black banners rise across the steppes of Khand and the red dunes of Harad as tributary kings obey your iron summons. Vast dust-clouds roll toward Mordor's plains — a terrifying spectacle from afar, though Khamûl quietly doubts whether mortal auxiliaries can stand against Númenórean steel.",
                        "next": "enc_236",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.35, 0.16),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("Guile_Candor", -0.08),
                            ("FairForm_Terror", -0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "You arrange the tributary divisions by strict logistic grids — forage, wells, signal-fires — turning wild horsemen into an orderly instrument. Even if the host later breaks, its disciplined muster buys you five precious years of observation.",
                        "next": "enc_235",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.30, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("pPharazon_Dom", 0.08),
                        ],
                    },
                    {
                        "text": "Harsh, relentless conscription sparks quiet resentment beneath the embroidered tents of the southern desert lords, who kneel and swear fealty aloud before your heralds while glancing nervously toward the western horizon where gilded Númenórean sails have already begun to gather.",
                        "next": "enc_236",
                        "des": ("Morgoth_Echo", 0.40, "FairForm_Terror", -0.35, 0.02, ("Order_Chaos", -0.20, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("pKhamul_Autonomy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch silent spies to Umbar's shipyards to count every bronze-sheathed keel and measure the scale of Númenor's coming crossing.",
                "reactions": [
                    {
                        "text": "Night after night your informants tally timber barges, bronze-shod rams, and deep-draft transports crowding Umbar's outer mole. Long before the horizon blackens, you know Ar-Pharazôn is bringing not a raid, but an entire civilization in armour.",
                        "next": "enc_235",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.16),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Your covert agents along the wharves also sketch the exact painted banner-heraldry of every great Númenórean noble house sailing east — placing the names, private blood-feuds, and gambling debts of a hundred arrogant sea-captains upon your desk before their boots ever touch dry sand.",
                        "next": "enc_237",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Guile", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("pAmandil_Guile", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "When whispered reports of towering western war-galleys leak through your supply trains into the outer barracks, cold dread ripples among your mortal auxiliaries faster than fever — warning you early how brittle raw terror proves when confronted by greater splendour.",
                        "next": "enc_236",
                        "des": ("FairForm_Terror", -0.35, "pKhamul_Anchor", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("Order_Chaos", 0.06),
                            ("Autonomy_Fealty", -0.06),
                            ("pPharazon_Dom", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Strike a delicate harmonic resonance through the Nine Rings so your Númenórean wraiths recover their courtly grace without regaining autonomy.",
                "vis": make_metric_gate("Ring_Anchor", 0.25, "Craft_Sorcery", 0.10, 0.80, "Guile_Candor", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Domination_Mercy", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "A fine tremor passes from the One Ring into their pale bands. For an eerie hour the wraiths recite lost high-court cadences of Armenelos in voices cold yet immaculate, teaching you the exact intonation that disarms a proud King's Man.",
                        "next": "enc_237",
                        "des": ("Ring_Anchor", 0.45, "FairForm_Terror", 0.40, 0.16, ("Craft_Sorcery", 0.20, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "The Witch-king stiffens beneath the harmonic pull, briefly remembering his vanished mortal crown before your will snaps the leash taut again. You gain priceless court-lore, yet note how sharply the greatest of the Nine still strains against servitude.",
                        "next": "enc_235",
                        "des": ("pKhamul_Autonomy", 0.40, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                            ("pKhamul_Anchor", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Drawing so cleanly upon the Ring's deeper architecture reminds you how vast its reach remains across distance — confirming that even separated by leagues of stone or sea, its anchor will never wholly slip your hand.",
                        "next": "enc_236",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 2 (3 lanes): enc_235, enc_236, enc_237 -> enc_238, enc_239, enc_240
    # ------------------------------------------------------------------
    {
        "id": "enc_235",
        "title": "The Sea Turns Black With Golden Sails",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the autumn of the year 3261, five years of hammering in western shipyards come due in "
            "a single blinding sunrise. Through your obsidian scrying-basin atop Barad-dûr — and the "
            "trembling courier-birds loosed from the headlands of Umbar — you behold the western sea "
            "disappear beneath a moving forest of masts. Thousands of towering Númenórean war-ships "
            "fill the mighty haven from cliff to cliff, their sails dyed purple, crimson, and beaten "
            "gold, their bronze-plated rams flashing like dragon-fangs upon the swell. Brass and silver "
            "trumpets split the morning air until seabirds tumble stunned into the foam. Never since "
            "the Host of Valinor broke Thangorodrim has such mortal majesty darkened the shores of "
            "Middle-earth."
        ),
        "options": [
            {
                "text": "Count every transport, siege-tower, and supply-barge with icy precision, measuring Ar-Pharazôn's pride against his logistics.",
                "reactions": [
                    {
                        "text": "Where lesser eyes see invincible radiance, your Aulëan mind tallies draft-weight, freshwater casks, and royal vanity. An emperor who sails across half the world with three hundred gilded state-barges has come to collect awe, not merely territory.",
                        "next": "enc_239",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.35, 0.16),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pPharazon_Guile", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "You summon the Nine immediately to match every hull-count against Mordor's food-stores and fortifications. Numbers do not lie: you can bleed this host at your gates for years, yet never reach the island that spawned it.",
                        "next": "enc_238",
                        "des": ("pKhamul_Anchor", 0.40, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pPharazon_Dom", 0.08),
                        ],
                    },
                    {
                        "text": "Studying the exquisite hammered gold-work sweeping down the flagship's tall prow, you feel an unexpected pang of austere recognition: here stands mortal craftsmanship grown nearly Vala-bright in form, yet hollowed rotten inside by frantic dread of the quiet grave.",
                        "next": "enc_240",
                        "des": ("FairForm_Terror", 0.45, "pAule_Craft", 0.35, 0.04, ("Morgoth_Echo", -0.15, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pAule_Craft", 0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unfurl the blazing Lidless Eye banners over Mordor's passes and summon every tributary host to hold the inland plains.",
                "reactions": [
                    {
                        "text": "War-horns answer from every watchtower of the Ephel Dúath as Easterling horsemen, Haradric phalanxes, and swarming Orc-legions choke the dusty roads. Yet even from your parapet you hear the thin tremor of terror beneath their war-cries.",
                        "next": "enc_238",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.16),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Guile_Candor", -0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("pPharazon_Dom", 0.10),
                        ],
                    },
                    {
                        "text": "You walk your inner ramparts to test Mordor's defensive perimeter with icy thoroughness, tallying cisterns, arrows, and volcanic slag-trenches to calculate how many bitter winters Barad-dûr's obsidian bastions could endure if Ar-Pharazôn truly dared storm the Black Gate.",
                        "next": "enc_239",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Watching the crimson Eye-banners snap fiercely in the hot volcanic ash-wind, you recognize that the grand theatre of defiance has served its exact purpose: now let the breathtaking contrast between blazing iron dread and silken unarmed surrender dazzle the Golden King's eyes.",
                        "next": "enc_240",
                        "des": ("Guile_Candor", 0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pPharazon_Guile", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Smile into the scrying-basin: an emperor who builds an armada this vast to answer an insult is already chained to his own vanity.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "pPharazon_Dom", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Your quiet laughter chills the obsidian chamber. Ar-Pharazôn thinks he brings chains for a rebel vassal; in truth he has built a golden ferry to carry the Maia of Aulë straight into the heart of Armenelos unharmed.",
                        "next": "enc_240",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Dom", 0.40, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pPharazon_Guile", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Stepping back from the darkened scrying-basin, you summon the Witch-king and Khamûl up the obsidian stair to hear a design neither mortal steel nor screaming orcish fury could ever conceive: how to yield a single afternoon and capture an island empire.",
                        "next": "enc_238",
                        "des": ("Order_Chaos", 0.45, "pKhamul_Anchor", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Yet even as you savour the cold geometric elegance of the snare, you weigh its iron peril without self-deception: once aboard that gilded Númenórean flagship, no basalt walls of Mordor will stand between your throat and a suspicious King's sudden blade.",
                        "next": "enc_239",
                        "des": ("Autonomy_Fealty", 0.45, "pAmandil_Guile", 0.35, 0.04, ("Guile_Candor", 0.25, -0.30)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pAmandil_Guile", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Send a subtle pulse of unseen dread across Umbar's anchorage to test whether Númenórean resolve still resists your shadow.",
                "reactions": [
                    {
                        "text": "Your cold psychic wave washes over the harbour masts, making dock-horses scream and lesser deck-hands blanch — yet the tall captains in winged helms merely tighten their sword-belts and blow louder brass blasts. Mere terror will not break Elros's heirs.",
                        "next": "enc_239",
                        "des": ("FairForm_Terror", -0.45, "Ring_Anchor", 0.40, 0.14),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("FairForm_Terror", -0.08),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your cold psychic wave rebounds off an unexpected pocket of calm steadiness near the western anchorage: Amandil's silver-pennanted ships ride completely untouched by panic, proving that some among Westernesse still hold fast to the unshaken discipline of Eldamar's ancient grace.",
                        "next": "enc_240",
                        "des": ("pAmandil_Guile", 0.45, "pElendil_Terror", -0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Beside your high basalt spire the Nine stir restlessly like chained war-hounds catching hot iron upon the wind, whispering fiercely for leave to unleash full sorcerous storm and shadow-dread upon Umbar's crowded anchorage before the western legions form ashore.",
                        "next": "enc_238",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
        ],
    },

    {
        "id": "enc_236",
        "title": "The Seven Days of Glittering Silence",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "For seven blinding days Ar-Pharazôn's host marches inland from the Haven of Umbar across "
            "the baked plains toward Mordor, and no song or drunken boast rises from their ranks — "
            "only the rhythmic iron hush of tens of thousands of bronze greaves moving in flawless "
            "order. Banners of white, gold, and scarlet ripple above forests of hollow-steel bows and "
            "tall lances. Before a single arrow flies, cold panic gutters through your outer lines. "
            "Whole companies of Orcs howl and crawl back into volcanic fissures; Haradric chiefs strike "
            "their silk pavilions under moonless dark; even hardened Easterling horsemen turn their "
            "reins east, whispering that the ancient sea-kings have returned as wrathful gods."
        ),
        "options": [
            {
                "text": "Let the terrified auxiliaries scatter without spending your own strength whipping broken clay into a wall that cannot hold.",
                "reactions": [
                    {
                        "text": "You watch the desertion from Barad-dûr's balcony with dry detachment. Why waste a single spark of Maia fëa binding frightened rabble when their flight makes Ar-Pharazôn's pride swell twice as high — and twice as blind?",
                        "next": "enc_239",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.16),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pPharazon_Dom", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Inside the echoing iron war-vault, Khamûl inclines his hooded head grimly in approval of your cold restraint: far wiser to preserve the core Mordor guard and the Nine intact behind black stone than bleed them trying to shame broken, fleeing tributaries.",
                        "next": "enc_238",
                        "des": ("pKhamul_Anchor", 0.40, "Autonomy_Fealty", 0.35, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pKhamul_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pKhamul_Autonomy", 0.06),
                        ],
                    },
                    {
                        "text": "Watching a tributary army dissolve like dry mist without a single blade crossing confirms the hard truth you learned in Eregion long ago: raw terror is brittle currency, whereas luminous persuasion penetrates vaulted stone halls no iron whip can ever strike.",
                        "next": "enc_240",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.35, 0.04, ("Guile_Candor", 0.20, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pAule_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Ride forth in black majesty with the Witch-king to cut down the fleeing chieftains and bind the remaining lines by raw dread.",
                "reactions": [
                    {
                        "text": "Black fire and shrieking steel descend upon the mutinous camps before midnight. Twenty desert princes hang from iron pikes by dawn, halting the stampede — yet the hollow, trembling men who remain look more like ghosts than soldiers.",
                        "next": "enc_238",
                        "des": ("Domination_Mercy", 0.50, "FairForm_Terror", -0.40, 0.16),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Order_Chaos", -0.06),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your ruthless purge slows the collapse just enough to prove to western outriders that Mordor's heart still obeys a single pitiless will, even as you privately calculate that battle on the open plain would be ruinous.",
                        "next": "enc_239",
                        "des": ("Order_Chaos", 0.40, "pPharazon_Dom", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Wiping dark volcanic ash and blood from your iron gauntlets back inside the silent tower, you note with grim theatrical satisfaction how blinding the contrast will seem when you shed this dreadful panoply for serene silver grace before Ar-Pharazôn's dazzled eyes.",
                        "next": "enc_240",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.30, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pPharazon_Guile", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stand alone upon the high rampart and take the cold measure of mortal craft honed by Elros's blood to outstrip your orc-hordes.",
                "reactions": [
                    {
                        "text": "Watching their steel columns wheel in unison across the dust, your craftsman's mind feels a sting of austere admiration. Melkor's crude spawn will never match disciplined Men of Westernesse on open ground; only a higher art — craft of will and tongue — can unmake them.",
                        "next": "enc_239",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.45, 0.16),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Guile_Candor", 0.08),
                            ("pAule_Craft", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "You turn silently inward toward your high obsidian mirror-sanctum, resolved to answer mortal splendour with higher immortal splendour: if Ar-Pharazôn worships noble bearing and golden majesty, then Tar-Mairon shall step forth fairer and statelier than any prince of Elros's proud line.",
                        "next": "enc_240",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.35, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pPharazon_Guile", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Descending the black stair into your iron war-room, you lay this stark verdict before the Witch-king and his silent brethren: the crude age of screaming orc-hordes has met its match, and Mordor must master a subtler game to outlast Westernesse.",
                        "next": "enc_238",
                        "des": ("Autonomy_Fealty", 0.40, "pKhamul_Autonomy", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("pKhamul_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Withdraw your disciplined Mordor guard behind the Morannon in crisp silence, staging the retreat so Ar-Pharazôn thinks victory was effortless.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "pPharazon_Dom", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Not a single elite cohort breaks rank; they fold cleanly behind the Black Gate like chessmen cleared to expose a deliberate gambit. Ar-Pharazôn's heralds ride back intoxicated by an unbloodied conquest, blinding the King to the snare closing around his glory.",
                        "next": "enc_240",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.45, 0.16, ("Domination_Mercy", 0.05, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pPharazon_Dom", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your crisp, orderly withdrawal spares ten thousand seasoned iron-clad troops to hold Gorgoroth securely under the Nine's regency while leaving the approaches eerily empty — a clean ash-grey stage upon which your lone unarmed descent will look twice as dramatic.",
                        "next": "enc_238",
                        "des": ("pKhamul_Anchor", 0.40, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Far out upon the western flank, Amandil's sharp-eyed officers clad in sober sea-grey notice at once how suspiciously intact your elite rear-guard retires — yet their quiet warnings are drowned beneath the triumphal brass blasts of the gloating King's Men.",
                        "next": "enc_239",
                        "des": ("pAmandil_Guile", 0.45, "p2Amandil_Pharazon_Manwe", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pAmandil_Guile", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
        ],
    },

    {
        "id": "enc_237",
        "title": "The Camp on the Hill of Banners",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Upon a bare hill commanding the southern plain, Ar-Pharazôn pitches a royal pavilion of "
            "woven gold-cloth taller than a fortress keep, ringed by an ordered city of steel tents, "
            "burnished standards, and disciplined watch-fires. No howling horde sits before Mordor, but "
            "an empire of proud symmetry rivaling your own finest works. At high noon three heralds in "
            "winged sea-helms ride under white banners to the foot of your outworks, winding silver "
            "horns that ring clear across the ash-waste. In ringing Adûnaic they proclaim the Golden "
            "King's decree: that the self-styled King of Men descend unarmed from his dark tower, "
            "humble himself upon the hill, and swear fealty to the Lord of Westernesse."
        ),
        "options": [
            {
                "text": "Receive the royal heralds with austere courtly poise, returning neither taunt nor hasty oath while reading their pride.",
                "reactions": [
                    {
                        "text": "Offering them wine in silver chalices while your iron guards stand silent as statues, you answer in flawless high Adûnaic that Ar-Pharazôn's summons shall be weighed with fitting gravity. The heralds ride back unsettled, unsure whether they met a cornered tyrant or an equal sovereign.",
                        "next": "enc_240",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.16),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pPharazon_Guile", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Listening closely to every clipped Adûnaic phrase of their proclamation, you hear Ar-Pharazôn's personal vanity throbbing clearly beneath the ancient heraldic formula: the Golden King craves a living, glittering vassal at his boot-heel, not a charred corpse buried beneath fallen masonry.",
                        "next": "enc_239",
                        "des": ("Order_Chaos", 0.45, "pPharazon_Dom", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Dismissing the royal envoys with grave, unhurried courtesy beneath your iron gate, you turn straight toward the Witch-king and Khamûl waiting motionless inside the basalt arch: Ar-Pharazôn's golden summons has arrived at last, and Mordor's destiny forks before nightfall.",
                        "next": "enc_238",
                        "des": ("pKhamul_Anchor", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Keep the heralds waiting three burning hours beneath Orodruin's ash-plume while black war-drums roll from your battlements.",
                "reactions": [
                    {
                        "text": "Sweat trickles beneath the heralds' silver helms as deep subterranean drums shake the gravel beneath their stallions' hooves. They stand firm without flinching, yet carry back word that Barad-dûr is no cowed fortress ready to crumble cheaply.",
                        "next": "enc_238",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.16),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pPharazon_Dom", 0.10),
                            ("Guile_Candor", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Testing their discipline under volcanic ash buys you three unhurried hours atop your high casements to map the hill's exact stone approaches, supply-wagons, horse-lines, and outer sentry reliefs before convening your final strategic reckoning inside the iron vault.",
                        "next": "enc_239",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "When you finally emerge onto the terrace in calm silence after hours of thunder, the sudden stillness unsettles the eldest herald far more than the drums — a preview of the theatrical poise you intend for his King.",
                        "next": "enc_240",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Guile", 0.35, 0.04, ("FairForm_Terror", 0.0, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("Domination_Mercy", 0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Look past the heralds toward the western flank where Amandil's sober grey-clad officers hold aloof, marking your sharpest adversary inside the camp.",
                "vis": make_metric_gate("Guile_Candor", 0.25, "pAmandil_Guile", 0.20, 0.75, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Through your far-seeing glass you study the silver-haired Lord of Andúnië standing quiet beside the royal standards. Amandil shares none of his King's giddy triumph; his stern eyes scan your dark ramparts like a watchman smelling rot beneath perfume. You mark him first for ruin.",
                        "next": "enc_240",
                        "des": ("pAmandil_Guile", 0.50, "Guile_Candor", 0.45, 0.16, ("FairForm_Terror", 0.25, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pAmandil_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Observing how far back Ar-Pharazôn stations the sober Faithful captains from his glittering golden pavilion confirms your sharpest reading of western court politics: the few lords wise enough to distrust your silence have already lost the Golden King's impatient ear.",
                        "next": "enc_239",
                        "des": ("p2Amandil_Pharazon_Manwe", 0.45, "Order_Chaos", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "You summon Khamûl beside the narrow spy-glass to memorize Amandil's white-tree emblems and his tall sons' household escorts across the sunlit plain — filing away every detail of the Faithful lineage against the reckoning when Westernesse finally cracks open.",
                        "next": "enc_238",
                        "des": ("pKhamul_Anchor", 0.40, "p2Khamul_Elendil_Sauron", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pKhamul_Anchor", 0.10),
                            ("p2Khamul_Elendil_Sauron", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Return a silken message praising Ar-Pharazôn's unmatched splendour and asking to meet him face-to-face as becomes two sovereigns.",
                "reactions": [
                    {
                        "text": "Your gilded parchment flatters without groveling, naming Ar-Pharazôn the sole monarch worthy to receive Tar-Mairon's homage in person. On the hill, the Golden King reads your words aloud with gleaming eyes, already imagining the cheers waiting in Armenelos.",
                        "next": "enc_240",
                        "des": ("FairForm_Terror", 0.45, "pPharazon_Dom", 0.40, 0.16),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Dom", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "The Witch-king hisses sharply like cold iron plunged in brine when he learns what silken homage your courier carried out the gate, forcing you to convene the Nine immediately to bind their fierce loyalty to a submission they cannot yet comprehend.",
                        "next": "enc_238",
                        "des": ("pKhamul_Autonomy", 0.40, "Domination_Mercy", 0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                            ("Autonomy_Fealty", -0.06),
                            ("Domination_Mercy", 0.06),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Even as the courier spurs away toward the golden tent, you run a cold final audit of the trade: you lay down one contested title in the East to grasp the steering-oar of the world's greatest sea-power.",
                        "next": "enc_239",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.06),
                            ("Morgoth_Echo", -0.08),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 3 (3 lanes): enc_238, enc_239, enc_240 -> enc_241, enc_242
    # ------------------------------------------------------------------
    {
        "id": "enc_238",
        "title": "War Council of the Nine in the Iron Vault",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "High inside Barad-dûr's iron war-chamber, where narrow obsidian casements frame the "
            "distant constellations of Ar-Pharazôn's campfires, you convene the Nine for the gravest "
            "reckoning since Eregion burned. The Witch-king speaks first, his voice grating like rusted "
            "iron across frost: he urges a bitter siege behind the Black Gate, bleeding the western "
            "legions across volcanic trenches until winter and pride break their resolve. Khamûl "
            "answers with colder arithmetic: even if Mordor's walls stand unbroken for twenty years, "
            "you have no fleet to cross the Sundering Sea, and Númenor will simply forge stronger "
            "hosts unless a blade enters its own royal council. Nine unseen gazes wait upon your word."
        ),
        "options": [
            {
                "text": "Endorse Khamûl's colder calculus: yield the field to seize Ar-Pharazôn's ear and break Westernesse from within.",
                "reactions": [
                    {
                        "text": "You trace a finger across the ocean on the black marble map and tap Armenelos directly. 'Steel breaks against cliffs,' you tell the Nine softly. 'Vanity opens its own gates.' Khamûl bows in silent reverence while the Witch-king slowly sheaths his pale wrath.",
                        "next": "enc_241",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Once the subtle gambit is chosen, practical reckonings crowd immediately upon your table: above all, whether the One Ring shall sleep sealed beneath Barad-dûr's deep adamant vaults or ride veiled against your pulse across the dark western waves.",
                        "next": "enc_241",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.35, 0.10, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Khamûl asks quietly who shall hold the reins of Mordor's garrisons and eastern tributaries during the long years while the Dark Tower stands empty of its Lord — turning your mind straight to the regency.",
                        "next": "enc_242",
                        "des": ("pKhamul_Autonomy", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Respect the Witch-king's military warning and drill both captains on how to hold Mordor impregnable in your absence.",
                "reactions": [
                    {
                        "text": "You refuse to dismiss the Witch-king's counsel lightly; if Ar-Pharazôn senses weakness behind your submission, he may leave an occupation army at the Morannon. Together you draft strict garrison rotations, supply caches, and secret mountain relays.",
                        "next": "enc_242",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.16),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pKhamul_Anchor", 0.10),
                            ("pKhamul_Autonomy", 0.08),
                            ("Guile_Candor", -0.06),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                    {
                        "text": "The Witch-king inclines his shadowed helm in cold respect, mollified that his martial craft remains prized even inside an architecture of silk and courtly flattery. His loyalty hardens like oil-quenched iron, ready to keep Barad-dûr's empty throne inviolate until your return.",
                        "next": "enc_242",
                        "des": ("pKhamul_Anchor", 0.45, "Autonomy_Fealty", 0.35, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pKhamul_Anchor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Yet as you entrust Barad-dûr's deepest obsidian locks to the Witch-king's silent wardenship, both master and servant fall utterly still before the heavy, unvoiced question gleaming quietly upon your right hand: where shall the Master-ring sleep while you sail west?",
                        "next": "enc_241",
                        "des": ("Ring_Anchor", 0.45, "pKhamul_Autonomy", -0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Autonomy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Test the Nine's obedience directly as you speak of sailing west, tightening the unseen chains of their Rings.",
                "reactions": [
                    {
                        "text": "When you speak of crossing the Great Sea alone, a faint ripple of ancient ambition stirs inside two of the wraith-lords. Instantly you flex your finger; invisible fire clenches their fëar until all nine drop to one knee upon the basalt flags.",
                        "next": "enc_242",
                        "des": ("Domination_Mercy", 0.50, "Ring_Anchor", 0.45, 0.16),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("pKhamul_Anchor", 0.12),
                            ("pKhamul_Autonomy", -0.12),
                            ("FairForm_Terror", -0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Feeling how effortlessly the One Ring bends even deathless wraith-kings to their knees makes you pause with sudden, crystalline caution: whatever peril unfolds aboard Ar-Pharazôn's gilded flagship, no greedy mortal hand may ever come within reach of this plain gold band.",
                        "next": "enc_241",
                        "des": ("Order_Chaos", 0.40, "Ring_Anchor", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pKhamul_Autonomy", -0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "The Witch-king endures the white-hot sear of your sovereign will without a single sound, rising with colder, quieter obedience — yet you register a sharp administrative truth: regents governed purely by pain must always be watched by carefully counterbalanced deputies.",
                        "next": "enc_242",
                        "des": ("Morgoth_Echo", 0.40, "Guile_Candor", 0.35, 0.04, ("Domination_Mercy", 0.30, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pKhamul_Autonomy", -0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unveil your boldest design to the Witch-king and Khamûl: turn Ar-Pharazôn's hubris against the Valar themselves so West destroys West.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "Morgoth_Echo", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("p2Pharazon_Manwe_Sauron", "Greater Than or Equal To", 0.00, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Even the deathless wraiths fall utterly still as your grand theorem unfolds: tempt Ar-Pharazôn to break the Ban of the Valar, and let Manwë's own wrath erase Númenor from the sea — removing both your rivals in one stroke.",
                        "next": "enc_241",
                        "des": ("Guile_Candor", 0.50, "Morgoth_Echo", 0.45, 0.16),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.14),
                            ("pManwe_Echo", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Khamûl's dry whisper trembles with dark awe: 'If the Lords of the West smite their own favoured children, then Middle-earth stands empty of shields forever.' Yet such a cataclysm demands iron contingency plans in Mordor before you sail.",
                        "next": "enc_242",
                        "des": ("Order_Chaos", 0.45, "p2Pharazon_Manwe_Sauron", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "If the Undying Lands truly answer with thunder and drowning waves, you realize in a flash of chilling foresight, your body may be caught in the ruin — making the safe concealment of the One Ring inside Barad-dûr a matter of eternal survival.",
                        "next": "enc_241",
                        "des": ("Ring_Anchor", 0.50, "Autonomy_Fealty", 0.40, 0.06, ("Morgoth_Echo", 0.25, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
        ],
    },

    {
        "id": "enc_239",
        "title": "The Calculus of Attrition and Pride",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Alone upon the iron parapet above the Gorgoroth ash-plain, you weigh Barad-dûr's deep "
            "cisterns, basalt curtain-walls, and slag-ramparts against the gleaming discipline "
            "encamped below the southern ridge. Your fortress's foundations are riveted directly "
            "into the One Ring; Ar-Pharazôn might hurl his sea-legions against the Black Gate for "
            "thirty winters and never topple your highest pinnacle. Yet what prize waits at the end "
            "of a sterile siege? A scorched valley of ash and broken bones, while Númenor's bronze "
            "galleys still command every sea-lane of Middle-earth. Steel wins trenches and ruins "
            "granaries; feigned submission turns a proud conqueror's own flagship into your chariot "
            "westward. Still, your ancient Aulëan pride recoils at kneeling before mortal clay."
        ),
        "options": [
            {
                "text": "Choose the sharper instrument of guile: lay down the title of King of Men today to rule Númenor from behind its throne tomorrow.",
                "reactions": [
                    {
                        "text": "Pride is an ornament for lesser kings; design is all that endures. Stepping back inside the obsidian stairwell, you turn straight toward your hidden adamant vault — determined that if you surrender your body to Westernesse, your Ring shall never share your peril.",
                        "next": "enc_241",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.45, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("pPharazon_Guile", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Accepting one brief afternoon of theatre and humiliation as a trifling down-payment on an island empire clarifies every detail of departure: before descending the basalt causeway of Barad-dûr, you must bind Mordor's regents under unbreakable standing orders.",
                        "next": "enc_242",
                        "des": ("Order_Chaos", 0.45, "pKhamul_Anchor", 0.40, 0.10, ("Autonomy_Fealty", 0.15, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "You test the cadence of humble speech beneath your breath and taste iron ashes on your tongue — yet the cold spark of Annatar's old delight returns as you picture Armenelos's lords applauding their own undoing.",
                        "next": "enc_241",
                        "des": ("FairForm_Terror", 0.45, "pPharazon_Dom", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Order one brief, savage night-sally of trolls and black-fletched archers so Ar-Pharazôn remembers the bite behind your surrender.",
                "reactions": [
                    {
                        "text": "For two violent hours before moonset, armoured mountain-trolls smash into an outlying Númenórean horse-corral before melting back into volcanic smoke. The Golden King loses three hundred elite spearmen — just enough blood to make him prize a bloodless surrender doubly high.",
                        "next": "enc_242",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.16),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pPharazon_Dom", 0.10),
                            ("Guile_Candor", -0.06),
                            ("pKhamul_Autonomy", 0.08),
                        ],
                    },
                    {
                        "text": "The Witch-king rides back through the iron gate with charred Númenórean bronze banners dragged through the ash behind his fell steed, his ancient bloodlust briefly slaked and his respect for your cold timing restored before you hand him Mordor's keys.",
                        "next": "enc_242",
                        "des": ("pKhamul_Anchor", 0.45, "Autonomy_Fealty", 0.35, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Watching Númenórean bronze shield-walls lock seamlessly even amid howling volcanic darkness confirms your grim verdict beyond appeal: no brute assault will shatter Elros's heirs on open ground, and your Ring's deepest vault must be sealed before dawn breaks.",
                        "next": "enc_241",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Audit Mordor's tribute ledgers and secret granaries under Khamûl's seal so your eastern realm runs like clockwork while you cross the Sea.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "Craft_Sorcery", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.15, "pKhamul_Anchor", "Greater Than or Equal To", -0.05),
                "reactions": [
                    {
                        "text": "Hours of quiet ink and brass-stamped seals turn your looming departure into an administrative triumph. Even without your voice in the tower, grain tithes, iron quotas, and watch-relays will tick forward undisturbed under Khamûl's careful hand.",
                        "next": "enc_242",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.16, ("Morgoth_Echo", -0.15, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("pKhamul_Autonomy", 0.08),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Locking the heavy brass-bound cipher-book inside the subterranean vault where Barad-dûr's oldest foundations drink Orodruin's steady volcanic heat reminds you softly that one far heavier, brighter jewel upon your hand still awaits its secret resting-place before morning.",
                        "next": "enc_241",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Even your sternest iron-masked stewards marvel quietly that you can audit grain-ledgers and forge-quotas with steady ink while the mightiest golden armada of the Second Age gleams upon the western plain — proof that sovereign order never yields to panic.",
                        "next": "enc_242",
                        "des": ("FairForm_Terror", 0.40, "pAule_Craft", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pAule_Craft", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Pause in stark solitude to measure how far your Aulëan dream of clean order has bent toward theatrical deception — yet step forward anyway.",
                "reactions": [
                    {
                        "text": "For a quiet breath you remember the Timeless Halls, when craft meant shaping pure stone rather than harvesting mortal vanity. Then the cold wind off Gorgoroth strikes your cheek: disordered Men refuse clean law unless led through their own desires. You descend toward the vault.",
                        "next": "enc_241",
                        "des": ("Domination_Mercy", -0.40, "Order_Chaos", 0.45, 0.14, ("Morgoth_Echo", -0.20, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "That brief, piercing flash of self-knowledge sharpens rather than softens your ancient resolve: you are no blind Melkorian vandal, and you will ensure Mordor's stewards guard every stone you built while you sail west to bend Westernesse toward reason.",
                        "next": "enc_242",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Yet honesty also whispers a darker truth as you touch the warm gold upon your hand: once a spirit pours itself into a Ring of dominion, every road back to simple craft is sealed behind fire.",
                        "next": "enc_241",
                        "des": ("Ring_Anchor", 0.50, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
        ],
    },

    {
        "id": "enc_240",
        "title": "Casting the Mask of Annatar Anew",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Inside the high obsidian mirror-sanctum where no orc or mortal servant may set foot, you "
            "unclasp the black iron gorget and jagged war-helm of the Dark Lord. For centuries terror "
            "has been your swiftest tongue among lesser Men, crusting your brow in ash, ember, and "
            "smoke; yet Ar-Pharazôn will not flatter himself by dragging a snarling fiend to "
            "Armenelos — he hungers for a captive god-king whose brilliance magnifies his own triumph. "
            "Drawing deep upon your native Maia artistry, you reshape flesh and presence into tall, "
            "luminous majesty: cool silver-white raiment, calm golden eyes, a voice like struck bronze "
            "and honeyed wine, stately enough to enchant a conqueror and unseat his ancient gods."
        ),
        "options": [
            {
                "text": "Temper the fair guise to regal humility — noble as a great sovereign bowing only to destiny, never cringing or crude.",
                "reactions": [
                    {
                        "text": "In the obsidian glass stands a figure out of elder legend: tall, unbowed in spirit yet serene in submission, carrying no trace of orcish grime or servile panic. Ar-Pharazôn will feel magnified simply by standing beside you. Now only the One Ring remains to be settled.",
                        "next": "enc_241",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.16),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "When you step out onto the bridge in luminous white samite, even Khamûl recoils half a pace before bowing low — startled by how completely the Lord of Dread can vanish inside a prince of light.",
                        "next": "enc_242",
                        "des": ("pKhamul_Anchor", 0.40, "FairForm_Terror", 0.45, 0.10, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Testing your calm smile against the reflection, you note one sharp flaw: the fiery pulse of the One Ring still glares beneath your fair skin like magma under snow, forcing you toward the deep vault before dawn.",
                        "next": "enc_241",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave a faint thread of terrible ancient radiance behind your golden eyes so Ar-Pharazôn feels awe even while calling you his hostage.",
                "reactions": [
                    {
                        "text": "Beneath serene brows you keep a hairline shimmer of the First Age — the terrifying weight of a spirit older than the Sun. Men will gaze upon your fair face and feel their knees weaken without knowing why, mistaking fascination for triumph.",
                        "next": "enc_241",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", 0.35, 0.16),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("Guile_Candor", -0.06),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "The Witch-king recognizes that lethal ancient glint beneath your silver veil the instant you step from the sanctum, easing his dark dread that you intend genuine submission as you summon him onto the bridge for your final regency decrees.",
                        "next": "enc_242",
                        "des": ("pKhamul_Anchor", 0.45, "Morgoth_Echo", 0.35, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pKhamul_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", 0.06),
                            ("Domination_Mercy", 0.08),
                            ("pAmandil_Guile", -0.06),
                        ],
                    },
                    {
                        "text": "A sober, sharp-eyed watcher like Amandil may catch the coiled predator gleaming behind that golden glance — yet Ar-Pharazôn's swelling royal vanity will only burn hungrier to tame and display a creature so unmistakably above ordinary mortal stature.",
                        "next": "enc_241",
                        "des": ("pPharazon_Dom", 0.45, "pAmandil_Guile", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pPharazon_Dom", 0.10),
                            ("pAmandil_Guile", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Rehearse the exact cadences of high Adûnaic court-flattery, honing every syllable to probe Ar-Pharazôn's hidden dread of aging.",
                "reactions": [
                    {
                        "text": "You speak aloud across the echoing obsidian hall in rich, unhurried Adûnaic, polishing graceful phrases of royal homage that subtly contrast brief mortal kingdoms with timeless mastery. Every measured vowel lands across the cold stone like fine silk wrapped smoothly around a scalpel.",
                        "next": "enc_242",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Guile", 0.40, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Measuring how much persuasion flows from voice alone reassures you that your greatest weapon needs neither blade nor army — though your hand still brushes the One Ring thoughtfully as you head toward the inner vault.",
                        "next": "enc_241",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.35, 0.10, ("Guile_Candor", 0.35, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.06),
                            ("Morgoth_Echo", -0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Even your own dry irony sharpens at how gladly mortals trade ancient wisdom for soothing music; calling Khamûl to the bridge, you ensure Mordor holds steady while you go west to sing to a dying king.",
                        "next": "enc_242",
                        "des": ("Autonomy_Fealty", 0.40, "pKhamul_Autonomy", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Autonomy", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Call back the true, unmarred grace you wore in Aulë's workshops and Eregion's halls, letting real memory animate the mask.",
                "vis": make_metric_gate("FairForm_Terror", 0.30, "Craft_Sorcery", 0.25, 0.80, "Morgoth_Echo", "Less Than or Equal To", 0.30),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Guile_Candor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "For the first time in a millennium you do not merely paint beauty over ash — you remember Mairon the Admirable as he stood beside Aulë's bright forge. The transformation is so startlingly genuine that even wise eyes in Númenor's camp will struggle to pierce it.",
                        "next": "enc_241",
                        "des": ("FairForm_Terror", 0.50, "Craft_Sorcery", 0.45, 0.16, ("Morgoth_Echo", -0.20, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pAule_Craft", 0.10),
                            ("pAmandil_Guile", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Yet stepping out of the sanctum with Aulë's bright proportion upon your brow stirs a strange ache when you look down upon the bowed, eyeless Nazgûl — reminding you how irreversibly your craft has drifted into shadow.",
                        "next": "enc_242",
                        "des": ("pAule_Mercy", -0.45, "Domination_Mercy", -0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Because the radiance is drawn from true memory rather than hollow sorcery, it costs far less essence to sustain — freeing your mind to lock away the One Ring cleanly before walking down to the hill.",
                        "next": "enc_241",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 4 (2 lanes): enc_241, enc_242 -> enc_243, enc_244
    # ------------------------------------------------------------------
    {
        "id": "enc_241",
        "title": "The Vault of the One Ring",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far beneath the dark spires, where Barad-dûr's deepest roots drink the dry heat of "
            "Orodruin, you stand alone before an adamant reliquary carved from a single volcanic "
            "monolith. Upon your right hand the One Ring burns quiet and heavy — holding the greater "
            "share of your native power, the binding cords of the Nine, and the iron will that built "
            "this realm. If you carry it openly into Ar-Pharazôn's pavilion, greedy hands may strip "
            "it from your finger as royal plunder; yet if you lock it inside this subterranean vault, "
            "you must cross the Great Sea with a thousand leagues of salt water stretching between "
            "your spirit and its gold anchor. Every breath beside the open casket weighs survival "
            "against supreme potency."
        ),
        "options": [
            {
                "text": "Seal the One Ring inside Barad-dûr's warded adamant vault beneath the Witch-king's silent watch, crossing the Sea unbound.",
                "reactions": [
                    {
                        "text": "You slide the warm gold from your finger and lay it upon black velvet inside the seamless adamant box. A cold shiver passes through your fëa as the stone lid grinds shut — yet even across an ocean, you remain in rapport with your own essence, and no mortal hand can ever steal it.",
                        "next": "enc_243",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.16),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("pKhamul_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Leaving the Ring behind strips away every trace of scorching sorcery from your fair hands. When you step up the stair toward the Númenórean pavilion, even Elven-sharp eyes will see only an unarmed, luminous prince.",
                        "next": "enc_244",
                        "des": ("FairForm_Terror", 0.50, "pAmandil_Guile", -0.35, 0.10, ("Ring_Anchor", 0.0, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", -0.10),
                            ("pAmandil_Guile", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Even with the adamant locks sealed by seven Aulëan wards, you feel a sudden, stark awareness of how vulnerable the Ring would be if Mordor fell — sharpening your resolve to turn Ar-Pharazôn's gaze west from your very first sentence.",
                        "next": "enc_243",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Ring_Anchor", -0.06),
                            ("Order_Chaos", 0.08),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Veil the One Ring beneath a dull illusion of tarnished silver and bear its hidden heat directly into Ar-Pharazôn's tent.",
                "reactions": [
                    {
                        "text": "You fold a cool silver glamour over the plain gold until it looks like a harmless heirloom signet, keeping the full thunder of your poured power right against your pulse. In Ar-Pharazôn's pavilion, every silken word you speak will strike with unseen dominion behind it.",
                        "next": "enc_244",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.45, 0.16),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Dom", -0.08),
                            ("pElendil_Anchor", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Walking out toward the dawn road with the Master-ring hidden on your bare hand brings an exhilarating razor's-edge thrill: if Ar-Pharazôn's guards search you roughly, your gamble dies in bronze chains — yet if they bow to your poise, Armenelos is already beaten.",
                        "next": "enc_243",
                        "des": ("Autonomy_Fealty", 0.45, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", -0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Deep beneath your silver illusion, the Ring hums faint and hot against your palm as you ascend toward the sunlight — a secret coal waiting to set western marble ablaze, even should Amandil's sharp eyes catch its strange shimmer.",
                        "next": "enc_244",
                        "des": ("pAmandil_Guile", 0.40, "Craft_Sorcery", -0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pAmandil_Guile", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Bind a subtle harmonic thread between the vaulted Ring and a hollow silver band on your finger so faint echoes of domination cross the Sea.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "Ring_Anchor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Guile_Candor", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "With delicate Aulëan metallurgy you temper a slender silver circlet attuned to the Ring resting safe inside the adamant vault. Should catastrophe ever drown Númenor, your true anchor lies untouched in Mordor — yet its cool cadence still hums softly beneath your tongue.",
                        "next": "enc_243",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.45, 0.16, ("Order_Chaos", 0.30, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Testing the silver band at the top of the tower stair, you feel the faint, clean vibration of Barad-dûr's bedrock and the Nine answering like distant harp-strings — an engineering marvel worthy of Eregion at its height.",
                        "next": "enc_244",
                        "des": ("Order_Chaos", 0.45, "pKhamul_Anchor", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "That delicate metallic resonance demands cold, unblinking discipline: even a single sudden surge of wrath would snap the hair-thin harmonic thread across a thousand western leagues, binding you to step inside Ar-Pharazôn's golden pavilion with immaculate, silky self-mastery.",
                        "next": "enc_244",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Craft_Sorcery", 0.08),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the Ring motionless in your open palm for a silent minute, testing whether your native Maia will still commands cleanly without gold's crutch.",
                "reactions": [
                    {
                        "text": "Setting the Ring upon the plinth, you draw a breath of pure, unbound spirit and quench three vaulted braziers by bare thought alone. You are not merely a ring-maker — you are Mairon of the First Music. Locking the box securely, you stride out to meet a mortal king.",
                        "next": "enc_243",
                        "des": ("Autonomy_Fealty", 0.50, "Ring_Anchor", -0.45, 0.16, ("Order_Chaos", 0.20, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", -0.12),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pAule_Craft", 0.06),
                        ],
                    },
                    {
                        "text": "The test succeeds, yet leaves a cold ache in your palm where the band's fierce warmth vanished — proof of how deeply you have mortgaged your substance to Mordor's foundations, and why you dare not lose control of Armenelos's court.",
                        "next": "enc_244",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.35, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Sealing the heavy adamant lid with quiet detachment, you feel strangely lighter in limb and breath than you have across a thousand smoking years — stepping out toward the Hill of Banners ready to unseat Ar-Pharazôn by sheer intellect and luminous poise alone.",
                        "next": "enc_243",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Ring_Anchor", -0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    {
        "id": "enc_242",
        "title": "The Charge of the Regent-Wraiths",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Upon the black basalt bridge spanning Barad-dûr's inner chasm, the Witch-king and Khamûl "
            "kneel motionless before you while the other seven stand ranked like iron pillars in the "
            "shadowed arch. Beyond the battlements, Mount Doom vents a quiet copper plume against the "
            "first pale streak of dawn, and far off across the plain Ar-Pharazôn's silver trumpets "
            "sound the morning watch. You are about to descend unarmed into the grasp of the "
            "mightiest mortal host Arda has ever forged; if your design stalls, Mordor must endure "
            "years without its sovereign's visible throne. Standing above your bowed stewards in clean "
            "silver samite, you lay down the iron laws of your absence."
        ),
        "options": [
            {
                "text": "Decree strict stillness: no border raids, no show of wrath, silent reinforcement of Mordor's mountain-passes until your word crosses the Sea.",
                "reactions": [
                    {
                        "text": "Your command cuts clear as chiseled granite: let the West believe Mordor sleeps broken and cowed while your hidden fortresses quietly thicken their walls behind the Ephel Dúath. Both captains bow low, sealing their obedience as the great iron doors begin to part.",
                        "next": "enc_243",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.16),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.06),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Knowing that Mordor's mountain-passes will lie dead silent behind your back frees your mind wholly for the coming audience with Ar-Pharazôn: not a single stray orc-arrow or border skirmish will spoil the serene, glittering theatre of your unarmed submission.",
                        "next": "enc_244",
                        "des": ("FairForm_Terror", 0.45, "pPharazon_Guile", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "The Witch-king chafes silently beneath the order to sheathe his blade, yet the cold gravity of your white-robed bearing leaves no room for argument; he turns back into the black tower like a chained wolf.",
                        "next": "enc_243",
                        "des": ("pKhamul_Autonomy", -0.40, "Domination_Mercy", 0.35, 0.04, ("Order_Chaos", 0.25, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pKhamul_Autonomy", -0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bind the Witch-king and Khamûl to watch one another closely so neither regent grows too bold while you dwell in Armenelos.",
                "reactions": [
                    {
                        "text": "You split Mordor's keys cleanly between them — the Black Gate and military levies to the Witch-king, the eastern tribute-ledgers and Haradric envoys to Khamûl — ensuring each must balance the other's pride until your return. Classic imperial architecture.",
                        "next": "enc_244",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.40, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pKhamul_Autonomy", -0.10),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "A razor-thin stillness passes between your two chief servants as they grasp the divided mandate. Neither dares resent you aloud, and both know any deviation will be reported the instant your will returns across the water.",
                        "next": "enc_243",
                        "des": ("Autonomy_Fealty", 0.45, "pKhamul_Anchor", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("pKhamul_Autonomy", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Yet even as you walk down the bridge, you reflect grimly that a realm held together solely by mutual suspicion is brittle — a flaw you will one day have to mend when Westernesse is gone.",
                        "next": "enc_244",
                        "des": ("Order_Chaos", -0.35, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", -0.08),
                            ("Guile_Candor", 0.08),
                            ("pKhamul_Autonomy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Deposit sealed contingency decrees instructing the Nine to rally Harad and Rhûn immediately should a cataclysm shatter the western seas.",
                "reactions": [
                    {
                        "text": "Pressed in black wax with your ancient geometric cipher, the scroll foresees even the drowning of Elenna and the sudden ruin of your fair form. Should your spirit return stripped and disembodied across the waves, Barad-dûr will already be armed and waiting.",
                        "next": "enc_243",
                        "des": ("Order_Chaos", 0.50, "Ring_Anchor", 0.40, 0.16, ("Guile_Candor", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Khamûl locks the black wax-sealed cylinder deep inside his iron breastplate with hushed, chilling awe at your long foresight: only an immortal architect draws the blueprint for rebuilding his own empire before stepping voluntarily onto a conqueror's deck.",
                        "next": "enc_244",
                        "des": ("Craft_Sorcery", 0.40, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Planning with such cold clarity for the possible sundering of your luminous fair raiment sends a brief chill beneath your silver cloak, yet hardens your nerve like quenched steel as dawn's brazen horns summon you down to the golden pavilion.",
                        "next": "enc_243",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Grant Khamûl cautious latitude to court southern and eastern border-kings with fair trade and order rather than whips during your absence.",
                "reactions": [
                    {
                        "text": "Khamûl lifts his hooded brow in faint surprise before bowing deeply. If Mordor governs Rhûn and Harad by clean roads and steady weights while you dismantle Númenor, the eastern kings will greet your eventual return as sovereigns, not terrified runaways.",
                        "next": "enc_244",
                        "des": ("Domination_Mercy", -0.45, "Order_Chaos", 0.45, 0.16, ("FairForm_Terror", 0.20, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pKhamul_Autonomy", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                    {
                        "text": "Sharing true trust with your eastern lieutenant risks nurturing a spark of independent will inside Khamûl's faded spirit — yet you judge an orderly empire worth the subtle wager as you step toward the outer gate.",
                        "next": "enc_243",
                        "des": ("pKhamul_Autonomy", 0.45, "FairForm_Terror", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pKhamul_Autonomy", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("pAule_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Even the grim Witch-king grudgingly admits beneath his black hood that steady trade and fair gold coin hold fickle southern desert lords far steadier than iron whips once the Dark Lord's direct gaze turns westward across the Great Sea.",
                        "next": "enc_244",
                        "des": ("Guile_Candor", 0.40, "pKhamul_Anchor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Autonomy", 0.06),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 5 (2 lanes): enc_243, enc_244 -> enc_245
    # ------------------------------------------------------------------
    {
        "id": "enc_243",
        "title": "The Unarmed Descent From Barad-dûr",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "As pale rose dawn breaks over the Ash Mountains, the massive iron gates of Barad-dûr "
            "part slowly without horn or war-cry, and you walk forth alone upon the basalt causeway. "
            "You bear no helm, no sword, no iron cloak — only tall, silver-white samite fluttering "
            "quietly in the dry wind and open hands held calm at your sides. Across the silent plain "
            "twenty thousand Númenórean spearmen stand ranked in glittering bronze and steel along "
            "the ascent to the Hill of Banners. As you pass between their motionless files, mockery "
            "dies in their throats. Hardened veterans who jeered at fleeing Orcs grip their spear-shafts "
            "tighter, unsettled by the grave, immortal splendour of a captive walking like an envoy "
            "of the Elder Days."
        ),
        "options": [
            {
                "text": "Hold your gaze serene and your palms visibly open, letting unruffled majesty turn Ar-Pharazôn's soldiers from mockers into hushed witnesses.",
                "reactions": [
                    {
                        "text": "Not once do you flinch from the wall of gleaming spearpoints. Younger captains lower their eyes involuntarily as you glide past, and by the time you reach the golden tent, whispered rumours already name you fairer and statelier than any prince of Westernesse.",
                        "next": "enc_245",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.16),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your serene poise strips Ar-Pharazôn's triumph of cheap humiliation and elevates it into high imperial drama — ensuring he cannot bear to leave so dazzling a figure behind in Mordor when his fleet weighs anchor.",
                        "next": "enc_245",
                        "des": ("pPharazon_Dom", 0.45, "Order_Chaos", 0.40, 0.10, ("FairForm_Terror", 0.30, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Even inside the royal pavilion your silken fealty echoes the same calm grace: kneeling cleanly without tremor, you swear homage to the Golden King and hear him decree at once that you shall sail west aboard his flagship.",
                        "next": "enc_245",
                        "des": ("Autonomy_Fealty", -0.35, "pPharazon_Guile", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("FairForm_Terror", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pause halfway up the hill to salute the sea-banners of Númenor's vanguard in crisp, courtly Adûnaic.",
                "reactions": [
                    {
                        "text": "Your flawless accent rings clear across the silent hillside, praising the iron discipline of Westernesse's spears as a work worthy of the ancient world. Flattered officers straighten with sudden pride — already half-charmed before their King has spoken a syllable.",
                        "next": "enc_245",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Guile", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Inside the golden canopy, Ar-Pharazôn smiles hugely when his captains report your eloquent praise of his host, accepting your kneeling oath with swollen pride and commanding silver fetters brought forth for the voyage to Armenelos.",
                        "next": "enc_245",
                        "des": ("pPharazon_Dom", 0.45, "FairForm_Terror", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Only a tight knot of sober, grey-cloaked captains from Andúnië remain stony-faced at your courtly praise, exchanging cold, uneasy glances as they recognize smooth flattery honed finer and deadlier than any bronze spearhead raised upon this hill.",
                        "next": "enc_245",
                        "des": ("pAmandil_Guile", 0.45, "p2Amandil_Pharazon_Manwe", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pAmandil_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Meet Amandil's cold, watchful gaze beside the royal guard and offer the Lord of Andúnië a faint, courteous incline of your head.",
                "reactions": [
                    {
                        "text": "Amandil's hand tightens imperceptibly upon his sword-pommel as your calm golden eyes acknowledge him — a silent duel across five paces of sunlit dust. He sees straight through your silver raiment, yet knows his King's vanity is already deaf to his warning.",
                        "next": "enc_245",
                        "des": ("pAmandil_Guile", 0.50, "Guile_Candor", 0.45, 0.16, ("FairForm_Terror", 0.20, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pAmandil_Guile", 0.14),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Seeing you salute his cautious counsellor amuses Ar-Pharazôn when you kneel before the ivory throne; convinced Amandil's fears are merely timid superstition, the Golden King eagerly claims you as his prized hostage for the western crossing.",
                        "next": "enc_245",
                        "des": ("p2Amandil_Pharazon_Manwe", 0.45, "pPharazon_Guile", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "You carry the crisp, enduring image of Amandil's unshaken grey eyes all the way down the dusty road toward Umbar's busy quays: before Númenor can be remade cleanly in your image, the proud house of Andúnië must be isolated and swept aside.",
                        "next": "enc_245",
                        "des": ("Domination_Mercy", 0.40, "pElendil_Terror", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.08),
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Let a hairline flash of terrible immortal presence ripple beneath your fair cloak for one heartbeat so every spearman knows you yield by choice.",
                "vis": make_metric_gate("Domination_Mercy", 0.25, "Autonomy_Fealty", 0.25, 0.80, "FairForm_Terror", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "Ring_Anchor", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "For a fraction of a breath the morning light bends around your shoulders like heat over molten bronze; warhorses snort and step sideways while tall spearmen swallow hard. Then the veil settles soft again — leaving a shiver of fascinated dread running all the way to the golden pavilion.",
                        "next": "enc_245",
                        "des": ("Autonomy_Fealty", 0.50, "Domination_Mercy", 0.45, 0.16, ("FairForm_Terror", 0.05, -0.30)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pPharazon_Dom", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "When Ar-Pharazôn senses that leashed immensity kneeling voluntarily before his boots, fierce pride overwhelms every shred of prudence: he swears no mere jailer in Middle-earth could hold you, and orders you aboard his own royal ship.",
                        "next": "enc_245",
                        "des": ("pPharazon_Dom", 0.50, "Guile_Candor", 0.35, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pPharazon_Dom", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The brief tremor wakes a distant echo inside the hidden One Ring far behind you — a silent reminder that even stripped of sword and crown, you walk onto Númenor's deck as predator, not prey.",
                        "next": "enc_245",
                        "des": ("Ring_Anchor", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    {
        "id": "enc_244",
        "title": "The Pavilion of the Golden King",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Inside the soaring canopy of gold-woven cloth atop the Hill of Banners, Ar-Pharazôn sits "
            "upon a portable throne of carved ivory and hammered brass, crowned with steel and "
            "sea-pearls. Triumph blazes in his wide grey eyes — yet beneath the pride your ancient "
            "sight reads the frantic hunger of a mortal already counting the silver threads in his "
            "beard. Great lords of the King's Men press close to gloat, while beside the rear "
            "tent-poles Amandil watches in stern, immovable silence. Stepping across the woven "
            "carpet in luminous white samite, you bend one knee upon the dais and lift your fair "
            "brow to the Golden King. Your very first cadence decides whether he leaves you broken "
            "on this shore or bears you home to Armenelos."
        ),
        "options": [
            {
                "text": "Swear fealty in silken, stately Adûnaic — acclaiming Ar-Pharazôn the sole King of Men while hinting that ancient lore now waits on his word.",
                "reactions": [
                    {
                        "text": "Your voice fills the golden tent like resonant bronze, praising Ar-Pharazôn's unmatched mastery while quietly noting that wisdom older than the First Age cannot be left rotting in eastern ash. The King leans forward, dazzled, and commands you kept at his own side for the voyage home.",
                        "next": "enc_245",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pPharazon_Guile", 0.14),
                            ("pPharazon_Dom", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Behind the ivory throne Amandil's jaw sets hard at the hidden venom beneath your honeyed homage, yet his brief muttered warning only irritates Ar-Pharazôn into waving him silent and proclaiming your submission the brightest crowning glory of his golden reign.",
                        "next": "enc_245",
                        "des": ("p2Amandil_Pharazon_Manwe", 0.45, "pPharazon_Guile", 0.40, 0.10, ("Guile_Candor", 0.35, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("pAmandil_Guile", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Rising gracefully at the King's nod, you measure every gilded lord cheering around the carpet: proud, splendid, ignorant of the deep fires of the world — sheep dressed in golden fleece begging for a shepherd.",
                        "next": "enc_245",
                        "des": ("Domination_Mercy", 0.40, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Offer yourself openly as a voluntary hostage to guarantee Mordor's peace, daring Ar-Pharazôn's pride to display such a prize in Armenelos.",
                "reactions": [
                    {
                        "text": "'Leave me in the East, great King, and whisperers will doubt your conquest,' you say softly. 'Carry me west to your white city, and all Middle-earth will kneel without another arrow loosed.' Ar-Pharazôn laughs aloud in fierce triumph and seals the decree on the spot.",
                        "next": "enc_245",
                        "des": ("pPharazon_Dom", 0.50, "Guile_Candor", 0.45, 0.16),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Dom", 0.14),
                            ("Autonomy_Fealty", -0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your bold offer disarms even suspicious admirals, who mistake your willingness to enter their chains for shrewd fear of death — unaware that a deathless Maia steps into Armenelos as a spark steps into dry cedar.",
                        "next": "enc_245",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Kneeling voluntarily upon the woven gold carpet while your spirit burns with cool, sovereign amusement feels strangely intoxicating: across three thousand years of war, never once have you conquered an island empire by offering your own wrists to its king.",
                        "next": "enc_245",
                        "des": ("Autonomy_Fealty", 0.40, "p2Pharazon_Manwe_Sauron", 0.40, 0.04, ("Domination_Mercy", 0.05, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("pPharazon_Dom", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Slip a delicate needle of heresy into your homage: ask gently why so godlike a monarch should ever yield his glory to the fading of mortal years.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "p2Pharazon_Manwe_Sauron", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.10, "pPharazon_Dom", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "A sudden, electric hush drops across the dais. Ar-Pharazôn's fingers freeze upon the ivory armrests, his grey eyes widening with an unguarded hunger no royal crown can hide. In a single quiet breath you have touched the secret ulcer eating Westernesse alive.",
                        "next": "enc_245",
                        "des": ("p2Pharazon_Manwe_Sauron", 0.50, "Guile_Candor", 0.45, 0.16, ("Morgoth_Echo", 0.20, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Pharazon_Manwe_Sauron", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Amandil takes half a step forward, his face grey with sudden horror, crying out that this prisoner speaks the ancient lie of the Dark — only for Ar-Pharazôn to snap at his old friend and order you escorted straight to the royal ship.",
                        "next": "enc_245",
                        "des": ("pAmandil_Guile", 0.45, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pAmandil_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn masks his sudden startlement behind a booming, gilded laugh, yet his low voice as he commands your royal sea-berth trembles with unmistakable, eager curiosity: already the Golden King craves private counsel before his flagship's sails even catch the western wind.",
                        "next": "enc_245",
                        "des": ("pPharazon_Dom", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pPharazon_Dom", 0.10),
                            ("pPharazon_Guile", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Speak with startling, disarming candor about the waste of war, framing your surrender as an alliance of two great architects of order.",
                "reactions": [
                    {
                        "text": "Stripping away ornate court-cant, you speak plainly of roads, harbours, metallurgy, and the folly of burning cities merely to prove who holds the longer spear. Ar-Pharazôn blinks, caught off guard by your calm lucidity, and sees not a treacherous barbarian but a master builder worthy of Armenelos.",
                        "next": "enc_245",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.16),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", -0.10),
                            ("FairForm_Terror", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even vigilant Amandil narrows his stern eyes in a flash of genuine uncertainty: your unadorned words carry the cool, austere ring of Aulë's ancient workshops rather than Angband's spite, muddying the clear indictment he hoped to lay before the King.",
                        "next": "enc_245",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pAmandil_Guile", -0.08),
                            ("Guile_Candor", -0.08),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Speaking measured partial truth proves deadlier than any crude falsehood: as Ar-Pharazôn rises to lift you from your knee with warm royal favour, you half-marvel at how smoothly sincere architectural craft can serve a ruthless, bloodless conquest.",
                        "next": "enc_245",
                        "des": ("pAule_Craft", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", -0.06),
                            ("pAule_Craft", 0.08),
                            ("pPharazon_Dom", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 6 (Act XVI Finale): enc_245 -> enc_246 (spool_17_akallabeth)
    # ------------------------------------------------------------------
    {
        "id": "enc_245",
        "title": "Chains of Gold Across the Sundering Sea",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the roaring springtime of 3262, Ar-Pharazôn's triumph turns the mighty Haven of Umbar "
            "into a canyon of tossing garlands, bronze trumpets, and billowing purple silk. Refusing "
            "to leave so formidable a vassal unguarded in Middle-earth, the Golden King decrees that "
            "you shall sail west with him as hostage and living monument to Númenor's supremacy. Upon "
            "the high cedar quarterdeck of his gilded flagship, tall guards step forward holding "
            "light silvered chains — ceremonial tokens of royal mastery. Behind the carved stern, the "
            "brown coast of Middle-earth melts into amber haze; ahead stretches the vast Sundering "
            "Sea, and beyond the horizon wait the white marble terraces of Armenelos, dry as summer "
            "tinder for a single golden spark."
        ),
        "options": [
            {
                "text": "Offer your wrists serenely for the silvered chains, smiling gently as the flagship casts off and the wind fills the purple sails.",
                "reactions": [
                    {
                        "text": "The chased silver links click softly around your wrists without bruising a hair of your fair disguise. Cheers thunder from ten thousand decks as the oars dip together; only you feel the cold triumph singing beneath your ribs — every wave westward brings Armenelos closer to your hand.",
                        "next": "enc_246",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.16),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pPharazon_Guile", 0.12),
                            ("Autonomy_Fealty", -0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Standing tall in light silver links while the salt spray mists your white robes, you look less like a broken prisoner than a visiting prince of the West — already turning curious ship-captains into eager listeners before Umbar's cliffs vanish.",
                        "next": "enc_246",
                        "des": ("Order_Chaos", 0.45, "pPharazon_Dom", 0.40, 0.10, ("FairForm_Terror", 0.30, -0.25)),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Even the heavy iron clang of the anchor-chain sounds like a forge-bell to your ears: you arrived at Umbar's shore as an enemy outside the gates, and depart as an honoured guest bound straight for the King's own palace.",
                        "next": "enc_246",
                        "des": ("Craft_Sorcery", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", -0.06),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stand beside Ar-Pharazôn at the gilded prow as Umbar recedes, murmuring quiet questions about the Ban of the Valar and distant Tol Eressëa.",
                "reactions": [
                    {
                        "text": "With salt spray stinging both your faces, you gaze west toward the sunset and ask in hushed, innocent wonder why the Valar hoard deathlessness behind an empty sea while the greatest king of Men grows grey. Ar-Pharazôn's hand clenches the rail until his knuckles whiten.",
                        "next": "enc_246",
                        "des": ("p2Pharazon_Manwe_Sauron", 0.50, "Guile_Candor", 0.45, 0.16),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Pharazon_Manwe_Sauron", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Before the first week at sea ends, Ar-Pharazôn has already ordered your ceremonial chains struck off in private so you may walk the quarterdeck beside his navigators, drinking wine and naming the forgotten stars of the First Age.",
                        "next": "enc_246",
                        "des": ("FairForm_Terror", 0.45, "pPharazon_Dom", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pPharazon_Guile", 0.12),
                            ("pPharazon_Dom", 0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Watching the dark western swell roll smoothly beneath the flagship's golden sea-ram, you feel Melkor's old fiery scorn of Manwë stir faintly beside your own cold architectural ambition — two immortal grudges converging quietly upon one proud, shining island.",
                        "next": "enc_246",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.04, ("p2Pharazon_Manwe_Sauron", 0.25, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Look back one last time toward the eastern haze of Mordor, anchoring your hidden link to Barad-dûr and the Nine before the horizon closes.",
                "reactions": [
                    {
                        "text": "Across widening leagues of indigo water you send one silent pulse eastward toward Orodruin's deep fires. Faint yet unbreakable, the answer hums back through bone and gold — Barad-dûr stands fast, the Nine keep their vigil, and your throne awaits your return.",
                        "next": "enc_246",
                        "des": ("Ring_Anchor", 0.50, "Order_Chaos", 0.40, 0.16),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "As Middle-earth's brown coastline slips finally beneath the curving rim of the eastern ocean, you feel neither exile nor mortal dread — only the cool, unhurried precision of a master smith stepping onto a richer, brighter golden anvil.",
                        "next": "enc_246",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Turning smoothly back toward the warm golden lantern-glow of Ar-Pharazôn's royal cabin, you fold Mordor's eastern shadow cleanly away inside your breast and let Annatar's calm, luminous smile wake anew as the tall star of Elenna rises dead ahead.",
                        "next": "enc_246",
                        "des": ("Guile_Candor", 0.45, "pKhamul_Anchor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pKhamul_Anchor", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Speak softly with Amandil by the stern rail beneath the rising stars, measuring whether the Faithful lord can ever bend the King back to Manwë.",
                "vis": make_metric_gate("Guile_Candor", 0.25, "pAmandil_Guile", 0.25, 0.80, "FairForm_Terror", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "p2Amandil_Pharazon_Manwe", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Beside the foaming wake Amandil refuses to flinch from your soft voice. 'You bring ruin in silver sleeves,' he says evenly, gazing westward toward Meneltarma. You answer only with a courteous smile — already calculating how swiftly you will sever him from the King's council.",
                        "next": "enc_246",
                        "des": ("pAmandil_Guile", 0.50, "p2Amandil_Pharazon_Manwe", 0.45, 0.16, ("Guile_Candor", 0.35, -0.30)),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("pAmandil_Guile", 0.14),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pElendil_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Testing Amandil's quiet devotion to the Valar confirms a priceless strategic weakness across the western realm: the Faithful will never raise swords against their own lawful King in open rebellion, leaving Armenelos's high throne wide open to whoever masters Ar-Pharazôn's fear.",
                        "next": "enc_246",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.10),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("Morgoth_Echo", -0.06),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "For one unguarded moment beneath Varda's clear stars, Amandil's quiet grief for his doomed homeland stirs a faint, unwelcome memory of Eönwë's bright banner — before you shut the door on remorse and face the gleaming shore of Númenor.",
                        "next": "enc_246",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_17_akallabeth"],
                        "deactivate_spools": ["spool_16_umbar_armada"],
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAmandil_Guile", 0.08),
                            ("p2Manwe_Eonwe_Sauron", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_16_encounters(start_index: int = 230) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_16_umbar_armada",
        specs=SPOOL_16_SPECS,
        start_creation_index=start_index,
        act_num=16,
    )
