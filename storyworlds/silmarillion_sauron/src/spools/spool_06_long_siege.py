#!/usr/bin/env python3
"""Spool 06 · Act VI · The Long Siege & Hildórien's Awakening (enc_078 .. enc_092).
3-lane braided diamond DAG (depth 5-6, 15 scenes, 100% reachable from enc_078)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_06_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_078",
        "title": "Maedhros Hung Upon the Precipice of Thangorodrim",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Above the soot-choked ramparts of Angband, where the three ash-cones of Thangorodrim pierce "
            "the bitter northern air, Maedhros son of Fëanor hangs naked to the gale by a single band of "
            "black steel hammered around his right wrist. Morgoth took him through a broken parley after "
            "Dagor-nuin-Giliath and laughs from the deep halls below at the Noldor's helplessness; you "
            "climb the icy watch-stair without laughter and without pity. Far across the pale grass of "
            "Ard-galen, new banners gleam beside Lake Mithrim where Fingolfin's grim host has emerged "
            "from the grinding ice of the Helcaraxë beneath the young, searing Sun. Two rival Noldorin "
            "houses now glare across the water, split by burned ships and dark oaths. Standing beside the "
            "iron chains as ash crusts Maedhros's copper hair, you weigh how a single bound prince can "
            "fracture an entire besieging host."
        ),
        "options": [
            {
                "text": "Reinforce the steel shackle with cold binding-runes and hang Maedhros in full sight of Mithrim as bait to bleed Elven scouts.",
                "reactions": [
                    {
                        "text": "Your rune-carved collar locks Maedhros's weight against the cliff without allowing swift death, turning Fëanor's heir into a living wound hung before the Noldor. Morgoth approves the cruel geometry, yet beneath the peaks you already hear Fingon's lone scouts probing the ash-ridges in quiet fury.",
                        "next": "enc_079",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pFeanor_Craft", -0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Leaving the shackle raw and iron-chilled draws bitter volleys from Fëanorian outriders who dash themselves vainly against Thangorodrim's lower talus. Gothmog sneers at wasting sorcery on one captive, yet the skirmishes give you exact measurements of how swiftly Noldorin horsemen rally across Ard-galen's northern slope.",
                        "next": "enc_080",
                        "des": ("FairForm_Terror", -0.45, "pGothmog_Terror", -0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("pGothmog_Terror", -0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Watching Maedhros endure the freezing updraft without begging unsettles even your iron detachment. You double the cliff-watchers and trace the air-currents around the spire, suspecting that pride this unbroken will summon a bolder rescuer than any army marching openly across the plain.",
                        "next": "enc_079",
                        "des": ("Autonomy_Fealty", 0.40, "pFingolfin_Terror", 0.35, 0.04, ("Domination_Mercy", 0.05, -0.30)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pFeanor_Craft", 0.08),
                            ("pFingolfin_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Ascend the ledge in a fair, sorrowful guise to coax the truth of Alqualondë and Noldorin rivalries from Maedhros's parched lips.",
                "reactions": [
                    {
                        "text": "Softening your aura to a pale, Aulëan shimmer, you offer melted snow and quiet questions about his father's craft and the white ships left burning at Losgar. Maedhros spits blood past your cloak, yet his fevered denials confirm every bloody syllable of the Kinslaying at Alqualondë—a dagger aimed straight at Thingol's pride.",
                        "next": "enc_081",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("pThingol_Guile", -0.10),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("pFeanor_Craft", 0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Maedhros sees through your luminous mask the instant your fingers brush his iron chain, naming you Gorthaur with fierce clarity. Still, the bitterness in his voice whenever Fingolfin's crossing is mentioned gives your couriers every spark needed to kindle distrust inside Doriath's quiet court.",
                        "next": "enc_081",
                        "des": ("pMelian_Fair", -0.40, "Guile_Candor", 0.45, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pMelian_Fair", -0.08),
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Your brief courtesy lingers strangely in the freezing wind, and Maedhros studies your craft-scarred hands as though recognizing a fallen kin of Aulë's house. Descending the stair, you wonder how many days remain before Fingolfin's camp answers the provocation hung upon your peaks.",
                        "next": "enc_079",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", -0.40, 0.03),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pFeanor_Craft", 0.12),
                            ("pAule_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave Morgoth to his grim theater on the cliff and marshal orc-companies below to strike the Noldor before they entrench.",
                "reactions": [
                    {
                        "text": "Hostages never held a frontier that steel could breach. You descend into the roaring bronze-yards of Angband, drilling vanguard columns and flame-bearers to exploit the rift between Mithrim's northern and southern shores before Fingolfin can mend Fëanor's madness into a single iron wall.",
                        "next": "enc_080",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.40, 0.07),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Gothmog welcomes your brisk call to open slaughter, rallying his whip-bearing Balrogs beneath the Iron Gate while vents hiss with pent steam. Yet even as drums boom inside the caverns, your cold tactical eye notes how fiercely the new Sun blisters orc-flesh along the open plain.",
                        "next": "enc_080",
                        "des": ("Morgoth_Echo", 0.45, "pGothmog_Order", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "While your captains sharpen black pikes in the lower galleries, you quietly detach three raven-runners southward toward the wooded borders of Doriath—ensuring that even if arms waver on Ard-galen, poison will reach King Thingol's ears well ahead of Noldorin ambassadors.",
                        "next": "enc_081",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pThingol_Guile", -0.08),
                            ("Order_Chaos", 0.08),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Examine the unbroken alloy of Morgoth's wrist-band itself, studying how forged metal pins an immortal spirit in place.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.10, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Tracing the seam where Morgoth's steel bites Maedhros's bone, you marvel at a terrifying metallurgical principle: a single closed loop infused with dread can anchor an entire immortal fëa motionless. No Noldorin blade can file that band open—only flesh itself can yield to escape a perfected ring.",
                        "next": "enc_079",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.08, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pAule_Craft", 0.08),
                            ("pFeanor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "You scrape a pinch of dark iron filings from the shackle's weld and seal them inside an obsidian phial before descending. If steel bound by malice holds a prince of Fëanor so cleanly, subtler alloys shaped in fair gold might one day bind whole realms without chains.",
                        "next": "enc_081",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pUngoliant_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "The cold hum of Morgoth's will inside the metal sends a dark shudder up your forearms, reminding you how brutally your master imposes his essence upon raw iron. Returning to the war-room below, you commit his newly tempered steel to the coming assault across Ard-galen.",
                        "next": "enc_080",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("p2Gothmog_Melkor_Sauron", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_079",
        "title": "Fingon's Rescue and the Closing of the Siege-Ring",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Through the sulfurous hush of Thangorodrim's upper crags drifts an impossible sound: the clear "
            "silver notes of a Valinorean harp, answered from the cliff-face by Maedhros's cracked, defiant "
            "voice. Before your orc-bowmen can climb the freezing stair, the sky darkens with immense brown "
            "wings—Thorondor, Lord of Eagles, swooping out of Manwë's high winds faster than arrows can "
            "rise. Upon the ledge, Fingon the Valiant draws steel; since your unbreakable shackle refuses "
            "every blow, he hacks cleanly through his cousin's own right wrist and vanishes southward on "
            "eagle-back. The escape stings far worse than lost pride: Maedhros surrenders the High Kingship "
            "to Fingolfin, healing the bitter schism of the Helcaraxë, and gleaming Noldorin citadels soon "
            "lock in a tight crescent from Hithlum across Dorthonion to Himring. The Long Siege has closed."
        ),
        "options": [
            {
                "text": "Turn Angband inward, sealing the upper vents and fortifying deep subterranean galleries for a siege measured in centuries.",
                "reactions": [
                    {
                        "text": "While Morgoth smashes pillars in rage over the empty shackle, you draft disciplined ventilation maps, iron flood-gates, and deep fungal granaries beneath the peaks. If the Noldor think stone walls can starve an immortal citadel, you will make time itself grind away their vigilance—even as their hidden realms vanish from your spies.",
                        "next": "enc_083",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pFingolfin_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Sealing the high galleries forces your scouts underground and strips your lookouts from the southern passes. Within a single generation of Noldorin quiet, whole hosts slip beyond Sirion and Narog without leaving tracks—leaving you staring at troubling white blanks across your copper relief-map of Beleriand.",
                        "next": "enc_083",
                        "des": ("Guile_Candor", -0.40, "pFingolfin_Terror", -0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", -0.08),
                            ("pFinrod_Craft", 0.10),
                            ("p2Finrod_Melian_Sauron", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Before bolting the last southern sally-port, you slip two quiet informants across the Fens of Serech with a strict mandate: carry every rumor of Fëanor's bloody ships straight toward the guarded beech-woods of Thingol so no Noldorin unity survives south of Dorthonion.",
                        "next": "enc_082",
                        "des": ("Guile_Candor", 0.50, "pMelian_Order", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pThingol_Guile", -0.10),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send Thuringwethil's vampire-messengers over the Siege-ring at midnight to exploit the frost between Doriath and the newly united Noldor.",
                "reactions": [
                    {
                        "text": "High above the silver watchfires of Hithlum, Thuringwethil's iron-clawed wings slice unnoticed through moonless clouds. Bearing coded letters and bitter truths of Alqualondë to your southern border-spies, she drives a clean wedge between Thingol's ancient pride and the High-elven exiles pressing around his forest.",
                        "next": "enc_082",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", -0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pUngoliant_Anchor", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("pMelian_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "Melian's mist-wall turns your winged messengers back from the inner eaves of Menegroth, yet the whispered seeds dropped among outer Sindarin wardens take root swiftly. Word returns north that King Thingol's brow darkens whenever Quenya vowels sound near his river-fords.",
                        "next": "enc_082",
                        "des": ("pMelian_Fair", 0.40, "FairForm_Terror", 0.35, 0.05, ("Guile_Candor", 0.20, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pMelian_Order", 0.10),
                            ("pThingol_Guile", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Tracing the flight-logs of your bat-spies reveals something far more alarming than Doriath's mistrust: huge Eagle patrols now circle an unmapped mountain-ring along the upper Sirion, while dwarven masons vanish southward down the Narog. Something immense is being built behind your eyes.",
                        "next": "enc_083",
                        "des": ("Order_Chaos", 0.45, "pFinrod_Craft", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.08),
                            ("pUngoliant_Anchor", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Retrieve the severed steel wrist-band from the cliff and study Fingon's bold rescue to redesign Angband's sky-wards and blind arcs.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.05, "Craft_Sorcery", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "pMelkor_Order", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Holding the blood-streaked ring of black steel that refused even a Noldorin blade, you admire Fingon's ruthless devotion with cold, grudging clarity. You erect iron smoke-chimneys to blind Manwë's eagles along the northern ridges—yet realize that enemies capable of such sacrifice will soon build sanctuaries far deeper than open forts.",
                        "next": "enc_083",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pFingolfin_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "You present the unscratched shackle to Morgoth as proof that his forge-wards held, quietly deflecting his fury onto Gothmog's lax cliff-guards while claiming command of the southern watch. With your rival humbled, you turn your spy-network directly against Menegroth's proud court.",
                        "next": "enc_082",
                        "des": ("Guile_Candor", 0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Charting Thorondor's exact glide-slope southward across the mist points straight toward the jagged crags of the Crissaegrim. You mark that sterile mountain-ring in red sulfur ink upon your private slate—the earliest clue that Fingolfin's house is hiding a jewel beyond open sight.",
                        "next": "enc_083",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pFinrod_Craft", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_080",
        "title": "Dagor Aglareb — The Glorious Battle Reverses Your Assault",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "Sixty winters after the Sun's first dawn, Morgoth shakes the roots of Dorthonion with sudden "
            "tremors and spills flame down the pine-clad slopes while orc-hosts surge through the Pass of "
            "Sirion and the eastern gap of Maglor. From the soot-stained parapet above the Iron Gate you "
            "watch the opening thrust scatter the Elven pickets—only for Fingolfin and Maedhros to slam "
            "shut from west and east like two shining jaws of steel. Caught under full daylight upon the "
            "flat green turf of Ard-galen, your regiments shatter; Noldorin cavalry ride them down to the "
            "very ash-skirts of Thangorodrim until not a single vanguard captain crawls home. The Eldar "
            "hail their triumph as Dagor Aglareb, the Glorious Battle, tightening their leaguer around your "
            "peaks—yet even amid the smoke, strange tremors whisper from the far East where new voices wake."
        ),
        "options": [
            {
                "text": "Restore iron discipline inside the battered pits and shift from open assaults to covert probing of Beleriand's interior.",
                "reactions": [
                    {
                        "text": "You hang twenty broken orc-commanders along the gate-arch and replace reckless raids with silent three-man scout cells sliding down the reeds of Sirion by night. Frontal infantry cannot crack Noldorin mail under sunlight; instead, you begin tracking where the victorious Elven lords quietly divert stone-masons and silver south.",
                        "next": "enc_083",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pFingolfin_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Gothmog rages at your refusal to hurl Balrogs into the open sunlight, accusing you of Aulëan timidity before Morgoth's throne. You answer with a neat iron tally of arrows and scorched flanks, winning quiet authority over Angband's watch while Elven fortresses vanish deeper into forested valleys.",
                        "next": "enc_083",
                        "des": ("pGothmog_Order", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "While your western scouts report unbroken Noldorin vigilance along Hithlum's ridge, an eastern wind brings a fainter, far more tantalizing scent across the snow: campfires lit by spirits neither Elven nor Dwarven, burning clumsily beyond the Blue Mountains.",
                        "next": "enc_084",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Counsel Morgoth to leave Beleriand's iron ring unbroken for now and turn his shadow eastward toward the newly waking Secondborn.",
                "reactions": [
                    {
                        "text": "Beside the smoking iron brazier you lay out the brutal arithmetic of Dagor Aglareb: Elves forged in Valinor's light will not fall to raw orc-levies alone. Better, you urge smoothly, to reach the young mortal Children waking in Hildórien first and poison their hearts before any Noldorin prince ever sees their faces.",
                        "next": "enc_084",
                        "des": ("Guile_Candor", 0.50, "pMelkor_Order", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pMelkor_Fealty", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Morgoth's dark eyes gleam with sudden covetous malice at your words—and to your quiet, calculating satisfaction, he resolves to slip eastward himself under a cloak of shifting shadow, leaving the keys of Angband's deep vaults, orc-forges, and subterranean siege-engines in your sole stewardship.",
                        "next": "enc_084",
                        "des": ("Autonomy_Fealty", 0.45, "pMelkor_Fealty", 0.40, 0.06, ("Guile_Candor", 0.15, -0.30)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pMelkor_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Before Morgoth departs silently into the eastern mists, he commands you to uncover why Fingolfin's victorious host fought with far fewer bright banners than your scouts counted beside Mithrim—sending your leanest spies hunting southward along the reeds of Sirion for missing Elven lords.",
                        "next": "enc_083",
                        "des": ("Domination_Mercy", 0.40, "pFingolfin_Terror", -0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("pFinrod_Craft", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Confront Gothmog openly over the shattered assault, using cold casualty ledgers to claim supreme command of Angband's long strategy.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.00, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.25, "pGothmog_Order", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "You unroll charred iron tallies before the entire war-council, proving how Gothmog's premature trumpet-calls exposed the eastern flank to Maedhros's lancers. The Lord of Balrogs hisses in white fury, yet Morgoth nods curtly and awards you sole oversight of espionage and long-term siege craft.",
                        "next": "enc_083",
                        "des": ("Order_Chaos", 0.50, "p2Melkor_Gothmog_Sauron", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", -0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Your blunt, unanswerable indictment strips Gothmog of his eastern raid-commands before Morgoth's iron throne and leaves you free to orient Angband's watchful eyes far past the Blue Mountains—where fragile, brief-lived mortal spirits await a far subtler conquest than whipped orc-rabble can achieve.",
                        "next": "enc_084",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", -0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", -0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog answers your slate with a burst of blinding flame that chars your hem before Morgoth's iron scepter slams the floor. The truce holds, though you know your rival will sabotage every covert mission southward unless your intelligence proves irreplaceable.",
                        "next": "enc_083",
                        "des": ("FairForm_Terror", -0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pGothmog_Terror", -0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Walk the smoking fringe of Ard-galen under dusk in fair Elven disguise to study Noldorin cavalry tactics and star-tempered armor firsthand.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.10, "Guile_Candor", "Greater Than or Equal To", -0.05),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.20, "Morgoth_Echo", "Less Than or Equal To", 0.55),
                "reactions": [
                    {
                        "text": "Cloaked as a weary grey-helmed scout from Barad Eithel, you stoop over broken lances and ring-mail hammered in Tirion's light. Your smith's fingers read every rivet and tempering-fold—confirming that conventional iron cannot break these Elves until you uncover where their hidden forges sit.",
                        "next": "enc_083",
                        "des": ("Craft_Sorcery", 0.50, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pFingolfin_Terror", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Lingering near a Noldorin campfire at dusk, you overhear veteran riders murmuring not of Angband's orcs, but of strange constellations rising over the eastern sky—omens of the Secondborn Children soon to wake far beyond the shadow of the peaks.",
                        "next": "enc_084",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pFingolfin_Terror", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Passing close beside Fingolfin's white banner fills you with a sharp, unexpected sting of Aulëan grief—seeing such bright craft spent on endless watch over a marred plain. Slipping back into Thangorodrim's ash, you turn your thoughts toward Hildórien's clean horizon.",
                        "next": "enc_084",
                        "des": ("Domination_Mercy", -0.45, "Morgoth_Echo", -0.40, 0.04, ("FairForm_Terror", 0.25, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("pFingolfin_Terror", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_081",
        "title": "Whispering Alqualondë Into the Court of Menegroth",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far south of Ard-galen's smoking turf lies Doriath, ring-fenced by the Girdle of Melian—a "
            "living veil of twilight and bewilderment that no orc-legion or Balrog whip can pierce. You "
            "remember Melian from the Timeless Halls and waste no iron battering her borders; a wall of "
            "song can keep out blades, yet it cannot bar a bitter truth carried inside a traveler's chest. "
            "From your map-chamber beneath Angband you loose an invisible campaign along the banks of "
            "Esgalduin and Sirion: released Sindarin captives, whispering crows, and smooth wanderers "
            "repeating the blood-stained story of Alqualondë, where Fëanor's host slew Olwë's Teleri to "
            "steal their swan-ships. Elu Thingol of Menegroth is Olwë's own brother—proud, jealous of his "
            "forest crown, and ripe to shatter the Siege's southern peace with his own decree."
        ),
        "options": [
            {
                "text": "Seed strict, verifiable names of slain Teleri mariners along Doriath's border-posts so unadorned truth does the cutting.",
                "reactions": [
                    {
                        "text": "You forbid your agents a single invented lie; Melian reads falsehood like smoke in clear water, whereas real grief cuts straight through her wards. When border-wardens hear the exact names of Olwë's fallen captains spoken beside the white piers of Alqualondë, shock carries the tale unchallenged into Menegroth's thousand caves.",
                        "next": "enc_082",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.08, ("FairForm_Terror", 0.15, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.14),
                            ("pThingol_Guile", -0.10),
                            ("pMelian_Order", 0.10),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Melian senses your clean, geometric fingerprint behind the sudden chorus of border-rumors and warns Thingol that an enemy's hand guides the timing. Yet Thingol's wounded pride brushes even his Maia queen aside—his cold stare already turning toward Angrod and the guests of Finarfin's house.",
                        "next": "enc_082",
                        "des": ("pMelian_Order", 0.45, "pThingol_Guile", -0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelian_Order", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("pThingol_Guile", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even as the whispered names ripple through Region's beech-glens, your southern ravens return with a deeper sighting from beyond the Blue Mountains: campfires of mortal newcomers multiplying swiftly beneath the eastern sun, unguarded by any Girdle or Maia queen.",
                        "next": "enc_084",
                        "des": ("Autonomy_Fealty", 0.45, "pMelian_Fair", -0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("pMelian_Fair", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Embroider the Kinslaying with poisoned rumors that Fëanor's sons intend to claim Thingol's realm next, aiming for Elven civil war.",
                "reactions": [
                    {
                        "text": "Your agents paint Caranthir's haughty toll-posts and Celegorm's hunting horns as the prelude to a second Alqualondë inside Beleriand's woods. Thingol's blood boils faster than caution can cool it; within a moon, fierce couriers ride out of Menegroth carrying an edict that freezes every Noldorin alliance.",
                        "next": "enc_082",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.14),
                            ("pThingol_Guile", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Melian and young Galadriel detect the crude venom woven around the factual core, stripping away your wilder fabrications before swords can be drawn between Elves. Yet the unanswerable kernel of Alqualondë still festers in Thingol's throat, turning Doriath inward while you pivot your gaze eastward to Hildórien.",
                        "next": "enc_084",
                        "des": ("pGaladriel_Guile", 0.45, "pMelian_Fair", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("pMelian_Fair", -0.08),
                            ("pThingol_Guile", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Spreading malice between Eldar tastes sharper than Melkor's blind carnage—every muttered slight inside Doriath saves ten thousand orcs upon Ard-galen. Morgoth laughs darkly when your cipher arrives, though you notice he barely grasps the delicacy of the wedge you have driven.",
                        "next": "enc_082",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Test the misty frontier of Melian's Girdle yourself at twilight before riding east toward the whispered awakening of Men.",
                "reactions": [
                    {
                        "text": "You stand alone beneath tall silver beeches where green shadow thickens into impossible labyrinth. Across leagues of leaf-song, Melian's gaze meets yours without a word—two Maiar measuring one another across an uncrossable gulf—before you bow with cold grace and turn your steed toward Hildórien's dawn.",
                        "next": "enc_084",
                        "des": ("FairForm_Terror", 0.45, "pMelian_Fair", 0.40, 0.08, ("Autonomy_Fealty", 0.15, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pMelian_Fair", 0.12),
                            ("pMelian_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Pressing a narrow spear of shadow-sorcery against the Girdle reveals how cleanly Melian weaves her own fëa into living trees without burning herself hollow like Morgoth. You retreat with priceless arcane geometry—leaving your whispered tale of Alqualondë to detonate inside Menegroth behind you.",
                        "next": "enc_082",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.12),
                            ("pMelian_Order", 0.08),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Hearing Lúthien's faint nightingale-song drift from deep within Neldoreth stirs a bitter fascination in your chest; here is a power outside both iron and law. Shaking off the mist, you gallop eastward where mortal tribes know no Maia queen to shield them.",
                        "next": "enc_084",
                        "des": ("pLuthien_Mercy", 0.40, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pLuthien_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Forge a silver brooch of Olwë's swan-crest streaked with blackened salt and plant it where Sindarin and Noldorin patrols cross.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.05, "Guile_Candor", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Your Aulëan burin reproduces Telerin filigree down to the curved feather-ribs, leaving a faint smudge of ash-stained salt across the clasp. When Thingol's march-wardens lay that silent relic upon his lap, no smooth apology from Finarfin's sons can quench the king's frozen rage.",
                        "next": "enc_082",
                        "des": ("Craft_Sorcery", 0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.14),
                            ("p2Melian_Thingol_Feanor", 0.14),
                            ("pThingol_Guile", -0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel examines the recovered clasp beside Melian's hearth and catches an impossible perfection in its alloy—too clinical for mortal hands, too cold for Telerin gold. Though Thingol still explodes in anger at the Noldor, Galadriel files away a lifelong dread of the hidden smith in the North.",
                        "next": "enc_082",
                        "des": ("pGaladriel_Guile", 0.45, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pGaladriel_Guile", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Watching how effortlessly one palm-sized work of silver bends an immortal king's judgment ignites an audacious vision inside your mind: if a single crafted token can turn Elf against Elf, what might forged rings accomplish among the brief, hungry Men now waking in Hildórien?",
                        "next": "enc_084",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_082",
        "title": "Thingol Bans the Quenya Tongue — The Rift Widens",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Inside the carved stone halls of Menegroth, your invisible wedge splits clean to the root. "
            "Pressed by Thingol's burning grief, Angrod bursts out with the bitter truth of the Kinslaying "
            "and the burned swan-ships, while Galadriel's measured silence leaves no doubt behind Melian's "
            "clear eyes. White with wrath for his slain brother's folk, Elu Thingol pronounces a harsh "
            "ban across every forest and river-ford of Beleriand: never again shall the High-elven Quenya "
            "tongue be spoken in his hearing or answered by any Sinda, and the Sons of Fëanor are cast "
            "forever from Doriath's friendship. Reading your courier's coded parchment beside the blue "
            "coal-brazier of Angband, you relish the austere elegance of the blow—without losing one "
            "orc or arrow, you have cracked the southern keystone of the Siege wide open."
        ),
        "options": [
            {
                "text": "Pivot your covert agents eastward while the Eldar quarrel, organizing the waking mortal clans before Elf-princes reach them.",
                "reactions": [
                    {
                        "text": "With Thingol locking his gates against the Noldor and Fëanor's sons nursing sullen pride in East Beleriand, no unified Elven embassy rides past the Blue Mountains. Your bronze-cloaked heralds sweep smoothly into the eastern steppes, binding hungry mortal chieftains to Angband's iron calendar long before they ever hear an Elven harp.",
                        "next": "enc_085",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Autonomy", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Morgoth applauds the breach inside Menegroth, yet immediately demands terror and blood-altars among the eastern tribes rather than your neat tributary guilds. Bending smoothly to his mood, you pack black iron totems beside your surveyors' ledgers and send your dark emissaries across the steppes.",
                        "next": "enc_085",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("pKhamul_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Even while dispatching emissaries east, a single courier's postscript catches your sharp eye: Finrod Felagund has taken Thingol's chill with serene dignity and ridden away toward the leafy rivers of Ossiriand, hunting far closer to the Blue Mountains than any Noldorin lord has ventured before.",
                        "next": "enc_086",
                        "des": ("pFinrod_Craft", 0.45, "FairForm_Terror", 0.35, 0.04, ("Guile_Candor", 0.15, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pFinrod_Craft", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Keep intense surveillance on Finrod Felagund and the House of Finarfin as they leave Menegroth's chill for the eastern woods.",
                "reactions": [
                    {
                        "text": "Finrod is the one Noldorin prince whose gentleness can bridge Thingol's pride and the waking world beyond the mountains. Your crow-scouts shadow his silver hunting-horn across Gelion into green Ossiriand—arriving just as mortal campfires flicker for the first time beneath Beleriand's ancient elms.",
                        "next": "enc_086",
                        "des": ("Order_Chaos", 0.45, "pFinrod_Craft", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Watching how patiently Finrod lays aside Quenya speech to honor Thingol's Sindarin decree irritates your logical mind: such humility heals rifts that sharp steel cannot reopen. You tighten your watch over Ossiriand's passes, determined to see what allies Finrod finds beneath the trees.",
                        "next": "enc_086",
                        "des": ("Domination_Mercy", 0.45, "pThingol_Guile", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pThingol_Guile", 0.08),
                            ("pFinrod_Craft", 0.08),
                            ("pMelian_Order", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "While your western eyes track Finrod's cloak through Ossiriand, your eastern agents warn that the bolder mortal clans are already splitting—half turning westward toward rumor of bright Elf-lords, half kneeling beside your dark emissaries upon the windy plains of Rhûn.",
                        "next": "enc_085",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Send fluent Sindarin-speaking spies into East Beleriand to inflame border quarrels while compiling grammars of every mortal tongue.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.25, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Language is the skeleton of allegiance: Thingol's ban teaches you how swiftly divided tongues divide hearts. Your scholars assemble crisp lexicons of Easterling and Atani dialects alongside Sindarin border-slurs, arming your emissaries in the East to speak like native elders inside every tribal council.",
                        "next": "enc_085",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pKhamul_Autonomy", 0.12),
                            ("pThingol_Guile", -0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your linguistic charts uncover a surprising resonance between the earliest Atani tongue and the distant cadence of Khuzdul and Sindarin—warning you that Finrod Felagund's keen ear will decipher mortal speech in a single night if he meets them before your men do.",
                        "next": "enc_086",
                        "des": ("Craft_Sorcery", 0.45, "p2Finrod_Melian_Sauron", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("pFinrod_Craft", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Caranthir's stiff-necked march-wardens swallow your disguised spies' provocations whole, snapping bitterly at Sindarin traders along the misty fords of Gelion and driving Ossiriand's Green-elves deeper into resentful isolation—clearing a wide, unguarded covert corridor across East Beleriand for your bronze-cloaked eastern agents.",
                        "next": "enc_085",
                        "des": ("Domination_Mercy", 0.40, "p2Melian_Thingol_Feanor", 0.45, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pFeanor_Craft", -0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_083",
        "title": "The Hidden Realms — Nargothrond and Gondolin Elude Your Spies",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "As the Long Siege settles into frost-lit watchfulness, two intolerable blank spaces open "
            "upon your engraved bronze map of Beleriand. Finrod Felagund has withdrawn from open towers "
            "and delved deep beneath the wooded cliffs of the Narog, aided by the stone-masters of Nogrod "
            "and Belegost who carve vast subterranean halls where petty-dwarves once hid. Stranger still "
            "is Turgon son of Fingolfin: entire coastal halls at Vinyamar stand eerily empty, a third of "
            "Hithlum's folk having vanished without leaving wagon-ruts or ash-heaps behind. Your wolves "
            "prowl vainly along the foaming Narog; Thuringwethil's bats return tattered by Eagle talons "
            "from the sheer needles of Crissaegrim. Two formidable reservoirs of Noldorin smithcraft and "
            "arms now grow unseen beneath Ulmo's quiet blessing, mocking your hunger for total survey."
        ),
        "options": [
            {
                "text": "Pull captured Noldor from Angband's copper-mines and begin breaking their minds for controlled release as unwitting spies.",
                "reactions": [
                    {
                        "text": "If beasts and birds cannot pierce Ulmo's veil, Elven memory will. You order your warders to spare the sharpest smiths and rangers taken on Ard-galen's fringes, transferring them from iron-whips to quiet, lamp-lit vaults where subtle persuasion and dread will turn captives into walking lanterns across Beleriand.",
                        "next": "enc_087",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pFinrod_Craft", -0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog grumbles that sparing Elven prisoners wastes rations better fed to wargs, yet your clinical ledgers silence him: one compromised Noldorin miner returning quietly to his kin will pry open doors that ten thousand howling orcs could never locate on a map.",
                        "next": "enc_087",
                        "des": ("Order_Chaos", 0.45, "pGothmog_Order", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Under cold, patient questioning in the lanternless cells, one defiant silver-smith from Finrod's house lets slip neither Nargothrond's secret bridge nor its carved stone gates—yet his eyes flick unmistakably eastward whenever you mention Ossiriand, hinting that Felagund rides beyond Gelion seeking newly arrived allies.",
                        "next": "enc_086",
                        "des": ("pFinrod_Craft", 0.45, "p2Finrod_Melian_Sauron", 0.35, 0.04, ("Domination_Mercy", 0.10, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pFinrod_Craft", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Follow Finrod Felagund's hunting-trails eastward across Gelion to intercept whatever alliance he seeks beyond Beleriand's hills.",
                "reactions": [
                    {
                        "text": "Even hidden kings must ride beneath the sky when curiosity calls. Your keenest carrion-crows shadow Finrod's green-clad riders past Amon Ereb into the seven rivers of Ossiriand, arriving just in time to watch the Lord of Nargothrond step softly toward strange, smoky campfires lit by mortal hands.",
                        "next": "enc_086",
                        "des": ("Guile_Candor", 0.45, "pFinrod_Craft", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Tracking Finrod's swift hospitality across Ossiriand convinces you that Nargothrond's real danger lies not in stone ramparts, but in its lord's luminous courtesy—a fair grace that rivals your own oldest Aulëan charm and threatens to bind newcomers before fear can take root.",
                        "next": "enc_086",
                        "des": ("FairForm_Terror", 0.45, "pMelian_Fair", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Though Turgon's vanished folk leave not a single hoofprint or wheel-rut in the frozen snow of Nevrast, your midnight wolf-scouts snatch two straggling border-guards along the lower Narog banks and haul them north in muffled chains—opening a fresh column in your subterranean ledger of thralls.",
                        "next": "enc_087",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pFingolfin_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Triangulate river-silt, charcoal smoke, and Eagle flight-arcs on your bronze relief-map to deduce both hidden basins mathematically.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.00, "Craft_Sorcery", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "Guile_Candor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Water carries chiselled granite dust miles downstream, and no hidden city can swallow fifty thousand hearths without shifting the valley's wind-drafts. By dawn your calipers have ringed the Narog gorges and the encircling peaks north of Sirion—still unbreached, yet no longer invisible to your patient thrall-mesh.",
                        "next": "enc_087",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.08, ("Autonomy_Fealty", 0.20, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Your watershed charts show Finrod's stone-trade flowing straight from Nogrod along the southern eaves of Ossiriand, pointing your swift couriers toward the exact forest clearings where Bëor's mortal folk are pitching their first tents beside the Elf-lord's camp.",
                        "next": "enc_086",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Studying Ulmo's whispering currents along the Sirion fills you with wary respect: the Lord of Waters still runs clean arteries through Morgoth's shadowed continent. To blind those rivers, you turn back to Angband's cells where broken mortal and Elven minds await your dark hook.",
                        "next": "enc_087",
                        "des": ("Morgoth_Echo", 0.55, "Domination_Mercy", 0.45, 0.14),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Plant an enchanted listening-stone inside a Dwarven merchant-train bound from Belegost toward the Narog, trading pure forge-lore for whispers.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.00, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.15, "FairForm_Terror", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Disguised as a hooded master-smelter upon the Dwarf-road, you barter an impeccable steel-quenching formula for passage of one fist-sized onyx weight tucked inside a mule's pack. Days later its faint vibration confirms Finrod's vast vaults—and catches eager Dwarven gossip about mortals entering Ossiriand.",
                        "next": "enc_086",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pAule_Craft", 0.10),
                            ("pFinrod_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Aulë's stubborn stone-born children prove maddeningly resistant to dark enchantment—their heavy laughter cracks your listening-stone's spell before they cross the Narog ford. Still, the merchant's loose map-marks confirm where Elven patrols guard the northern mines, feeding your ledger of thralls.",
                        "next": "enc_087",
                        "des": ("Order_Chaos", 0.45, "pAule_Craft", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Conversing briefly with the bearded smiths of Belegost stirs an odd nostalgia for Aulë's ancient cavern before the Lamps fell. You part with courteous silver coin, yet carry their careless rumors of Ossiriand's mortal newcomers straight back to Angband's shadow-desk.",
                        "next": "enc_086",
                        "des": ("Domination_Mercy", -0.40, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Craft_Sorcery", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_084",
        "title": "The Shadow Reaches Hildórien — Awakening of Mortal Men",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far beyond the Blue Mountains and the broad silver waters of Rhûn, in the sunlit dale of "
            "Hildórien, the Secondborn Children of Ilúvatar open their eyes beneath the first rising of "
            "the Sun. Unlike the ageless Eldar, these mortal Atani burn swift and brief as tallow flames—"
            "terrified of the dark, hungry for fire and bronze, haunted by the mystery of death, and "
            "astonishingly swift to kneel before grandeur. Morgoth leaves his iron throne in secret to "
            "walk among them as a colossal veiled lord of dread, entrusting the Siege of Angband to your "
            "stewardship while he plants a cold shadow behind every mortal heart. Standing upon the "
            "eastern rampart of Thangorodrim watching crimson dawn spill over the steppes, you perceive "
            "a truth deeper than any battle: Elves resist reshaping across ages, whereas Men can be bent "
            "in a single lifetime."
        ),
        "options": [
            {
                "text": "Dispatch your own disciplined heralds eastward in Morgoth's wake to organize the shattered clans into ordered Easterling vassals.",
                "reactions": [
                    {
                        "text": "Where Morgoth leaves only trembling awe and smoking stone altars, your smooth-spoken agents arrive with bronze plowshares, clean weights, and disciplined banners. Long before the Second Age ever dawns, you begin shaping the great eastern plains into an obedient reservoir of mortal levies answerable to your seal.",
                        "next": "enc_085",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Autonomy", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Your emissaries arrive amid the ash of Hildórien's first dark temple, where mortal elders still shudder at Morgoth's immense voice. Folding your banners smoothly beneath the Dark Lord's terror, you turn raw panic into structured tribute-routes stretching from Rhûn toward the northern passes.",
                        "next": "enc_085",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "While your hooded couriers ride swift steeds eastward toward Hildórien's waking mortal tribes, you keep half your cold attention locked upon Angband's western prison-galleries—noting how terrified Noldorin thralls flinch whenever you whisper smoothly that Morgoth has gone to claim Ilúvatar's younger Children.",
                        "next": "enc_087",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Guile_Candor", 0.08),
                            ("pFingolfin_Terror", -0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Remain at the iron helm of Angband during Morgoth's secret absence, refining your captive-thrall ledgers so the Siege suspects nothing.",
                "reactions": [
                    {
                        "text": "For years no Elven watchman upon Ard-galen guesses that Angband's black throne sits empty. Imitating Morgoth's periodic volcanic rumbles with timed slag-vents while calmly running the subterranean interrogation vaults, you weave a quiet web of compromised Noldorin thralls primed to betray Beleriand from within.",
                        "next": "enc_087",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                    {
                        "text": "Holding sole regency over Angband once again reminds you how cleanly the fortress hums without Morgoth's erratic spasms of rage. Even Gothmog respects the flawless silence of your watch-rotation as you turn freshly broken captives southward into Hithlum and Dorthonion.",
                        "next": "enc_087",
                        "des": ("Autonomy_Fealty", 0.50, "pMelkor_Fealty", 0.35, 0.05, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pMelkor_Fealty", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "When Morgoth slips quietly back beneath Thangorodrim carrying the scorched scent of eastern grasslands upon his iron-fringed cloak, he tosses a rough, fire-hardened wooden spear-head from Hildórien onto your slate and bids you finish bringing those fearful, short-lived tribes under organized heel.",
                        "next": "enc_085",
                        "des": ("pMelkor_Fealty", -0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Fealty", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pKhamul_Autonomy", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Study the strange mortal dread of death from afar, probing how fragile human fëar respond when promised shelter, craft, and permanence.",
                "reactions": [
                    {
                        "text": "Mortality is the sharpest lever in all Eä. Unlike the Elves who treat centuries like passing rain, these Secondborn gaze at the cold horizon with frantic hunger to leave an unperishing mark—a wound that gold, sorcery, and grand promises of endless life will one day open cleanly to your hand.",
                        "next": "enc_085",
                        "des": ("Ring_Anchor", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.12),
                            ("p2Khamul_Elendil_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Comparing mortal fragility against the stubborn endurance of Noldorin prisoners chained below teaches you two distinct disciplines of dominion: fear bends a brief human king in a season, whereas subtle doubt and guilt take decades to hollow an Elven mind.",
                        "next": "enc_087",
                        "des": ("Domination_Mercy", 0.45, "Craft_Sorcery", -0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Order_Chaos", 0.08),
                            ("pFinrod_Craft", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "In the quiet hush before sunrise, a strange curiosity softens your cold analysis: brief though their lives are, these Men kindle hearth-fires with trembling courage against a dark they barely understand. You send smooth envoys eastward offering iron-lore before frost breaks their first settlements.",
                        "next": "enc_085",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pKhamul_Autonomy", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Journey eastward alone in unshadowed silver raiment before Morgoth's terror seals Hildórien, listening to the first mortal song at dawn.",
                "secret": True,
                "vis": make_metric_gate("Order_Chaos", 0.20, "Guile_Candor", 0.15, 0.72, "FairForm_Terror", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Less Than or Equal To", 0.45),
                "reactions": [
                    {
                        "text": "Stepping barefoot onto dew-drenched eastern grass with neither iron helm nor dark banner, you hear a young mortal woman sing an unlearned melody to the rising Sun—untouched by Vala or Dark Lord alike. Mist shimmers across the river-valley, drawing you into an unwritten crucible where Mairon meets unshadowed humanity.",
                        "next": "page_secret_06",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.45, 0.14, ("Guile_Candor", 0.15, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pAule_Mercy", -0.10),
                        ],
                    },
                    {
                        "text": "Around a trembling ring of flint-sparks, elders gaze up at your bright, quiet form and ask simply why the bright sky turns black every night. Leaving Morgoth's dark errand suspended behind the mountains, you step across an invisible seam of destiny into Hildórien's secret trial.",
                        "next": "page_secret_06",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("pKhamul_Autonomy", 0.10),
                        ],
                    },
                    {
                        "text": "Before your unshadowed silver sandal can touch the dew-wet meadow grass, Morgoth's distant volcanic summons rips through the northern sky like a snapped iron chain, dragging your cold attention back toward Angband's black copper-mines and the weeping Noldorin captives awaiting your relentless ledger.",
                        "next": "enc_087",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, -0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", -0.10),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_085",
        "title": "Dark Emissaries Among the Easterlings and Atani",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Across the wind-scoured grasslands stretching from Hildórien past the Sea of Rhûn, the young "
            "race of Men splits along an ancient fault-line of fear and longing. Westward march the "
            "restless clans who turn their backs upon the veiled Shadow behind them, chasing rumors of "
            "immortal light beyond the Blue Mountains—the forebears of Bëor, Haleth, and Hador. Across "
            "the wider eastern steppes, however, fierce swarthy chieftains kneel beside black basalt "
            "altars where your bronze-cloaked emissaries teach iron-smelting, chariot-wheels, and grim "
            "catechisms of obedience against the proud Elves of the West. Yet even as you sketch tribute-"
            "borders that will endure for millennia, frantic smoke-signals rise far across Angband's "
            "horizon: something vast and scaled has broken prematurely from the brooding-pits beneath the peaks."
        ),
        "options": [
            {
                "text": "Lock the Easterling lords into strict tribute-charters and bronze guilds, then race back to Angband where Glaurung's pits overheat.",
                "reactions": [
                    {
                        "text": "You leave behind clean iron tallies, standardized spear-forges, and chieftains sworn by blood-oath to heed your messengers whenever war turns east. Wheeling westward on shadow-swift wind, you reach Thangorodrim just as molten soot vents violently across the Iron Gate and Glaurung drags his half-armored bulk onto the plain.",
                        "next": "enc_088",
                        "des": ("Order_Chaos", 0.50, "pKhamul_Autonomy", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pKhamul_Autonomy", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pGlaurung_Autonomy", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Morgoth's crude priests resent your calm substitution of orderly tribute-rolls for frantic human sacrifice, yet the chieftains obey the hand that brings forged steel. Returning beneath Thangorodrim's shadow, you find your master's newest fire-drake already roaring past the brazen doors without leave.",
                        "next": "enc_088",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.05, ("Domination_Mercy", 0.15, -0.30)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Before your swift shadow-steed even crosses the frozen passes of the Iron Mountains, breathless eastern scouts bring startling word from Hithlum's northern rim: Fingon's silver-bowed cavalry are already wheeling outward across Ard-galen to confront an unheralded scaly beast crawling south from Angband's iron gates.",
                        "next": "enc_089",
                        "des": ("pFingolfin_Terror", -0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pFingolfin_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pGlaurung_Autonomy", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Shadow the westward-fleeing Atani tribes across Eriador and watch how Fingon's northern cavalry react along Hithlum's border.",
                "reactions": [
                    {
                        "text": "Your hooded scouts ride undetected behind the tattered wagon-trains of the Atani, watching rough mortal hunters gaze in awe at the towering blue wall of the Ered Luin. Turning northward toward Hithlum's watch-towers, you arrive upon Ard-galen's rim just as Fingon's mounted archers sweep out in gleaming crescents against a smoking serpent.",
                        "next": "enc_089",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pFingolfin_Terror", 0.10),
                            ("p2Khamul_Elendil_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Harrying the straggling rear of the westward clans with lean grey wolves drives mortal terror deep into their folk-songs—warning them that darkness walks close behind every valley pass—even as distant horn-blasts from Hithlum summon you north to witness Fingon's defiant counter-stroke.",
                        "next": "enc_089",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Halfway across the empty windy plains of Eriador, a shrill, urgent distress-chord from Thuringwethil's high vampire-couriers cuts your westward pursuit short: young Glaurung has burst the iron chains of the lower furnace-pit centuries ahead of your careful schedule, compelling your immediate return to the Iron Gate.",
                        "next": "enc_088",
                        "des": ("pUngoliant_Anchor", 0.40, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pUngoliant_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pGlaurung_Autonomy", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bestow thin circlets of dark iron-gold upon nine eastern priest-kings, binding their ambition softly to your distant voice.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.10, "Craft_Sorcery", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "They are crude prototypes compared to what Eregion will one day forge, yet the instant those nine eastern lords slip your warm metal around their brows, their eyes steady with eerie loyalty. Leaving that quiet seed ripening in Rhûn, you fly back to Angband as Glaurung cracks open the Iron Gate.",
                        "next": "enc_088",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.08, ("Autonomy_Fealty", 0.25, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pKhamul_Anchor", 0.14),
                            ("pKhamul_Autonomy", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "The mortal priest-kings weep with gratitude, mistaking subtle spiritual leashes for radiant gifts of longevity and kingship. Smiling beneath your hood at how effortlessly mortal vanity invites its own yoke, you speed northwest toward Ard-galen where Fingon's horns ring across the scorched grass.",
                        "next": "enc_089",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.45, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Binding even faint motes of your spirit into nine distant bands costs a sharp pulse of cold fatigue—teaching you why Morgoth's reckless scattering bleeds power, just as you arrive above Angband's gate to find Glaurung venting smoke across the grass.",
                        "next": "enc_088",
                        "des": ("p2Glaurung_Melkor_Sauron", 0.40, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_086",
        "title": "Finrod Meets Bëor in Ossiriand — Men Enter Beleriand",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Three hundred and ten years after the Sun's first dawn, the westernmost vanguard of mortal "
            "Men descends the wooded spurs of the Ered Luin into the green glades of Ossiriand. By "
            "starlight beside low campfires, Finrod Felagund steps silently among the sleeping folk of "
            "Bëor the Old, lifts Bëor's crude wooden harp, and sings of the Making of Arda and the pure "
            "light beyond the Sea until mortal eyes open in weeping awe. Your crow-scouts perched high "
            "in the elm-boughs carry the galling report back before daybreak: Finrod names them the "
            "Edain, the Elf-friends, and guides their eager spears into the service of Fingolfin and the "
            "Noldorin princes. Fresh mortal vigor—swift to breed and unafraid of brief life—now reinforces "
            "the Siege-ring, while deep inside Angband Morgoth grows feverishly restless and begins "
            "bleeding his immense Vala-essence directly into the dark rock and monsters of the North."
        ),
        "options": [
            {
                "text": "Loose swift wolf-packs and shadow-riders along Hithlum's fringe to test Fingon's lines before Edain recruits learn Elven steel.",
                "reactions": [
                    {
                        "text": "Your lean warg-captains harry the stony passes beneath Ered Wethrin before Bëor's kin can master Elven bows, forcing Fingon's mounted archers into constant alert across Ard-galen. Yet the skirmishes only sharpen Hithlum's horsemen—priming the very bowmen who will soon ride out to face young Glaurung.",
                        "next": "enc_089",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pFingolfin_Terror", -0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Testing Fingon's swift cavalry doctrine at close quarters yields crisp tactical fruit for your northern slate: you mark precisely how Valinorean war-horses balk at sudden sulfur-stink and concealed low flame-trenches, filing those weaknesses away even as Hithlum's horns echo triumphantly across the green plain.",
                        "next": "enc_089",
                        "des": ("Order_Chaos", 0.50, "pFingolfin_Terror", -0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pFingolfin_Terror", -0.10),
                            ("pMelkor_Order", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "When your surviving wolf-riders limp back through the Iron Gate, a heavier tremor shakes the subterranean stairs beneath your boots: furious at Finrod's mortal allies, Morgoth has locked himself in the lowest furnace-hall, pouring raw Vala-spirit into the veins of Arda itself.",
                        "next": "enc_090",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Return immediately to Angband's deepest vaults to monitor Morgoth's vast, unsettling expenditure of personal essence into Middle-earth.",
                "reactions": [
                    {
                        "text": "Leaving Finrod to sing beside mortal campfires, you descend nine leagues of black stair until the air tastes of scorched lightning. Watching Morgoth spill his cosmic greatness recklessly into cold iron, beasts, and mountain-stone alarms your craftsman's instinct—every drop he disperses weakens his personal body while permanently tainting the world's substance.",
                        "next": "enc_090",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.45, 0.08, ("Order_Chaos", 0.20, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "You stand silent behind an obsidian pillar measuring the pulsing dark tide flowing out of Morgoth's blackened hands. If the Vala reduces himself to a heavy, earth-bound tyrant to poison Beleriand, then the subtle lieutenant who preserves his own focus will eventually outlast the master himself.",
                        "next": "enc_090",
                        "des": ("Guile_Candor", 0.50, "pMelkor_Order", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.08),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Before your boots can reach the threshold of Morgoth's lowest hall, shrieking iron alarm-horns erupt along the upper gallery: premature Glaurung has caught the scent of Elven horses across Ard-galen, and Fingon's mounted yew-bowmen are already driving the smoking young beast back toward your gates.",
                        "next": "enc_089",
                        "des": ("pGlaurung_Autonomy", 0.45, "pFingolfin_Terror", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGlaurung_Autonomy", 0.10),
                            ("pFingolfin_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Incite the shy Green-elves of Ossiriand against the noisy mortal woodcutters so Thingol resents Finrod's newcomers from the start.",
                "reactions": [
                    {
                        "text": "Whispering through disguised wood-runners along the Seven Rivers, your agents magnify every felled oak and frightened deer until Ossiriand's Green-elves petition Finrod in distress. Though Felagund smoothly moves Bëor's folk into Estolad, a cold seam of mistrust lingers along Doriath's border as Hithlum's cavalry ride north.",
                        "next": "enc_089",
                        "des": ("Guile_Candor", 0.50, "p2Finrod_Melian_Sauron", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("pThingol_Guile", -0.08),
                            ("pFinrod_Craft", 0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Even your cleanest wedge fails to break Bëor's deep devotion to Finrod: the mortal chieftain enters Felagund's house willingly and grows old beside Nargothrond's lamps. Frustrated by love that defies arithmetic, you descend into Angband where Morgoth turns to far darker alchemy upon the world's bones.",
                        "next": "enc_090",
                        "des": ("Domination_Mercy", 0.40, "pFinrod_Craft", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Watching how genuinely Finrod shields both tree-shy Elves and clumsy mortals without demanding chains leaves a brief, stinging quiet in your chest—the faint ghost of Mairon remembering Aulë's garden—before Thangorodrim's dark pulse summons you back to your master's deep hall.",
                        "next": "enc_090",
                        "des": ("Domination_Mercy", -0.45, "Morgoth_Echo", -0.40, 0.04, ("FairForm_Terror", 0.25, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("pFinrod_Craft", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Slip a fair-spoken spy into Estolad's hearth-councils to sow Amlach-style doubts—asking why immortal Elves put brief Men in the front rank.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.10, "Guile_Candor", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Less Than or Equal To", 0.50),
                "reactions": [
                    {
                        "text": "Wearing the weathered face of a weary mortal elder, your agent rises at Estolad's torchlit assembly and speaks with terrifying reasonableness: Elves have stolen these green lands from a Dark Lord who sleeps in peace, and now want mortal blood to guard their jewel-feud! Half the tribes turn back eastward in bitter dispute.",
                        "next": "enc_090",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pFinrod_Craft", -0.10),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("pKhamul_Autonomy", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Andreth and the boldest sons of Bëor unmask your impostor before the whole council splits, rallying the steadfast Edain northward into Dorthonion and Hithlum. Even so, your seed of dread over mortal death lingers in their hearth-tales as Fingon's cavalry ride out onto Ard-galen.",
                        "next": "enc_089",
                        "des": ("pFinrod_Craft", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("pFingolfin_Terror", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Listening to mortal men debate their own brief mortality beside Estolad's fires confirms Morgoth's deepest craft: fear of the Dark has already seeped into the very soil of Arda Marred, waiting for a master who knows how to harvest it.",
                        "next": "enc_090",
                        "des": ("Morgoth_Echo", 0.55, "Ring_Anchor", 0.50, 0.14),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Khamul_Elendil_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_087",
        "title": "The Ledger of Thralls — Captives Returned With Poisoned Minds",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Deep beneath Thangorodrim's sulfur vents lies a quiet granite gallery where Morgoth's whips "
            "are forbidden. Here sit forty captured Noldor—smiths, wardens, and foresters taken along "
            "the misty marches of Ard-galen and Sirion. Where Morgoth loves to hammer captives into "
            "weeping husks, you have perfected a far keener craft: warm broth, gentle speech, and hours "
            "beneath the unblinking weight of your piercing stare until terror sinks below conscious "
            "memory. One by one you allow broken thralls to 'escape' back to Hithlum, Dorthonion, and "
            "Nargothrond carrying the unseen hook of Angband behind their eyes—unable to pass an Elven "
            "gate without feeling your silent gaze weigh every beam and watchman, even as the deep "
            "brooding-pits above begin shuddering with an immense reptilian heat."
        ),
        "options": [
            {
                "text": "Release twelve quietly ensnared Noldorin scouts toward Dorthonion and Hithlum to map patrol gaps ahead of the Iron Gate's sortie.",
                "reactions": [
                    {
                        "text": "Reunited with weeping kin beneath Hithlum's towers, your released thralls receive pity and cautious suspicion—yet before Fingolfin's captains can isolate their haunted gazes, your silent mental threads sketch every outpost and watering-well across Ard-galen, right as Glaurung surges impatiently toward the brazen gate.",
                        "next": "enc_088",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("pFinrod_Craft", -0.08),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "Sharp-eyed Noldorin lords quickly notice the hollow tremor in returning captives' voices and bar them from inner councils, turning pity into creeping paranoia across every besieging camp. That cold atmosphere of mutual suspicion weakens Elven cohesion just as molten smoke curls from Angband's doors.",
                        "next": "enc_088",
                        "des": ("FairForm_Terror", -0.45, "pFingolfin_Terror", -0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("pFingolfin_Terror", -0.12),
                            ("p2Finrod_Melian_Sauron", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Before the last thrall slips past the ash-ridges, his whispered terror reveals something even more revealing: Elven loremasters already sense Angband's shadows growing denser and heavier, whispering that Morgoth himself is binding his ancient Vala-might permanently into Middle-earth's crust.",
                        "next": "enc_090",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", 0.35, 0.04, ("Guile_Candor", 0.15, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Question the wisest captive Noldorin loremasters alone about Morgoth's growing heaviness and the silent taint spreading through Arda.",
                "reactions": [
                    {
                        "text": "Speaking with austere courtesy to a chained master-smith from Finrod's folk, you compare notes on metallurgy and spirit-decay without raising your voice. His reluctant terror confirms your darkest calculation: Morgoth is bleeding cosmic substance into every orc and volcanic vein, shrinking his own stature as he mars the earth.",
                        "next": "enc_090",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pFinrod_Craft", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Listening to the captive's quiet lament for Tirion's unmarred white towers sharpens your cold contempt for Morgoth's nihilism: your master would drown gold in mud merely to prove he owns it. Ascending toward the iron throne-room, you resolve to study his reckless dispersal with clinical precision.",
                        "next": "enc_090",
                        "des": ("Order_Chaos", 0.50, "Morgoth_Echo", -0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Your quiet, clinical interrogation of the chained Noldorin master ends abruptly when scorching yellow brimstone pours down the ventilation shaft from the upper brooding-pits: young Glaurung has smashed straight through his heavy obsidian restraints and slithered brazenly out onto Ard-galen centuries ahead of schedule.",
                        "next": "enc_088",
                        "des": ("pGlaurung_Autonomy", 0.45, "p2Glaurung_Melkor_Sauron", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pGlaurung_Autonomy", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Thread hairline filaments of your own spirit into silver lockets worn by released thralls, forging an unseen telepathic mesh.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.10, "Craft_Sorcery", "Less Than or Equal To", 0.45),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.15, "Guile_Candor", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Each tiny tarnished clasp holds a whisper of dark sorcery tethered directly to your pulse. As the freed miners stumble back across Ard-galen's watch-lines, their eyes become living windows inside your mind—showing you every spear-rack and horse-line just as Glaurung's golden scales heave against the Iron Gate.",
                        "next": "enc_088",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", -0.40, 0.08, ("Domination_Mercy", 0.25, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pUngoliant_Anchor", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Feeling twelve distant Elven heartbeats tugging faintly at your spirit teaches you an intoxicating truth—and a sharp warning. Anchored metal amplifies surveillance across leagues, yet spreading your fëa too thinly mirrors the very trap consuming Morgoth upon his lower throne.",
                        "next": "enc_090",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.45, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Melian's keen gaze catches the sorcerous vibration of one locket miles outside Doriath's border and shatters the link with a bright ringing chime that stabs your temples—proving that brute wraith-craft must yield to finer gold before it can fool the Wise.",
                        "next": "enc_088",
                        "des": ("pMelian_Order", 0.45, "p2Finrod_Melian_Sauron", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelian_Order", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_088",
        "title": "Glaurung's Premature Sortie From the Iron Gate",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "Two hundred and sixty years into the Long Siege, the colossal iron gates of Angband groan "
            "open in the dusk without your seal or timetable. Out across the lush green plain of "
            "Ard-galen crawls an abomination Middle-earth has never yet witnessed: Glaurung, Father of "
            "Dragons, first of the wingless Urulóki, his immense bronze-green flanks steaming in the "
            "chill wind as sheets of pale sulfur-fire roar from his jaws and blacken the turf to the "
            "very eaves of Dorthonion. Elven sentries scatter in white panic before the worm's baleful "
            "eyes—yet standing upon the high gate-arch, your surveyor's mind instantly diagnoses disaster. "
            "Glaurung is barely half-grown; his pale belly-plates remain soft as warm wax, and his "
            "arrogant sortie has just unmasked Morgoth's deadliest siege-breaker two centuries too early, "
            "handing every Noldorin king precious time to prepare."
        ),
        "options": [
            {
                "text": "Sound the obsidian recall-horns and roll thick smoke-screens across Ard-galen to salvage the young wyrm for centuries of hardening.",
                "reactions": [
                    {
                        "text": "Your low bass horns boom over the blazing plain while venting grates vomit choking black ash between Glaurung and the rallying hills of Hithlum. Snarling at your command yet stinging from Elven arrows, the immature dragon drags himself back inside the tunnels—buying you two hidden centuries to temper both beast and subterranean sluices.",
                        "next": "enc_091",
                        "des": ("Order_Chaos", 0.50, "pGlaurung_Autonomy", -0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pGlaurung_Autonomy", -0.10),
                            ("pMelkor_Order", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Morgoth curses Glaurung's reckless, premature vanity inside his cavernous black hall and grudgingly concedes your superior mastery of strategic timing: never again shall Angband's brooding-pits open without your iron seal until every volcanic furnace beneath Thangorodrim stands primed for total ruin across Beleriand.",
                        "next": "enc_091",
                        "des": ("pMelkor_Order", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("pGothmog_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Even under your rolling smoke-veil, the sight of molten grass igniting in seconds across Ard-galen's dry northern rim gives you an immediate architectural insight—proof that rivers of liquid magma will outrun any Elven horse when the hour of fire arrives.",
                        "next": "enc_092",
                        "des": ("Craft_Sorcery", 0.45, "Morgoth_Echo", 0.40, 0.04, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Push orc-companies and pitch-sledges swiftly behind Glaurung's fiery wake to test whether Ard-galen can be broken here and now.",
                "reactions": [
                    {
                        "text": "Gothmog's drums thunder through the Iron Gate as flame-bearers surge into the scorched breach behind the young wyrm's coils. Though Fingon's cavalry soon drive the vanguard back with gleaming shafts, the sudden inferno maps every wind-draft across the valley—handing you the exact ignition geometry for the coming rivers of fire.",
                        "next": "enc_092",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "The premature push burns swiftly through three thousand disposable orc-pikemen before Hithlum's glittering horsemen pin the smoking western flank. Withdrawing cleanly beneath the scarred iron gate-arch, you wield that stark casualty tally like a whip to enforce four silent centuries of ruthless underground preparation.",
                        "next": "enc_091",
                        "des": ("Order_Chaos", 0.45, "pGothmog_Order", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Watching Glaurung's furnace-breath fuse Ard-galen's soil into smoking black slag awakens a terrible exhilaration inside your blood: steel alone cannot answer volcanic fire, and when your conduits finally open, the entire green plain will suffocate in a single night.",
                        "next": "enc_092",
                        "des": ("FairForm_Terror", -0.45, "pGlaurung_Autonomy", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pGlaurung_Autonomy", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stand motionless upon the rampart letting Glaurung taste Elven arrows alone so pride teaches the wyrm to obey your calendar.",
                "reactions": [
                    {
                        "text": "You fold your gauntleted hands behind your cloak as silver-fletched arrows pierce the dragon's unhardened shoulder-joints and send him howling back through the brazen doors. When Glaurung's slitted golden eyes lock onto yours in the dark tunnel afterward, the beast understands that raw fire without your strategy earns only scars.",
                        "next": "enc_091",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pGlaurung_Autonomy", 0.14),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Glaurung never forgets your icy stillness upon the gate while his pale flanks bled; a cold, watchful truce forms between the Father of Dragons and the Lieutenant of Angband, sharpening both minds as the final volcanic assault approaches.",
                        "next": "enc_092",
                        "des": ("pGlaurung_Autonomy", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pGlaurung_Autonomy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Allowing the proud Noldor a clean, glorious triumph over Angband's mightiest new horror lulls Fingolfin's lords in Hithlum and Dorthonion into the sweetest trap imaginable—two hundred tranquil winters of confident feasting while your deep subterranean magma-sluices fill silently beneath their unsuspecting heels.",
                        "next": "enc_091",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.04, ("FairForm_Terror", 0.0, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pFingolfin_Terror", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Bind a cold iron-ward along Glaurung's smoking throat-scales inside the dark pit, studying how Morgoth's will animates dragon-flesh.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.25, "Ring_Anchor", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Working calmly inches from jaws hot enough to melt bronze, you seal Glaurung's bleeding neck-joints with cold adamant plates and feel the dark resonance humming inside his skull: Morgoth has poured a living fragment of his own malice into this beast's blood, binding dragon-fire to the world's doom.",
                        "next": "enc_091",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pGlaurung_Autonomy", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Glaurung rumbles low in his scorched throat as your cool hands temper his soft collar-plates without flinching—recognizing a kindred architect of ruin far subtler than Gothmog's howling whips. Together you bide your silence beneath the mountain until his scales harden into unyielding iron.",
                        "next": "enc_091",
                        "des": ("Order_Chaos", 0.45, "p2Glaurung_Melkor_Sauron", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("pGlaurung_Autonomy", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Touching the roaring spirit-fire coiled inside Glaurung's ribs sends a pulse of primordial fury through your palms—confirming that when the dragon next crosses the Iron Gate, he will march behind rivers of molten stone that no Elven bow can check.",
                        "next": "enc_092",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pGlaurung_Autonomy", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_089",
        "title": "Fingon's Mounted Archers Drive the Young Wyrm Back",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Out from the mist-wrapped spurs of Ered Wethrin rides Fingon, Prince of Hithlum, at the "
            "head of a gleaming crescent of mounted Noldorin archers whose long yew bows sing in deadly "
            "cadence. Wheeling neatly outside the awkward sweep of young Glaurung's neck, they loose "
            "barbed silver shafts straight into the soft amber seams behind the dragon's shoulders until "
            "hot golden blood hisses across the charred turf of Ard-galen. Shrieking in bitter humiliation, "
            "the half-grown wyrm lashes his tail and flees pell-mell back through the brazen doors of "
            "Angband while Elven trumpets ring victory across the plain. The Eldar proclaim the Long "
            "Peace, praising Fingon's triumph across every hall of Beleriand. Deep below Thangorodrim "
            "Morgoth rages blindly—yet you wipe the ash from your slate with quiet satisfaction, knowing "
            "a proud victory breeds the deadliest sleep."
        ),
        "options": [
            {
                "text": "Harvest the Elven complacency: let the Long Peace soften their watch while you carve magma-conduits and breed hardened dragons.",
                "reactions": [
                    {
                        "text": "Let Fingon wear his laurel and let Finrod build white towers; every decade the Noldor believe Angband defeated buys you ten thousand silent pick-strikes beneath Ard-galen's roots. You enforce absolute border stillness from Thangorodrim, lulling Beleriand's watch-fires into rhythmic, predictable slumber while your volcanic traps mature.",
                        "next": "enc_091",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pFingolfin_Terror", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Standing quietly over your engraved granite relief-table beneath Thangorodrim, you lock the brooding-pits onto a strict two-century hardening cycle and excavate hidden volcanic reservoirs along the northern scarp—turning Fingon's bright triumph into the silent prologue of the Siege's total collapse.",
                        "next": "enc_091",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.05, ("Guile_Candor", 0.20, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("pGlaurung_Autonomy", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Watching Fingon's nimble silver-helmed riders wheel cleanly back toward Hithlum leaves one crystal lesson etched onto your steel slate: never grant Noldorin cavalry open grass again—burn the entire green plain into gasping ash before a single Elven trumpet sounds.",
                        "next": "enc_092",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Diagram Fingon's exact cavalry wheeling-arcs and bow-ranges to engineer a volcanic sudden-flame strike that denies horsemen firm ground.",
                "reactions": [
                    {
                        "text": "Cavalry require clean turf, cool air, and clear sightlines; your counter-design erases all three simultaneously. Tracing Fingon's silver pennants across the scorched field, you calibrate sluice-angles along Thangorodrim's flank so molten basalt and choking fumes will swallow Ard-galen faster than any Valinorean stallion can gallop.",
                        "next": "enc_092",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pFingolfin_Terror", -0.12),
                            ("pMelkor_Order", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Gothmog leans his smoking shoulder over your sulfur-marked elevation charts and barks a dark, grating laugh of approval: for once the despised Aulëan goldsmith's cold geometry promises more ash, terror, and screaming cavalry than every Balrog raid since the first rising of the Sun.",
                        "next": "enc_092",
                        "des": ("pGothmog_Order", 0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Refining the fluid pressures of subterranean volcanic channels demands patient deep-rock mining, sealed basalt masonry, and absolute silence along the border; you commit the next two watchful centuries to carving your hidden arteries of molten fire straight beneath the tranquil green turf of Ard-galen.",
                        "next": "enc_091",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Enter Glaurung's darkened pit alone after the retreat and forge a cool understanding between two sharp minds tired of Morgoth's blunders.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Guile_Candor", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "pGlaurung_Autonomy", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Smoke curls around Glaurung's bleeding scales as his hypnotic yellow gaze tries briefly to bend your will—and recoils from the cold Maia fire behind your eyes. You speak softly of patience, armor, and Fingon's soft silver arrows; the young dragon listens, and a quiet, formidable accord settles in the dark.",
                        "next": "enc_091",
                        "des": ("Autonomy_Fealty", 0.50, "pGlaurung_Autonomy", 0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pGlaurung_Autonomy", 0.14),
                            ("p2Glaurung_Melkor_Sauron", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Listening to Glaurung's barbed, eloquent spite confirms what Morgoth never realized: the Father of Dragons possesses an intellect far subtler than fire alone. Together you rehearse the devastating sequence that will soon shatter the Siege in one stroke of flame.",
                        "next": "enc_092",
                        "des": ("Guile_Candor", 0.45, "p2Glaurung_Melkor_Sauron", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("pGlaurung_Autonomy", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Standing face to face with Morgoth's living masterpiece chills even your steady composure: the worm is bound to malice by its very blood, whereas your own spirit still chooses its geometry. Leaving the cavern, you double your discipline over the coming centuries of silent preparation.",
                        "next": "enc_091",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pGlaurung_Autonomy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_090",
        "title": "Morgoth Pours His Essence Into Arda Marred",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Ring_Anchor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Deep inside the black basalt sanctum beneath Thangorodrim's central furnace, you witness "
            "the gravest secret of the First Age. Morgoth hunches upon his iron throne, no longer the "
            "towering colossus who straddled the seas and laughed at Tulkas beneath the primeval stars. "
            "His hands remain permanently scorched black by the stolen Silmarils, and age by age his "
            "immense Vala-spirit leaks outward—into the northern ice, into the gold and iron veins of "
            "Middle-earth, into the twisted wills of orcs, trolls, and dragons—until all Arda becomes "
            "'Morgoth's Ring.' By scattering himself across physical matter to dominate it, your master "
            "shrinks into a heavy, earth-bound tyrant terrified of wounds, yet leaves every lump of gold "
            "and mortal heart quietly attuned to dark mastery. Watching him dwindle, a breathtaking "
            "realization crystallizes inside your mind."
        ),
        "options": [
            {
                "text": "Absorb the supreme metallurgical lesson in silence: never dilute yourself across a continent when one focused vessel can concentrate sovereignty.",
                "reactions": [
                    {
                        "text": "Morgoth poured an ocean of Vala-power into the whole earth and became a prisoner of stone and fear. How infinitely cleaner, you calculate with cold awe, to focus one's anchored will inside a single supreme jewel or golden band—amplifying dominion without scattering a drop! The first shadow of the One Ring takes form behind your eyes.",
                        "next": "enc_091",
                        "des": ("Ring_Anchor", 0.55, "Order_Chaos", 0.45, 0.08, ("Autonomy_Fealty", 0.30, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("pMelkor_Fealty", 0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "You bow with immaculate courtesy before your shrunken master while silently revising every blueprint in your mind. Morgoth's reckless dispersal has ruined him for eternity—yet it has also turned Middle-earth's gold into the finest resonance-medium an Aulëan smith could ever dream of shaping.",
                        "next": "enc_091",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Yet even supreme metallurgical theory means nothing while Noldorin watch-banners still ring the northern horizon in unbroken steel. Locking that luminous ring-design deep inside your private memory for a later Age, you stride swiftly upward to oversee the final volcanic ignition beneath Ard-galen.",
                        "next": "enc_092",
                        "des": ("Domination_Mercy", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Step smoothly into the administrative vacuum of Morgoth's torpor, directing every foundry, dragon-pit, and magma-valve for the coming fire-stroke.",
                "reactions": [
                    {
                        "text": "While Morgoth broods heavily over his blackened fingers, every captain from Gothmog's lieutenants to the chief smelter begins bringing their iron tallies directly to your desk. Turning Angband's dormant fury into synchronized subterranean channels, you align the entire northern mountain-chain for one devastating night of sudden flame.",
                        "next": "enc_092",
                        "des": ("Order_Chaos", 0.50, "pMelkor_Order", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("pMelkor_Order", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Commanding Angband's deep furnaces directly fills your mind with austere, cold exhilaration: for the first time since the ancient Regency, every orc-legion, wolf-pack, dragon-pit, and basalt magma-sluice moves to one rational tempo—primed to turn Ard-galen's proud green peace into smoking ash.",
                        "next": "enc_092",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Rather than rushing the basalt sluice-valves while Morgoth broods in heavy silence, you insist upon thorough final pressure-tests across all three ash-peaks of Thangorodrim—granting yourself one last quiet season of meticulous inspection before shattering four centuries of Elven siege.",
                        "next": "enc_091",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pMelkor_Order", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Draw subtly upon the Morgoth-element saturating Angband's black gold and basalt, testing how readily Arda Marred obeys your voice.",
                "reactions": [
                    {
                        "text": "Resting your bare fingers upon a cold ingot of northern gold, you whisper a single low chord—and the tainted metal sings back instantaneously, trembling with Morgoth's scattered malice! Even should your master ever fall beyond the Door of Night, the very matter of Middle-earth will remain tuned to your dark craft.",
                        "next": "enc_091",
                        "des": ("Morgoth_Echo", 0.50, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Channeling that pervasive shadow-current accelerates Angband's deep subterranean magma-pumps far beyond anything bare Aulëan masonry could ever sustain—turning the dark fractured veins of Thangorodrim into a single living furnace poised to spill blinding white fire across the unsuspecting grass of Ard-galen.",
                        "next": "enc_092",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The acrid, metallic taste of Morgoth's corruption saturating pure northern gold briefly revolts the ancient Aulëan smith still lingering inside your marrow—yet you refuse to abandon a resonance so undeniably effective as you finalize your last centuries of quiet underground preparation.",
                        "next": "enc_091",
                        "des": ("pAule_Craft", 0.40, "Morgoth_Echo", 0.35, 0.04, ("Order_Chaos", 0.15, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("pAule_Craft", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Gaze steadily at the three Silmarils burning inside Morgoth's heavy Iron Crown, weighing how obsession reduces a cosmic Vala to a miser.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.10, "FairForm_Terror", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Morgoth_Echo", "Less Than or Equal To", 0.55, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "The hallowed jewels of Fëanor blister Morgoth's brow without dimming by a spark, yet he dare not remove the crushing crown for a single hour. Looking upon his cramped, suspicious misery, you swear privately never to become a slave to mere possession—your mastery will serve coherent empire, never spiteful hoarding.",
                        "next": "enc_091",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("pAule_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Even the blinding purity of Varda's light imprisoned inside that iron circlet cannot turn you back toward Valinor's gentle submission; instead it clarifies the gulf between Morgoth's madness and your own disciplined ascent as the Siege nears its violent climax.",
                        "next": "enc_092",
                        "des": ("FairForm_Terror", 0.40, "pFeanor_Craft", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pFeanor_Craft", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "For one hushed, timeless heartbeat the reflected starlight of the imprisoned Silmarils touches your pale cheek like a distant echo of the Timeless Halls—a fleeting, piercing regret swiftly locked away behind cold iron duty as you step into the preparation galleries.",
                        "next": "enc_091",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.12),
                            ("p2Aule_Manwe_Sauron", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_091",
        "title": "Four Hundred Years of Quiet Preparation",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Four hundred and fifty-five years of the Sun have turned since Fingolfin's banners first "
            "gleamed beside Lake Mithrim. Across the green leagues of Ard-galen, mortal generations of "
            "the Edain have grown gray and died in Dor-lómin and Ladros, while immortal Noldorin princes "
            "begin speaking of the Long Siege as an eternal wall of the world. Beneath their confident "
            "patrol-roads, however, your four centuries of silent architecture stand complete. Miles of "
            "basalt-lined magma-sluices now join the deepest volcanic chambers under Thangorodrim to "
            "concealed northern vents; Glaurung rests full-grown behind the Iron Gate, his belly-scales "
            "hardened to impenetrable bronze; Gothmog's Balrogs and ten disciplined legions of orc-spears "
            "wait without a single torch lit. Only your final sign-off separates the Long Peace from a "
            "single winter night of liquid flame."
        ),
        "options": [
            {
                "text": "Conduct a final meticulous audit of every volcanic sluice-valve, wind-chart, and legion timetable so no Elven beacon gets an hour's warning.",
                "reactions": [
                    {
                        "text": "With ivory calipers and soot-blackened parchment you walk six leagues of dark basalt galleries, verifying every counterweight, pressure-plug, and smoke-chimney personally. Not a single tremor leaks early onto the plain above; when you step into the central control-arch, four centuries of flawless patience stand balanced on one iron pin.",
                        "next": "enc_092",
                        "des": ("Order_Chaos", 0.55, "Craft_Sorcery", 0.45, 0.08, ("Autonomy_Fealty", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pMelkor_Order", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Your relentless precision silences even Gothmog's restless captains as the last iron sluice-pins click home in eerie quiet. Above your vaulted ceiling, Fingolfin's watchmen gaze across tranquil winter snow—utterly unaware that the mountain beneath their eyes has become a loaded forge.",
                        "next": "enc_092",
                        "des": ("Guile_Candor", 0.45, "pMelkor_Order", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("pFingolfin_Terror", 0.08),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Checking the final bronze pressure-gauge against the low subterranean tremor of Thangorodrim's deep roots fills you with quiet, austere satisfaction: neither patient Aulë nor raging Morgoth could ever have choreographed an avalanche of liquid fire with cleaner, more devastating mathematics.",
                        "next": "enc_092",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stand beside Gothmog and full-grown Glaurung inside the staging-vault, welding Balrog whips, dragon fire, and orc-hordes into one hammer.",
                "reactions": [
                    {
                        "text": "Beneath the vast bronze doors, Glaurung coils like a mountain of gleaming heated scales while Gothmog's flame-whips crackle in disciplined unison along the flanks. Setting aside old rivalries for one devastating hour, you align three distinct terrors into a single unstoppable wave poised behind the magma-burst.",
                        "next": "enc_092",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("pGlaurung_Autonomy", 0.10),
                        ],
                    },
                    {
                        "text": "Full-grown Glaurung dips his immense horned skull in grim, intelligent acknowledgment of your battle-order—iron-plated, patient, and far deadlier than any host loosed since the First War. Beside him, Gothmog raises his black flame-axe as the subterranean rumble swells to ignition pitch.",
                        "next": "enc_092",
                        "des": ("p2Glaurung_Melkor_Sauron", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("pGlaurung_Autonomy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Standing inside the choking yellow sulfur glare beside whip-bearing Balrogs and coiled fire-drakes, you steel your cold Maia spirit against every remnant of pity: only sudden, total volcanic rupture will ever shatter four proud centuries of Noldorin vigilance across Beleriand.",
                        "next": "enc_092",
                        "des": ("FairForm_Terror", -0.45, "pFingolfin_Terror", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("pFingolfin_Terror", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch final coded commands to your ensnared thrall-agents in Dorthonion and Tol Sirion so confusion strikes behind the Elven lines.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.05, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.25, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Through Thuringwethil's silent night-wings and thin mental tugs upon long-implanted hooks, your hidden signals wake across Dorthonion's watchtowers and the misty bridges of Sirion. Watch-horns will jam, beacon-wood will lie soaked in rain, and panic will bloom behind Angrod's back the instant Thangorodrim opens.",
                        "next": "enc_092",
                        "des": ("Guile_Candor", 0.55, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pUngoliant_Anchor", 0.12),
                            ("pFinrod_Craft", -0.10),
                            ("p2Finrod_Melian_Sauron", -0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Triggering your silent sleeper-mesh proves that espionage and volcanic fire belong to one unified symphony: before the first drop of lava cools on Ard-galen, Tol Sirion's own garrison will already be reeling from whispered terror within its walls.",
                        "next": "enc_092",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", 0.45, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "One brave, scarred Noldorin thrall upon Hithlum's cold rampart breaks free of your quiet whisper at the final breath and lunges forward to light a warning pitch-torch—too late by a single heartbeat, as the dark ground already begins splitting beneath his boots.",
                        "next": "enc_092",
                        "des": ("pFingolfin_Terror", 0.40, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pFingolfin_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_092",
        "title": "Igniting the Rivers of Flame Beneath Ard-galen",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "A starless winter night settles dead and still over the broad green plain of Ard-galen; no "
            "breeze ruffles Fingolfin's watch-fires in Hithlum or Angrod's cold stone beacons upon the "
            "pine-slopes of Dorthonion. Inside the scorching bronze control-gallery of Thangorodrim you "
            "raise your iron rod and release the master counterweight. Instantly four centuries of pent "
            "magma scream upward through your carved conduits and burst from the three peaks in blinding "
            "rivers of white-gold fire. Faster than Balrog or Elven stallion, liquid flame roars down "
            "across the frozen grass, devouring the green plain forever into Anfauglith, the Gasping Dust. "
            "Through the choking crimson glare, armored Glaurung glides out of the Iron Gate with Gothmog's "
            "Balrogs marching behind his burning wake—and the Dagor Bragollach, the Battle of Sudden "
            "Flame, shatters the Long Siege in a single thunderous hour."
        ),
        "options": [
            {
                "text": "Open the central magma-channels at full torrent to scour Ard-galen bare and sever Hithlum cleanly from Maedhros's eastern marches.",
                "reactions": [
                    {
                        "text": "White-hot basalt cascades down the scarp in three calibrated rivers that turn twenty leagues of turf into boiling ash before Hithlum's horns can finish a single warning blast. Fingolfin's western fortresses are cut off in blinding smoke as the Battle of Sudden Flame engulfs northern Beleriand.",
                        "next": "enc_093",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_07_bragollach"],
                        "deactivate_spools": ["spool_06_long_siege"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pFingolfin_Terror", -0.14),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "The sheer architectural perfection of the sudden volcanic breach leaves even diminished Morgoth laughing darkly upon his black iron throne: four hundred watchful years of Noldorin siege-craft have evaporated in less than an hour beneath your synchronized rivers of white-hot fire.",
                        "next": "enc_093",
                        "des": ("Craft_Sorcery", 0.45, "pMelkor_Order", 0.40, 0.05, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_07_bragollach"],
                        "deactivate_spools": ["spool_06_long_siege"],
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pFingolfin_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Poisonous black sulfur fumes billow southward past Dorthonion's blazing pine-ridges as the lush northern grass dies forever into Anfauglith, the Gasping Dust—carving a permanent fiery scar across Arda's face that even your cold surveyor's gaze recognizes can never be unmade.",
                        "next": "enc_093",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_07_bragollach"],
                        "deactivate_spools": ["spool_06_long_siege"],
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("pAule_Mercy", 0.10),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Ride forth behind the rolling curtain of smoke and dragon-fire at the head of your wolf-captains, eyeing Minas Tirith on Tol Sirion.",
                "reactions": [
                    {
                        "text": "Clad in dark burnished steel with cold shadow streaming from your shoulders, you spur your great wolf-guard straight into the glowing wake behind Glaurung's coils. Let Gothmog hammer the eastern gap; your own gaze is locked southward upon the white river-tower of Finrod Felagund guarding the Pass of Sirion.",
                        "next": "enc_093",
                        "des": ("Autonomy_Fealty", 0.50, "FairForm_Terror", -0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_07_bragollach"],
                        "deactivate_spools": ["spool_06_long_siege"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pFinrod_Craft", -0.12),
                            ("p2Finrod_Melian_Sauron", -0.10),
                            ("Domination_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Beside your flanking wolf-packs and iron-helmed riders, Glaurung's roaring fiery breath rolls like an unstoppable tide across the broken northern lines of Dorthonion while terrified scouts scatter toward the Fens of Serech—opening the highway directly toward Tol Sirion's gleaming white spire.",
                        "next": "enc_093",
                        "des": ("pGlaurung_Autonomy", 0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_07_bragollach"],
                        "deactivate_spools": ["spool_06_long_siege"],
                        "effects": [
                            ("pGlaurung_Autonomy", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Galloping swiftly over steaming black slag where green grass stood scarcely an hour before, you cast Angband's long defensive patience aside forever—riding straight into the blood-red winter storm of Dagor Bragollach as Gorthaur the Cruel in undisputed field command.",
                        "next": "enc_093",
                        "des": ("Domination_Mercy", 0.50, "pGothmog_Terror", -0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_07_bragollach"],
                        "deactivate_spools": ["spool_06_long_siege"],
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("pGothmog_Terror", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("pMelkor_Fealty", -0.08),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the high iron parapet for one measured breath as the valley ignites, charting which Noldorin houses stand steady and which shatter first.",
                "reactions": [
                    {
                        "text": "Through blinding orange glare you watch with surgical calm as Dorthonion's northern slopes buckle under Glaurung's weight while Fingolfin's western ridges stubbornly refuse to break. Every cracked standard and panicked retreat stamps itself onto your ledger—guiding your next decisive strike as the Battle of Sudden Flame unfolds.",
                        "next": "enc_093",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.45, 0.08, ("Domination_Mercy", 0.15, -0.30)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_07_bragollach"],
                        "deactivate_spools": ["spool_06_long_siege"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pFingolfin_Terror", -0.08),
                            ("pMelkor_Order", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Seeing Finrod's swift banners ride north from Nargothrond to aid his beleaguered brothers in Dorthonion catches your sharp gaze immediately: the Lord of Nargothrond has stepped into the open plain, and Tol Sirion will soon lie within reach.",
                        "next": "enc_093",
                        "des": ("pFinrod_Craft", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_07_bragollach"],
                        "deactivate_spools": ["spool_06_long_siege"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pFinrod_Craft", 0.08),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "High above the screaming, smoke-choked plain, a solitary spark of ancient Mairon watches Beleriand's green meadows vanish into glowing cinder with icy, austere detachment—knowing well that once rivers of flame are loosed, only iron order can govern what survives the fire.",
                        "next": "enc_093",
                        "des": ("FairForm_Terror", 0.40, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_07_bragollach"],
                        "deactivate_spools": ["spool_06_long_siege"],
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_06_encounters(start_index: int = 77) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_06_long_siege",
        specs=SPOOL_06_SPECS,
        start_creation_index=start_index,
        act_num=6,
    )


