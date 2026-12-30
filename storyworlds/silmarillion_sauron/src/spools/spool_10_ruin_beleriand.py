#!/usr/bin/env python3
"""Spool 10 · Act X · The Ruin of Beleriand & The War of Wrath (enc_140 .. enc_154).
3-lane braided diamond DAG (15 scenes, 53 options, 159 reactions, 100% reachable from enc_140)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_10_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_140",
        "title": "Húrin Released — The Nauglamír Brought to Menegroth",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.98, "Autonomy_Fealty", "Greater Than or Equal To", -0.98),
        "prose": (
            "After twenty-eight winters chained to the stone chair atop Thangorodrim, Húrin Thalion walks "
            "free — bent, white-bearded, and hollowed by everything Morgoth forced his mortal eyes to witness. "
            "From your watch-tower on the northern eaves of Taur-nu-Fuin, you follow his staggering course "
            "through ravens and shadow-wolves. Morgoth delights in releasing a broken father purely for spite, "
            "yet your cold architect's mind reads the finer cascade already in motion. First Húrin halts "
            "beneath the silent walls of Crissaegrim and cries Turgon's name aloud to the empty cliffs; next "
            "he descends into ruined Nargothrond, slays the petty-dwarf Mîm, and lifts out the Nauglamír, "
            "the golden Necklace of the Dwarves. Now he carries that gleaming venom straight toward the "
            "bridged gates of Menegroth, where King Thingol guards the Silmaril."
        ),
        "options": [
            {
                "text": "Shadow Húrin's final march into Menegroth and seed bitter covetousness among the smiths of Nogrod summoned to clasp the Silmaril.",
                "reactions": [
                    {
                        "text": "Your whispered half-truths travel eastward along the Dwarf-road faster than any raven. When Thingol summons the artisans of Nogrod to set Beren's Silmaril inside Finrod's golden collar, their ancient reverence for craft has already curdled into wounded pride, priming the Thousand Caves for an explosion that costs Angband not a single Orc.",
                        "next": "enc_141",
                        "des": ("Guile_Candor", 0.50, "pThingol_Guile", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pThingol_Guile", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "You study the slow corrosion of Thingol's court with clinical detachment as Húrin hurls the gleaming collar onto the king's flagstones. Watching proud lords ruin themselves over a single crafted jewel confirms what Aulë's workshops never taught: desire binds sharper than iron chains when the alloy is rightly chosen.",
                        "next": "enc_141",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.08, ("Order_Chaos", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pFinrod_Craft", -0.08),
                            ("pThingol_Guile", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Yet Melian's silver voice speaks softly through the hall, clearing the dark mist from Húrin's eyes before he departs toward the western sea. Even as the Nauglamír remains behind to poison Thingol's treasury, you mark how swiftly your Maia peer sensed Angband's taint upon the mortal's shoulders.",
                        "next": "enc_142",
                        "des": ("pMelian_Fair", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.12),
                            ("pMelian_Order", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Fix your unblinking scrutiny upon the silver borders of Doriath, measuring where Melian's living veil thins beneath Húrin's passing.",
                "reactions": [
                    {
                        "text": "Across forty leagues of darkening beechwood, you feel Melian's enchantment shudder the instant Húrin crosses the Esgalduin bearing Morgoth's long shadow. For decades her Girdle turned every werewolf and Orc aside in helpless confusion; tonight, for the first time, its harmonic lattice reveals a hairline seam tied wholly to Thingol's survival.",
                        "next": "enc_142",
                        "des": ("Order_Chaos", 0.45, "pMelian_Order", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelian_Order", 0.12),
                            ("pMelian_Fair", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "You chart every ripple of Melian's distress like a surveyor testing an enemy dam before floodwater rises. Morgoth would hurl ten legions against her trees in blind spite; you wait quietly for grief and arrogance inside Menegroth to unfasten the wall from within without wasting a single iron spear.",
                        "next": "enc_142",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "While listening along the border-mists, your spies catch sharper tidings from the Dwarven caravans converging on Menegroth's bridge: gold from Nargothrond and starlight from Angband's crown are about to meet under one stubborn king's roof, ensuring blood will stain the Thousand Caves before autumn closes.",
                        "next": "enc_141",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pThingol_Guile", 0.10),
                            ("pMelkor_Fealty", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Ignore Doriath's petty gold and rush winged scouts toward the Crissaegrim cliffs where Húrin shouted Turgon's hidden name aloud.",
                "reactions": [
                    {
                        "text": "Morgoth laughs at Thingol's coming folly, yet you recognize the far richer prize Húrin just dropped into the wind: the Encircling Mountains shelter Gondolin, last undefeated stronghold of the Noldor. Within three nights your black-feathered spies and lean hill-orcs ring the outer valleys, waiting for a single careless elf to step beyond the peaks.",
                        "next": "enc_143",
                        "des": ("Order_Chaos", 0.45, "pFingolfin_Terror", -0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pFingolfin_Terror", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Your scouts climb the wind-scoured scree below Thorondor's eyries under grey cloud, mapping the dry river-gullies where Gondolin's secret watch-fires never betray themselves. Gothmog mocks your quiet mountain-cordons as coward's work, yet your traps already close around the black-clad smith who rides out against Turgon's own law.",
                        "next": "enc_143",
                        "des": ("pGothmog_Order", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Even as your patrols tighten their net along the northern Echoriath, a trembling silver resonance echoes up from Doriath's woods — warning you that the Girdle of Melian itself is nearing collapse, leaving both hidden realms exposed to Angband's design in the same dark decade.",
                        "next": "enc_142",
                        "des": ("Morgoth_Echo", 0.40, "pMelian_Fair", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pMelian_Fair", -0.08),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Contemplate the Nauglamír from afar as an artifact of Aulëan craft, studying how Dwarven gold and Silmaril-fire snare immortal minds.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.25, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Neither sword nor dragon undoes Menegroth; an exquisite clasp of beaten gold carrying captured light does the work cleanly. Sitting beside cold parchment in Taur-nu-Fuin, you sketch the geometric principle behind that obsession — understanding at last how small, peerless ornaments can turn the proudest rulers in Middle-earth into willing instruments.",
                        "next": "enc_141",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.45, 0.12, ("Domination_Mercy", 0.15, -0.20)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pAule_Craft", 0.06),
                        ],
                    },
                    {
                        "text": "Your smith's eye sees straight past Húrin's grief to the rarer ore waiting beneath the Encircling Mountains, where Gondolin's master metalworkers hoard secrets inherited from Tirion itself. You dispatch silent hunting-packs to intercept any smith wandering beyond Turgon's guarded ridge.",
                        "next": "enc_143",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Remembering how Finrod Felagund once prized the Dwarves' gift before dying in your own dungeon at Tol-in-Gaurhoth, a cold stillness crosses your mind. Even Melian's gentle wisdom cannot save a kingdom whose king confuses possession with stewardship — an austere lesson you file away in silence.",
                        "next": "enc_142",
                        "des": ("Domination_Mercy", -0.45, "pFinrod_Craft", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pFinrod_Craft", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_141",
        "title": "Murder in the Thousand Caves — Thingol Falls to Nogrod's Smiths",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.98, "Order_Chaos", "Greater Than or Equal To", -0.98),
        "prose": (
            "Deep beneath the carved stone beeches of Menegroth, pride achieves in one torchlit hour what "
            "six centuries of Angband's armies could never force. When the master smiths of Nogrod finish "
            "setting the Silmaril into the golden weave of the Nauglamír, they demand the heirloom back "
            "as rightful payment from King Thingol. Blinded by the jewel's unbearable fire, the Grey-elven "
            "king mocks Aulë's children as stunted folk unworthy to touch Fëanor's light — and the Dwarves "
            "cut him down where he stands, dying with his eyes fixed upon the blazing gem. Though Beren "
            "and the Green-elves ambush the fleeing smiths at Sarn Athrad and reclaim the collar for "
            "Lúthien and Dior, the ancient fellowship between Elf and Dwarf lies shattered beyond mending."
        ),
        "options": [
            {
                "text": "Feed sharp, verifiable rumors across Ossiriand and Himring so the Sons of Fëanor learn Dior now wears their father's Silmaril openly.",
                "reactions": [
                    {
                        "text": "You need not forge a single lie; raw truth is deadlier when placed in Fëanorian ears. Within weeks, word reaches Celegorm and Curufin that Beren's son holds the blazing gem in unguarded Menegroth. Their terrible Oath wakes like a starved wolf, driving Elf against Elf while Angband's iron gates remain calmly barred.",
                        "next": "enc_144",
                        "des": ("Guile_Candor", 0.50, "pFeanor_Craft", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Watching the seven brothers sharpen swords meant for Morgoth against Thingol's own grandson fills you with cold architectural vindication. Unruly passions bound by reckless oaths always self-destruct; you record the exact leverage of Fëanor's pride, knowing how easily such hunger bends to an unseen hand.",
                        "next": "enc_144",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pThingol_Guile", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "While your unseen messengers inflame the eastern Noldor along the Dwarf-road, a sharper dispatch arrives by black-feathered raven from your mountain-wardens beside the northern Sirion: a lone dark-armored smith from Gondolin has wandered past Turgon's watch-stones, offering Angband a far swifter strategic prize than Doriath's bleeding woodland ruins.",
                        "next": "enc_145",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pFingolfin_Terror", -0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Seize the chaos following Thingol's murder to push disciplined survey-teams across the unguarded Sirion toward Gondolin's mountain-ring.",
                "reactions": [
                    {
                        "text": "With Doriath's march-wardens recalled in panic to Menegroth, the crossings of the upper Sirion stand wide open for the first time in an Age. Your silent surveyors triangulate every eagle-patrol and hidden cleft in the Encircling Mountains, laying the exact groundwork to expose Turgon's secret realm.",
                        "next": "enc_145",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pFingolfin_Terror", -0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog demands immediate fire-raids across the broken borders of Doriath, yet you outmaneuver him at Morgoth's slate table: let the Elves finish Doriath themselves while your disciplined reconnaissance secures the mountain passes around the last intact Noldorin citadel in Beleriand.",
                        "next": "enc_145",
                        "des": ("pGothmog_Order", 0.45, "pMelkor_Order", 0.40, 0.08, ("Guile_Candor", 0.20, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "As your lean patrols skim the frosted, ruined eaves of Region, the piercing howl of Fëanorian war-horns already echoes across the frozen winter marshes — pulling your cold attention swiftly southward to watch Celegorm, Curufin, and Maedhros descend upon Menegroth's bare, defenseless stone halls.",
                        "next": "enc_144",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("pFeanor_Craft", 0.08),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send a veiled, courteous observer among the beaten survivors of Nogrod, studying how Aulë's stubborn Dwarves endure treachery and gold-lust.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.20, "FairForm_Terror", "Greater Than or Equal To", -0.30),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.25, "pAule_Craft", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "Walking in the unassuming grey hood of a wandering mineral-trader, you hear the survivors of Nogrod swear undying bitterness against all Elven crowns. You note the granite hardness Aulë forged into their spirits: terror cannot break them, yet wound their honor or offer peerless gold and their wrath burns hotter than magma.",
                        "next": "enc_144",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pAule_Craft", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "In smoky subterranean ale-halls beneath the Blue Mountains, grieving Dwarven smiths speak half-drunkenly of ancient stone-delvings far older than Menegroth — and let slip quiet rumors of a solitary black-forging Elf-smith who once traded rare meteoric iron along the misty northern valleys bordering hidden Gondolin.",
                        "next": "enc_145",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Witnessing Aulë's stubborn children cut down upon the bloodstained stones of Sarn Athrad wakes an unexpectedly bleak, austere recognition inside your chest: both Elves and Dwarves are exquisite living instruments continually wasted in petty, destructive feuds simply because no single unified hand governs their craft and law.",
                        "next": "enc_144",
                        "des": ("Domination_Mercy", -0.40, "pAule_Mercy", -0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_142",
        "title": "The Girdle of Melian Unravels — Your Maia Peer Departs",
        "acceptability": make_gate_and("pMelian_Fair", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.98),
        "prose": (
            "The moment Thingol's blood cools upon Menegroth's paved floor, a vast, wordless sigh sweeps "
            "across the forests of Neldoreth and Region. Standing high upon the black crags of Ered "
            "Gorgoroth, you feel the invisible maze of Melian's Girdle unwind strand by luminous strand "
            "until nothing remains between Angband and the Thousand Caves save mortal bark and winter mist. "
            "Melian herself turns her tearless gaze from Middle-earth and walks westward toward the Havens "
            "and the quiet gardens of Lórien beyond the Sea. Among all the lesser spirits who entered Time, "
            "she alone matched your subtlety without bowing to Morgoth's iron. Now she abandons the eastern "
            "shores entirely — leaving you the sole great Maia architect still standing upon this continent."
        ),
        "options": [
            {
                "text": "Trace the dying geometry of Melian's unraveling ward before its final resonance fades, capturing its architecture for your own engines and citadels.",
                "reactions": [
                    {
                        "text": "With breathless focus you record how Melian anchored an entire woodland perimeter without raising a single stone wall: layered perception-bends, acoustic loops, and quiet spatial dread woven straight into living soil. Her departure hands you a masterwork textbook of boundary-craft that you immediately adapt to Angband's coming siege-works.",
                        "next": "enc_146",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pMelian_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Where Melian used gentle song to turn wanderers softly aside, you invert every harmonic node into suffocating terror and disorientation. Even as her silver light vanishes westward over the sea, your dark counter-geometry already shapes the iron siege-beasts hammering beneath Thangorodrim.",
                        "next": "enc_146",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pMelian_Fair", -0.10),
                        ],
                    },
                    {
                        "text": "Once the final silver strand of Doriath's veil dissolves into winter air, your unobstructed long-sight sweeps cleanly westward across the bare Sirion basin straight toward the sunlit stone ring of the Encircling Mountains, catching subtle white smoke-plumes where Gondolin's concealed high foundries breathe.",
                        "next": "enc_145",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pFingolfin_Terror", -0.08),
                            ("pMelian_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Sweep your shadow-scouts across the newly unshielded Sirion valley to lock onto Gondolin's secret mountain coordinates.",
                "reactions": [
                    {
                        "text": "For five hundred years Melian's silver screen muddied every bird, spy, and wind-current crossing central Beleriand. With her gone, your triangulation beacons lock instantaneously across the barren valleys, pinning Turgon's hidden plain inside a shrinking iron compass that Angband's captives are about to crack open.",
                        "next": "enc_145",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "You report the collapse of Doriath's shield to Morgoth with immaculate, unadorned precision — letting him believe his own curse on Húrin achieved everything, while reserving the finer intelligence about Gondolin's mountain passes strictly for your own war-ledger.",
                        "next": "enc_145",
                        "des": ("Autonomy_Fealty", 0.50, "pMelkor_Fealty", 0.35, 0.08, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog hears Doriath's Girdle has failed and immediately howls through Angband's galleries for crude bronze rams and fire-drakes; seeing the grand northern siege approaching, you descend swiftly into the deep volcanic foundries to ensure your calculated iron engines — not Balrog folly — govern the coming assault.",
                        "next": "enc_146",
                        "des": ("pGothmog_Order", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stand alone atop the dark crag and offer Melian an austere, wordless farewell — reckoning what binding oneself to mortal love costs an immortal spirit.",
                "reactions": [
                    {
                        "text": "Melian gave her fëa to flesh, bore a daughter who humiliated you in your own wolf-tower, and poured centuries into one fragile marriage — only to lose king, child, and forest in one bitter season. You turn back toward Angband hardened by proof that love is merely a structural flaw inside immortal power.",
                        "next": "enc_146",
                        "des": ("Domination_Mercy", 0.45, "pLuthien_Mercy", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pLuthien_Mercy", 0.10),
                            ("pMelian_Fair", -0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Yet even through cold pride, a strange solitude settles over your shoulders. Melian was the last spirit on these shores who remembered the Timeless Halls before iron and ash; with her back turned to Middle-earth, no peer remains to witness what Mairon becomes.",
                        "next": "enc_145",
                        "des": ("FairForm_Terror", 0.45, "pMelian_Fair", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Fair", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "You bow once toward the dimming western horizon, then sweep your cloak around you and descend to the slate war-tables: if the Valar's finest herald of mercy walks away from broken Beleriand, then only your unyielding design stands between these lands and endless chaos.",
                        "next": "enc_146",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelian_Order", 0.10),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Project one clear, unmasked phrase across the dusk in the silver tongue of Valinor, testing whether Melian turns her eyes back toward Mairon.",
                "vis": make_metric_gate("FairForm_Terror", 0.15, "pMelian_Fair", 0.20, 0.85, "Domination_Mercy", "Less Than or Equal To", 0.45),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Morgoth_Echo", "Less Than or Equal To", 0.50),
                "reactions": [
                    {
                        "text": "For half a breath across thirty leagues of autumn wind, Melian pauses on the road to the sea and answers without anger: 'Order without pity is only Morgoth's forge cooled to grey stone, Mairon.' Her compassion cuts deeper than any spear, leaving a quiet fracture inside your cold resolve.",
                        "next": "enc_145",
                        "des": ("pMelian_Fair", 0.50, "Domination_Mercy", -0.45, 0.14, ("Morgoth_Echo", -0.10, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pMelian_Fair", 0.14),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("pAule_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Her brief glance backward registers not hatred, only profound sorrow for Aulë's lost pupil — and even while she grieves for you, her pause exposes the exact ley-lines by which her ward once sheltered Menegroth from northern scrying.",
                        "next": "enc_146",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "No voice returns through the gathering mist — only the hollow rush of cold wind through dead beech leaves. Stung by her silence, you seal away the memory of Valinor's speech and turn decisively toward the iron furnaces of the North.",
                        "next": "enc_146",
                        "des": ("Autonomy_Fealty", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("pMelian_Fair", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_143",
        "title": "Maeglin Captured Beyond the Encircling Mountains",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.98, "Guile_Candor", "Greater Than or Equal To", -0.98),
        "prose": (
            "Defying King Turgon's sternest law, Maeglin — son of Eöl the Dark Elf and master of Gondolin's "
            "ore-wrights — ventures outside the Encircling Mountains hunting seams of black meteoric metal. "
            "Your mountain-scouts drop from the grey scree like iron hooks, binding his wrists before he can "
            "raise a horn, and haul him into Angband's outer galleries. Before Morgoth can crush the Elf's "
            "mind into gibbering slag, you step into the lamplit stone chamber yourself. Maeglin glares up "
            "with cold, proud eyes that betray no fear of steel — yet beneath his fierce craft-pride you read "
            "two festering wounds: venomous envy of the mortal Tuor, and a suffocating, forbidden hunger for "
            "his cousin Idril Celebrindal. Here stands a lock that needs no rack — only the right promise."
        ),
        "options": [
            {
                "text": "Dismiss the Orc-torturers and speak to Maeglin smith-to-smith, offering him lordship of Gondolin's mines and Idril's hand as Morgoth's vassal.",
                "reactions": [
                    {
                        "text": "Your refined Aulëan poise dismantles Maeglin's guard faster than any scourge. Speaking calmly of alloy-craft, wasted talent beneath Turgon's sentimental court, and a vassal-throne where Idril belongs to him alone, you watch the Elf's hatred crystallize into cold treason — delivering Gondolin's hidden passes straight into your war-ledger.",
                        "next": "enc_146",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pFingolfin_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Maeglin bargains bitterly over steel and titles before yielding, yet you secretly despise how cheaply a master smith sells five hundred years of clean masonry for one woman's face. Still, his schematics of the Encircling cliffs immediately feed your foundry plans for climbing iron siege-engines.",
                        "next": "enc_146",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pAule_Craft", 0.06),
                        ],
                    },
                    {
                        "text": "While securing Maeglin's oath of betrayal, you also glean his hushed tidings from south of the rivers: Doriath stands bare without Melian, and the Sons of Fëanor are already gathering on the winter roads to tear Menegroth apart for the Silmaril.",
                        "next": "enc_144",
                        "des": ("pFeanor_Craft", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pFeanor_Craft", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Deliver Maeglin straight to Morgoth's dreadful throne to break under the Shadow while you ride south to steer the Fëanorian storm over Doriath.",
                "reactions": [
                    {
                        "text": "Morgoth's scorching gaze cracks Maeglin's courage within an hour, sending the traitor back to Gondolin pale and smiling behind iron promises. Free from Angband's stifling court, you ride southward through freezing mist to ensure the Second Kinslaying drains Noldorin blood completely before the northern campaign opens.",
                        "next": "enc_144",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("pFeanor_Craft", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Allowing Morgoth to claim full credit for turning Maeglin buys you unchallenged autonomy in Beleriand's southern theater. Watching Fëanor's sons march into snowbound Doriath confirms how effortlessly divided princes dismantle their own shields when you leave Morgoth to roar in the North.",
                        "next": "enc_144",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("pThingol_Guile", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Before your dark mount even reaches the southern river-passes, Morgoth's resounding iron horn summons you back beneath Thangorodrim's foundries: Maeglin's broken confessions have revealed seven steep mountain gates of stone and steel that brute Orc-mobs can never breach without heavy iron-clad siege-engines forged by your own hand.",
                        "next": "enc_146",
                        "des": ("pMelkor_Order", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelkor_Order", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Order", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Weave a fine hairline of shadow-resonance into Maeglin's pride before releasing him, testing whether a distant mind can be tethered cleanly across leagues.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.35, "Guile_Candor", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Without scarring Maeglin's skin, you press a cold sliver of your own will into the black galvorn clasp at his throat. As he returns unseen to Gondolin, every tremor of his jealousy vibrates faintly back to your forge — a living proof-of-concept for remote dominion through forged metal.",
                        "next": "enc_146",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.45, 0.12, ("Craft_Sorcery", 0.10, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "The tether holds cleanly even across the stone ring of the Echoriath, confirming that Maeglin will never confess his treason to Turgon even in terror. Armed with his whispered timetable, you descend to Angband's deep anvils to forge the great iron serpents.",
                        "next": "enc_146",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", -0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Through the cold metal tether humming inside Maeglin's returning thoughts, you catch sharp, jagged echoes of frantic tidings breaking across Turgon's high council: Menegroth is already burning beneath Fëanorian torches, drawing your watchful gaze south across the frosted plains to witness the Second Kinslaying unfold.",
                        "next": "enc_144",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("p2Melian_Thingol_Feanor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_144",
        "title": "The Second Kinslaying — Sons of Fëanor Break Doriath",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.98, "Domination_Mercy", "Greater Than or Equal To", -0.98),
        "prose": (
            "Midwinter snow turns bright scarlet along the frozen banks of the Esgalduin. Summoned by "
            "their unbreakable Oath, the surviving Sons of Fëanor fall upon Menegroth in dead winter to "
            "wrest the Silmaril from Dior, heir of Beren and Lúthien. From a bare ridge screened in grey "
            "frost, you watch Firstborn steel hack down Firstborn beneath the shattered silver arches of "
            "the Thousand Caves. Celegorm, Curufin, and Caranthir die beside Dior and Queen Nimloth; "
            "cruel servants leave Dior's twin boys Eluréd and Elurín to starve in the freezing woods; "
            "and young Elwing slips away down the river with the Silmaril clutched to her breast. Not a "
            "single blade from Angband had to enter the forest to erase Elu Thingol's ancient kingdom."
        ),
        "options": [
            {
                "text": "Leave Doriath's freezing ashes behind and concentrate Angband's full strategic strength northward for the decisive storming of Gondolin.",
                "reactions": [
                    {
                        "text": "Doriath is finished, three of Fëanor's sons lie dead in the snow, and Maedhros's heart is poisoned with guilt for leaving Dior's children to the frost. You waste not one hour gloating over corpses; turning northward, you align every iron dragon and Balrog company for the final strike against Turgon's white walls.",
                        "next": "enc_147",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pFeanor_Craft", -0.10),
                            ("pMelkor_Order", 0.12),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your cold dispatch to Angband notes how neatly Elven pride halved Morgoth's remaining foes at zero cost. Gothmog sneers at your bloodless diplomacy, yet even the Lord of Balrogs marches northward under the precise campaign schedule laid out in your black-inked dispatches.",
                        "next": "enc_147",
                        "des": ("pGothmog_Order", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Yet your scouts on the southern ridge catch a troubling detail before turning north: survivors of Menegroth are not scattering blindly into the wilds, but streaming down the Sirion toward the sea — a refuge that Gondolin's own fugitives might soon seek if Turgon's secret tunnels remain unsealed.",
                        "next": "enc_148",
                        "des": ("FairForm_Terror", 0.40, "Guile_Candor", 0.45, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pFingolfin_Terror", -0.06),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Send silent trackers down the frozen Sirion to mark where Elwing and Doriath's shattered remnant gather beside the coastal marshes.",
                "reactions": [
                    {
                        "text": "While Morgoth celebrates Menegroth's ruin with drunken thunder, your lean scouts shadow Elwing's ragged column all the way to the reedy Mouths of Sirion. Marking that coastal haven now gives you clear eyes upon the southern mountain passes where Gondolin's own refugees will soon flee.",
                        "next": "enc_148",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pLuthien_Mercy", 0.08),
                            ("pFeanor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "You order your trackers not to strike Elwing's palisade — merely to count every boat, watch-fire, and star-bright gleam of the Silmaril. Leaving that jewel visible near the sea guarantees Maedhros and Maglor will tear Beleriand open a third time whenever your designs require distraction.",
                        "next": "enc_148",
                        "des": ("Domination_Mercy", 0.45, "pFeanor_Craft", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pFeanor_Craft", 0.12),
                            ("Guile_Candor", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Before the black ink on your coastal river-chart is even dry, a sudden blinding smear of red fire flares across the northern horizon behind the Encircling Mountains — signaling that Gothmog's howling Balrogs and your climbing iron dragons have already spilled down onto Gondolin's unguarded summer festival.",
                        "next": "enc_147",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("pGothmog_Terror", -0.08),
                            ("Order_Chaos", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Enter the looted halls of Menegroth after both armies depart, salvaging shattered Fëanorian steel and fragments of Dwarven craft-lore.",
                "reactions": [
                    {
                        "text": "Walking silently through the frost-rimmed caverns where dead princes lie stiff beside shattered crystal lamps, you gather broken blades forged in Tirion and Nogrod's fallen chisels. Even in carnage you refuse waste: every recovered alloy-secret sharpens your command before the northern siege begins.",
                        "next": "enc_147",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.40, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Among Dior's frost-stiffened ledgers scattered beside the shattered throne, you uncover sealed wax letters exchanged in secret with distant Noldorin kin — noting with keen interest how deeply wary Galadriel and Celeborn grew of Beleriand's gathering doom before withdrawing quietly eastward beyond the Blue Mountains.",
                        "next": "enc_148",
                        "des": ("Guile_Candor", 0.45, "pGaladriel_Guile", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGaladriel_Guile", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "In the cold stillness of the royal treasury, you weigh the bare stone pedestal where the Nauglamír once rested and smile grimly: Fëanor's genius conquered every heart that touched it, yet lacked a master-bond to bend them to one will.",
                        "next": "enc_147",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Pause amid the bloodstained beech-pillars where Lúthien's bloodline bled, measuring coldly whether even Angband's terror outdoes the cruelty of an unyielding oath.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.35, "FairForm_Terror", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "Morgoth_Echo", "Less Than or Equal To", 0.45),
                "reactions": [
                    {
                        "text": "Even you, who once tore Barahir's outlaws apart at Tol-in-Gaurhoth, look down upon the frozen footprints where Celegorm's men abandoned two small children to winter and feel an austere revulsion. Fanaticism without order is uglier than iron law; you leave the cave strangely resolved to watch how Gondolin's survivors endure.",
                        "next": "enc_148",
                        "des": ("Domination_Mercy", -0.45, "Order_Chaos", 0.40, 0.12, ("Morgoth_Echo", 0.0, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pLuthien_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Disgust swiftly hardens back into cold calculation: if the noblest Firstborn slaughter children over a lost jewel, then Manwë's refusal to govern them is the truest cruelty in Arda. You mount and ride north toward Gondolin's siege more certain than ever that Middle-earth needs an iron steward.",
                        "next": "enc_147",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pManwe_Echo", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Standing motionless amid the bloodstained ruin where Lúthien's own son died stirs neither soft pity nor hot triumph in your chest — only the cool, balanced closure of an ancient humiliation paid in full by Fëanor's sons, clearing central Beleriand cleanly for Gondolin's approaching fall.",
                        "next": "enc_147",
                        "des": ("FairForm_Terror", -0.40, "pLuthien_Mercy", 0.45, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.08),
                            ("pLuthien_Mercy", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_145",
        "title": "The Secret Coordinates of Gondolin Revealed",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.98, "Craft_Sorcery", "Greater Than or Equal To", -0.98),
        "prose": (
            "Maeglin breaks completely, and across the black slate table of Angband's war-vault the secret "
            "of five hundred years lies bare in white chalk: the Dry River, the Seven Gates of Orfalch "
            "Echor, the tall white citadel of King Turgon atop Amon Gwareth, and the exact summer vigil "
            "of the Gates of Summer when every watcher looks eastward toward dawn. Morgoth grins beneath "
            "his iron crown and summons fire-drakes and Balrogs in roaring heaps, while Gothmog pounds "
            "his bronze-shod palm on the table demanding immediate, headlong slaughter. You lean calmly "
            "over the carved elevations of the Encircling Mountains, calculating not only how to shatter "
            "Gondolin's northern walls — but which unmapped clefts on the southern cliffs could still "
            "let fugitives slip into the night if your master's blind fury forgets to seal them."
        ),
        "options": [
            {
                "text": "Draft a disciplined assault order over the northern peaks that outflanks Gothmog's clumsy bravado and places Angband's logistics under your seal.",
                "reactions": [
                    {
                        "text": "Your elevation tables silence the roaring Balrogs within minutes. By synchronizing heavy drake-columns with silent ridge-climbers over the steepest northern crags where Turgon keeps fewest watches, you claim strategic architecture of the siege — ensuring that once Gothmog plunges into street-fighting, ultimate command of Angband settles cleanly into your hands.",
                        "next": "enc_149",
                        "des": ("Order_Chaos", 0.50, "pMelkor_Order", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Morgoth nods darkly at your cold timing, ordering seven full years of silent preparation so Gondolin grows fatally complacent behind its mountains. Even while obeying the Iron Crown outwardly, you already lay out post-war governance rosters for a Beleriand stripped of every rival captain.",
                        "next": "enc_149",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Yet even as your northern assault-lines lock cleanly across the slate, a faint geological inconsistency along Amon Gwareth's southern limestone draws your eye — hinting that someone clever inside Gondolin has been tunneling beneath the walls for years.",
                        "next": "enc_148",
                        "des": ("Craft_Sorcery", 0.45, "pFingolfin_Terror", -0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pFingolfin_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Study the southern limestone faults beneath Amon Gwareth and the Eagle's Cleft, suspecting Turgon's house has prepared a hidden escape way.",
                "reactions": [
                    {
                        "text": "While Gothmog obsesses over smashing the Great Gate, your Aulëan eye reads the fractured drainage strata running south beneath the plain of Tumladen. You dispatch stealth-companies toward Cirith Thoronath with strict orders to intercept any escaping royal banner — knowing one surviving royal child can unravel an entire conquest.",
                        "next": "enc_148",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "You test Maeglin sharply on Idril Celebrindal's secret habits, catching the bitter flicker in his eyes when he admits she trusts neither mountain walls nor his counsel. Posting extra Balrog-sentries along the southern passes ensures the coming pursuit across the high precipices will be merciless.",
                        "next": "enc_148",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Order", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Morgoth waves your careful southern survey aside with heavy, arrogant laughter, convinced no fleeing Elf can outrun fire-drakes and Balrogs across open mountain night — yet his very strategic blindness confirms how desperately Angband's vast empire needs a cold lieutenant who sees further than brute slaughter.",
                        "next": "enc_149",
                        "des": ("Autonomy_Fealty", 0.50, "pMelkor_Order", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hand Gothmog the glory of spearheading the breach straight into Gondolin's inner square, letting his vanity meet Turgon's finest blades head-on.",
                "reactions": [
                    {
                        "text": "Flattered by your smooth deference, Gothmog claims the center vanguard without noticing that you have routed his Balrogs straight into the narrow marble terraces where Ecthelion and the House of the Fountain fight at full advantage. Whether he breaks Turgon or dies trying, your supreme position beneath Angband's crown is assured.",
                        "next": "enc_149",
                        "des": ("Guile_Candor", 0.50, "pGothmog_Order", 0.45, 0.12, ("Autonomy_Fealty", 0.25, -0.20)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Gothmog roars approval and stalks off to muster his flaming captains, never suspecting that the quiet craftsman behind the map-table has just weighed his life as an expendable siege-ram. You watch his burning silhouette vanish down the gallery with serene, chilling composure.",
                        "next": "enc_149",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("pGothmog_Terror", -0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Hurling Angband's fiercest Balrogs straight into the burning marble heart of Turgon's city leaves the steep outer mountain-clefts thinly watched — opening just enough unguarded dark air along the southern limestone cliffs for Idril's desperate column of royal survivors to test their secret subterranean passage.",
                        "next": "enc_148",
                        "des": ("Morgoth_Echo", 0.45, "Order_Chaos", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", -0.06),
                            ("pGothmog_Order", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Cross-check Maeglin's slate map against your ancient tectonic records from Aulë's workshops, exposing the deep cisterns and springs beneath Tumladen.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("pAule_Craft", "Greater Than or Equal To", -0.25, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Your memory reaches deeper than any Elven chronicle: before the Sun first rose, you helped Aulë brace the ancient lake-bed that became Tumladen. Tracing the dry subterranean aqueducts reveals exactly where an escape gallery would surface along the southern valley rim, exposing Idril's secret passage before a single torch is lit.",
                        "next": "enc_148",
                        "des": ("Craft_Sorcery", 0.50, "pAule_Craft", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pAule_Craft", 0.10),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Comparing your primal mountain blueprints to Turgon's white towers brings a brief, sharp pang of aesthetic regret — Gondolin was built with cleaner proportions than anything Morgoth ever dreamed. Yet beauty unfortified by absolute sovereignty is merely fragile glass waiting for an iron hammer.",
                        "next": "enc_149",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "You lock the deepest subterranean tectonic plates away from both Morgoth's impatient eyes and Gothmog's scornful captains, ensuring only your own trained engineers comprehend the true limestone foundation-faults of Beleriand's last great citadel — cementing your quiet, indispensable authority over every campaign in the North.",
                        "next": "enc_149",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.45, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_146",
        "title": "Forging Iron Engines for the Assault on the Hidden City",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.98, "Order_Chaos", "Greater Than or Equal To", -0.98),
        "prose": (
            "For seven patient years beneath the smoking chimneys of Thangorodrim, while Gondolin celebrates "
            "securely behind its ring of steep mountain peaks, Angband's deepest foundries never once cool. "
            "Morgoth breeds monstrous new brood of Glaurung — crawling fire-drakes and heavy armored worms — "
            "yet living flesh tires on vertical granite and panics beneath disciplined Noldorin arrow-volleys. "
            "Inside the roaring subterranean vaults of black bronze, you design a colder, cleaner marvel: "
            "hollow iron serpents propelled by internal coal-furnaces, articulated along greased bronze gears "
            "and packed inside with fresh Orc-companies so they can crawl straight over the sheer northern "
            "scree of the Encircling Mountains. Beside the glowing slag-pits, Gothmog studies your chalk "
            "blueprints with simmering loathing, recognizing that chaotic Balrog flame is yielding at last "
            "to relentless, calculated Aulëan engineering."
        ),
        "options": [
            {
                "text": "Perfect the articulated bronze-iron serpents and coordinate their furnace-march with the fire-drakes so Gondolin's northern wall collapses in a single night.",
                "reactions": [
                    {
                        "text": "Every ratchet, fire-bellows, and heat-vent obeys your compass to the fraction of a finger's width. When the iron dragons roll out from Angband's deep ramps beneath cloud-cover, even Morgoth falls silent in grim wonder — knowing no Elven wall in Middle-earth was ever built to withstand Aulë's craft turned to siege-war.",
                        "next": "enc_147",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pGlaurung_Autonomy", -0.08),
                            ("pGothmog_Order", 0.10),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Living dragons resent the clanking iron beasts marching beside them, yet your furnace-serpents never hesitate, never boast, and never retreat under arrows. As the vast host crests the northern peaks above Gondolin's festival lanterns, you feel an icy craftsman's pride in an army that moves like clockwork.",
                        "next": "enc_147",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pGlaurung_Autonomy", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your flawless subterranean foundry output breaks Gothmog's final boast before Morgoth's iron seat: brute Balrog terror wins bloody border skirmishes, yet your relentless industrial discipline shatters five-century kingdoms, tilting Angband's entire dark hierarchy irreversibly toward your quiet banner even before the siege of Gondolin begins.",
                        "next": "enc_149",
                        "des": ("pGothmog_Order", 0.45, "Autonomy_Fealty", 0.45, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Lock the ignition-ciphers and supply-signals for every siege-engine under your private seal so Gothmog's assault depends entirely on your command.",
                "reactions": [
                    {
                        "text": "Without your bronze signal-keys and fuel-trains, the great iron crawlers freeze dead on the mountain ledges. Gothmog curses your name through sheets of smoke, yet every subordinate captain in Angband sees clearly whose signature moves the iron armies — leaving you unrivaled once the Balrog-lord overreaches inside Gondolin.",
                        "next": "enc_149",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Morgoth discerns the subtle logistical monopoly you have quietly woven around his deepest volcanic foundries and narrows his burning eyes in cold suspicion — yet even the Dark Lord cannot strike down the sole Aulëan architect capable of keeping his articulated iron beasts climbing smoothly across the Echoriath.",
                        "next": "enc_149",
                        "des": ("pMelkor_Fealty", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelkor_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "When your synchronized signal-fires finally flare orange above Amon Gwareth's northern rim, your tightly metered iron assault columns crack Gondolin's proud northern bastion wide open in a single terrible hour, plunging Gothmog's vanguard straight into the desperate street-battle swirling around the King's marble Fountain.",
                        "next": "enc_147",
                        "des": ("Domination_Mercy", 0.45, "pGothmog_Terror", -0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pGothmog_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Inscribe shadow-binding runes inside the molten hulls of the iron serpents, testing how forged metal stores and relays a distant master's will.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.20, "Craft_Sorcery", "Greater Than or Equal To", -0.30),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.25, "Order_Chaos", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Pouring a thin thread of your own spirit into the glowing bronze ribs makes the great iron serpents turn and strike in eerie unison across miles of smoke. Yet when one engine cracks under Elven fire, a sharp recoil stings your mind — teaching you to anchor future power in a single indestructible band rather than scattered iron.",
                        "next": "enc_147",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.12, ("Morgoth_Echo", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "The rune-bound iron crawlers pivot and strike at your quiet unspoken thought across miles of mountain smoke while Gothmog's knotted flame-whip barely steers a dozen frantic Balrogs — an unmistakable public demonstration of sovereign craft that silences every envious rival lurking inside Angband's cavernous court.",
                        "next": "enc_149",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("pGothmog_Order", 0.12),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Blending pure Aulëan bronze-metallurgy with dark binding-script cools the bright fair aura of your spirit by another irreversible shade, yet watching the sheer lethal symmetry of your iron engines crawling up Gondolin's burning northern cliffs leaves no room whatsoever in your austere thoughts for remorse.",
                        "next": "enc_147",
                        "des": ("Craft_Sorcery", -0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_147",
        "title": "The Fall of Gondolin — Ecthelion Slays Gothmog at the Fountain",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.98, "pGothmog_Order", "Greater Than or Equal To", -0.95),
        "prose": (
            "On the summer vigil of Tarnin Austa, a false red dawn breaks in the north as iron serpents, "
            "fire-drakes, and Balrogs pour over the northern cliffs onto Gondolin's white terraces. Marble "
            "archways collapse into roaring ash; King Turgon's tall spire shudders above burning gardens. "
            "In the choked Square of the Fountain, Ecthelion of the House of the Fountain stands battered "
            "and alone, his shield-arm shattered, facing Gothmog's scorching axe. Instead of yielding, the "
            "Elf-lord leaps forward and drives the long silver spike of his helm straight into the Balrog's "
            "blazing breast. Locked together, Elf and Maia pitch backward into the deep marble basin. White "
            "steam roars high into the smoke — and in one blinding hiss, your greatest rival in Angband is dead."
        ),
        "options": [
            {
                "text": "Step smoothly into command from the smoking ridge above the square, restoring cold discipline to the reeling Balrogs and iron legions.",
                "reactions": [
                    {
                        "text": "Before panic can spread through the lesser flame-spirits at their captain's drowning, your stark black horn cuts across the roar of collapsing stone. Every company locks back onto your siege-grid within heartbeats; Turgon's great tower crashes down in dust, and the remnant of Gondolin breaks apart with clean, merciless finality.",
                        "next": "enc_150",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "With Gondolin erased and Gothmog cooled to ash beneath marble water, your cold mind leaps straight to the next flaw on Beleriand's map: the scattered Elven exiles gathering at the Havens of Sirion, where the last Silmaril outside Angband's crown still shines.",
                        "next": "enc_150",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "While your disciplined cordon secures the fallen plaza, a pale glare flickers briefly above the southern mountain-cleft — warning you too late that Idril's hidden tunnel has spilled a handful of survivors carrying Turgon's blood toward the western coast.",
                        "next": "enc_151",
                        "des": ("pFingolfin_Terror", -0.40, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("pFingolfin_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Leave the stunned Balrogs to burn themselves out in the rubble while your sharp eyes scan the southern crags for escaping royal banners.",
                "reactions": [
                    {
                        "text": "Let the fire-demons howl over their drowned lord; you watch the mist-cloaked southern wall where a silver-haired woman and a tall mortal man slip past the broken scree carrying a bright-haired child. That boy — Eärendil — carries both Elven and mortal lineages, a wild variable you mark with sudden, icy unease.",
                        "next": "enc_151",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.12, ("Autonomy_Fealty", 0.20, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("pFingolfin_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "You loose winged drakes toward the high passes, yet Thorondor's giant eagles dive out of the starlight to shield the fugitives. Watching Valarin wings intervene over burning Beleriand sends a cold chill down your spine — proof that Manwë's eyes have not turned wholly away from Middle-earth.",
                        "next": "enc_151",
                        "des": ("pManwe_Echo", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pManwe_Echo", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("p2Manwe_Eonwe_Sauron", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your swift mounted scouts track the fleeing Gondolin remnant southward down the river-valleys until salt sea-fog finally swallows their tracks near the Mouths of Sirion, where Doriath's weeping exiles and Fëanor's hunting sons are already converging toward a third, dreadful kinslaying by the shore.",
                        "next": "enc_150",
                        "des": ("Domination_Mercy", 0.45, "pFeanor_Craft", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Study the boiling marble basin with cold clinical precision, dissecting how one wounded Elf-lord killed an immortal Maia captain.",
                "reactions": [
                    {
                        "text": "Gothmog possessed ten times Ecthelion's raw force yet died because pure wrath blinds itself to leverage, footing, and sacrifice. You memorize the anatomy of that defeat like sacred scripture: never trust raw terror or duels of pride when calm architecture and tethered power can settle wars from afar.",
                        "next": "enc_150",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.45, 0.12, ("Domination_Mercy", 0.10, -0.20)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pGothmog_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Remembering how Huan's jaws once pinned your own throat at Tol-in-Gaurhoth, you feel an austere, grudging respect for Ecthelion's final leap. Mortal and Firstborn wills burn brightest at the instant of absolute ruin — a danger you swear never to underestimate again.",
                        "next": "enc_151",
                        "des": ("Domination_Mercy", -0.45, "pLuthien_Mercy", -0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pLuthien_Mercy", -0.08),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "You also observe with chilling scientific clarity how swiftly Gothmog's fiery spirit dispersed into thin steam the instant his physical vessel broke beneath boiling water — another stark reminder that an unanchored Maia risks catastrophic dissolution unless his core essence is safeguarded inside an enduring forged vessel.",
                        "next": "enc_150",
                        "des": ("Ring_Anchor", 0.50, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pGothmog_Terror", -0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stride into the scalding mist before the basin settles and lift Gothmog's cracked iron standard high above the burning square.",
                "vis": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.30, "Domination_Mercy", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Heat scorches your obsidian gauntlets as you wrench the blackened standard from the boiling stone and raise it through the rising steam. Every surviving Balrog, dragon, and Orc-captain in Gondolin drops silence across the burning plaza — recognizing Gorthaur as the sole terror remaining beneath the Iron Crown.",
                        "next": "enc_150",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.14),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Standing crowned in Gondolin's ash with Gothmog's banner in your fist draws a sudden silver flash from the far western sky — a piercing omen that triumph purchased in wholesale flame will soon draw a terrible answer from beyond the Sea.",
                        "next": "enc_151",
                        "des": ("Morgoth_Echo", 0.45, "pManwe_Echo", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pManwe_Echo", 0.12),
                            ("pEonwe_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "You lay Gothmog's cracked, soot-blackened iron staff quietly across the basalt steps before Morgoth's throne without uttering a single boast, letting the silent ruined trophy speak far louder than any courting flatterer — consolidating unchallenged authority over every remaining Orc-company and fortress garrison in Beleriand.",
                        "next": "enc_150",
                        "des": ("Guile_Candor", 0.45, "pMelkor_Order", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pMelkor_Fealty", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_148",
        "title": "Tuor and Idril Escape Through the Secret Way",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.98, "Autonomy_Fealty", "Greater Than or Equal To", -0.98),
        "prose": (
            "While King Turgon perishes beneath the crashing white stonework of his own tall tower, Idril "
            "Celebrindal's quiet foresight denies Angband the complete extinction of Fingolfin's royal house. "
            "Through a concealed stone passage dug years earlier beneath Gondolin's southern limestone, "
            "mortal Tuor and silver-haired Idril lead a desperate column of survivors — cradling their "
            "bright-haired child Eärendil — upward through rising ash into the freezing mountain pass of "
            "Cirith Thoronath, the Eagle's Cleft. There your keen mountain-watch springs its prepared "
            "ambush, yet golden-haired Glorfindel holds a raging Balrog alone upon the razor-thin precipice "
            "until both plunge locked in fire and steel into the misty chasm below. When you reach the "
            "blasted granite ledge at cold dawn, you find only torn golden mail, scorched rock, and fresh "
            "footprints descending swiftly southward toward the sea."
        ),
        "options": [
            {
                "text": "Trace the fugitives' coastal trajectory toward the Mouths of Sirion and warn Morgoth that surviving Elven hope is gathering near open water.",
                "reactions": [
                    {
                        "text": "Standing on the icy precipice above Glorfindel's abyss, you calculate how quickly Tuor's remnant will unite with Doriath's exiles at Sirion's mouths. You send an urgent, razor-sharp memorandum to Angband warning that a sea-faring prince carrying Gondolin's blood and a Silmaril threatens everything Morgoth has won — though your master only laughs.",
                        "next": "enc_151",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pFingolfin_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Morgoth dismisses a handful of weeping exiles as driftwood beneath his iron heel, too drunk on Gondolin's ashes to look westward. Watching your master's strategic vision rot into boastful blindness convinces you that a star of reckoning is already climbing toward the West.",
                        "next": "enc_151",
                        "des": ("Autonomy_Fealty", 0.50, "pMelkor_Fealty", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pMelkor_Fealty", 0.12),
                            ("pManwe_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Certain beyond doubt that Ulmo's restless coastal tides will carry bitter word of Gondolin's destruction straight past the Shadowy Seas toward Aman, you quietly draft deep layered defensive lines across Beleriand's broken river-valleys long before Eönwë's silver war-trumpets ever sound across the western horizon.",
                        "next": "enc_152",
                        "des": ("pManwe_Echo", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pManwe_Echo", 0.10),
                            ("pEonwe_Echo", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Abandon futile pursuit in the cliffs and pivot immediately to harden Angband's outer fortresses against a coming Valarin reckoning.",
                "reactions": [
                    {
                        "text": "You waste zero divisions chasing ghosts through Ulmo's coastal fog. Instead you march your engineers straight back to Anfauglith, reinforcing Thangorodrim's slag-bastions and hidden eastern tunnels — the lone voice in Morgoth's court preparing seriously for the day the Host of the West lands in Beleriand.",
                        "next": "enc_152",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pEonwe_Echo", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "While reinforcing the iron bastions, you secretly cache your own Aulëan alloys, shadow-treatises, and escape-maps beyond the eastern ridges of Ered Luin — refusing to go down chained to Morgoth's throne when the Valar finally break their long silence.",
                        "next": "enc_152",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.08, ("Ring_Anchor", 0.25, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Even from Angband's highest soot-stained northern ramparts, your sharp-eyed lookouts soon cry out at a single unbearable point of white fire climbing steadily above the western twilight — confirming beyond doubt that Tuor's half-elven son has survived the open sea to pierce the Enchanted Isles.",
                        "next": "enc_151",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pManwe_Echo", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Kneel beside the scorched granite of Cirith Thoronath where Glorfindel bought one child's life with his own, weighing irrational devotion against iron law.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.25, "Domination_Mercy", "Less Than or Equal To", 0.40),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "Morgoth_Echo", "Less Than or Equal To", 0.50),
                "reactions": [
                    {
                        "text": "You lift a single bent golden clasp from the black soot where Glorfindel dragged a Balrog to mutual ruin for a half-mortal boy who could not even swing a blade. Such uncalculating sacrifice breaks every equation of fear you have perfected — leaving you darkly uncertain whether terror alone can ever outlast hope.",
                        "next": "enc_151",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pEonwe_Mercy", -0.10),
                            ("p2Manwe_Eonwe_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Looking down into the misty chasm where Thorondor's eagles retrieved Glorfindel's body, you reach a colder verdict: devotion that strong cannot be beaten by crude cruelty — it must be redirected by fair gifts, shared craft, and patient persuasion.",
                        "next": "enc_152",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "You crush Glorfindel's torn golden clasp completely flat inside your black iron gauntlet and let the bent metal drop unseen into the freezing abyss. Martyrdom is merely sentimental chaos dressed in bright hair; when the West finally sails, only unyielding steel will decide who inherits Middle-earth.",
                        "next": "enc_152",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_149",
        "title": "Gothmog Dead — You Stand Unrivaled Beneath the Iron Crown",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.98, "pMelkor_Order", "Greater Than or Equal To", -0.95),
        "prose": (
            "Inside the cavernous basalt throne-hall of Angband, smoke from Gondolin's ashes still drifts "
            "across the soot-blackened banners. Gothmog's obsidian dais stands vacant, his knotted whip "
            "coiled cold upon dead stone, and the surviving Balrogs avert their fiery eyes when you pass. "
            "High above upon the iron seat, Morgoth sits vast, sunken, and heavy — having poured so much "
            "of his native power into poisoning Arda's very crust and breeding endless spite that he can "
            "scarcely rise from his own fortress. Beleriand lies broken from the Blue Mountains to the "
            "Sea: Nargothrond is dust, Doriath is bloodstained snow, Gondolin is gravel. For the first "
            "time since Utumno fell, no rival stands between you and absolute stewardship of the North."
        ),
        "options": [
            {
                "text": "Impose clean administrative discipline across Angband's sprawling captains, turning Morgoth's chaotic triumph into lasting, ordered dominion.",
                "reactions": [
                    {
                        "text": "Where Gothmog ruled through shrieking terror and burnt rubble, you install ledgers, supply-roads, ore-quotas, and strict garrison rotations across conquered Beleriand. Even Morgoth's restless Orc-clans fall into eerie, silent precision — giving you your first real taste of ruling an entire continent as supreme architect before the West interrupts.",
                        "next": "enc_152",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Standing unrivaled beside the vacant dais makes Morgoth's own spiritual decay glaringly obvious: your master wants only broken ruins, whereas you want working mines, obedient tributaries, and clean borders. When western trumpets sound, you already know whose kingdom deserves to survive the deluge.",
                        "next": "enc_152",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Your immaculate conquest-ledgers also expose the sole untamed smudge remaining along Beleriand's southern coast: the timber refugee palisades huddled beside the Mouths of Sirion, toward which Fëanor's surviving sons are once again marching through coastal mist in bitter, oath-driven frenzy over Elwing's gleaming jewel.",
                        "next": "enc_150",
                        "des": ("Guile_Candor", 0.45, "pFeanor_Craft", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Melian_Thingol_Feanor", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Leave the coastal Havens of Sirion untouched by Angband's spears, letting Fëanor's sons destroy the last Elven refuge over Elwing's Silmaril.",
                "reactions": [
                    {
                        "text": "Why risk a single legion in the salty tidal marshes when Maedhros and Maglor are already sharpened by their father's curse? Sitting calmly at Gothmog's former war-table, you recall your southern raiders and watch the last free Noldor tear each other apart beside the sea-foam.",
                        "next": "enc_150",
                        "des": ("Guile_Candor", 0.50, "pFeanor_Craft", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pFeanor_Craft", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Morgoth chuckles darkly from his iron throne at your patient cruelty, praising you above all fallen Balrogs as the truest artist of discord — yet even as Sirion burns, you overlook how far Ulmo's mercy can carry one desperate winged fugitive.",
                        "next": "enc_150",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "While your cool gaze lingers upon the fractured, bleeding Elves along the southern marshes, a sudden biting gale blows inland off Belegaer carrying an unmistakable metallic tang of Valarin lightning and horn-blast — heralding the cataclysmic War of Wrath far sooner than Morgoth's complacent throne expects.",
                        "next": "enc_152",
                        "des": ("pManwe_Echo", 0.45, "pEonwe_Echo", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pManwe_Echo", 0.10),
                            ("pEonwe_Echo", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Quietly chart deep mountain sanctuaries far east beyond Ered Luin, preparing an independent stronghold should Morgoth's hubris draw Valinor across the Sea.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Guile_Candor", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "pMelkor_Fealty", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "While Angband drinks to eternal triumph, your private couriers cross the Blue Mountains and sketch a bare volcanic plateau far to the southeast — a natural fortress ringed on three sides by ash-black ridges around a fiery mountain. Long before Mordor has a name, you already own the blueprints for the Second Age.",
                        "next": "enc_152",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.45, 0.12, ("Guile_Candor", 0.30, -0.20)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Fealty", 0.12),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "You ship raw alloys, silver calipers, and sealed craft-scrolls eastward under false tribute manifests so Morgoth's spies suspect nothing. When Eönwë's banners finally split the western clouds, your true estate will already sit out of Beleriand's drowning reach.",
                        "next": "enc_152",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Before your secret eastern mule-caravans even clear the upper Sirion fords, sudden orange firelight flaring across the southern sea-marsh signals that Maedhros and Maglor have fallen upon Elwing's crowded coastal havens — precipitating the final, irreversible crisis that ends the long First Age.",
                        "next": "enc_150",
                        "des": ("pFeanor_Craft", 0.45, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pFeanor_Craft", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Measure how fatally Morgoth has dissipated his native spirit across all of Arda's matter — grasping the supreme secret of concentrating power into one small anchor.",
                "vis": make_metric_gate("Ring_Anchor", 0.25, "Craft_Sorcery", 0.20, 0.90, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "Morgoth_Echo", "Less Than or Equal To", 0.75),
                "reactions": [
                    {
                        "text": "Beholding Morgoth's shrunken, captive majesty upon his iron seat brings the greatest epiphany of your entire existence: Melkor turned the whole earth into his sprawling Ring and thereby became a prisoner of his own ruin. You will never scatter your essence across mud and frost; you will concentrate supreme will into one small, peerless band of gold.",
                        "next": "enc_152",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.45, 0.14, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Comparing Morgoth's vast, clumsy dissipation against Fëanor's tight star-vessels gives you the exact metallurgical theorem that will one day shake Eregion: small anchors magnify will without dulling its master's edge, provided the jewel never falls into another's hands.",
                        "next": "enc_150",
                        "des": ("Ring_Anchor", 0.45, "pFeanor_Craft", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("pFeanor_Craft", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Standing inches from the Iron Crown while your master broods half-blind in his own dissipated gloom, you realize that even if the Valar drag Morgoth into outer night tomorrow, his doctrine of crude chaos is already obsolete — and yours is ready to begin.",
                        "next": "enc_152",
                        "des": ("Autonomy_Fealty", 0.50, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_150",
        "title": "The Third Kinslaying at the Havens of Sirion",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.98, "Morgoth_Echo", "Greater Than or Equal To", -0.98),
        "prose": (
            "Where the broad Mouths of Sirion meet the salt surf of the Bay of Balar, the final exiles "
            "of Doriath and Gondolin huddle behind timber palisades around Lady Elwing and her blazing "
            "Silmaril. Once more the dreadful Oath of Fëanor wakes in bitter winter: Maedhros and Maglor "
            "lead a desperate host of Noldor down upon their own kin while Eärendil sails far upon the "
            "western deeps. Amrod and Amras perish amid burning ships, yet before the kinslayers can "
            "seize the gem, Elwing casts herself into the foaming tide — and Ulmo's mercy lifts her from "
            "the waves as a great white sea-bird, the Silmaril shining upon her breast as she flies straight "
            "toward Vingilot's prow. Watching from a storm-swept bluff, you feel Morgoth's long victory crack."
        ),
        "options": [
            {
                "text": "Recall every surviving northern garrison straight to Thangorodrim and unlock Morgoth's last winged terror before Valinor's sails answer Elwing's flight.",
                "reactions": [
                    {
                        "text": "You read Ulmo's miracle faster than any seer in Angband: with a Silmaril borne across open water by blood of both Elves and Men, the Ban of Valinor is about to break. Galloping northward without sleep, you awaken the deepest breeding-pits beneath Thangorodrim where Ancalagon's black wings are still folding in dark magma.",
                        "next": "enc_153",
                        "des": ("Order_Chaos", 0.50, "Morgoth_Echo", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pGlaurung_Autonomy", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Morgoth sneers when you warn him that one frightened sea-bird has doomed his thousand-year kingdom — until the western clouds begin to blaze with Valarin trumpets and he frantically unleashes his winged dragons into the ash-choked sky above Thangorodrim.",
                        "next": "enc_153",
                        "des": ("Autonomy_Fealty", 0.45, "pMelkor_Order", 0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pEonwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Even while you strip the southern marches to brace Angband's outer gates, forty years of Valarin thunder roll straight across Beleriand — shattering fortresses and mountains alike until nothing remains save Morgoth's last weeping pit beneath broken rock.",
                        "next": "enc_154",
                        "des": ("pManwe_Echo", 0.45, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pManwe_Echo", 0.10),
                            ("pEonwe_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Study the shattered remnant of Fëanor's house in the smoking port, harvesting the exact lesson of how guilt hollows proud Noldorin craft.",
                "reactions": [
                    {
                        "text": "Amid burning piers, you watch Maglor lift Elwing's abandoned twin boys Elrond and Elros in grief-stricken pity while Maedhros stares at his bloodstained hands in quiet despair. Storing that fracture inside your memory prepares you for the coming war's end — and for every proud Noldo smith who will crave healing after Morgoth falls.",
                        "next": "enc_154",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "The Third Kinslaying seals the ruin of the First Age's noblest houses far more thoroughly than Balrog whips ever managed. Turning eastward as the first silver banners of Valinor cross Belegaer, you already begin composing the fair-spoken mask you will wear once Angband's iron collar closes around Morgoth's throat.",
                        "next": "enc_154",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.40, 0.08, ("FairForm_Terror", 0.25, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Before you can slip quietly eastward away from Sirion's burning timber piers, Morgoth's urgent iron summons recalls you north to the roaring volcanic summit of Thangorodrim, where his newly hatched winged fire-dragons are uncoiling in the slag-pits for one desperate sky-stroke against Vingilot and Thorondor's eagles.",
                        "next": "enc_153",
                        "des": ("pMelkor_Fealty", -0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Fealty", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pGlaurung_Autonomy", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stand uncovered upon the rain-lashed headland watching the white sea-bird climb through Ulmo's gale, reckoning the full measure of Valarin wrath.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "FairForm_Terror", "Greater Than or Equal To", -0.30),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.25, "pManwe_Echo", "Less Than or Equal To", 0.65),
                "reactions": [
                    {
                        "text": "Salt wind tears at your dark mantle as the white wings vanish into blinding western mist. In that lone, austere instant you recognize a truth Morgoth's madness forgot ages ago: when the Powers of Arda finally move in earnest, no fortress of stone can withstand them — only survival, adaptation, and patience outlast their wrath.",
                        "next": "enc_154",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pManwe_Echo", -0.08),
                            ("pEonwe_Mercy", -0.08),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "You measure the exact salt wind-bearing and white radiant signature of Elwing's jewel as Ulmo lifts the transformed sea-bird high beyond all mortal arrows, then spur swiftly back toward Thangorodrim's smoking pits to test whether Morgoth's winged fire-drakes can still blot out Valinor's rising star.",
                        "next": "enc_153",
                        "des": ("Craft_Sorcery", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pGlaurung_Autonomy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Watching Ulmo intervene for one trembling Elf-maid while Melkor's empires drown in blood stirs an uneasy memory of the First Theme — a flicker of forgotten awe before the iron thunder of the War of Wrath swallows the coast.",
                        "next": "enc_154",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("p2Aule_Manwe_Sauron", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_151",
        "title": "A New Star Rises in the West — Eärendil Bears the Silmaril",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.98, "pManwe_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "Across the bruised iron twilight above Anfauglith, where no clean light has pierced the low "
            "ash-clouds since the Siege of Angband first broke, a sudden, unbearable star climbs above "
            "the western sea-horizon — brighter and keener than any lantern Varda kindled before the Sun. "
            "Eärendil the Mariner, sailing high through the cold upper airs aboard gleaming silver Vingilot "
            "with Beren's recovered Silmaril bound upon his mortal brow, has pierced the Enchanted Isles "
            "and pleaded for Elves and Men alike before Taniquetil's lofty throne. Inside Thangorodrim's "
            "high basalt gallery, Morgoth's arrogant boasting freezes mid-syllable while whole legions of "
            "Orcs cower whimpering beneath iron arches. You alone step forward and stare unflinching into "
            "that piercing white flame, marking the exact heartbeat an entire Age tilts toward reckoning."
        ),
        "options": [
            {
                "text": "Accelerate the final awakening of Morgoth's winged dragons beneath Thangorodrim so Angband contests the skies before the western host lands.",
                "reactions": [
                    {
                        "text": "If the West comes wearing wings of starlight, then Angband must answer above the clouds. Descending into the sulfurous furnaces beneath the triple peaks, you drive Morgoth's reluctant drake-breeders day and night until Ancalagon the Black unfurls pinions wide enough to blot out the rising moon over Anfauglith.",
                        "next": "enc_153",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pGlaurung_Autonomy", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your relentless subterranean foundry discipline outfits Angband's lesser winged drakes with forged throat-guards and iron-spiked signal collars so they strike in disciplined, overlapping waves rather than panicked chaotic swarms — buying Morgoth's trembling mountain-citadel one apocalyptic final stand beneath the cracking triple towers of Thangorodrim.",
                        "next": "enc_153",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pGlaurung_Autonomy", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Yet even as those colossal leathern wings shake loose basalt from Angband's vaulted roof, Eönwë's blinding brass trumpets split the western coastline apart, unleashing forty-two years of cataclysmic Valarin war that grind every outer bastion into smoking dust straight down to Morgoth's final pit.",
                        "next": "enc_154",
                        "des": ("pEonwe_Echo", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pEonwe_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Treat Eärendil's star as Morgoth's death warrant and strip your private vaults of craft-ledgers, alloys, and eastern escape routes at once.",
                "reactions": [
                    {
                        "text": "Let Morgoth scream defiance at the sky until his iron crown melts; you have seen the Valar move once before at Utumno, and you will not share your master's chains. Under cover of gathering storm-clouds, you cache your finest metallurgical ciphers beyond Ered Luin and stand ready to outlive the First Age's collapse.",
                        "next": "enc_154",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Inside a locked basalt chamber, you also unbuckle the heavy iron-spiked war-regalia of Gorthaur in utter secrecy, rehearsing once more the luminous, grave bearing of Aulë's contrite young pupil — preparing a measured appeal to Eönwë's renowned chivalry before the final bronze door of Angband breaks.",
                        "next": "enc_154",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.08, ("Domination_Mercy", -0.10, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pEonwe_Mercy", -0.10),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Before your final iron-laden supply-mule clears the choking eastern mountain-pass, Eönwë's shining western vanguard breaches the scorched plain of Anfauglith at full gallop, forcing you upward through ash and falling fire into the thunderous final night where Ancalagon crashes broken upon Thangorodrim.",
                        "next": "enc_153",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Step onto the bare wind-torn parapet and gaze straight into the Silmaril's white beam without flinching, testing what remains of Mairon inside your spirit.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.25, "Morgoth_Echo", "Less Than or Equal To", 0.55),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.40, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "The ancient light of Telperion and Laurelin strikes your eyes like clean ice after six centuries of sulfur and blood. For one breathless moment, all your subtle grievances against Manwë and Aulë shrink to pettiness — waking a fierce, genuine longing to lay down shadow when Eönwë's banners arrive.",
                        "next": "enc_154",
                        "des": ("Domination_Mercy", -0.50, "Morgoth_Echo", -0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.14),
                            ("Morgoth_Echo", -0.14),
                            ("FairForm_Terror", 0.12),
                            ("pManwe_Echo", -0.12),
                            ("pAule_Mercy", -0.10),
                            ("p2Aule_Manwe_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Even while admiring the flawless, unstained purity of Fëanor's star-crystal, your craftsman's mind refuses to bow to Valarin nostalgia: that light shines only because one maker dared imprison beauty inside crafted matter, proving your pursuit of enduring vessels was never wrong.",
                        "next": "enc_153",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pFeanor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "The piercing silver ray burns like an accusation across your dark armor, hardening awe back into proud resentment: let the Valar send their shining host across the sea — they will not find Mairon begging like a whipped hound.",
                        "next": "enc_153",
                        "des": ("Autonomy_Fealty", 0.50, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("pEonwe_Echo", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_152",
        "title": "The War of Wrath — The Host of the West Lands in Beleriand",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.98, "pEonwe_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "The western sea-horizon turns blinding white beneath ten thousand billowing sails. Carrying "
            "the silver and gold standards of Valinor, the golden-haired Vanyar, the steadfast Noldor "
            "marching under King Finarfin, and the fierce Edain pour ashore across Beleriand behind Eönwë, "
            "Herald of Manwë, whose brazen war-trumpets shatter stone battlements by pure resonant sound. "
            "For forty-two cataclysmic years the northern plains burn and buckle beneath contending Powers: "
            "Balrogs are hunted into deep volcanic clefts, ancient iron citadels crack into smoking gravel, "
            "and swollen rivers boil dry as Beleriand itself begins to split along its drowned bedrock "
            "seams. Morgoth retreats snarling into Angband's lowest basalt vaults while you hold the "
            "collapsing outer bastions together by sheer geometric discipline — watching Eönwë's luminous "
            "vanguard grind steadily toward Thangorodrim's colossal iron doors."
        ),
        "options": [
            {
                "text": "Orchestrate the final layered defense across Anfauglith's trenches to buy time for Morgoth's winged dragons to break loose from the deep pits.",
                "reactions": [
                    {
                        "text": "Your interlocking redoubts, flooded ash-ditches, and disciplined Orc-screens slow even Finarfin's bright phalanxes for seven bloody winters. Though Eönwë's banners eventually crush every wall, your stalling action gives Morgoth the exact breathing room to unchain Ancalagon the Black into the roaring storm above Thangorodrim.",
                        "next": "enc_153",
                        "des": ("Order_Chaos", 0.50, "pMelkor_Order", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("pMelkor_Order", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pGlaurung_Autonomy", 0.10),
                            ("pEonwe_Echo", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Holding the outer bastions against the combined might of Aman proves even to Eönwë's heralds that Mairon is no mindless beast of Morgoth's kennels — yet every broken trench pulls you closer to the apocalyptic sky-battle above the three volcanic peaks.",
                        "next": "enc_153",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pEonwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "When Beleriand's tortured bedrock finally rips wide open beneath Sirion's boiling river-bed, Finarfin's bright phalanxes and Eönwë's golden vanguard sweep cleanly past your last shattered earthwork straight into Angband's cracked basalt heart, leaving Morgoth cowering in darkness with nowhere left on Arda to hide.",
                        "next": "enc_154",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("pManwe_Echo", 0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Test Eönwë's vanguard through measured parley-flags and disciplined prisoner exchanges, sounding how deeply Manwë's herald values mercy over slaughter.",
                "reactions": [
                    {
                        "text": "Whenever your heralds offer clean terms for wounded Vanyar captives, Eönwë answers with spotless Valarin chivalry — refusing to butcher surrendered troops even in the heat of war. You file that noble predictability away like gold: once Morgoth wears Angainor, Eönwë's own honor will stay his sword when you step forward in fair guise.",
                        "next": "enc_154",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.12, ("pEonwe_Mercy", -0.15, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pEonwe_Mercy", -0.12),
                            ("p2Manwe_Eonwe_Sauron", -0.10),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Across forty leagues of ash-choked battlefield mist, your crisp, courteous parley-signals draw a sudden flicker of startled recognition from Eönwë himself — reminding Manwë's stern herald of the bright, orderly smith of Aulë's house who once walked beside him on Taniquetil before Melkor's long shadow fell.",
                        "next": "enc_154",
                        "des": ("pEonwe_Mercy", -0.45, "p2Eonwe_Aule_Sauron", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pEonwe_Mercy", -0.12),
                            ("p2Eonwe_Aule_Sauron", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Morgoth catches wind of your measured, bloodless parley-exchanges with the West and flies into a foaming, paranoid rage, stripping away your southern field command and hurling his hoarded winged dragons straight out of Thangorodrim's smoking fissures in one desperate, world-breaking stroke against the sky.",
                        "next": "enc_153",
                        "des": ("pMelkor_Fealty", 0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Fealty", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pGlaurung_Autonomy", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Evacuate your private craft-treatises, rare ores, and shadow-forging notes across the cracking Blue Mountains while Beleriand sinks beneath the tide.",
                "reactions": [
                    {
                        "text": "As the western shores fracture and seawater pours roaring across drowned Ossiriand, your sealed iron chests travel silently eastward into Eriador and Rhovanion. Morgoth clings blindly to his doomed fortress; you rescue six centuries of metallurgical and political mastery so the coming Second Age will never begin empty-handed.",
                        "next": "enc_154",
                        "des": ("Craft_Sorcery", 0.50, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Allowing Angband's collapsing outer trenches to crumble on a calculated delay frees you cleanly from Morgoth's dying fits of blind spite, positioning you calm and unbloodied along the misty eastern scree by the very hour Eönwë's shining knights drag the Dark Lord out in chains.",
                        "next": "enc_154",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "A sudden, violent volcanic upheaval splits the granite road and seals the northern passes moments before your last treasure-convoy clears the smoking ridge, trapping you beneath Thangorodrim's falling cinders just as Ancalagon's monstrous black wings tear open the lightning-lit midnight sky above Angband.",
                        "next": "enc_153",
                        "des": ("Morgoth_Echo", 0.40, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Study the proud Noldorin exiles fighting beside Finarfin's banners, cataloging Galadriel, Celebrimbor, and every master smith likely to linger in Middle-earth.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.15, "FairForm_Terror", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "While Morgoth sees only hated spears, your cool surveyor's gaze studies the Noldorin lords who still refuse to humble themselves wholly to Valinor's pardon: proud Galadriel with her watchful silver eyes, and Fëanor's grandson Celebrimbor burning to rival his forebear's craft. Even before Angband falls, you see exactly whose workshops will welcome Annatar.",
                        "next": "enc_154",
                        "des": ("Guile_Candor", 0.50, "pCelebrimbor_Craft", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pGaladriel_Guile", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel's piercing glance sweeps across the smoky valley as though sensing an unseen observer counting her allies — warning you that when the Second Age dawns, Celebrimbor's hunger for perfection will be far easier to court than Finarfin's suspicious daughter.",
                        "next": "enc_154",
                        "des": ("pGaladriel_Guile", 0.45, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("p2Cel_Galadriel_Sauron", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your cool long-range study of the Noldorin princes breaks off abruptly as blinding white Valarin lightning rips straight down across Thangorodrim's jagged crest and Ancalagon's deafening, sky-splitting roar shakes every surviving iron battlement across the burning plains of the North.",
                        "next": "enc_153",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("pGlaurung_Autonomy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_153",
        "title": "Ancalagon the Black Breaks Upon Thangorodrim",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.98, "Autonomy_Fealty", "Greater Than or Equal To", -0.98),
        "prose": (
            "At the final extremity of the war, Morgoth breaks the iron seals of his deepest subterranean "
            "slag-pits and looses a roaring tempest of winged fire-dragons never seen before in Arda — "
            "led by Ancalagon the Black, mightiest serpent ever bred in Middle-earth. Forked lightning "
            "splits the black ash-clouds as the startled Valarin host is hurled backward across scorching "
            "Anfauglith. Then down out of the western stars dives Eärendil aboard gleaming silver Vingilot, "
            "surrounded by Lord Thorondor and all the great hunting eagles of heaven. Through an entire "
            "blazing day and starless night, dragon-fire wrestles Silmaril-flame high above the storm "
            "until, just before sunrise, Eärendil smites Ancalagon broken from the upper air. The colossal "
            "serpent plunges screaming onto the three volcanic towers of Thangorodrim, shattering Morgoth's "
            "mountain-roof into crashing rivers of incandescent rock."
        ),
        "options": [
            {
                "text": "Withdraw your intact discipline out of the collapsing upper galleries, abandoning Morgoth's broken monsters to face Eönwë's final advance alone.",
                "reactions": [
                    {
                        "text": "As three mountain-spires buckle inward in blinding sulfur and crushed basalt, you step cleanly out through a lower ventilation shaft without losing your composure. Brute fire and monstrous bulk just died in one catastrophic crash; you descend toward Angband's broken threshold determined never to build an empire on Morgoth's crude beasts again.",
                        "next": "enc_154",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("pGlaurung_Autonomy", -0.10),
                            ("pMelkor_Fealty", 0.12),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Watching Ancalagon's smoking carcass split the peaks that sheltered Angband for six centuries fills you with chilling clarity: Morgoth invested his final terror in size and spite, leaving nothing behind once heaven struck back. Turning away from the ruin, you prepare to meet the Valar's herald on your own terms.",
                        "next": "enc_154",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.10),
                            ("p2Glaurung_Melkor_Sauron", -0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Even through the deafening roar of three splitting mountain-towers and rivers of molten basalt, a cold, unyielding shard of Morgoth's ancient defiance refuses to kneel inside your chest — hardening your silent vow that one day Middle-earth's skies will answer a subtler, truly unbreakable master.",
                        "next": "enc_154",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.45, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pause beneath the showering volcanic rock to salvage fire-tempered dragon-scale and secret foundry-tallies before Angband's roof caves in.",
                "reactions": [
                    {
                        "text": "With basalt boulders splitting ten paces from your boots, you snatch a fist-sized plate of Ancalagon's molten-tempered hide and your master alloy-index from the cracked iron vault. Even in apocalypse your smith's instinct refuses waste: fire hot enough to melt dragon-scale will one day temper far subtler golden bands.",
                        "next": "enc_154",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pGlaurung_Autonomy", 0.08),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Amid the roaring tremors you also wrench a cold black iron sliver straight from Morgoth's shattered outer gate-hinge — dead metal soaked for six centuries in Melkor's own dispersed potency — sealing it swiftly inside a heavy lead cylinder as raw catalyst for future dark sorceries.",
                        "next": "enc_154",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Slipping cleanly through the choking black ash-curtain with every salvaged bronze ledger and alloy-plate strapped tight beneath your cloak, you glance back once upon Thangorodrim's collapsed smoking crown — carrying away everything truly worth preserving from the First Age's ruined dark forge.",
                        "next": "enc_154",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unfasten the scorched iron war-helm of Gorthaur amid the falling ash and resume the fair, unadorned bearing of Mairon before Eönwë reaches the breach.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.25, "Guile_Candor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.25, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "As Ancalagon's death-smoke clears, you cast off Gorthaur's spiked iron raiment and step out of the collapsing vault tall, luminous, and grave-eyed as in the Spring of Arda. Whether genuine contrition or flawless theater moves your heart, the fair majesty of Mairon still holds enough radiance to make Valarin heralds hesitate.",
                        "next": "enc_154",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.12, ("Domination_Mercy", -0.05, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.10),
                            ("pEonwe_Mercy", -0.10),
                            ("pEonwe_Echo", -0.10),
                            ("p2Eonwe_Aule_Sauron", 0.12),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Dropping the monstrous, spiked visage of Gorthaur feels unexpectedly lighter upon your shoulders than you ever anticipated — as though six heavy centuries of Morgoth's choking sulfur peel away cleanly with the blackened mail, leaving your mind startlingly sharp and calm as the First Age draws its final breath.",
                        "next": "enc_154",
                        "des": ("Domination_Mercy", -0.45, "Morgoth_Echo", -0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("FairForm_Terror", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("pManwe_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Yet beneath your serene, golden Valarin composure, your calculating pulse remains icy and entirely unshaken: a roaring monster clad in spiked iron gets chained beside Morgoth for outer darkness, whereas a grave, repentant architect of Aulë's house earns an unchained audience with Manwë's noble herald.",
                        "next": "enc_154",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pEonwe_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_154",
        "title": "Morgoth Cast Through the Door of Night",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.98, "Autonomy_Fealty", "Greater Than or Equal To", -0.98),
        "prose": (
            "Far beneath the collapsed roots of Thangorodrim, the Host of the West breaks into Angband's "
            "deepest pit. Watching from a cracked basalt gallery, you behold the terrible end of your "
            "former master: Morgoth, once mightiest of all the Ainur, weeping cravenly for pardon as "
            "his feet are hewn from under him, his Iron Crown hammered into a heavy collar for his "
            "neck, and the ancient chain Angainor locked once more around his wrists. Eönwë lifts the "
            "two remaining Silmarils from the soot while Beleriand groans, splits apart, and slides "
            "beneath the roaring western sea. Beyond the Walls of the World, the Valar thrust Morgoth "
            "through the Door of Night into the Timeless Void. Silence falls over the smoking shore — "
            "and Eönwë's shining herald-guard turns toward where you stand alone."
        ),
        "options": [
            {
                "text": "Step out from the cracked basalt in fair, unadorned form to meet Eönwë's gaze — choosing measured abjuration over futile defiance.",
                "reactions": [
                    {
                        "text": "You descend the ash-dusted stairs with bare hands held open, wearing neither sword nor shadow-veil. Seeing Aulë's lost student step calmly from the wreckage of Morgoth's pit, Eönwë lowers his bright sword-point in solemn amazement and bids his spears hold back — opening the hushed, fateful parley that will decide the Second Age.",
                        "next": "enc_155",
                        "des": ("FairForm_Terror", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("pEonwe_Mercy", -0.12),
                            ("pEonwe_Echo", -0.10),
                            ("p2Eonwe_Aule_Sauron", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Your kneeling bow is faultless, your voice steady with measured regret as Beleriand's drowned valleys hiss into steam behind you. Even as Eönwë listens with grave courtesy, half your mind already weighs what terms Valinor will demand — and whether your pride can ever bear judgment in Aman.",
                        "next": "enc_155",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.08, ("Autonomy_Fealty", 0.15, -0.25)),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pEonwe_Mercy", -0.10),
                            ("p2Manwe_Eonwe_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Watching Morgoth dragged whimpering into outer darkness strips away your last illusion about chaos and terror. Stepping into the cold sea-wind before Eönwë's pavilion, you feel a stark, almost dizzying relief that the Iron Crown is gone forever.",
                        "next": "enc_155",
                        "des": ("Domination_Mercy", -0.45, "Morgoth_Echo", -0.45, 0.05),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.12),
                            ("Order_Chaos", 0.10),
                            ("pAule_Mercy", -0.10),
                            ("pManwe_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Slip back behind the falling ash-veil toward the drowning eastern ridges, refusing to kneel in chains before Valinor's herald.",
                "reactions": [
                    {
                        "text": "Morgoth wept for mercy and got his feet hewn off for his trouble; you will not hand your neck to Manwë's jailers. Melted cleanly into grey sea-smoke before Eönwë's spear-ring closes, you pause only on the high eastern pass to hear the Herald's lone summons echoing across the empty shore.",
                        "next": "enc_155",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pEonwe_Echo", 0.12),
                            ("pManwe_Echo", 0.10),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "With Beleriand sinking beneath roaring salt tides, Eönwë's host has its hands full rescuing survivors and guarding the two salvaged Silmarils. Turning eastward into the vast, ungoverned forests of Middle-earth, you realize the Valar are about to abandon this continent to your patience once again.",
                        "next": "enc_155",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pEonwe_Echo", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Yet even across the darkened eastern ridge above the drowning valleys, Eönwë's clear ringing voice finds you cleanly through the salt wind without a trace of hatred — calling Mairon by his oldest Valarin name and forcing one final, unavoidable accounting before you vanish eastward.",
                        "next": "enc_155",
                        "des": ("pEonwe_Mercy", -0.40, "FairForm_Terror", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("pEonwe_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Watch Morgoth's humiliating exile with icily clear eyes, purging his chaotic nihilism from your doctrine while claiming his vacant empire of order.",
                "reactions": [
                    {
                        "text": "You feel not one drop of pity as Angainor's links snap shut around Melkor's wrists. He was a vandal wearing a king's crown, incapable of loving even the matter he conquered. Standing upright amid the ruin, you inherit Middle-earth's dark throne stripped clean of his madness — determined to build where he only smashed.",
                        "next": "enc_155",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.50, 0.12),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Fealty", 0.14),
                        ],
                    },
                    {
                        "text": "The Door of Night slams shut beyond the stars, leaving a vast power vacuum across every unmapped plain east of the Blue Mountains. You step forward to meet Eönwë's herald-banner knowing that surviving this single interview buys you three thousand years to reshape Middle-earth undisturbed.",
                        "next": "enc_155",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Even while despising Morgoth's weeping cowardice in defeat as Angainor binds his wrists, the deep black echo of Arda Marred hums steadily inside your spirit — reminding you calmly that relentless iron will and carefully measured dread remain peerless instruments whenever fair persuasion eventually falters.",
                        "next": "enc_155",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.45, 0.05),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pEonwe_Echo", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Bow your head in genuine, trembling awe as the First Age ends in flame and flood, wondering whether Aulë's prodigal smith could truly be healed.",
                "vis": make_metric_gate("Domination_Mercy", -0.15, "Morgoth_Echo", -0.15, 0.90, "FairForm_Terror", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("pAule_Mercy", "Less Than or Equal To", 0.35, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "For the first time since the Lamps fell, unfeigned grief breaks through your iron composure as Beleriand sinks beneath the foaming sea. Walking unmasked toward Eönwë's golden pavilion, you feel a brief, luminous hope that Manwë's pardon and Aulë's patient anvil might still mend what Mairon broke.",
                        "next": "enc_155",
                        "des": ("Domination_Mercy", -0.50, "pAule_Mercy", -0.45, 0.14, ("Morgoth_Echo", -0.20, -0.35)),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("Domination_Mercy", -0.14),
                            ("Morgoth_Echo", -0.14),
                            ("pAule_Mercy", -0.14),
                            ("pEonwe_Mercy", -0.14),
                            ("p2Aule_Manwe_Sauron", -0.12),
                            ("FairForm_Terror", 0.12),
                        ],
                    },
                    {
                        "text": "Eönwë sees real sorrow in your bright eyes rather than Morgoth's sniveling panic, and his austere brow softens by a shade — granting you the silent, unchained audience before his tent where repentance and wounded pride must finally wrestle.",
                        "next": "enc_155",
                        "des": ("FairForm_Terror", 0.45, "pEonwe_Mercy", -0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pEonwe_Mercy", -0.12),
                            ("p2Manwe_Eonwe_Sauron", -0.12),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                            ("Domination_Mercy", -0.10),
                        ],
                    },
                    {
                        "text": "Yet even as sincere remorse warms your chest, an old Aulëan instinct whispers that a ruined continent still lies bleeding east of the waves — begging the dangerous question of whether healing Middle-earth yourself is nobler than kneeling in Valinor.",
                        "next": "enc_155",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.45, 0.06),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_10_ruin_beleriand"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("pEonwe_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_10_encounters(start_index: int = 139) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_10_ruin_beleriand",
        specs=SPOOL_10_SPECS,
        start_creation_index=start_index,
        act_num=10,
    )

