#!/usr/bin/env python3
"""Act II · The Age of the Trees and the Regency of Angband (enc_013 .. enc_026).
From the awakening of the Firstborn beside Cuiviénen and the making of Orcs through
the War of the Powers, the chaining of Melkor, the quiet centuries of Sauron's regency
over Angband, the cry at Lammoth, the Iron Crown, and the burning of the ships at Losgar."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


ACT2_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_013",
        "title": "Starlight Over Cuiviénen",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far in the unmapped East, where the inland Sea of Helcar laps against dark pine-clad "
            "headlands, the silver light of Varda's newest stars strikes cold waterfalls falling into "
            "the bay of Cuiviénen. You crouch upon a basalt crag wrapped in a mantle of woven mist, "
            "watching what neither Manwë nor Ulmo has yet discovered: the Firstborn Children of "
            "Ilúvatar have opened their eyes. Slender, quick-limbed, and luminous even in twilight, "
            "they move beside the water speaking clear musical syllables as they name the reeds, "
            "the white stars, and one another. They possess no bronze walls, no forged hierarchies, "
            "and no inkling of the war that shattered the Lamps before their birth. Beside you, "
            "Melkor's shadow-scouts twitch like starving hounds awaiting leave to strike. To Melkor "
            "they are stolen toys to be broken; to your eyes they are raw, unshaped will — the "
            "finest material Eä has ever yielded."
        ),
        "options": [
            {
                "text": "Hold the scouts back and spend seven nights cataloging their tongue, customs, and waking hierarchy.",
                "reactions": [
                    {
                        "text": "You silence Melkor's impatient watchers with a cold gesture and linger above the falls, inscribing every root-word and cadence of the Quendi upon slate. Before any Vala learns they breathe, you already understand how their wonder, pride, and hunger for craft can be guided without blunt chains.",
                        "next": "enc_014",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pRead_Melkor", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your patient observation maps the exact three kindreds gathering around Ingwë, Finwë, and Elwë beside the bay. Listening to their untaught songs, you feel an unexpected sting of respect for Ilúvatar's craftsmanship — quickly tempered by the urge to impose discipline upon their fragile freedom.",
                        "next": "enc_014",
                        "des": ("FairForm_Terror", 0.40, "pRemorse_Sauron", 0.35, 0.05, ("Domination_Mercy", 0.0, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("pRemorse_Sauron", 0.08),
                            ("pResonance_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor's lesser spies grow restless under your restraint and send word north that Mairon studies the Elves like a scholar rather than a hunter. You dispatch a crisp tactical survey to Utumno, framing your delay as preparation for a cleaner harvest.",
                        "next": "enc_015",
                        "des": ("pTrust_Sauron", -0.30, "Guile_Candor", 0.45, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("pRead_Melkor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pTrust_Sauron", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash the shadow-riders along the outer ridges to seed dread of all tall strangers before any Vala arrives.",
                "reactions": [
                    {
                        "text": "Black-cloaked horsemen sweep along the mist-veiled hills with cold horns echoing off the cliffs. The Elves scatter from the outer groves in breathless panic, already learning to equate mounted strangers with abduction — a seed of suspicion that will sour even Oromë's bright coming.",
                        "next": "enc_015",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "You choreograph the raids with chilly precision: never slaughtering whole camps, only snatching isolated stragglers so rumors multiply tenfold around the bay. Melkor applauds the harvest of captives, while you note how fear bends crowds faster than fire ever could.",
                        "next": "enc_015",
                        "des": ("Order_Chaos", 0.40, "Domination_Mercy", 0.45, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pTrust_Sauron", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "As the shadow-riders drive frightened bands back toward the waterfalls, one young Elf turns with a sharpened flint spear and meets your eyes without blinking. Even as your riders circle past, you file away the fierce resilience hidden inside their slender frames.",
                        "next": "enc_014",
                        "des": ("pRead_Melkor", 0.35, "Autonomy_Fealty", 0.40, 0.03),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.08),
                            ("pRead_Melkor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Descend alone toward the water's edge in silver-robed fairness, testing whether gentle counsel wins what terror breaks.",
                "reactions": [
                    {
                        "text": "Laying aside every trace of Utumno's frost, you step from the pine-shadow clad in serene starlit radiance. The nearest Elves lower their wooden staves in hushed wonder, mistaking you for a benevolent guardian of the East — and you glimpse a sweeter, far cleaner path to sovereignty.",
                        "next": "enc_014",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "You offer them the secret of striking clean sparks from flint and quenching copper in cold brook-water. Watching their eyes kindle at ordered craft, you feel a brief, perilous echo of Aulë's old workshops — long before Melkor's iron claimed your loyalty.",
                        "next": "enc_014",
                        "des": ("Craft_Sorcery", 0.45, "pRemorse_Sauron", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Your gentle approach leaves Melkor's watching phantoms confused and muttering behind the ridge. You slip back into the pines before dawn, realizing you must weave a convincing dark spectacle soon if Utumno is not to suspect your independence.",
                        "next": "enc_015",
                        "des": ("Autonomy_Fealty", 0.45, "p2Melkor_Fealty_Sauron", -0.30, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("p2Melkor_Fealty_Sauron", -0.06),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Trace the subtle weave of their spirit-light from afar, studying how Ilúvatar anchors fëa to mortal-seeming flesh.",
                "reactions": [
                    {
                        "text": "Through narrowed Maiarin sight you observe how each Elven fëa burns steadily inside its slender hröa, harmonizing with the starlit earth without spilling outward. The insight strikes like lightning: spirit need not dissipate into a continent as Melkor's does — it can be focused cleanly into a vessel.",
                        "next": "enc_014",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "You test a hairline pulse of shadow-resonance against a lone sleeper beneath the ferns and feel how violently an awakened soul resists crude intrusion. Taking notes in silence, you conclude that breaking wills requires either exquisite deception or slow, systematic erosion.",
                        "next": "enc_015",
                        "des": ("Craft_Sorcery", -0.35, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Their untainted radiance resonates faintly with the quiet chord of the Third Theme you once heard in the Timeless Halls. Turning back toward the waiting riders, you bury that stillness beneath cool arithmetic, though a lingering curiosity refuses to die.",
                        "next": "enc_014",
                        "des": ("pResonance_Sauron", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pResonance_Sauron", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pRemorse_Sauron", 0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_014",
        "title": "The Firstborn in the Reeds",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.90, "FairForm_Terror", "Greater Than or Equal To", -0.90),
        "prose": (
            "Mist curls thickly over the marsh-meadows where Cuiviénen's clear brooks empty into the "
            "bay. A dozen young Quendi, separated from the main assemblies while gathering river-reeds "
            "and wild star-blooms, pause beside a fallen birch as their lanternless singing dies away. "
            "They sense a vast, unearthly presence standing among the willows, though they cannot tell "
            "whether you are an angel of the stars or a predator from the cold north. In the dark hills "
            "behind you, Melkor's iron cages wait on wooden sledges — Utumno demands live specimens for "
            "its lower pits before the Valar discover this shore. Yet far to the west, a faint silver "
            "tremor in the night air warns that Oromë the Hunter already rides east across the plains "
            "of Middle-earth, drawing nearer with every turning star."
        ),
        "options": [
            {
                "text": "Draw them smoothly into the willow-brake with fair promises of star-craft, delivering them cleanly to Utumno's sledges.",
                "reactions": [
                    {
                        "text": "Your voice flows like clear water over polished slate, promising tools of bronze and lamps that never gutter. They follow without a cry until iron nets fall silently from the mist. You deliver twelve unbruised captives to Utumno's gate, proving guile harvests cleaner than brute terror.",
                        "next": "enc_016",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "As the iron doors close behind the bewildered Elves, one whispers the word for 'betrayer' in their newborn tongue — and the syllable lands cold inside your memory. You ignore the sting and file your transport manifest before Melkor's throne without a wasted motion.",
                        "next": "enc_016",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "While leading the captives north, you slip free of Melkor's wardens long enough to question their eldest speaker about the bright horsemen rumored on the western horizon. His description of a golden-horned hunter sends you racing straight back toward Angband's outer watch.",
                        "next": "enc_017",
                        "des": ("pRead_Melkor", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRead_Melkor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pTrust_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Shatter the silence with raw shadow-terror, herding the panicked Elves northward through the frost-passes.",
                "reactions": [
                    {
                        "text": "You throw off your luminous veil and rise tall as a storm-cloud ringed in cold embers. The reeds wither black beneath your feet; half the band collapses in speechless dread while your iron-shod thralls bind their wrists and drag them weeping toward Utumno's smoking vents.",
                        "next": "enc_016",
                        "des": ("FairForm_Terror", -0.50, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("pTrust_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.12),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Two swift runners break past your flank and reach the main camp by the bay, spreading frantic tales of a dark spirit among the marshes. Their alarm draws Oromë's great white steed Nahar southward far sooner than Melkor had reckoned.",
                        "next": "enc_017",
                        "des": ("Guile_Candor", -0.35, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", -0.08),
                            ("pRivalry_Sauron", -0.06),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Even as you drive the captives into the northern cleft, a cold disdain rises in your chest at how easily unguarded innocence breaks. If the Valar will not instruct or shield their precious Children, then iron discipline will finish the task.",
                        "next": "enc_016",
                        "des": ("Order_Chaos", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Offer them a private compact: teach them to build star-walled shelters in the East and warn them against western chains.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.15, "Guile_Candor", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "Without ever naming Melkor, you weave a quiet seed of distrust toward the distant Valar who abandoned Middle-earth to darkness. Several bold listeners choose to remain in the East as future Avari — ensuring that when the Eldar march west, an unclaimed continent still remembers your fair voice.",
                        "next": "enc_017",
                        "des": ("FairForm_Terror", 0.45, "Autonomy_Fealty", 0.45, 0.10, ("Guile_Candor", 0.40, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Sauron", -0.06),
                            ("pRead_Melkor", 0.10),
                        ],
                    },
                    {
                        "text": "You teach them how to lash straight timber and smelt bog-iron, taking no captives this night and blaming empty sledges on Oromë's approaching horn. For a single starlit hour you taste what it might feel like to rule willing students rather than broken slaves.",
                        "next": "enc_017",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", -0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "One of Melkor's lurking spies witnesses your gentle departure and carries whispers north to Utumno. You return to the Iron Mountains ahead of the report, bringing two captured hunters as tribute while locking your eastern notes inside a secret vault.",
                        "next": "enc_016",
                        "des": ("p2Melkor_Fealty_Sauron", 0.40, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pTrust_Sauron", 0.04),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Take only two captives for your own private inquiries in Angband and let the rest flee back to warn their kin.",
                "reactions": [
                    {
                        "text": "Leaving Melkor's clumsy cages half-empty, you spirit two quick-witted Elven singers directly to Angband's sealed vaults — sparing them Utumno's crude torture while probing their memory of the Awakening with quiet sorcery. What you learn of Elven minds will serve you three Ages hence.",
                        "next": "enc_016",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "The ten who escape race back along the silver bay with breathless warnings of shadow-snatchers in the reeds. By morning a distant trumpet rings over the western steppes — Oromë has found the Quendi, and the quiet years of shadow are over.",
                        "next": "enc_017",
                        "des": ("Order_Chaos", 0.40, "Domination_Mercy", -0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pRemorse_Sauron", 0.06),
                            ("pResonance_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "When Utumno's crude overseers complain of your meager haul, you answer coolly that shattered flesh yields poor intelligence while unbroken speech reveals whole realms and hidden valleys. Melkor scowls at your thrift beneath his iron brow, yet grudgingly concedes the strategic value of your sharp eastern maps.",
                        "next": "enc_016",
                        "des": ("Craft_Sorcery", 0.40, "pTrust_Sauron", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pTrust_Sauron", 0.06),
                            ("pRead_Melkor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pRivalry_Sauron", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_015",
        "title": "The Dark Rider Before Oromë",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.90, "Domination_Mercy", "Greater Than or Equal To", -0.90),
        "prose": (
            "Across the frost-rimed flats west of Helcar, the hoofbeats of a single mighty steed shake "
            "the frozen heather: Oromë, Huntsman of the Valar, riding Nahar out of the West beneath "
            "a canopy of blazing stars. Melkor has learned of his approach and commanded a grim "
            "masquerade. At the head of forty phantoms clad in soot-black mail and tall crested helms, "
            "you ride ahead of the Vala's path, striking the outer Elven watch-fires so that every "
            "Quendë who glimpses a tall Horseman in the dark will dread the sound of hooves and horns. "
            "Yet Oromë's bright horn Valaróma already echoes across the northern hills, scattering "
            "lesser wraiths like dead leaves. One misstep brings a Vala's spear straight through your "
            "ranks; one clever stroke turns the Firstborn against their own rescuers."
        ),
        "options": [
            {
                "text": "Stage a disciplined feint at the river-fords, mimicking Oromë's horn-notes in flat, chilling dissonance before vanishing.",
                "reactions": [
                    {
                        "text": "Your iron trumpets answer Valaróma from the eastern pines with a twisted, eerie echo that turns Elven blood to ice. When Oromë finally breaks into the starlit glade in golden splendor, half the Quendi flee into the caves in terror — buying Utumno precious seasons of delay.",
                        "next": "enc_016",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Your counter-horn unsettles the Quendi briefly, yet Oromë's piercing gaze cuts through your illusion-mist and catches the unmistakable glint of Aulëan geometry hidden inside your signal-pattern. You wheel your shadow-steed northward down the frozen gorge just before Nahar's silver sparks scorch the hem of your cloak.",
                        "next": "enc_018",
                        "des": ("Craft_Sorcery", 0.40, "pRead_Melkor", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Aule_Hope_Mairon", -0.06),
                        ],
                    },
                    {
                        "text": "Drawing your riders back in silent formation without losing a single scout, you study Oromë's swiftness from a high crag. The Valar will not suffer Melkor to touch these Children — war from the West is no longer a rumor, it is certain.",
                        "next": "enc_016",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.35, 0.04, ("Morgoth_Echo", 0.10, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("pTrust_Sauron", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Ride hard through the Elven outskirts, sweeping up every straggler you can seize before Nahar clears the ridge.",
                "reactions": [
                    {
                        "text": "Iron hooks and shadow-nets reap a bitter harvest along the starlit heath while the hills shudder under Nahar's hooves. You plunge back into Utumno's northern gorges ahead of Oromë's wrath, delivering fresh captives into Melkor's deepest dungeons as the sky turns bright with western wrath.",
                        "next": "enc_016",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "Your aggressive sweep nearly costs you dearly: Oromë's bright spear shatters half your phantom escort into smoking ash before you dive beneath the basalt passes. Reaching Utumno battered and breathless, you warn Melkor that the Host of Valinor is already assembling.",
                        "next": "enc_018",
                        "des": ("FairForm_Terror", -0.45, "Guile_Candor", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Guile_Candor", -0.08),
                            ("Morgoth_Echo", 0.12),
                            ("pTrust_Sauron", 0.10),
                            ("pRivalry_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Watching terrified phantoms dissolve like soot-smoke in Oromë's unmarred radiance confirms your coldest strategic judgment: raw creatures of shadow shatter effortlessly against Valarin glory. Only disciplined armies, deep stone fortifications sunk beneath mountain roots, and subtler, more patient enchantments can ever hope to outlast the West.",
                        "next": "enc_016",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Disperse your phantoms early and linger alone in shadow to measure Oromë's aura and gauge the Valar's true resolve.",
                "vis": make_gate_and("pRead_Melkor", "Greater Than or Equal To", 0.20, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "Order_Chaos", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "From a hollow pine you watch Oromë dismount and kneel gently before the trembling Elves, bright eyes blazing with terrible compassion. You understand instantly that the Valar will break Utumno to its foundations to rescue these Children — and you begin planning Angband's survival before the first horn blows.",
                        "next": "enc_018",
                        "des": ("Autonomy_Fealty", 0.50, "pRead_Melkor", 0.45, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pRead_Melkor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pTrust_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Seeing the Hunter's unmarred grace beside the starlit lake wakes an unexpected pang of nostalgia for the Spring of Arda. You slip northward into the freezing mist, torn between dread of Valarin judgment and fierce refusal to surrender Middle-earth.",
                        "next": "enc_018",
                        "des": ("pRemorse_Sauron", 0.45, "FairForm_Terror", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "You record the exact speed of Nahar, the reach of Valaróma's resonance, and the western tracks back toward Aman. Returning quietly to Utumno, you lay your chilling intelligence before Melkor — watching pride blind him to the storm you clearly foresee.",
                        "next": "enc_016",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRead_Melkor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_016",
        "title": "The Pits of Utumno and the Making of Orcs",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.90, "Domination_Mercy", "Greater Than or Equal To", -0.90),
        "prose": (
            "Far beneath the frost-crusted roof of Utumno, sulfur-lamps hiss over stone troughs and "
            "iron pens where Melkor performs the bleakest mockery in the history of Arda. Denied the "
            "Secret Fire that grants true creation, the Dark Lord bends captured Firstborn through "
            "ages of cold terror, shadow-sorcery, and cruel breeding until their fair limbs twist "
            "squat and bow-legged, their clear speech curdles into snarling iron-jawed hate. These "
            "first Orcs cringe beneath the whip yet snap at one another the instant the overseer turns "
            "his back, hating their master even more than they fear him. Melkor surveys his howling "
            "kennels with jealous glee, delighted simply to have defaced Ilúvatar's dearest work. He "
            "turns to you amid the reek of copper and scorched bone: 'Well, Mairon? Behold our new "
            "legions. Make them march before the Valar cross the sea.'"
        ),
        "options": [
            {
                "text": "Impose brutal barracks discipline, iron rations, and command hierarchies so their hatred obeys one voice.",
                "reactions": [
                    {
                        "text": "You despise Melkor's sloppy cruelty, yet refuse to leave a sprawling mob unorganized. Dividing the snarling pits into numbered cohorts with iron standard-bearers and strict flogging codes, you transform rabid wretches into an expendable war-machine — trading their last sparks of craft for cold efficiency.",
                        "next": "enc_017",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Within a single star-cycle your drilled companies outmarch Gothmog's howling rabble across the ice-fields. Melkor laughs with dark satisfaction, never noticing that the Orc-captains fear your quiet ledger and cold gaze far more than they fear his distant throne.",
                        "next": "enc_018",
                        "des": ("Autonomy_Fealty", 0.40, "pRivalry_Sauron", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pRivalry_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Every time an Orc-forger shatters a clean mold out of spite, your jaw tightens in disgust. You force clean geometry onto their spears and shields by sheer iron will, though the wretched ugliness of the pits stains your hands with ash that refuses to wash free.",
                        "next": "enc_017",
                        "des": ("Craft_Sorcery", 0.40, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Bind their fractured wills directly through dark sorcery, weaving an unseen tether of dread from your mind to theirs.",
                "reactions": [
                    {
                        "text": "Stepping onto the iron catwalk, you drive a spike of shadow-command deep into the breeding-pens. The snarling brawl halts in a single breath as a thousand crooked heads snap toward you in eerie unison — the first trial of a hive-will that will someday move armies across Mordor.",
                        "next": "enc_018",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pRemorse_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "The mental tether demands a constant trickle of your own native strength to keep their spite from boiling back into mutiny. You feel the subtle drain inside your ribs and resolve someday to forge an external focus capable of bearing that weight without exhausting your spirit.",
                        "next": "enc_017",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor watches the sudden, silent obedience of his crooked brood with uneasy fascination. He praises your necromantic mastery aloud, yet secretly sets Balrog guards near the pens to ensure your psychic tether never turns upward toward his own throne.",
                        "next": "enc_018",
                        "des": ("pTrust_Sauron", 0.35, "p2Melkor_Fealty_Sauron", -0.30, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pTrust_Sauron", 0.08),
                            ("p2Melkor_Fealty_Sauron", -0.06),
                            ("pRivalry_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Argue calmly to Melkor that torturing Elves into broken monsters wastes their craft — plead for intact, disciplined vassals instead.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.20, "Craft_Sorcery", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("pRead_Melkor", "Greater Than or Equal To", 0.25, "Domination_Mercy", "Less Than or Equal To", 0.45),
                "reactions": [
                    {
                        "text": "Melkor's eyes narrow into slits of cold volcanic fire. He mocks your 'Aulëan squeamishness' — he does not want skilled Elven subjects who remind him of Ilúvatar's beauty; he wants living insults hurled at Valinor's face. You bow stiffly, realizing how completely your master has rotted into nihilism.",
                        "next": "enc_018",
                        "des": ("pRead_Melkor", 0.50, "Order_Chaos", 0.40, 0.10, ("Morgoth_Echo", -0.10, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Melkor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pTrust_Sauron", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pRemorse_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Even though Melkor rejects your counsel with a sneer, you quietly divert the least broken captives to Angband's western smithies under the pretext of weapons-testing. Better a single coherent artisan than ten snarling wretches who snap their own bowstrings.",
                        "next": "enc_017",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Aule_Hope_Mairon", 0.08),
                        ],
                    },
                    {
                        "text": "The stench of ruined souls in the pens chills you to the bone — a sharp, bitter revulsion that feels dangerously close to Aulë's sorrow. You withdraw to Angband's clean basalt corridors swearing never to confuse ruin with governance.",
                        "next": "enc_017",
                        "des": ("pRemorse_Sauron", 0.45, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Leave the breeding-pits to Gothmog's overseers and retreat to Angband to fortify the western approaches against Valinor.",
                "reactions": [
                    {
                        "text": "You politely defer the Orc-pens to Gothmog's smoking whip and ride west to Angband, sinking fresh supply-vaults and sealed iron shafts deep beneath the mountain roots. When the Valar finally strike from the sea, Utumno will take the full blow while your fortress endures.",
                        "next": "enc_017",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pRivalry_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Gothmog happily claims credit for raising the first Orc-hosts, while you stockpile clean iron, siege-engines, and uncorrupted charts inside Angband's hidden cellars. Let the Balrogs boast of their rabble — war is won by who survives the counterstroke.",
                        "next": "enc_017",
                        "des": ("Order_Chaos", 0.45, "pRead_Melkor", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Melkor reads your swift departure westward as prudent diligence toward your post as Captain of Angband, gifting you three squads of fresh Orc-sappers and iron boring-engines to deepen your outer mines before the distant western horizon ignites with the bright, terrible silver light of Valinor.",
                        "next": "enc_018",
                        "des": ("pTrust_Sauron", 0.40, "p2Melkor_Fealty_Sauron", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pTrust_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_017",
        "title": "The Horn of Oromë and the Host of Valinor",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.90, "pRead_Melkor", "Greater Than or Equal To", -0.85),
        "prose": (
            "The western sky splits open in blinding white fire. Valaróma blows across the frozen "
            "coasts, no longer a lone hunter's call but the thunderous muster of the Host of Valinor "
            "marching to make war for the sake of the Elves. Beneath silver banners borne by Eönwë "
            "the Herald, the armies of the West shatter the ice-cliffs of the North-west; seas boil "
            "and new bays tear open where Tulkas laughs in the vanguard. From Angband's outer iron "
            "battlements you watch Melkor's hastily flung vanguard melt like sleet against unmarred "
            "Valarin splendor. Utumno cannot withstand all fourteen Powers united in wrath — your cold "
            "equations tell you that in a single glance. Yet Angband stands squarely in their path, "
            "and every breath you linger on the upper walls brings Eönwë's bright trumpets closer."
        ),
        "options": [
            {
                "text": "Fight a calibrated delaying action at the outer glacis, then seal Angband's deepest vaults as the upper roofs collapse.",
                "reactions": [
                    {
                        "text": "You hold the western iron causeway with interlocking siege-wards just long enough to convince Eönwë's scouts that Angband's garrison perished inside the burning gates. As the upper towers crash down in volcanic dust, you slip seamlessly into the unmapped lower vaults three leagues below.",
                        "next": "enc_019",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pRead_Melkor", 0.08),
                            ("pRepentance_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Your layered sluice-gates and boiling vents slow Tulkas's flank by three days, buying time for Melkor's remnant beasts to flee into the deep earth. When the Valar press past your smoking shell toward Utumno, nobody thinks to probe beneath the collapsed basalt floors.",
                        "next": "enc_019",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.12),
                            ("pTrust_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "A stray column of Balrogs bursts through your rear passage as the outer wall fractures, snarling that you abandoned Melkor to hide in holes. You slam the iron bulkheads shut behind them, knowing Gothmog's wrath waits in the dark.",
                        "next": "enc_020",
                        "des": ("pRivalry_Sauron", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pRivalry_Sauron", 0.14),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Shatter the outer causeway in a wall of sorcerous fire and lead the Balrog remnant down into the molten vents.",
                "reactions": [
                    {
                        "text": "You loose deep volcanic vents beneath the advancing vanguard, shrouding the iron cliffs in a choking, blinding sulfur-cloud so fierce that even Oromë's white-plumed riders veer aside from the pass. Beneath the roaring magma-domes below, Gothmog's smoking legion rallies around your banner in grim, scorched defiance.",
                        "next": "enc_020",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.12),
                            ("pRivalry_Sauron", -0.06),
                            ("pTrust_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The molten blast drives back Eönwë's silver-mailed outriders for an hour, yet drains your own strength and twists Angband's upper galleries into jagged, impassable slag. Retreating downward into the glowing fire-halls below, you find Gothmog already striding across the bridge claiming precedence among the battered survivors.",
                        "next": "enc_020",
                        "des": ("pRivalry_Sauron", 0.40, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pRivalry_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "While swirling sulfur-smoke blinds the advancing western banners along the outer glacis, you quietly divert your finest ledgers, salvaged lamp-crystals, and iron fortress-seals down an unmarked secondary basalt shaft before the roaring fire-curtain seals the shattered mountain safely behind you.",
                        "next": "enc_019",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Step momentarily onto the shattered ridge in fair guise to study Eönwë's banner and measure whether mercy still exists in Aman.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.10, "pRemorse_Sauron", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("Morgoth_Echo", "Less Than or Equal To", 0.45, "Guile_Candor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Through the drifting ash you lock eyes across the chasm with Eönwë, Herald of Manwë — radiant, severe, and unyielding in silver mail. He raises no spear as you stand unveiled, yet you see the cold weight of Mandos's judgment in his stare; pride snaps shut like steel, and you vanish into the deep vaults.",
                        "next": "enc_019",
                        "des": ("FairForm_Terror", 0.45, "pRemorse_Sauron", 0.40, 0.10, ("Autonomy_Fealty", 0.20, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pRepentance_Sauron", 0.12),
                            ("p2Eonwe_Mercy_Sauron", 0.12),
                            ("pRemorse_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even from a league away you recognize Aulë's golden emblem gleaming behind Oromë's line. A sudden ache for clean stone and uncursed fire nearly halts your retreat, until the roar of breaking basalt drives you downward into Angband's hidden cellars.",
                        "next": "enc_019",
                        "des": ("p2Aule_Hope_Mairon", 0.45, "Domination_Mercy", -0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Aule_Hope_Mairon", 0.12),
                            ("pRemorse_Sauron", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("p2Eonwe_Mercy_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "A Balrog captain sees you lingering upon the parapet gazing at the West and accuses you of cowardice once you descend into the red-lit caverns. You answer his snarl with freezing silence, knowing a reckoning in the fire-halls cannot be postponed.",
                        "next": "enc_020",
                        "des": ("pRivalry_Sauron", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRivalry_Sauron", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("p2Eonwe_Mercy_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_018",
        "title": "The Fall of Utumno and the Chain Angainor",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.90, "Morgoth_Echo", "Greater Than or Equal To", -0.90),
        "prose": (
            "Utumno's vaulted ceilings crack open to the cold stars. For years the siege has shaken "
            "the bones of Middle-earth until Belegaer's bays widened and ancient rivers vanished into "
            "chasm-steam; now the final basalt doors burst inward. From a high, shadowed gallery veiled "
            "in falling masonry you witness the unthinkable: Tulkas the Strong grapples Melkor amid "
            "the shattered pillars of his own throne-hall, throws the mightiest of the Ainur face "
            "downward onto the iron floor, and binds him wrist and ankle with Angainor. You know the "
            "metallic hum of that chain even through the roar of falling stone — Aulë's own tempering, "
            "clean, unbreakable, forged by the hands that once taught you the music of iron. As the "
            "Valar drag your humbled master upward toward Mandos's prison, Balrogs and shadow-spirits "
            "scatter like sparks into the buried fissures of the North."
        ),
        "options": [
            {
                "text": "Slip unseen through the northern drainage-tunnels back to Angband's hidden vaults while the Valar focus on Melkor.",
                "reactions": [
                    {
                        "text": "While silver lanterns crowd around the bound Dark Lord, you dissolve into grey basalt dust and glide three hundred leagues westward through sealed mine-shafts you drafted centuries ago. The Valar triumphantly close the ruin above you, never suspecting Melkor's sharpest architect sits untouched beneath Angband.",
                        "next": "enc_019",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("pRead_Melkor", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Seeing Melkor grovel beneath Tulkas's boot burns an indelible lesson into your mind: raw cosmic fury fails when it lacks foresight and clean walls. Reaching Angband's unsearched lower galleries, you begin drafting a sovereignty that will never repeat his arrogance.",
                        "next": "enc_019",
                        "des": ("Autonomy_Fealty", 0.50, "pRead_Melkor", 0.40, 0.06, ("Morgoth_Echo", 0.0, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pRead_Melkor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pTrust_Sauron", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Deep inside the escape-shafts you collide with a scorched host of fleeing Balrogs led by Gothmog himself. Neither of you speaks Melkor's name aloud; both of you know that before Angband can rise again, one captain must break the other's pride.",
                        "next": "enc_020",
                        "des": ("pRivalry_Sauron", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pRivalry_Sauron", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Rally the fleeing Balrogs and Orc-captains in the collapsing lower halls, covering their retreat toward Angband.",
                "reactions": [
                    {
                        "text": "Standing amidst falling obsidian rafters, you weave a freezing curtain of shadow-sorcery that holds back Eönwë's pursuing vanguard until two hundred survivors clear the western breach. Your decisive courage earns fierce loyalty among the iron ranks — and sharpens Gothmog's jealous resentment.",
                        "next": "enc_020",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pRivalry_Sauron", 0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "You bring order out of sheer panic, snapping snarling Orcs and smoking demons into disciplined rear-guard columns as Utumno implodes behind you. Reaching Angband's molten caverns intact, you step straight into a fierce contest with Gothmog for command of the remnant.",
                        "next": "enc_020",
                        "des": ("Order_Chaos", 0.45, "pRivalry_Sauron", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRivalry_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "While the Balrogs stampede into the deepest magma-fissures to hide from the light, you guide the surviving smiths and clerks silently into Angband's dry lower vaults — securing the brains of the fortress while Gothmog broods in the slag.",
                        "next": "enc_019",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Listen intently to the harmonic ring of Aulë's chain Angainor, memorizing its binding-alloy before vanishing westward.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.20, "Ring_Anchor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.15, "Guile_Candor", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Even as Angainor locks around Melkor's wrists, your craftsman's ear dissects its impossible metallurgy — a seven-fold alloy tuned to bind spirit as tightly as sinew. You slip into Angband's vaults carrying a secret of spirit-binding metallurgy that will one day culminate in gold.",
                        "next": "enc_019",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.10),
                        ],
                    },
                    {
                        "text": "Hearing your former master's unmistakable signature inside those cold links fills you with mingled awe and dread: Aulë's craft remains cleaner than anything Utumno ever wrought. You flee westward with a bitter hunger to surpass him on your own anvil.",
                        "next": "enc_019",
                        "des": ("p2Aule_Hope_Mairon", 0.40, "Autonomy_Fealty", 0.45, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pRemorse_Sauron", 0.08),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Lingering a single heartbeat too long in the shadowed gallery forces you to blast open a sealed sulfur-vent to shake off Oromë's swift white hounds, driving you downward through collapsing slag-tunnels straight into the fiery chambers where Gothmog's Balrogs wait with drawn bronze whips.",
                        "next": "enc_020",
                        "des": ("Morgoth_Echo", 0.35, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pRivalry_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Salvage Melkor's private obsidian archive from the crumbling dais before the Valar collapse the throne-hall.",
                "reactions": [
                    {
                        "text": "Vaulting through falling fire-stones as Tulkas hauls Melkor up the broken stair, you snatch three iron-bound tablets charting Arda's tainted ley-veins and deep subterranean passages. Reaching Angband's hidden chambers, you possess every dark secret your master ever hoarded — without his oversight.",
                        "next": "enc_019",
                        "des": ("pRead_Melkor", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Melkor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "The obsidian tablets hiss with Morgoth's own dispersed malice, searing your fingertips as you seal them inside a lead chest. You reach the molten chambers of Angband carrying potent dark lore that forces even hostile demons to pause.",
                        "next": "enc_020",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Reading Melkor's hasty notes by cold lantern-light beneath Angband, you are struck by how disorganized his genius truly was — brilliant fragments drowned in spite. You begin rewriting his entire archive into clean, systematic doctrine of your own.",
                        "next": "enc_019",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pRead_Melkor", 0.10),
                            ("p2Melkor_Fealty_Sauron", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_019",
        "title": "Deep Vaults Overlooked — Regent of Angband",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.90, "Guile_Candor", "Greater Than or Equal To", -0.90),
        "prose": (
            "Above ground, silence falls across the shattered North. In their anxious haste to guide "
            "the Eldar westward to Valinor's sheltered trees, the Valar tore the roof off Angband and "
            "departed without plumbing its lowest shafts — never dreaming that three leagues beneath "
            "the rubble, your sealed basalt doors held unbroken. Now Melkor sits chained in the Halls "
            "of Mandos for three long ages of the stars, and for the first time since Eä began, no "
            "Vala stands over your shoulder. Broken Orc-bands crawl out of frost-caves; shadow-spirits "
            "drift like hungry smoke along the blackened galleries; vast unsmelted seams of iron and "
            "silver lie quiet beneath the Iron Mountains. You stand upon the clean stone dais of the "
            "lower rotunda as sole Regent of Angband, free to shape the North according to your own "
            "design — whether as a loyal steward preparing your master's return, or as a sovereign "
            "architect who builds a cleaner realm."
        ),
        "options": [
            {
                "text": "Rebuild Angband's lower levels with mathematical discipline, turning a ruined pit into a quiet, self-sustaining citadel.",
                "reactions": [
                    {
                        "text": "You reopen the geothermal vents to warm clean smithies, ration Orc-labor into orderly shifts, and seal the upper surface with clever rubble so no eagle of Manwë suspects life below. Beneath the silent stars, Angband hums with crisp precision — ready for wolf-kennels and deep shadow-craft.",
                        "next": "enc_021",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Once your subterranean iron infrastructure hums smoothly beneath its rubble mask, you turn your gaze south beyond the Iron Mountains toward the green, starlit river-valleys of Beleriand — sending silent winged night-scouts across the passes to chart the quiet realms the retreating Valar left behind.",
                        "next": "enc_022",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pResonance_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Without Melkor's chaotic, vindictive rages disrupting every blueprint and smashing half-cast molds, your deep furnaces achieve crisp tolerances worthy of Almaren's lost workshops. A startling, intoxicating thought settles quietly inside your chest as the starlit years turn: perhaps Middle-earth never needed Morgoth at all — only Mairon.",
                        "next": "enc_021",
                        "des": ("Autonomy_Fealty", 0.50, "pRead_Melkor", 0.40, 0.04, ("Morgoth_Echo", -0.10, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Direct your first efforts into flesh-binding and spirit-craft, breeding new hounds of shadow to patrol the empty North.",
                "reactions": [
                    {
                        "text": "Disdaining Melkor's clumsy, mutinous Orc-mobs, you descend into the frost-lit breeding vaults to fuse swift northern wolves with restless, disembodied fëar. Out of dark sorcery and rigorous selection rises a silent pack of intelligent hunters bound solely to your whisper.",
                        "next": "enc_021",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Alongside the frost-rimed wolf-dens you summon shadow-winged spirits down from the high northern crags, fitting their leathern pinions with curved claws of blackened iron so your unseen eyes can cross the mountain barrier into Beleriand long before any Sindarin watchman hears a wingbeat overhead.",
                        "next": "enc_022",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("FairForm_Terror", -0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Every successful spirit-binding inside your frost-lit vaults deepens your technical mastery of how unseen wills inhabit shaped matter — while also teaching you how to keep Melkor's sullen, lingering Balrogs quietly dependent on your iron supply-lines, fuel-vents, and far-reaching northern intelligence networks.",
                        "next": "enc_021",
                        "des": ("Domination_Mercy", 0.45, "pRivalry_Sauron", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pRivalry_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send silent, unbloodied emissaries southward to map the Sindar, Dwarves, and the luminous Maia ruling Doriath.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.15, "FairForm_Terror", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.15, "Autonomy_Fealty", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Forbidding any raids that might provoke Elven patrols, you dispatch winged messengers and fair-masked spies across the vale of Sirion. They return with breathtaking news: Melian — your peer from the Timeless Halls — has wed Elwë Thingol and woven a maze of enchantment around Doriath.",
                        "next": "enc_022",
                        "des": ("pResonance_Sauron", 0.45, "FairForm_Terror", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your silent agents chart every stone Dwarf-road winding down from Nogrod and Belegost and every starlit ford across the broad Sirion without spilling a single drop of blood. Watching Beleriand flourish beneath quiet stars, you realize clean intelligence cuts far deeper than a thousand crude Orc-blades.",
                        "next": "enc_022",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "Yet your southern scouts also warn that wild shadow-beasts and roving packs plague the empty northern passes beyond Dorthonion. Before probing Beleriand further, you descend briefly into Angband's frost-kennels to breed swift, intelligent lupine sentries capable of patrolling the desolate borderlands without leaving clumsy trails.",
                        "next": "enc_021",
                        "des": ("Autonomy_Fealty", 0.40, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("pResonance_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Dedicate every newly cast iron beam in Melkor's name, leaving his obsidian throne untouched for the day his chains break.",
                "reactions": [
                    {
                        "text": "You keep Melkor's high seat swept clean of dust and stamp his iron sigil onto every newly minted spearhead, binding the scattered Orc-clans through awe of the absent Dark Lord. Whether out of faith or cold prudence, you prepare an immaculate weapon for his return.",
                        "next": "enc_021",
                        "des": ("pTrust_Sauron", 0.45, "p2Melkor_Fealty_Sauron", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.14),
                            ("Autonomy_Fealty", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Outwardly every banner honors the Captive of Mandos; inwardly you wire the fortress's secret cisterns, messenger-roosts, and hidden doors to answer only your seal. Even if Melkor returns maddened by three ages in chains, Angband's deepest sinews remain yours.",
                        "next": "enc_022",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your stern public show of staunch fealty quiets rebellious murmurings among the lesser fire-spirits and Orc-captains wandering the blackened shafts, though deep in the glowing sulfur-pits Gothmog still eyes your neat iron ledgers and disciplined wolf-kennels with simmering, scarcely veiled contempt.",
                        "next": "enc_021",
                        "des": ("pRivalry_Sauron", 0.35, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pTrust_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pRivalry_Sauron", 0.06),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_020",
        "title": "Gothmog's Challenge in the Fire-Halls",
        "acceptability": make_gate_and("pRivalry_Sauron", "Greater Than or Equal To", -0.85, "Domination_Mercy", "Greater Than or Equal To", -0.90),
        "prose": (
            "Below the iron cisterns of Angband, where red vents sigh through fractured obsidian, the "
            "surviving Balrogs have lain coiled in cooling ash since the Host of Valinor broke the "
            "upper gates. Now the crust cracks, and Gothmog rises from a throne of blackened slag, "
            "twice the stature of an Elf-lord, maned in living smoke and trailing a many-thonged whip "
            "of braided flame. Around the magma bridge, lesser demons and trembling Orc-captains press "
            "against the rock walls to see who truly holds the North while Melkor sits bound in Mandos. "
            "'Aulë's little scribe thinks iron ledgers and buried pantries make him Lord of Angband,' "
            "Gothmog rumbles, his iron helm glowing dull cherry-red as molten sparks hiss off his "
            "shoulders. 'Melkor forged us for slaughter, not bookkeeping. Yield the fortress keys to "
            "the Captain of Fire — or burn where you stand.'"
        ),
        "options": [
            {
                "text": "Meet his fire with cold Aulëan counter-craft, locking the bridge's volcanic vents to starve his flames of air.",
                "reactions": [
                    {
                        "text": "Without raising your voice or drawing steel, you strike a single basalt keystone with your heel. Hidden iron dampers slam shut across the cavern ceiling, choking the oxygen drafts until Gothmog's roaring mane gutters down to sullen blue embers. Humbled before his own legion, the Balrog yields the upper citadel while nursing lethal spite.",
                        "next": "enc_021",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pRivalry_Sauron", 0.14),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The choked draft forces Gothmog to a halt mid-swing, proving to every trembling Orc-captain watching from the ledges that brute flame cannot outmatch the architect who built the cavern itself. Claiming full regency over Angband's outer watches, you dispatch winged spies southward over Beleriand's starlit valleys.",
                        "next": "enc_022",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRivalry_Sauron", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog snarls through smoking fangs as his whip cools against your frost-warded barrier, yet he refrains from smashing the vital vent-pipes lest the hall collapse upon all of you. You leave him sulking beside the lower magma-troughs and turn back to your silent kennels of great wolves.",
                        "next": "enc_021",
                        "des": ("pRivalry_Sauron", 0.45, "Domination_Mercy", 0.35, 0.04, ("FairForm_Terror", 0.0, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pRivalry_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Divide authority with icy pragmatism: grant Gothmog sovereignty over the battle-hosts while keeping craft, spies, and supplies.",
                "reactions": [
                    {
                        "text": "You bow with serene, infuriating polish and grant Gothmog full command of Angband's shock-troops and lower fire-halls — while retaining sole authority over mines, food-vaults, and southern intelligence. The Lord of Balrogs accepts his fiery title never realizing he has traded true leverage for empty pageantry.",
                        "next": "enc_022",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pRivalry_Sauron", -0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Your calculated concession ends the looming civil war beneath the Iron Mountains before a single demon falls. With Gothmog placated by iron tribute and new battle-forges, you gain uninterrupted centuries to breed wolf-packs in the frost-vaults and study the lands beyond the northern ridges.",
                        "next": "enc_021",
                        "des": ("pTrust_Sauron", 0.40, "pRivalry_Sauron", -0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRivalry_Sauron", -0.12),
                            ("pTrust_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "The pact holds in grim silence, yet Gothmog's lieutenants patrol closer to your western galleries whenever your winged scouts depart. You smile smoothly across the obsidian bridge, already planning contingencies that will outlast every fire-demon in the North.",
                        "next": "enc_022",
                        "des": ("pRead_Melkor", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("pRivalry_Sauron", -0.06),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unveil your full Maiarin dread in black flame and shadow-sorcery, contesting Gothmog's will head-on before the trembling legions.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", 0.10, "Morgoth_Echo", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.40, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "You shed every trace of Mairon's bright grace and tower in freezing black lightning that cracks the obsidian bridge underfoot. Gothmog's whip lashes your mantle into flying sparks, yet your counter-spell drives the Lord of Balrogs back a full stride — establishing Gorthaur's terror as undisputed law in Angband.",
                        "next": "enc_021",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.45, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("pRivalry_Sauron", 0.10),
                            ("pTrust_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Neither spirit breaks the other, yet the sheer frost-bitten fury of your sorcery convinces the assembled Orcs and vampires that your shadow reaches deeper than flame. You withdraw to your high basalt eyrie victorious, summoning winged couriers to scour Beleriand.",
                        "next": "enc_022",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "The clash sears your left palm with Balrog-fire and costs a palpable measure of native potency, teaching you a sobering truth: wrestling fire-demons in open halls wastes strength that should be channeled through servants, beasts, and bound artifacts.",
                        "next": "enc_021",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", -0.30, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", -0.08),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_021",
        "title": "Draugluin and the Breeding of the Great Wolves",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.90, "Ring_Anchor", "Greater Than or Equal To", -0.90),
        "prose": (
            "In the frost-rimed kennels carved beneath Angband's western vents, you stand beside iron "
            "braziers studying a work wholly unlike Melkor's clumsy, mutinous Orc-pens. Here no captive "
            "Elf is mutilated out of petty spite; instead, you trap wild, houseless spirits that "
            "drifted from the outer dark and bind them cleanly into the sinew and bone of great "
            "northern wolves. Before your dais sits your masterpiece: Draugluin, Sire and Lord of "
            "Werewolves, vast as a war-horse, silver-grey fur bristling with cold frost, amber eyes "
            "fixed upon your face with sharp, merciless intelligence. Unlike Orcs who brawl the moment "
            "the lash pauses, Draugluin listens in total stillness, recognizing the hand that forged "
            "his second flesh. Through him you can reshape the North's shadow-armies, perfect the art "
            "of anchoring spirit into living vessels, or unleash silent packs across the northern "
            "passes of Beleriand."
        ),
        "options": [
            {
                "text": "Bind Draugluin's pack to a strict harmonic tether of your own voice, testing how distant minds obey a single center.",
                "reactions": [
                    {
                        "text": "You press a cold iron collar etched with binding-runes around Draugluin's thick neck and whisper a single harmonic note into his skull. Across twenty subterranean kennels, every great wolf drops silent to its haunches in unison — proving that wills linked through crafted conduits obey without mutiny or fatigue.",
                        "next": "enc_023",
                        "des": ("Ring_Anchor", 0.50, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                    {
                        "text": "Draugluin submits with a low rumble that vibrates inside the basalt floor, his spirit locked neatly to your cadence. As your breeding-program matures through the quiet starlit centuries, your werewolf-lords become the sharpest instrument of discipline anywhere north of Sirion.",
                        "next": "enc_023",
                        "des": ("Domination_Mercy", 0.45, "Craft_Sorcery", -0.30, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Yet the very night your binding-rite concludes, Draugluin lifts his snout toward the western vents and emits a freezing, hair-raising howl — sensing a monstrous unnatural darkness swelling across the far western sea before even your watchtowers hear the cry from Lammoth.",
                        "next": "enc_024",
                        "des": ("pRead_Melkor", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Grant Draugluin autonomous command over the outer wolf-marches, rewarding cunning and silent tracking above blind servility.",
                "reactions": [
                    {
                        "text": "Rather than crushing the great wolf's keen mind into a dull puppet, you address Draugluin as a true captain of the borderlands. Proud and lethal, the Sire of Werewolves seals every northern pass against stray Sindarin rangers while sending crisp, unspoken reports back to your private sanctum.",
                        "next": "enc_023",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.08, ("Domination_Mercy", 0.10, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.04),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Under Draugluin's cunning patrol, not a single dwarf-caravan or Elven hunter approaches Ard-galen's northern skirts without your notice. Centuries later, when a sudden thunderous shriek tears across the western hills from Lammoth, his wolves are first to reach your iron gates with warning.",
                        "next": "enc_024",
                        "des": ("Guile_Candor", 0.45, "pRead_Melkor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Even Gothmog begrudgingly respects the discipline of your wolf-packs when Draugluin drags a rogue cave-troll bleeding to the fire-hall steps without waking a single barracks. Your personal retinue answers to you alone — never to Melkor's chaotic throne.",
                        "next": "enc_023",
                        "des": ("pRivalry_Sauron", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRivalry_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("p2Melkor_Fealty_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Study the boundary between Draugluin's spirit and wolf-flesh to master shapeshifting for your own Maiarin raiment.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.55, "Ring_Anchor", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.05, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "By watching how a bound spirit shifts seamlessly between shadow-mist and fang-bearing muscle, you refine your own power of changing form at will — from tall luminous counselor to great black wolf or winged serpent. That terrible fluidity will serve you across Beleriand and beyond.",
                        "next": "enc_023",
                        "des": ("Ring_Anchor", 0.45, "FairForm_Terror", -0.35, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.06),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Your experiments reveal a delicate symmetry: the more easily you wear terrifying bestial forms, the thinner your original Mairon-face feels when you resume it. You seal the notes carefully, determined never to lose your fair mask entirely to Morgoth's hideous shadow.",
                        "next": "enc_023",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "Testing your newly forged wolf-shape along the freezing western ridges beneath the pale stars, you catch the first shuddering gust of Ungoliant's Unlight rolling inland from the coast — racing back to Angband's iron gates as the western sky goes pitch-black.",
                        "next": "enc_024",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Melkor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash the young wolf-packs southward to raid Beleriand's undefended borders and test the Sindar's steel.",
                "reactions": [
                    {
                        "text": "Grey packs pour down through the Pass of Sirion under pale starlight, driving frightened grey-elven hunters back behind Menegroth's rivers and forcing King Thingol to purchase heavy mail from the Dwarves of Belegost. Though you claim no territory yet, you measure every weakness in Beleriand's defense.",
                        "next": "enc_024",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pTrust_Sauron", 0.12),
                            ("pResonance_Sauron", -0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Your wolves shatter two isolated Sindarin watch-camps before recoiling abruptly at the misty border of Region — repelled not by spears, but by Melian's baffling veil of enchantment. Calling the packs home, you spend long quiet decades plotting how to unpick a fellow Maia's boundary.",
                        "next": "enc_023",
                        "des": ("Order_Chaos", 0.45, "pResonance_Sauron", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "The border skirmishes blood your new breed cleanly while keeping your Orc-legions hidden beneath the mountains. When the western sky suddenly darkens and a hideous cry echoes off Lammoth's cliffs, your seasoned wolf-packs are already poised along the passes.",
                        "next": "enc_024",
                        "des": ("pTrust_Sauron", 0.40, "p2Melkor_Fealty_Sauron", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pTrust_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_022",
        "title": "Thuringwethil's Wings Over Beleriand",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.90, "FairForm_Terror", "Greater Than or Equal To", -0.90),
        "prose": (
            "Upon Angband's highest starlit parapet, leathern wings tipped at every joint with curved "
            "iron hooks snap shut against the wind. Thuringwethil, your silent messenger-vampire and "
            "master of night-skins, folds her shadow-cloak and kneels upon the frost-crusted stone. "
            "For three cycles of the stars she has soared high above the green woods and silver rivers "
            "of Beleriand where the Sindar dwell in twilight peace. Her whispered report paints a "
            "vivid map in your mind: King Thingol trading pearl for Dwarven steel inside the thousand "
            "carved halls of Menegroth; Círdan's mariners raising white stone havens along the western "
            "coast; and ringing the forests of Region and Neldoreth, an invisible, shimmering maze of "
            "bewilderment woven by Queen Melian — the sole other Maia who chose to linger in "
            "Middle-earth rather than retreat behind Valinor's mountains. Even Thuringwethil's keen "
            "wings grew dizzy and turned north before crossing that pale border."
        ),
        "options": [
            {
                "text": "Send Thuringwethil back to chart every river-ford, Dwarf-road, and coastal haven while avoiding Melian's Girdle entirely.",
                "reactions": [
                    {
                        "text": "Discipline overrides curiosity: you command Thuringwethil to leave Doriath's silver veil untouched and map every trade-route between Nogrod, Belegost, and the Falas instead. Over quiet decades your cartographers etch complete topographic ledgers of Beleriand in beaten copper — preparing for a war nobody in the South yet expects.",
                        "next": "enc_023",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "Thuringwethil slips above the starlit pines like an unseen cloud, bringing back exact tallies of Sindarin spears, Dwarven hammer-forges, and watch-fires along Sirion. Knowing every hinge of the southern realms gives you quiet mastery long before the eastern sky trembles at Morgoth's return.",
                        "next": "enc_024",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Sauron", 0.08),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Listening to her accounts of Menegroth's carved stone halls and Círdan's graceful harbors stirs an odd, architectural admiration inside you. These Elves build with patience and proportion — making Melkor's habit of reducing kingdoms to charcoal seem all the more infantile.",
                        "next": "enc_023",
                        "des": ("Craft_Sorcery", 0.45, "pRead_Melkor", 0.40, 0.04, ("Morgoth_Echo", -0.10, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Melkor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("pResonance_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Order Thuringwethil and her shadow-kin to sow nightmares and suspicion between the Sindar and the Naugrim Dwarves.",
                "reactions": [
                    {
                        "text": "Wearing whispered illusions and dark wings along the mountain trade-roads, your agents ambush lone couriers and plant forged tokens of blame on both sides. Long before any Orc crosses Sirion, cool mistrust begins to frost the bargain between Menegroth's Elves and the smiths of Nogrod.",
                        "next": "enc_023",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("pResonance_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Night-terrors unsettle the outer villages of Eglarest and Nan Elmoth, driving scattered Elves inward behind Thingol's rivers. Yet Melian's keen watch soon senses a deliberate malice behind the dark wings, tightening Doriath's silver borders just as a terrifying scream echoes from Lammoth.",
                        "next": "enc_024",
                        "des": ("FairForm_Terror", -0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pResonance_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Thuringwethil revels in her dark errands, returning with silver rings stripped from fallen scouts and tales of trembling border-guards. Watching her relish cruelty, you keep her firmly leashed beneath iron discipline so terror serves strategy rather than blind appetite.",
                        "next": "enc_023",
                        "des": ("Order_Chaos", 0.40, "Domination_Mercy", 0.45, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Analyze Thuringwethil's memory of the Girdle's bewilderment, reverse-engineering Melian's enchantment into shadow-wards for Angband.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.10, "Ring_Anchor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.15, "pResonance_Sauron", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Drawing the faint harmonic residue directly from Thuringwethil's clouded recollection, you reconstruct the geometry of Melian's maze in reverse — forging a creeping mist of dread and disorientation around Angband's northern passes that will someday guard Tol-in-Gaurhoth and Mordor alike.",
                        "next": "enc_023",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.12),
                            ("pResonance_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Comparing Melian's subtle veil with Melkor's crude stone walls humbles even your pride for a breath: hers turns wills gently aside without shattering them, wasting zero strength in open violence. You study her elegance in silence while strengthening Angband's silent wards.",
                        "next": "enc_023",
                        "des": ("pResonance_Sauron", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Just as your inverted mist-wards lock cleanly into place along the frost-rimed northern ridge, a suffocating abyssal wave of Unlight washes over Varda's stars from the northwest — tearing open the quiet night moments before Lammoth's terrible shriek summons Angband's legions awake.",
                        "next": "enc_024",
                        "des": ("Morgoth_Echo", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Dismiss Thuringwethil at the misty eaves of Region and walk unveiled to the edge of Melian's Girdle.",
                "secret": True,
                "vis": make_metric_gate(
                    "FairForm_Terror", 0.25, "pResonance_Sauron", 0.25, 0.75,
                    "Guile_Candor", "Greater Than or Equal To", -0.35,
                ),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "Morgoth_Echo", "Less Than or Equal To", 0.45),
                "reactions": [
                    {
                        "text": "Commanding Thuringwethil to wheel back toward the Iron Mountains without looking down, you shed your iron cloak beneath the silver beeches of Region. Stepping barehanded to the shimmering boundary of Doriath, you hum a clear interval from the Timeless Halls — and through the white nightingale-mist, Melian steps forth to answer.",
                        "next": "page_secret_02",
                        "des": ("pResonance_Sauron", 0.50, "FairForm_Terror", 0.45, 0.12, ("Domination_Mercy", -0.10, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "No Orc-captain or Balrog could ever comprehend why the Regent of Angband walks unarmed to the border of an Elven queen. Yet as the pale beech-leaves stir without wind and Melian's grave gaze meets yours across the Girdle, you know only an equal can weigh what Melkor's return will cost Arda.",
                        "next": "page_secret_02",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pResonance_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("pRead_Melkor", 0.10),
                        ],
                    },
                    {
                        "text": "You reach the silver eaves of Region and raise your hand to strike the old harmonic, yet before a single note leaves your throat, the stars above Doriath flicker out beneath rolling Unlight and a monstrous shriek shakes the northwestern horizon — forcing you to race northward to Angband unanswered.",
                        "next": "enc_024",
                        "des": ("Morgoth_Echo", 0.40, "Guile_Candor", 0.35, 0.02),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pResonance_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_023",
        "title": "The Quiet Centuries of Shadow-Craft",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.90, "Order_Chaos", "Greater Than or Equal To", -0.90),
        "prose": (
            "Three ages of the stars glide silently overhead while Melkor kneels in Valinor wearing "
            "a false smile of pardon, whispering gilded poison into the proud ears of the Noldor. "
            "Beneath the ruined northern peaks, your regency over Angband ripens into a quiet marvel "
            "of subterranean industry. Deep ventilation shafts draw sweet cold air past orderly rows "
            "of blast-furnaces; disciplined Orc-cohorts drill in silent iron phalanxes; wolf-packs "
            "and winged couriers knit the wastes into a single watchful net. Alone in your private "
            "foundry beside a glowing crucible of pale gold and iron-dust, you realize an astonishing "
            "truth: without Melkor's blind fury overturning every plan, Middle-earth can be organized "
            "into a clean, frictionless empire. Yet far to the west, the stars begin to dim beneath "
            "a strange, unnatural shadow — warning that the long silence of the North is nearly over."
        ),
        "options": [
            {
                "text": "Pour your finest decades into Ring-prototypes and spirit-anchoring metallurgy, storing your discoveries in vaults sealed from Melkor.",
                "reactions": [
                    {
                        "text": "Behind basalt doors keyed solely to your own palm, you cast seven experimental bands of fine gold alloyed with salvaged lamp-crystal — none yet strong enough to command free wills, yet each humming with clean sympathetic resonance. When the western dark finally heralds Morgoth's return, your deepest craft remains wholly your own.",
                        "next": "enc_025",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "The quiet centuries of undisturbed forging restore something of Aulë's pristine rigor to your hands, even as your ambitions grow colder and more absolute. When news arrives that Fëanor's Noldor have crossed the sea in stolen fire, you already understand how to match Elven craft with deeper calculation.",
                        "next": "enc_026",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.45, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "Handling pure gold and uncorrupted ore beside your solitary hearth wakes a brief, sharp nostalgia for the clean workshops of Almaren before the Lamps fell. You lock the glowing bands inside a lead casket and step upward to meet the storm gathering over Thangorodrim.",
                        "next": "enc_025",
                        "des": ("pRemorse_Sauron", 0.40, "FairForm_Terror", 0.40, 0.04, ("Morgoth_Echo", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Drill the Orc-legions, werewolf-packs, and iron armories to razor readiness for a swift strike into Beleriand.",
                "reactions": [
                    {
                        "text": "For three long centuries your hammers never sleep: ten thousand iron shields, standardized pike-heads, and disciplined supply-trains fill Angband's subterranean magazines to the rafters. When Morgoth returns bearing three blazing jewels and roaring for war, you hand him an engine already primed to drown Beleriand in iron.",
                        "next": "enc_025",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Your relentless drills transform Melkor's snarling, chaotic rabble into silent marching columns that move south along hidden trenches the instant the first Noldorin ships blaze on the western coast — proving that preparation conquers what blind fury only bruises.",
                        "next": "enc_026",
                        "des": ("Domination_Mercy", 0.45, "pTrust_Sauron", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pTrust_Sauron", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Even Gothmog is forced to acknowledge the terrifying scale of your underground armories as Balrog war-standards rise beside your clean iron banners. Yet beneath your courteous salute, you retain absolute control of every storehouse ledger and subterranean sluice-gate.",
                        "next": "enc_025",
                        "des": ("pRivalry_Sauron", 0.40, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pRivalry_Sauron", 0.08),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Draft contingency vaults and eastern roads toward the volcanic plateau of Mordor, hedging against Morgoth's inevitable madness.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.15, "pRead_Melkor", "Greater Than or Equal To", 0.25),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "Order_Chaos", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "Certain that Melkor's hatred of the Valar will eventually pull the sky down upon the North a second time, you send silent surveyors southeast past the misty peaks to chart a mountain-ringed land of fire and ash. Centuries before Angband falls, the foundations of your Second Age empire already exist on copper plates.",
                        "next": "enc_026",
                        "des": ("Autonomy_Fealty", 0.50, "pRead_Melkor", 0.45, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pRead_Melkor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("p2Melkor_Fealty_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "You cache backup ledgers, clean star-metal ingots, and secret cipher-keys inside unmarked alpine shafts carved along the distant eastern spurs of Ered Engrin, then smooth every chisel-mark beneath fallen snow before Morgoth's heavy iron bootsteps shake Angband's grand hall once more.",
                        "next": "enc_025",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Looking down at your secret charts of the wide eastern lands untouched by Beleriand's impending wars, you feel the calm certainty of a master chess-player looking three ages beyond the board — ready to play loyal lieutenant today and sole sovereign tomorrow.",
                        "next": "enc_026",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("pRead_Melkor", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_024",
        "title": "The Cry at Lammoth and the Return of Morgoth",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.90, "pTrust_Sauron", "Greater Than or Equal To", -0.85),
        "prose": (
            "Without warning, the pale stars of Middle-earth gutter behind a suffocating, oily Unlight "
            "drifting eastward from Valinor — the death-shroud of Telperion and Laurelin. Then, across "
            "the cold coastal cliffs of Lammoth beside the Firth of Drengist, erupts a single hideous "
            "shriek so vast and desperate that glacial shelves shear into the sea and the very hills "
            "preserve its echo forever. Melkor has returned — not in serene triumph, but cornered in "
            "the dark by the bloated spider-fiend Ungoliant, howling in mortal terror as her black webs "
            "close around his throat for the blazing treasures clutched in his burned fists! Deep "
            "beneath your feet, Gothmog and his Balrogs roar awake, surging upward through the stone "
            "vents with blazing whips to rescue their master. Your quiet regency shatters in a single "
            "night — and how you answer that desperate cry will define your place in the new war."
        ),
        "options": [
            {
                "text": "Coordinate the Balrog sally with cold tactical precision, driving Ungoliant southward and escorting Melkor home in triumph.",
                "reactions": [
                    {
                        "text": "While Gothmog's fiery whips slash blindly into the suffocating Unlight, you deploy wolf-packs and signal-flares along the ridges to flank the bloated spider until she flees shrieking toward Ered Gorgoroth. Melkor — now forever cursed as Morgoth — clutches his scorched casket and leans heavily upon your steady arm, grateful beyond measure.",
                        "next": "enc_025",
                        "des": ("pTrust_Sauron", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", -0.06),
                            ("pRivalry_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Standing beside Melkor on the ash-strewn crags as the Unlight recedes, you see something that chills even your iron composure: his hands are blackened to the bone by the stolen Silmarils, his stature permanently locked in dark tyrannical flesh. Your master is mightier in malice yet smaller in mind than before.",
                        "next": "enc_025",
                        "des": ("pRead_Melkor", 0.50, "Autonomy_Fealty", 0.40, 0.05, ("Morgoth_Echo", 0.15, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRead_Melkor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pTrust_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your swift, disciplined muster secures the western mountain passes immediately after Ungoliant flees southward, positioning your silent scouts directly above the icy cliffs of the Firth of Drengist — where strange white swan-sails of pursuing Noldorin Elves are already cutting through the cold mist toward Losgar.",
                        "next": "enc_026",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Let Gothmog's Balrogs charge alone into Ungoliant's webs while you seal Angband's inner vaults and greet Morgoth at the gate.",
                "reactions": [
                    {
                        "text": "Refusing to risk your own spirit inside the spider's devouring Unlight, you let Gothmog take the fiery glory on Lammoth's cliffs while you throw open Angband's gleaming, fully stocked halls to welcome Morgoth home. Exhausted and burned, your master rewards the steward who preserved his throne intact.",
                        "next": "enc_025",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pRivalry_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog returns scorched and roaring that you hid behind iron doors while Balrogs bled for their lord. You calmly present Morgoth with three centuries of untouched armory ledgers and Beleriand maps — silencing the fire-demon's fury with pure strategic indispensability.",
                        "next": "enc_025",
                        "des": ("Order_Chaos", 0.45, "pRivalry_Sauron", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRivalry_Sauron", 0.14),
                            ("Guile_Candor", 0.10),
                            ("pTrust_Sauron", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "While the howling Balrogs battle the bloated spider along the darkened coast, you quietly relocate your private Ring-notebooks and northern survey plates into an unmarked sub-vault before marching west to observe the furious Elven armada driving down upon the frozen Firth of Drengist.",
                        "next": "enc_026",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.45, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("pTrust_Sauron", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Pause a single chilling heartbeat as the cry echoes, weighing whether letting Ungoliant devour Melkor would leave Middle-earth solely yours.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.15, "pRead_Melkor", "Greater Than or Equal To", 0.25),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "pTrust_Sauron", "Less Than or Equal To", 0.65),
                "reactions": [
                    {
                        "text": "For three heartbeats of absolute stillness you hold back the signal-horn, imagining a world rid of both Valarin lethargy and Melkor's blind madness — ruled cleanly by Mairon alone. Only the certainty that Ungoliant would consume Angband next breaks your trance; you sound the rally, carrying treason locked behind an impassive mask.",
                        "next": "enc_025",
                        "des": ("Autonomy_Fealty", 0.55, "pRead_Melkor", 0.45, 0.10, ("p2Melkor_Fealty_Sauron", 0.20, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pRead_Melkor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pTrust_Sauron", -0.06),
                            ("Morgoth_Echo", -0.06),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Your brief hesitation lets Gothmog reach Lammoth first, yet also grants you precious minutes to siphon a shred of the drifting Unlight into a blackened phial — a terrifying substance of void-craft that you conceal before Morgoth's shadowed court sweeps back into Angband.",
                        "next": "enc_025",
                        "des": ("Craft_Sorcery", -0.40, "Ring_Anchor", 0.45, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRivalry_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "When Morgoth returns scarred and raging, raising three smoking peaks of ash and slag above Angband's gates as Thangorodrim, his paranoid gaze lingers a shade too long on your cool face. You swiftly volunteer to take command of the southern watch toward Losgar.",
                        "next": "enc_026",
                        "des": ("p2Melkor_Fealty_Sauron", -0.35, "Guile_Candor", 0.45, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Melkor_Fealty_Sauron", -0.08),
                            ("pRead_Melkor", 0.12),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Raise the smoke-plumes of Angband's vents skyward to blind the western horizon and herald Morgoth's return in terror.",
                "reactions": [
                    {
                        "text": "Unleashing every volcanic furnace at once, you blanket the northern wastes in choking ash-cloud that meets Morgoth's rising rage overhead — laying the fiery foundations for the triple peaks of Thangorodrim. Morgoth strides through his iron gates roaring praise for the lieutenant who kept the North dark and dreadful.",
                        "next": "enc_025",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.12),
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "The towering ash-column swallows the stars across northern Beleriand, terrifying every Elf and beast within a hundred leagues — until a sudden scarlet glare leaps upward from the western shore at Losgar, answering your smoke with Elven fire.",
                        "next": "enc_026",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Even as you loose the billowing sulfur-clouds to please your returning master's dark temper, you channel the molten lava-flow along clean structural trenches so the rising volcanic spires of Thangorodrim reinforce Angband's shattered roof rather than crushing your carefully built lower foundries.",
                        "next": "enc_025",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_025",
        "title": "The Iron Crown and the Three Burning Jewels",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the deepest smithy beneath the newly raised ash-towers of Thangorodrim, the heat is "
            "neither volcanic nor ordinary: it is pure, unbearable radiance. Upon an obsidian block "
            "before Morgoth's charred fists rest three jewels no larger than hazelnuts, yet each burns "
            "with the living, unstained light of the Two Trees that died in Valinor — the Silmarils "
            "wrought by Fëanor of the Noldor. The air around them smells of ozoned silver and clean "
            "spring rain, scorching even the black smoke rising from Morgoth's shoulders. Beside them "
            "lies a colossal crown of cold iron hammered thick as a fortress gate. 'Set them fast, "
            "Gorthaur,' Morgoth rasps, his eyes bloodshot with agony and covetous obsession, refusing "
            "to release the jewels even as they blister his flesh. 'Bind them above my brow so that "
            "neither Vala nor Elf may pry them loose while Arda endures.' Holding your Aulëan tongs "
            "inches from Fëanor's impossible craft, you feel both professional awe and chilling clarity."
        ),
        "options": [
            {
                "text": "Forge an immaculate iron setting using Aulë's deepest tempering art, locking the Silmarils fast while studying their crystal lattice.",
                "reactions": [
                    {
                        "text": "With steady, gloved precision you shape twelve interlocking iron prongs around Fëanor's burning jewels without cracking a single facet. Even through scorched tongs your craftsman's mind drinks in the secret of how Fëanor captured living spirit-light inside impenetrable crystal — a principle that will one day surpass mere gems in gold.",
                        "next": "enc_026",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "When Morgoth lifts the finished Iron Crown onto his brows, the hallowed radiance sears his forehead with unhealing pain, yet he laughs madly and names himself King of the World. You bow deeply, privately marveling at how a single Elf's genius has enslaved the Dark Lord's own mind.",
                        "next": "enc_026",
                        "des": ("pRead_Melkor", 0.50, "Order_Chaos", 0.40, 0.05, ("Autonomy_Fealty", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Melkor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Looking directly into the living light of Telperion and Laurelin for the first and only time in Middle-earth pierces your cold armor with sudden, piercing grief for the unmarred beauty you abandoned in Aman. You extinguish the forge-coals swiftly and step out toward the waiting war-maps.",
                        "next": "enc_026",
                        "des": ("pRemorse_Sauron", 0.45, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Craft_Sorcery", 0.10),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Temper the crown's iron with dark sorcery and shadow-quenching so Morgoth's dread amplifies the jewels' blinding glare.",
                "reactions": [
                    {
                        "text": "You quench the white-hot iron prongs in black brimstone and whisper cold curses of bondage into the seams until the crown radiates oppressive majesty. When Morgoth sets the heavy iron upon his head, every Balrog and Orc in Angband drops trembling to the basalt floor — and the War of the Jewels truly begins.",
                        "next": "enc_026",
                        "des": ("Morgoth_Echo", 0.50, "Craft_Sorcery", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "The dark quenching shields Morgoth's palms from immediate flame yet makes the crown unbearably heavy, bowing his neck ever further downward toward the iron earth. Even Gothmog averts his fiery gaze as you seal the third blazing stone into place.",
                        "next": "enc_026",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pRivalry_Sauron", -0.06),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Binding sorcerous iron around hallowed Valinorean light leaves your own fingertips blackened, blistered, and stinging for days afterward — a cold physical reminder that sheer malice can cage living brilliance only at a severe, lingering cost to the jailer who dares hold it.",
                        "next": "enc_026",
                        "des": ("pRead_Melkor", 0.40, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Calibrate the central claw with a hair-fine hidden tension-seam — insurance that no crown is ever wholly beyond a smith's reach.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.15, "Craft_Sorcery", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.10, "pRead_Melkor", "Greater Than or Equal To", 0.25),
                "reactions": [
                    {
                        "text": "Beneath three layers of hammered iron filigree you leave a microscopic harmonic cleavage in the middle setting — invisible to Morgoth's maddened gaze, yet responsive to a single clean blade-edge struck at the exact angle. Centuries hence, even a mortal knife will find that flaw, while today it reminds you who truly masters iron.",
                        "next": "enc_026",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pRead_Melkor", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Morgoth claims the heavy Iron Crown with a triumphant roar, blind to the quiet architectural signature hidden beneath the central Silmaril. Watching him stagger under the jewel's burning weight, you know his dynasty is already mortal — and resolve to outlive it.",
                        "next": "enc_026",
                        "des": ("Order_Chaos", 0.45, "pRead_Melkor", 0.45, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRead_Melkor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you conceal the hairline seam, the dazzling perfection of Fëanor's Silmarils ignites a cold competitive fire inside your chest: the Noldor who crafted these jewels are crossing the sea even now, and you mean to test their finest smiths before this Age ends.",
                        "next": "enc_026",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pAwe_Sauron", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_026",
        "title": "The Burning of the Ships at Losgar",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far to the west where the Firth of Drengist bites deep into the frozen coast, a sudden "
            "tower of crimson flame leaps high against the underside of Thangorodrim's black clouds. "
            "Your winged couriers wheel down to the iron parapet with astonishing tidings: Fëanor and "
            "the fierce vanguard of the Noldor have crossed the Sundering Sea in white swan-ships "
            "seized in blood at Alqualondë, and now at Losgar Fëanor has put the entire fleet to the "
            "torch — stranding his own half-brother Fingolfin upon the grinding ice of the Helcaraxë! "
            "Behind you, Morgoth laughs like cracking iron and unleashes his Orc-legions southward to "
            "crush the newcomers under starlight before the promised Sun can rise. You gaze across "
            "the red-lit haze of Ard-galen and measure the new enemy with icy exhilaration: proud, "
            "brilliant, self-divided craftsmen exiled from Valinor's grace. The quiet Age of Stars is "
            "finished; the Siege of Beleriand begins tonight."
        ),
        "options": [
            {
                "text": "Assume command of Angband's strategic doctrine — exploiting the Noldor's bitter blood-feuds through spies, lies, and calculated pressure.",
                "reactions": [
                    {
                        "text": "If Fëanor burns his own kinsmen's ships before striking a single blow against Angband, then Elven pride will be your deadliest weapon in the coming centuries. Taking charge of the northern watch-networks and western fortresses, you step into the Siege of Beleriand determined to turn every Noldorin house against its neighbors.",
                        "next": "enc_027",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act3_siege_beleriand"],
                        "deactivate_spools": ["spool_act2_trees_angband"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pTrust_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pSuspicion_Annatar", 0.06),
                        ],
                    },
                    {
                        "text": "While Gothmog's Balrogs charge down toward Mithrim to meet Fëanor's reckless fury in open battle, you quietly dispatch Thuringwethil's spies and Draugluin's wolves to secure the Pass of Sirion — already eyeing the fair Elven watchtower that will one day rise upon Tol Sirion.",
                        "next": "enc_027",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_act3_siege_beleriand"],
                        "deactivate_spools": ["spool_act2_trees_angband"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pAwe_Sauron", 0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "Watching the scarlet fire of Losgar fade into dawn's first rumor, you polish your serene, unblemished mask once more. The Noldor are disciples of Aulë just as you once were; someday their hunger for craft will deliver them into your palm far cleaner than spears ever could.",
                        "next": "enc_027",
                        "des": ("FairForm_Terror", 0.45, "Craft_Sorcery", 0.40, 0.04, ("Guile_Candor", 0.35, -0.25)),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_act3_siege_beleriand"],
                        "deactivate_spools": ["spool_act2_trees_angband"],
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash the full fury of your drilled Orc-hosts and werewolf-packs into Dagor-nuin-Giliath to break the Noldor on the shore.",
                "reactions": [
                    {
                        "text": "Black horns echo down from Thangorodrim as your iron-clad legions and howling wolf-packs thunder onto the starlit plain of Mithrim. Though the fierce light in the Noldor's eyes shocks even your veterans, the brutal clash teaches you every measure of Elven steel as the long Siege of Beleriand locks shut.",
                        "next": "enc_027",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_act3_siege_beleriand"],
                        "deactivate_spools": ["spool_act2_trees_angband"],
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pAwe_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your Orcs crash into Fëanor's vanguard under the dying stars, forcing the Noldor to bleed for every league of Beleriand while Gothmog's Balrogs close in for the kill. From the high smoke-ridge you mark which Elven princes fight with fire and which fight with patience.",
                        "next": "enc_027",
                        "des": ("FairForm_Terror", -0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_act3_siege_beleriand"],
                        "deactivate_spools": ["spool_act2_trees_angband"],
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pAwe_Sauron", 0.08),
                            ("pRivalry_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Even as the Battle-under-Stars proves the Noldor far fiercer than the quiet Sindar, your disciplined reserves hold the passes intact and prevent a rout at Angband's gates — cementing your authority as Morgoth's chief war-architect for the bloody centuries ahead.",
                        "next": "enc_027",
                        "des": ("pTrust_Sauron", 0.45, "p2Melkor_Fealty_Sauron", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_act3_siege_beleriand"],
                        "deactivate_spools": ["spool_act2_trees_angband"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Study the Noldor's desperate oath and kinslaying fire with cold detachment, preparing your own ascent when Morgoth overreaches.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.10, "pRead_Melkor", "Greater Than or Equal To", 0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.15, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Two mad titans now lock horns across Beleriand: Morgoth chained to three burning jewels, and Fëanor's sons bound by an oath of ruin that has already stained their hands with kinsmen's blood. You turn smoothly into the new Age intending to harvest wisdom, strongholds, and power while both sides bleed each other dry.",
                        "next": "enc_027",
                        "des": ("Autonomy_Fealty", 0.50, "pRead_Melkor", 0.45, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act3_siege_beleriand"],
                        "deactivate_spools": ["spool_act2_trees_angband"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pRead_Melkor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Watching the golden swan-ships burn into black ribs upon the western ice strikes a strange, sober chord inside you: even the wisest of the Firstborn have learned Melkor's lesson of reckless destruction. Setting your jaw, you ride down to the Sirion marches to impose colder mastery upon the chaos.",
                        "next": "enc_027",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_act3_siege_beleriand"],
                        "deactivate_spools": ["spool_act2_trees_angband"],
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pRemorse_Sauron", 0.04),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "As the crimson reflection of Losgar dies and the first pale golden rumor of the rising Sun breaks in the West, you salute Morgoth's Iron Crown without a tremor — already measuring which western fortresses will bear your personal banner during the Siege of Beleriand.",
                        "next": "enc_027",
                        "des": ("Guile_Candor", 0.45, "p2Melkor_Fealty_Sauron", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act3_siege_beleriand"],
                        "deactivate_spools": ["spool_act2_trees_angband"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("pAwe_Sauron", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_act2_encounters(start_index: int = 12) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_act2_trees_angband",
        specs=ACT2_SPECS,
        start_creation_index=start_index,
        act_num=2,
    )
