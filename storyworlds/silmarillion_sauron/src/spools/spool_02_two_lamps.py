#!/usr/bin/env python3
"""Spool 02 · Act II · The Two Lamps & The Fall of Almaren (enc_016 .. enc_030).
3-lane braided diamond DAG (depth 5-6, 15 scenes, 100% reachable from enc_016)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_02_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_016",
        "title": "The Spring of Arda on Almaren",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Upon the green isle of Almaren in the heart of the Great Lake, the Spring of Arda "
            "unfolds beneath blended day. From northern Helcar pours the silver-blue radiance of "
            "Illuin, while southern Ringil answers in rivers of warm Ormal-gold, waking forests of "
            "beech and cedar across Middle-earth. On the white marble quay, the Valar rest from "
            "their labors beneath woven silk canopies as Yavanna crowns wild deer with star-blossoms "
            "and Tulkas wrestles laughing spirits in the clover. Beside Aulë's brass instrument-cases, "
            "you wear spotless craft-raiment of pale silver and copper — outward warden of the Lamps' "
            "masonry, admired by every house. Yet through the calm stone beneath your boots travels "
            "a faint, sub-audible tremor from beyond the northern frost: Melkor has slipped back "
            "into Arda unseen, delving deep beneath the rising Iron Mountains. Three roads lie open "
            "before your measuring gaze."
        ),
        "options": [
            {
                "text": "Assume Aulë's inspection mantle and ascend northward to Illuin's high ice-gallery to audit the pillar's seams.",
                "reactions": [
                    {
                        "text": "Aulë blesses your vigilance as you lift his brass calipers and take wing over the brightening woods toward Helcar's spire. Behind you, Almaren's laughter fades into warm mist; ahead, the northern sky cools to crystalline slate where light and secret treason share a razor-thin border.",
                        "next": "enc_017",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.12),
                            ("Guile_Candor", 0.06),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Every step along the northern causeway sharpens your private calculation: whoever controls the stress-ledgers of Illuin holds the pulse of the Spring itself. Aulë trusts his chief surveyor without reserve, never imagining that your brass gauges now measure fracture tolerances as keenly as repairs.",
                        "next": "enc_017",
                        "des": ("Guile_Candor", 0.48, "pAule_Craft", 0.35, 0.05, ("Autonomy_Fealty", 0.15, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pAule_Craft", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Before you clear the island's northern jetty, Oromë's silver horns ring across the meadows announcing Tulkas's bridal feast. Paused between duty and opportunity, you linger beside the gilded pavilions to weigh how carelessly the fourteen Powers guard the bright paradise they raised.",
                        "next": "enc_018",
                        "des": ("FairForm_Terror", 0.40, "pManwe_Echo", -0.35, 0.03),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pManwe_Echo", -0.08),
                            ("p2Aule_Manwe_Sauron", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Remain amidst Almaren's radiant pavilions, cultivating the Valar's unguarded trust as Tulkas prepares to wed Nessa.",
                "reactions": [
                    {
                        "text": "Clad in luminous grace, you move through the flowering sward pouring spiced nectar for Varda's maidens and praising Yavanna's towering oaks. Your serene courtesy disarms every cautious watcher, letting you memorize patrol rhythms and unguarded passes while the island surrenders itself wholly to song.",
                        "next": "enc_018",
                        "des": ("FairForm_Terror", 0.48, "Guile_Candor", 0.42, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pManwe_Echo", -0.10),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("pMelian_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "Beneath the laurel-draped arcades you mark how quickly victory softens even the Powers of Arda. Tulkas boasts with empty hands, Manwë gazes only at the cloudless zenith, and no iron wall shields the Great Lake — confirming your cold belief that benevolence without vigilance invites ruin.",
                        "next": "enc_018",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pEonwe_Echo", 0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Even amid fragrant garlands and bright harps, the distant vibration beneath the basalt pier pulls relentlessly at your craftsman's instinct. Excusing yourself with flawless tact, you slip northward toward Helcar's shining pillar before the bridal dance reaches its height.",
                        "next": "enc_017",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.35, 0.03),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Slip beyond Oromë's northern boundary-stones at dusk to inspect Melkor's hidden diggings beneath the Iron Mountains.",
                "reactions": [
                    {
                        "text": "Dropping your luminous cloak to a grey mist of winter cloud, you cross the frozen thaw-line unseen by Manwë's eagles. Where Illuin's silver beams thin into jagged shadow beneath the Ered Engrin, black-armored sentries salute your cold lantern and lead you downward into Utumno's smoking ribs.",
                        "next": "enc_019",
                        "des": ("Morgoth_Echo", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("pMelkor_Order", 0.10),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "You travel north not as a kneeling vassal but as a sovereign engineer inspecting a perilous ally's foundations. Crossing the black scree into Utumno's frost-bound approaches, you already see how Melkor's spite wastes primeval iron — and how indispensably he needs your precision to prevail.",
                        "next": "enc_019",
                        "des": ("Autonomy_Fealty", 0.48, "Order_Chaos", 0.38, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Halfway across the frozen plains, a sudden gale sweeps down from Helcar's glacier, laying bare an ominous shimmer along Illuin's northern masonry. Diverting upward onto the ice-gallery first, you inspect the pillar's whistling joints before descending into Melkor's subterranean dark.",
                        "next": "enc_017",
                        "des": ("Craft_Sorcery", 0.42, "Ring_Anchor", 0.35, 0.02),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Walk the white causeway beside Aulë and Melian, weighing whether Almaren's harmony can truly endure without iron law.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Morgoth_Echo", "Less Than or Equal To", 0.30, "pAule_Craft", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "Beside the mirror-bright lake, Aulë speaks warmly of honest proportion while Melian listens to the wind threading young leaves. For one lucid hour the Spring of Arda seems genuinely worth defending — stirring a quiet, aching restraint inside your calculating breast as the bridal horns call.",
                        "next": "enc_018",
                        "des": ("Domination_Mercy", -0.48, "pMelian_Fair", 0.42, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pMelian_Fair", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "Your poised questions draw admiration from Aulë and quiet scrutiny from Melian, who notices how your eyes return again and again to the pale northern horizon. Promising to double-check Helcar's bracing before the dance ends, you glide gracefully northward carrying both trust and secret doubt.",
                        "next": "enc_017",
                        "des": ("pMelian_Order", 0.45, "Order_Chaos", 0.40, 0.05, ("Guile_Candor", 0.10, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pMelian_Order", 0.10),
                            ("pAule_Craft", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Even Melian's gentle wisdom cannot silence the hard geometry of the north: Aulë builds beauty without walls, and walls alone survive malice. Bidding them serene farewell at the twilight landing, you vanish into the northern mist to gauge Melkor's rising fortress firsthand.",
                        "next": "enc_019",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.38, 0.03),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pMelian_Fair", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_017",
        "title": "Illuin's Ice-Gallery — The Northern Watch",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far above the frozen northern shelf, you walk the narrow ring-gallery carved beneath "
            "the blazing star-metal basin of Illuin. Varda's liquid fire roars overhead like a captive "
            "sun, bathing the sheer ice-pillar of Helcar in blinding silver-blue splendor while wind "
            "howls across twenty leagues of gleaming tundra below. From this dizzying eyrie you can "
            "see what no Vala resting on Almaren perceives: far beyond the bright horizon, thin "
            "ribbons of black sulfur-smoke curl silently out of newly heaved iron crags — the hidden "
            "flues of Utumno drinking the cold air. To the west, grey squalls churn over Ulmo's "
            "outer sea where Ossë plays with restless thunderheads. In your left hand lies Aulë's "
            "golden ledger of official survey-notes; tucked inside your sleeve rests a cold slate of "
            "northern cipher."
        ),
        "options": [
            {
                "text": "Inscribe falsified thermal readings into Aulë's ledger, attributing the distant northern haze to harmless sea-shelf vents.",
                "reactions": [
                    {
                        "text": "Your silver stylus moves across vellum with immaculate Aulëan neatness, translating Melkor's subterranean smoke into benign geothermal drift. Returning down the spiral stair toward Aulë's workshop, you secure Utumno another undisturbed age of excavation while your reputation for meticulous diligence shines brighter than ever.",
                        "next": "enc_020",
                        "des": ("Guile_Candor", 0.50, "pAule_Craft", 0.38, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pAule_Craft", 0.08),
                            ("pMelkor_Order", 0.10),
                            ("p2Aule_Manwe_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Even while doctoring the official bearings, you record the true vector of Utumno's flues inside a private cipher locked to your own memory — keeping leverage over both Melkor's secrecy and Aulë's trust as you descend toward the central foundry.",
                        "next": "enc_020",
                        "des": ("Autonomy_Fealty", 0.48, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "A sudden roar of sleet from the western headland gives your deception a ready-made scapegoat: Ossë's unruly storms are already blurring the outer sea-mists. You glide westward toward the spray-lashed cliffs to weave the sea-spirit's tumult directly into your cover story.",
                        "next": "enc_021",
                        "des": ("FairForm_Terror", 0.40, "Guile_Candor", 0.42, 0.03),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pManwe_Echo", -0.06),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Chart the dark northern plumes with scrupulous fidelity, postponing your betrayal until you gauge Aulë's reaction.",
                "reactions": [
                    {
                        "text": "Honest geometry triumphs for a cold heartbeat over intrigue: your charcoal sketches trace every sulfur chimney along the Ered Engrin with crystal accuracy. Descending to Aulë's workshop with the unvarnished scroll, you wait to see whether the Smith possesses the sternness to act decisively.",
                        "next": "enc_020",
                        "des": ("Craft_Sorcery", 0.48, "Guile_Candor", -0.42, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", -0.10),
                            ("pAule_Craft", 0.12),
                            ("pAule_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Gazing down at your own precise chart, a chill of contempt washes over you: even if you lay this proof before Manwë's throne, the Valar will convene councils while Melkor tempers iron. You fold the scroll quietly and turn toward the western coast to watch Ossë's gathering tempest.",
                        "next": "enc_021",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pEonwe_Echo", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "The pure silver light pouring off Illuin's rim catches the facets of your brass quadrant, stirring a sharp, unexpected grief for a world so finely balanced yet already marked for fracture. Carrying both warning and doubt, you descend toward Aulë's familiar hearths.",
                        "next": "enc_020",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.38, 0.03, ("Morgoth_Echo", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Sound Helcar's crystal core with a tuned bronze rod, mapping the exact fracture-frequency where starlight turns brittle under cold.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.10, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "A single low bell-tone shivers down two miles of clear ice, revealing a hidden shear-plane right beneath the star-metal seating ring. The discovery thrills your ruthless mind: not brute siegecraft, but one tuned shock will topple Illuin — knowledge you lock tightly beneath your breast.",
                        "next": "enc_020",
                        "des": ("Ring_Anchor", 0.48, "Craft_Sorcery", 0.42, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "The ringing chime echoes faintly across the western breakers, drawing a low answering boom from Ossë's storm-fronts along the coast. Intrigued by how sea-quakes amplify Helcar's pitch, you descend swiftly toward the stormy littoral to study the coupling of water and frost.",
                        "next": "enc_021",
                        "des": ("Morgoth_Echo", 0.45, "Order_Chaos", 0.38, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "As the bronze rod hums against the singing ice, you realize how easily the same equation could brace Helcar forever against Melkor's spite — if only the Valar granted you sovereign authority over Arda's defenses. Torn between pride and resentment, you glide toward the western cape.",
                        "next": "enc_021",
                        "des": ("Autonomy_Fealty", 0.46, "pEonwe_Echo", -0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pEonwe_Mercy", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_018",
        "title": "Tulkas Weds Nessa — The Unguarded Feast",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Upon the wide blossoming sward of Almaren, the Valar celebrate the wedding of Tulkas "
            "Astaldo and fleet-footed Nessa beneath an endless noon of gold and silver. Garlands of "
            "living star-lilies hang between marble colonnades; Oromë's great horns sound peace across "
            "the waters; and Nessa dances with luminous speed across the uncut clover while her "
            "bridegroom laughs like warm summer thunder. Never since the First War have the fourteen "
            "Powers stood so wholly unguarded. At length, weary with gladness and golden wine, Tulkas "
            "lays himself down upon the soft grass and falls into deep, dreamless slumber — the sole "
            "champion Melkor truly fears, sleeping unarmed beneath open sky. Beyond the eastern shore "
            "a faint sourness creeps into the wind, while west of the lake Ossë's thunder mutters."
        ),
        "options": [
            {
                "text": "Toast the bridal pair in dazzling silver poise, quietly clocking every gap in Oromë's patrols while Tulkas sleeps.",
                "reactions": [
                    {
                        "text": "Raising a chased goblet of your own smithing, you deliver a brief, crystalline blessing that wins Manwë's warm nod and Aulë's proud smile. Behind your gracious eyes, every unguarded ferry, sleeping herald, and silent watch-tower falls neatly into a cold tactical ledger bound for the North.",
                        "next": "enc_021",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.42, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pManwe_Echo", -0.10),
                            ("p2Aule_Manwe_Sauron", -0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Looking down at Tulkas's broad, sleeping shoulders upon the clover, you feel a cold disdain sharper than hatred: strength without discipline is mere slumber waiting for a knife. Slipping past the wine-tables, you trace the sour eastern draft toward Yavanna's distant timberline.",
                        "next": "enc_022",
                        "des": ("Domination_Mercy", 0.48, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your flawless performance fools nearly every spirit on the sward, save Eönwë, whose keen glance lingers a fraction too long upon your unsmiling lips once the toast ends. Smoothly shifting your stride toward the western pier, you decide to cloud the air with Ossë's gathering squalls.",
                        "next": "enc_021",
                        "des": ("pEonwe_Echo", 0.42, "Guile_Candor", 0.40, 0.03, ("FairForm_Terror", 0.25, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pEonwe_Echo", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Manwe_Eonwe_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Slip unseen from the garlands as Tulkas sleeps and cross the eastern channel to inspect the sour draft in Yavanna's woods.",
                "reactions": [
                    {
                        "text": "Gliding across the reed-flats in muted grey raiment, you reach the outer birch-groves before any herald misses your presence. Already black moss clings to the northern trunks — proof that Melkor's creeping poison is leaking out of Utumno weeks ahead of your calculated schedule.",
                        "next": "enc_022",
                        "des": ("Order_Chaos", 0.48, "Morgoth_Echo", 0.38, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Moving swiftly through the silent timberline, you feel an urgent flicker of dread — not for Melkor's secrecy, but for the innocent green woods twisting beneath northern gall. Yet even mercy now arrives wrapped in calculation as you step deeper into the stricken glades.",
                        "next": "enc_022",
                        "des": ("Domination_Mercy", -0.45, "pMelian_Fair", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pMelian_Fair", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "As your skiff clears the eastern shallows, a sudden squall driven off the western cape whips cold spray across the lake, forcing you first to the stormy headland where Uinen's heralds are already clamoring about Ossë's unseasonable fury.",
                        "next": "enc_021",
                        "des": ("pManwe_Echo", -0.35, "Craft_Sorcery", 0.40, 0.02),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pManwe_Echo", -0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Seek quiet counsel with Eönwë and Melian beside the outer colonnade, testing whether anyone perceives the sleeping danger.",
                "reactions": [
                    {
                        "text": "Eönwë laughs gently that no darkness dares return while Tulkas guards Almaren, yet Melian's grey eyes meet yours over the silver cup without illusion. She hears the faint dissonance beneath the flutes, and your polite parting carries the weight of two minds recognizing rivals.",
                        "next": "enc_022",
                        "des": ("pMelian_Fair", 0.45, "pEonwe_Mercy", -0.38, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.12),
                            ("pMelian_Order", 0.10),
                            ("pEonwe_Mercy", -0.08),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "When you suggest politely that permanent stone watch-towers ought to ring the northern shores, Eönwë replies that Manwë wills no fortress to mar the Spring. You bow smoothly, secretly confirmed that Almaren's masters are too gentle to survive the iron age already breaking over them.",
                        "next": "enc_021",
                        "des": ("p2Eonwe_Aule_Sauron", 0.44, "Order_Chaos", 0.44, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pEonwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Speaking candidly of your unease beneath the bright colonnade softens Eönwë's customary reserve; he walks you to the eastern jetty speaking fondly of Aulë's craftsmanship, leaving a stinging ember of loyalty behind your cool mask as you set out toward the eastern groves.",
                        "next": "enc_022",
                        "des": ("p2Manwe_Eonwe_Sauron", -0.44, "Domination_Mercy", -0.40, 0.03),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Guile_Candor", -0.10),
                            ("Domination_Mercy", -0.10),
                            ("pEonwe_Echo", -0.10),
                            ("p2Manwe_Eonwe_Sauron", -0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Draw Ossë's storm-heralds aside by the western jetty and flatter their pride until they conjure a blinding sea-squall.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "FairForm_Terror", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "A few silk-smooth remarks about how Manwë's calm winds dull the majesty of the sea are all Ossë's proud vassals require. Within the hour towering whitecaps lash the western shore, wrapping the northern horizon in convenient storm-mist while every Vala blames the sea's wild humor.",
                        "next": "enc_021",
                        "des": ("Guile_Candor", 0.50, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("pManwe_Echo", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Manipulating lesser Ainur through vanity instead of chains feels clean as oiled gearwork. Watching the storm-clouds wall off the western sky on your exact timetable, you stride toward the headland already perfecting the false report that will seal Almaren's blindness.",
                        "next": "enc_021",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.42, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "The rising gale drives cold northern smoke low across the Great Lake instead of dispersing it, spilling grey ash directly over the eastern shore. Cursing the unpredictability of wild spirits, you hurry eastward to contain the blight before Oromë's riders spot the trail.",
                        "next": "enc_022",
                        "des": ("Craft_Sorcery", 0.40, "pMelian_Order", 0.35, 0.02),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pMelian_Order", 0.08),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_019",
        "title": "Utumno's First Vaults Beneath the Iron Mountains",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Deep under the newly thrust fangs of the Ered Engrin, where Illuin's northern rays die "
            "in blue permafrost, Melkor has hollowed the earliest abyssal galleries of Utumno. Frost "
            "cakes walls of cracked obsidian; rivers of bitter slag groan through unlined shafts; and "
            "Gothmog's Balrogs drive shrieking shadow-spirits to heave black iron piers without plumb "
            "or level. Upon a jagged dais of volcanic glass, Melkor towers in cold majesty, his gaze "
            "hungry as an unlit furnace. 'Almaren sleeps in flower-chains, Mairon,' he murmurs, his "
            "voice vibrating through the frozen stone. 'Give me the measure of Aulë's pillars and the "
            "hour of their weakness, and the coming world shall answer our will.' Yet even here your "
            "architect's eye sees reckless haste: Utumno's unsealed fumes are already seeping southward "
            "into the eastern woods."
        ),
        "options": [
            {
                "text": "Lay out an austere engineering plan to shore up Utumno's crumbling galleries and seal its leaking venom-vents.",
                "reactions": [
                    {
                        "text": "Ignoring Gothmog's smoky sneer, you draw crisp load-arches across the frosted obsidian floor with a silver point. Melkor's dark eyes brighten with cold satisfaction: where his raw violence only gouged caverns, your geometry turns a pit into an unbreakable citadel before you slip back toward Aulë's forge.",
                        "next": "enc_020",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.14),
                            ("pGothmog_Order", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Your relentless precision exposes three collapsed shafts where Balrog recklessness wasted precious meteoric ore. Melkor rebukes his flame-captains in freezing silence and grants you sealed command over the eastern vent-lines — binding Utumno's survival quietly to your mind.",
                        "next": "enc_022",
                        "des": ("Autonomy_Fealty", 0.48, "pMelkor_Order", 0.40, 0.05, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Shaping stone inside Melkor's freezing dark leaves an oily black sheen along your golden calipers and stains your sleeves with sulfur-frost — an unsettling taste of how swiftly pure Aulëan craft curdles toward cold sorcery when bent to shore up Utumno's subterranean vaults before you return south.",
                        "next": "enc_020",
                        "des": ("Morgoth_Echo", 0.46, "Craft_Sorcery", -0.38, 0.03),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("pMelkor_Fealty", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Deliver Almaren's patrol timings in full and claim sole dominion over the eastern marches and border-spies.",
                "reactions": [
                    {
                        "text": "Melkor lays a freezing iron palm upon your shoulder as your timetable reveals Tulkas's unguarded bridal hours. Naming you master of the eastern scouts, he bids you ride southward to corral the creeping blight and keep Oromë's riders blind until the Pillars crack.",
                        "next": "enc_022",
                        "des": ("Guile_Candor", 0.48, "pMelkor_Fealty", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Fealty", -0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Your cool readiness to trade Almaren's bright peace for territorial command pleases Melkor while awakening deep, smoldering jealousy among Gothmog's fiery captains. You stride down the frost-rimmed eastern tunnel flanked by silent shadow-wolves, savoring the clean metallic weight of unshared border authority across the waking woods.",
                        "next": "enc_022",
                        "des": ("Domination_Mercy", 0.48, "FairForm_Terror", -0.38, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Before releasing you to govern the eastern marches, Melkor demands exact metallurgical assays of Illuin's star-metal regulator alloys — sending you straight back across the thaw-line into Aulë's sunlit workshop with double-dealing sharp as a graver's edge hidden seamlessly beneath your silver sleeves.",
                        "next": "enc_020",
                        "des": ("Craft_Sorcery", 0.42, "Guile_Candor", 0.42, 0.02),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pMelkor_Fealty", -0.10),
                            ("pMelkor_Order", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Yield only partial sketches of the Pillars while keeping Aulë's deepest alloy ratios locked behind your own brow.",
                "reactions": [
                    {
                        "text": "You speak smoothly of masonry tolerances while withholding the exact harmonic key to Helcar's basin. Melkor's piercing gaze lingers upon your composed face — half-suspecting your reserve, yet forced to value the sole mind capable of unlocking Aulë's finest handiwork.",
                        "next": "enc_020",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.44, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Walking out of Utumno's jagged frost-gates with your truest craft-secrets still unspent feels like carrying a hidden iron crown beneath a silver cloak. Returning southward across the bright lake toward Aulë's workshop, you belong neither wholly to the Valar nor to Melkor's chaotic throne.",
                        "next": "enc_020",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor tests your guarded loyalty by dispatching you eastward under freezing star-mist alongside a silent pack of cold shadow-hounds to inspect the creeping rot along Yavanna's sunlit timberline — watching closely from his high ice-crags whether Aulë's proud apprentice balks at seeing living woods turn black.",
                        "next": "enc_022",
                        "des": ("Morgoth_Echo", 0.42, "Domination_Mercy", 0.35, 0.03),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("pUngoliant_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Challenge Gothmog's clumsy iron-forging openly before Melkor, proving subtle espionage outcuts raw Balrog flame.",
                "vis": make_metric_gate("Order_Chaos", 0.25, "Autonomy_Fealty", 0.15, 0.75, "pGothmog_Order", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.10, "Morgoth_Echo", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Holding up a blistered spearhead hammered by Gothmog's smiths, you snap its brittle neck cleanly between two fingers. Utumno's vaulted chamber freezes; Melkor laughs softly like cracking glaciers and grants you sole command of the covert sabotage inside Aulë's house.",
                        "next": "enc_020",
                        "des": ("pGothmog_Order", 0.48, "Craft_Sorcery", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog's blazing whip cracks within a hand's breadth of your cheekbone, yet you do not blink — meeting white flame with icy sovereign dread. Even the Balrog captain yields a half-step before turning sullenly back to his pits as you march eastward.",
                        "next": "enc_022",
                        "des": ("FairForm_Terror", -0.48, "Domination_Mercy", 0.44, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pGothmog_Terror", -0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Your sharp metallurgical lesson wins Melkor's cold strategic favor while sealing Gothmog's undying spite across the smoking hall — ensuring that every future triumph you engineer for the North will have to withstand Balrog blades from behind as surely as Valarin spears from ahead.",
                        "next": "enc_022",
                        "des": ("p2Gothmog_Melkor_Sauron", 0.46, "Autonomy_Fealty", 0.40, 0.03),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", -0.08),
                            ("pGothmog_Order", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_020",
        "title": "The Double Ledger of Aulë's Workshop",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.90, "Guile_Candor", "Greater Than or Equal To", -0.90),
        "prose": (
            "Inside Aulë's sunlit workshop on the southern ridge of Almaren, warm air smells of "
            "beechwood charcoal, quenched bronze, and honest craft. Along smooth cedar benches rest "
            "the master tension-scrolls for both Pillars, crystalline plumb-bobs, alloy crucibles, and "
            "twin gilded ledgers recording every star-metal ingot poured since the Spring began. "
            "Through tall eastern arches, the blended silver-gold day of Illuin and Ormal washes calmly "
            "over your drafting-table. Tonight you sit alone beside the dying hearth maintaining two "
            "irreconcilable accounts: the open golden roll Aulë reads with fatherly pride, and the "
            "ciphered black slate documenting every fatigue-point, unguarded sluice, and load tolerance "
            "Melkor requires. Aulë pauses warmly at your shoulder before departing for Manwë's council, "
            "praising your tireless steadiness — and unthinkingly leaves the star-metal master-ring of "
            "the Lamp Regulators hanging upon its iron peg beside the cooling anvil."
        ),
        "options": [
            {
                "text": "Reconcile both tallies with clinical craft, concealing diverted star-metal behind routine repairs before entering the regulator vault.",
                "reactions": [
                    {
                        "text": "Column by column, your calligraphy turns treason into spotless accounting. Not one apprentice detects the missing ounces of tempered silver, and when the bells ring midnight you lift a fresh wax impression block and step quietly toward the bronze chamber beneath Helcar's base.",
                        "next": "enc_023",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.42, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pAule_Craft", 0.10),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "The sheer elegance of balancing two hostile empires upon one drafting-table fills you with cool exhilaration. Yet as you close Aulë's golden roll, a hairline smudge of northern soot stains the gilded margin — reminder enough that double loyalty eventually demands a single master.",
                        "next": "enc_023",
                        "des": ("Autonomy_Fealty", 0.48, "Craft_Sorcery", 0.38, 0.05, ("Guile_Candor", 0.35, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Before you can seal the slate, a chilled northern runner taps softly against the shuttered vent — bearing word that Melkor's vanguard is already dragging its iron battering-engine onto the glacier shelf and demands your final strike coordinates tonight.",
                        "next": "enc_024",
                        "des": ("Morgoth_Echo", 0.46, "pMelkor_Order", 0.40, 0.03),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Cast the ciphered slate into the coals and spend the night genuinely reinforcing Ormal's tension-stays with pure craft.",
                "reactions": [
                    {
                        "text": "Black wax hisses and curls to white ash inside the forge-bed. Working till dawn with unshadowed brilliance, you temper three flawless bracing-straps for the southern pillar — yet even as pride warms your palms, you cannot stop your eyes from measuring the gleaming master-keys hanging beside the anvil.",
                        "next": "enc_023",
                        "des": ("Domination_Mercy", -0.48, "pAule_Mercy", -0.42, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.14),
                            ("Craft_Sorcery", 0.14),
                            ("Morgoth_Echo", -0.12),
                            ("pAule_Craft", 0.12),
                        ],
                    },
                    {
                        "text": "By first bell your honest labor has mended real stress-cracks along the bronze conduits. Aulë's heralds praise your tireless devotion, yet from the far north arrives an unmistakable frost-shiver in your mind: Melkor's wrathful summons to explain your silence before his Balrog host.",
                        "next": "enc_024",
                        "des": ("pMelkor_Fealty", 0.44, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Destroying the cipher frees your conscience for an hour, only to leave you keenly aware of how fragile Aulë's unprotected master-keys remain. Determining to inspect the Lamp Regulators personally before any northern spy reaches them, you slip quietly toward Helcar's vaulted base.",
                        "next": "enc_023",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.38, 0.03),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Guile_Candor", -0.08),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch the complete structural tolerances northward by shadow-courier, signaling Melkor's vanguard to mobilize on the glacier.",
                "reactions": [
                    {
                        "text": "You fold the exact tensile tables of Helcar and Ringil inside a capsule of cold obsidian and loose a silent wing-shadow into the northern dark. Before sunrise, you slip away from Almaren's piers to join Melkor's iron siege-column gathering behind the frozen crags.",
                        "next": "enc_024",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.44, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("pMelkor_Order", 0.12),
                            ("pAule_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Even as your dark courier cleaves the cold northern sky toward Utumno's crags, you inscribe one final directive in crisp iron runes: Gothmog's Balrogs shall strike solely along your marked fracture-angles, sparing the richest star-metal veins beneath Helcar's broken plinth for your own future sovereignty.",
                        "next": "enc_024",
                        "des": ("Order_Chaos", 0.48, "Autonomy_Fealty", 0.42, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Sending the charts commits the North to war, yet you know Melkor's brute wedge alone could glance off Aulë's braced collars. Remaining behind one last hour in the cooling forge, you pocket fine wax and steel files to master the regulator locks yourself.",
                        "next": "enc_023",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.42, 0.03),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Press Aulë's unguarded master-ring softly into cold beeswax and return it to its iron peg without disturbing a mote of dust.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "Craft_Sorcery", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Your steady fingers lift the warm bronze ring, print every intricate tooth into chilled tallow-wax, and hang it back upon its iron peg in three unhurried heartbeats. By midnight you stand inside the regulator chamber with every secret of Varda's star-metal locks already in your palm.",
                        "next": "enc_023",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", 0.44, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Studying the crisp wax impression by dying ember-light reveals a stunning metallurgical principle: Aulë keyed both Pillars' great dampers to answer a single harmonic ring-signature — an early, intoxicating prototype of one crafted master-circle binding distant vessels of fire and power to a single sovereign will.",
                        "next": "enc_023",
                        "des": ("Ring_Anchor", 0.50, "Autonomy_Fealty", 0.42, 0.05, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Aulë's heavy returning footsteps echo unexpectedly along the outer cedar colonnade! Dropping the hardened wax mould cleanly inside your silver-hemmed boot, you greet your master with flawless luminous serenity before excusing yourself northward toward the dark iron wedge already massing beneath the frozen Ered Engrin.",
                        "next": "enc_024",
                        "des": ("p2Aule_Manwe_Sauron", -0.44, "FairForm_Terror", 0.42, 0.03),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("p2Aule_Manwe_Sauron", -0.06),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_021",
        "title": "Ossë's Storms and Misdirected Blame",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.90, "FairForm_Terror", "Greater Than or Equal To", -0.90),
        "prose": (
            "Along the dark basalt reefs of the western coast, Ossë laughs amid towering walls of "
            "spume, whipping Ulmo's grey sea into reckless squalls simply to hear the headlands roar. "
            "In the sheltered bay behind him, gentle Uinen spreads her dark hair over the swells to "
            "calm the waters, yet driven salt-mist rolls far inland, cloaking the northern horizon in "
            "grey haze. Beneath a wind-whipped white pavilion on the cliff, Manwë's heralds question "
            "the strange low tremors shivering through the Great Lake and the sudden chill creeping "
            "off the far hills. You stand among them holding Aulë's brass seismograph — poised either "
            "to lay every ominous sign squarely at Ossë's tempestuous door, or to probe the sea-spirit "
            "himself where Melkor's earliest whispers once left a crack. Beside the inland shore, "
            "Melian watches quietly."
        ),
        "options": [
            {
                "text": "Deliver an immaculate technical brief blaming Ossë's sea-quakes for every northern tremor, steering Valarin scrutiny westward.",
                "reactions": [
                    {
                        "text": "Your crisp measurements and serene, unhurried cadence convince every herald in the pavilion. Within the hour Manwë bids Uinen soothe her wild spouse along the outer reefs while Tulkas sleeps undisturbed — clearing the northern ridge completely for Melkor's iron vanguard.",
                        "next": "enc_024",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.42, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pManwe_Echo", -0.10),
                            ("p2Aule_Manwe_Sauron", -0.10),
                            ("pMelkor_Order", 0.12),
                        ],
                    },
                    {
                        "text": "Even as Manwë's heralds nod gratefully at your reassuring geometry, Melian catches your eye across the wet reed-margin without a flicker of belief. Stepping calmly down from the cliff toward the Great Lake, you prepare to meet her unspoken challenge before the Lamps break.",
                        "next": "enc_025",
                        "des": ("pMelian_Order", 0.45, "Order_Chaos", 0.40, 0.05, ("Guile_Candor", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelian_Order", 0.12),
                            ("pMelian_Fair", -0.08),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Turning the Valar's own lofty trust in calm reason smoothly against them fills your breast with a cold, surgical satisfaction. Riding northward unseen under cover of Ossë's driving coastal squall, you carry exact proof of Almaren's blindness straight to Melkor's waiting Balrog captains behind the glacier.",
                        "next": "enc_024",
                        "des": ("Morgoth_Echo", 0.46, "Domination_Mercy", 0.40, 0.03),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Walk out onto the spray-lashed reef to parley directly with Ossë, testing whether Melkor's old rebellion still burns in him.",
                "reactions": [
                    {
                        "text": "Amid booming green rollers, Ossë grins with shark-bright teeth and concedes he remembers Melkor's wild promise of the outer seas — though Uinen's calm hand holds him back from open war. Even his refusal serves you well: his roaring surf drowns the rumble of Melkor's advancing wedge.",
                        "next": "enc_024",
                        "des": ("Autonomy_Fealty", 0.48, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Ossë's chaotic joy in smashing cliffs merely for noise disgusts your architectural spirit. Seeing how unreliable wild tempest-spirits are as allies, you stride northward to Melkor's iron column resolved that cold steel and discipline — never reckless frenzy — will shape the strike.",
                        "next": "enc_024",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.08),
                            ("pGothmog_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Before your dark whispers can pry loose Ossë's loyalty, Uinen rises from the silver foam with serene authority and stills the bay in a single breath. Recognizing quiet power that bends storms without iron chains, you retreat inland toward the quiet reeds where Melian waits.",
                        "next": "enc_025",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.40, 0.03),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Fair", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Withhold your false brief and walk down to the quiet reed-shore beside the Great Lake to measure what Melian already knows.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.00, "pMelian_Fair", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.35, "Order_Chaos", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Leaving Manwë's heralds arguing over salt-charts, you descend through mist-hung willows toward the calm water where Melian stands reflected between gold and silver light. Some lingering pride — or unconfessed kinship — compels you to face the one Maia who refuses to be deceived.",
                        "next": "enc_025",
                        "des": ("pMelian_Fair", 0.50, "FairForm_Terror", 0.42, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "You walk down toward Melian not in penitence but in cool, measured reconnaissance: if she intends to rouse Manwë or Eönwë before the northern Pillars fall, you must gauge how far her unblinking foresight reaches and weave your final countermeasures cleanly around her silent lakeside watch.",
                        "next": "enc_025",
                        "des": ("Guile_Candor", 0.48, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Halfway down the willow path, a piercing horn-call from the far northern pass cuts through the mist — Melkor's vanguard has already moved ahead of schedule. Swallowing your hesitation, you turn sharply north into the freezing wind to keep the Balrogs from botching the assault.",
                        "next": "enc_024",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.40, 0.02),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("pMelian_Fair", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_022",
        "title": "Blight on the Eastern Groves",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.90, "Morgoth_Echo", "Greater Than or Equal To", -0.90),
        "prose": (
            "Across the eastern shore of the Great Lake, Yavanna's fairest young woods are sickening "
            "under full silver-gold day. Pale birches weep black resin from frost-split bark; clear "
            "brooks taste sour with subterranean gall; and lean shadow-wolves with eyes like chipped "
            "flint prowl beneath ferns where gentle harts once grazed. Melkor's venomous seep from "
            "Utumno's unfinished flues has leaked southward too soon — risking Oromë's swift wrath "
            "before Almaren's Pillars can be struck. Wearing Aulë's silver-green survey mantle, you "
            "walk alone into the hushed, dying clearing. Only one slender silver beech at the center "
            "of the glade stands wholly untouched by rot, its smooth trunk thrumming with a faint, "
            "unmarred melody that stirs an old memory from the Timeless Halls."
        ),
        "options": [
            {
                "text": "Seal the northern gullies with cold sorcerous wards so Utumno's rot hides beneath the soil until the Lamps fall.",
                "reactions": [
                    {
                        "text": "Driving iron boundary-pins into the sour silt, you chant a dry containment weave that draws the black fumes back underground. Oromë's distant scouts will smell only fresh pine when they pass — leaving you free to slip back toward Helcar's regulator chamber unseen.",
                        "next": "enc_023",
                        "des": ("Order_Chaos", 0.48, "Guile_Candor", 0.44, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("pMelkor_Order", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "As your cold iron wards clamp shut over the poisoned eastern brooks, the prowling shadow-wolves lower their flint-eyed snouts to the blackened moss in sudden mute obedience — marking the earliest hour in Arda when dark beasts recognize your austere discipline as sharper than Melkor's whip.",
                        "next": "enc_023",
                        "des": ("Domination_Mercy", 0.48, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pUngoliant_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "The moment your iron pins sink into the clay, a silver nightingale lifts from the untouched beech and wings straight back toward the western reeds. Knowing Melian's watcher has seen your handiwork, you stride toward the lake-shore to confront her silent gaze.",
                        "next": "enc_025",
                        "des": ("pMelian_Order", 0.44, "FairForm_Terror", 0.36, 0.03),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pMelian_Order", 0.10),
                            ("pMelian_Fair", -0.08),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Harvest phials of blackening sap and wolf-sinew, studying how northern malice reshapes living flesh for future craft.",
                "reactions": [
                    {
                        "text": "With clinical detachment you seal drops of bitter ichor inside crystal ampoules, noting how Melkor's dissonance twists growth without killing root-strength. Centuries later in Tol-in-Gaurhoth, your werewolf-craft will remember what these blighted groves taught you before returning to Helcar's bronze locks.",
                        "next": "enc_023",
                        "des": ("Craft_Sorcery", -0.48, "Morgoth_Echo", 0.44, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pUngoliant_Anchor", 0.12),
                        ],
                    },
                    {
                        "text": "Dissecting the blight reveals a flaw in Melkor's blind cruelty: his rot devours the soil that feeds it, leaving sterile ash behind. Storing the samples privately, you resolve that your own dark mastery will harvest living wills cleanly rather than burning them hollow.",
                        "next": "enc_023",
                        "des": ("Order_Chaos", 0.46, "Autonomy_Fealty", 0.44, 0.05, ("Morgoth_Echo", 0.15, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Rising from the blackened fern-bed with dark sap drying upon your cuffs, you catch sight of pale silver footprints winding cleanly out of the glade toward the Great Lake — leading you directly toward Melian's quiet vigil beside the water.",
                        "next": "enc_025",
                        "des": ("Guile_Candor", 0.44, "pMelian_Fair", -0.35, 0.03),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pMelian_Fair", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Trace the uncorrupted spring feeding the silver beech, following Melian's quiet footprints back toward the Great Lake.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.00, "Domination_Mercy", "Less Than or Equal To", 0.30),
                "perf": make_gate_and("Morgoth_Echo", "Less Than or Equal To", 0.35, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Kneeling beside the clear rill, you marvel at how a single woven boundary-song holds back leagues of northern venom without a grain of iron. Following the faint shimmer of Melian's passage along the shoreline, you step quietly toward the willow-point where she waits.",
                        "next": "enc_025",
                        "des": ("pMelian_Fair", 0.48, "Domination_Mercy", -0.42, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.14),
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pMelian_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Every step along her unseen ward teaches your keen smith's eye how melody and boundary-craft interlock. Reaching the reed-fringed bay, you feel both genuine reverence for her art and a cold urge to understand how such a girdle might one day be broken — or copied.",
                        "next": "enc_025",
                        "des": ("Craft_Sorcery", 0.46, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelian_Order", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Before you leave the grove, you lift a single clean pebble from the spring and drop it into your instrument-case — turning back briefly toward Helcar's base determined to keep your own hands on the Lamp Regulators before chaos consumes the shore.",
                        "next": "enc_023",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.38, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pAule_Mercy", -0.06),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Lay your ungloved palm against the last silver beech untouched by blight and sound the clear cadence of unmarred proportion.",
                "secret": True,
                "vis": make_metric_gate("Order_Chaos", 0.25, "Domination_Mercy", -0.15, 0.70, "pMelian_Fair", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "Craft_Sorcery", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "A luminous chord answers out of the living wood, parting the poisoned mist like a veil of white silk. Time seems to pause between silver beeches; across a starlit threshold of woven song, Melian turns unveiled to greet Mairon by the unforgotten name no shadow in the North dares speak.",
                        "next": "page_secret_02",
                        "des": ("pMelian_Fair", 0.50, "FairForm_Terror", 0.44, 0.12, ("Domination_Mercy", -0.15, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.14),
                            ("pMelian_Order", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Your Aulëan sense of proportion locks seamlessly into the silver beech's boundary-weave, opening an unseen sanctuary where craft and living grace speak without chains. Drawn onward by nightingales' mist, you step across the hidden threshold into a secret parley with Melian beyond the reach of Melkor's spies.",
                        "next": "page_secret_02",
                        "des": ("Order_Chaos", 0.48, "Craft_Sorcery", 0.44, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pMelian_Order", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "For a suspended instant the silver bark sings beneath your hand, yet the cold iron calculations in your breast strike a faint sharp dissonance. The veiled glade closes softly back into damp birch-bark, leaving you walking alone down to the Great Lake where Melian awaits in mortal daylight.",
                        "next": "enc_025",
                        "des": ("Autonomy_Fealty", 0.48, "Morgoth_Echo", 0.40, -0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pMelian_Fair", 0.06),
                            ("Morgoth_Echo", 0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_023",
        "title": "Copying the Master-Keys of the Lamp Regulators",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.90, "Order_Chaos", "Greater Than or Equal To", -0.90),
        "prose": (
            "Deep inside the echoing bronze vault beneath Helcar's root-arch stand the great star-metal "
            "regulator rings that balance Varda's pouring fire against the crushing frost-pressures of "
            "the northern sky — mirrored in sympathetic brass dials linked southward to Ormal. By "
            "midnight, with Aulë summoned to Almaren's garden council and his junior smiths asleep, "
            "you stand alone beneath singing counterweights with chilled wax impressions, blank silver "
            "keys, and jeweler's gravers laid cleanly across black velvet. One quarter-turn of these "
            "damping collars keeps the Spring of Arda blazing in quiet equilibrium; one reversed "
            "setting turns both Pillars into primed glass bells awaiting Melkor's hammer. Above the "
            "vault ceiling, the first cold shudder of northern siege-engines travels down the bedrock. "
            "Every cut of your file now chooses how cleanly the world will break."
        ),
        "options": [
            {
                "text": "Cut exact silver duplicates and ease the northern damping collars half a turn so Helcar strains at its fracture limit.",
                "reactions": [
                    {
                        "text": "Your file bites through virgin silver with whisper-quiet precision. Sliding the fresh key home, you back off Helcar's master tension-collar until the crystal core begins humming an octave too high — guaranteeing that Melkor's first strike will shear the northern Lamp cleanly from its mount.",
                        "next": "enc_026",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", 0.42, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Even while methodically sabotaging Aulë's grandest monument, you angle the pressure-release collars so molten starfire spills outward across the empty western glacier instead of swallowing the deep iron veins beneath Helcar's plinth — an architect's cold, ruthless economy practiced cleanly amid coming apocalypse.",
                        "next": "enc_026",
                        "des": ("Order_Chaos", 0.48, "Autonomy_Fealty", 0.42, 0.05, ("Craft_Sorcery", 0.30, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "The loosened bronze collar vents an unscheduled plume of blinding silver-blue steam straight across the outer glacier — startling Tulkas awake from his bridal slumber on Almaren's distant sward minutes too early and sending his thunderous golden war-cry echoing northward across the boiling flats.",
                        "next": "enc_027",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.03),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pGothmog_Order", 0.08),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Forge the duplicate master-keys in secret yet leave the collars untouched, reserving the trigger strictly for your own hand.",
                "reactions": [
                    {
                        "text": "Two gleaming star-metal keys vanish inside your hidden belt-pouch while Helcar's gauges remain spotless to the hair's breadth. Neither Aulë nor Melkor guesses that you alone now hold the levers of Arda's sky — until the northern glacier splits beneath Melkor's impatient assault.",
                        "next": "enc_026",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.42, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Leaving Aulë's regulators intact buys Helcar's colossal ice-pillar precious extra heartbeats when Melkor's black iron wedge first hits — just long enough for Tulkas to vault the roaring northern meltwater and crash headlong into Gothmog's vanguard amid blinding clouds of scalding silver mist.",
                        "next": "enc_027",
                        "des": ("pAule_Craft", 0.45, "Domination_Mercy", -0.38, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pAule_Craft", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "As you close the bronze door behind you, the cool weight of stolen authority settles across your ribs like forged mail. When the sky tears open an hour later, you step onto the smoking ledge indebted to no Vala and owned by no Dark Lord.",
                        "next": "enc_026",
                        "des": ("FairForm_Terror", 0.42, "Ring_Anchor", 0.40, 0.03),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Score a hairline acoustic vent across the lower collar to blind Tulkas's counter-charge with scalding flare when the pillar falls.",
                "reactions": [
                    {
                        "text": "Your cold graver carves an outward-angled seam aimed straight down the southern approach from Almaren. When the northern Lamp cracks, a blinding wall of pressurized steam erupts directly across Tulkas's stride — stalling the Champion's thunderous wrath long enough to shape the battlefield.",
                        "next": "enc_027",
                        "des": ("Order_Chaos", 0.48, "Domination_Mercy", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Gothmog's scorched forward scouts watch the blinding white vent-flare split the boiling plain right in front of Tulkas's boots and roar with fierce, reluctant respect: Aulë's smooth-spoken renegade has turned Varda's own captive starlight into a surgical barricade against the fiercest warrior in Arda.",
                        "next": "enc_027",
                        "des": ("pGothmog_Order", 0.46, "Morgoth_Echo", 0.42, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pGothmog_Order", 0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "The freshly etched acoustic vent weakens Helcar's upper collar far faster than your calculations allowed; before Tulkas even clears the northern moraine, a catastrophic harmonic pulse races up two miles of strained crystal and shatters Illuin's high silver basin in one blinding, world-splitting roar.",
                        "next": "enc_026",
                        "des": ("Craft_Sorcery", -0.40, "Morgoth_Echo", 0.45, 0.03),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", -0.10),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Draw a living thread of Varda's liquid fire from the regulator conduit into a hidden gold ring-blank before locking the vault.",
                "vis": make_metric_gate("Ring_Anchor", 0.15, "Craft_Sorcery", 0.25, 0.80, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Tapped through a hair-thin quartz siphon, a drop of eternal starfire coils inside your uninscribed gold band and cools to silent, throbbing warmth. Ages before Orodruin burns, you step out beneath the cracking Pillars carrying stolen light bound obediently into metal.",
                        "next": "enc_026",
                        "des": ("Ring_Anchor", 0.52, "Craft_Sorcery", 0.45, 0.08, ("Autonomy_Fealty", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "The miniature siphon steals just enough pressure from Helcar's upper feed that Illuin flickers crimson twice before the great strike falls — alerting Tulkas across the water while leaving your stolen treasure blazing darkly inside its lead case.",
                        "next": "enc_027",
                        "des": ("Guile_Candor", 0.46, "Ring_Anchor", 0.44, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("pUngoliant_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "The captured drop of living starfire sears a faint pale ring-scar across your left thumb before settling obediently inside the cool gold band — an early, intimate lesson that spirit poured into crafted metal never leaves the maker wholly unmarred as the Two Lamps shatter above.",
                        "next": "enc_026",
                        "des": ("Morgoth_Echo", 0.44, "Domination_Mercy", 0.40, 0.03),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_024",
        "title": "Melkor's Iron Wedge and the Balrog Vanguard",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.90, "Domination_Mercy", "Greater Than or Equal To", -0.90),
        "prose": (
            "Behind the razor ridge of the Ered Engrin, shielded from Illuin's sight by curling banks "
            "of freezing cloud, Melkor's war-host stands arrayed in terrible stillness. Hundreds of "
            "iron-shod Maiar and Gothmog's flame-cloaked Balrogs flank a colossal battering-wedge of "
            "black meteoric steel, dragged forward on oiled glacial rollers to split Helcar's root "
            "while twin shock-columns creep toward southern Ringil. Upon a fang of black ice stands "
            "Melkor himself, taller than a thunderhead, his pale eyes burning with cold triumph as he "
            "awaits your final word on Almaren's watch. Beside him, Gothmog coils a white-hot lash, "
            "spoiling to hurl the Balrogs straight at Tulkas's throat across the plain. With one map "
            "and one voice, you decide how the North strikes — and how the Valar break."
        ),
        "options": [
            {
                "text": "Direct the Iron Wedge straight into Helcar's north face so molten ice and steam pin Tulkas's counter-charge on the plain.",
                "reactions": [
                    {
                        "text": "Melkor nods once as your angled vectors turn raw geological ruin into an engineered ambush. When the black wedge rams Helcar's base, boiling meltwater cascades across the northern steppes — trapping Tulkas's roaring vanguard inside scalding fog while your fallback lines hold intact.",
                        "next": "enc_027",
                        "des": ("Order_Chaos", 0.50, "Morgoth_Echo", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Order", 0.14),
                            ("pGothmog_Order", 0.12),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog roars in fury as your battle-plan relegates his Balrogs to flanking screens rather than glorious slaughter, yet when Tulkas erupts through the steam like a thunderbolt, even the Lord of Balrogs relies on your terraced fallback routes to escape annihilation.",
                        "next": "enc_027",
                        "des": ("pGothmog_Order", 0.48, "Autonomy_Fealty", 0.42, 0.05, ("Domination_Mercy", 0.25, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "The synchronized crash shakes Middle-earth to its roots so violently that the Great Lake cracks wide and spills across the plains, leaving Manwë's shocked host no choice but to gather the remnants of Almaren and turn their faces westward toward Aman.",
                        "next": "enc_028",
                        "des": ("Domination_Mercy", 0.46, "FairForm_Terror", -0.40, 0.03),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Counsel simultaneous shockwaves against both Pillars to rupture Almaren's basin and drive the Valar permanently across the sea.",
                "reactions": [
                    {
                        "text": "Melkor's terrible laughter splits the frost as twin horns sound across the pole and the deep south. Illuin and Ormal topple in unison; Almaren drowns beneath flaming tides; and rather than shatter Arda further, the horrified Valar withdraw westward to raise the Pelóri.",
                        "next": "enc_028",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.44, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("pMelkor_Order", 0.12),
                            ("pManwe_Echo", 0.12),
                        ],
                    },
                    {
                        "text": "Watching the fourteen Powers retreat over the Sundering Sea validates your coldest political theorem: beings sworn never to break the waking earth will always surrender the continent to the one mind willing to risk ruin for total dominion.",
                        "next": "enc_028",
                        "des": ("Order_Chaos", 0.46, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Aule_Manwe_Sauron", 0.12),
                            ("pEonwe_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Before the western exodus begins, Tulkas breaks free of the drowned isle in incandescent rage and hurls himself straight up the northern ash-flats — forcing you to hold the flank with smoking iron while Melkor seals Utumno's gates.",
                        "next": "enc_027",
                        "des": ("FairForm_Terror", -0.45, "pGothmog_Terror", -0.40, 0.03),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("pGothmog_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Seize direct command of the iron siege-crews yourself, eclipsing Gothmog's rage with icy discipline and pre-dug retreat shafts.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.10, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.10, "pMelkor_Order", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "Stepping past Gothmog's blazing shoulder without yielding an inch, you direct every winch-team and tunnel-brace with crisp hand-signals. When Tulkas's furious charge breaks through the steam, your disciplined engineers slip cleanly into sealed rock-shafts without losing a single banner.",
                        "next": "enc_027",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.14),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Your surgical siege-plan strips the shocked Valar of every viable foothold across northern Middle-earth. Watching Manwë's golden standards withdraw westward over the storm-tossed sea toward Aman, Melkor already sees which cool captain possesses the sober brilliance to raise and hold his coming western guard-fortress.",
                        "next": "enc_028",
                        "des": ("Craft_Sorcery", 0.44, "pMelkor_Order", 0.44, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Commanding iron-limbed thralls and flame-sheathed spirits beneath cold starlight hardens your luminous demeanor into unmistakable dark sovereignty. By the dark hour the retreating Valar heave up the Pelóri across the Sundering Sea, every shadow-column on the northern marches turns toward your black standard before Gothmog's.",
                        "next": "enc_028",
                        "des": ("Domination_Mercy", 0.48, "FairForm_Terror", -0.42, 0.03),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_025",
        "title": "Melian's Silent Warning Beside the Great Lake",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.90, "Order_Chaos", "Greater Than or Equal To", -0.90),
        "prose": (
            "Where silver willows trail their leaves along the quiet western shore of the Great Lake, "
            "the calm water mirrors Illuin's white-blue spire and Ormal's warm amber glow in twin "
            "trembling bars. Far across the bay, Almaren's wedding lamps still shimmer through mild "
            "mist. Waiting alone upon a flat slate ledge stands Melian, uncloaked in star-grey silk, "
            "her eyes reading past every fair illusion you have perfected since the Timeless Halls. "
            "She raises no cry to Eönwë nor summons Oromë's hounds. 'The water is already shivering, "
            "Mairon,' she says softly, naming the deep fault-tremors vibrating up through the reeds. "
            "'You think Melkor's frost will obey your compass once the Lamps fall. Look northward "
            "without pride: he does not hunger to order this garden. He means to break the cup so "
            "nothing unmarred may endure.'"
        ),
        "options": [
            {
                "text": "Answer her in cool, luminous poise, insisting that Almaren's gentle slumber cannot survive and only decisive order endures.",
                "reactions": [
                    {
                        "text": "You speak without malice, defending architectural discipline as the sole remedy for Valarin drift. Melian listens in quiet grief — seeing how honestly you believe your own chain-making — before a blinding silver flash splits the northern sky and Illuin's mighty pillar begins to lean.",
                        "next": "enc_026",
                        "des": ("Order_Chaos", 0.50, "FairForm_Terror", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Order", 0.12),
                            ("pMelian_Fair", -0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Her sorrowful stillness strips away easy triumph for a breathless moment as the first thunder-wave rolls off Helcar. Turning westward across the rising swells, you watch the distant banners of Manwë already pulling back from the burning shore toward the Sundering Sea.",
                        "next": "enc_028",
                        "des": ("pMelian_Fair", 0.46, "Domination_Mercy", -0.40, 0.05, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", -0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "You dismiss her warning with icy courtesy: sentiment never built an enduring wall. Before her answering sigh dies among the reeds, the northern horizon explodes in molten starlight and you stride straight toward the collapsing Pillars to claim the wreckage.",
                        "next": "enc_026",
                        "des": ("Domination_Mercy", 0.46, "Morgoth_Echo", 0.42, 0.03),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pMelian_Fair", -0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Mask your shock behind serene courtesy and vanish into the reed-mist before her foresight can weigh down your resolve.",
                "reactions": [
                    {
                        "text": "Offering a faultless bow and three hollow syllables about checking Helcar's tide-gauges, you dissolve into pale lake-fog. Yet Melian's quiet words chase you all the way to the smoking northern causeway as Illuin's crystal foundations shear apart in roaring flame.",
                        "next": "enc_026",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelian_Fair", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you slip away, you notice she does not chase you — she merely turns her clear gaze southward toward the deep forests she means to shelter in Ages yet unborn. Seconds later the sky cracks white and the Pillars fall.",
                        "next": "enc_026",
                        "des": ("pMelian_Order", 0.44, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Fleeing her unblinking lucidity carries you to the western cliffs just as the Great Lake boils over Almaren's piers — giving you a front-row view of Manwë, Aulë, and Yavanna gathering their broken host to sail west beyond the sea.",
                        "next": "enc_028",
                        "des": ("Morgoth_Echo", 0.45, "Guile_Candor", 0.42, 0.03),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("pAule_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Drop your courtly armor for one stark heartbeat and whisper a warning for her to shelter what unmarred light she can.",
                "vis": make_gate_and("pMelian_Fair", "Greater Than or Equal To", 0.10, "Domination_Mercy", "Less Than or Equal To", 0.25),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "Morgoth_Echo", "Less Than or Equal To", 0.30),
                "reactions": [
                    {
                        "text": "'Gather the silver seeds before the lake-rim breaks,' you murmur so low scarcely the reeds hear. Melian inclines her head in solemn remembrance of Mairon's unextinguished grace — before stepping backward into star-mist as the Valar turn westward toward Aman and the Pelóri.",
                        "next": "enc_028",
                        "des": ("Domination_Mercy", -0.50, "pMelian_Fair", 0.48, 0.08, ("Morgoth_Echo", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.14),
                            ("pMelian_Fair", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pAule_Mercy", -0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Even that razor-thin mercy costs you nothing tactically while planting an unbroken thread of regard between two Maiar who both refuse to abandon Middle-earth. Moments later Helcar's sky splits white, pulling you north into the storm of falling starfire.",
                        "next": "enc_026",
                        "des": ("FairForm_Terror", 0.46, "Autonomy_Fealty", 0.42, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelian_Fair", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Watching Melian slip eastward into the darkening woods instead of fleeing west with Manwë leaves a haunting awe inside your chest as the Valar's ships clear the coast — knowing one sovereign light remains in Middle-earth besides your own.",
                        "next": "enc_028",
                        "des": ("pMelian_Order", 0.46, "Craft_Sorcery", 0.40, 0.03),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelian_Order", 0.12),
                            ("pMelian_Fair", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_026",
        "title": "The Breaking of Illuin and Ormal",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "The heavens tear open in incandescent ruin. At Melkor's shattering blow, Helcar splits "
            "from crown to plinth and southern Ringil reels across a boiling sky; Varda's captive "
            "starfire pours out of both broken cups in blinding torrents that turn ancient ice to "
            "inland seas and ignite Yavanna's primeval woods from shore to shore. Almaren cracks "
            "straight down its marble quay and founders beneath foaming waves. Caught upon the "
            "buckling northern causeway between blazing forests and rolling sulfur-clouds, you feel "
            "the Spring of Arda expire in a single deafening hour. Through the ash-storm, Aulë's "
            "surviving apprentices stagger southward clutching broken calipers while Melkor's dark "
            "banners lift out of the northern glacier. Every fair disguise you wore on Almaren turns "
            "to cinders in this furnace; now you choose what you carry into the long dark."
        ),
        "options": [
            {
                "text": "Salvage Aulë's fallen star-metal conduits and survey-rods from the smoking plinth before marching west to fortify the coast.",
                "reactions": [
                    {
                        "text": "While lesser spirits howl in terror or glee, your calm hands lift glowing lengths of unmelted star-alloy out of the cracked plinth. Bearing Aulë's finest metallurgy northward to the western Iron Mountains, you lay the practical cornerstone of your coming fortress of Angband.",
                        "next": "enc_029",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Wrapping the blazing conduits inside sheets of cold basalt, you claim the dead Lamps' rarest alloys as private capital — ensuring that Angband's deepest vaults will shine with stolen craft far sharper than anything forged inside Utumno's crude pits.",
                        "next": "enc_029",
                        "des": ("Ring_Anchor", 0.48, "Autonomy_Fealty", 0.44, 0.05, ("Craft_Sorcery", 0.35, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor's swift black-armored outriders intercept your smoking salvage column along the fractured northern ridge and escort you straight beneath Thangorodrim's earliest volcanic roots — where the Dark Lord gazes upon Aulë's stolen star-metal in icy approval and names you his western warden.",
                        "next": "enc_030",
                        "des": ("pMelkor_Order", 0.46, "Morgoth_Echo", 0.40, 0.03),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Order", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Cast off your bright silver cloak in the ash-gale and step openly beside Melkor's chariot beneath the falling sky.",
                "reactions": [
                    {
                        "text": "Silver silk catches flame and blows away across the boiling lake as you reveal your dark, towering majesty in the glare of fallen Illuin. Melkor hails you before all his host not as Aulë's gentle pupil Mairon, but as Sauron — dread lieutenant of the rising North.",
                        "next": "enc_030",
                        "des": ("Morgoth_Echo", 0.52, "FairForm_Terror", -0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("pMelkor_Fealty", -0.14),
                            ("pAule_Mercy", 0.14),
                            ("p2Aule_Manwe_Sauron", 0.14),
                            ("Domination_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "The brazen clarity of open allegiance burns away centuries of half-truths. Gothmog lowers his smoking whip a hair as you step into the chariot's black shadow, claiming unchallenged command over Utumno's outer host as the dark closes over Middle-earth.",
                        "next": "enc_030",
                        "des": ("Domination_Mercy", 0.48, "Guile_Candor", -0.42, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", -0.12),
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Morgoth_Echo", 0.12),
                        ],
                    },
                    {
                        "text": "Even as you declare for the North in blazing candor, Melkor immediately dispatches you westward ahead of his host — ordering you to raise the forward bastion of Angband before the wounded Valar can rally across the sea.",
                        "next": "enc_029",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.42, 0.03),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pMelkor_Fealty", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Throw a disciplined basalt breakwater across the northern pass to protect the rich iron-seams from blind volcanic ruin.",
                "reactions": [
                    {
                        "text": "Your swift stone-wards channel rivers of molten glass neatly away from the western iron veins, turning Melkor's blind cataclysm into clean foundation-rock. Surveying the newly cooled ridge facing the western sea, you mark the exact site where Angband's black towers shall rise.",
                        "next": "enc_029",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Melkor sneers briefly at your stubborn refusal to let a single rich iron-seam melt in joyless waste, yet even his bitter pride cannot deny your cold logistical mastery when you lay an intact western war-highway before his obsidian dais beneath Thangorodrim's smoking roots.",
                        "next": "enc_030",
                        "des": ("pMelkor_Order", 0.46, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pMelkor_Fealty", 0.08),
                            ("Craft_Sorcery", 0.10),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "While your improvised basalt breakwater holds back the blazing star-flood, scattered flame-spirits and shaken dark Maiar instinctively rally behind your clear, unhurried commands — coalescing on the smoking ash-plain into the disciplined engineering corps that will soon hew Angband out of living western stone.",
                        "next": "enc_029",
                        "des": ("Domination_Mercy", 0.45, "pGothmog_Order", 0.40, 0.03),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Brace a buckling stone viaduct for one perilous breath so Aulë's trapped apprentices escape southward before you vanish into smoke.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.25, "pAule_Mercy", "Less Than or Equal To", 0.20),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.00, "Craft_Sorcery", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Setting both shoulders beneath the falling keystone, you hold the roaring arch steady until the last weeping smith clears the causeway — letting them believe Mairon died defending Helcar. Slipping away unseen into the western ash-fog, you march toward Angband carrying one quiet secret of mercy.",
                        "next": "enc_029",
                        "des": ("Domination_Mercy", -0.50, "pAule_Mercy", -0.45, 0.08, ("FairForm_Terror", 0.30, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.14),
                            ("pAule_Mercy", -0.14),
                            ("p2Aule_Manwe_Sauron", -0.12),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Even as the viaduct crashes behind the escaping smiths, you know Aulë's house will grieve your name in Valinor for ages without guessing whose hand loosened the collar above. Wearing that bitter paradox cleanly, you stride beneath Thangorodrim's rising smoke.",
                        "next": "enc_030",
                        "des": ("Guile_Candor", 0.46, "FairForm_Terror", 0.42, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Mercy", -0.10),
                            ("pEonwe_Mercy", -0.08),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "A scalding splinter of broken star-metal shears cleanly across your silver-clad shoulder as the granite arch collapses behind the fleeing smiths, stinging like Aulë's silent rebuke — yet stiffening your austere resolve to raise Angband as an ordered bastion rather than a crude slaughter-pit.",
                        "next": "enc_029",
                        "des": ("Order_Chaos", 0.46, "Craft_Sorcery", 0.42, 0.03),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_027",
        "title": "Tulkas's Charge Through Boiling Steam",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.90, "Autonomy_Fealty", "Greater Than or Equal To", -0.90),
        "prose": (
            "Out of the scalding white fog where Helcar's melted glacier pours into the shattered "
            "Great Lake, Tulkas Astaldo charges northward like an avalanche of golden bronze. Roused "
            "too late from his wedding-sleep to save the Lamps, the Champion of the Valar leaps "
            "smoking chasms with bare fists glowing white-hot, hurling lesser shadow-spirits aside "
            "like brittle reeds as he hunts Melkor's trail toward the Iron Mountains. Ahead of you, "
            "Melkor refuses open combat and plunges back into Utumno's deep throats, heaving ridges "
            "shut behind him, while Gothmog's Balrogs recoil from Tulkas's furious roar. Caught on "
            "the western flank amid erupting sulfur geysers and falling glass, you must arrest the "
            "Vala's pursuit without letting one golden blow unmake your spirit — turning a desperate "
            "rearguard into the blueprint of a western fortress."
        ),
        "options": [
            {
                "text": "Drop the basalt viaducts across Tulkas's line of advance with surgical precision, retreating west to fortify the coastal cliff.",
                "reactions": [
                    {
                        "text": "Three measured strikes along the fault-seams bring half a mountain crashing down between Tulkas and Utumno's gate. While the Champion digs furiously through cooling obsidian, you lead your unbroken columns westward to hew the forward shield-fortress of Angband into the coastal peaks.",
                        "next": "enc_029",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.44, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Your clinical demolition buys Melkor the exact breathing-room he requires to slam Utumno's outer mountain-gates shut behind his retreating vanguard — proving to every trembling dark spirit on the ash-ridge that calm architectural timing halts what ten blazing Balrog whips could never hold.",
                        "next": "enc_029",
                        "des": ("Autonomy_Fealty", 0.46, "pMelkor_Order", 0.42, 0.05, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "When Tulkas finally breaks off his furious pursuit at Manwë's distant recall-horn to shelter the stricken Valar fleeing Almaren, Melkor summons you straight down beneath Thangorodrim's smoking roots — investing his calmest strategist with sole iron command over the western approaches of the North.",
                        "next": "enc_030",
                        "des": ("pMelkor_Fealty", -0.42, "Morgoth_Echo", 0.42, 0.03),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Fealty", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave a choking labyrinth of sorcerous ash and phantom war-horns across the boiling plain to blind Tulkas's pursuit.",
                "reactions": [
                    {
                        "text": "Turning away from solid stonecraft to sheer phantom-weaving, you fill ten leagues of steam with roaring illusions of Melkor's laughter. Tulkas smashes empty shadow after shadow until Manwë's distant trumpet recalls him west — leaving the Balrogs whispering in chilled awe of your dark sorcery.",
                        "next": "enc_030",
                        "des": ("Craft_Sorcery", -0.50, "Guile_Candor", 0.44, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Weaving such thick phantom-smoke dims your once-radiant aura by another irreversible shade of ash, yet succeeds beyond expectation: while Tulkas batters boiling shadows across the shattered plain, you glide unseen along the northwestern ridge to stake out Angband's tiered iron foundations beneath the stars.",
                        "next": "enc_029",
                        "des": ("Guile_Candor", 0.46, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Listening from an upper crag as the fiercest Vala in Arda thrashes blindly inside a labyrinth forged purely of smoke and deceit grants you a cold, intoxicating epiphany: brute physical strength remains forever subordinate to the subtle mind that governs what eyes believe.",
                        "next": "enc_030",
                        "des": ("Domination_Mercy", 0.48, "Morgoth_Echo", 0.42, 0.03),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pEonwe_Echo", 0.10),
                            ("p2Manwe_Eonwe_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Step openly onto a smoking crag in towering iron dread to draw Tulkas's eye off Utumno's tunnel-mouth, then dive down a magma-vent.",
                "vis": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.25, "Domination_Mercy", "Greater Than or Equal To", -0.05),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Morgoth_Echo", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Sheathed in black smoke and blinding heat, you lock eyes with Tulkas across the boiling chasm for three furious heartbeats before dropping cleanly down a pre-cut vent. His golden fist shatters empty stone above you — and your fearless nerve wins undisputed command of Angband's rising walls.",
                        "next": "enc_029",
                        "des": ("FairForm_Terror", -0.50, "Autonomy_Fealty", 0.46, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("pGothmog_Terror", -0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.14),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "For one scorching instant before the magma-vent swallows your silhouette, Tulkas recognizes the altered flame of Aulë's missing chief apprentice — carrying stark, bitter tidings back across the Sundering Sea to Manwë and Aulë that Mairon now stands openly beneath Melkor's iron crown.",
                        "next": "enc_030",
                        "des": ("p2Aule_Manwe_Sauron", 0.46, "Morgoth_Echo", 0.44, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Guile_Candor", -0.10),
                            ("pManwe_Echo", 0.14),
                            ("p2Aule_Manwe_Sauron", 0.14),
                            ("pAule_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Even the grazing shockwave of Tulkas's missed golden blow rattles every bone inside your assumed shadow-form, searing home a permanent strategic lesson never to stake sovereignty on single combat against the Powers — wisdom you immediately hammer into Angband's triple-tiered coastal granite vaults.",
                        "next": "enc_029",
                        "des": ("Order_Chaos", 0.46, "Domination_Mercy", 0.40, 0.03),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_028",
        "title": "The Valar Retreat Westward to Raise the Pelóri",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.90, "FairForm_Terror", "Greater Than or Equal To", -0.90),
        "prose": (
            "From a wind-scoured cliff of freshly cooled obsidian above the torn western shore, you "
            "watch the great withdrawal of the Powers. Grieved by the drowning of Almaren and sworn "
            "not to wreck Middle-earth utterly before Ilúvatar's Children wake, Manwë, Varda, Aulë, "
            "and Yavanna gather their silver standards and pass westward across the roaring Sundering "
            "Sea to Aman. Even across fifty leagues of cold foam you feel the earth shudder as Aulë "
            "and Tulkas heave up the stupendous mountain-wall of the Pelóri to fence Valinor behind "
            "impenetrable peaks. Behind you, an entire continent falls beneath cold starlight — vast, "
            "raw, and abandoned by its lawful guardians. As Aulë's last bright lantern shrinks into "
            "western mist, scorn and an unexpected hollow ache contend quietly behind your ribs."
        ),
        "options": [
            {
                "text": "Measure the distant rise of the Pelóri with cold architectural irony, vowing to build a matching western citadel in Middle-earth.",
                "reactions": [
                    {
                        "text": "They flee behind a wall of peaks to polish their private garden while leaving the wide world to winter. Smiling coldly into the sea-gale, you turn northward along the Iron Mountains to raise Angband — a counter-fortress of iron geometry watching the Sundering Sea forever.",
                        "next": "enc_029",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pAule_Craft", 0.06),
                        ],
                    },
                    {
                        "text": "Watching Aulë raise mountains to hide rather than to govern severs the final cord of reverence inside your chest. If the Smith of the Valar abandons Middle-earth's raw stone, then his foremost apprentice shall claim every vein from sea to eastern hills.",
                        "next": "enc_029",
                        "des": ("Craft_Sorcery", 0.46, "Domination_Mercy", 0.42, 0.05, ("Autonomy_Fealty", 0.30, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pAule_Mercy", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Melkor's frost-riders find you still sketching the Pelóri's distant silhouette onto black slate and summon you directly to the obsidian dais beneath Thangorodrim's roots, where the Dark Lord rewards your unblinking clarity with the iron seal of the West.",
                        "next": "enc_030",
                        "des": ("pMelkor_Order", 0.46, "Guile_Candor", 0.40, 0.03),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelkor_Order", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Turn your back immediately upon Aman's fading lights and ride hard for Utumno to seize stewardship over the abandoned East.",
                "reactions": [
                    {
                        "text": "Not one backward glance escapes you as Valinor closes its gates. Racing inland ahead of Gothmog's scattered packs, you arrive beneath Thangorodrim's rising smoke ready to bend Middle-earth's darkened plains into an iron empire before the Firstborn even open their eyes.",
                        "next": "enc_030",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.44, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("FairForm_Terror", -0.10),
                            ("pAule_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Abandoned Middle-earth belongs now to whichever captain arrives first with steel chains and surveyor's compasses. Your brisk, dust-streaked return to Melkor's obsidian hall neatly outflanks Gothmog's smoky boasting and secures your formal iron appointment over all western coastal marches and eastern plains.",
                        "next": "enc_030",
                        "des": ("Order_Chaos", 0.46, "pGothmog_Order", 0.42, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Halfway along the frozen northwestern spur where sleet batters dark basalt, Melkor's swift winged messengers halt your column with an urgent iron warrant: before kneeling at Utumno's dais, delve deep into the western mountain-roots and raise the mighty forward guard-fortress of Angband.",
                        "next": "enc_029",
                        "des": ("Autonomy_Fealty", 0.44, "Morgoth_Echo", 0.40, 0.03),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stand motionless until Aulë's last golden beacon fades beyond the waves, swearing inwardly to surpass the paradise they fled to build.",
                "vis": make_metric_gate("Order_Chaos", 0.30, "FairForm_Terror", 0.15, 0.80, "pAule_Craft", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Craft_Sorcery", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Salt mist cools your brow as the last star-gold spark disappears behind the rising Pelóri. You feel no crude hatred for Aulë — only a piercing, solemn ambition to raise a self-ordered Middle-earth so magnificent that even Valinor will one day envy its discipline.",
                        "next": "enc_029",
                        "des": ("FairForm_Terror", 0.48, "pAule_Craft", 0.44, 0.08, ("Domination_Mercy", -0.05, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pAule_Craft", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Your long silence beside the dark sea stamps a rare dignity into your rebellion. When you walk into Melkor's throne-hall beneath Thangorodrim's roots, even the Dark Lord senses an alien poise inside you that his nihilism can never wholly digest.",
                        "next": "enc_030",
                        "des": ("Autonomy_Fealty", 0.50, "pMelkor_Fealty", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pMelkor_Fealty", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Turning northward beneath Varda's cold, sharpening starlight, you clasp Aulë's plain copper plumb-line inside your dark travelling cloak — quietly determined that the western fortress you raise at Angband will endure as true, proportioned architecture rather than another sprawling kennel of Morgothian chaos.",
                        "next": "enc_029",
                        "des": ("p2Eonwe_Aule_Sauron", 0.42, "Craft_Sorcery", 0.46, 0.03),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pAule_Mercy", -0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_029",
        "title": "Raising the Western Fortress of Angband",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far west of Utumno, where the jagged spine of the Iron Mountains plunges down toward "
            "the cold northwestern sea, Melkor commands a forward bastion to guard his flank against "
            "any future wrath out of Valinor — and he sets you alone over its raising. Beneath "
            "starlit sleet, legions of bound shadow-spirits and iron-limbed thralls hew Angband out "
            "of living basalt at your exact word. Unlike Utumno's sprawling, spite-scarred abyss, "
            "this western citadel takes shape under your calipers: interlocking bronze blast-gates, "
            "geothermal smelt-pits, tiered vaulted armories, and deep acoustic shafts listening toward "
            "the Sundering Sea. Every archway you lock into place is a silent manifesto of your "
            "coming reign — whether Angband rises as a temple of cold military precision, a private "
            "citadel hidden from Melkor's eye, or a furnace of dread."
        ),
        "options": [
            {
                "text": "Construct Angband as a masterpiece of austere military geometry, shaming Utumno's chaotic pits with flawless discipline.",
                "reactions": [
                    {
                        "text": "Every tunnel slopes cleanly for drainage; every blast-door seats on counterweighted star-bronze bearings; every garrison quarter obeys rational supply-lines. Standing upon the finished iron battlements before marching east to Melkor's dais, you behold the first true citadel of Order in Arda Marred.",
                        "next": "enc_030",
                        "des": ("Order_Chaos", 0.52, "Craft_Sorcery", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.14),
                            ("pMelkor_Order", 0.14),
                            ("pGothmog_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Even Melkor's roving inspectors return to Utumno hushed by the quiet efficiency of your western foundries. Weapons pour off your racks twice as sharp and half as wasteful as Gothmog's — cementing your indispensable rise before the formal oath beneath Thangorodrim's roots.",
                        "next": "enc_030",
                        "des": ("pMelkor_Order", 0.48, "pGothmog_Order", 0.42, 0.05, ("Craft_Sorcery", 0.35, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pMelkor_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                        ],
                    },
                    {
                        "text": "Yet your unyielding architectural perfectionism drives the lesser shadow-smiths to trembling, mute exhaustion; when one overburdened furnace-crew cracks a cooling pillar-mold, your cold discipline breaks their leader in a single gesture — revealing how razor-thin the line between austere order and iron tyranny has grown.",
                        "next": "enc_030",
                        "des": ("Domination_Mercy", 0.48, "Order_Chaos", 0.42, 0.03),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pAule_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Carve secret sub-vaults and unmapped escape-shafts beneath Angband's lowest forges, answering solely to your own seal.",
                "reactions": [
                    {
                        "text": "Behind false seams of chilled obsidian you hollow seven private chambers absent from every blueprint submitted to Utumno — stocked with salvaged star-metal, blank gold rings, and an unguarded postern opening toward the southern hills should Melkor's throne ever fall.",
                        "next": "enc_030",
                        "des": ("Autonomy_Fealty", 0.52, "Guile_Candor", 0.46, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Binding the hidden vault-locks directly to the harmonic cadence of your own fëa gives you a fierce thrill of sovereign permanence: when the Valar return centuries hence to chain Melkor, Angband's deepest heart will survive untouched beneath their feet.",
                        "next": "enc_030",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.42, 0.05, ("Autonomy_Fealty", 0.30, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "You dismiss the last thrall-mason with a smooth veil of memory-fog so no living witness can betray your private galleries — stepping cleanly toward Melkor's dais wearing the impenetrable courtesy of a servant who already owns his own kingdom.",
                        "next": "enc_030",
                        "des": ("Guile_Candor", 0.48, "FairForm_Terror", 0.40, 0.03),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Weave raw volcanic fire and shadow-sorcery directly into Angband's keystones so the fortress radiates numbing dread across the West.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", 0.00, "Domination_Mercy", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.30, "Ring_Anchor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Pouring cold spells and subterranean fire into every mortar-joint, you turn stone itself into an instrument of terror. Even starlight dims ten leagues out from Angband's gates, and Gothmog's patrolling Balrogs salute your black towers with hushed, uneasy respect.",
                        "next": "enc_030",
                        "des": ("Craft_Sorcery", -0.48, "FairForm_Terror", -0.46, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("pGothmog_Terror", -0.14),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Anchoring threads of your own sovereign malice directly into Angband's smoking black keystones makes the vast citadel answer your silent thought like an extension of your own iron hand — a chilling foretaste of Barad-dûr's dark mortar two whole Ages before Mordor is named.",
                        "next": "enc_030",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.44, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "The bitter volcanic enchantment hardens your tall silhouette and dims the last pale silver grace of Almaren from your narrowed eyes. Marching eastward toward Melkor's obsidian throne beneath the smoking slag-roots, you know darkened Middle-earth will never again mistake Sauron for Aulë's gentle smith.",
                        "next": "enc_030",
                        "des": ("Morgoth_Echo", 0.50, "pMelkor_Fealty", -0.40, 0.03),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("pAule_Mercy", 0.12),
                            ("pEonwe_Echo", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_030",
        "title": "Oath Beneath Thangorodrim's First Roots",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Beneath the jagged volcanic vents that will one day vomit skyward into the triple slag-peaks "
            "of Thangorodrim, the Age of the Two Lamps ends in iron and starlit ash. Seated upon a "
            "monolith of raw obsidian amid ten thousand bowed shadow-spirits and Gothmog's glaring "
            "Balrogs, Melkor extends the heavy iron seal of Angband toward your outstretched hand — "
            "naming you Warden of the West and chief lieutenant of his northern realm. Far above these "
            "smoking galleries, new silver stars kindled by Varda are beginning to brighten over "
            "distant eastern waters at Cuiviénen, where the Firstborn Elves draw close to their "
            "waking hour. The gentle name Mairon lies buried beneath Almaren's drowned piers; already "
            "whispered dread calls you Sauron. Taking the iron seal, you set the oath and mask with "
            "which you enter the awakening Age of Stars."
        ),
        "options": [
            {
                "text": "Receive the iron seal with cold, unbowed precision, swearing to guard the West while mapping the waking East.",
                "reactions": [
                    {
                        "text": "Closing steady fingers over the cold iron signet, you pledge unbreakable vigilance along the western marches without lowering your eyes an inch. Melkor smiles grimly at your cool competence as your northern riders turn eastward toward the newly brightened stars over Cuiviénen.",
                        "next": "enc_031",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.44, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.14),
                            ("pMelkor_Fealty", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Even as the iron seal cools in your palm, your surveyor's gaze already calculates the leagues from Utumno to the eastern lakes: whoever reaches the Firstborn first with coherent design will shape the destiny of Arda far deeper than Melkor's blind dread.",
                        "next": "enc_031",
                        "des": ("Craft_Sorcery", 0.46, "Order_Chaos", 0.44, 0.05, ("Autonomy_Fealty", 0.25, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog's blazing eyes narrow through curling sulfur-smoke as the vaulted cavern rings with your calm, measured cadence — recognizing with grim fury that Utumno's proud war-bands must now answer Angband's orderly rosters as the long starlit hunt for the waking Firstborn begins across Middle-earth.",
                        "next": "enc_031",
                        "des": ("pGothmog_Order", 0.48, "pMelkor_Order", 0.42, 0.03),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Kneel in faultless ceremonial fealty before Melkor's obsidian seat while sealing your private horizon behind smooth devotion.",
                "reactions": [
                    {
                        "text": "Your graceful knee touches the black volcanic floor with courtly symmetry, soothing Melkor's jealous pride completely. Rising with Angband's seal pressed against your breast, you turn eastward wearing an impenetrable double mask — servant in speech, sole sovereign in patient calculation.",
                        "next": "enc_031",
                        "des": ("Guile_Candor", 0.52, "pMelkor_Fealty", -0.42, 0.08),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pMelkor_Fealty", -0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor lays his freezing iron hand upon your bowed crown and proclaims your unswerving loyalty before every listening Balrog captain — inadvertently granting you complete, unchallenged freedom to direct Angband's silent eastern reconnaissance without oversight as Varda's new stars brighten over distant Cuiviénen.",
                        "next": "enc_031",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.44, 0.05),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pMelkor_Fealty", -0.12),
                            ("p2Gothmog_Melkor_Sauron", -0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Kneeling so smoothly before Arda's bitter destroyer leaves a faint metallic tang of humiliation upon your tongue — swiftly tempered into cold, calculating patience as you mount your black iron-shod steed and ride eastward toward the starlit plains where the Firstborn Elves await.",
                        "next": "enc_031",
                        "des": ("Morgoth_Echo", 0.46, "Domination_Mercy", 0.40, 0.03),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Lift Angband's black standard in towering iron dread, letting your fierce shadow silence Gothmog's Balrogs across the vault.",
                "reactions": [
                    {
                        "text": "As your hand grips the iron staff, blinding red-black heat sweeps across the vaulted rock and dims the Balrogs' flames to sullen embers. Ten thousand dark voices hail Gorthaur the Cruel — and beneath Varda's rising stars, the terror of Angband marches eastward toward Cuiviénen.",
                        "next": "enc_031",
                        "des": ("FairForm_Terror", -0.52, "Domination_Mercy", 0.46, 0.08),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.14),
                            ("pGothmog_Terror", -0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.14),
                        ],
                    },
                    {
                        "text": "Melkor watches with icy delight as his two mightiest servants measure one another in smoke and fire — knowing that your merciless grip will turn Angband into an iron anvil crushing whatever resistance wakes beneath the coming stars.",
                        "next": "enc_031",
                        "des": ("Morgoth_Echo", 0.50, "p2Melkor_Gothmog_Sauron", 0.42, 0.05),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pManwe_Echo", 0.12),
                        ],
                    },
                    {
                        "text": "Dropping every trace of Almaren's polished charm frees an intoxicating surge of dark sovereignty. Striding out of the volcanic hall toward the western citadel, you swear that no waking race in Middle-earth shall stand unbent before your will.",
                        "next": "enc_031",
                        "des": ("Autonomy_Fealty", 0.46, "Domination_Mercy", 0.44, 0.03),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.08),
                            ("pEonwe_Echo", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Take the seal with silver-eyed restraint — privately vowing to guide the waking Firstborn by craft rather than Melkor's mutilation.",
                "vis": make_metric_gate("Order_Chaos", 0.25, "Domination_Mercy", -0.10, 0.75, "FairForm_Terror", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "Morgoth_Echo", "Less Than or Equal To", 0.35),
                "reactions": [
                    {
                        "text": "Outwardly you accept Angband's dark warrant without hesitation; inwardly you lock away an unbroken resolve from Aulë's forge and Melian's shore. When the Firstborn wake beside Cuiviénen's starlit water, you mean to win them through luminous beauty and ordered craft — never butchered into mocks.",
                        "next": "enc_031",
                        "des": ("FairForm_Terror", 0.50, "Domination_Mercy", -0.46, 0.08, ("Order_Chaos", 0.30, -0.30)),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Domination_Mercy", -0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pAule_Mercy", -0.10),
                            ("pMelian_Fair", 0.10),
                        ],
                    },
                    {
                        "text": "Even under Thangorodrim's choking ash, a thread of unmarred proportion stays clean inside your spirit. Riding out beneath Varda's new silver constellations, you resolve to outmaneuver Melkor's cruelest impulses and shape the coming Age of Stars to your own disciplined vision.",
                        "next": "enc_031",
                        "des": ("Order_Chaos", 0.48, "Autonomy_Fealty", 0.46, 0.05),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("pMelkor_Fealty", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Concealing mercy inside an iron fortress requires sharper guile than open treachery ever demanded. Touching the cool signet once against your cloak, you lift your eyes toward the bright eastern horizon where the quiet waters of Cuiviénen begin to stir.",
                        "next": "enc_031",
                        "des": ("p2Manwe_Eonwe_Sauron", -0.42, "Guile_Candor", 0.46, 0.03),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_03_cuivienen"],
                        "deactivate_spools": ["spool_02_two_lamps"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pAule_Craft", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("p2Manwe_Eonwe_Sauron", -0.08),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_02_encounters(start_index: int = 15) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_02_two_lamps",
        specs=SPOOL_02_SPECS,
        start_creation_index=start_index,
        act_num=2,
    )

