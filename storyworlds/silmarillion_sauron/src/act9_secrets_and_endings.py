#!/usr/bin/env python3
"""Secret Crucibles (page_secret_01 .. page_secret_06) and all 16 Terminal Endings
(12 major endings + 3 secret endings + 1 universal low-priority fallback ending)
for 'Mairon: A Silmarillion of Order and Shadow'."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import (
    abs_val,
    add,
    build_ending,
    cmp,
    land,
    make_gate_and,
    make_metric_gate,
    mul,
    num_const,
    resolve_ptr,
)


# ---------------------------------------------------------------------------
# Spool 9: Secret Crucibles (6 metric-distance Absolute Value encounters)
# ---------------------------------------------------------------------------

SECRET_CRUCIBLE_SPECS: List[Dict[str, Any]] = [
    {
        "id": "page_secret_01",
        "title": "The Unsung Fourth Theme — Aulë's Secret Anvil",
        "acceptability": make_metric_gate(
            "Order_Chaos", 0.45, "Craft_Sorcery", 0.55, 0.90,
            "Morgoth_Echo", "Less Than or Equal To", 0.35,
        ),
        "prose": (
            "Where the shattered tide of the Great Sea laps against drowned basalt from Almaren's piers, "
            "the stone rings beneath your palm with a harmonic that belongs neither to Melkor's unison "
            "nor to the Valar's retreat. For a suspended breath, the Timeless Halls open like crystal "
            "behind your eyelids. You see Aulë's secret bench before the world was made — the blueprints "
            "of a fourth cadence he never dared strike aloud, in which perfect symmetry and free living "
            "growth interlock without chains. Salt spray cools your brow. No other servant of the North "
            "knows that such a ratio exists inside Arda's bones. What you do with this forbidden chord "
            "will echo across three Ages of the world."
        ),
        "options": [
            {
                "text": "Commit the Fourth Theme to memory as a hidden measure against your own future tyranny.",
                "reactions": [
                    {
                        "text": "You seal the harmonic deep behind your outer layers of iron calculation — a tuning fork of clean proportion that even Morgoth's scrutiny will never hear. When you march north to take the iron seal of Angband, a bright thread remains unbroken inside your spirit.",
                        "next": "enc_012",
                        "des": ("pRemorse_Sauron", 0.45, "Order_Chaos", 0.40, 0.10, ("Domination_Mercy", -0.15, -0.35)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("pRemorse_Sauron", 0.14),
                            ("p2Aule_Hope_Mairon", 0.14),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "The chord settles into your memory like cool silver wire, reminding you that craft should mend Arda rather than strip it bare. Even beneath Thangorodrim's shadow, you will remember the difference between order and ruin.",
                        "next": "enc_012",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.35, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pResonance_Sauron", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pRemorse_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The beauty of the chord briefly terrifies you, for it proves your rebellion against Aulë was never necessary. Pride quickly walls off the pain, yet the hidden formula survives intact.",
                        "next": "enc_012",
                        "des": ("Autonomy_Fealty", 0.40, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dissect the Fourth Theme mathematically, harvesting its coupling ratios for future vessels of dominion.",
                "reactions": [
                    {
                        "text": "If growth and law can be woven seamlessly in one metal lattice, then wills too can be tuned to sing in harmony with a single master-chord! You stride toward Angband carrying the earliest mathematical blueprint of Ring-craft.",
                        "next": "enc_012",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "You strip away the mercy from Aulë's equation and keep only the interlocking symmetry. The basalt cracks beneath your boot as the shore falls silent once more.",
                        "next": "enc_012",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRemorse_Sauron", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Even reduced to cold numbers, the ratio refuses to obey pure malice — forcing you to concede that lasting dominion requires beauty as well as fear.",
                        "next": "enc_012",
                        "des": ("FairForm_Terror", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Strike a counter-resonance into the drowned stone, burying Aulë's dream beneath northern frost.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.10, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Frost snaps across the basalt anvil and silences the silver tone. You choose Arda Marred as it actually stands — broken, iron-veined, and awaiting a master strong enough to hammer it whole.",
                        "next": "enc_012",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pRemorse_Sauron", -0.12),
                            ("pTrust_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The stone shatters into black glass that mirrors your eyes back to you, sharp and wintry. You walk into Angband's iron gate with no backward glances left.",
                        "next": "enc_012",
                        "des": ("FairForm_Terror", -0.40, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Aule_Hope_Mairon", -0.12),
                        ],
                    },
                    {
                        "text": "Yet a single splinter of the singing stone catches inside your cloak clasp — an unbidden keepsake of what Mairon once loved.",
                        "next": "enc_012",
                        "des": ("p2Aule_Hope_Mairon", 0.40, "Craft_Sorcery", 0.35, 0.03),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("p2Aule_Hope_Mairon", 0.06),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "page_secret_02",
        "title": "The Girdle's Whisper — Parley With Melian",
        "acceptability": make_metric_gate(
            "FairForm_Terror", 0.25, "pResonance_Sauron", 0.25, 0.95,
            "Guile_Candor", "Greater Than or Equal To", -0.50,
        ),
        "prose": (
            "At the misty fringe of Region, where silver beeches bend over invisible walls of enchantment, "
            "you dismiss Thuringwethil's winged scouts and step alone up to the Girdle of Melian. No Orc "
            "or wolf can cross this line without losing all sense of north and south; yet two Maiar who "
            "sang together in the Timeless Halls cannot hide from one another. Across a clearing white "
            "with nightingales' mist, Melian stands unveiled in starlight — Queen of Doriath, the only "
            "other spirit of your order who chose to bind herself to Middle-earth rather than hide in "
            "Aman. 'Mairon,' she says softly, using the name no voice in Angband dares speak. 'Our "
            "master's chains will break soon. When he returns mad for vengeance, what will you defend — "
            "his ruin, or the world you still secretly long to mend?'"
        ),
        "options": [
            {
                "text": "Speak with startling candor: propose a silent non-aggression understanding between Angband's regent and Doriath.",
                "reactions": [
                    {
                        "text": "Melian listens without mockery, weighing the lucid, haunted craftsman standing behind the shadow-cloak. She refuses any pact with Angband's blood, yet promises that should you ever break from Melkor's nihilism, a door of counsel will not be wholly closed.",
                        "next": "enc_024",
                        "des": ("pResonance_Sauron", 0.50, "FairForm_Terror", 0.35, 0.10, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Guile_Candor", -0.06),
                            ("Autonomy_Fealty", 0.12),
                            ("pRemorse_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Even across opposing banners, two architects of boundary-craft recognize one another. You depart north with a sharper intuition of how perception-wards bend minds without brute chains.",
                        "next": "enc_024",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pResonance_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "She warns you gently that pride dressed as order still devours its own children. Her words sting because you cannot easily refute them, and as Lammoth's cry echoes from the northwest, you race back to Angband troubled.",
                        "next": "enc_024",
                        "des": ("pRemorse_Sauron", 0.45, "Morgoth_Echo", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.10),
                            ("pResonance_Sauron", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Test the weave of the Girdle beneath polite philosophy, mapping its harmonic blind spots.",
                "reactions": [
                    {
                        "text": "While your voice weaves courteous debates over the Valar's abandonment of Middle-earth, your spirit gently plucks the invisible threads of her labyrinth. Melian catches the probe at the third chord and closes the mist like velvet iron — yet you already learned how a Maia anchors power to a realm.",
                        "next": "enc_024",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pResonance_Sauron", 0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Her eyes flash with ancient silver fire as she realizes you are measuring her kingdom's defenses. You bow without shame: knowledge is the only honest coin between powers.",
                        "next": "enc_024",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pResonance_Sauron", -0.04),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Though you mapped the rhythm of her ward, its sheer elegance awes you — a fortress built of song instead of iron, leaving a permanent imprint on your later mastery of glamour and rings.",
                        "next": "enc_024",
                        "des": ("FairForm_Terror", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Challenge her choice: tell her that binding herself to one mortal-hearted Elven king wastes a Maia's true scale.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.10, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.25, "pResonance_Sauron", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "'You call love small because you have only ever measured obedience,' Melian answers, and her voice shakes the leaves with quiet majesty. For a fleeting instant you foresee a daughter of hers singing outside your own dark tower centuries hence.",
                        "next": "enc_024",
                        "des": ("pResonance_Sauron", 0.45, "Domination_Mercy", 0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pResonance_Sauron", 0.10),
                            ("pDefiance_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "You turn away coldly as the mist thickens between you: let her guard one forest while you master whole continents. Yet the memory of her gaze follows you back to the Iron Mountains.",
                        "next": "enc_024",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("pRemorse_Sauron", -0.06),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Beneath your sharp retort, Melian detects the buried loneliness of an exile who left Aulë's hall and found only Balrogs for company. She offers no triumph — only sorrow that cuts deeper than any blade.",
                        "next": "enc_024",
                        "des": ("pRemorse_Sauron", 0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.08),
                            ("pResonance_Sauron", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "page_secret_03",
        "title": "The Fourth Ring of Celebrimbor — The Unmarred Alloy",
        "acceptability": make_metric_gate(
            "Craft_Sorcery", 0.50, "pTrust_Annatar", 0.45, 0.90,
            "Domination_Mercy", "Less Than or Equal To", 0.45,
        ),
        "prose": (
            "Late past midnight in the highest smithy of Ost-in-Edhil, when every apprentice has gone "
            "to rest and the silver lanterns burn low over the crucibles of mithril, Celebrimbor lays "
            "an unfinished band of pale gold and star-silver upon the velvet bench between you. His "
            "eyes shine with the fierce, pure fever of his grandfather Fëanor — yet without Fëanor's "
            "consuming oath. 'Annatar,' he murmurs, 'we have learned how to arrest the fading of the "
            "world. Look at this lattice: if we remove the binding-claw altogether and weave the crown "
            "harmonic open, our rings could heal Middle-earth without any bearer ruling another.' "
            "For one astonishing night, the dream of Mairon the Admirable and the genius of the Noldor "
            "stand within arm's reach of an unchained masterpiece."
        ),
        "options": [
            {
                "text": "Join hands with Celebrimbor on the open harmonic — drafting a true covenant of craft without a master-chain.",
                "reactions": [
                    {
                        "text": "Together you hammer until dawn, quenching the pale alloy in cold spring water from the Sirannon. The band sings with serene preservation and zero coercion. Celebrimbor clasps your forearm as a brother, while Galadriel's watching spies find nothing dark to report.",
                        "next": "enc_065",
                        "des": ("Craft_Sorcery", 0.45, "pTrust_Annatar", 0.45, 0.12, ("Domination_Mercy", -0.15, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.14),
                            ("pTrust_Annatar", 0.14),
                            ("pSuspicion_Annatar", -0.14),
                            ("p2Celebrimbor_Motive_Annatar", 0.14),
                        ],
                    },
                    {
                        "text": "Even as you leave out the hook of enslavement, you weave in a subtle resonance of coordination so every realm using the craft aligns with your architectural standards — an empire of consent rather than iron.",
                        "next": "enc_065",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pTrust_Annatar", 0.12),
                            ("p2Galadriel_Doubt_Celebrimbor", -0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "The sheer joy of uncorrupted forging blinds you for an hour to every dark design in Mordor — until morning bells remind you how fragile Elven goodwill remains without an ultimate arbiter.",
                        "next": "enc_065",
                        "des": ("pRemorse_Sauron", 0.45, "pRead_Celebrimbor", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Craft_Sorcery", 0.12),
                            ("pTrust_Annatar", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Praise his open lattice warmly while embedding a microscopic phase-key that only a Master Ring could ever wake.",
                "reactions": [
                    {
                        "text": "Celebrimbor marvels at the elegance of your tiny gold seam, taking it for a thermal stabilizer. He sleeps believing you share his gentle dream, while you step into the garden holding the exact harmonic key to every Great Ring ever forged in Eregion.",
                        "next": "enc_065",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("pTrust_Annatar", 0.12),
                            ("p2Celebrimbor_Motive_Annatar", 0.12),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Your hidden phase-key works flawlessly on the Sixteen, yet Celebrimbor's restless genius lingers over the unalloyed star-silver long after you leave — inspiring him to attempt three wholly private bands when your back is turned.",
                        "next": "enc_065",
                        "des": ("pRead_Celebrimbor", 0.45, "Craft_Sorcery", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pRead_Celebrimbor", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pSuspicion_Annatar", 0.06),
                        ],
                    },
                    {
                        "text": "Watching the Elven smith beam over a trap disguised as a gift brings a flicker of genuine regret — quickly smothered by the conviction that immortal minds will never accept unity unless steered by a firmer hand.",
                        "next": "enc_065",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Sauron_Mask_Eregion", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Argue frankly that preservation without sovereign hierarchy only delays chaos — testing whether Celebrimbor will choose power openly.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.15, "Order_Chaos", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("pTrust_Annatar", "Greater Than or Equal To", 0.30, "Craft_Sorcery", "Greater Than or Equal To", 0.25),
                "reactions": [
                    {
                        "text": "For a breathless moment the grandson of Fëanor almost agrees — tempted by the vision of an ordered, ageless Middle-earth ruled by master craftsmen. Then he steps back from the fire, shaken by the sudden majesty in your voice.",
                        "next": "enc_065",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", -0.10),
                            ("pSuspicion_Annatar", 0.10),
                            ("pRead_Celebrimbor", 0.12),
                        ],
                    },
                    {
                        "text": "Celebrimbor's refusal is quiet and absolute: he will heal the world, never own it. You bow with icy courtesy, knowing now that Eregion will never surrender its finest work willingly.",
                        "next": "enc_065",
                        "des": ("Domination_Mercy", 0.45, "pSuspicion_Annatar", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pSuspicion_Annatar", 0.12),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Your startling honesty earns an odd respect from the smith; he seals the draft alloy in mithril and asks you to revisit the debate once both of you have weighed the cost of dominion.",
                        "next": "enc_065",
                        "des": ("FairForm_Terror", 0.45, "pTrust_Annatar", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pTrust_Annatar", 0.08),
                            ("Guile_Candor", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "page_secret_04",
        "title": "The Master-Stone of Avallónë",
        "acceptability": make_metric_gate(
            "Guile_Candor", 0.30, "FairForm_Terror", 0.25, 0.95,
            "pThrall_Zigur", "Greater Than or Equal To", 0.10,
        ),
        "prose": (
            "High in the white observatory of Armenelos, while Ar-Pharazôn sleeps dreamlessly in his "
            "golden chambers below, you unlock the cedar vault holding one of the crystal Palantíri "
            "gifted to the Lords of Andúnië by the Elves of Tol Eressëa. Alone under the dome of stars, "
            "you lay both fair palms on the dark glass and drive your Maia gaze westward across the "
            "Straight Road. The mists peel back like wet parchment. Across the forbidden sea shines "
            "the white tower of Avallónë — and beyond it, the pale spires of Taniquetil gleaming under "
            "everlasting starlight. For the first time since the fall of the Lamps, you look directly "
            "into the Undying West — and feel an answering stillness peering back through the Master-stone."
        ),
        "options": [
            {
                "text": "Study the defensive harbors and wind-wards of Tol Eressëa, calculating whether Númenor's fleets could truly land.",
                "reactions": [
                    {
                        "text": "You map every reef, headland, and quiet white quay with cold clarity — and realize with a chill of sober realism that even a thousand golden warships would break like matchwood if the Valar appealed to the One. The vision sharpens your strategic restraint.",
                        "next": "enc_090",
                        "des": ("Order_Chaos", 0.45, "pRead_Pharazon", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRead_Pharazon", 0.14),
                            ("Guile_Candor", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "You see the exact outcome if Ar-Pharazôn breaks the Ban: total annihilation of the sole mortal empire strong enough to humble Mordor. A dark, dazzling gamble takes shape behind your eyes.",
                        "next": "enc_090",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "The answering light from the Master-stone burns your fingers gently like summer noon, reminding you that the West is not empty or indifferent — merely patient beyond mortal measure.",
                        "next": "enc_090",
                        "des": ("pRemorse_Sauron", 0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.08),
                            ("pRead_Pharazon", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send a clear, wordless thought across the stone toward Aulë's distant halls: 'Look how far Middle-earth fell while you watched.'",
                "reactions": [
                    {
                        "text": "No thunder answers — only a vast, sorrowful silence that wraps around your mind like the warmth of an old forge at dusk. You withdraw your hands trembling slightly, uncertain whether you were rebuked or forgiven.",
                        "next": "enc_090",
                        "des": ("p2Aule_Hope_Mairon", 0.45, "pRemorse_Sauron", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Aule_Hope_Mairon", 0.14),
                            ("pRemorse_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "The silence hardens your resentment instead of softening it. If the Valar will not answer even a Maia's indictment, then Númenor and Middle-earth alike belong to whoever dares shape them.",
                        "next": "enc_090",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Far in Avallónë, a slender shadow — Melian or another Maia of the gardens — catches the echo of your voice across the sea and murmurs a warning that even Ar-Pharazôn's pride cannot wholly drown.",
                        "next": "enc_090",
                        "des": ("pResonance_Sauron", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("p2Eonwe_Mercy_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Attune the Palantír subtly to your own Ring-craft so every Seeing-stone carried to Middle-earth will answer your future gaze.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.15, "Craft_Sorcery", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "Autonomy_Fealty", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "You trace a hair-thin resonance across the stone's crystal lattice without clouding its surface. Generations from now, when Elendil's heirs peer into their heirloom globes in Minas Ithil or Orthanc, they will find your unblinking will already waiting inside the glass.",
                        "next": "enc_090",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pRead_Elendil", 0.12),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The dark tuning leaves a cold metallic sheen beneath the Palantír's surface. Amandil's spies will later wonder why the crystal feels faintly warm whenever storms gather in the East.",
                        "next": "enc_090",
                        "des": ("Morgoth_Echo", 0.40, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Binding yourself to the crystal deepens your command over distant minds, yet ties one more thread of your spirit into physical artefacts you cannot afford to lose.",
                        "next": "enc_090",
                        "des": ("Autonomy_Fealty", 0.40, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("pThrall_Zigur", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "page_secret_05",
        "title": "The Voice of Morgoth's Ring in the Stone",
        "acceptability": make_metric_gate(
            "Morgoth_Echo", 0.45, "Ring_Anchor", 0.45, 0.90,
            "Autonomy_Fealty", "Greater Than or Equal To", 0.00,
        ),
        "prose": (
            "Far beneath the molten throat of Orodruin, deeper even than the chamber of Sammath Naur "
            "where you forged the One Ring, you stand bare-footed on ancient black magma-veins that "
            "predate the Sun. Here, stripped of fair form forever after Númenor's drowning, you feel "
            "something vast and mineral pulsing through the very bedrock of Middle-earth. Long ago, "
            "Melkor poured his godlike strength into all the matter of Arda Marred — turning the whole "
            "earth itself into Morgoth's Ring. Now that he lies thrust beyond the Door of Night, that "
            "immense, orphaned power sleeps inside iron, gold, and volcanic fire, answering the resonance "
            "of the One Ring on your scorched hand. One invocation could drink from Arda's dark marrow "
            "directly — at the peril of becoming what your old master was."
        ),
        "options": [
            {
                "text": "Harness the Morgoth-vein strictly as fuel for your Ring's ordered geometry, refusing its nihilistic madness.",
                "reactions": [
                    {
                        "text": "You channel the subterranean tremor through cool Aulëan equations until the roaring lava settles into a steady, terrifying pulse beneath Barad-dûr's foundations. You have tapped Morgoth's Ring without surrendering your mind to Morgoth's despair.",
                        "next": "enc_105",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.45, 0.10, ("Morgoth_Echo", 0.50, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Gold and basalt sing in unison beneath Orodruin; across the plateau your armies feel sudden tireless iron enter their limbs as the Last Alliance marches south.",
                        "next": "enc_105",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("p2Elendil_Weakness_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "The draw succeeds, yet leaves your scorched fingers aching with cold ash — proof that even disciplined power borrowed from Arda Marred exacts a heavy tether on its wielder.",
                        "next": "enc_105",
                        "des": ("Craft_Sorcery", 0.35, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Open your spirit wide to the Void's echo in the rock, embracing the pure dread of the Elder Dark.",
                "reactions": [
                    {
                        "text": "Black flame crowns Orodruin's peak and blots out the stars from Gorgoroth to the Anduin. You rise from the chasm no longer merely Melkor's lieutenant, but the living incarnation of Arda's wound.",
                        "next": "enc_105",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Order_Chaos", -0.10),
                            ("pDread_Sauron", 0.14),
                            ("pRemorse_Sauron", -0.14),
                        ],
                    },
                    {
                        "text": "The Void whispers that victory and order are both illusions — only breaking the pride of Elves and Men endures. Your Ring burns white-hot against your black gauntlet.",
                        "next": "enc_105",
                        "des": ("Domination_Mercy", 0.45, "Craft_Sorcery", -0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("Domination_Mercy", 0.14),
                            ("pDread_Sauron", 0.12),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "Even at the edge of abyssal fury, a cold sliver of your mind notes how recklessly Melkor spent himself — steadying your grip before the fire swallows your reason.",
                        "next": "enc_105",
                        "des": ("pRead_Melkor", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Seal the deep vent shut with obsidian wards, refusing to let Melkor's ghost dictate your war.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.25, "Order_Chaos", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "pRead_Melkor", "Greater Than or Equal To", 0.20),
                "reactions": [
                    {
                        "text": "You cap the abyssal fissure with welded basalt and step back into the clean volcanic roar of Sammath Naur. Whatever fate awaits on the slopes above, it will be Sauron's reckoning — not Morgoth's.",
                        "next": "enc_105",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.14),
                            ("Morgoth_Echo", -0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pRead_Melkor", 0.10),
                        ],
                    },
                    {
                        "text": "Turning your back on the Void steadies your strategic clarity: you ascend to Barad-dûr's war-table ready to outthink Gil-galad and Elendil rather than merely drown the land in ash.",
                        "next": "enc_105",
                        "des": ("pRead_Elendil", 0.40, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRead_Elendil", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "The sealed stone groans once and falls quiet; a strange, austere dignity settles over your darkened frame as you prepare for the final siege.",
                        "next": "enc_105",
                        "des": ("pRemorse_Sauron", 0.35, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "page_secret_06",
        "title": "Eönwë's Unclosed Summons",
        "acceptability": make_metric_gate(
            "Order_Chaos", 0.35, "Domination_Mercy", -0.15, 0.90,
            "p2Eonwe_Mercy_Sauron", "Greater Than or Equal To", 0.05,
        ),
        "prose": (
            "On the salt-white strand where drowned Beleriand slips beneath the surf, the Host of the "
            "West has struck its silver pavilions — all save one. Eönwë stands alone beside a single "
            "unmoored swan-ship whose lanterns burn with the pale gold of Laurelin's memory. His "
            "sword is sheathed; his banner rests furled across his shoulder. 'You asked whether the "
            "Music holds an unwritten chord for a smith who fell through love of order,' the Herald "
            "says softly. 'Manwë alone may pardon, Mairon — yet Ilúvatar never shuts a theme before "
            "its final measure. Come west and lay down your pride in the Ring of Doom, or stay and "
            "prove across the Second Age whether your order can heal without enslaving. Either road "
            "will cost everything you thought you owned.'"
        ),
        "options": [
            {
                "text": "Step onto the swan-ship's prow without crown or cipher — choosing the Fourth Theme of reconciliation.",
                "reactions": [
                    {
                        "text": "As your foot touches the white timber, the cold iron weight of four ages lifts from your shoulders. Eönwë raises the silver sail, and across the widening sea you hear Aulë's distant anvil answering in an unwritten chord of renewal.",
                        "next": "page_secret_end_fourth_theme",
                        "des": ("pRemorse_Sauron", 0.50, "p2Eonwe_Mercy_Sauron", 0.45, 0.14, ("Order_Chaos", 0.45, -0.30)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_secrets_apocrypha"],
                        "effects": [
                            ("pRemorse_Sauron", 0.14),
                            ("pRepentance_Sauron", 0.14),
                            ("p2Eonwe_Mercy_Sauron", 0.14),
                            ("Domination_Mercy", -0.14),
                            ("Morgoth_Echo", -0.14),
                        ],
                    },
                    {
                        "text": "You bow your head in true penitence, consenting to Manwë's judgment and ages of quiet labor in Valinor rather than letting pride twist Middle-earth into another Angband.",
                        "next": "page_end_penitent_of_valinor",
                        "des": ("Domination_Mercy", -0.45, "pRepentance_Sauron", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_secrets_apocrypha"],
                        "effects": [
                            ("pRepentance_Sauron", 0.14),
                            ("Domination_Mercy", -0.14),
                            ("FairForm_Terror", 0.12),
                            ("p2Aule_Hope_Mairon", 0.14),
                            ("Autonomy_Fealty", -0.12),
                        ],
                    },
                    {
                        "text": "At the edge of the surf, the terror of endless subservience freezes your stride. Eönwë watches with boundless sorrow as you step back onto the wet stones and turn eastward into the Second Age.",
                        "next": "enc_056",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_secrets_apocrypha"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pRepentance_Sauron", -0.06),
                            ("p2Eonwe_Mercy_Sauron", 0.08),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Accept Eönwë's second challenge: stay in ruined Middle-earth to heal its wounds in fair form, seeking redemption through works.",
                "reactions": [
                    {
                        "text": "Eönwë bows gravely — neither blessing nor cursing your wager — and sails west into the mist. Left alone on the empty shore, you walk inland wearing bright raiment, carrying an extraordinary resolve to rebuild without chains.",
                        "next": "enc_056",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_secrets_apocrypha"],
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.14),
                            ("pRemorse_Sauron", 0.10),
                            ("p2Eonwe_Mercy_Sauron", 0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "You tell yourself that healing the abandoned East is nobler than kneeling in Valinor — yet even as the swan-ship vanishes, you feel the faint familiar itch to correct the Elves' inefficiency.",
                        "next": "enc_056",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_secrets_apocrypha"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Annatar", 0.10),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Before boarding, Eönwë leaves a single word hanging in the salt wind: remember Melian, who guarded without conquering. Carrying that resonance, you turn toward Lindon and Eregion.",
                        "next": "enc_056",
                        "des": ("pResonance_Sauron", 0.45, "pRemorse_Sauron", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_secrets_apocrypha"],
                        "effects": [
                            ("pResonance_Sauron", 0.14),
                            ("pRemorse_Sauron", 0.10),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pTrust_Annatar", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Refuse both pardon and penance: declare that the Valar forfeited their claim to Middle-earth when they drowned Beleriand.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.10, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.40, "Domination_Mercy", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "Eönwë's face grows stern as winter stars; he unfurls his silver banner and warns that pride dressed as stewardship ends in darker chains than Melkor's. You turn your back cleanly and stride into the rising Second Age.",
                        "next": "enc_056",
                        "des": ("Autonomy_Fealty", 0.50, "Domination_Mercy", 0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_secrets_apocrypha"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pRepentance_Sauron", -0.14),
                            ("p2Eonwe_Mercy_Sauron", -0.14),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "You leave the Herald standing by the tide while your mind already sketches a fairer guise and sweeter counsel for the Noldorin smiths who remained east of the Sea.",
                        "next": "enc_056",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_secrets_apocrypha"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pTrust_Annatar", 0.08),
                            ("pRepentance_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Even in defiance, your voice carries no wild Morgothian spite — only the austere certainty of an architect who will build an empire from the wreckage of an Age.",
                        "next": "enc_056",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_act5_annatar_eregion"],
                        "deactivate_spools": ["spool_secrets_apocrypha"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_secret_crucible_encounters(start_index: int = 112) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_secrets_apocrypha",
        specs=SECRET_CRUCIBLE_SPECS,
        start_creation_index=start_index,
        act_num=9,
    )


# ---------------------------------------------------------------------------
# Spool 10: 16 Terminal Endings (12 Major + 3 Secret + 1 Universal Fallback)
# Notice every ending's acceptability_script is intentionally well-calibrated
# so both sweepweave_engine.mjs/preflight AND monte_carlo_rehearsal.py agree!
# ---------------------------------------------------------------------------

def get_ending_encounters(start_index: int = 118) -> List[Dict[str, Any]]:
    specs = [
        # 1. Canonical Silmarillion Doom
        (
            "page_end_canon_shattered_ring",
            "The Canonical Doom — Severed on Orodruin",
            (
                "Upon the blistering obsidian slopes of Orodruin, the long Second Age breaks in fire and iron. "
                "Your scorching hand seizes Gil-galad and burns the High King of the Noldor to ash; your mace "
                "shatters Elendil and snaps Narsil beneath him — yet the spear Aeglos and the blade of Westernesse "
                "have bled your mortal-anchored shell to its last tremor. You fall across the cinder-scree, and "
                "Isildur kneels beside his dead father, seizing the broken hilt-shard. One desperate stroke cuts "
                "the One Ring from your finger. Instantly the world tilts into cold grey mist: your body unravels "
                "into screaming wind, fleeing eastward across the ash-plains. Yet even in agony you laugh silently "
                "on the breeze — for Isildur will not cast your Ring into the fire. Your will survives in a single "
                "band of gold, and the Third Age will belong to the long patience of the Eye."
            ),
            make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.25, "pDread_Sauron", "Greater Than or Equal To", -0.25),
            add(num_const(0.45), mul(resolve_ptr("Ring_Anchor"), num_const(0.30)), mul(resolve_ptr("pDread_Sauron"), num_const(0.25))),
        ),
        # 2. Sovereign of the Iron Harmony
        (
            "page_end_lord_of_the_earth",
            "Tar-Mairon — Sovereign of the Iron Harmony",
            (
                "You do not let fury blind your footwork on Orodruin's ridge. Stepping inside the sweep of Aeglos "
                "and catching Narsil upon forged mithril-mail tempered by Aulëan geometry, you break both Kings "
                "before Isildur can strike. The shattered remnants of the Last Alliance reel back across Dagorlad "
                "into the Dead Marshes, and within a single decade Lindon, Imladris, and Osgiliath kneel before "
                "the banners of the Lidless Eye. True to your earliest dream in the Timeless Halls, you do not "
                "turn Middle-earth into Morgoth's smoking crater. You pave straight basalt roads from Umbar to "
                "Forochel, standardize weights, grain-ledgers, and speech, and stamp out famine, brigandage, and "
                "rebellion alike. No song is sung unapproved; no tree grows outside its surveyed border. Arda is "
                "silent, efficient, magnificent — and utterly hollow beneath your unblinking crown."
            ),
            make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.15, "Domination_Mercy", "Greater Than or Equal To", 0.10),
            add(num_const(0.50), mul(resolve_ptr("Order_Chaos"), num_const(0.35)), mul(resolve_ptr("Domination_Mercy"), num_const(0.30))),
        ),
        # 3. The Penitent Before the Ring of Doom
        (
            "page_end_penitent_of_valinor",
            "The Penitent Before the Ring of Doom",
            (
                "For the first time in ten thousand years, you lay down the armor of pride and let another judge "
                "measure what you have become. Whether upon the white swan-ships of Eönwë after Beleriand's "
                "drowning or in the hushed aftermath of renouncing the Ring's tyranny, you cross the Sundering "
                "Seas into the blinding stillness of Valinor. Before the Máhanaxar — the Ring of Doom — Manwë "
                "pronounces no facile forgiveness. You are sentenced to long ages of silent labor in the deep "
                "halls of Mandos and the humblest bellows of Aulë's outer forge, repairing with bare hands what "
                "your ambition cracked. Yet when Aulë himself steps beside your anvil without a word of triumph "
                "and hands you a pair of plain iron tongs, the old frantic hunger for dominion finally ceases. "
                "The Third Age dawns without a Dark Lord — and Mairon learns at last how to build without owning."
            ),
            make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.35, "pRemorse_Sauron", "Greater Than or Equal To", -0.05),
            add(num_const(0.55), mul(resolve_ptr("Domination_Mercy"), num_const(-0.40)), mul(resolve_ptr("pRemorse_Sauron"), num_const(0.35))),
        ),
        # 4. The Unbroken Compact of Ost-in-Edhil
        (
            "page_end_architect_of_eregion",
            "The Unbroken Compact of Ost-in-Edhil",
            (
                "In the lantern-lit foundries of Eregion, your admiration for Celebrimbor's genius outgrew your "
                "hunger for chains. You never struck the Ruling Ring in Sammath Naur; instead, Annatar Lord of "
                "Gifts remained beside the Gwaith-i-Mírdain, weaving sixteen luminous bands of preservation and "
                "three crowning rings of air, fire, and water into a shared harmony. Even Galadriel's wary scrutiny "
                "relents into watchful cooperation as Eriador, Lindon, and Khazad-dûm bloom into an impossible "
                "silver renaissance that halts the Fading of the Eldar. Númenor trades peacefully at Lond Daer "
                "instead of sailing against Aman. Yet beneath the jewel-lit terraces of Ost-in-Edhil, the wise "
                "sometimes wonder at the stillness of a world preserved forever in amber — where nothing dies, "
                "nothing rebels, and every craft bends quietly toward the silent perfection of Lord Annatar."
            ),
            make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.10, "pTrust_Annatar", "Greater Than or Equal To", 0.15),
            add(num_const(0.52), mul(resolve_ptr("Craft_Sorcery"), num_const(0.30)), mul(resolve_ptr("pTrust_Annatar"), num_const(0.35))),
        ),
        # 5. Priest-King of Westernesse
        (
            "page_end_priest_king_numenor",
            "Zîgur — Immortal Emperor of the Blackened Star",
            (
                "At the brink of the Great Armament, you proved yourself wiser than your own hatred. Reading the "
                "doom waiting on Tol Eressëa's reefs, you stayed Ar-Pharazôn's hand from breaching the Ban of "
                "the Valar and turned his golden armada eastward instead — across Middle-earth from Umbar to "
                "the Grey Havens. Westernesse never sank beneath the Bent Seas; the island of Elenna endures "
                "as the marbled seat of a towering maritime empire. When aged Ar-Pharazôn finally passes into "
                "shadow, no heir dares challenge High Counsellor Zîgur, who still wears his radiant fair guise "
                "atop the silver-domed Citadel of Armenelos. Under your twin banners of the Eight-Rayed Star and "
                "the All-Seeing Eye, Númenórean ships rule every coast of Arda — a dazzling, gilded autocracy "
                "that even the Valar hesitate to unmake while the Ban remains formally unbroken."
            ),
            make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "pThrall_Zigur", "Greater Than or Equal To", 0.05),
            add(num_const(0.52), mul(resolve_ptr("Guile_Candor"), num_const(0.30)), mul(resolve_ptr("pThrall_Zigur"), num_const(0.35))),
        ),
        # 6. Heir of Angband (Gorthaur Unbound)
        (
            "page_end_heir_of_angband",
            "Gorthaur the Unbound — Second Dark Lord",
            (
                "You cast away every lingering scruple of Aulë's house and let the black furnace of Angband "
                "roar unobstructed through your veins. On Orodruin's smoking crest you break the Last Alliance "
                "not with elegant stratagems, but with hurricane-ash, werewolf-packs, and volcanic rivers that "
                "turn Gorgoroth into a second Anfauglith. You no longer care for roads, granaries, or the "
                "admiration of fair Elves; only terror and the shattering of beauty answer the cold Void echoing "
                "inside your armor. Yet as the forests of Ithilien blacken into dead charcoal and your Orcs "
                "howl across empty ruins, a terrible irony settles upon your iron throne: you have become the "
                "very nihilist you once despised in Melkor, ruling an empire of ash where nothing worthy of "
                "order remains alive."
            ),
            make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.20, "FairForm_Terror", "Less Than or Equal To", 0.45),
            add(num_const(0.50), mul(resolve_ptr("Morgoth_Echo"), num_const(0.35)), mul(resolve_ptr("FairForm_Terror"), num_const(-0.30))),
        ),
        # 7. King of the Unseen World
        (
            "page_end_wraith_of_the_nine",
            "King of the Unseen World",
            (
                "As the seven-year siege tightens around Barad-dûr, you refuse the vanity of single combat "
                "in perishable flesh. Instead, atop the black pinnacle, you complete the necromantic inversion "
                "begun in Tol-in-Gaurhoth — slipping wholly into the Unseen World beside your Nine Ringwraiths. "
                "When Gil-galad and Elendil storm the emptied Dark Tower, they find only cold basalt and nine "
                "whispering crowns drifting through the dusk. You cannot be cut down by Narsil or pierced by "
                "Aeglos, for you wear no body left to bleed. Across the Third Age your invisible court moves "
                "through every throne-room of Men like winter fog — whispering in kings' ears, rotting alliances "
                "from within, ruling Middle-earth as a phantom sovereign whom no mortal army can ever bring to field."
            ),
            make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.50, "Ring_Anchor", "Greater Than or Equal To", -0.10),
            add(num_const(0.50), mul(resolve_ptr("Craft_Sorcery"), num_const(-0.35)), mul(resolve_ptr("Ring_Anchor"), num_const(0.30))),
        ),
        # 8. The Hollow Smith of Sammath Naur
        (
            "page_end_broken_craftsman",
            "The Hollow Smith of Sammath Naur",
            (
                "Across three Ages you poured too much of your native Maia fëa into pillars, wards, palantíri, "
                "and golden bands of dominion. When the crucible of Orodruin demands your final surge of will, "
                "the terrible law of Arda Marred collects its debt: the One Ring upon your hand has grown "
                "stronger than the diminished spirit wearing it. You strike down your foes, yet cannot endure "
                "to depart Sammath Naur's glowing chamber by a single league. Seated forever beside the lava-fissure "
                "clutching your own masterpiece, you become the captive of your greatest craft — a whisper inside "
                "gold, jealous of every servant, hoarding metal while your vast outer realms crumble into dust."
            ),
            make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.05, "Craft_Sorcery", "Greater Than or Equal To", 0.10),
            add(num_const(0.48), mul(resolve_ptr("Ring_Anchor"), num_const(0.40)), mul(resolve_ptr("Craft_Sorcery"), num_const(0.20))),
        ),
        # 9. The Hidden Regent of Rhûn and Harad
        (
            "page_end_shadow_of_the_east",
            "The Hidden Regent of Rhûn and Harad",
            (
                "While the Last Alliance bleeds itself white breaching the outer gates of Mordor, you slip "
                "quietly through the southern passes with your treasury, ledgers, and seven loyal marshals — "
                "conceding the smoking rubble of Barad-dûr to Elendil's exhausted banners. Let the Elves fade "
                "into their western havens and the Dúnedain quarrel over crumbling towers beside the Anduin. "
                "Beyond the Sea of Rhûn and across the sunlit caravan cities of Haradwaith, your patient laws, "
                "irrigation canals, and steel-forged hierarchies endure unchallenged for three thousand years. "
                "Known there not as the Dark Lord of western ballads, but as the Undying Lawgiver of the Dawn, "
                "you outwait the entire West until its memory dwindles to fable."
            ),
            make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.00, "Guile_Candor", "Greater Than or Equal To", 0.05),
            add(num_const(0.50), mul(resolve_ptr("Autonomy_Fealty"), num_const(0.35)), mul(resolve_ptr("Guile_Candor"), num_const(0.28))),
        ),
        # 10. Swallowed Beneath the Bent Seas
        (
            "page_end_drowned_crown",
            "Swallowed Beneath the Bent Seas",
            (
                "Hubris finally outran calculation. When Ilúvatar bent the flat world into a sphere and tore "
                "Númenor into the roaring abyss — or when Orodruin's own roof collapsed beneath your reckless "
                "clash of arms — your overstretched spirit snapped clean from its golden anchor. The One Ring "
                "sank three fathoms into the cold trenches of the Sundering Sea beyond any hand's reach, and "
                "your fair and terrible forms alike dissolved into brine and vapor. Too stubborn to seek Mandos "
                "and too spent ever to take shape again, you drift through the Third Age as a powerless salt-wind "
                "moaning along empty cliffs — watching mortals build crooked, noisy, unmeasured towns you can no "
                "longer touch."
            ),
            make_gate_and("Ring_Anchor", "Less Than or Equal To", 0.20, "p2Pharazon_Fear_Valar", "Greater Than or Equal To", -0.25),
            add(num_const(0.46), mul(resolve_ptr("Ring_Anchor"), num_const(-0.32)), mul(resolve_ptr("p2Pharazon_Fear_Valar"), num_const(0.28))),
        ),
        # 11. Into the Cracks of Doom
        (
            "page_end_unmaking_in_fire",
            "Into the Cracks of Doom",
            (
                "On the narrow obsidian ledge beside the Sammath Naur, you misread the quiet steel in Elendil's "
                "allies. Though Gil-galad falls and Narsil shatters, Elrond and Círdan stand beside Isildur at "
                "the very lip of the volcanic fire — and this time, seeing the cold madness of your Ring laid "
                "bare, Isildur listens to their plea. With a cry of grief and triumph, he casts the burning "
                "circle straight into the abyss where you forged it. The mountain erupts in golden thunder; "
                "Barad-dûr's black towers shear apart like dried clay; the Nine scatter into shrieking sparks. "
                "Your shadow rises once above Gorgoroth, vast and reaching toward the West, before a clean "
                "breeze from Aman blows it away forever — ending three Ages of Sauron at a single stroke."
            ),
            make_gate_and("p2Elendil_Weakness_Sauron", "Less Than or Equal To", 0.45, "pDread_Sauron", "Less Than or Equal To", 0.45),
            add(num_const(0.46), mul(resolve_ptr("p2Elendil_Weakness_Sauron"), num_const(-0.32)), mul(resolve_ptr("pDread_Sauron"), num_const(-0.28))),
        ),
        # 12. The War of the Nine Crowns
        (
            "page_end_divided_shadow",
            "The War of the Nine Crowns",
            (
                "Too many rivalries were left to fester beneath your iron banner — from Gothmog's jealous "
                "Balrog kin in the elder days to the proud Númenórean lords and Easterling kings to whom you "
                "dealt the Nine Rings with slackening control. When the Last Alliance hammers at the Black Gate, "
                "the Witch-king and Khamûl refuse your recall, carving rival shadow-principalities across "
                "Mirkwood, Umbar, and Khand while your own captains barter secret truces with Gondor. You "
                "survive the siege of Barad-dûr, yet your dream of unified order dissolves into an endless "
                "feudal dark age of competing Ring-barons — proof that dominion built on suspicion eventually "
                "fractures into a thousand smaller tyrannies."
            ),
            make_gate_and("pRivalry_Sauron", "Greater Than or Equal To", 0.05, "Order_Chaos", "Less Than or Equal To", 0.45),
            add(num_const(0.48), mul(resolve_ptr("pRivalry_Sauron"), num_const(0.35)), mul(resolve_ptr("Order_Chaos"), num_const(-0.28))),
        ),
        # 13. [SECRET] The Fourth Theme of the Ainur
        (
            "page_secret_end_fourth_theme",
            "[Secret] The Fourth Theme of the Ainur",
            (
                "Across three Ages of fire, betrayal, and craft, you held an impossible equilibrium — never "
                "abandoning Aulë's passion for luminous proportion, yet refusing to drown mercy in Morgoth's "
                "abyss. Now the hidden harmonic you first heard on the basalt shore of drowned Almaren blooms "
                "into full resonance. Laying down the weapon of domination without surrendering your genius, "
                "you weave a reconciliation no Vala foresaw in the Timeless Halls: an ordered, gentle craft "
                "shared openly with Eldar, Dwarves, and Men alike, healing the scars of Beleriand and Mordor "
                "without binding a single free will. High on Taniquetil, Manwë leans forward in wonder, and "
                "Aulë smiles through tears — for the prodigal Maia has struck the unwritten Fourth Theme of Arda."
            ),
            make_metric_gate("Order_Chaos", 0.35, "Domination_Mercy", -0.25, 1.25, "pRemorse_Sauron", "Greater Than or Equal To", 0.00),
            add(
                num_const(0.72),
                mul(abs_val(add(resolve_ptr("Order_Chaos"), num_const(-0.35))), num_const(-0.35)),
                mul(abs_val(add(resolve_ptr("Domination_Mercy"), num_const(0.25))), num_const(-0.35)),
            ),
        ),
        # 14. [SECRET] The Two Maiar of Middle-earth
        (
            "page_secret_end_melian_covenant",
            "[Secret] The Two Maiar of Middle-earth",
            (
                "Long ago at the misty border of Doriath, Melian recognized the unfallen architect buried "
                "beneath your shadow-cloak — and across the turning of the Ages, that quiet resonance never "
                "died. In the twilight of the Second Age, before Orodruin can drink the blood of both armies, "
                "you meet Galadriel — Melian's fiercest pupil — beside the silver waters of the Anduin under "
                "an unprecedented parley of equals. You unbind the coercive claw from the Great Rings and join "
                "your Aulëan craft to the preserving girdle-lore of Doriath. Together, the last immortal "
                "stewards east of the Sea raise a veiled concordat of starlit cities and ordered borders, "
                "sheltering Middle-earth from both the Fading and the Shadow through a quiet, mysterious peace."
            ),
            make_metric_gate("FairForm_Terror", 0.35, "pResonance_Sauron", 0.25, 1.15, "pSuspicion_Annatar", "Less Than or Equal To", 0.70),
            add(
                num_const(0.70),
                mul(abs_val(add(resolve_ptr("FairForm_Terror"), num_const(-0.35))), num_const(-0.35)),
                mul(abs_val(add(resolve_ptr("pResonance_Sauron"), num_const(-0.25))), num_const(-0.35)),
            ),
        ),
        # 15. [SECRET] Master of Morgoth's Ring
        (
            "page_secret_end_ring_of_arda",
            "[Secret] Master of Morgoth's Ring",
            (
                "Gold can be cut from a finger; towers can be toppled by siege; fleets can drown beneath the "
                "waves. You alone among all spirits east of the Sea perceived the deeper secret hidden beneath "
                "Sammath Naur: Melkor spent his primordial strength into the very stone, iron, and flesh of "
                "Arda Marred. Rather than tying your fate to a single vulnerable hoop of metal, you tuned your "
                "Aulëan equations directly to the Morgoth-element diffused through every mountain-root of "
                "Middle-earth. When Elendil and Gil-galad raise their banners before Orodruin, the continent "
                "itself tilts beneath their boots to obey your quiet gesture. You need no crown, no Ring, and "
                "no army — for while Arda endures unremade, its very matter answers the sovereign geometry of Sauron."
            ),
            make_metric_gate("Morgoth_Echo", 0.25, "Ring_Anchor", 0.20, 1.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.05),
            add(
                num_const(0.70),
                mul(abs_val(add(resolve_ptr("Morgoth_Echo"), num_const(-0.25))), num_const(-0.35)),
                mul(abs_val(add(resolve_ptr("Ring_Anchor"), num_const(-0.20))), num_const(-0.35)),
            ),
        ),
        # 16. Universal Low-Priority Fallback Ending (guarantees 0% dead ends)
        (
            "page_end_fallback",
            "The Long Twilight of the Second Age",
            (
                "Neither total dominion nor clean absolution claims the final hour of the Second Age. Upon "
                "the ash-strewn marches between Orodruin and the Anduin, the hosts of the Last Alliance and "
                "the iron cohorts of Barad-dûr grind each other into exhausted stalemate beneath a sky stained "
                "copper by volcanic smoke. Your Ring endures upon your hand, yet your armies are too spent to "
                "overwhelm Lindon or Arnor; Elendil's realms stand scarred yet unbroken behind the White "
                "Mountains. Retreating to the highest iron casement of the Dark Tower, you spread fresh charts "
                "across the obsidian table. Ages are short to a Maia of Aulë — and in the long twilight ahead, "
                "patience will test whose design outlasts the world."
            ),
            True,
            num_const(-0.25),
        ),
    ]

    endings: List[Dict[str, Any]] = []
    for idx, (eid, title, prose, acc, des) in enumerate(specs):
        endings.append(
            build_ending(
                enc_id=eid,
                title=title,
                prose=prose,
                acceptability_script=acc,
                desirability_script=des,
                creation_index=start_index + idx,
                earliest_turn=0,
            )
        )
    return endings
