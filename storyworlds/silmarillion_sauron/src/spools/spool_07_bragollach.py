#!/usr/bin/env python3
"""Spool 07 · Act VII · Dagor Bragollach — The Battle of Sudden Flame (enc_093 .. enc_108).
3-lane braided diamond DAG (16 scenes, 57 options, 171 reactions, 100% reachable from enc_093)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_07_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_093",
        "title": "Dagor Bragollach — The Battle of Sudden Flame",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.98, "Morgoth_Echo", "Greater Than or Equal To", -0.98),
        "prose": (
            "Four hundred years of the Siege of Angband end in a single winter night. From the high "
            "iron barbican below the triple volcanic cones of Thangorodrim, you watch the northern sky "
            "split like black glass as Morgoth unseals his deep magma-sluices without horn or herald. "
            "Rivers of liquid flame roar down across the frost-bound grass of Ard-galen faster than "
            "the swift steeds of Fingolfin can wheel. Behind the blistering tide march ranks of "
            "Balrogs under Gothmog's flaring banner, countless Orc-legions pouring from the dark "
            "sally-ports, and at their glowing prow Glaurung the Golden, Father of Dragons, swollen at "
            "last to full, ruinous majesty. Down in the deep vaulted chamber behind you, Morgoth "
            "broods in triumphant malice, leaving the tactical seams of Beleriand's ruin to your "
            "ice-cool geometry. Three burning fronts cry for your personal hand across the glowing "
            "smoke-plain below."
        ),
        "options": [
            {
                "text": "Direct the central ash-barrages across Ard-galen to trap Hithlum's cavalry before Fingolfin can rally his banners.",
                "reactions": [
                    {
                        "text": "Your signal-horns shift the volcanic vents three degrees westward, boxing Hithlum's horsemen between choking sulfur-banks and molten slag. Watching green leagues wither into glowing crust beneath disciplined timing satisfies your cold sense of proportion, while Gothmog mutters begrudging praise through the smoke.",
                        "next": "enc_094",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", 0.35, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Order", 0.10),
                            ("pGothmog_Order", 0.08),
                            ("pFingolfin_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "You loose a wall of venomous black steam ahead of the fire-rivers, blinding the proud steeds bred from Valinor before a single sword clears its scabbard. The raw terror rolling back from the plain warms Morgoth's shadowed throne and deepens your dread renown.",
                        "next": "enc_094",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.40, 0.08, ("Morgoth_Echo", 0.30, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pFingolfin_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "A sudden east-wind off Ered Wethrin deflects your ash-curtain toward the pine-clad slopes of Dorthonion instead, exposing Angrod's flank towers to an immediate breach. Seizing the unplanned aperture without hesitation, you redirect your forward scouts straight toward the burning highlands.",
                        "next": "enc_095",
                        "des": ("Autonomy_Fealty", 0.45, "pMelkor_Order", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("pGaladriel_Guile", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Drive the heavy Orc-columns and fire-drakes up the northern slopes of Dorthonion against Angrod and Aegnor.",
                "reactions": [
                    {
                        "text": "Your layered assault pins the sons of Finarfin against their own blazing pine-terraces while flanking companies cut off every stair down toward the foothills. Even amid furnace-smoke you admire how cleanly a fortified ridge collapses once its timber feeds the siege.",
                        "next": "enc_095",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.35, 0.14),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("pFinrod_Craft", -0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Riding beneath a veil of storm-shadow alongside Gothmog's vanguard, you shatter the outer watch-cairns of Dorthonion with sorcerous frost-bolts that split Noldorin steel. Morgoth notes your lethal zeal, though Balrog captains eye your rising command with jealous heat.",
                        "next": "enc_095",
                        "des": ("Craft_Sorcery", -0.45, "pGothmog_Terror", -0.35, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Word flashes from your river-bats that Finrod Felagund is racing northward up the Vale of Sirion to relieve his fallen brothers. Leaving Gothmog's captains to butcher the burning pines, you wheel your wolf-riders swiftly west toward the mist-bound Fen of Serech.",
                        "next": "enc_096",
                        "des": ("Guile_Candor", 0.45, "pFinrod_Craft", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("p2Finrod_Melian_Sauron", -0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Slip westward with Draugluin's swift werewolf-packs to seal the Vale of Sirion and ambush Finrod's relieving host.",
                "reactions": [
                    {
                        "text": "Leaving the noisy spectacle of volcanic flame to Glaurung and Gothmog, you lead silent grey packs down the black marshes beside Sirion. Capturing the Lord of Nargothrond alive would break the entire western line cleaner than ten leagues of scorched grass.",
                        "next": "enc_096",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("pFinrod_Craft", -0.10),
                            ("pThingol_Guile", 0.10),
                            ("pUngoliant_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your hounds scent Noldorin silver-mail long before Finrod's outriders pierce the river-fog. Driving them deliberately into the reed-choked pools of Serech, you savor the quiet elegance of a hunter who conquers kingdoms without melting their masonry to cinder.",
                        "next": "enc_096",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.10),
                            ("p2Finrod_Melian_Sauron", -0.10),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Thick basalt cinders and choking volcanic sleet rain down across the western ford before your silent werewolf-packs can cross Sirion, forcing you back toward the smoldering heart of Ard-galen where Hithlum's shattered silver cavalry still reels in blind disarray beneath Thangorodrim's blazing horizon.",
                        "next": "enc_094",
                        "des": ("Morgoth_Echo", 0.45, "pFingolfin_Terror", -0.35, 0.02),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pFingolfin_Terror", -0.08),
                            ("Order_Chaos", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Channel volcanic ley-seams through iron resonance-stakes to steer the lava-rivers intact around reusable roads and quarries.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "Craft_Sorcery", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Hammering inscribed iron pillars into the basalt shelf, you bend two molten torrents away from the firm granite causeways while letting the center of Ard-galen burn. Morgoth desires ash; you quietly preserve the supply-arteries needed to rule Beleriand afterward.",
                        "next": "enc_094",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.12, ("Ring_Anchor", 0.15, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Your geometric earth-wards funnel the white-hot volcanic wave straight up Dorthonion's eastern ravines without cracking the prime iron-veins buried beneath the pine-roots. Even Angrod's dying captains recognize the cold architectural precision of Aulë's renegade amid Melkor's blind, roaring furnace-fury.",
                        "next": "enc_095",
                        "des": ("Ring_Anchor", 0.45, "pMelkor_Order", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Diverting the boiling magma-runoff into the northern marsh seals the southern exits of the Fen of Serech in towering clouds of scalding mist, delivering Finrod Felagund's relieving golden banner straight into your poised ambush along the black river-reeds beneath Tol Sirion.",
                        "next": "enc_096",
                        "des": ("Guile_Candor", 0.45, "p2Finrod_Melian_Sauron", -0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pFinrod_Craft", -0.08),
                            ("pMelian_Order", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_094",
        "title": "Ard-galen Turns to Anfauglith — Gasping Dust",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.98),
        "prose": (
            "By grey, sunless noon the green glory of Ard-galen exists only in Elven laments. You "
            "walk across leagues of vitrified glass and ankle-deep white ash where the grass once "
            "rippled beneath the hooves of Valinor's swift horses; henceforth even Orcs whisper the "
            "plain's new name, Anfauglith, the Gasping Dust. Far to the west against the cliffs of "
            "Ered Wethrin, Hador Goldenhead and his son Gundor have fallen defending the rearguard "
            "at Eithel Sirion, buying Fingolfin and Fingon desperate refuge behind the Shadowy "
            "Mountains. Black fume still twists out of every hoof-print as charred banners crumble "
            "to soot around your iron-shod boots. Looking across the sterile desert Morgoth made in "
            "spite, you weigh what this boundless ruin means for the fortress behind you and the "
            "stricken High King ahead."
        ),
        "options": [
            {
                "text": "Send swift riders and carrion-hawks to taunt Fingolfin's watch-towers at Eithel Sirion, goading the High King toward rash despair.",
                "reactions": [
                    {
                        "text": "Your winged heralds cast scorched remnants of Dorthonion's banners beneath the walls of Barad Eithel, shouting that every son of Finarfin is dead and Beleriand drowned in fire. Before dusk, scouts report a solitary silver rider bursting madly across the ash.",
                        "next": "enc_097",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", -0.40, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pFingolfin_Terror", -0.14),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Cold psychological calculus works faster than ten siege-engines: breaking a proud king's hope turns his own valor into a blade against his people. Watching Fingolfin's banners scatter along the western ridge, you savor the mastery of ruined minds.",
                        "next": "enc_097",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Yet your sharp mockery carries too fierce a sting: Fingolfin answers not by kneeling behind the walls of Hithlum, but by spurring Rochallor straight across the ash toward Angband's iron door, forcing you to race back beneath Thangorodrim as the High King's silver horn splits the sky.",
                        "next": "enc_098",
                        "des": ("Morgoth_Echo", 0.45, "pMelkor_Fealty", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("pFingolfin_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "March straight back to Angband's outer gate to audit the spoils, tally losses, and witness Morgoth's reception of victory.",
                "reactions": [
                    {
                        "text": "You return to Thangorodrim's black apron with meticulous casualty rolls and fuel tallies just as a cold silver trumpet rings across the choking ash. Beside the iron gate, you witness Morgoth's vast shadow flinch at a single mortal Elf's challenge.",
                        "next": "enc_098",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.40, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "The senseless waste of fertile highland pastureland into lifeless choking slag privately repels your old Aulëan eye for clean proportion. Standing before Angband's black gate as Fingolfin draws glittering Ringil, you begin measuring with icy clarity how deeply Morgoth's nihilistic malice corrodes his own sovereign power.",
                        "next": "enc_098",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.08, ("Morgoth_Echo", -0.10, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pMelkor_Fealty", 0.10),
                            ("pAule_Craft", 0.06),
                        ],
                    },
                    {
                        "text": "Before you can cross Angband's outer iron drawbridge, fleeing Orc-pickets barrel past in shrieking terror, screaming that Oromë the Hunter himself rides across the burning dust in blue-and-silver starfire. You halt calmly upon the black obsidian terrace to watch the lone Elven king approach.",
                        "next": "enc_097",
                        "des": ("FairForm_Terror", 0.35, "pFingolfin_Terror", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.06),
                            ("pFingolfin_Terror", -0.10),
                            ("Domination_Mercy", -0.06),
                            ("pManwe_Echo", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Gather samples of the vitrified ash and poisoned marrow-dust to distill an enduring sorcery of blight and suffocation.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.35, "Morgoth_Echo", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.25, "Domination_Mercy", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Sealing handfuls of Morgoth-tainted cinder inside black iron phials, you discover how Arda Marred's poison lingers inside stone long after flames die. Even as you pocket the formula for dead landscapes, hooves of lightning thunder past toward Angband's gate.",
                        "next": "enc_097",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", -0.40, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pUngoliant_Anchor", 0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Extracting the distilled bitterness of Anfauglith's vitrified ash teaches you how to weaponize creeping dread without burning whole productive kingdoms into sterile cinder — a cold leap from Melkor's blind waste to your own cleaner sorcery, proven moments later beneath Angband's scarred iron doors.",
                        "next": "enc_098",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "The caustic dust stains your pale knuckles grey and wakes an echo of Ungoliant's dry hunger inside your veins. Turning northward toward the clash of Grond and Ringil, you feel Mairon's clean forge recede another league behind you.",
                        "next": "enc_098",
                        "des": ("FairForm_Terror", -0.45, "pUngoliant_Anchor", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pUngoliant_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pAule_Craft", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_095",
        "title": "Dorthonion Overrun — Angrod and Aegnor Fall",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Across the resin-scented highland terraces of Dorthonion, the Battle of Sudden Flame "
            "burns hottest and most mercilessly. Angrod and Aegnor, the golden-haired sons of "
            "Finarfin, stand shoulder to shoulder with Bregolas, Lord of the House of Bëor, holding "
            "the steep northern cairns against suffocating fire-smoke and surging Orc-hordes until "
            "the very pines explode in emerald resin-fire around them. By twilight all three lords "
            "lie slain upon the blackened scree, their proud Noldorin watch broken beyond repair; "
            "only Barahir and a ragged handful of mortally wounded woodsmen slip away into the "
            "southern mists. Standing atop the conquered ridge where smoke drifts both east toward "
            "Lothlann's red horizon and north toward Angband's distant roar, you inspect the dead "
            "princes and decide where to press your advantage next."
        ),
        "options": [
            {
                "text": "Recall your elite guard to Angband's outer doors, sensing the sudden seismic tremor of Morgoth's single combat to the north.",
                "reactions": [
                    {
                        "text": "Leaving snarling Orc-captains to strip the fallen Noldor helms and golden mail upon the smoking scree, you glide northward across hot basalt toward the roaring hammer-blows shaking the Iron Mountains. Watching Morgoth bleed in open single combat will yield deeper truth than any highland skirmish.",
                        "next": "enc_098",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.14),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "You first order every surviving border-map, watch-roll, and Noldorin dispatch-ledger salvaged intact from Angrod's burning command-tent before departing north toward Angband's gates. Even in bloody victory, disciplined strategic intelligence outweighs the hollow trophy of severed Elven heads piled in the soot.",
                        "next": "enc_098",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Before your swift column descends Dorthonion's northern escarpment, a scorching roar from the wide eastern plains announces Glaurung's fiery breakthrough past Lothlann's watch-beacons, pulling you swiftly east through resin-smoke to coordinate the proud Father of Dragons along his sweeping flank.",
                        "next": "enc_099",
                        "des": ("Morgoth_Echo", 0.45, "pGlaurung_Autonomy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pGlaurung_Autonomy", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pFeanor_Craft", -0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Sweep eastward off the charred highlands to link your flanking vanguard with Glaurung's drive across Lothlann.",
                "reactions": [
                    {
                        "text": "Driving swiftly down the eastern passes behind blackened Dorthonion, you cut off Maglor's breathless couriers from Himring while Glaurung's molten golden coils roll unobstructed over the burning dry grass. Coordinating Dragon-fire with disciplined encirclement seals the eastern marches cleanly before Fëanor's sons can rally.",
                        "next": "enc_099",
                        "des": ("Order_Chaos", 0.45, "pGlaurung_Autonomy", 0.40, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pGlaurung_Autonomy", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("pFeanor_Craft", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "You leave behind scorched iron markers inscribed with dark runes along Dorthonion's shattered cairns — a cold warning aimed straight at Galadriel in Doriath that her brothers' golden light has failed — before riding into the blistering furnace-wind trailing the Father of Dragons.",
                        "next": "enc_099",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.40, 0.08, ("pGaladriel_Guile", 0.25, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pGaladriel_Guile", 0.12),
                            ("pMelian_Order", -0.08),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "A breathless courier-bat sent by Thuringwethil intercepts you at the smoking ridge-crest bearing urgent tidings: High King Fingolfin stands wholly alone before Angband's iron doors demanding Morgoth's blood in single combat. You wheel your black war-steed swiftly northward to witness the Age turn.",
                        "next": "enc_098",
                        "des": ("Guile_Candor", 0.45, "pUngoliant_Anchor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pFingolfin_Terror", -0.08),
                            ("pMelkor_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stand briefly above Aegnor's bright corpse and claim his unmelted Noldorin blade without letting Orcs defile the dead princes.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.35, "Craft_Sorcery", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.35, "Order_Chaos", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "With one cold word you whip back the snarling Orc-scavengers, studying the faultless Valinorean tempering along Aegnor's hilt. Even as an enemy, clean smithcraft commands respect — a restraint that puzzles Gothmog's captains as you turn east toward Glaurung.",
                        "next": "enc_099",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", -0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("pGothmog_Order", 0.08),
                            ("pGaladriel_Guile", -0.06),
                        ],
                    },
                    {
                        "text": "Examining the delicate Valinorean runes Finarfin's house forged across Aegnor's unmelted crossguard reveals hidden harmonic resonances shared with Finrod's white stone watchtowers along the Sirion. Pocketing that quiet architectural insight, you ride swiftly north toward Angband where a far grimmer duel shakes the granite.",
                        "next": "enc_098",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pFinrod_Craft", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your stern iron discipline over the looting Orc-horde earns hushed, shivering dread from your own captains and quiet, startled curiosity from Melian's distant border-watchers southward — proof that not every lieutenant marching under Angband's black standard revels in mindless, unmeasured slaughter.",
                        "next": "enc_099",
                        "des": ("FairForm_Terror", 0.40, "pMelian_Fair", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Fair", 0.10),
                            ("pMelian_Order", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_096",
        "title": "Finrod Rescued by Barahir in the Fen of Serech",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Mist coils thick as milk over the black reeds and sunken pools of the Fen of Serech, "
            "where River Sirion slows beneath the western crags of Dorthonion. Here your swift "
            "werewolf-packs and black-fletched spear-companies have encircled the finest prize of "
            "all Beleriand: Finrod Felagund, Lord of Nargothrond, cut off from his main host while "
            "riding north to aid his dying brothers. His golden-helmed guard shrinks toward a drowned "
            "causeway, nearly spent — when out of the burning pine-smoke charges a mortal captain "
            "named Barahir of the House of Bëor. Forming an iron wall of spears with his rugged Men, "
            "Barahir hacks straight through your closing net, buys Finrod room to break southward "
            "into the Pass, and receives from the king's own hand a silver ring of twin emerald-eyed "
            "serpents. Through torn mist you watch both the white watchtower ahead and the fleeing "
            "king's oath."
        ),
        "options": [
            {
                "text": "Let Finrod flee southward while you study Minas Tirith's approaches and map every blind bend of the Pass of Sirion.",
                "reactions": [
                    {
                        "text": "A single wounded Elven king means far less than the carved stone key controlling all of western Beleriand. Halting your breathless werewolf-packs cleanly at the river's misty lip, you measure the bridge-spans, churning current-speeds, and watch-fires of Orodreth's white keep with quiet, predatory patience.",
                        "next": "enc_100",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("p2Finrod_Melian_Sauron", -0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "You mark the exact glint of the twin-serpent ring Finrod pressed into Barahir's bloody palm — filing away both the mortal's face and the Noldor oath as future leverage before advancing toward the unbroken fortress in the stream.",
                        "next": "enc_100",
                        "des": ("Ring_Anchor", 0.45, "pThingol_Guile", 0.35, 0.08, ("Guile_Candor", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pThingol_Guile", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Before your careful river-reconnaissance concludes, Thuringwethil drops out of the smoky storm-wrack shrieking that High King Fingolfin rides wholly alone across the ash of Anfauglith to challenge Morgoth himself. You turn back north at once to witness the fateful duel's opening.",
                        "next": "enc_097",
                        "des": ("Morgoth_Echo", 0.45, "pUngoliant_Anchor", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("pFingolfin_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash Draugluin's pack directly upon Barahir's spearmen to punish mortal insolence before wheeling back toward Angband.",
                "reactions": [
                    {
                        "text": "Your great grey wolves tear through the rear of Barahir's shield-wall in boiling marsh-water, slaying half his house even as the stubborn captain drags his remnant up into Dorthonion's crags. Blood-spattered and cold, you ride north toward Fingolfin's trumpet-call.",
                        "next": "enc_097",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.14),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Short-lived mortals who dare stand with rough iron spears between a Maia and his royal quarry deserve swift, unsparing eradication. Though Barahir escapes with twelve bloodied survivors into Dorthonion's high heather, your fierce pursuit stamps paralyzing terror across every refugee fleeing toward Hithlum and Angband's border.",
                        "next": "enc_097",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.35, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pGothmog_Terror", -0.10),
                            ("pLuthien_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "The furious marsh-skirmish drives your own forward vanguard straight down the misty riverbank to the northern ford beneath Minas Tirith, where Orodreth's pale carved battlements loom wholly unbreached across the roaring rapids, daring you to test Finrod Felagund's finest stone craft.",
                        "next": "enc_100",
                        "des": ("Order_Chaos", 0.40, "pFinrod_Craft", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("pFinrod_Craft", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Step forward onto a mist-shrouded boulder in tall, fair silhouette to read Finrod's spirit across the water before he vanishes.",
                "reactions": [
                    {
                        "text": "For three heartbeats across the smoking reeds, Finrod Felagund's bright eyes lock with yours. He senses neither brutish Orc nor roaring Balrog, but an ancient, gleaming intellect measuring his songs and his tower — a chill he carries down the Sirion.",
                        "next": "enc_100",
                        "des": ("FairForm_Terror", 0.45, "p2Finrod_Melian_Sauron", 0.35, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pMelian_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "Reading the cadence of Finrod's rallying hymn reveals the exact harmonic key he once sang into Minas Tirith's foundations. You smile softly as his horse vanishes in the reeds — already knowing how his bright tower can be unstrung.",
                        "next": "enc_100",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Seeing a fragile mortal captain bleed freely to ransom an immortal Elven king briefly baffles your austere calculus of power; turning northward as distant silver horns echo across Anfauglith, you wonder what stubborn madness makes Ilúvatar's Children cherish sworn oaths above bare survival.",
                        "next": "enc_097",
                        "des": ("Domination_Mercy", -0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pLuthien_Mercy", -0.08),
                            ("pAule_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bind a whisper-wraith to the reeds where Barahir's blood fell, forging an unseen scent-thread back to every future camp of his house.",
                "vis": make_metric_gate("Craft_Sorcery", -0.20, "Guile_Candor", 0.20, 0.85, "Morgoth_Echo", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Pressing a black iron needle into the crimson marsh-mud, you bind a cold necromantic tether to the bloodline of Bëor. Wherever Barahir hides his remnant in Dorthonion, your phantoms will smell their grief — a snare already closing as you advance on Tol Sirion.",
                        "next": "enc_100",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.12, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("pLuthien_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "The cold necromantic thread sings softly inside your closed palm like a plucked iron bowstring, confirming at once both Barahir's desperate flight up Dorthonion's rocky ravines and the surprisingly thin silver ward-web guarding Orodreth's narrow stone bridge just downriver.",
                        "next": "enc_100",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "The freshly woven blood-spell drinks cold volcanic fire from the northern horizon just as Fingolfin's desperate silver challenge shatters the dark silence before Angband, drawing your calculating attention swiftly back toward Thangorodrim's trembling outer gate and the Vala hesitating behind it.",
                        "next": "enc_097",
                        "des": ("Morgoth_Echo", 0.45, "pFingolfin_Terror", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pFingolfin_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_097",
        "title": "Fingolfin Rides Alone in Madness to Angband",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.98, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Across the smoking desert of Anfauglith rides a solitary white horse swift as winter "
            "wind. Seeing Dorthonion blackened and believing the utter ruin of the Noldor has come, "
            "High King Fingolfin has mounted Rochallor in wild, radiant wrath, bearing his blue "
            "shield starred with crystal and Ringil glittering like frozen starlight. Orc-divisions "
            "scatter howling into trenches, mistaking him for Oromë the Hunter come out of the West. "
            "At the very iron doors of Angband he sounds his clear silver horn, smites the gate, and "
            "calls Morgoth craven and lord of thralls before every captain of the North. Inside the "
            "vast soot-hung hall beside you, Morgoth stiffens on his iron throne — the sole Vala who "
            "knows fear — trapped between his own dread and the scornful silence of his Balrogs and "
            "chieftains."
        ),
        "options": [
            {
                "text": "Counsel Morgoth coolly to go forth in iron armor and answer the challenge himself, knowing refusal will shatter his dread.",
                "reactions": [
                    {
                        "text": "Your quiet, measured logic leaves Morgoth no escape: a Dark Lord who hides from one lone Elf forfeits mastery over every Orc and Balrog in Angband. Taking up Grond with a venomous glare toward you, Morgoth marches out to bleed beneath Thorondor's sky.",
                        "next": "enc_101",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.14),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", 0.12),
                            ("pFingolfin_Terror", -0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Every Balrog and Orc-captain gathered in the soot-hung iron hall hears the unblinking clarity of your verdict. Whether Fingolfin breaks beneath Grond or Morgoth suffers bleeding scars that drive him underground forever, your standing as the sole cool intellect in Angband rises unmistakably.",
                        "next": "enc_101",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.40, 0.08, ("Autonomy_Fealty", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Before stepping out through the booming iron doors, Morgoth pauses beside your shoulder with burning, resentful hatred and whispers coldly that once this troublesome duel ends, your clever Aulëan tongue shall prove its worth against Finrod's unbroken white watchtower upon Tol Sirion.",
                        "next": "enc_102",
                        "des": ("pMelkor_Fealty", -0.40, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Fealty", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Offer to step onto the smoking threshold in Morgoth's stead and break the High King with sorcery and iron.",
                "reactions": [
                    {
                        "text": "Morgoth snarls in jealous fury that no Maia shall usurp his crown's duel, yet your audacious fealty pleases his bruised vanity. When he limps back from the slaughter, he remembers who stood ready and hands you sole command over the Pass of Sirion.",
                        "next": "enc_102",
                        "des": ("pMelkor_Fealty", -0.45, "Domination_Mercy", 0.40, 0.14),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pMelkor_Fealty", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("pMelkor_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog sneers that you could never endure Ringil's frost-edge, yet even the Lord of Balrogs blinks at your icy poise. Morgoth waives you aside for his own combat — marking you instead for the subtler conquest waiting on Tol Sirion.",
                        "next": "enc_102",
                        "des": ("FairForm_Terror", -0.40, "pGothmog_Terror", -0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.12),
                            ("p2Gothmog_Melkor_Sauron", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Standing on the outer sill as Morgoth brushes past you like a falling black mountain, you watch Fingolfin's star-bright shield gleam against the iron dark — witnessing both the High King's doom and the coming plunge of great wings from the Crissaegrim.",
                        "next": "enc_101",
                        "des": ("FairForm_Terror", 0.40, "pFingolfin_Terror", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("pFingolfin_Terror", -0.10),
                            ("pManwe_Echo", -0.06),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Hold absolute silence beside the obsidian pillar, watching Morgoth's concealed dread and noting every crack in his majesty.",
                "reactions": [
                    {
                        "text": "No flattery, no counsel — only two unblinking golden eyes recording how a Vala's hand trembles upon the iron haft of Grond. As the battle unfolds outside and Thorondor stoops from the grey cloud, you realize Melkor's reign has already passed its zenith.",
                        "next": "enc_101",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("pMelkor_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your stillness unnerves Morgoth more than Gothmog's clamor ever could. After the iron doors clang shut behind his bleeding victory, he sends you swiftly south to Tol Sirion — eager to keep your measuring gaze away from his crippled limp.",
                        "next": "enc_102",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Fealty", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Watching the gleaming silver horn lift defiantly before the towering black cliff awakens a strange, cold respect deep inside your austere breast: Fingolfin throws away his throne and his life in magnificent folly, yet refuses to kneel before chaos or ruin.",
                        "next": "enc_101",
                        "des": ("Domination_Mercy", -0.40, "pFingolfin_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("pFingolfin_Terror", 0.08),
                            ("pAule_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Secretly veil the western battlements in silent shadow-wards so no Orc-archer dares loose a cowardly arrow and spoil the omen.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.10, "FairForm_Terror", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Your unseen ward freezes fifty bowstrings along the parapets, ensuring Morgoth faces Ringil wholly alone without cheap interference. When the scarred tyrant returns lame and furious, he owes his unbroken prestige — and his sudden exile underground — entirely to your quiet orchestration.",
                        "next": "enc_102",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.45, 0.12, ("Autonomy_Fealty", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Keeping the single combat stark, silent, and untainted by cowardly Orc-arrows also leaves the grey northern sky unclouded above the smoking hammer-pits — where Thorondor's vast pinions soon stoop from Crissaegrim to carve an indelible black furrow down your master's proud brow.",
                        "next": "enc_101",
                        "des": ("Autonomy_Fealty", 0.45, "pManwe_Echo", -0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pManwe_Echo", -0.08),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog catches the faint metallic hum of your shadow-ward along the iron embrasures and understands in a single blazing flash that you deliberately let Morgoth bleed alone to measure his weakening armor — deepening the bitter cold war simmering inside Angband's court.",
                        "next": "enc_102",
                        "des": ("pGothmog_Order", 0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_098",
        "title": "Seven Wounds — Watching Morgoth Grow Lame Forever",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Before the soot-stained gates of Angband, Grond the Hammer of the Underworld falls like "
            "a thunderbolt, tearing three smoking craters in the vitrified plain. Yet like a lightning "
            "spark beneath a collapsing cliff, Fingolfin springs aside again and again, and seven "
            "times Ringil bites deep into Morgoth's iron-plated flesh. Seven times the mightiest "
            "Power in Eä cries aloud in agony while black steaming ichor puddles in the craters and "
            "ten thousand Orcs groan face-down in the dust. Even when weariness trips the High King "
            "at the crater's lip and Morgoth's vast iron boot crushes his neck, Fingolfin drives his "
            "dying blade deep through the Dark Lord's left foot. Watching from the rampart beside "
            "Gothmog, you witness a revelation no song in Valinor could teach: by pouring his essence "
            "into brute matter, Melkor has grown bound, fragile, and lame forever."
        ),
        "options": [
            {
                "text": "Study the exact metaphysics of Morgoth's bleeding flesh, filing away the fatal peril of dispersing power carelessly into Arda.",
                "reactions": [
                    {
                        "text": "While Gothmog roars in savage triumph over Fingolfin's crushed shield, your mind locks onto the black blood steaming on the granite. Morgoth spent himself across a whole world and grew vulnerable to a mortal sword; when you forge an anchor of power, it shall be focused, portable, and indivisible.",
                        "next": "enc_102",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.14, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Recognizing Morgoth's permanent diminishment settles an icy clarity in your chest. You descend to attend his limping return with faultless courtesy — ready to claim command of the Pass of Sirion while he retreats into the deep dark.",
                        "next": "enc_102",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Understanding how deeply terror now governs both Angband's cowering legions and Beleriand's broken lords gives you an immediate tactical weapon: before Morgoth even limps back to his iron seat, you begin weaving a sorcerous cloud of dread aimed straight at Orodreth's white watchtower.",
                        "next": "enc_103",
                        "des": ("Craft_Sorcery", -0.45, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pFinrod_Craft", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Harvest the terror radiating from the High King's death-cry and carry it straight southward against Orodreth's garrison.",
                "reactions": [
                    {
                        "text": "No battering-ram strikes harder than the knowledge that the bravest king of the Noldor lies dead before an unbreached gate. Gathering that cold despair into a rolling shroud of shadow, you march swiftly down the Pass of Sirion to break Minas Tirith without losing a legion.",
                        "next": "enc_103",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.45, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pFingolfin_Terror", -0.12),
                            ("pFinrod_Craft", -0.10),
                        ],
                    },
                    {
                        "text": "You whip your eager wolf-captains down the western mountain slopes while the acrid smoke of Fingolfin's three crater-pits still hangs bitter on the freezing north wind, turning the High King's death-grief itself into a bloodless, suffocating siege-weapon against Finrod's shaken brother.",
                        "next": "enc_103",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("p2Finrod_Melian_Sauron", -0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Morgoth halts your southern departure with a curt, grinding iron summons: before any host marches down the Pass of Sirion, his wounded pride demands that you kneel openly inside the black subterranean vault and receive his formal dark seal over the western campaign.",
                        "next": "enc_102",
                        "des": ("pMelkor_Fealty", -0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Fealty", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("pMelkor_Order", 0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Attend Morgoth's limping return inside the iron hall with smooth solicitude, binding his wounded heel in cooling shadow-balm.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "pMelkor_Fealty", "Less Than or Equal To", 0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "FairForm_Terror", "Greater Than or Equal To", -0.40),
                "reactions": [
                    {
                        "text": "Your cool palms soothe the searing starlight burn left by Ringil without ever healing its deep Valarin ache. Grateful yet ashamed before his Balrogs, Morgoth invests you immediately with command over Tol Sirion to keep his most capable minister busy abroad.",
                        "next": "enc_102",
                        "des": ("Guile_Candor", 0.50, "pMelkor_Fealty", -0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pMelkor_Fealty", -0.12),
                            ("pMelkor_Order", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Touching the cursed wound lets you feel the frayed seams of Morgoth's vast, rotting fëa firsthand. Stepping out of the smoky vault toward Tol Sirion, you know with chilling certainty that one day you will outlast your master.",
                        "next": "enc_102",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "Even the cooling shadow-balm you brew for Morgoth's charred heel doubles as an exquisite sorcerous catalyst: drawing off a cold trace of that blackened Valarin pain, you weave a choking phantom-mist ready to roll silently down the granite gorge of Sirion.",
                        "next": "enc_103",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Confront Gothmog on the rampart as the Orcs cower, asserting that brute fire broke Ard-galen while sorcery alone shall conquer Beleriand.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.05, "Domination_Mercy", "Greater Than or Equal To", -0.10),
                "perf": make_metric_gate("Order_Chaos", 0.20, "FairForm_Terror", -0.15, 0.90),
                "reactions": [
                    {
                        "text": "Gothmog's flame-whip cracks inches from your silver cloak, yet you do not blink: 'Your Balrogs bleed legions against stone walls; give me one twilight and I shall empty Finrod's white tower without swinging a ram.' The wager carries you straight toward Tol Sirion.",
                        "next": "enc_103",
                        "des": ("Autonomy_Fealty", 0.50, "pGothmog_Order", 0.40, 0.12, ("Order_Chaos", 0.25, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Word of your razor-cold challenge to the Lord of Balrogs reaches Morgoth's deep iron dais before the crater-dust even settles; darkly amused to pit his fiery war-captain against his cool sorcerer-steward, the Dark Lord summons you below to claim the Sirion warrant openly.",
                        "next": "enc_102",
                        "des": ("p2Melkor_Gothmog_Sauron", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Melkor_Gothmog_Sauron", 0.14),
                            ("pMelkor_Order", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Terror", -0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Standing down the towering Lord of Balrogs in full view of the trembling Orc-hosts cements an icy, unchallenged dread around your name — the decisive dark hour when Angband's lower galleries begin whispering 'Gorthaur' far softer and more fearfully than 'Gothmog'.",
                        "next": "enc_103",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pGothmog_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_099",
        "title": "Glaurung Sweeps Lothlann and the Gap of Maglor",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "East of burning Dorthonion, the wide empty plain of Lothlann lies wrapped in sheets of "
            "sulfur-yellow flame. Here Glaurung, Father of Dragons, strides at last in full, "
            "terrible maturity — his armored flank gleaming like molten bronze, his breath turning "
            "Maglor's proud cavalry into stumbling torches. The Gap of Maglor breaks wide open; "
            "Celegorm and Curufin are hurled out of the Pass of Aglon toward Nargothrond; Caranthir "
            "abandons Lake Helevorn for the southern crags of Amon Ereb; only Maedhros performs "
            "desperate deeds of iron valor to keep the high fortress of Himring standing like a lone "
            "reef in a sea of fire. Riding along the scorching flank beside the great Worm's coiled "
            "shadow, you catch the glint of Glaurung's cold, mocking golden eyes — a proud rival "
            "servant of Morgoth who delights in unmaking every careful boundary you prefer to govern."
        ),
        "options": [
            {
                "text": "Parley coldly with Glaurung amid the embers and steer his advance toward Himring while you return north to Angband's wounded court.",
                "reactions": [
                    {
                        "text": "You match the Father of Dragons gaze for unblinking gaze without letting his gold-rimmed spell touch your mind. Satisfied to keep Maedhros pinned east while you claim political dominance at Angband, you wheel northward just as vast eagle-wings shadow Thangorodrim.",
                        "next": "enc_101",
                        "des": ("Autonomy_Fealty", 0.45, "pGlaurung_Autonomy", 0.40, 0.14),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pGlaurung_Autonomy", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pFeanor_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "Glaurung hisses amused contempt for your neat maps and supply-trains, boasting that fire alone settles Elven pride. Leaving the arrogant Worm to scorch empty heather, you hasten back to Angband where Morgoth's own scars open a far larger door.",
                        "next": "enc_101",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.08, ("pGlaurung_Autonomy", 0.20, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pGlaurung_Autonomy", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Observing how Glaurung's cold golden gaze paralyzes seasoned Noldorin cavalrymen without lifting a single armored claw sparks a sharper sorcerous design inside your mind — a vast, insidious cloud of spirit-terror you carry westward at once against Orodreth's gleaming white watchtower.",
                        "next": "enc_103",
                        "des": ("Craft_Sorcery", -0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("pFinrod_Craft", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave Glaurung to ravage the eastern marches and drive your shadow-host swiftly west to crush Orodreth's watch on Tol Sirion.",
                "reactions": [
                    {
                        "text": "Let the Sons of Fëanor bleed upon Himring's cold stone while you claim the true strategic hinge of Beleriand. Marching west beneath rolling banks of sorcerous dusk, you bring a quieter, deadlier dread straight to the rapids of Sirion.",
                        "next": "enc_103",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pFeanor_Craft", -0.08),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("pFinrod_Craft", -0.10),
                        ],
                    },
                    {
                        "text": "As Celegorm and Curufin flee bruised and furious down the southern roads into Nargothrond, you anticipate the bitter factional poison their proud tongues will sow inside Finrod's halls — striking swiftly first at Minas Tirith to sever Nargothrond's northern eyes altogether.",
                        "next": "enc_103",
                        "des": ("Guile_Candor", 0.50, "p2Melian_Thingol_Feanor", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("pThingol_Guile", 0.10),
                            ("pFinrod_Craft", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "A piercing scream of high mountain sky-wind arrests your western column before it clears Dorthonion's blackened rim: Thorondor of the Crissaegrim has struck Morgoth's face before Angband's open doors. You turn north swiftly to read the sudden tremor shaking your master's court.",
                        "next": "enc_101",
                        "des": ("Morgoth_Echo", 0.40, "pManwe_Echo", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("pManwe_Echo", -0.08),
                            ("pMelkor_Fealty", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Test your Maia will directly against Glaurung's hypnotic stare, bending the proud Dragon's flank-march to your exact timetable.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.30, "Morgoth_Echo", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Golden dragon-fire ripples along Glaurung's throat, yet your cold Maiarin gaze presses down upon his ancient spirit like an iron yoke until the Worm bows his horned skull a single grim inch. Having tamed Morgoth's proudest beast, you march west toward Tol Sirion.",
                        "next": "enc_103",
                        "des": ("Domination_Mercy", 0.50, "FairForm_Terror", -0.45, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pGlaurung_Autonomy", -0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Even though Glaurung yields the eastern ridge-line to your cold timetable without scorching your escort, his venomous dragon-memory marks you forever as an encroaching rival. Returning north to Angband's scarred hall, you weigh how carefully you must guard your future seat from dragon-envy.",
                        "next": "enc_101",
                        "des": ("pGlaurung_Autonomy", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGlaurung_Autonomy", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "The brief, scorching locking of Maiarin will against dragon-spirit leaves the dry metallic tang of golden glamour upon your tongue — an exact practical lesson in mind-clouding terror that makes breaking Orodreth's white watchtower upon Tol Sirion almost effortless.",
                        "next": "enc_103",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_100",
        "title": "The Pass of Sirion Stands Unbroken Before Orodreth",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Though Ard-galen lies dead in choking ash and Dorthonion's pines smolder into night, "
            "the chief western gateway into Beleriand refuses to break. Rising clean and luminous "
            "from the churning white rapids of River Sirion stands Tol Sirion, crowned by Finrod "
            "Felagund's watchtower of Minas Tirith and commanded now by his steadfast brother "
            "Orodreth. Its pale carved masonry catches the grey highland storm-light like a lone "
            "spear of Valinor planted against Angband's tide. Behind its shielded causeway, refugees "
            "from Hithlum still slip southward toward Nargothrond and the silver mist of Melian's "
            "Girdle around Doriath. Every Orc-charge that rushes the narrow stone bridge is pinned "
            "and drowned by disciplined Noldorin archery. Watching from the shadowed eastern cliff, "
            "you admire Finrod's clean stone geometry — and calculate how cleanly to make it yours."
        ),
        "options": [
            {
                "text": "Bypass Angband's slow politics and launch a swift night-assault of phantoms and wolves directly across the Sirion rapids.",
                "reactions": [
                    {
                        "text": "Why beg iron charters from a brooding throne when the prize gleams two bowshots away? Under moonless sleet you wrap the white spire in suffocating dread, sending Orodreth's stunned defenders fleeing southward while you stride unbroken over Finrod's threshold.",
                        "next": "enc_104",
                        "des": ("Autonomy_Fealty", 0.50, "FairForm_Terror", -0.40, 0.14),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("pFinrod_Craft", -0.12),
                        ],
                    },
                    {
                        "text": "Striking along the exact hidden acoustic seam you once read in Finrod's pale Valinorean stonework, your silent shadow-song fractures the garrison's steadfast courage without chipping a single graceful marble arch. You stride coolly onto the island bridge claiming an unscarred, luminous fortress.",
                        "next": "enc_104",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.08, ("Domination_Mercy", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("p2Finrod_Melian_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Orodreth's resolute Noldor archers hold the inner portcullis against your first dark wave of wolves and sleet, forcing you to withdraw northward to Angband for Morgoth's formal seal and Draugluin's reinforced werewolf-packs before returning to finish the western breach cleanly.",
                        "next": "enc_102",
                        "des": ("pMelkor_Order", 0.40, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pMelkor_Order", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pFinrod_Craft", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Return first to Angband with exact blueprints of Tol Sirion to extract formal sole lordship of the Pass from Morgoth.",
                "reactions": [
                    {
                        "text": "Capturing a strategic river-fortress without Morgoth's formal seal only invites Gothmog's jealous Balrogs to claim the spoils afterward. Laying spotless architectural survey-charts before the shadowy throne of Angband, you secure undisputed, exclusive governance over Tol Sirion and every road winding southward.",
                        "next": "enc_102",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("pMelkor_Fealty", -0.08),
                        ],
                    },
                    {
                        "text": "Your disciplined patience pays double in Angband's smoky court: arriving beneath Thangorodrim just as Morgoth's fresh wounds make him crave a capable shield on his western flank, you obtain both Draugluin's fiercest werewolf-packs and an unchallenged warrant over the entire Pass.",
                        "next": "enc_102",
                        "des": ("pMelkor_Fealty", -0.45, "pMelkor_Order", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Fealty", -0.10),
                            ("pMelkor_Order", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Before your black-winged courier even clears the northern pass, Orodreth's rash sally overextends his bridge-guard into the river-mist; pivoting instantly upon the mortal blunder, you sweep your wolves across the stone arches and seize Finrod's gleaming watchtower on the spot.",
                        "next": "enc_104",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pFinrod_Craft", -0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send a veiled fair-spoken herald to the bridge offering Orodreth safe passage south if he yields the tower undamaged.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.15, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.35, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Orodreth scorns your honeyed parley with silver arrows, yet the soft dread threaded inside your herald's voice lingers like ice in his garrison's ears. By midnight, panic empties the ramparts and you walk across the bridge without a single scorched arch.",
                        "next": "enc_104",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Allowing Orodreth's weeping, broken defenders to stumble alive downriver into Nargothrond plants cold dread far deeper inside Finrod's hidden caverns than a mute pile of corpses ever could — while leaving Minas Tirith's pristine white masonry wholly intact for your dark transformation.",
                        "next": "enc_104",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pFinrod_Craft", 0.10),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Melian's watchful border-sentinels south along Sirion catch the smooth, luminous cadence of your parley and warn King Thingol that Aulë's former artisan walks the river-pass; pausing prudently to fortify your warrant, you ride back to Angband for unanswerable iron backing.",
                        "next": "enc_102",
                        "des": ("pMelian_Fair", 0.40, "pThingol_Guile", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.10),
                            ("pThingol_Guile", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_101",
        "title": "Thorondor Bears Fingolfin's Body — Morgoth's Black Scar",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Before the smoking pits of Angband, Morgoth stoops to break the fallen body of "
            "Fingolfin and cast his bones to the wolves. Then the grey sky splits with a roar like "
            "a falling avalanche: out of the Crissaegrim dives Thorondor, King of Eagles, herald of "
            "Manwë's sleepless eye, his pinions spanning thirty fathoms of cold northern wind. "
            "Before Gothmog's whips or a single black shaft can rise, Thorondor rakes razor talons "
            "straight across Morgoth's proud cheek, snatches the High King's corpse from the Dark "
            "Lord's iron fist, and climbs away toward the Encircling Mountains. Black ichor streams "
            "from a furrow that will burn unhealed till the World's breaking. In silence afterward, "
            "Morgoth limps down into the deepest vaults of Angband, swearing never to step abroad "
            "again — leaving the living frontier of Beleriand wide open to his chief lieutenant's "
            "ambition."
        ),
        "options": [
            {
                "text": "Seize the power-vacuum immediately and march east to choke Dorthonion's shattered pines beneath your own permanent shadow.",
                "reactions": [
                    {
                        "text": "While Morgoth hides his torn cheek in the deepest pit of Angband, you step cleanly into mastery of the northern highlands. Extending webs of cold dread across Dorthonion's blasted slopes, you turn Finarfin's fallen realm into Taur-nu-Fuin — a borderland answering your will alone.",
                        "next": "enc_105",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.14),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pMelkor_Fealty", 0.12),
                            ("pGaladriel_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Morgoth's sudden bloody humiliation before Manwë's soaring eagle convinces you that grand, exposed pride beneath open skies invites ruin. Wrapping Dorthonion's shattered slopes in creeping, invisible pine-shadow builds a far shrewder bastion — silent, suffocating, labyrinthine, and wholly immune to aerial mockery.",
                        "next": "enc_105",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", -0.40, 0.08, ("FairForm_Terror", -0.25, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.10),
                            ("pManwe_Echo", 0.08),
                            ("pMelian_Order", -0.08),
                        ],
                    },
                    {
                        "text": "Yet even as your creeping shadow rolls thickly over Dorthonion's dead pine-timber, furious Orc-runners arrive reporting that Barahir and twelve defiant mortal outlaws still ambush your highland outriders near Tarn Aeluin — drawing your cold scrutiny straight onto the mountain hunt.",
                        "next": "enc_106",
                        "des": ("Domination_Mercy", 0.45, "pMelkor_Order", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("pLuthien_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Answer Morgoth's brooding rage over the eagle-scar by launching a relentless wolf-hunt against Barahir's twelve remaining outlaws.",
                "reactions": [
                    {
                        "text": "A freshly maimed tyrant despises petty mortal defiance worst of all. Offering smoothly to deliver Barahir's severed ring-hand and Finrod's emerald serpent-ring straight to Morgoth's subterranean iron dais, you unleash Draugluin's baying werewolf-hounds across the mist-bound, heather-choked highlands of Dorthonion.",
                        "next": "enc_106",
                        "des": ("Domination_Mercy", 0.45, "pMelkor_Fealty", -0.40, 0.14),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pFinrod_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "Hunting twelve ragged mortal outlaws beneath grey highland storm-clouds keeps you conveniently distant from Angband's stifling, paranoid subterranean court while letting you perfect your own independent web of werewolf-scouts and silent winged spies across every misty northern tarn.",
                        "next": "enc_106",
                        "des": ("Guile_Candor", 0.45, "pUngoliant_Anchor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pUngoliant_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Finding Barahir's weathered woodsmen slippery as highland peat-mist forces you first to poison the living forest itself — twisting Dorthonion's dead pine-valleys into a suffocating labyrinth of nightshade, false paths, and creeping terror where no hunted rebel can breathe clean air.",
                        "next": "enc_105",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stand alone beneath the empty sky where Thorondor vanished, measuring the cold reach of Manwë's distant scrutiny.",
                "reactions": [
                    {
                        "text": "Taniquetil has not wholly forgotten Middle-earth: Manwë's great eagles still watch the smoking passes from hidden peaks. Calculating how to cloak your coming works beneath dense pine-canopies and thick sorcerous clouds, you depart south to transform Dorthonion into Taur-nu-Fuin.",
                        "next": "enc_105",
                        "des": ("Order_Chaos", 0.45, "pManwe_Echo", -0.40, 0.12, ("Guile_Candor", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pManwe_Echo", 0.08),
                            ("p2Aule_Manwe_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "For one piercing breath, the clean rush of Thorondor's silver wind stirs a buried ache for Valinor's cloudless heights — before pride snaps shut like an iron gate and drives you toward the highlands to erase every trace of Noldorin grace.",
                        "next": "enc_106",
                        "des": ("Domination_Mercy", -0.40, "pAule_Mercy", -0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.08),
                            ("p2Manwe_Eonwe_Sauron", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "You record the exact south-westerly heading of Thorondor's vanishing flight toward the sheer peaks of Crissaegrim — filing away a cold suspicion that an unmapped hidden Noldor city still lurks behind those encircling mountains while you march south to darken Dorthonion's eaves.",
                        "next": "enc_105",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("p2Aule_Manwe_Sauron", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Collect a drop of Morgoth's spilled black ichor from the crater's rim before ash buries it, studying its bound Valarin resonance.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.15, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "perf": make_metric_gate("Craft_Sorcery", 0.10, "Morgoth_Echo", 0.25, 0.90),
                "reactions": [
                    {
                        "text": "Sealed tightly inside a cold leaden phial beneath your silver cloak, Morgoth's dark droplet hums with the exact discordant frequency he bled into Arda's foundations. Carrying that forbidden Valarin cipher southward, you prepare to weave both hunter-snares and haunted woods across the highlands.",
                        "next": "enc_106",
                        "des": ("Ring_Anchor", 0.50, "Morgoth_Echo", 0.40, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("pMelkor_Fealty", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Testing one smoking drop of that black Valarin ichor against a green shard of Dorthonion pine proves how swiftly Morgoth-essence warps clean sap into tangled malice — giving you the exact dark catalyst needed for turning sunlit highland timber into dreaded Taur-nu-Fuin.",
                        "next": "enc_105",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pAule_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "You erase every blackened trace from the cracked basalt before Gothmog's suspicious sentries inspect the hammer-pits, smiling thinly beneath your hood: no lesser captain in Angband guesses that you now hold a living alchemical measure of your own master's waning strength.",
                        "next": "enc_106",
                        "des": ("Guile_Candor", 0.50, "p2Gothmog_Melkor_Sauron", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_102",
        "title": "Morgoth Grants You Command Against Minas Tirith of Tol Sirion",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Two winters after the Sudden Flame, Morgoth summons you into his deepest iron hall "
            "beneath Thangorodrim. His vast crown of three burning Silmarils tilts above the black "
            "furrow Thorondor tore across his cheek; his left foot drags heavily over the basalt "
            "dais whenever he shifts upon his seat. Gothmog stands simmering in smoke to his left, "
            "demanding Balrogs and iron battering-rams to smash Orodreth's white watchtower on Tol "
            "Sirion. Yet Morgoth silences the Balrog with one scarred hand and fixes his pale, "
            "suspicious eyes upon you alone: 'The Pass of Sirion still leaks Noldor fugitives into "
            "Doriath and Nargothrond. Take Minas Tirith, Gorthaur. Make its island a snare no Elf "
            "or Man can pass unseen, and hold the western road in my name.' Beneath smooth fealty, "
            "you recognize your first truly sovereign throne."
        ),
        "options": [
            {
                "text": "Accept the seal smoothly and claim both Tol Sirion and the shadowed pine-heights of Dorthonion as one unified march.",
                "reactions": [
                    {
                        "text": "Your crisp logistical case leaves Gothmog voiceless: an island fortress cannot breathe while rebels lurk upon the eastern slopes above it. Morgoth grants you broad dominion over river and ridge alike, empowering you to choke Dorthonion beneath creeping nightshade.",
                        "next": "enc_105",
                        "des": ("Order_Chaos", 0.50, "pMelkor_Order", 0.40, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Kneeling with immaculate grace before the wounded tyrant, you hide the surge of quiet sovereignty rising in your chest. Once Finrod's stone keep wears your black banner, you will rule western Beleriand almost unchecked from Angband's deep shadow.",
                        "next": "enc_105",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.08, ("pMelkor_Fealty", -0.10, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", -0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Before you depart the smoke-choked iron dais, Morgoth leans down on his lame foot to add one venomous rider: root out Barahir's stubborn mortal outlaws in Dorthonion by guile if steel fails — planting the cold first seed of your snare for Gorlim the Unhappy.",
                        "next": "enc_107",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pLuthien_Mercy", 0.08),
                            ("pMelkor_Fealty", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Request sole custody of Angband's phantom-craft and werewolf-broods to conquer the Pass through terror and broken wills.",
                "reactions": [
                    {
                        "text": "Morgoth's scarred mouth twists in cold amusement as he assigns Draugluin's pack and Thuringwethil's silent wings to your exclusive banner. Sweeping Orodreth from Tol Sirion in a single dread-choked dusk, you immediately set subtler phantom-snares for Dorthonion's surviving outlaws.",
                        "next": "enc_107",
                        "des": ("Craft_Sorcery", -0.45, "FairForm_Terror", -0.45, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pUngoliant_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "You promise Morgoth not merely a seized stone bridge, but a laboratory of dread that will strip every secret from Noldor and Edain alike — already studying captured reports of a grieving woodsman named Gorlim wandering near burned homesteads.",
                        "next": "enc_107",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pThingol_Guile", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Marching south down the iron road with great Draugluin padding silently beside your stirrup, you first turn the blasted pine-ridges towering above River Sirion into a choking web of nightshade and delusion before tightening your iron noose around Tarn Aeluin.",
                        "next": "enc_105",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pGothmog_Terror", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Negotiate explicit autonomy over Tol Sirion's garrison so Gothmog's Balrogs cannot meddle in your western stewardship.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("pGothmog_Order", "Greater Than or Equal To", -0.15, "Guile_Candor", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "You remind Morgoth softly that dividing command between fire and sorcery ruined earlier sieges. Irritated yet convinced, the Dark Lord bars Balrogs from crossing the northern ford — handing you an unchallenged western principality from Tol Sirion to Taur-nu-Fuin.",
                        "next": "enc_105",
                        "des": ("Autonomy_Fealty", 0.50, "p2Gothmog_Melkor_Sauron", 0.40, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog stalks furiously out of the vaulted iron court scattering angry white sparks across the flagstones, leaving you wholly free to command your island river-dungeons and highland phantom-snares without clumsy Balrog brutality ever spoiling your most delicate spiritual interrogations.",
                        "next": "enc_107",
                        "des": ("Guile_Candor", 0.45, "p2Melkor_Gothmog_Sauron", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Morgoth catches the crisp edge of sovereign ambition gleaming beneath your courteous petition and narrows his scarred, suspicious eyes — granting your western charter only while quietly planting his own dark informers among the Orc-porters hauling chains south toward blackened Dorthonion.",
                        "next": "enc_105",
                        "des": ("pMelkor_Fealty", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelkor_Fealty", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pledge to preserve Finrod's vaulted stone tower intact rather than razing it, converting Aulëan masonry into an enduring seat of control.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "perf": make_metric_gate("Craft_Sorcery", 0.25, "Order_Chaos", 0.25, 0.90),
                "reactions": [
                    {
                        "text": "Morgoth scoffs contemptuously at sparing Elven stone arches, yet accepts your cool engineering proof that an unscarred island watchtower saves decades of quarry-labor. Seizing Minas Tirith cleanly by pure terror alone, you immediately put its hollow echo-chambers to work breaking Dorthonion's last rebels.",
                        "next": "enc_107",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.12, ("Domination_Mercy", 0.20, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pFinrod_Craft", 0.10),
                            ("pAule_Craft", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Keeping Finrod Felagund's luminous Valinorean geometry wholly intact beneath your snapping black werewolf-banners creates a chilling architectural monument visible for leagues down the foaming Sirion toward Melian's silver woods — and firmly anchors your cold eastern grip over pine-choked Taur-nu-Fuin.",
                        "next": "enc_105",
                        "des": ("FairForm_Terror", 0.40, "pMelian_Order", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pMelian_Order", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Even inside the cool echoing granite rooms of Finrod's captured watchtower, you cannot resist testing how cleanly ancient Aulëan stonework channels subtle necromantic phantoms — turning pale Noldorin walls into a pitiless acoustic mirror built for Gorlim's doomed mortal longing.",
                        "next": "enc_107",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.06),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_103",
        "title": "The Cloud of Fear — Breaking Orodreth's Garrison Without Siege-Rams",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.98, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "You bring no creaking siege-towers and no clanking iron rams down the gorge of Sirion. "
            "Instead, as winter dusk settles into the foaming rapids around Tol Sirion, you ascend "
            "a jagged basalt ledge above the eastern bank, extend your pale hands over the rushing "
            "water, and summon a living cloud of fear. It is no mere mountain fog: you thread the "
            "icy vapor with Maiarin dread, phantom whispers of Angrod and Aegnor burning in "
            "Dorthonion, and the crushing silence of Fingolfin's fallen shield. Coiling smoothly over "
            "the white bridge and up Finrod's silver stairs, the cloud enters every embrasure of "
            "Minas Tirith. Seasoned Noldorin archers drop their unstrung bows and weep; Orodreth "
            "himself reels backward and flees south toward Nargothrond before a single Orc sets foot "
            "upon the causeway. Without losing a legion, you step onto your unbloodied prize."
        ),
        "options": [
            {
                "text": "Turn the victorious werewolf-packs immediately eastward from the newly won island to hunt down Barahir's twelve outlaws.",
                "reactions": [
                    {
                        "text": "Leaving a disciplined iron garrison to hoist your black werewolf-banner atop Finrod's conquered silver spire, you send Draugluin's baying packs sweeping eastward up into Dorthonion's fog before Orodreth's broken rout even reaches Nargothrond's doors. Relentless speed denies Beleriand any breath to recover.",
                        "next": "enc_106",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.45, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pFinrod_Craft", -0.12),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "The sudden bloodless collapse of Minas Tirith stuns Angband's scarred war-captains and proves your invisible sorcery decisively superior to Gothmog's clumsy iron hammers. Riding that cold wave of unchallenged dread, you draw a tightening cordon of tracking-wolves around Barahir's highland lair.",
                        "next": "enc_106",
                        "des": ("FairForm_Terror", -0.45, "pGothmog_Order", 0.40, 0.08, ("Domination_Mercy", 0.35, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("pGothmog_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Among the weeping, half-mad Noldor stragglers left shivering upon the white bridge, your whispering phantoms sift a far sweeter thread of intelligence: one of Barahir's own twelve men still steals back nightly toward a burned highland cottage hunting his lost wife.",
                        "next": "enc_107",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", -0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pThingol_Guile", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pLuthien_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Preserve the lingering phantom-mist inside Minas Tirith's halls to craft an exquisite illusion aimed straight at Gorlim's grief.",
                "reactions": [
                    {
                        "text": "If pure concentrated terror emptied a fortified Noldor watchtower in a single winter twilight, what might tender mortal longing undo? Distilling the leftover mist into a luminous, heartbroken wraith of Eilinel, you plant a quiet lamplit snare deep upon Dorthonion's darkened slopes.",
                        "next": "enc_107",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", -0.45, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pLuthien_Mercy", 0.12),
                            ("p2Finrod_Melian_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "You seal the cold leftover whisper-essence inside carved black crystal basins deep beneath Finrod's captured stone watchtower, steadily perfecting the dark necromantic mastery that twists mortal memory, bright hearth-warmth, and faithful love into unbreakable iron shackles around grieving hearts.",
                        "next": "enc_107",
                        "des": ("Ring_Anchor", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.08),
                            ("pUngoliant_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Before your delicate phantom-snare fully crystallizes among the ruined crofts, howling wolf-scouts drag in urgent word of a daring fresh raid by Barahir's outlaws upon your eastern supply-train, forcing you to loose Draugluin's hungry packs across the foggy highland ridges first.",
                        "next": "enc_106",
                        "des": ("Order_Chaos", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Temper the dread-cloud at the river's southern bend so Orodreth's fleeing survivors carry your terrible fame intact into Nargothrond and Doriath.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.40, "FairForm_Terror", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "You hold your wolves back from slaughtering the stumbling column on the southern bank. Every trembling Elf who reaches Finrod's hidden doors becomes an unpaid herald of your invincibility — while you turn unhindered to hunt Barahir's remnant.",
                        "next": "enc_106",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.45, 0.12, ("Domination_Mercy", 0.05, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("p2Finrod_Melian_Sauron", -0.12),
                            ("pThingol_Guile", 0.12),
                        ],
                    },
                    {
                        "text": "Spared Noldor fugitives spread shivering panic through Nargothrond's deep torchlit halls, convincing Finrod's cautious counselors never to risk another northern march — leaving Barahir and lonely Gorlim wholly abandoned in the black pine-woods to step blindly into your waiting phantom-trap.",
                        "next": "enc_107",
                        "des": ("pFinrod_Craft", -0.40, "pThingol_Guile", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pFinrod_Craft", -0.12),
                            ("pThingol_Guile", 0.12),
                            ("pGaladriel_Guile", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Standing tall in pale, serene silhouette atop Orodreth's abandoned marble parapet as the last trembling Noldor vanish south along Sirion's bank, you savor the clean, icy potency of visible restraint wielded strictly as an instrument of enduring strategic terror.",
                        "next": "enc_107",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pMelian_Fair", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pAule_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_104",
        "title": "Seizing the Watchtower of Finrod — Naming Tol-in-Gaurhoth",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "Your iron-heeled boots echo cleanly across the arched white bridge of Tol Sirion while "
            "Finrod Felagund's blue-and-silver banners still snap in the cold highland wind. Inside "
            "the abandoned watchtower, every rib-vault, spiral stair, and star-lit embrasure bears "
            "the unmistakable poise of Valinorean masonry — clean geometry that pierces you with a "
            "brief, stinging memory of Aulë's sunlit courts before discord began. You waste no hour "
            "on nostalgia. By sundown Finrod's golden harp-crests burn in the courtyard brazier, "
            "black iron standards rise over the spire, and you rename the island Tol-in-Gaurhoth — "
            "the Isle of Werewolves. Draugluin, sire of fanged spirits, paces the lower colonnade; "
            "Thuringwethil folds her spiked bat-wings beneath the high eaves; and deep below the "
            "river-bed you carve soundless circular pits ready to swallow every captive brought "
            "from the darkened highlands."
        ),
        "options": [
            {
                "text": "Unleash Draugluin's newly kennelled packs from Tol-in-Gaurhoth's bridge to sweep Dorthonion clear of Barahir's twelve outlaws.",
                "reactions": [
                    {
                        "text": "The long chilling howl of Draugluin echoes off the foaming granite cliffs of Sirion, announcing a dark new order across all western Beleriand. Your fierce wolf-companies fan out along every highland stream-bed to choke Barahir's rebellion before it inspires Hithlum or Doriath.",
                        "next": "enc_106",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.45, 0.14),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pFinrod_Craft", -0.12),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Using Finrod Felagund's own high white star-lanterns refitted with flickering green corpse-fire to signal werewolf pack movements across twenty leagues of misty highland moorland, you pervert clean Noldorin watch-architecture into the cold geometric nerve-center of an inescapable nocturnal manhunt.",
                        "next": "enc_106",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.08, ("Craft_Sorcery", -0.10, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pUngoliant_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Thuringwethil glides silently back through the high stone arrow-slit with a far subtler prize than muddy blood-trails: she has watched one lone haggard outlaw creeping toward a burned highland cottage every dusky twilight, whispering a dead mortal woman's name.",
                        "next": "enc_107",
                        "des": ("Guile_Candor", 0.45, "pUngoliant_Anchor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pUngoliant_Anchor", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("pLuthien_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Consecrate the deep subterranean pits beneath the river as an interrogation-sanctum and lay a phantom-trap for Barahir's weakest man.",
                "reactions": [
                    {
                        "text": "Granite vaults carved deep beneath the roaring Sirion rapids swallow mortal screams completely while amplifying the cold harmonic resonance of a Maia's commanding voice. Dispatching shadow-weavers into Dorthonion's ruined crofts, you prepare your first exquisite masterwork of spiritual betrayal: Gorlim the Unhappy.",
                        "next": "enc_107",
                        "des": ("Craft_Sorcery", -0.45, "Guile_Candor", 0.45, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pLuthien_Mercy", 0.10),
                            ("pFinrod_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "Why waste Draugluin's prized wolves chasing shadows across foggy highland cairns when simple grief cracks mortal resolve cleaner than iron fangs? Testing the acoustic resonance of your new subterranean chamber, you shape a pale wraith of Eilinel built to break a loyal soldier's heart.",
                        "next": "enc_107",
                        "des": ("Domination_Mercy", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "While your sweating Orc-masons fit heavy iron grates inside the drowned cells below the river, Barahir's brazen outlaws ambush a black-clad courier within sight of your eastern watch-post — compelling an immediate, unsparing wolf-sweep across the mist-choked highland fells.",
                        "next": "enc_106",
                        "des": ("Order_Chaos", 0.40, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Walk the bright inner library Finrod left behind, studying Noldorin star-charts and ward-diagrams before darkening the halls.",
                "reactions": [
                    {
                        "text": "Finrod's parchment scrolls map every hidden ford of Sirion, the contours of Melian's Girdle, and the secret songs of stonework learned in Tirion. Locking the charts inside your personal chest before sending out your highland hunters, you feel Aulë's craft sharpen Gorthaur's eye.",
                        "next": "enc_106",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Among the Noldor garrison's hastily abandoned dispatches you uncover Barahir's neat house-ledger and the exact village-roll of his twelve sworn companions — handing you the forgotten names of every dead wife and burned highland hearth needed to lure Gorlim straight into darkness.",
                        "next": "enc_107",
                        "des": ("Guile_Candor", 0.50, "pFinrod_Craft", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("pThingol_Guile", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Standing briefly amid Finrod's unburned star-charts and silver-bound treatises recalls the serene bright workshops of Valinor before iron pride hardens your jaw once more: clean order belongs solely to whichever sovereign hand proves strong enough to keep its towers standing.",
                        "next": "enc_106",
                        "des": ("Domination_Mercy", -0.40, "pAule_Craft", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("pAule_Craft", 0.10),
                            ("pAule_Mercy", -0.06),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Inscribe a hidden ring of dark sovereignty around the tower's central keystone, binding Tol-in-Gaurhoth's very stone to your fëa.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.00, "Craft_Sorcery", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Pouring a measured thread of your own spirit into the white masonry turns the entire spire into an extension of your vigilance — a prototype of Barad-dûr's dark foundations. Every step on the island vibrates in your veins as you prepare Gorlim's ruin.",
                        "next": "enc_107",
                        "des": ("Ring_Anchor", 0.50, "Autonomy_Fealty", 0.45, 0.12, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pMelkor_Fealty", 0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The spirit-bound watchtower amplifies your sensory vigilance clear across the river-gorge to Dorthonion's highest rocky tarns, allowing you to steer Draugluin's hunting wolf-packs across twenty miles of blind highland fog without ever stepping down from your black-bannered upper gallery.",
                        "next": "enc_106",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Yet anchoring living Maia-spirit straight into Finrod's carved stone carries a hidden structural hazard you only dimly suspect: if a purer song of power ever breaks your mastery over this proud spire, the entire fortress will shudder and crumble down to its bedrock.",
                        "next": "enc_107",
                        "des": ("pLuthien_Mercy", 0.40, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pLuthien_Mercy", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_105",
        "title": "Dorthonion Choked in Pine-Shadow — Taur-nu-Fuin",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.98, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "East of the foaming Pass of Sirion rise the high pine-clad plateaus of Dorthonion, "
            "once crisp with mountain wind and the songs of Finarfin's house. Under your deliberate "
            "hand, no clean breeze blows there anymore. Striding between fire-scarred trunks and "
            "black heather, you weave thick skeins of delusion, phantom lamplight, and creeping "
            "dread straight into the roots and resin of the forest until noon turns twilight-grey and "
            "the very compass-paths twist back upon themselves. Henceforth both Elves and Men shun "
            "its shuddering eaves by a terrible new name: Taur-nu-Fuin, the Forest under Nightshade. "
            "Yet deep among the cold highland boulders near Tarn Aeluin, Barahir and twelve defiant "
            "mortals still refuse to break — mocking Morgoth's victory and stinging your eastern "
            "border patrols with ghostly precision."
        ),
        "options": [
            {
                "text": "Weave an irresistible illusion of hearth-light and a weeping wife inside a ruined farmstead to draw out Barahir's loneliest outlaw.",
                "reactions": [
                    {
                        "text": "Brute Orc-patrols stumble blindly for winters through cold highland heather-fog, yet a grieving mortal man walks unbidden straight into his own bright hope. Shaping the pale, heartbroken phantom of Eilinel behind a glowing cottage shutter, you wait silently among the black firs for Gorlim's footsteps.",
                        "next": "enc_107",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", -0.45, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pLuthien_Mercy", 0.12),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Your tangled pine-labyrinth hides the ruined farmstead from every other outlaw's watchful eye while carrying sweet phantom sighs across the cold autumn wind. Mortal love, you calculate with icy clarity, remains the cleanest lever ever forged to pry open sworn loyalty.",
                        "next": "enc_107",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", 0.35, 0.08, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Craft_Sorcery", -0.10),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Even before your quiet cottage-trap snaps shut among the dead firs, your choking nightshade-forest drives half of Dorthonion's remaining hunted refugees screaming southward over the sheer Gorgoroth rim, leaving your iron mastery of the Pass of Sirion wholly uncontested.",
                        "next": "enc_108",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("pMelian_Order", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Seal the high ridges with patrolling werewolf-rings and black watch-beacons, starving out Barahir's band while securing the Pass.",
                "reactions": [
                    {
                        "text": "Your methodical iron encirclement seals off every highland deer-run, clean spring, and hidden southern footpath winding across darkened Taur-nu-Fuin. As bitter winter closes like clenched wolf-jaws around Tarn Aeluin, you return in cold triumph to your supreme gallery atop Tol-in-Gaurhoth.",
                        "next": "enc_108",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Morgoth demands twelve severed mortal heads from the smoking moors; you deliver an instrument far deadlier — an impassable hundred-league wall of haunted timber severing Doriath cleanly from Himring while cementing your undisputed sovereign authority over the entire Vale of Sirion.",
                        "next": "enc_108",
                        "des": ("Autonomy_Fealty", 0.45, "pMelian_Order", -0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelian_Order", -0.10),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Tightening the silent nocturnal perimeter nets an unexpected, hollow-eyed prisoner creeping toward a ruined crofter's stone wall beneath the black firs — Gorlim son of Angrim, shivering in ragged wool with a hidden secret worth ten whole regiments of Orcs.",
                        "next": "enc_107",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("pLuthien_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Counter-braid Taur-nu-Fuin's creeping border-shadow directly against the outer edge of Melian's silver Girdle to test a fellow Maia's wall.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("pMelian_Order", "Greater Than or Equal To", -0.30, "Ring_Anchor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "South of the precipices of Ered Gorgoroth, your cold pine-shadow brushes against the luminous, woven mist of Doriath. Melian's ancient serenity holds firm without flinching, yet you feel the exact pulse of her enchantment — turning back north to finish Gorlim's snare with sharpened ambition.",
                        "next": "enc_107",
                        "des": ("pMelian_Order", 0.45, "Autonomy_Fealty", 0.45, 0.12, ("FairForm_Terror", 0.05, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelian_Order", 0.12),
                            ("pMelian_Fair", -0.10),
                            ("p2Finrod_Melian_Sauron", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "Melian's quiet, unyielding power turns back your creeping nightshade at Nan Dungortheb's southern lip, confirming cleanly that no mere Orc-host will ever break Doriath — only a subtler ruin hatched inside Elven pride itself. You withdraw north to Tol-in-Gaurhoth in patient, sharpened malice.",
                        "next": "enc_108",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("pThingol_Guile", 0.12),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "The silent, unseen clash of two ancient Maiar across the spider-haunted crags chills every lesser wolf and bird between Sirion and Esgalduin, leaving your shadow-sorcery darker, colder, and sharper as you spring the lamplit cottage-trap upon doomed Gorlim.",
                        "next": "enc_107",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.45, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelian_Fair", -0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_106",
        "title": "Hunting Barahir's Twelve Outlaws Across the Highlands",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Season after bleak season, twelve ragged mortal men refuse to die upon the fog-bound "
            "moors of Dorthonion. Barahir son of Bregor — the very captain who tore Finrod Felagund "
            "from your closing net in the Fen of Serech — leads his fierce son Beren, his nephews "
            "Baragund and Belegund, and nine weathered woodsmen in lightning raids upon your supply-"
            "wagons before vanishing back into the heather around Tarn Aeluin. Down in Angband, "
            "Morgoth rages with crippled fury that a dozen half-starved mortals mock the lord of "
            "Thangorodrim, commanding you to erase them to the last man. Your Orc-companies stumble "
            "blind in peat-mists and fall to quiet highland arrows. Standing atop a rain-slick "
            "outcrop with Draugluin snarling beside your cloak and Thuringwethil circling overhead, "
            "you choose how to snap the final ring around Barahir's secret camp."
        ),
        "options": [
            {
                "text": "Set a whispering phantom-bait along the burned farmsteads to turn one grieving outlaw into the key to Tarn Aeluin.",
                "reactions": [
                    {
                        "text": "Your subtle snare breaks what four winters of wolves could not: lured by the weeping wraith of his dead wife Eilinel, Gorlim betrays Barahir's camp beside Tarn Aeluin. By dawn eleven outlaws lie slain — though Barahir's wild son Beren slips southward into the shadows.",
                        "next": "enc_108",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", -0.40, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pLuthien_Mercy", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Cracking steadfast mortal loyalty from deep inside a grieving heart spares your own Tol-in-Gaurhoth garrison another fruitless, frostbitten winter wading through freezing highland peat-bogs while proving clearly to Angband's jealous captains that one razor-sharp lie outruns a hundred baying tracking-hounds.",
                        "next": "enc_108",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.08, ("Domination_Mercy", 0.30, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Delivering Barahir's severed ring-hand to your triumphant hunters seems to close the bloody highland account cleanly — yet one fierce missing quarry, Beren, ambushes your careless Orc-captain's camp by night, reclaims his father's emerald-eyed serpent ring, and flees south toward Doriath.",
                        "next": "enc_108",
                        "des": ("pLuthien_Mercy", 0.40, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pLuthien_Mercy", 0.12),
                            ("pFinrod_Craft", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash Draugluin's pack in a scorching ring of pine-fire and iron spears to flush every living creature off the highland plateau.",
                "reactions": [
                    {
                        "text": "Walls of smoking brush-fire and howling grey wolves converge upon Tarn Aeluin through the sleet, overwhelming Barahir and his stubborn kin in desperate hand-to-hand carnage. Only his ragged son Beren escapes through the southern crags, leaving the highlands wholly yours.",
                        "next": "enc_108",
                        "des": ("Domination_Mercy", 0.50, "FairForm_Terror", -0.45, 0.14),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Terror", -0.10),
                            ("pLuthien_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "The merciless highland purge satisfies crippled Morgoth's venomous pride deep beneath Thangorodrim and silences Gothmog's smoky sneers about soft, bloodless sorcerers — even if charring another ten leagues of clean pine timber to black stubble quietly offends your colder architectural taste.",
                        "next": "enc_108",
                        "des": ("Morgoth_Echo", 0.45, "pMelkor_Fealty", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("Order_Chaos", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Standing over the cold black waters of Tarn Aeluin as your wolves drag away the fallen outlaws, you feel the chill certainty of iron dominance — scarcely noticing the lone set of mortal tracks slipping south toward Nan Dungortheb.",
                        "next": "enc_108",
                        "des": ("Order_Chaos", 0.40, "Craft_Sorcery", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send Thuringwethil's silent wings to shadow the outlaws' supply-lines southward, mapping every hidden trail toward Thingol's border before striking.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("pUngoliant_Anchor", "Greater Than or Equal To", -0.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Patient aerial surveillance yields double fruit: before your wolves crush Barahir's camp at Tarn Aeluin, Thuringwethil charts every secret shepherd-path threading down past Ered Gorgoroth toward Doriath's silver edge — intelligence you keep strictly in your own Tol-in-Gaurhoth archive.",
                        "next": "enc_108",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.12, ("Order_Chaos", 0.25, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pUngoliant_Anchor", 0.12),
                            ("pThingol_Guile", 0.12),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "When your patient highland encirclement finally snaps shut over the freezing dark waters of Tarn Aeluin, only one desperate lone survivor — Barahir's fierce son Beren — breaks southward down the very spider-choked dread-gorge your silent winged spies already charted.",
                        "next": "enc_108",
                        "des": ("Order_Chaos", 0.45, "pThingol_Guile", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pThingol_Guile", 0.12),
                            ("pMelian_Order", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Preferring silent aerial intelligence over noisy Orcish slaughter deepens Thuringwethil's eerie, watchful devotion to your dark island watchtower while leaving Gothmog and Angband's brooding subterranean court wholly ignorant of how deeply your secret eyes now penetrate southern Beleriand's wooded borders.",
                        "next": "enc_108",
                        "des": ("pUngoliant_Anchor", 0.45, "p2Gothmog_Melkor_Sauron", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pUngoliant_Anchor", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_107",
        "title": "Gorlim the Unhappy and the Phantom of Eilinel",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "Autumn gale keens through the black pines of Taur-nu-Fuin around a solitary ruined "
            "homestead where you have fashioned your cruelest snare. Warm golden lamplight glows "
            "behind a mended shutter, and inside stands a pale, weeping phantom bearing the exact "
            "face of Eilinel — the vanished wife of Gorlim son of Angrim. Drawn by devotion stronger "
            "than dread, Gorlim steps into the clearing and straight into your hunters' iron net. "
            "Dragged in chains to your cold circular hall upon Tol-in-Gaurhoth, the gaunt woodsman "
            "endures scourging without naming Barahir's lair beside Tarn Aeluin. At last you dismiss "
            "the torturers and step down from your obsidian chair in terrible, luminous calm. "
            "Looking into his broken eyes, you know he will trade his honor for a single promise — "
            "and you already know Eilinel lies long dead beneath the ashes."
        ),
        "options": [
            {
                "text": "Offer him an iron-literal bargain: trade Barahir's camp to be reunited with Eilinel, then keep your word by granting him death.",
                "reactions": [
                    {
                        "text": "The instant Gorlim whispers the secret of Tarn Aeluin, your luminous mask drops into wintry scorn. 'She is dead,' you tell him gently, 'and my promise holds true: go swiftly to her.' Your razor-literal cruelty chills even your own captains and delivers Barahir's band to slaughter.",
                        "next": "enc_108",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.45, 0.14, ("FairForm_Terror", -0.15, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pLuthien_Mercy", 0.14),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Keeping the exact letter of a vow while gutting its hope proves the dark elegance of your law. Gorlim dies weeping his betrayal; by moonrise your Orc-hunters butcher Barahir beside Tarn Aeluin, though his son Beren escapes south with Finrod's serpent ring.",
                        "next": "enc_108",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "In the freezing final heartbeat before the iron blade falls across Gorlim's neck, his agonized wraith slips away southward upon the night-wind — carrying a warning dream to Beren beside Tarn Aeluin that will one day draw doom back upon Tol-in-Gaurhoth's bridge.",
                        "next": "enc_108",
                        "des": ("Craft_Sorcery", -0.45, "pLuthien_Mercy", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pLuthien_Mercy", 0.14),
                            ("p2Finrod_Melian_Sauron", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Wear your fairest, silver-voiced Mairon guise and break Gorlim through gentle pity and false absolution until he yields Tarn Aeluin.",
                "reactions": [
                    {
                        "text": "Speaking softly as a grieving healer rather than a tyrant, you convince the exhausted mortal that Barahir's hopeless war only prolongs the highlands' agony. Weeping in hollow relief, Gorlim draws the tarn's ridge-path in the dust before your guards seal his fate.",
                        "next": "enc_108",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("pMelian_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "Discovering how swiftly a stubborn mortal heart surrenders before a fair, sympathetic face sharpens a golden art you will wield two Ages hence before Celebrimbor and Ar-Pharazôn: mercy's luminous mask unlocks inner gates that heated iron tongs never budge.",
                        "next": "enc_108",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.08, ("FairForm_Terror", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pPharazon_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "When you softly reveal Eilinel's long-cold grave and grant the weeping traitor swift execution as promised, even your hardened werewolf-guards recoil half a step from the serene, unblinking grace with which you distill tender compassion into pure venom.",
                        "next": "enc_108",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.12),
                            ("pGothmog_Terror", 0.08),
                            ("pLuthien_Mercy", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Shatter Gorlim's mind directly with sheer Maiarin terror and necromantic fire, wrenching Tarn Aeluin's image raw from his skull.",
                "reactions": [
                    {
                        "text": "You dispense with clever bargains and pour raw, scorching dread straight into the mortal's spirit until the rocky shoreline of Tarn Aeluin flashes stark before your inner sight. Casting his broken husk aside, you send your slaughter-pack straight into the night.",
                        "next": "enc_108",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Ripping buried truth straight out of a fragile mortal fëa feels brutally efficient inside your drowned stone vault — yet leaves behind a jagged roar of Morgoth's blind nihilism ringing in your ears, reminding you how narrow the ridge stands between sovereign order and crude cruelty.",
                        "next": "enc_108",
                        "des": ("Morgoth_Echo", 0.50, "Craft_Sorcery", -0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("Order_Chaos", -0.08),
                            ("pAule_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Your swift nocturnal wolf-raid upon misty Tarn Aeluin erases Barahir and ten sworn companions before grey dawn breaks, though in the bloody rush your eager captains overlook Beren's cold empty bedroll — letting a dangerous ember blow south toward Doriath.",
                        "next": "enc_108",
                        "des": ("Order_Chaos", -0.40, "pMelkor_Order", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("Order_Chaos", -0.06),
                            ("pLuthien_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "After extracting Tarn Aeluin's path, spare Gorlim's tattered life in a silent iron cell instead of executing him — keeping a living lesson in remorse.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.30, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_metric_gate("Domination_Mercy", -0.10, "Guile_Candor", 0.25, 0.90),
                "reactions": [
                    {
                        "text": "Denying Gorlim even the quiet mercy of death — leaving him alive to breathe the knowledge of his betrayal beneath your island vaults — proves far colder than a clean blade, even as your raiders sweep Barahir's camp from the highland mist.",
                        "next": "enc_108",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.45, 0.12, ("Domination_Mercy", 0.0, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Mercy", -0.06),
                            ("pLuthien_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "A sliver of unexpected, austere restraint stays your pale hand from slaying a weeping broken prisoner; though your highland raiders still crush Barahir's defiant band beside Tarn Aeluin, the drowned stone vault beneath Sirion remembers quietly that Gorthaur once hesitated.",
                        "next": "enc_108",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("pEonwe_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Morgoth's whispering Orc-informers carry word of your odd, clinical forbearance back beneath Thangorodrim's iron vaults with sneering disbelief, widening the silent philosophical gulf between Melkor's blind, hungry slaughter and your own calculating sovereign governance over the Pass of Sirion.",
                        "next": "enc_108",
                        "des": ("Autonomy_Fealty", 0.45, "pMelkor_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_108",
        "title": "Master of the Pass of Sirion",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.98, "Autonomy_Fealty", "Greater Than or Equal To", -0.98),
        "prose": (
            "Five years after the Sudden Flame, red smoke has settled into a steady grey twilight "
            "over northern Beleriand. From the highest black-bannered battlement of Tol-in-Gaurhoth "
            "you look out over the hinge of a conquered world. Northward beneath Thangorodrim broods "
            "Morgoth, scarred by Thorondor and lamed forever by Fingolfin's dying blade, retreating "
            "ever deeper into subterranean spite. Eastward spreads the pine-choked nightmare of "
            "Taur-nu-Fuin where Barahir and eleven outlaws lie dead beside Tarn Aeluin — save one "
            "lone mortal survivor, Beren, rumored to have scrambled through the spider-gorges of Nan "
            "Dungortheb into Thingol's hidden wood carrying Finrod's serpent ring. Southward gleams "
            "the pale mist of Melian's Girdle and the river-road to Nargothrond. No longer Aulë's "
            "apprentice or Angband's mere clerk, you stand as Gorthaur, Master of Werewolves and "
            "Lord of the Pass — weighing the posture with which you enter the coming trial of "
            "Tol-in-Gaurhoth."
        ),
        "options": [
            {
                "text": "Consolidate Tol-in-Gaurhoth as an iron-ordered watch-citadel, turning the Vale of Sirion into a flawless mirror of your autonomous design.",
                "reactions": [
                    {
                        "text": "Every bridge-toll, wolf-watch, and whisper-scroll passes through your cool geometric ledger while Morgoth sulks underground. Standing unchallenged atop Finrod's remade spire, you tighten your sovereign grip over the Pass — ready for whatever bold challenger dares ride north from Nargothrond or Doriath.",
                        "next": "enc_109",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.14),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Your pale green watch-beacons lock the entire western corridor from Ered Wethrin's dark cliffs to pine-choked Taur-nu-Fuin into a seamless geometric web of surveillance. Even Melian behind her silver wood feels the cold precision of a rival Maia enthroned upon Sirion.",
                        "next": "enc_109",
                        "des": ("Order_Chaos", 0.45, "pMelian_Order", 0.40, 0.08, ("Ring_Anchor", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pMelian_Order", 0.12),
                            ("p2Finrod_Melian_Sauron", -0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Balancing Finrod Felagund's clean Aulëan stonework against Draugluin's fanged werewolf-dread gives your newly conquered island seat an eerie, self-sufficient permanence — an ordered dark empire in miniature forged steadily under your own hand while wounded Morgoth bleeds away his majesty underground.",
                        "next": "enc_109",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pFinrod_Craft", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Steep the island deeper in werewolf-sorcery and black necromancy, letting the very name Gorthaur paralyze every kingdom south of the Pass.",
                "reactions": [
                    {
                        "text": "Black fog clings permanently to the foaming rapids below your walls while Draugluin's pack grows fiercer with every passing moon. Songs of Minas Tirith fade into hushed dread across Beleriand — setting a stark, terrifying stage for the prisoners destiny soon brings to your bridge.",
                        "next": "enc_109",
                        "des": ("FairForm_Terror", -0.50, "Craft_Sorcery", -0.45, 0.14),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Craft_Sorcery", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "You stock the river-drowned lower vaults with bound fanged spirits and cold whispering phantom-echoes, embracing the stark necromantic sorcery of Angband wholeheartedly so neither proud Noldor prince nor desperate mortal outlaw dares tread within ten leagues of your shrouded island.",
                        "next": "enc_109",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("pUngoliant_Anchor", 0.10),
                            ("pLuthien_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Thuringwethil shrieks her cold approval from the rain-drenched black spire as your dark sorcerous aura eclipses Finrod's pale Valinorean stone beneath — yet behind the enveloping terror, your lidless golden eye never stops watching for Beren's distant trail out of Doriath.",
                        "next": "enc_109",
                        "des": ("pUngoliant_Anchor", 0.45, "pMelkor_Fealty", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("pUngoliant_Anchor", 0.12),
                            ("pMelkor_Fealty", -0.08),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave a web of spies, disguised wolves, and double-dealing heralds down the Sirion toward Nargothrond and Doriath to intercept every secret quest.",
                "reactions": [
                    {
                        "text": "Open armies make noise; whispered nets catch kings. Stationing shape-shifted scouts along every ford between Doriath and Nargothrond, you wait like a patient spider at the Pass's throat — poised to unmask disguised travelers the moment they step onto your bridge.",
                        "next": "enc_109",
                        "des": ("Guile_Candor", 0.50, "pThingol_Guile", 0.40, 0.14),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pThingol_Guile", 0.12),
                            ("p2Finrod_Melian_Sauron", -0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Your disguised agents southward trace quiet, venomous tremors of discord inside Nargothrond where Fëanor's proud sons Celegorm and Curufin poison Finrod's council — giving you a crystal-clear chart of a divided kingdom long before its rightful king ever rides north again.",
                        "next": "enc_109",
                        "des": ("Guile_Candor", 0.45, "p2Melian_Thingol_Feanor", 0.40, 0.08, ("Order_Chaos", 0.20, -0.25)),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("pFinrod_Craft", -0.08),
                            ("pGaladriel_Guile", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Even while dispatching neat weekly iron-sealed ciphers northward to Morgoth's shadowed subterranean court, you quietly withhold the sharpest intelligence concerning lone Beren and King Thingol's fair daughter Lúthien — hoarding the finest strategic threads strictly beneath your own Tol-in-Gaurhoth seal.",
                        "next": "enc_109",
                        "des": ("Autonomy_Fealty", 0.45, "pMelkor_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("Guile_Candor", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("pLuthien_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Keep a luminous fair-form audience chamber intact at the tower's crest, preparing to meet captive Elf-lords with silver rhetoric as well as shadow.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.25, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_metric_gate("FairForm_Terror", 0.20, "Craft_Sorcery", 0.15, 0.95),
                "reactions": [
                    {
                        "text": "Above the howling werewolf-kennels, you preserve one high vaulted room of clean starlit granite where Mairon's fair, commanding presence still shines undimmed. Should Finrod Felagund himself ever cross your threshold, you intend to test him song against song and mind against mind.",
                        "next": "enc_109",
                        "des": ("FairForm_Terror", 0.50, "Craft_Sorcery", 0.40, 0.12, ("Domination_Mercy", 0.05, -0.25)),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pFinrod_Craft", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Wearing serene, luminous dignity atop a fortress howling with werewolves confounds both Angband's jealous Balrogs and Doriath's wary wardens alike — sheathing your razor cleanly inside polished velvet until the fateful season when Beren, Finrod, and Lúthien approach your bridge.",
                        "next": "enc_109",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pMelian_Fair", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pLuthien_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Standing wholly alone inside that pale starlit upper spire listening to Sirion's cold rapids rush southward toward the sea, you catch one piercing, fleeting echo of Aulë's unmarred symmetry before turning calmly back to the iron vigil of the Pass.",
                        "next": "enc_109",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_08_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_07_bragollach"],
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.08),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_07_encounters(start_index: int = 92) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_07_bragollach",
        specs=SPOOL_07_SPECS,
        start_creation_index=start_index,
        act_num=7,
    )
