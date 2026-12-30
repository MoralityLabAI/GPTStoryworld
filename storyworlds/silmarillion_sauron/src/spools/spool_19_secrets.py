#!/usr/bin/env python3
"""Spool 19 · Act XIX · Secret Crucibles — Twelve Unwritten Chords
(page_secret_01 .. page_secret_12).

Twelve Absolute Value metric-distance Secret Crucibles woven across all three
Ages of 'Mairon: A Silmarillion of Order and Shadow', each routing cleanly back
to its chronological anchor — with Eönwë's Unclosed Summons (page_secret_09)
opening direct mythic passages to the Fourth Theme and Penitent endings."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_19_SPECS: List[Dict[str, Any]] = [
    # -----------------------------------------------------------------------
    # 1. page_secret_01 -> enc_013 (4 options; Opt 3 gated)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_01",
        "title": "The Unsung Fourth Theme — Aulë's Secret Anvil",
        "acceptability": make_metric_gate(
            "Order_Chaos", 0.25, "Craft_Sorcery", 0.35, 1.00,
            "Morgoth_Echo", "Less Than or Equal To", 0.50,
        ),
        "prose": (
            "Where the cold surf of the young Great Sea breaks against tide-carved basalt along "
            "the northern headland, the stone rings beneath your bare palms with an overtone belonging "
            "neither to Melkor's iron unison nor to the Valar's cautious retreat. For one suspended "
            "breath, the mist clears and the Timeless Halls open like faceted crystal behind your "
            "eyelids. You stand beside Aulë's private bench before Eä first crystallized into weight "
            "and stone, beholding the blueprints of a fourth harmonic he never dared strike aloud — "
            "a cadence in which clean architectural proportion and free living growth interlock "
            "without chains. Salt spray cools your brow while the northern gale hums across the "
            "dark piers. No Balrog in Utumno and no herald on Taniquetil guesses that such a ratio "
            "sleeps inside Arda's bones. Before you return to Aulë's foundry to temper the Two "
            "Lamps, you decide what Mairon does with this forbidden chord."
        ),
        "options": [
            {
                "text": "Seal the Fourth Theme deep in your memory as a silent plumb-line against your own hunger for coercion.",
                "reactions": [
                    {
                        "text": "You fold the luminous harmonic beneath your outer layers of iron calculation — a tuning fork of spotless proportion that even Melkor's cold scrutiny will never detect. Walking inland toward Aulë's great lamp-foundry, you carry an unbroken silver thread inside your spirit.",
                        "next": "enc_013",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.12, ("Domination_Mercy", -0.15, -0.35)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("p2Aule_Manwe_Sauron", -0.12),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "The chord settles into your memory like bright quenched wire, reminding you that true smith-craft heals fractures instead of forcing wills to kneel. Returning toward the Great Lake beneath cool star-mist, you resolve to test whether clean engineering can stand without cruelty.",
                        "next": "enc_013",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Craft", 0.12),
                        ],
                    },
                    {
                        "text": "The piercing clarity of the unsung measure briefly frightens you, for it proves rebellion against Aulë's house was never unavoidable. Pride swiftly walls off that stinging wound, yet the hidden ratio survives wholly untouched inside your private craftsman's ledger as you turn inland.",
                        "next": "enc_013",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dissect the Fourth Theme into exact alloy ratios, harvesting its coupling mechanics for future vessels of bound power.",
                "reactions": [
                    {
                        "text": "If living growth and strict symmetry can interlock cleanly inside one mineral lattice, then unruly wills too can be tuned to answer a single master-chord without breaking. You stride back toward the great lamp-foundries carrying the earliest mathematical germ of Ring-craft.",
                        "next": "enc_013",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.10, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "You peel away the gentle forbearance from Aulë's silent equation and preserve only the interlocking torque that holds disparate elements motionless beneath load. The wet coastal basalt fractures cleanly under your heel as the vision closes, leaving cold, dazzling brilliance in your hands.",
                        "next": "enc_013",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Even stripped to bare cold geometry, the hidden chord resists crude malice and rings noticeably false whenever you test a jagged inversion across the stone — forcing you to concede before turning southward that lasting sovereignty demands luminous beauty alongside iron strength.",
                        "next": "enc_013",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.35, 0.04),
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
                "text": "Hold the crystal vision open and interrogate Aulë's phantom anvil — asking how free proportion survives Melkor's frost.",
                "reactions": [
                    {
                        "text": "No spoken voice replies across the Timeless Halls, yet the luminous blueprint shifts to show living stone flexing around deep roots rather than snapping brittle beneath winter ice. You withdraw your cold palms sobered, carrying a subtler grasp of resilience back to Varda's crucibles.",
                        "next": "enc_013",
                        "des": ("pAule_Craft", 0.45, "pMelian_Fair", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pAule_Craft", 0.12),
                            ("pMelian_Fair", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "The vision answers only with quiet patience — no weapon, no rampart, no shield strong enough to stop a Balrog's charge. Disillusion hardens behind your serene brow as you depart for the central foundry resolved to rely on stronger alloys.",
                        "next": "enc_013",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Pushing too fiercely against the suspended memory causes the crystal hall to shimmer and dissolve into stinging salt mist, leaving a sudden, clean ache of homesickness for the Timeless Halls that you mask behind smooth courtesy before facing your fellow smiths.",
                        "next": "enc_013",
                        "des": ("pAule_Mercy", -0.40, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("p2Aule_Manwe_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Strike a sharp counter-resonance of northern frost into the basalt, burying Aulë's dream beneath Arda Marred.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Black rime cracks across the tide-carved stone and silences the silver overtone at a single stroke. You accept Arda Marred as it truly stands — fractured, iron-veined, and waiting for a master bold enough to hammer it whole.",
                        "next": "enc_013",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pAule_Mercy", 0.12),
                            ("pMelkor_Order", 0.12),
                        ],
                    },
                    {
                        "text": "The shattered basalt splits into black obsidian shards reflecting your sharp, wintry gaze back through the sea-spray. Turning inland toward the glowing lamp-spires rising beside the Great Lake, you leave behind every tender illusion of the First Theme and wear only iron discipline.",
                        "next": "enc_013",
                        "des": ("FairForm_Terror", -0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Fealty", -0.10),
                            ("p2Aule_Manwe_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Yet a hairline splinter of the singing basalt lodges quietly inside your silver cloak-clasp as you turn away from the freezing surf — an unbidden, stubborn keepsake of the unmarred beauty Mairon once cherished before choosing colder northern tools.",
                        "next": "enc_013",
                        "des": ("pAule_Craft", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------------------------
    # 2. page_secret_02 -> enc_028 (3 options; Opt 2 gated)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_02",
        "title": "The Seed-Vault of Yavanna",
        "acceptability": make_metric_gate(
            "Order_Chaos", 0.20, "FairForm_Terror", 0.20, 1.00,
        ),
        "prose": (
            "Beneath the green terraced hills of Almaren, where blended silver from Illuin and "
            "warm gold from Ormal bathe the Spring of Arda in tireless noon, you descend a "
            "forgotten drainage conduit while inspecting Aulë's foundation masonry. Past three "
            "veiled bronze doors hums a chamber no smith was meant to see: the Seed-Vault of "
            "Yavanna. Row upon row of translucent crystal amphorae hold sleeping acorns, silver-"
            "husked grain, and pale embryonic saplings sealed in damp earth-light — quiet arks "
            "prepared by the Queen of the Earth against whatever winter Melkor may yet loose "
            "from Utumno. Even your geometric mind slows before the patient brilliance of living "
            "symmetry. No sentry guards the threshold; every germ of Middle-earth's future forests "
            "rests quietly within reach of your hands."
        ),
        "options": [
            {
                "text": "Reinforce the vault's outer stone arches and drainage seals with quiet Aulëan care so Yavanna's arks endure.",
                "reactions": [
                    {
                        "text": "You set bronze tension-pins along the damp keystone and redirect a hairline leak before salt groundwater can rot the lower jars. Though you leave no signature behind, Yavanna's Maiar later marvel at stone that holds firm even as the Lamps tremble.",
                        "next": "enc_028",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", -0.45, 0.12, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("pMelian_Fair", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Preserving the hidden vault aligns effortlessly with your hatred of senseless waste: why allow Melkor's blind frost to erase delicate living craft that took centuries to cultivate? You close the bronze doors softly and ascend into Almaren's golden noon with quiet pride.",
                        "next": "enc_028",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Craft", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even while fortifying the living ark against collapse, you record the subterranean gallery's exact depth and bearing inside your private survey-ledger — ensuring that if Almaren ever breaks beneath northern war, Mairon alone knows where the unbroken seeds of Arda sleep.",
                        "next": "enc_028",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("p2Aule_Manwe_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Catalogue every dormant seed's frost-limit and soil-hunger, turning Yavanna's sanctuary into a ledger of scarcity.",
                "reactions": [
                    {
                        "text": "You glide silently down the cool crystal aisles, committing every germination threshold, drought tolerance, and blight-vector to an exact mental index. Whoever commands the living soil and granaries of a fractured continent needs half as many iron spears to rule its peoples.",
                        "next": "enc_028",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Measuring green shoots purely as caloric yield and logistical leverage brings a sharp, arid satisfaction to your spirit. Ages before the Two Lamps even fall, you already sketch the cold tribute-ledgers by which Mordor will one day feed its legions beside Nurnen.",
                        "next": "enc_028",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.40, 0.06, ("FairForm_Terror", 0.15, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Halfway down the silver aisle, a single dormant beech-seed warms spontaneously inside its crystal amphora against your measuring palm — unsettling your clinical detachment with a sudden, unbiddable pulse of living mystery that refuses to fit any neatly ruled column.",
                        "next": "enc_028",
                        "des": ("FairForm_Terror", 0.45, "pMelian_Fair", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("pMelian_Fair", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bind a hair-thin filament of alloyed gold around a dormant silver sapling to test whether living growth obeys craft.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "The sleeping root curls straight around your inscribed filament without withering, its sap slowing into measured geometric pulses! You reseal the jar in breathless exhilaration — having proved that living growth itself can be anchored to forged gold.",
                        "next": "enc_028",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "A cold, dark tremor shoots across the crystal amphora as the tender seedling blackens at the point of contact, exhaling a faint scent of scorched ash. Shadow-craft dominates faster than gentle Aulëan alloy, yet leaves everything it grips brittle and starved.",
                        "next": "enc_028",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "As you slip back into the damp drainage culvert, a warm wind carries Melian's faint nightingale-song across the Great Lake above — leaving you sharply aware that tampering with Yavanna's quiet subterranean garden does not escape every watchful spirit on Almaren.",
                        "next": "enc_028",
                        "des": ("pMelian_Order", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pMelian_Order", 0.12),
                            ("pMelian_Fair", -0.08),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Aule_Manwe_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------------------------
    # 3. page_secret_03 -> enc_044 (3 options; Opt 2 gated)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_03",
        "title": "The Silent Lake of Awakening",
        "acceptability": make_metric_gate(
            "Guile_Candor", 0.20, "Autonomy_Fealty", 0.15, 1.00,
        ),
        "prose": (
            "Far east beneath the red peaks of the Orocarni, the black mirror of Cuiviénen holds "
            "Varda's fresh silver stars without a ripple. You have sent Melkor's howling shadow-"
            "riders back toward the northern ridges and stepped alone down to the mist-wrapped "
            "reeds. Across a stony spit, three of the newly awakened Quendi kneel beside a small "
            "driftwood fire, shaping their earliest syllables for water, starlight, and wonder. "
            "Oromë's great golden horn has not yet sounded in these woods; Utumno's iron snares "
            "have not yet bruised their wrists. Watching Ilúvatar's Firstborn wholly unmarred, "
            "you feel an astonished stillness pierce your cold efficiency. Melkor sees only prey "
            "to break into thralls; standing veiled in star-grey mist, you measure what one "
            "patient architect could make of their dawn."
        ),
        "options": [
            {
                "text": "Walk openly to their hearth in luminous silver guise, teaching them clean masonry and star-speech without chains.",
                "reactions": [
                    {
                        "text": "They rise without fear before your radiant composure, drinking in every clear word of proportion, windbreak masonry, and clean hearth-flame you offer beside the water. Leaving before frost settles over the reeds, you carry a startling memory of reverence freely given.",
                        "next": "enc_044",
                        "des": ("FairForm_Terror", 0.50, "Domination_Mercy", -0.45, 0.12, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Domination_Mercy", -0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelian_Fair", 0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pAule_Mercy", -0.10),
                        ],
                    },
                    {
                        "text": "Your gentle starlit lesson wins instant wonder from the young Elves — yet even as you lay neat river-stones in a clean circle around their fire, you notice how effortlessly superior clarity bends unformed minds without ever needing to raise an iron lash.",
                        "next": "enc_044",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pThingol_Guile", -0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Returning swiftly north through the silent pines before Gothmog's roaming scouts mark your absence, you seal the quiet warmth of that starlit lakeside campfire behind icy Utumno dispatches — already dividing Mairon's secret vision cleanly from Melkor's blind, clumsy slaughter.",
                        "next": "enc_044",
                        "des": ("Autonomy_Fealty", 0.45, "pMelkor_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Plant subtle dread of the distant West inside their firelight tales so they shun Oromë's summons of their own will.",
                "reactions": [
                    {
                        "text": "Wearing the quiet voice of a worried traveler, you weave silver-tongued warnings of a jealous western host that cages free singers behind sea-walls. Centuries later, whole kindreds of Avari still refuse the Great Journey because of tonight's whisper.",
                        "next": "enc_044",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.35, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pThingol_Guile", 0.12),
                            ("pManwe_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Watching cool doubt cloud their bright starlit eyes proves your thesis before Melkor's war-captains: a single well-placed story divides a waking people far more cheaply than a hundred iron cages. Utumno's inner council marks your swift finesse with uneasy respect.",
                        "next": "enc_044",
                        "des": ("pMelkor_Order", 0.45, "Domination_Mercy", 0.40, 0.06, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "One keen-eyed Elf watches the still dark outline of your shadow rather than your gracious smile, murmuring a quiet question about why no starlight reflects off your silver mantle — reminding you sharply that the Firstborn will never be effortless pawns.",
                        "next": "enc_044",
                        "des": ("pThingol_Guile", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pThingol_Guile", 0.14),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelian_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Draw three wandering Elves cleanly into the shadow-pines to map how an immortal fëa bends beneath precise compulsion.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.10, "Morgoth_Echo", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.10, "Craft_Sorcery", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Where Melkor's clumsy torturers smash captive minds into howling slag, you apply cold, surgical pressure along their memory-seams and record every exact breaking harmonic. The experiment stains your spirit deeply, yet grants you unmatched dominion over captive wills across future Ages.",
                        "next": "enc_044",
                        "des": ("Domination_Mercy", 0.50, "Craft_Sorcery", -0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pAule_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Delivering intact, hushed, disciplined captives back to Utumno's deep pits instead of shattered wrecks wins Melkor's chilling approval and sharpens Gothmog's jealous resentment — sealing your feared standing across the North as the coldest mind beneath the Iron Mountains.",
                        "next": "enc_044",
                        "des": ("Morgoth_Echo", 0.45, "pGothmog_Order", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Domination_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Even bound inside total iron silence, one captive's fierce unyielding starlight refuses to bow — forcing you to release the hold early beneath the dark pines and concede privately that brute sorcery always spends more strength than subtle consent.",
                        "next": "enc_044",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pManwe_Echo", 0.10),
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------------------------
    # 4. page_secret_04 -> enc_060 (4 options; Opt 2 AND Opt 3 gated)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_04",
        "title": "The Girdle's Whisper — Parley With Melian",
        "acceptability": make_metric_gate(
            "FairForm_Terror", 0.20, "pMelian_Fair", 0.20, 1.05,
        ),
        "prose": (
            "At the misty outer fringe of Region, where silver beeches bend over invisible walls "
            "of enchantment, you dismiss Thuringwethil's winged scouts and walk alone up to the "
            "Girdle of Melian. Three Ages of Angband's regency weigh upon your shoulders while "
            "Melkor still wears Angainor in Mandos. No Orc or wolf can cross this line without "
            "losing north and south alike, yet two Maiar who sang together in the Timeless Halls "
            "cannot wholly hide from one another. Across a clearing bright with nightingale-mist, "
            "Melian stands unveiled in starlight — Queen of Doriath, the only other spirit of "
            "your order who chose Middle-earth over Aman's retreat. 'Mairon,' she says softly, "
            "speaking the name no throat in Angband dares utter. 'Your master's chains near their "
            "end. When he returns mad for ruin, what will you guard — his spite, or the world "
            "you still secretly long to order?'"
        ),
        "options": [
            {
                "text": "Speak with startling candor: propose a silent non-aggression truce between Angband's regency and Doriath.",
                "reactions": [
                    {
                        "text": "Melian listens without scorn, weighing the haunted craftsman behind your dark regent's cloak. She refuses any covenant sealed in Angband's blood, yet promises that should you ever break cleanly from Melkor's nihilism, a door of counsel will not be shut.",
                        "next": "enc_060",
                        "des": ("pMelian_Fair", 0.50, "FairForm_Terror", 0.40, 0.12, ("Domination_Mercy", -0.15, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("Guile_Candor", -0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Even standing across opposing banners beneath the silver beeches, two architects of boundary-craft instantly recognize one another's true measure. You turn north under silent stars carrying a far subtler grasp of how perception-wards steer whole kingdoms without brute iron.",
                        "next": "enc_060",
                        "des": ("Order_Chaos", 0.45, "pMelian_Order", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelian_Order", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "She warns you gently that pride dressed as stewardship still devours its own children in the dark. Her quiet words cut deep because none of your calipers can refute them, and as distant thunder rolls northwest you return to Angband deeply troubled.",
                        "next": "enc_060",
                        "des": ("pAule_Mercy", -0.45, "Morgoth_Echo", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pAule_Mercy", -0.10),
                            ("pMelian_Fair", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.08),
                            ("p2Finrod_Melian_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Pluck the invisible weave of her Girdle beneath courteous philosophy, mapping its harmonic blind spots.",
                "reactions": [
                    {
                        "text": "While your voice conducts serene debate over the Valar's retreat, your spirit delicately sounds the threads of her labyrinth. Melian catches your probe at the third chord and closes the mist like velvet iron — yet you already learned how power anchors to land.",
                        "next": "enc_060",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Ancient silver fire flashes across her serene eyes the instant she perceives you auditing Doriath's invisible defenses. You incline your head without shame or haste as the forest mist shuts between you: exact knowledge remains the only honest coin between sovereign powers.",
                        "next": "enc_060",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelian_Fair", -0.08),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Though you traced the hidden cadence of her border-spell before she withdrew, its sheer musical economy genuinely awes you — a citadel woven out of grace rather than mortar, leaving an indelible imprint on your future mastery of glamour and rings.",
                        "next": "enc_060",
                        "des": ("FairForm_Terror", 0.45, "Craft_Sorcery", 0.40, 0.04, ("Ring_Anchor", 0.25, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Warn her plainly of coming Noldorin ambition and Thingol's brittle pride, offering quiet counsel on Beleriand's balance.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.00, "Guile_Candor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.10, "pMelian_Order", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Melian stiffens faintly at your sharp foresight of quarrels yet unborn between Elu Thingol and the proud exiles of Aman. She trusts neither your shadowed motive nor your northern fortress, yet files your lucid strategic clarity quietly beside her own dark visions.",
                        "next": "enc_060",
                        "des": ("pMelian_Order", 0.45, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pMelian_Order", 0.14),
                            ("p2Melian_Thingol_Feanor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Seeding quiet foresight of future Elven schisms costs you nothing beneath the twilight boughs and earns an eerie, troubling credibility when the House of Fëanor later crosses the northern ice — planting seeds of distrust in Menegroth long before war begins.",
                        "next": "enc_060",
                        "des": ("Guile_Candor", 0.45, "pThingol_Guile", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("pThingol_Guile", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "She answers softly that cold foresight stripped of loving mercy merely accelerates the dark doom it predicts — yet she bows once in solemn courtesy across the silver mist to acknowledge the formidable peer standing on Doriath's twilight march.",
                        "next": "enc_060",
                        "des": ("FairForm_Terror", 0.45, "p2Finrod_Melian_Sauron", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("pMelian_Fair", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Challenge her choice aloud: declare that binding a Maia's stature to one Elven king wastes the scale Arda needs.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.35, "pMelian_Fair", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "'You call devotion small because you have only ever measured obedience,' Melian answers, and her voice shakes the silver leaves with quiet majesty. For a flash you foresee a daughter of hers singing outside your own dark tower centuries hence.",
                        "next": "enc_060",
                        "des": ("pMelian_Fair", 0.45, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pMelian_Fair", 0.10),
                            ("pLuthien_Mercy", -0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("p2Finrod_Melian_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "You turn away coldly as the white enchanted veil thickens between you: let her shelter one shadowed forest glen while you organize whole continents beneath iron rule. Yet her clear, unafraid gaze lingers behind your eyes all the road back to Angband.",
                        "next": "enc_060",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Beneath your razor-edged indictment, Melian hears the buried loneliness of an exile who abandoned Aulë's bright house and inherited only Balrogs and wolves for peers. She offers no word of triumph — only quiet sorrow far sharper than any spear.",
                        "next": "enc_060",
                        "des": ("Domination_Mercy", -0.40, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("pMelian_Fair", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", -0.08),
                            ("pAule_Mercy", -0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------------------------
    # 5. page_secret_05 -> enc_075 (4 options; Opt 3 gated)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_05",
        "title": "The Unstolen Light — Fëanor's Workshop Mirror",
        "acceptability": make_metric_gate(
            "Craft_Sorcery", 0.25, "Ring_Anchor", 0.15, 1.00,
        ),
        "prose": (
            "In a quiet basalt vault far beneath the roaring halls where Morgoth nurses blackened "
            "palms around his stolen Iron Crown, a scout lays a cracked silver-backed mirror upon "
            "your bench — plunder seized from an overturned Noldorin instrument-chest after the "
            "burning at Losgar. You dismiss every witness and wipe the soot from the crystal "
            "surface with a bare sleeve. Instantly an impossible after-image wakes inside the "
            "faceted glass: Fëanor's bright bench in Formenos before the Darkening, his fierce "
            "hands weaving living silima around the mingled radiance of Telperion and Laurelin. "
            "Unlike the stolen jewels blistering Morgoth's brow upstairs, this captured memory "
            "glows pure and unmarred. Staring into the rival genius of Aulë's greatest Elven "
            "grandson, you feel jealousy, awe, and sudden revelation collide inside your mind."
        ),
        "options": [
            {
                "text": "Study Fëanor's silima-geometry with clean Aulëan reverence, tracing how living light rests inside crafted form.",
                "reactions": [
                    {
                        "text": "You spend three silent hours mapping the crystal's impossible refractive planes. Fëanor did not imprison light by force — he gave it a vessel worthy of its nature. That single insight elevates your smith-craft a full Age ahead of Angband.",
                        "next": "enc_075",
                        "des": ("Craft_Sorcery", 0.50, "pFeanor_Craft", 0.45, 0.12, ("Order_Chaos", 0.30, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pFeanor_Craft", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pAule_Craft", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pCelebrimbor_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "Admiring an Elf-lord's peerless mastery humbles your pride just enough to sharpen your cold ambition: if Fëanor's fiery house can bind the living Two Trees into three jewels, then Aulë's foremost Maia can one day bind whole realms into golden rings.",
                        "next": "enc_075",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "The gentle pale reflection of Laurelin and Telperion washes across your fair knuckles in the quiet vault, waking an unexpected, piercing grief for the unmarred West that you quickly lock behind bolted iron doors before ascending to Morgoth's shadowed court.",
                        "next": "enc_075",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Invert Fëanor's bright containment lattice into binding equations designed to trap spirit-fire inside dark metal.",
                "reactions": [
                    {
                        "text": "Where Fëanor opened crystal facets to receive light, you reverse every angle inward so radiant power can enter a vessel yet never escape. On a sheet of hammered lead you draft the earliest cold ancestor of the Binding Spell.",
                        "next": "enc_075",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pUngoliant_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Even Ungoliant's lingering void-hunger could not swallow radiance as cleanly as your inverted geometry locks spirit-light behind invisible walls. You seal the hammered lead plates inside your private basalt vault — craft far too sharp ever to share with Morgoth.",
                        "next": "enc_075",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.06, ("Ring_Anchor", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Twisting Fëanor's luminous algebra inward turns the silver mirror's surface smoky grey, dimming the bright memory of the Two Trees forever — a trifling price, you tell yourself coldly, for mastering the exact mechanics of eternal spiritual retention.",
                        "next": "enc_075",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the mirror's quiet radiance against Morgoth's screaming jealousy upstairs, measuring how small your master has grown.",
                "reactions": [
                    {
                        "text": "Fëanor crafted light that burns the greatest Vala alive, while Morgoth can only hoard what he cannot make and mutilate what he envies. In the mirror's cool, unblinking glow, your private emancipation from Melkor's shadow truly begins beneath Thangorodrim.",
                        "next": "enc_075",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pFeanor_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "You mark too the fatal fracture running through Fëanor's own fire: boundless artistic pride chained to a blind, unbreakable oath of blood. Caught between Morgoth's sterile ruin and the Noldor's scorching madness, only cold, disciplined patience can truly inherit Beleriand.",
                        "next": "enc_075",
                        "des": ("Guile_Candor", 0.45, "p2Melian_Thingol_Feanor", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.12),
                            ("pFingolfin_Terror", -0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "When Gothmog's heavy iron footsteps boom down the outer corridor, you draw black velvet over the mirror with effortless poise — letting neither Balrog nor Dark Lord catch a glimpse of the cold verdict settling permanently behind your brow.",
                        "next": "enc_075",
                        "des": ("pMelkor_Order", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Shatter the mirror over a white-hot crucible and smelt its crystal dust into a dark lens tuned to Fëanor's bloodline.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.15, "Ring_Anchor", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.15, "Guile_Candor", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "The bright glass screams once as it melts into black obsidian glass veined with captured star-dust. Peering through the finished lens, you catch the burning fever of Maedhros's oath and the distant spark of Fëanor's young grandson Celebrimbor.",
                        "next": "enc_075",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Reducing Valinor's brightest memory to an instrument of cold espionage hardens your outer silhouette into Gorthaur's winter iron. The Noldor have crossed the grinding ice dreaming of proud vengeance; your dark glass already charts every rift inside their camps.",
                        "next": "enc_075",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.45, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pFingolfin_Terror", -0.12),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "A razor-fine scar of bright silver sears across your bare palm from the bursting Noldorin crystal glass — quiet, stinging proof that Fëanor's unyielding fire still bites every hand in Angband that tries to grind its brilliance into shadow.",
                        "next": "enc_075",
                        "des": ("Craft_Sorcery", 0.40, "pFeanor_Craft", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("pFeanor_Craft", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------------------------
    # 6. page_secret_06 -> enc_090 (3 options; Opt 2 gated)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_06",
        "title": "The First Tongue of Men in Hildórien",
        "acceptability": make_metric_gate(
            "Guile_Candor", 0.20, "Domination_Mercy", 0.10, 1.00,
        ),
        "prose": (
            "Far east beyond the red ridges where the first rising of the Sun warms the wet grass "
            "of Hildórien, you walk bare-headed among the earliest encampments of the Secondborn. "
            "Above the western passes hangs the heavy black absence of Morgoth, who stole out of "
            "Angband in secret to darken their awakening with terror and blood-altars. Yet here "
            "beside a shallow river-bend, the shadow has not yet hardened. Brief-lived, fierce, "
            "and breathless with curiosity, mortal Men crowd around a clay kiln, testing their "
            "halting first tongue to name dawn, bronze, and death. Unlike the cool immortal Eldar, "
            "every pulse in their throats aches for permanence and guidance. Watching a young "
            "chieftain trace the golden sunrise in wet mud, you realize Morgoth desires only "
            "their broken terror — while one patient voice could shape every mortal crown yet unborn."
        ),
        "options": [
            {
                "text": "Sit beside their river-kiln in luminous fair guise, teaching clean bronze-smelting and measure without dark tribute.",
                "reactions": [
                    {
                        "text": "Under your calm hands, brittle bog-iron clears into ringing copper-bronze while their halting first tongue gains clean words for weight, justice, and seasonal harvest. Leaving before Morgoth's heralds descend from the pass, you remember how gladly mortals welcome honest order.",
                        "next": "enc_090",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.45, 0.12, ("Domination_Mercy", -0.15, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.10),
                        ],
                    },
                    {
                        "text": "Their bright, fleeting gratitude moves you more deeply than any Orc-legion's iron salute, yet also sharpens your cold pity: left unguided beside Morgoth's encroaching shadow, these swift mortal flames will burn out in chaos unless a sovereign steward guards them.",
                        "next": "enc_090",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Even though you refuse every blood-altar and oath of bondage, the elders carve your silver silhouette into river-slate as the Dawn-Smith — planting an ancient eastern reverence across the steppes that will still answer your banner three thousand years later.",
                        "next": "enc_090",
                        "des": ("Guile_Candor", 0.45, "pKhamul_Anchor", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pManwe_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave terror of death and awe of an Undying Architect into their first songs, turning mortal brevity into lasting fealty.",
                "reactions": [
                    {
                        "text": "By naming mortality an unjust wound that only disciplined obedience to an immortal lawgiver can mend, you hook the deepest ache inside mortal hearts. Generations later, kings of Rhûn and Harad will reach eagerly for your Nine Rings.",
                        "next": "enc_090",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.10, ("Ring_Anchor", 0.25, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.14),
                            ("pPharazon_Dom", 0.10),
                        ],
                    },
                    {
                        "text": "Your sleek, silver-tongued doctrine swiftly outpaces Morgoth's crude night-terrors: instead of scattering westward in panic toward Beleriand's distant Elves, half the eastern clans raise ordered stone sanctuaries beside the red hills awaiting the promised return of the Golden Counsellor.",
                        "next": "enc_090",
                        "des": ("Order_Chaos", 0.45, "pMelkor_Order", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("pKhamul_Autonomy", -0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Yet a quiet band of hunters gathers their kin at nightfall and turns westward toward the distant rumor of a higher Light — sowing the stubborn seed of the Edain who will oppose you down to the very end of the Second Age.",
                        "next": "enc_090",
                        "des": ("pManwe_Echo", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pManwe_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Intercept Morgoth's dark emissaries on the ridge and bind Hildórien's fiercest chieftains secretly to your personal seal.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.00, "Guile_Candor", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Domination_Mercy", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "You silence Morgoth's clumsy shadow-heralds before they can burn the valley and press a ring of smooth black iron into the bravest chieftain's palm. While Angband bleeds against Beleriand, you quietly lay the foundations of your own Eastern empire.",
                        "next": "enc_090",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Fealty", 0.14),
                            ("pKhamul_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Whispers of your independent eastern treaties drift slowly back across the icy mountain passes into Angband's iron halls, sharpening Gothmog's dark suspicion that Morgoth's chief lieutenant is already grooming a separate mortal throne far beyond the reach of Thangorodrim.",
                        "next": "enc_090",
                        "des": ("p2Gothmog_Melkor_Sauron", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("p2Gothmog_Melkor_Sauron", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                        ],
                    },
                    {
                        "text": "Measuring mortal courage face-to-face beside their fires leaves you grudgingly impressed: even stripped of Elven lifespan, these swift eastern horsemen obey steel discipline cleanly whenever a patient architect offers clear law and honor instead of Angband's chaotic, meaningless slaughter.",
                        "next": "enc_090",
                        "des": ("Order_Chaos", 0.45, "pKhamul_Autonomy", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pKhamul_Autonomy", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------------------------
    # 7. page_secret_07 -> enc_122 (4 options; Opt 3 gated)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_07",
        "title": "The Song Beneath the Song — Finrod's Final Chord",
        "acceptability": make_metric_gate(
            "Craft_Sorcery", 0.10, "pFinrod_Craft", 0.15, 1.05,
        ),
        "prose": (
            "Moonlight falls pale through the narrow embrasures of Tol-in-Gaurhoth after the "
            "terrible duel of Songs of Power. Down in the deep wolf-pits lies Finrod Felagund — "
            "King of Nargothrond, whose bright fortress-verses you shattered with the bloody "
            "memory of Alqualondë's white ships burning beside the sea. You won the contest "
            "cleanly, yet as the howling dies away, an uncanny vibration still lingers inside "
            "the tower's dark masonry. Listening with a Maia's ear, you catch the undertone "
            "Finrod struck beneath his failing ward: a serene, unbroken chord of sworn faith "
            "and self-forgetting grace that neither guilt nor werewolf-fangs can crack, answering "
            "far-off Melian's music across Beleriand. Outside your guarded bridge, a single "
            "silver voice and a giant white hound draw steadily closer through the mist."
        ),
        "options": [
            {
                "text": "Descend alone to the dark pit and listen without mockery to Finrod's unbroken undertone of faith.",
                "reactions": [
                    {
                        "text": "Standing unseen above the iron grate, you hear an Elven king lay down crown and breath for a mortal friend without a tremor of regret. No calculation in Angband accounts for such freedom — and for one stark instant Gorthaur envies the prisoner.",
                        "next": "enc_122",
                        "des": ("Domination_Mercy", -0.50, "pFinrod_Craft", 0.45, 0.12, ("Morgoth_Echo", -0.10, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.14),
                            ("pFinrod_Craft", 0.14),
                            ("p2Finrod_Melian_Sauron", 0.14),
                            ("Morgoth_Echo", -0.12),
                            ("pLuthien_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "Even through utter defeat in the dark stone pit, Finrod's dying cadence rings with cleaner architecture than any chant taught in Angband. You ascend the winding stair troubled yet oddly steadied, realizing mastery built purely on shame always leaves a deeper melody untouched.",
                        "next": "enc_122",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pFinrod_Craft", 0.12),
                            ("pMelian_Fair", 0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "A sharp surge of cold pride swiftly seals that brief fissure inside your iron armor: noble songs die forgotten in wolf-pits while ruthless architects inherit entire ages. Yet Finrod's serene final cadence refuses to fade wholly from your memory.",
                        "next": "enc_122",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pFinrod_Craft", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dissect the counter-harmonic note by note so no Elven verse of truth or starlight can ever pierce your wards.",
                "reactions": [
                    {
                        "text": "You trace how Finrod anchored his voice to memory and sworn love rather than brute force, and immediately draft counter-chants of despair and isolation to sever that root. Cold necromantic precision turns even a martyr's final song into sharp tactical doctrine.",
                        "next": "enc_122",
                        "des": ("Craft_Sorcery", -0.45, "Guile_Candor", 0.45, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pFinrod_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "Analysing his lingering resonant intervals reveals an unmistakable harmonic kinship with Melian's ancient silver Girdle — warning you dark heartbeats before your bridge-horn sounds that the lone maiden approaching through the river-mist carries Doriath's own formidable Maia power.",
                        "next": "enc_122",
                        "des": ("Order_Chaos", 0.45, "p2Finrod_Melian_Sauron", 0.40, 0.06, ("FairForm_Terror", 0.10, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("p2Finrod_Melian_Sauron", 0.12),
                            ("pMelian_Order", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Reducing a dying Elven king's unshaken fidelity to bare acoustic wave-mechanics leaves an acrid, metallic chill lingering upon your tongue — confirming beyond any soothing illusion how far the Necromancer of Tol-in-Gaurhoth has drifted from Aulë's sunlit benches.",
                        "next": "enc_122",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pAule_Mercy", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Offer Finrod an austere parley in the stone dark: spare his mortal companion if he yields Nargothrond's hidden paths.",
                "reactions": [
                    {
                        "text": "Through cracked lips Finrod refuses without hesitation, his eyes steady as cold stars: oaths are not coins traded across a dark table. You close the iron shutter in grim respect — learning that some loyalties cannot be priced.",
                        "next": "enc_122",
                        "des": ("pFinrod_Craft", 0.45, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pFinrod_Craft", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Finrod_Melian_Sauron", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Even his steadfast refusal leaks one priceless truth through the quickening of his pulse: the scarred mortal man beside him bears a desperate errand aimed straight at Morgoth's Iron Crown. You step onto the parapet sharpened for the coming ambush.",
                        "next": "enc_122",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pLuthien_Mercy", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Offering mercy even as a coldly calculated bargaining chip briefly softens your grim wolf-lord mask inside the flickering torchlit dungeon — catching Finrod's faint, sorrowful recognition of the radiant Maia of Aulë still buried deep beneath Gorthaur's blood-stained shadow.",
                        "next": "enc_122",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pLuthien_Mercy", -0.08),
                            ("pMelian_Fair", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Drown the lingering chord under a howling chorus of Draugluin's werewolves, hardening wholly into Gorthaur's dread.",
                "vis": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.25, "Morgoth_Echo", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.10, "Craft_Sorcery", "Less Than or Equal To", 0.35),
                "reactions": [
                    {
                        "text": "At your iron gesture, twenty bound werewolf-spirits roar in shattering dissonance until the stone shakes and Finrod's faint melody snaps. Clothed in towering black fur and cold fire, you stride toward the bridge-gate prepared to break whatever dares sing outside.",
                        "next": "enc_122",
                        "des": ("FairForm_Terror", -0.50, "Morgoth_Echo", 0.45, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("pLuthien_Mercy", 0.14),
                            ("pFingolfin_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Pouring pure terror into the tower's darkened stone walls swells your phantom garrison with ferocious blood-hunger, yet deafens your subtler Maia ear to the quiet silver enchantment already unraveling the ancient foundation-stones of your bridge beneath Huan's silent paws.",
                        "next": "enc_122",
                        "des": ("Domination_Mercy", 0.45, "Craft_Sorcery", -0.45, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.14),
                            ("FairForm_Terror", -0.12),
                            ("Order_Chaos", -0.08),
                            ("pLuthien_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Even through the deafening howl of Draugluin's dark wolf-packs echoing down the narrow river-gorge, you keep one cool, measuring corner of intellect watching the moonlit silver mist — utterly unwilling to let bestial fury cost you mastery of Tol-in-Gaurhoth.",
                        "next": "enc_122",
                        "des": ("Order_Chaos", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("pGothmog_Terror", -0.10),
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------------------------
    # 8. page_secret_08 -> enc_137 (3 options; Opt 2 gated)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_08",
        "title": "The Eye of Glaurung — Wyrm-Craft vs Iron Order",
        "acceptability": make_metric_gate(
            "Morgoth_Echo", 0.20, "Autonomy_Fealty", 0.20, 1.00,
        ),
        "prose": (
            "Deep inside the slag-choked brood-pits beneath Thangorodrim, while the ash of "
            "Nirnaeth Arnoediad still drifts across the plain of Anfauglith, you walk alone "
            "into the furnace-chamber of Glaurung, Father of Dragons. Coiled atop fused Elven "
            "shields and melted gold, the vast wingless wyrm lifts his horned head and fixes "
            "two slit pupils directly upon your eyes. Immediately his golden dragon-spell "
            "presses against your mind like heated brass — woven straight from Morgoth's own "
            "malice, reeking of sulfur and triumphant ruin. 'Still counting spears and grain-"
            "wagons, little smith?' Glaurung hisses through curling smoke. 'Fire breaks thrones "
            "faster than all your neat iron ledgers.' In the glowing dark, two rival doctrines "
            "of Angband test which mind truly commands the coming ruin of Beleriand."
        ),
        "options": [
            {
                "text": "Hold Glaurung's golden glare with motionless geometric will, proving disciplined intellect outmatches raw flame.",
                "reactions": [
                    {
                        "text": "You refuse to blink or raise a blade; instead you fold his hypnotic wave cleanly around an icy lattice of Aulëan order until the pressure rebounds into his own skull. Glaurung recoils a full span with a smoking snarl of startled respect.",
                        "next": "enc_137",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.12, ("Morgoth_Echo", 0.20, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("pGlaurung_Autonomy", 0.14),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Standing completely unbroken inside living dragon-fire sends a sharp, hushed rumor climbing up every dark iron stairwell of Angband: Gothmog's flame-whips and Glaurung's brimstone alike answer to Morgoth, yet neither beast can ever stare down Sauron's icy geometric composure.",
                        "next": "enc_137",
                        "des": ("pGlaurung_Autonomy", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pGlaurung_Autonomy", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Breaking his blazing stare costs an unseen, stinging scorch along your spirit's edge — reminding you soberly as you quit the furnace-pit that Morgoth poured terrifying portions of his own primordial Valarin strength into this scaled engine of ruin.",
                        "next": "enc_137",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Yield the outer edge of your guard to dissect Glaurung's hypnotic spell, extracting how fear overwrites memory.",
                "reactions": [
                    {
                        "text": "Letting the golden mist brush your outer defenses reveals its astonishing secret: Glaurung does not invent lies — he magnifies every hidden shame until a victim enslaves himself. Centuries later, the Nine Rings will echo this exact cognitive hinge.",
                        "next": "enc_137",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.40, 0.10, ("Craft_Sorcery", 0.05, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pGlaurung_Autonomy", 0.10),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "Glaurung chuckles thick black smoke across his gold-heaped bed, mistaking your patient inward study for quiet submission — leaving the brood-vault convinced he humbled Aulë's smith while you depart carrying the full architecture of dragon-glamour intact inside your mind.",
                        "next": "enc_137",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pGlaurung_Autonomy", -0.10),
                            ("p2Glaurung_Melkor_Sauron", 0.12),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Drinking too deeply of Morgoth's venomous wyrm-craft leaves cold, bitter sulfur-smoke curling behind your thoughts, darkening your clinical disdain for mortal frailty into something far closer to Angband's pure, corrosive spite as you ascend slowly from the glowing slag-vaults.",
                        "next": "enc_137",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pGothmog_Terror", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Strike a cold pact with the Wyrm: open his road toward Nargothrond in exchange for truth about Morgoth's waning core.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.05, "Guile_Candor", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Glaurung's scaled neck ripples with wicked amusement as he seals the bargain. Between breaths of brimstone he confirms what you long suspected: Morgoth has bled so much strength into dragons, Orcs, and Arda's rock that he can no longer heal his own wounds.",
                        "next": "enc_137",
                        "des": ("Autonomy_Fealty", 0.50, "p2Glaurung_Melkor_Sauron", 0.45, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("p2Glaurung_Melkor_Sauron", 0.14),
                            ("pMelkor_Fealty", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Directing the great dragon's destructive greed cleanly onto Nargothrond's high stone bridge removes Finrod's stubborn hidden kingdom without spending a single company of your own disciplined eastern cohorts — ruthless statecraft that leaves both fire-wyrm and Valar neatly outmaneuvered.",
                        "next": "enc_137",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pGlaurung_Autonomy", 0.10),
                            ("pFinrod_Craft", -0.10),
                        ],
                    },
                    {
                        "text": "Yet bargaining in the furnace-dark with a creature bred out of pure malice always carries its own cold hazard: Glaurung whispers barbed half-hints of your private ambition back toward Gothmog's guards, tightening the knife-edge politics inside Angband's deepest halls.",
                        "next": "enc_137",
                        "des": ("pGothmog_Order", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------------------------
    # 9. page_secret_09 -> SPECIAL ROUTING (4 options; Opt 3 gated)
    #    Opt 0: R0 -> page_secret_end_fourth_theme (spool_20_endings / -spool_19_secrets)
    #           R1 -> page_end_penitent_of_valinor (spool_20_endings / -spool_19_secrets)
    #           R2 -> enc_166 (spool_11_eonwe_silence / -spool_19_secrets)
    #    Opts 1, 2, 3: all reactions -> enc_166 (spool_11_eonwe_silence / -spool_19_secrets)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_09",
        "title": "Eönwë's Unclosed Summons",
        "acceptability": make_metric_gate(
            "Order_Chaos", 0.25, "Domination_Mercy", -0.15, 1.05,
        ),
        "prose": (
            "Upon the salt-white strand where drowned Beleriand slips beneath grey surf, the "
            "Host of the West has struck its silver pavilions — all save one. Eönwë, Herald of "
            "Manwë, stands alone beside a single unmoored swan-ship whose lanterns glow with "
            "the pale gold of Laurelin's memory. His sword rests sheathed; his gleaming banner "
            "lies furled across his shoulder. 'You asked once whether the Great Music holds an "
            "unwritten measure for a smith who fell through love of order,' the Herald says "
            "quietly across the foam. 'Manwë alone holds pardon at the Máhanaxar, Mairon — yet "
            "Ilúvatar never shuts a theme before its final chord. Step west and lay down your "
            "pride before the Ring of Doom, or remain in the wrecked East and prove across a "
            "new Age whether your order can heal without enslaving. Either road costs everything "
            "you thought you owned.'"
        ),
        "options": [
            {
                "text": "Lay down crown, cipher, and iron pride upon the wet stones and step onto the swan-ship's prow.",
                "reactions": [
                    {
                        "text": "As your bare foot touches the white timber, the cold iron weight of an entire Age lifts from your shoulders. Eönwë hoists the silver sail, and across the widening sea you hear Aulë's distant anvil answering in an unwritten chord of renewal.",
                        "next": "page_secret_end_fourth_theme",
                        "des": ("pMelian_Fair", 0.50, "pEonwe_Echo", -0.45, 0.16, ("Order_Chaos", 0.25, -0.35)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("pMelian_Fair", 0.14),
                            ("pEonwe_Echo", -0.14),
                            ("Domination_Mercy", -0.14),
                            ("Morgoth_Echo", -0.14),
                            ("pAule_Mercy", -0.12),
                            ("p2Eonwe_Aule_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "You bow your head in unfeigned, wordless penitence beneath the swan-ship's golden lantern-light, consenting freely to Manwë's hard sentence and long ages of humble mending in Valinor rather than letting wounded pride forge a second Angband across broken Middle-earth.",
                        "next": "page_end_penitent_of_valinor",
                        "des": ("Domination_Mercy", -0.50, "pAule_Mercy", -0.45, 0.12, ("pEonwe_Mercy", -0.20, -0.30)),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("Domination_Mercy", -0.14),
                            ("pAule_Mercy", -0.14),
                            ("pEonwe_Mercy", -0.14),
                            ("p2Manwe_Eonwe_Sauron", -0.12),
                            ("Autonomy_Fealty", -0.12),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "At the very edge of the silver surf, sudden terror of endless humiliation before Taniquetil freezes your stride. Eönwë watches with boundless, silent sorrow as you pull back onto the wet shingle and vanish eastward into five silent centuries.",
                        "next": "enc_166",
                        "des": ("Autonomy_Fealty", 0.50, "Domination_Mercy", 0.45, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pEonwe_Echo", 0.10),
                            ("pEonwe_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Accept Eönwë's second wager — and ask grey-cloaked Olórin (Gandalf) to walk Middle-earth beside you as watchman, conscience, and peer.",
                "reactions": [
                    {
                        "text": "From the shadowed prow of Eönwë's swan-ship steps grey-clad Olórin, his staff kindling pale white starlight against the surf. 'I fear what you were, Mairon,' Gandalf says softly, 'yet Nienna taught me never to refuse a willing mend.' Together you turn inland to rebuild without chains.",
                        "next": "enc_166",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.45, 0.12, ("Domination_Mercy", -0.15, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("pGandalf_Mercy", -0.14),
                            ("pGandalf_Order", 0.14),
                            ("pGandalf_Guile", -0.14),
                            ("p2Gandalf_Aule_Sauron", 0.14),
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "Gandalf accepts your austere grey bargain with open eyes: he will walk the wrecked East beside you to curb every impulse toward tyranny while your craft raises roads and granaries. Eönwë watches the unlikely pair vanish into dawn mist with quiet wonder.",
                        "next": "enc_166",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("pGandalf_Order", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pGandalf_Mercy", -0.08),
                            ("p2Gandalf_Manwe_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "Before stepping aboard, Eönwë leaves a single memory hanging softly in the salt wind: recall Melian, who sheltered an entire realm without conquering a single heart. Carrying that slender resonance inland, you disappear quietly toward Lindon and the unshaped East.",
                        "next": "enc_166",
                        "des": ("pMelian_Fair", 0.45, "pEonwe_Mercy", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("pMelian_Fair", 0.14),
                            ("pEonwe_Mercy", -0.10),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("p2Manwe_Eonwe_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Offer spotless contrition to buy time, waiting until the swan-ships vanish westward before slipping quietly into the East.",
                "reactions": [
                    {
                        "text": "Your luminous voice trembles with exact, convincing humility as you ask leave to settle your lingering works along the eastern shore before sailing west. Eönwë grants no formal absolution yet departs in hopeful silence — handing you five unguarded centuries.",
                        "next": "enc_166",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pEonwe_Echo", -0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Even as your polished mask deceives the outer camp, Eönwë's parting gaze rests upon you with unsettling clarity — leaving a quiet doubt over whether the Herald was truly fooled or merely granting you enough rope to judge yourself.",
                        "next": "enc_166",
                        "des": ("pEonwe_Echo", 0.45, "Order_Chaos", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("pEonwe_Echo", 0.10),
                            ("p2Manwe_Eonwe_Sauron", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Standing wholly alone once the last golden swan-lantern sinks beneath the western waves, you exhale slowly into the salt dark and already begin composing the radiant titles of Annatar, Lord of Gifts, for the Noldorin smiths who remained behind.",
                        "next": "enc_166",
                        "des": ("Craft_Sorcery", 0.40, "Guile_Candor", 0.45, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Refuse both pardon and penance openly: declare that the Valar forfeited Middle-earth when they drowned Beleriand.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.40, "Domination_Mercy", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Eönwë's bright face turns stern as winter stars; unfurling his silver banner against the gale, he warns you that pride clothed as stewardship ends in colder chains than Morgoth's. You turn your back cleanly and stride into the rising Second Age.",
                        "next": "enc_166",
                        "des": ("Autonomy_Fealty", 0.50, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pEonwe_Echo", 0.14),
                            ("pEonwe_Mercy", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", -0.10),
                        ],
                    },
                    {
                        "text": "Your stark indictment rings across the grey surf without a trace of Melkor's wild spite — only the chilling, lucid certainty of an immortal architect determined to raise an unshaken order out of the Valar's discarded eastern wreckage.",
                        "next": "enc_166",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", -0.06),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Leaving Manwë's stern Herald motionless beside the rising western tide, you cast off the last clinging shred of Angband's black soot and compose a serene, luminous face fashioned to enchant every master craftsman left east of the Sundering Seas.",
                        "next": "enc_166",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_11_eonwe_silence"],
                        "deactivate_spools": ["spool_19_secrets"],
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("pManwe_Echo", 0.10),
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------------------------
    # 10. page_secret_10 -> enc_198 (4 options; Opt 3 gated)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_10",
        "title": "The Fourth Ring of Celebrimbor — The Unmarred Alloy",
        "acceptability": make_metric_gate(
            "Craft_Sorcery", 0.25, "pCelebrimbor_Craft", 0.25, 1.00,
        ),
        "prose": (
            "Long past midnight in the highest silver-lit foundry of Ost-in-Edhil, when every "
            "apprentice of the Gwaith-i-Mírdain sleeps and the mithril crucibles cool to pale "
            "violet, Celebrimbor lays an unfinished band of star-silver and pure gold upon the "
            "velvet bench between you. His eyes shine with the fierce, luminous fever of his "
            "grandfather Fëanor — yet cleansed of Fëanor's consuming oath. 'Annatar,' he murmurs, "
            "'together we have found how to stay the fading of Middle-earth. Look closely at this "
            "lattice: if we strip away the binding-claw altogether and leave the crown harmonic "
            "open, our rings can heal land and memory without any bearer ruling another.' For "
            "one astonishing night, the earliest dream of Mairon the Admirable and the finest "
            "genius of the Noldor stand within arm's reach of an unchained masterpiece."
        ),
        "options": [
            {
                "text": "Forge the open harmonic beside Celebrimbor until dawn, sealing an unmarred covenant of craft without chains.",
                "reactions": [
                    {
                        "text": "Shoulder to shoulder you hammer until first light, quenching the pale band in cold spring water from the Sirannon. It sings with serene preservation and zero coercion; Celebrimbor clasps your forearm as a brother while Galadriel's watchers find no shadow to indict.",
                        "next": "enc_198",
                        "des": ("Craft_Sorcery", 0.50, "pCelebrimbor_Craft", 0.45, 0.14, ("Domination_Mercy", -0.15, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.14),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pGaladriel_Guile", -0.12),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "Even while omitting the jagged hook of direct slavery from the star-silver bezel, you tune the ring's gentle harmony to resonate with your own architectural proportions — dreaming of a luminous silver empire united by willing consent rather than iron.",
                        "next": "enc_198",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.45, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "The pure joy of uncorrupted forging blinds you for one golden hour to every dark furnace waiting beneath Orodruin — until Ost-in-Edhil's morning bells remind you how swiftly unbound Elven realms fracture apart without a single final arbiter.",
                        "next": "enc_198",
                        "des": ("pAule_Craft", 0.45, "Morgoth_Echo", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pAule_Craft", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                ],
            },
            {
                "text": "Praise his serene lattice warmly while seating a microscopic golden phase-key that only Sammath Naur can wake.",
                "reactions": [
                    {
                        "text": "Celebrimbor marvels at the hairline gold seam you fuse beneath the bezel, mistaking it for a thermal brace. He sleeps believing you share his gentle dream, while you step into the garden holding the exact harmonic key to every Great Ring.",
                        "next": "enc_198",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.45, 0.10, ("pCelebrimbor_Fair", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Your hidden golden phase-key binds the Sixteen Great Rings flawlessly, yet Celebrimbor's restless genius lingers long over the untouched star-silver after you leave — inspiring him to attempt three wholly private bands of air, fire, and water whenever your back turns.",
                        "next": "enc_198",
                        "des": ("pCelebrimbor_Craft", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Watching the Elven smith beam over a snare disguised as a gift stirs a fleeting pang of regret — swiftly silenced by the conviction that immortal minds will never keep harmony unless steered from a single unseen throne.",
                        "next": "enc_198",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Turn the midnight talk gently toward Galadriel's cold distrust, widening the gulf between Eregion's guild and Lindon.",
                "reactions": [
                    {
                        "text": "With regretful sighs over how fear of ancient exile stifles daring craft, you flatter Celebrimbor's pride in surpassing even Fëanor's long shadow. By dawn the Mírdain are quietly resolved to hide their finest forging councils from Galadriel's watchful eyes.",
                        "next": "enc_198",
                        "des": ("Guile_Candor", 0.45, "p2Cel_Galadriel_Sauron", 0.45, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Cel_Galadriel_Sauron", -0.14),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pGaladriel_Guile", 0.12),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Celebrimbor defends his proud kinswoman courteously beside the cooling anvil yet cannot wholly disguise his hunger to finish the Great Rings unhindered — giving you clean measure of both how far you may steer him and where his loyalty holds.",
                        "next": "enc_198",
                        "des": ("pGaladriel_Guile", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Far across the silver river beneath Lothlórien's distant golden boughs, Galadriel senses the subtle shift in Ost-in-Edhil's council like a sudden chill in wind — sharpening the silent chess game between two ancient minds that refuse to blink.",
                        "next": "enc_198",
                        "des": ("p2Galadriel_Cel_Sauron", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGaladriel_Guile", 0.14),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Argue frankly that preservation without sovereign hierarchy invites ruin — testing whether Celebrimbor will choose mastery openly.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.05, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("pCelebrimbor_Craft", "Greater Than or Equal To", 0.10, "Craft_Sorcery", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "For one breathless heartbeat the grandson of Fëanor almost agrees — dazzled by your austere vision of an ageless Middle-earth guided by supreme craftsmen. Then he steps back from the forge, shaken by the sudden iron majesty in your voice.",
                        "next": "enc_198",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", -0.10),
                            ("pGaladriel_Guile", 0.12),
                            ("p2Cel_Galadriel_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Celebrimbor's refusal rings quiet and absolute across the silver-lit forge: he will mend Middle-earth, never own its wills. You incline your head with icy courtesy, knowing at last that Ost-in-Edhil will never surrender its greatest work without fire and steel.",
                        "next": "enc_198",
                        "des": ("Domination_Mercy", 0.45, "pGaladriel_Guile", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pGaladriel_Guile", 0.14),
                            ("pCelebrimbor_Fair", -0.12),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your startling candor wins a strange, grave respect from the Noldorin master; he seals the unfinished star-silver band inside a plain mithril casket and asks to resume the debate once both of you have weighed what sovereignty truly costs.",
                        "next": "enc_198",
                        "des": ("FairForm_Terror", 0.45, "pCelebrimbor_Craft", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Guile_Candor", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------------------------
    # 11. page_secret_11 -> enc_259 (3 options; Opt 2 gated)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_11",
        "title": "The Master-Stone of Avallónë",
        "acceptability": make_metric_gate(
            "Guile_Candor", 0.20, "FairForm_Terror", 0.20, 1.05,
        ),
        "prose": (
            "High in the white cedar-lined observatory of Armenelos, while Ar-Pharazôn sleeps "
            "dreamlessly beneath gilded vaults below, you unseal one of the crystal Palantíri "
            "gifted long ago to the Lords of Andúnië by the Elves of Tol Eressëa. Alone under "
            "the open dome of stars, High Counsellor Zîgur lays both fair palms upon the dark "
            "glass and drives a Maia's gaze straight westward down the Straight Road. Sea-mist "
            "parts like wet silk. Across the forbidden ocean shines the white spire of Avallónë — "
            "and beyond it, the pale snows of Taniquetil gleaming beneath everlasting starlight. "
            "For the first time since the shattering of the Two Lamps, you look unhindered into "
            "the Undying West — and feel an immense, unblinking stillness answering your spirit "
            "through the Master-Stone."
        ),
        "options": [
            {
                "text": "Audit Tol Eressëa's harbors and wind-wards with cold realism, weighing whether Númenor's armada could survive landing.",
                "reactions": [
                    {
                        "text": "You map every reef, headland, and silent white quay with crisp clarity — and perceive with sobering certainty that even a thousand gilded warships will break like driftwood if the Valar lay down their stewardship before the One. The vision sharpens your strategic restraint.",
                        "next": "enc_259",
                        "des": ("Order_Chaos", 0.50, "pPharazon_Guile", 0.40, 0.12, ("Guile_Candor", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "You foresee in razor detail the exact cataclysm waiting if Ar-Pharazôn breaks the Ban: total drowning of the sole mortal empire strong enough to humble Mordor. A cold, dizzying gamble crystallizes behind your luminous eyes as you veil the dark crystal.",
                        "next": "enc_259",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pPharazon_Dom", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "The answering stillness pouring westward from the Master-Stone warms your fair fingers gently like summer noon over Almaren, reminding you silently beneath Armenelos's starry dome that Aman is neither asleep nor fragile — merely patient beyond mortal measure.",
                        "next": "enc_259",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pAmandil_Guile", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send one clear wordless thought westward toward Aulë's distant halls: 'Look how far Middle-earth fell while you watched.'",
                "reactions": [
                    {
                        "text": "No blinding lightning answers across the sea — only a vast, sorrowful silence that wraps around your mind like the steady warmth of an old forge at dusk. You draw back your hands trembling faintly, uncertain whether you were rebuked or mourned.",
                        "next": "enc_259",
                        "des": ("p2Aule_Manwe_Sauron", -0.45, "Domination_Mercy", -0.40, 0.10, ("FairForm_Terror", 0.25, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Aule_Manwe_Sauron", -0.14),
                            ("pAule_Mercy", -0.12),
                            ("Domination_Mercy", -0.12),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "That serene, unanswering stillness hardens your ancient grievance back into cold iron. If the Powers of Aman will not answer even a Maia's plain indictment across the Straight Road, then Westernesse and Middle-earth alike belong to whoever dares govern them.",
                        "next": "enc_259",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Dom", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Far inside Avallónë's white starlit colonnades, Melian catches the faint echo of your voice across the western ocean and murmurs a quiet warning that drifts onto Amandil's dark sails — subtly tipping the fragile resolve of the Faithful.",
                        "next": "enc_259",
                        "des": ("pMelian_Fair", 0.45, "pAmandil_Guile", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.14),
                            ("pAmandil_Guile", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Attune the Palantír subtly to your Ring-craft so every Seeing-stone borne east by Elendil's house answers your gaze.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.05, "Craft_Sorcery", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.00, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "You trace a hair-thin resonance across the crystal lattice without clouding its surface. Ages hence, when Elendil's heirs gaze into their heirloom globes at Minas Ithil or Orthanc, they will find your unblinking will already waiting inside the glass.",
                        "next": "enc_259",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pElendil_Anchor", 0.14),
                            ("p2Elendil_Sauron_Anchor", 0.12),
                        ],
                    },
                    {
                        "text": "Your subtle dark harmonic tuning leaves an almost imperceptible copper chill buried inside the orb's starlit heart. Amandil's faithful watchmen later wonder uneasily why the crystal feels faintly feverish whenever storm-clouds mass above the Eastern Sea toward Mordor.",
                        "next": "enc_259",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("pAmandil_Guile", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Binding yourself subtly to ancient Fëanorian glass extends your sovereign sight across whole seas and mortal continents, yet fastens one more delicate thread of your fëa into physical artefacts you can ill afford to see turned against you.",
                        "next": "enc_259",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # -----------------------------------------------------------------------
    # 12. page_secret_12 -> enc_274 (3 options; Opt 2 gated)
    # -----------------------------------------------------------------------
    {
        "id": "page_secret_12",
        "title": "The Voice of Morgoth's Ring in the Stone",
        "acceptability": make_metric_gate(
            "Morgoth_Echo", 0.25, "Ring_Anchor", 0.25, 1.00,
        ),
        "prose": (
            "Far beneath the molten throat of Orodruin, deeper even than Sammath Naur where you "
            "forged the One Ring, you stand upon black magma-ribs older than the Sun while the "
            "Last Alliance's banners close across Gorgoroth above. Stripped of fair form forever "
            "since Númenor's drowning, you feel something vast, mineral, and orphaned beating "
            "through the bedrock beneath your iron boots. Long ago Melkor poured his godlike "
            "strength into the very matter of Arda Marred — turning the entire earth into "
            "Morgoth's Ring. Now that he lies thrust beyond the Door of Night, that immense "
            "sleeping power lingers inside iron, gold, and volcanic marrow, humming in deep "
            "sympathy with the burning circle on your hand. One sovereign invocation could drink "
            "directly from Arda's dark bone — at the peril of dissolving Mairon's last mind "
            "into Morgoth's abyss."
        ),
        "options": [
            {
                "text": "Channel the Morgoth-vein strictly through cool Aulëan equations to fortify your Ring without yielding to nihilism.",
                "reactions": [
                    {
                        "text": "You draw the subterranean tremor through crisp Aulëan geometric conduits until the roaring magma settles into a steady, terrifying pulse beneath Barad-dûr's deepest roots. You have tapped Morgoth's Ring without surrendering your sovereign mind to Morgoth's blind despair.",
                        "next": "enc_274",
                        "des": ("Order_Chaos", 0.50, "Ring_Anchor", 0.45, 0.12, ("Morgoth_Echo", 0.25, -0.35)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pElendil_Terror", -0.12),
                        ],
                    },
                    {
                        "text": "Forged gold and molten basalt ring in grim unison far beneath Orodruin; out across the ash-choked siege-plain your captains and Nine Ringwraiths feel sudden tireless iron enter their limbs as Elendil and Gil-galad press relentlessly toward the upper slopes.",
                        "next": "enc_274",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.45, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.14),
                            ("p2Khamul_Elendil_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "The mineral coupling holds cleanly beneath your iron boots yet leaves your blackened fingers aching with cold volcanic grit — stark proof that even disciplined power drawn from Arda Marred binds its master tighter to broken, perishable matter.",
                        "next": "enc_274",
                        "des": ("Craft_Sorcery", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Open your darkened spirit wide to the Void's echo in the rock, drinking directly from the Elder Dark.",
                "reactions": [
                    {
                        "text": "Black volcanic flame crowns Orodruin's shattered peak and blots out every star from Gorgoroth to the distant Anduin. You ascend out of the roaring magma-fissure no longer merely Angband's surviving heir, but the burning incarnation of Arda's ancient wound.",
                        "next": "enc_274",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Order_Chaos", -0.12),
                            ("pElendil_Terror", -0.14),
                            ("pAule_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "The abyssal bedrock whispers that paved highways and clean symmetry are mere fragile dust — only breaking the proud banners of Elves and Dúnedain endures. Your One Ring burns white-hot against your scorched gauntlet as you climb toward battle.",
                        "next": "enc_274",
                        "des": ("Domination_Mercy", 0.45, "Craft_Sorcery", -0.40, 0.06, ("Order_Chaos", -0.20, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("Domination_Mercy", 0.14),
                            ("pElendil_Terror", -0.12),
                            ("Order_Chaos", -0.10),
                        ],
                    },
                    {
                        "text": "Even at the blazing rim of abyssal fury, a razor-cold sliver of your ancient memory recalls Glaurung's confession of how recklessly Melkor spent himself into dead volcanic rock — steadying your iron grip before fire swallows your sovereign reason.",
                        "next": "enc_274",
                        "des": ("p2Glaurung_Melkor_Sauron", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Glaurung_Melkor_Sauron", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weld the deep vent shut with obsidian wards, refusing to let Morgoth's buried ghost dictate your final reckoning.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.10, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.15, "Ring_Anchor", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "You seal the abyssal fissure beneath welded black basalt and step cleanly back into the roaring furnace-glow of Sammath Naur. Whatever verdict waits upon the smoking scree above, it will be Sauron's own sovereign reckoning — never Morgoth's.",
                        "next": "enc_274",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.45, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.14),
                            ("Morgoth_Echo", -0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pMelkor_Fealty", 0.12),
                        ],
                    },
                    {
                        "text": "Turning your back cleanly on the Void clears your strategic eye: you climb upward toward Barad-dûr's high obsidian war-chamber ready to outthink Gil-galad and Elendil with cold geometric precision rather than drowning all Gorgoroth in mindless volcanic ash.",
                        "next": "enc_274",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pElendil_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "The sealed obsidian fissure groans once beneath your boots and falls wholly quiet; a stark, austere dignity settles across your darkened iron armor as you lift your great black mace to meet the High Kings of the West.",
                        "next": "enc_274",
                        "des": ("Craft_Sorcery", 0.45, "pAule_Craft", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Craft", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_19_encounters(start_index: int = 276) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_19_secrets",
        specs=SPOOL_19_SPECS,
        start_creation_index=start_index,
        act_num=19,
    )
