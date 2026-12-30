#!/usr/bin/env python3
"""Spool 13 · Act XIII · Ost-in-Edhil, Celebrimbor & The Great Rings (enc_185 .. enc_200).
3-lane braided diamond DAG (depth 7, 16 scenes, 100% reachable from enc_185,
with Secret Chord on enc_191 -> page_secret_10)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_13_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_185",
        "title": "The Holly-Boughs of Ost-in-Edhil",
        "acceptability": True,
        "prose": (
            "Turned from Lindon's grey havens by Gil-galad's cold courtesy, you cross the Glanduin "
            "at autumn dusk into Eregion, the land of holly. Ahead rise the pale domes and silver "
            "spires of Ost-in-Edhil beneath the snow-crowned tridents of Caradhras, Celebdil, and "
            "Fanuidhol. Here the air tastes of quenched mithril, cedar-charcoal, and tireless ambition. "
            "From the vaulted doors of the great foundry steps Celebrimbor, grandson of Fëanor, wiping "
            "bright filings from slender hands that ache to rival Valinor on mortal earth. Behind him "
            "along the high terrace, Galadriel watches through silver-veined holly-leaves with eyes "
            "that still remember the light of the Two Trees. Wearing the luminous guise of Annatar, "
            "Lord of Gifts, you choose where to set your first foot inside Eregion."
        ),
        "options": [
            {
                "text": "Walk directly to Celebrimbor's foundry porch, praising his mithril filigree and naming yourself a fellow pupil of Aulë's distant halls.",
                "reactions": [
                    {
                        "text": "Celebrimbor's reserved face warms like tempered gold when you name three archaic quenching ratios remembered only from Tirion's smithies. Ignoring Galadriel's distant stillness on the terrace, he clasps both your forearms and draws you past the holly-carved lintel into the glowing heart of Ost-in-Edhil's guild-hall.",
                        "next": "enc_186",
                        "des": ("Craft_Sorcery", 0.50, "pCelebrimbor_Craft", 0.40, 0.16),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("FairForm_Terror", 0.08),
                            ("pGaladriel_Guile", 0.06),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your luminous voice rings clean as struck silver across the courtyard, dazzling the younger smiths around the crucible. Celebrimbor bows with eager reverence, already seeing in Annatar the teacher who might lift his grandfather's clouded craft beyond grief, while Galadriel narrows her starlit gaze from above.",
                        "next": "enc_186",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.35, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Autonomy_Fealty", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Your praise of Fëanor's unyielding fire stirs an uneasy hush among the elders beside the porch. Before Celebrimbor can usher you indoors, Galadriel descends the marble steps herself, insisting that every emissary from the West drink spring-water in her high garden before touching Eregion's anvils.",
                        "next": "enc_187",
                        "des": ("pGaladriel_Guile", 0.45, "Morgoth_Echo", 0.40, -0.04, ("Guile_Candor", 0.15, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGaladriel_Guile", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("p2Cel_Galadriel_Sauron", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Climb the white stairs to Galadriel and Celeborn's terrace first, offering open homage before speaking a single word to the smiths.",
                "reactions": [
                    {
                        "text": "You bow with serene grace beneath the holly-arbors, speaking tenderly of Arda's fading leaf and of Ulmo's grieving seas. Celeborn softens at your courteous restraint, yet Galadriel's silver eyes weigh every syllable like suspect coin, inviting you deeper into her private pavilion for a far sharper reckoning.",
                        "next": "enc_187",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.16),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pGaladriel_Guile", -0.08),
                            ("p2Cel_Galadriel_Sauron", -0.06),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Refusing to flinch beneath the memory of Laurelin in her gaze, you confess openly that Middle-earth grows grey without the Valar's care. Galadriel acknowledges your candor with a cool incline of her golden head, yet keeps you beside her silver basin to test whether light or pride drives your errand.",
                        "next": "enc_187",
                        "des": ("Domination_Mercy", -0.45, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", -0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("pGaladriel_Guile", -0.06),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Galadriel receives your bow with icily measured words and redirects your steps toward the eastern trade-gates, bidding you inspect the Dwarf-built causeway along the Sirannon while she sends swift messengers to Lindon. You turn east smiling, already curious about the mountain-smiths beyond the cliff.",
                        "next": "enc_188",
                        "des": ("Autonomy_Fealty", 0.45, "pElendil_Terror", -0.35, -0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Craft_Sorcery", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Follow the heavy mithril-wains east toward the Sirannon cliffs first, measuring the mountain trade between Eregion and Khazad-dûm.",
                "reactions": [
                    {
                        "text": "Along the mist-wet stair beneath the red holly-groves, you watch broad-shouldered Dwarves haul ingots of true-silver straight from the Mines of Moria. Their craftsmanship smells of deep roots and Aulë's ancient fire — a second anvil beside Eregion's that no wise architect could leave unstudied.",
                        "next": "enc_188",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.16),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", -0.06),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Walking hooded among the wain-drivers and stonecutters, you tally every mule-load of ore, every waterwheel along the Sirannon, and every guard-post above the cliff. By the time Celebrimbor rides east to meet Narvi, you already know Eregion's pulse better than its own captains.",
                        "next": "enc_188",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.35, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pCelebrimbor_Fair", -0.06),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Word of a tall, white-cloaked stranger inspecting the eastern mithril carts reaches the smithies before noon. Celebrimbor himself hurries out to overtake you on the bridge, too eager for Valinor's forgotten metallurgy to let you linger outside the Gwaith-i-Mírdain's workshops another hour.",
                        "next": "enc_186",
                        "des": ("pCelebrimbor_Craft", 0.45, "FairForm_Terror", 0.35, -0.04, ("Craft_Sorcery", 0.20, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", -0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unveil a palm-sized silver astrolabe wrought in Valinor's oldest measure, letting pure beauty answer every unvoiced doubt in the square.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.35, "FairForm_Terror", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.35, "Order_Chaos", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "Rings of gossamer mithril revolve silently above your bare palm, chiming in forgotten proportions that make Celebrimbor catch his breath. Forgetful of protocol, he clears his finest bench on the spot and begs you to teach the Mírdain how metal may hold starlight without dimming.",
                        "next": "enc_186",
                        "des": ("Craft_Sorcery", 0.50, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("pCelebrimbor_Fair", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Even as the square sighs in wonder, Galadriel notices that the astrolabe's tiny inner gear turns against the sun rather than with it. She beckons you quietly up toward her silver basin, determined to learn what mind hides inside such immaculate, chilling precision.",
                        "next": "enc_187",
                        "des": ("pGaladriel_Guile", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "A visiting Dwarf-master from Narvi's delegation pushes forward through the crowd, running a calloused thumb over the bevel-teeth with gruff delight. Declaring that only one trained near Mahal's own hearth could cut such true angles, he invites you east to inspect the West-gate stonework.",
                        "next": "enc_188",
                        "des": ("Order_Chaos", 0.45, "pAule_Craft", 0.40, 0.04, ("Ring_Anchor", 0.0, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pAule_Craft", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Ring_Anchor", -0.06),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_186",
        "title": "Founding the Gwaith-i-Mírdain",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Beneath the crystal skylights of Ost-in-Edhil, Celebrimbor gathers the finest jewel-smiths "
            "of the Noldor into a single sworn brotherhood: the Gwaith-i-Mírdain. Slate tables groan "
            "under silver wire, amethyst dust, and blueprints drawn in bright chalk. These Elves do "
            "not crave slaughter or iron chains; they grieve the slow rust of Middle-earth, longing "
            "to keep every blossom, song, and terraced city as stainless as Eldamar across the Sundering "
            "Seas. Standing at the head of their draughting hall as Annatar, you feel an unexpected "
            "surge of ancient joy — for here at last are pupils worthy of Aulë's discipline, eager "
            "to shape a world where nothing is wasted."
        ),
        "options": [
            {
                "text": "Organize the Mírdain into disciplined ateliers with shared weights, pure alloys, and strict apprentices' oaths — turning passion into high craft.",
                "reactions": [
                    {
                        "text": "Under your calm authority, scattered rivalries vanish into humming order. Celebrimbor's eyes shine as furnaces draw cleaner draughts and flawed castings halve within a season; soon the smiths whisper that Ost-in-Edhil needs no timid elders when Annatar and Celebrimbor hold the compass.",
                        "next": "enc_189",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "By codifying every furnace-table under your own seal, you quietly bind the guild's daily pride to your presence. Celebrimbor welcomes the structure as generous brotherhood, scarcely noticing how swiftly the younger Mírdain begin bypassing Galadriel's household to bring their disputes straight to your bench.",
                        "next": "enc_189",
                        "des": ("Domination_Mercy", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "So swiftly does your shared workshop refine raw mithril that the guild skips years of slow trial and casts its first pale, unadorned test-bands before winter. Celebrimbor holds one up to the skylight in trembling wonder, unaware how warmly the plain circlet answers your pulse.",
                        "next": "enc_191",
                        "des": ("Ring_Anchor", 0.45, "pCelebrimbor_Craft", 0.40, 0.02, ("Order_Chaos", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Autonomy_Fealty", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Turn the brotherhood straight toward living geometry, showing Celebrimbor how a closed metal hoop can cradle memory and arrest decay.",
                "reactions": [
                    {
                        "text": "You bend a strip of beaten electrum into a seamless circle and whisper a single Aulëan cadence over the quench-bath. A frost-bitten holly sprig passed through the hoop stays dewy until dawn; the whole hall falls dead silent, beholding the first seed of the Rings of Power.",
                        "next": "enc_191",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.14),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("pFeanor_Craft", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Celebrimbor pores over your circular equations late into the starlit night, sketching dozens of experimental lesser bands. For a rare hour, you feel neither malice nor mockery — only the clean, piercing exhilaration of an old master who has finally found an equal mind.",
                        "next": "enc_191",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pAule_Mercy", -0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "News of a hoop that holds back winter spreads like wildfire across Ost-in-Edhil's terraces. The jewel-smiths grow feverish, declaring that Eregion should govern its own destiny free of Lindon's caution, and gather in fierce council around Celebrimbor's high dais.",
                        "next": "enc_189",
                        "des": ("Autonomy_Fealty", 0.45, "pFeanor_Craft", 0.40, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pGaladriel_Guile", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Encourage the smiths to question Galadriel's restraint, lamenting softly that noble caution has left Middle-earth bare while Valinor shines afar.",
                "reactions": [
                    {
                        "text": "Your gentle sorrow cuts far deeper than anger ever could. Within a year, Galadriel finds her warnings answered with polite, unyielding smiles in the Guildhall; realizing Ost-in-Edhil's heart has turned toward Annatar's furnaces, she begins preparing her household for the dark crossing beneath Moria.",
                        "next": "enc_190",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.35, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pGaladriel_Guile", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("pMelian_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "Celebrimbor defends his kinswoman's honor at first, yet cannot conceal his hurt when she dismisses his bright designs as perilous pride. Day by day the rift widens cleanly along the seam you measured, leaving Galadriel isolated in her white tower above the Sirannon.",
                        "next": "enc_190",
                        "des": ("p2Galadriel_Cel_Sauron", 0.45, "Domination_Mercy", 0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("p2Galadriel_Cel_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("pGaladriel_Guile", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Rather than merely grieving, the fiery apprentices of Fëanor's lineage demand a formal charter putting the Gwaith-i-Mírdain above the old princely council. You bow modestly in the rear gallery while Celebrimbor steps forward to claim leadership of the city's craft.",
                        "next": "enc_189",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.40, 0.02),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", -0.08),
                            ("pCelebrimbor_Craft", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Invite Celebrimbor to swear an unspoken covenant of pure making, sharing Aulë's deepest fire-harmonics without keeping a single ledger back.",
                "vis": make_metric_gate("Craft_Sorcery", 0.20, "FairForm_Terror", 0.20, 1.25),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.55, "Order_Chaos", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "For an astonishing season you withhold almost nothing, pouring forth the forgotten symmetries of the Lamps and the Pillars of stone. Celebrimbor's reverence becomes absolute — and even Galadriel, hearing the pure chord ring from the foundry, pauses in bewildered uncertainty before turning east.",
                        "next": "enc_191",
                        "des": ("Craft_Sorcery", 0.50, "Domination_Mercy", -0.45, 0.10, ("FairForm_Terror", 0.25, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Domination_Mercy", -0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pAule_Craft", 0.10),
                            ("Guile_Candor", -0.10),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "Your apparent candor disarms every elder in the guild except Galadriel, who withdraws quietly from the council-chamber rather than fight a spell built out of truth itself. Celebrimbor stands unchallenged at the helm of Ost-in-Edhil, his gratitude braided tightly to your hand.",
                        "next": "enc_190",
                        "des": ("FairForm_Terror", 0.45, "pCelebrimbor_Fair", 0.45, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pGaladriel_Guile", -0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Even open instruction changes the balance of Ost-in-Edhil irrevocably: once the smiths taste true Ainurin proportion, no caution from Lindon can hold them back. They rally fiercely behind Celebrimbor's new guild banner, eager to remake Eregion into a second Tirion.",
                        "next": "enc_189",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.02),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pElendil_Terror", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_187",
        "title": "Galadriel's Silver Mirror and Cold Scrutiny",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "In a high terraced courtyard walled with white stone and dark holly, Galadriel pours cold "
            "Sirannon water into a wide silver basin. No other Elf left in Middle-earth unsettles you "
            "so sharply: she walked beneath Laurelin before the Darkening, studied beside Melian in "
            "Doriath's girdled woods, and wears ambition coiled under crystalline restraint. As the "
            "water stills, reflecting starlight and your immaculate Annatar brow, she asks a single "
            "quiet question: if Aulë truly sent you eastward to heal Middle-earth, why did neither "
            "Manwë's eagles nor Lindon's ships bear your name? Her mind presses gently against the "
            "outermost veil of your fëa."
        ),
        "options": [
            {
                "text": "Meet her gaze with unhurried sorrow, presenting yourself as a humble penitent of Aulë who chose quiet labor over Manwë's pomp.",
                "reactions": [
                    {
                        "text": "Your voice carries the exact cadence of Melian's lost gardens — sorrowful, measured, stripped of boast. Galadriel cannot break your silver mask, yet the water in her basin trembles faintly as if a distant storm rolled below Gorgoroth; knowing she cannot prove her dread to Celebrimbor, she prepares to depart.",
                        "next": "enc_190",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.40, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("pMelian_Fair", -0.06),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "She probes the calm outer shell of your thought and finds genuine grief for Arda's ruin mixed into your craft — a half-truth far harder to pierce than a lie. Still unconvinced, Galadriel turns back toward the eastern peaks, choosing Lórinand's watch over endless quarrel in Ost-in-Edhil.",
                        "next": "enc_190",
                        "des": ("Domination_Mercy", -0.45, "Order_Chaos", 0.40, 0.08, ("pGaladriel_Guile", 0.20, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pGaladriel_Guile", -0.08),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "When Galadriel voices her doubts before the courtyard attendants, Celebrimbor's loyal smiths bristle at what sounds like royal jealousy. You lower your eyes with injured dignity while the murmurs in the gallery turn sharply in your favor.",
                        "next": "enc_189",
                        "des": ("pCelebrimbor_Fair", 0.45, "p2Cel_Galadriel_Sauron", -0.35, 0.02),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pCelebrimbor_Fair", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.12),
                            ("Guile_Candor", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Turn the question gently back upon her own pride, reminding her that she too refused the Valar's pardon to build a realm of her own.",
                "reactions": [
                    {
                        "text": "For half a heartbeat, a fierce golden spark flashes across Galadriel's face — proof that your blade found real bone beneath her majesty. She answers coldly that wanting a fair land is not the same as wanting chains, yet your subtle retort emboldens the Mírdain to challenge her sway.",
                        "next": "enc_189",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The courtyard falls razor-still as two towering wills measure one another across a span of clear water. Galadriel recognizes too much of Fëanor's hunger — and something far older — inside your symmetry; your duel of courtesies splits Ost-in-Edhil cleanly into guild and court.",
                        "next": "enc_189",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Galadriel neither raises her voice nor wastes steel on an unmasked guest. Lifting her silver ewer, she pours the basin empty onto the flagstones and tells you softly that she will remember your shadow when the holly-trees of Eregion burn — before turning her household toward Moria's gates.",
                        "next": "enc_190",
                        "des": ("pGaladriel_Guile", 0.45, "FairForm_Terror", -0.35, 0.02),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pGaladriel_Guile", 0.14),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelian_Order", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Lay a plain, unworked silver wire across the basin's rim and ask her to judge the craft by its fruit rather than its heraldry.",
                "reactions": [
                    {
                        "text": "Galadriel refuses to touch the wire, yet cannot deny that it hums with clean Aulëan proportion free of Beleriand's foul necromancy. Leaving her beside the mirror in brooding silence, you walk back down to the foundries where Celebrimbor's apprentices are already heating molds for the first lesser rings.",
                        "next": "enc_191",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "The silver strand rings against the basin like a distant bell from Aman. Galadriel senses no blood-sorcery in the metal, only a frightening hunger to pin fleeting life into unchanging geometry — and while she hesitates, Celebrimbor carries the wire straight to his crucibles.",
                        "next": "enc_191",
                        "des": ("Ring_Anchor", 0.45, "pCelebrimbor_Craft", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Watching the silver thread reflect starlight upon her troubled water, Galadriel concludes that words cannot break the spell you have woven over Celebrimbor's heart. She bids you go to your furnaces, while silently sending couriers toward Khazad-dûm to open the road to Lórinand.",
                        "next": "enc_190",
                        "des": ("pGaladriel_Guile", 0.45, "FairForm_Terror", 0.35, 0.02, ("Craft_Sorcery", 0.10, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pGaladriel_Guile", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Ring_Anchor", 0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Veil your fëa behind a flawless mirror of her own longing, letting her glimpse only the unfallen beauty she wishes to preserve.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.25, "FairForm_Terror", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("pGaladriel_Guile", "Less Than or Equal To", 0.70, "Order_Chaos", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "Your mind turns smooth as polished obsidian reflecting starlight: when Galadriel reaches inward, she meets only the noble ache of an exile who wants autumn never to wither. Shaken by how closely your mirror resembles her own heart, she pulls back and leaves Ost-in-Edhil's council to you.",
                        "next": "enc_190",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pGaladriel_Guile", -0.10),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("Domination_Mercy", 0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "The mirrored stillness holds just long enough to convince Celeborn and Celebrimbor's attendants that Galadriel's sharp suspicion is baseless shadow-chasing born of old First Age grief. Within months, the guild votes quietly to place every great workshop under Celebrimbor's sole charter.",
                        "next": "enc_189",
                        "des": ("pCelebrimbor_Fair", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pCelebrimbor_Fair", 0.12),
                            ("Order_Chaos", -0.06),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Even as you project that shining stillness, an involuntary tremor of ancient longing slips through — for once you are not wholly pretending. Galadriel catches the bittersweet flicker and lets you pass down to the silver crucibles with a look closer to pity than hatred.",
                        "next": "enc_191",
                        "des": ("Domination_Mercy", -0.45, "Craft_Sorcery", 0.40, 0.04, ("Morgoth_Echo", -0.15, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelian_Fair", 0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_188",
        "title": "Narvi and the West-Gate of Khazad-dûm",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Where the bright waters of the Sirannon drop past gray stair-cliffs beneath twin ancient "
            "holly-trees, the sheer rock-face of the Misty Mountains opens into the West-gate of "
            "Khazad-dûm. Here Celebrimbor stands shoulder to shoulder with Narvi, greatest of Durin's "
            "craft-masters, setting fine silver threads of ithildin into smooth black doors that will "
            "answer only starlight, moonlight, and the spoken password of friendship. Watching from the "
            "shadow of the cliff-road, you marvel with a cold, sharp pang: never since the Spring of "
            "Arda have Elves and Dwarves worked in such unguarded harmony. Every stone smells of Aulë's "
            "stubborn children — and of mithril rich enough to arm an age."
        ),
        "options": [
            {
                "text": "Step forward to assist Celebrimbor with the ithildin inlay, studying how mithril drinks faint starlight and holds a spoken command.",
                "reactions": [
                    {
                        "text": "Narvi grunts in grudging praise as your steady stylus joins Celebrimbor's curved Tengwar cleanly into the stone groove. Beneath your fingertips, the mithril alloy sings with astonishing obedience — proving that star-metal can store a verbal key across centuries, a secret you carry straight to the ring-foundries.",
                        "next": "enc_191",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.40, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("pAule_Craft", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Working quietly beside Elf and Dwarf beneath the holly-trees, you recall the cavern where Aulë once raised his hammer over the Seven Fathers. Their stubborn density warms your craftsman's heart even as your strategist's eye measures how hard it will be to bend Durin's Folk through metal alone.",
                        "next": "enc_191",
                        "des": ("Order_Chaos", 0.45, "pAule_Craft", 0.40, 0.08, ("Domination_Mercy", -0.10, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Narvi's sharp mountain eyes catch the cold hunger flickering behind your bright smile when you touch the door's threshold. Saying nothing before Celebrimbor, the Dwarf later grants Galadriel's emissaries quiet safe-passage through Khazad-dûm's eastern halls.",
                        "next": "enc_190",
                        "des": ("Guile_Candor", 0.45, "pGaladriel_Guile", 0.35, 0.02),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Map the hidden approaches and dwarf-roads behind the Doors of Durin, watching which lords of Eregion maintain secret ties beyond the peaks.",
                "reactions": [
                    {
                        "text": "From the high scree above the holly-trees, you observe Galadriel's white-cloaked envoys trading silver tokens with Durin's gate-wardens. At once you grasp her fallback design: if Ost-in-Edhil slips from her hand, she means to pass clean through Moria's dark vault to Lórinand.",
                        "next": "enc_190",
                        "des": ("Guile_Candor", 0.50, "pGaladriel_Guile", 0.40, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pGaladriel_Guile", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "You memorize every switchback, aqueduct, and echo-chamber outside the West-gate, noting how easily an iron host from the south could bottle the Sirannon valley if friendship ever turned to war. Meanwhile Galadriel's couriers slip eastward through the dark.",
                        "next": "enc_190",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Returning to Ost-in-Edhil with careful tallies of Khazad-dûm's silver output, you whisper to Celebrimbor's eager circle that Eregion's guild already outshines every royal house from Lindon to the Misty Mountains, stirring quiet rebellion against cautious oversight.",
                        "next": "enc_189",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Guile_Candor", 0.08),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Offer Narvi and Celebrimbor a joint forge-blessing in Aulë's archaic tongue, testing whether Khazad-dûm's kings will welcome Annatar's gifts too.",
                "vis": make_metric_gate("Craft_Sorcery", 0.15, "Order_Chaos", 0.15, 1.30),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.45, "Morgoth_Echo", "Less Than or Equal To", 0.65),
                "reactions": [
                    {
                        "text": "Narvi's weathered face softens with deep reverence at the forgotten Khuzdul-root resonance hidden inside your blessing. Celebrimbor looks upon you almost as a kinsman of Mahal himself, returning to Ost-in-Edhil ready to sweep aside every doubting voice in the city council.",
                        "next": "enc_189",
                        "des": ("FairForm_Terror", 0.50, "pAule_Craft", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pAule_Craft", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Morgoth_Echo", -0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "The Doors of Durin chime faintly as your cadence settles into the freshly set ithildin, lighting the emblem of the anvil and crown in pale silver fire. Impressed beyond measure, Narvi promises Durin's finest mithril exclusively to Celebrimbor's new experimental ring-furnaces.",
                        "next": "enc_191",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.40, 0.08, ("pAule_Craft", 0.30, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Though Narvi bows politely, the elder Dwarf refuses to invite any stranger past the inner bridge without King Durin's own seal. You smile warmly while filing away the stubborn stone-pride of the Dwarves — and turn back toward Galadriel's restless departure.",
                        "next": "enc_190",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pAule_Mercy", 0.06),
                            ("Order_Chaos", 0.06),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_189",
        "title": "The Quiet Coup of the Mírdain",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "By the middle of the fourteenth century, Ost-in-Edhil speaks with two voices no longer. "
            "In the vaulted Hall of the Mírdain, bright lamps hang over seventy drafting benches where "
            "the brightest smiths of the Noldor look to Celebrimbor — and behind his shoulder, to "
            "Annatar — as the true sovereigns of Eregion. Galadriel and Celeborn still hold title "
            "in the terraced gardens, yet their warnings from Lindon sound timid beside the wonders "
            "pouring from your crucibles. Tonight the senior jewel-smiths wait for your counsel before "
            "drafting their final charter: how sharply should the guild sever itself from the old "
            "princely caution of the First Age?"
        ),
        "options": [
            {
                "text": "Counsel graceful deference in speech while quietly placing every furnace, ore-ledger, and secret treatise under Celebrimbor's exclusive guild seal.",
                "reactions": [
                    {
                        "text": "Not a single sword is drawn, nor one harsh proclamation nailed to the doors — yet by dawn the old court holds only hollow titles while the Mírdain command the entire city's craft. Celebrimbor praises your political gentleness as you begin drafting the alloy-laws of the Unseen.",
                        "next": "enc_192",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("Domination_Mercy", 0.06),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your velvet charter wins unanimous assent across the seventy benches. Galadriel recognizes the bloodless coup instantly and withdraws without giving you the scandal of an open quarrel, leaving the foundries clear for your grand harmonic instruction.",
                        "next": "enc_192",
                        "des": ("FairForm_Terror", 0.45, "pCelebrimbor_Craft", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Emboldened by their unchecked mandate, Celebrimbor's senior apprentices ignite the twin silver-bellows that very week, eager to cast the first great circlets designed to hold mortal and elven memory steady against time's grey rust before winter closes the mountain passes.",
                        "next": "enc_193",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.02, ("Order_Chaos", 0.15, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", -0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Urge Celebrimbor to claim Fëanor's unyielding boldness openly, telling the guild that timid kings have delayed Middle-earth's healing too long.",
                "reactions": [
                    {
                        "text": "A wild, bright pride blazes across the hall as Celebrimbor invokes his grandfather's peerless skill without his oath of blood. The smiths roar their acclamation and surge straight toward the silver foundries to lay down the molds of the Nine.",
                        "next": "enc_193",
                        "des": ("Autonomy_Fealty", 0.50, "pFeanor_Craft", 0.40, 0.14),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pFeanor_Craft", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("Order_Chaos", -0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Your fiery words snap the last fragile bridge between Ost-in-Edhil and Gil-galad's cautious captains in Lindon. Celebrimbor steps into full command of the city with trembling resolve, leaning more heavily than ever upon Annatar's steady, commanding counsel.",
                        "next": "enc_193",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", -0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "The guild's bold proclamation echoes eastward through the holly-glens to Khazad-dûm's deep trade-halls, where Durin's envoys applaud the smiths' fierce independence and send wains of red gold and bright copper down from Redhorn for the heavier furnaces.",
                        "next": "enc_194",
                        "des": ("Craft_Sorcery", 0.45, "pAule_Craft", 0.40, 0.02),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("pElendil_Anchor", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Anchor the charter to Khazad-dûm's trade alliance rather than Noldorin politics, elevating heavy ore-craft and enduring stone-gold over courtly debate.",
                "reactions": [
                    {
                        "text": "By binding Eregion's prosperity directly to Durin's mines, you disarm courtly factions with practical wealth. Red gold, bright copper, and deep hearth-gems flow down the Sirannon road, preparing the heavy crucibles where seven mountain-forged rings will soon be poured.",
                        "next": "enc_194",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.45, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.12),
                            ("pAule_Craft", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Celeborn grudgingly concedes that the trade charter enriches every mason and merchant in the valley, even as Galadriel's influence wanes. Beneath the bustle of ore-wains and assay scales, you quietly test heavier binding-alloys meant for stubborn wills.",
                        "next": "enc_194",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "With raw mountain alloys secured in abundance, Celebrimbor insists on pausing before pouring great rings so you may first inscribe the formal mathematical tables of Seen and Unseen resonance upon the Guildhall's wide slate walls beneath clear winter lamplight.",
                        "next": "enc_192",
                        "des": ("pCelebrimbor_Craft", 0.45, "Order_Chaos", 0.35, 0.02, ("Craft_Sorcery", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Ring_Anchor", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Propose a shared oath of restraint between court and guild, tempering Celebrimbor's triumph so neither Lindon nor Lórinand takes alarm too soon.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.35, "Domination_Mercy", "Less Than or Equal To", 0.55),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.35, "pCelebrimbor_Fair", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "Celebrimbor gazes at you in deep gratitude, moved that the Lord of Gifts cares for civic harmony as dearly as metallurgy. The peace buys you a full century of unmolested teaching in the slate-walled chamber of the Unseen laws.",
                        "next": "enc_192",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.45, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pCelebrimbor_Fair", 0.12),
                            ("Ring_Anchor", -0.08),
                            ("Morgoth_Echo", -0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Even Celeborn nods approvingly at your courteous compromise beneath the holly-arches, easing the unspoken tension in the white streets while your secret inner workshops quietly spin fine silver wire for the Nine behind calm silken curtains.",
                        "next": "enc_193",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pGaladriel_Guile", -0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Autonomy_Fealty", -0.08),
                        ],
                    },
                    {
                        "text": "Under that serene concord, bearded Dwarf-smiths from Khazad-dûm and bright-eyed Noldor mingle freely across the outer stone courtyards, pouring heavy ingots of mountain-gold and red copper that will soon take enduring form as the Seven.",
                        "next": "enc_194",
                        "des": ("Craft_Sorcery", 0.45, "pAule_Craft", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pAule_Craft", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("Ring_Anchor", -0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_190",
        "title": "Galadriel's Passage Through the Mines of Moria",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Before winter snows seal the Redhorn Pass, Galadriel makes her quiet, irreversible choice. "
            "With her daughter Celebrían and a train of white-cloaked followers, she leaves Ost-in-Edhil "
            "behind and passes straight through the starlit Doors of Durin into the deep stone halls of "
            "Khazad-dûm, emerging beyond the Misty Mountains in the golden woods of Lórinand. Celeborn "
            "remains behind in Eregion's shadow, unwilling to enter the Dwarves' tunnels or abandon "
            "Celebrimbor entirely. Watching the pale column vanish beneath the holly-cliffs at twilight, "
            "you feel an immense pressure lift from your shoulders — yet also a cold sting, for the "
            "one mind in Middle-earth that saw through Annatar now watches from across the peaks."
        ),
        "options": [
            {
                "text": "Send a courteous farewell gift of silver holly-leaves to her escort, letting Ost-in-Edhil witness Annatar's magnanimity as she departs.",
                "reactions": [
                    {
                        "text": "Galadriel leaves your silver token untouched upon the threshold-stone outside the West-gate, yet Celebrimbor and his smiths are deeply moved by your grace. With the last sharp skeptic gone beyond the mountains, the Guildhall throws open its innermost slate-room for the alloy-laws of the Great Rings.",
                        "next": "enc_192",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.40, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even Celeborn accepts your measured courtesy without bitterness, easing the sorrow of his parting from Galadriel. Free from daily scrutiny, you settle beside Celebrimbor's drafting tables and lay bare the intricate grammar linking visible metal to the Unseen realm.",
                        "next": "enc_192",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pMelian_Fair", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "The dwarven gate-wardens who lift your discarded silver holly-bough off the threshold marvel at its cold, starlit perfection and bear word of Annatar's rare skill deep into Khazad-dûm, smoothing the mountain road for future commerce in red gold and hearth-gems.",
                        "next": "enc_194",
                        "des": ("Craft_Sorcery", 0.45, "pAule_Craft", 0.40, 0.02, ("FairForm_Terror", 0.20, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("pGaladriel_Guile", 0.06),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Seize the sudden stillness in Ost-in-Edhil at once, drawing Celebrimbor straight into the bright silver furnaces to begin the Nine.",
                "reactions": [
                    {
                        "text": "No sooner do the Doors of Durin shut behind Galadriel than the great bellows of Ost-in-Edhil roar through the night. Celebrimbor pours his whole grieving, incandescent soul into nine luminous silver molds, trusting Annatar's guiding hand at every quench.",
                        "next": "enc_193",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.40, 0.14),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("pKhamul_Anchor", 0.08),
                            ("Domination_Mercy", 0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Without Galadriel's cool voice in the gallery, Celebrimbor's caution dissolves into fevered brilliance. Nine slender circlets rise from the white charcoal like frozen starlight — each subtly shaped by your whisper to answer a higher chord.",
                        "next": "enc_193",
                        "des": ("Domination_Mercy", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Before lighting the nine crucibles, Celebrimbor begs you to record the pure principles on permanent stone so nothing may be marred by haste. You hide your impatience behind a radiant smile and chalk the first unseen harmonics.",
                        "next": "enc_192",
                        "des": ("Order_Chaos", 0.45, "pCelebrimbor_Craft", 0.40, 0.02),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch silent hill-watchers beyond the Misty Mountains to track where Galadriel settles, while planting quiet dread of eastern shadows in Khazad-dûm.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.25, "Autonomy_Fealty", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.45, "Domination_Mercy", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "Your swift couriers follow her golden banners down the Silverlode into Lórinand's mallorn-bordered vales, marking every ford of the Anduin. Meanwhile, uneasy rumors of waking Orc-clans make Durin's lords eager for sturdy hearth-rings that promise wealth and iron endurance.",
                        "next": "enc_194",
                        "des": ("Guile_Candor", 0.50, "Morgoth_Echo", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The mountain-roads tighten with quiet suspicion as Dwarf-guards double their lamps along the eastern stair. Returning to Ost-in-Edhil, you turn that mounting unease into urgency for the seven heavy rings forged from Redhorn's deep gold.",
                        "next": "enc_194",
                        "des": ("Domination_Mercy", 0.45, "Ring_Anchor", 0.40, 0.08, ("Morgoth_Echo", 0.15, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", -0.06),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel's own scouts catch one of your hill-watchers near the Dimrill Dale and send him back untouched with a bare golden leaf pinned to his cloak — a silent warning that speeds your hand over the silver crucibles of the Nine.",
                        "next": "enc_193",
                        "des": ("pGaladriel_Guile", 0.45, "Autonomy_Fealty", 0.40, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGaladriel_Guile", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Guile_Candor", -0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_191",
        "title": "The First Essay-Rings in the Silver Foundries",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Ring_Anchor", "Greater Than or Equal To", -0.95),
        "prose": (
            "After long decades of study, the first essay-rings slide gleaming off Ost-in-Edhil's "
            "mandrels: plain, gemless circlets of white silver and pale gold, unadorned as raindrops "
            "yet humming with quiet power. When an apprentice slips one upon his thumb, his shadow "
            "thins toward the Unseen world and the winter draft beside the window dies into warm "
            "summer stillness. Celebrimbor laughs aloud in pure Noldorin delight, calling these mere "
            "sketches before the great works begin. Yet as you roll one cool silver band across your "
            "knuckles, you feel the unmistakable shudder of matter surrendering to spirit — the hinge "
            "upon which an entire Age can be turned."
        ),
        "options": [
            {
                "text": "Halt further casting until you codify the exact unseen resonance of every essay-ring into formal alloy-laws on the guild's slate tablets.",
                "reactions": [
                    {
                        "text": "Patient as Aulë's oldest apprentice, you chart how silver amplifies memory, gold anchors will, and mithril conducts starlight without tarnish. Celebrimbor copies every theorem with shining devotion — never noticing the tiny, symmetrical notch you leave open at the root of the third equation.",
                        "next": "enc_192",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Each essay-ring reveals a subtle flaw when worn too long: mortal spirits would fray like thin silk unless anchored by a sovereign chord. You record the flaw calmly in bright chalk, disguising the future backdoor as a stabilizing ballast of pure architecture.",
                        "next": "enc_192",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Seeing how swiftly the plain silver rings bend light and grief, Celebrimbor cannot wait for dry tables alone; he begins drawing the graceful star-settings that will crown the Nine before your chalk dust has even dried.",
                        "next": "enc_193",
                        "des": ("pCelebrimbor_Craft", 0.45, "FairForm_Terror", 0.35, 0.02, ("Craft_Sorcery", 0.25, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", -0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Press immediately beyond the plain bands into ornate silver rings of command, channeling the guild's sudden euphoria into the Nine.",
                "reactions": [
                    {
                        "text": "You whisper that plain silver is only a flute-note, whereas nine harmonized rings could steady kingdoms against fading and sorrow alike. Celebrimbor's eyes blaze with Fëanorian splendor as the furnaces roar white-hot to receive the first nine great molds.",
                        "next": "enc_193",
                        "des": ("Ring_Anchor", 0.50, "FairForm_Terror", 0.40, 0.14),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("Order_Chaos", -0.06),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Slipping an essay-ring onto your own finger for one hidden breath, you feel the apprentice's dim thoughts across the workshop like moths around a lantern. Intoxicated by that effortless tether, you steer the Mírdain straight into casting nine slender bands meant for proud mortal kings.",
                        "next": "enc_193",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "When two delicate silver bands crack cleanly under the heightened bellows-fire, you blame soft lowland alloy rather than haste and send swiftly for heavier mountain-gold from Khazad-dûm — pivoting the twin furnaces toward the seven thicker, deep-set castings.",
                        "next": "enc_194",
                        "des": ("Craft_Sorcery", 0.45, "pAule_Craft", 0.40, 0.02),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", -0.08),
                            ("pAule_Craft", 0.08),
                            ("Ring_Anchor", -0.08),
                            ("Guile_Candor", 0.06),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Test the lesser bands against dense copper and mountain-gold, probing how deep-earth alloys resist fading and stubborn wills.",
                "reactions": [
                    {
                        "text": "Quenched in red mineral brine from the Misty Mountains, the heavier gold essay-ring neither dims nor warms under an Elven palm — instead it throbs with an iron hunger for buried veins and vaulted stone. You smile coldly and lay out seven deep-set molds.",
                        "next": "enc_194",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.45, 0.14),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Order_Chaos", 0.08),
                            ("pAule_Craft", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "The dense alloys refuse to dissolve the wearer's shadow into mist as the thin silver bands did; they harden bone and sharpen greed instead. Fascinated by that earthy obstinacy, you guide the smiths straight into tempering the Seven.",
                        "next": "enc_194",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "The stark contrast between silver's airy, dreamlike fade and mountain-gold's stubborn, earthen anchor convinces Celebrimbor to pause the bellows and chart every metal's unseen conductivity upon slate tablets before touching a single cut jewel in Ost-in-Edhil.",
                        "next": "enc_192",
                        "des": ("Order_Chaos", 0.45, "pCelebrimbor_Craft", 0.40, 0.02, ("Ring_Anchor", 0.10, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Ring_Anchor", -0.10),
                            ("Guile_Candor", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Set aside every cipher of domination and strike a pure Aulëan tuning-fork beside Celebrimbor's open furnace, testing whether preservation can exist without chains.",
                "secret": True,
                "vis": make_metric_gate("Craft_Sorcery", 0.15, "pCelebrimbor_Craft", 0.15, 1.35),
                "reactions": [
                    {
                        "text": "A clear, unmarred silver chord leaps from the tuning-fork into the glowing essay-rings, lifting the furnace flame from restless orange into pure white starlight. Celebrimbor stares in awed tears as the unseen air parts around you both — opening a hidden crucible of unchained craft where Mairon and the grandson of Fëanor stand as true equals.",
                        "next": "page_secret_10",
                        "activate_spools": ["spool_19_secrets"],
                        "des": ("Craft_Sorcery", 0.50, "pCelebrimbor_Craft", 0.45, 0.16, ("Domination_Mercy", -0.15, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pCelebrimbor_Craft", 0.14),
                            ("Domination_Mercy", -0.14),
                            ("Morgoth_Echo", -0.12),
                            ("Ring_Anchor", -0.12),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "Every plain silver band on the bench answers in effortless unison, humming without weight, tether, or master-key. For one suspended breath outside Time's rust, the foundry dissolves into a luminous silent hall where Aulë's oldest promise beckons you beyond the shadow of the One Ring.",
                        "next": "page_secret_10",
                        "activate_spools": ["spool_19_secrets"],
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("Guile_Candor", -0.10),
                            ("Ring_Anchor", -0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Halfway through the pure harmonic, an old Angband tremor twists your wrist and turns the bright chime sour. The tuning-fork snaps cleanly in your hand; hiding the shard inside your sleeve, you steer Celebrimbor swiftly back toward the heavy gold crucibles of the Seven.",
                        "next": "enc_194",
                        "des": ("Morgoth_Echo", 0.55, "Domination_Mercy", 0.50, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_192",
        "title": "The Alloy-Laws of the Unseen World",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "The year 1500 of the Second Age arrives with clear bells over Ost-in-Edhil, and now "
            "you stand at the summit of your instruction. Across wide slate walls ringed with bright "
            "silver chalk, you unveil the full harmonic grammar by which forged gold and silver bridge "
            "the Seen and Unseen realms, drawing timeless preservation out of the very bones of Arda. "
            "Celebrimbor listens with the rapt stillness of a scholar beholding the Music itself. Yet "
            "every equation demands a balancing keystone: where you place that hidden third ratio "
            "will determine whether the coming Great Rings stand free — or kneel forever to a single "
            "unwritten master-furnace."
        ),
        "options": [
            {
                "text": "Fold an invisible resonant keystone into the third harmonic of every quench-verse, disguised as a harmless stabilizing symmetry.",
                "reactions": [
                    {
                        "text": "So immaculate is your algebra that Celebrimbor sighs with delight at the elegance of the third term, praising its balance without suspecting it acts as an open door to a higher ring. That midnight, your private ledger is complete — the hidden keystone awaits only Mount Doom's fire.",
                        "next": "enc_195",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.45, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pAule_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "The nested keystone costs you none of the metal's apparent beauty; every test-ingot shines twice as bright once tuned to your silent frequency. Walking out into the cool courtyard, you feel the whole guild's future labor already braided into your hand.",
                        "next": "enc_195",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Celebrimbor copies your third harmonic faithfully, yet lingers after you leave to test whether its resonance can also heal without binding a wearer's will — planting the first quiet seed of a private workshop in his high spire.",
                        "next": "enc_197",
                        "des": ("pCelebrimbor_Craft", 0.45, "Craft_Sorcery", 0.40, 0.02, ("Guile_Candor", 0.10, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("p2Galadriel_Cel_Sauron", -0.08),
                            ("Guile_Candor", -0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Teach the Unseen laws loudly before the entire guild, daring Gil-galad's watchers in Ost-in-Edhil to find one flaw in your radiant geometry.",
                "reactions": [
                    {
                        "text": "Word of Annatar's startling mastery flies westward faster than winter birds. Before the chalk has faded from the slate, dust-streaked riders from the Grey Havens thunder through Eregion's West Gate carrying sealed warnings from Gil-galad and Elrond Half-elven.",
                        "next": "enc_196",
                        "des": ("FairForm_Terror", 0.45, "Autonomy_Fealty", 0.40, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pElendil_Terror", -0.10),
                            ("pElendil_Anchor", 0.10),
                            ("Guile_Candor", -0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Your open bravado dazzles the young Noldor into fierce loyalty, yet alarms the quiet messengers who still send letters to Lindon. Soon High King Gil-galad's royal banner halts at the Guildhall steps demanding an accounting of the stranger who refuses to name his Vala.",
                        "next": "enc_196",
                        "des": ("Morgoth_Echo", 0.45, "pElendil_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pElendil_Terror", -0.12),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("Guile_Candor", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Even under full lamplight and seventy pairs of watchful Elven eyes, your swift fingers weave the governing unseen tether cleanly into the alloy-chart — leaving the hidden keystone humming silently inside every crucible awaiting the dark fire.",
                        "next": "enc_195",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", 0.40, 0.02),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Ring_Anchor", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Share the deepest harmonic ratios with Celebrimbor alone behind closed doors, inviting him to push the craft beyond even your own templates.",
                "reactions": [
                    {
                        "text": "Celebrimbor takes your challenge with breathtaking seriousness. Within a decade he has climbed beyond mere imitation, sealing his own upper tower with runes of starlight to pursue three solitary, healing vessels untaught by Annatar's hand.",
                        "next": "enc_197",
                        "des": ("Craft_Sorcery", 0.50, "pCelebrimbor_Craft", 0.45, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Standing shoulder to shoulder over the white slate, you feel an eerie flicker of kinship with Fëanor's heir — until Celebrimbor asks softly why every ring must bend toward a central pole. Next evening, the heavy oak door of his highest spire stands barred.",
                        "next": "enc_197",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.40, 0.08, ("pCelebrimbor_Fair", 0.25, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pCelebrimbor_Fair", -0.08),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Though Celebrimbor innovates boldly, he builds every private sketch directly atop the slate laws you inscribed tonight — leaving your hidden keystone rooted deeper in his foundations than he will ever guess until too late.",
                        "next": "enc_195",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", 0.40, 0.02),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Inscribe a clean, symmetrical law of pure conservation, leaving out the crude enslavement hooks in favor of an austere cosmic order.",
                "vis": make_metric_gate("Order_Chaos", 0.20, "Domination_Mercy", -0.10, 1.25),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.35, "Morgoth_Echo", "Less Than or Equal To", 0.55),
                "reactions": [
                    {
                        "text": "The chalked equations shine with the serene precision of the Timeless Halls, stripped of Angband's bitter spite. Yet even pure geometry obeys hierarchy: as you examine the quiet crucibles by midnight, you know that whichever ring holds the widest chord will still govern the rest.",
                        "next": "enc_195",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.12),
                            ("pAule_Craft", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Inspired by the spotless clarity of your laws, Celebrimbor withdraws to his highest spire not in dread of you, but in reverent rivalry — determined to craft three vessels worthy of Varda's stars, Ulmo's waters, and the Secret Fire.",
                        "next": "enc_197",
                        "des": ("FairForm_Terror", 0.45, "pCelebrimbor_Fair", 0.45, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Guile_Candor", -0.10),
                        ],
                    },
                    {
                        "text": "Even stripped of open malice, the rising rumor that Eregion has found a lawful craft to halt the fading of Middle-earth alarms Gil-galad's high court in Lindon, bringing swift royal riders galloping to Ost-in-Edhil's West Gate.",
                        "next": "enc_196",
                        "des": ("pElendil_Anchor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pElendil_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", -0.10),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_193",
        "title": "Forging the Nine in Starlit Silver",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Ring_Anchor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Through fifty bright, breathless years, nine slender rings emerge from the twin silver "
            "foundries of the Gwaith-i-Mírdain. Pale as frost-lit moons, set with subtle gems that "
            "drink lamplight and return calm authority, they are meant by Celebrimbor to shield elven "
            "realms from sorrow and slow decay. Yet you stand beside the quench-trough for every single "
            "casting, dipping your own immaculate hands into the cooling brine and breathing your "
            "fëa across the molten cores. Nine mortal kings and sorcerers will one day wear these "
            "bands — and feel their own shadows stretch endlessly into the Unseen."
        ),
        "options": [
            {
                "text": "Weave a hair-fine filament of your own will into the cooling silver of all nine bands, tuning each to shrink a mortal wearer into obedient mist.",
                "reactions": [
                    {
                        "text": "As each circlet hisses in the starry brine, you drop a single unspoken cadence into its crystal grain. To Celebrimbor's eyes the nine bands gleam like winter dew; to your unseen sense, nine silver leashes lie coiled patiently inside the vault waiting for one master-knot.",
                        "next": "enc_195",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.45, 0.14),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pKhamul_Anchor", 0.14),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your touch leaves no dark smudge upon the mithril-silver, only an uncanny chill that makes lamps flicker whenever the nine rings rest side by side. By midnight you stand alone before the cooling trays, marveling at the quiet perfection of your hidden backdoor.",
                        "next": "enc_195",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pKhamul_Autonomy", -0.10),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "One visiting loremaster from Lindon shivers when the finished tray passes down the hall, swearing he heard nine distant horses galloping on bare stone. Within a month, Gil-galad's urgent couriers ride up to Ost-in-Edhil's West Gate.",
                        "next": "enc_196",
                        "des": ("pElendil_Terror", -0.45, "FairForm_Terror", -0.40, 0.02, ("Morgoth_Echo", 0.20, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pElendil_Terror", -0.12),
                            ("p2Khamul_Elendil_Sauron", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Crown the Nine with dazzling fairness and persuasive majesty, making every band irresistible to proud lords who crave enduring order.",
                "reactions": [
                    {
                        "text": "Reports of nine shining rings that grant tireless wisdom and fearless command race down the Gwathló to Lindon and across the sea toward Númenor's harbors. Alarmed by such perilous splendor, High King Gil-galad sends sworn riders demanding Celebrimbor halt the work at once.",
                        "next": "enc_196",
                        "des": ("FairForm_Terror", 0.50, "Order_Chaos", 0.40, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("pElendil_Anchor", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "No malice shows upon the nine polished bands — only an aching, radiant promise that great men need never surrender their kingdoms to death. Yet Lindon's scouts see how hunger sharpens behind the splendor and summon Gil-galad's royal herald.",
                        "next": "enc_196",
                        "des": ("Ring_Anchor", 0.45, "pElendil_Anchor", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pElendil_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "Watching how keenly your nine silver circlets awaken a wearer's hunger to command, Celebrimbor grows strangely quiet at the last quench. Two nights later, he carries a sealed chest of uncut gems up to his locked upper tower.",
                        "next": "enc_197",
                        "des": ("pCelebrimbor_Craft", 0.45, "p2Galadriel_Cel_Sauron", 0.35, 0.02),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.10),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Step back from the final jewel-setting and let Celebrimbor's own hand finish the ninth band, observing closely how his mind diverges from yours.",
                "reactions": [
                    {
                        "text": "While Celebrimbor bends over the ninth silver bezel, you catch a startling micro-adjustment in his phrasing: he softens your iron cadence into a gentler chord of preservation. Before winter passes, his upper forge-tower locks its bronze shutters against even Annatar's knock.",
                        "next": "enc_197",
                        "des": ("Craft_Sorcery", 0.50, "Domination_Mercy", -0.45, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("Guile_Candor", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your apparent generosity fills Celebrimbor with both affection and fierce artistic independence. Grateful for all you taught him yet determined to test what his own unassisted soul can make, he withdraws by night into the highest spire of Ost-in-Edhil.",
                        "next": "enc_197",
                        "des": ("pCelebrimbor_Fair", 0.45, "FairForm_Terror", 0.40, 0.08, ("Domination_Mercy", -0.10, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pCelebrimbor_Fair", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Even though Celebrimbor sets the final stone himself, the molten silver core still carries your earlier quench-harmonic. In the dead quiet after the apprentices depart, you verify that all nine rings answer the same secret aperture.",
                        "next": "enc_195",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.02),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Quench the Nine in a silent, austere cadence drawn from the First Theme, granting them real healing power alongside their hidden bridge to your will.",
                "reactions": [
                    {
                        "text": "For once, dark cunning and authentic Aulëan beauty entwine so seamlessly that even your own spirit feels the solemn hush of the crucible. Nine luminous rings rest upon black velvet — genuine marvels of preservation whose deepest root still waits on your master-key.",
                        "next": "enc_195",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", -0.12),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "Moved to the marrow by the purity of that ninth quench, Celebrimbor whispers that Middle-earth might truly be healed without sorrow — and climbs alone to his high tower to attempt three even purer rings untouched by shadow.",
                        "next": "enc_197",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.45, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("Guile_Candor", -0.10),
                        ],
                    },
                    {
                        "text": "The unearthly sheen of the finished Nine troubles the conservative elders who still remember First Age grief across Ost-in-Edhil, sending urgent riders galloping west to Lindon to beg Gil-galad to intervene before the great work goes further.",
                        "next": "enc_196",
                        "des": ("Autonomy_Fealty", 0.45, "pElendil_Anchor", 0.40, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", -0.08),
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("Ring_Anchor", -0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_194",
        "title": "Tempering the Seven Against Mountain-Stone",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far heavier than the airy silver Nine, seven broad rings take form in the deep stone "
            "furnaces where Khazad-dûm's red gold meets copper mined under Redhorn. Set with bright "
            "hearth-gems and etched with geometric runes of endurance, these seven bands wake buried "
            "lodes and sustain tireless craft against weariness. Yet as you hammer beside Celebrimbor's "
            "swart fire-tenders, an older memory prickles behind your ribs: you saw Aulë shape the "
            "Seven Fathers of the Dwarves out of unyielding mountain-bone before the Sun rose. Should "
            "these seven circlets ever reach Durin's Folk, thin elven sorcery will never snap their "
            "granite wills."
        ),
        "options": [
            {
                "text": "Weight the Seven with deep mineral resonance and tireless craft-fire, letting Celebrimbor see honest strength while concealing a subtle crack of hunger.",
                "reactions": [
                    {
                        "text": "The seven heavy bands cool with a deep, brazen hum that makes every pick and chisel in the hall vibrate sympathetically. Celebrimbor admires their rugged honesty, yet notices the faint fever in the gold — and retreats soon afterward behind the locked doors of his highest spire.",
                        "next": "enc_197",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even if granite-hearted Dwarves refuse to fade into wraiths, their love of hoarded gold will burn like dry tinder inside these seven bands. Celebrimbor, sensing an earthier ambition than his own in the bronze-bright glow, turns quietly toward his secret upper studio.",
                        "next": "enc_197",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.08, ("Craft_Sorcery", 0.15, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Fair", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "When the seventh heavy ring slips gleaming from the iron tongs, all sixteen finished molds finally stand cooled across the dark marble table. Lingering alone after midnight, you inspect the hidden keystone woven quietly into every single casting.",
                        "next": "enc_195",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.40, 0.02),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Present the finished seventh ring openly to visiting envoys of Durin's line as a pledge of eternal alliance between Eregion and Moria.",
                "reactions": [
                    {
                        "text": "Durin's envoy weeps openly at the warm mountain-glow of the great golden band, bearing word of Ost-in-Edhil's marvels straight through Moria's gates — and also straight to the ears of Lindon's spies, whose alarming reports bring Gil-galad's riders galloping east.",
                        "next": "enc_196",
                        "des": ("FairForm_Terror", 0.50, "pAule_Craft", 0.40, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pAule_Craft", 0.12),
                            ("pElendil_Anchor", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("Guile_Candor", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "By gifting the first of the Seven in daylight, you make Celebrimbor's partnership with Khazad-dûm look like a golden age reborn. Yet Gil-galad sees too clearly how one stranger's gifts are reshaping every throne east of the Lhûn and dispatches urgent heralds.",
                        "next": "enc_196",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Celebrimbor watches the Dwarf-lord's hand tighten reflexively around the golden circlet with sudden, sharp unease. Saying nothing in public, he quietly begins crafting three separate elven rings in his locked tower, vowing no stranger's hand will touch them.",
                        "next": "enc_197",
                        "des": ("pCelebrimbor_Craft", 0.45, "pGaladriel_Guile", 0.35, 0.02),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Cel_Galadriel_Sauron", 0.12),
                            ("FairForm_Terror", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pour a thread of ancient Angband basalt-ash into the seventh quench-trough, forcing stubborn gold to answer the dark echo of Arda Marred.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.35, "Domination_Mercy", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.45, "Guile_Candor", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "Black smoke hisses across the crimson water for half a heartbeat before turning invisible, sinking a bitter, volcanic hunger straight into the Seven's core. At midnight you stand alone among all sixteen completed molds, smiling as the hidden keystone hums with Gorgoroth's distant fire.",
                        "next": "enc_195",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pAule_Mercy", 0.10),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "The dark ash leaves a faint furnace-sting in the air that you mask at once beneath pine-resin and silver smoke. Alone beside the sixteen finished molds, you verify that even the stubborn Seven now carry an unseen fissure tuned to your master-chord.",
                        "next": "enc_195",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.45, 0.08, ("Morgoth_Echo", 0.25, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "A stray scent of sulphur drifts out onto the cold courtyard where a Lindon courier waits by the fountain. Pale-faced, the messenger rides west through the night without waiting for dawn, summoning Gil-galad's formal embassage.",
                        "next": "enc_196",
                        "des": ("pElendil_Terror", -0.45, "Autonomy_Fealty", 0.40, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pElendil_Terror", -0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_195",
        "title": "The Hidden Keystone in the Great Crucible",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Midnight lies heavy and silver over Ost-in-Edhil. The apprentices sleep in their white "
            "dormitories, the waterwheels turn slowly along the Sirannon, and before you upon black "
            "slate rest all sixteen finished Great Rings — nine pale and star-sharp, seven deep-veined "
            "and warm as mountain fire. No Elven eye could detect the hair-fine resonant aperture "
            "sealed inside their alloy-laws; it is a doorway no wider than a spark, waiting for one "
            "supreme Ring poured in hotter fire than Eregion knows. Yet as you pass your hand silently "
            "above the sixteen bands, a faint, unexpected three-part overtone drifts down from the "
            "highest spire above the courtyard."
        ),
        "options": [
            {
                "text": "Listen upward with every unseen sense sharpened, tracing the unfamiliar three-note harmony waking above the eaves.",
                "reactions": [
                    {
                        "text": "Air, Fire, and Water — three crystal-pure harmonics singing far above your quiet table, unsullied by your hand yet echoing the very alloy-grammar you taught Celebrimbor! A thrill half-fury and half-wonder runs through your veins as you name the secret he has forged in darkness.",
                        "next": "enc_198",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.45, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your spirit stretches thin as blown glass up through the stone vaulting until it grazes three radiant rings hidden behind Celebrimbor's secret shutter: Vilya, Narya, and Nenya. Because they obey your underlying law, they too will tremble the instant the One wakes in fire.",
                        "next": "enc_198",
                        "des": ("Domination_Mercy", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Before you can probe higher through the cold masonry, a quiet footstep echoes in the lower cloister — Celebrimbor himself bearing a single shaded lantern and an invitation to share autumn Dorwinion wine before you depart Ost-in-Edhil.",
                        "next": "enc_199",
                        "des": ("FairForm_Terror", 0.45, "pCelebrimbor_Fair", 0.40, 0.02, ("Guile_Candor", 0.15, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Seal the sixteen moldings cleanly and prepare your finest white cloak for Celebrimbor's equinox banquet, masking every trace of triumph.",
                "reactions": [
                    {
                        "text": "You wipe the slate clean of every stray cipher, lay black velvet gently over the Sixteen, and compose your brow into the serene affection of a departing teacher. Tomorrow night's wine in the Hall of Holly will seal three centuries of patient theater.",
                        "next": "enc_199",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Even as you fold your chalk-books into your travel satchel, a strange pang crosses your chest at leaving these quiet white benches behind. You step out toward the banquet-hall determined to look Celebrimbor honestly in the eye one final time.",
                        "next": "enc_199",
                        "des": ("Domination_Mercy", -0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Order_Chaos", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Just as your fingers touch the latch, the sixteen rings on the velvet table chime softly in answer to three unseen notes descending from the highest tower — forcing you to pause and weigh the Three before dawn.",
                        "next": "enc_198",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.40, 0.02),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Strike the hidden keystone chord silently across all sixteen bands at once, testing how deeply they already bend toward Sammath Naur.",
                "reactions": [
                    {
                        "text": "Sixteen tiny points of unseen light leap instantaneously into taut alignment — and high above the rafters, three far brighter, untouched sparks recoil in sudden startlement! You drop your hand smiling thinly: Celebrimbor's secret craft has just betrayed its own presence.",
                        "next": "enc_198",
                        "des": ("Domination_Mercy", 0.50, "Ring_Anchor", 0.45, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pCelebrimbor_Fair", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "The sixteen circlets shudder as one, casting a brief ring of dark gold across the slate ceiling before settling back to cold brilliance. Knowing the trap is armed to the hair's breadth, you walk calmly toward Celebrimbor's farewell feast.",
                        "next": "enc_199",
                        "des": ("Morgoth_Echo", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Order_Chaos", -0.06),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "The resonance returns a clean, startling echo from the spire above: three unknown rings humming with starlight and unstained water. You stand motionless until dawn, calculating how much power you must pour into the Master Ring to govern those Three as well.",
                        "next": "enc_198",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.45, 0.06, ("Ring_Anchor", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Pause above the silent Sixteen and weigh for one stark heartbeat whether to widen their aperture into mercy instead of mastery.",
                "vis": make_metric_gate("Domination_Mercy", -0.15, "Order_Chaos", 0.20, 1.25),
                "perf": make_gate_and("Morgoth_Echo", "Less Than or Equal To", 0.50, "Craft_Sorcery", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Your bare fingers hover an inch from the sixteen bands, remembering Aulë's tears before Ilúvatar's voice. Before you can undo a single ratio, the bright, unstained chord of Celebrimbor's Three drifts down from the spire — proving another smith has already dared what you hesitated to finish.",
                        "next": "enc_198",
                        "des": ("Domination_Mercy", -0.50, "Craft_Sorcery", 0.40, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", -0.14),
                            ("Morgoth_Echo", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "You leave the subtle keystone untouched — neither sharpening it into crude chains nor erasing it — convinced that Middle-earth still needs a single steady architect. Overhead, three luminous whispers answer your restraint from the high tower.",
                        "next": "enc_198",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.45, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Turning away from the dark table with troubled eyes, you step into the autumn hall where Celebrimbor raises a goblet of Dorwinion wine in farewell — wondering what might have been if pride had not built walls between you.",
                        "next": "enc_199",
                        "des": ("pCelebrimbor_Fair", 0.45, "pAule_Craft", 0.40, 0.02),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pCelebrimbor_Fair", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("Guile_Candor", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_196",
        "title": "Gil-galad's Urgent Emissary from Lindon",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Hoofbeats clatter up the white causeway of Ost-in-Edhil at dusk: blue-and-silver riders "
            "from the Grey Havens bearing the star-banner of High King Gil-galad and sealed letters "
            "from Elrond Half-elven. Standing in the holly-wreathed square before the entire Guildhall, "
            "the royal herald reads their grave plea aloud — Lindon distrusts this nameless emissary "
            "who claims the Valar's blessing yet never sailed from Tol Eressëa, and warns that no "
            "power forged to halt the world's fading comes without a hidden master. A sharp murmur "
            "runs through the Mírdain as Celebrimbor turns slowly to study your serene, luminous face."
        ),
        "options": [
            {
                "text": "Answer the herald with disarming humility, offering to depart Ost-in-Edhil peaceably at autumn's end so Lindon's fears may never divide Elven-kin.",
                "reactions": [
                    {
                        "text": "Your gentle resignation shames the sharp-voiced herald before the entire square. Celebrimbor steps forward indignantly to defend your three centuries of flawless brotherhood, yet accepts your quiet vow to depart after the equinox feast — granting you the cleanest exit imaginable.",
                        "next": "enc_199",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.14),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pElendil_Terror", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even the Lindon captain bows awkwardly before your unruffled courtesy, unable to accuse a guest who willingly packs his own satchel. Celebrimbor insists on honoring your departure with a solemn last supper beneath the holly-lamps.",
                        "next": "enc_199",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("p2Elendil_Sauron_Anchor", -0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Yet as the quiet square empties under twilight mist, you notice Celebrimbor slipping a folded slip of Elrond's warning parchment inside his embroidered sleeve before hurrying straight up to his highest spire — where three secret rings near completion.",
                        "next": "enc_198",
                        "des": ("pCelebrimbor_Craft", 0.45, "pGaladriel_Guile", 0.40, 0.02, ("Guile_Candor", 0.20, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pCelebrimbor_Craft", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stand tall beside the foundry arches and ask whether Lindon's distant lords fear a shadow — or fear Eregion's smiths surpassing them.",
                "reactions": [
                    {
                        "text": "The guild's fierce pride flares at once, drowning out the royal herald's warning in angry murmurs. Yet the sharp edge in your voice chills Celebrimbor for half a second; that very night he hastens in secrecy to finish Vilya, Narya, and Nenya out of your reach.",
                        "next": "enc_198",
                        "des": ("Autonomy_Fealty", 0.50, "Domination_Mercy", 0.40, 0.14),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pElendil_Terror", -0.12),
                            ("pCelebrimbor_Fair", -0.10),
                            ("pFeanor_Craft", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Gil-galad's envoy narrows his grey eyes, catching a brief glint of terrible ancient authority beneath your gilded smile before riding hard back toward the Grey Havens. Above the courtyard, three newly wakened Elven rings pulse faintly in alarm.",
                        "next": "enc_198",
                        "des": ("Morgoth_Echo", 0.45, "pElendil_Terror", -0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pElendil_Terror", -0.12),
                            ("p2Elendil_Sauron_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "To smooth over the hot words spoken before the West Gate, Celebrimbor invites you to a quiet private supper in the Hall of Holly — determined to weigh your heart personally before the season turns.",
                        "next": "enc_199",
                        "des": ("pCelebrimbor_Fair", 0.45, "Order_Chaos", 0.35, 0.02),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pCelebrimbor_Fair", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Speak softly of your work's pure fruit, inviting Elrond's messenger to inspect the unmarred beauty of the finished Sixteen in full daylight.",
                "reactions": [
                    {
                        "text": "The Lindon emissary inspects the bright silver and gold circlets with stiff reluctance, finding neither Orc-iron nor black speech upon them. Still unconvinced yet lacking proof, he rides west — leaving you free to share one final equinox cup with Celebrimbor.",
                        "next": "enc_199",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pElendil_Anchor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "As the herald studies the Sixteen under noon light, you notice Celebrimbor's gaze flick upward toward his high spire with unmistakable relief that three far greater rings remain hidden from both Lindon and Annatar alike.",
                        "next": "enc_198",
                        "des": ("Ring_Anchor", 0.45, "pCelebrimbor_Craft", 0.40, 0.08, ("FairForm_Terror", 0.15, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Even as the herald departs in grim silence, Celebrimbor lays a warm hand upon your sleeve, thanking you for sparing Ost-in-Edhil an open breach with the High King and bidding you sit at his right hand at the autumn feast.",
                        "next": "enc_199",
                        "des": ("FairForm_Terror", 0.45, "Domination_Mercy", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pCelebrimbor_Fair", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_197",
        "title": "The Locked Tower of Celebrimbor's Private Forge",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Ring_Anchor", "Greater Than or Equal To", -0.95),
        "prose": (
            "For three centuries no door in Ost-in-Edhil was ever barred against Annatar — until this "
            "sharp autumn. High above the guild-roofs, the slender white tower where Celebrimbor keeps "
            "his private crucibles stands shut behind bronze-bound oak and quiet starlight-wards. Yet "
            "no mortar can seal a Maiarin ear: drifting down through the cold holly-scented air come "
            "the faint, unmistakable chimes of a solitary hammer striking alloys finer than anything "
            "poured below. Celebrimbor is forging alone, without your hand and without your breath — "
            "yet every resonant strike still echoes the hidden grammar you taught him."
        ),
        "options": [
            {
                "text": "Stand motionless in the frost-lit garden below, reading every hammer-stroke by ear and measuring the three unseen harmonics rising into the night.",
                "reactions": [
                    {
                        "text": "One strike rings blue as Manwë's high wind, the second glows warm as a secret ember, the third chimes clear as deep spring-water under adamant. You do not need to force a single lock: you already hear Vilya, Narya, and Nenya waking to life — still bound at their root to your alloy-laws.",
                        "next": "enc_198",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Pride and cold calculation mingle inside your breast as you listen. Fëanor's grandson has kept his crowning masterwork from you — yet because he built it upon the architecture you laid down, the Master Ring waiting in Mordor will grasp even these untouched Three.",
                        "next": "enc_198",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "At grey dawn the bronze tower shutters unlatch and Celebrimbor descends pale with sleepless, starlit brilliance, greeting you with quiet formality and inviting you to a solemn autumn banquet before the winter mountain roads close.",
                        "next": "enc_199",
                        "des": ("FairForm_Terror", 0.45, "pCelebrimbor_Fair", 0.40, 0.02, ("Craft_Sorcery", 0.20, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("Domination_Mercy", -0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Pretend total ignorance of the locked spire, announcing your imminent southward journey to gather rare obsidian and sulfur for new glazes.",
                "reactions": [
                    {
                        "text": "Relief flickers across Celebrimbor's tired face so fleetingly that no mortal would have caught it. Eager to part in warmth and shield his secret from further questions, he orders Dorwinion wine broached in the Hall of Holly for a grand farewell supper.",
                        "next": "enc_199",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Fair", 0.10),
                            ("p2Cel_Galadriel_Sauron", -0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "By stepping back without reproach, you lull the last of Celebrimbor's guards into dropping their watch along the south road. Inside your travel chest, black basalt-measurements for Orodruin already sit folded beneath innocent silver sketches.",
                        "next": "enc_199",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.06),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Yet even your calm, gracious farewell cannot silence the three luminous chimes waking behind the high tower stones that frost-clear midnight — a pure, aching radiance that draws your startled gaze back upward one final time.",
                        "next": "enc_198",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", -0.40, 0.02),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Ring_Anchor", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Press a bare palm lightly against the bronze-bound door at midnight, brushing Celebrimbor's starlight-ward to test how fiercely he guards what lies inside.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.35, "Domination_Mercy", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.45, "Ring_Anchor", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "A flash of clean white lightning leaps across the bronze latch, stinging your knuckles with the unmistakable seal of Fëanor's house — and behind it, three vast vessels flare like sudden stars in the Unseen! You pull back smiling grimly: you have felt their full splendor.",
                        "next": "enc_198",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Your subtle touch slips halfway through the ward before Celebrimbor's voice halts sharply inside the room. Stepping silently down the stair before the shutter opens, you leave him rattled yet unsure who brushed his threshold, hastening his formal invitation to farewell wine.",
                        "next": "enc_199",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pCelebrimbor_Fair", -0.10),
                            ("p2Cel_Galadriel_Sauron", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "The starlight-ward answers your palm not with hatred, but with pure, unmarred preservation — reminding you painfully of the lamps you once built for Aulë. You withdraw in silence to contemplate the Three that woke beyond your touch.",
                        "next": "enc_198",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.04, ("Morgoth_Echo", -0.10, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave a single uncarved sliver of pure mithril upon the tower threshold as a silent craftsman's salute from master to peer.",
                "reactions": [
                    {
                        "text": "Next morning the sliver is gone, and at the equinox table Celebrimbor pours your wine with eyes full of complicated sorrow and gratitude — honoring the scholar who gave him wings even as he hides his proudest work behind his sleeve.",
                        "next": "enc_199",
                        "des": ("FairForm_Terror", 0.50, "Domination_Mercy", -0.45, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("pCelebrimbor_Fair", 0.14),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Far above, that pure sliver melts into the setting of a gleaming white band that sings of clear water and hidden vales. You feel the new chord ring across the frost-bound city, knowing the Three are now complete.",
                        "next": "enc_198",
                        "des": ("Craft_Sorcery", 0.50, "pCelebrimbor_Craft", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Even a sincere craftsman's salute quietly serves your deeper strategic design: softened by your apparent magnanimity beneath the stars, Celebrimbor lays aside his last uneasy thought of alerting Lindon's high captains before your autumn departure feast.",
                        "next": "enc_199",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", -0.08),
                            ("pCelebrimbor_Fair", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("Autonomy_Fealty", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_198",
        "title": "Whisper of the Three — Vilya, Narya, and Nenya",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Ring_Anchor", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the stillness of the year 1590, three crystal-clear pulses wake across the Unseen "
            "sky above Ost-in-Edhil: Vilya of sapphire and high air, Narya of flame-hearted ruby, "
            "and Nenya of white mithril and adamant water. Celebrimbor has surpassed even Fëanor's "
            "fierce beauty in tenderness, forging three rings to heal, kindle hope, and ward off "
            "sorrow without ever letting Annatar touch their metal. Standing upon the frost-rimmed "
            "parapet beneath the stars, you feel a razor-edge chill: they are clean of your shadow, "
            "yet because they rest upon the harmonic laws you gave him, a supreme Ring wrought in "
            "volcanic fire will still reach straight into their deepest root."
        ),
        "options": [
            {
                "text": "Rejoice in cold triumph — Celebrimbor has forged the finest crowns in Middle-earth, and your unwritten Master Ring will harvest them all at a single stroke.",
                "reactions": [
                    {
                        "text": "Let him treasure his spotless sapphire, ruby, and adamant for a few brief seasons! Your heart beats hard as a hammer against your ribs as you calculate the molten gold and personal fëa needed in Sammath Naur to bind Nineteen Rings to One. Tomorrow you ride south.",
                        "next": "enc_200",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Every stroke Celebrimbor struck in secret only proves how masterfully you planted the root-law inside his mind. Wrapping your silver cloak tight against the frost, you step down from the parapet ready to bid Ost-in-Edhil a graceful, final farewell.",
                        "next": "enc_200",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "A sharp flash of bitter envy cuts beneath your cold calculations: Celebrimbor wrought those spotless Three without blood, without terror, and without Melkor's dark ash. Swallowing the sudden sting, you turn your eyes southeast toward Gorgoroth's smoke-veiled horizon.",
                        "next": "enc_200",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.04, ("Domination_Mercy", 0.20, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Marvel with grudging, genuine reverence at Celebrimbor's triumph, acknowledging that Fëanor's blood has achieved an unmarred masterpiece.",
                "reactions": [
                    {
                        "text": "For a long, quiet minute on the frost-silver stones, you are Mairon of Aulë's house again, bowing silently to a peer whose three quiet stars shame every crude weapon ever forged in Angband. Still, the design of Arda's unity pulls you southward at dawn.",
                        "next": "enc_200",
                        "des": ("Craft_Sorcery", 0.50, "Domination_Mercy", -0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("pCelebrimbor_Craft", 0.14),
                            ("pFeanor_Craft", 0.10),
                            ("Morgoth_Echo", -0.12),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Even knowing those Three will stand against your empire if they escape your grasp, you feel no wish to shatter them — only to fold their bright healing into one ordered world beneath a single unshakable hand.",
                        "next": "enc_200",
                        "des": ("Order_Chaos", 0.50, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "You mark the bright northern trail of Nenya's clear chime already leaning eastward across the Misty Mountains toward Lórinand's golden trees — guessing before Celebrimbor even seals the casket which watchful Elven lady will bear the ring of water.",
                        "next": "enc_200",
                        "des": ("pGaladriel_Guile", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGaladriel_Guile", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("Ring_Anchor", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Chart the exact unseen frequencies of Air, Fire, and Water into your obsidian cipher-book so the One Ring can mirror and overpower all three.",
                "reactions": [
                    {
                        "text": "By starlight your fine silver stylus etches three counter-harmonics onto black slate: wind to be stilled, fire to be commanded, water to be walled in stone. No detail of Celebrimbor's secret escapes your cold precision as you seal the folio for Mordor.",
                        "next": "enc_200",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.50, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "To govern Three so pure will demand far more than gold and craft — you must pour the greater share of your own native Maiarin strength into the Ring of Fire. Unflinching at the terrible wager, you pack the cipher-book for the southern road.",
                        "next": "enc_200",
                        "des": ("Autonomy_Fealty", 0.50, "Craft_Sorcery", 0.40, 0.08, ("Ring_Anchor", 0.30, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "The sheer elegance of the dark counter-chord costs you a sudden shiver of solemn awe: once struck inside Orodruin's roaring cleft, the tether between your native fëa and that single golden band will be permanent as Arda itself.",
                        "next": "enc_200",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Order_Chaos", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send one faint, unstained silver overtone upward toward the Three — neither chain nor threat, only an unspoken farewell from one smith to another.",
                "vis": make_metric_gate("FairForm_Terror", 0.15, "Domination_Mercy", -0.15, 1.30),
                "perf": make_gate_and("pCelebrimbor_Craft", "Greater Than or Equal To", -0.25, "Morgoth_Echo", "Less Than or Equal To", 0.55),
                "reactions": [
                    {
                        "text": "High above the white eaves, Vilya, Narya, and Nenya answer with a brief, startled shimmer of silver light before falling still. Celebrimbor knows now that Annatar heard their birth — and wonders with an aching heart whether friend or foe rides south tomorrow.",
                        "next": "enc_200",
                        "des": ("FairForm_Terror", 0.50, "pCelebrimbor_Fair", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("Guile_Candor", -0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "The pure note hangs cleanly between earth and starlight, a brief memory of what Middle-earth's fellowship might have built had neither fear nor sovereignty intervened. Then the cold wind turns southeast, and you descend to saddle your grey horse.",
                        "next": "enc_200",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("pMelian_Fair", 0.10),
                            ("Ring_Anchor", -0.08),
                        ],
                    },
                    {
                        "text": "Even your gentlest, unstained farewell overtone brushes the shared root-law buried inside the Three and returns an exact harmonic reading of their pitch — proving that grace and dark strategy have become indistinguishable inside your subtle craft.",
                        "next": "enc_200",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("Craft_Sorcery", -0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Invite grey-cloaked Olórin — Gandalf, destined keeper of Narya's Secret Fire — into an open Ring-Covenant beside Celebrimbor instead of forging chains.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.35, "pGandalf_Order", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Under the frost-silver eaves of Ost-in-Edhil, you unveil your true name to Gandalf without disguise and ask him to anchor Narya's flame as an unbreakable check against any Master Ring. Astonished by your candor, Gandalf pledges to stand beside you when the final reckoning falls.",
                        "next": "enc_200",
                        "des": ("Domination_Mercy", -0.45, "pGandalf_Mercy", -0.40, 0.14, ("pGandalf_Guile", -0.10, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pGandalf_Mercy", -0.14),
                            ("pGandalf_Order", 0.14),
                            ("pGandalf_Guile", -0.14),
                            ("Domination_Mercy", -0.12),
                            ("Guile_Candor", -0.10),
                            ("pCelebrimbor_Craft", 0.12),
                        ],
                    },
                    {
                        "text": "You lay out a grey balance-sheet before Gandalf: let the Three heal, let the Sixteen order mortal and dwarven realms, and let neither Sauron nor Valinor rule unopposed. Gandalf weighs the fire of Narya and agrees to test your Grey Compact against the coming storm.",
                        "next": "enc_200",
                        "des": ("Order_Chaos", 0.50, "pGandalf_Order", 0.45, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGandalf_Order", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pGandalf_Mercy", -0.08),
                            ("p2Gandalf_Aule_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Gandalf studies the glowing resonance of Vilya, Narya, and Nenya with deep gravity, warning that no ring wrought in pride remains grey for long. Even so, his willingness to speak to Annatar as a fellow Maia plants a quiet alternative to war.",
                        "next": "enc_200",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pGandalf_Order", 0.10),
                            ("p2Gandalf_Manwe_Sauron", -0.10),
                            ("FairForm_Terror", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_199",
        "title": "The Last Supper in the Hall of Holly",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "At the autumn equinox, bronze lamps shed warm honeyed light across the Hall of Holly. "
            "Celebrimbor pours vintage wine from Dorwinion into two tall silver goblets, thanking "
            "Annatar before the senior smiths for three centuries of tireless instruction and shared "
            "fire. Yet beneath the bright harp-music, an unspoken stillness sits between your chairs. "
            "You catch the faint weight of a hidden velvet pouch beneath his left sleeve, and he "
            "notices the dark volcanic dust already clinging to the hem of your packed riding-cloak. "
            "Neither of you breaks the grace of the evening — yet both know this is the last cup "
            "you will ever share in peace."
        ),
        "options": [
            {
                "text": "Raise your goblet in radiant gratitude, drinking to the undying beauty of Ost-in-Edhil while keeping every trace of Mordor veiled behind a warm smile.",
                "reactions": [
                    {
                        "text": "Your luminous toast brings tears to the eyes of apprentices who grew from youth to mastery beside your anvil. Celebrimbor touches his rim to yours with fond, lingering trust — never dreaming that the next ring you forge will set these holly-groves ablaze.",
                        "next": "enc_200",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pCelebrimbor_Fair", 0.12),
                            ("p2Cel_Galadriel_Sauron", -0.10),
                            ("Domination_Mercy", 0.06),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "The sweet Dorwinion wine tastes oddly sharp upon your tongue as you gaze around the spotless white hall you helped raise. Smiling to the final note of the harp, you rise cleanly from the high table ready for the frost-bound road south.",
                        "next": "enc_200",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Even as you praise his three centuries of open brotherhood, your keen eyes catch the faint sapphire-and-ruby shimmer pulsing softly through the embroidered silk at Celebrimbor's wrist — confirming that three secret rings already rest against his heart.",
                        "next": "enc_200",
                        "des": ("Craft_Sorcery", 0.45, "pCelebrimbor_Craft", 0.40, 0.04, ("Guile_Candor", 0.20, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("p2Galadriel_Cel_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Speak a half-veiled farewell in Aulë's solemn cadence, honoring Celebrimbor truly as the greatest mortal-earth smith since his grandfather.",
                "reactions": [
                    {
                        "text": "For one unguarded moment, the mask and the Maia beneath it speak the exact same truth. Celebrimbor bows his head deeply, answering that whatever shadows gather in the East, he will never regret the light you kindled together in Eregion.",
                        "next": "enc_200",
                        "des": ("Domination_Mercy", -0.50, "Craft_Sorcery", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("Morgoth_Echo", -0.12),
                            ("Guile_Candor", -0.10),
                        ],
                    },
                    {
                        "text": "Your sincere praise softens the sharp vigilance in Celebrimbor's eyes; he walks beside you to the arched doorway under the cold stars, pressing a sprig of flowering holly into your cloak-clasp before you prepare to ride south.",
                        "next": "enc_200",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Yet even your honest respect carries a tragic iron edge: you warn him softly that unguarded beauty never endures alone in Arda Marred — a dark hint that lingers in the hall long after the lamps burn down.",
                        "next": "enc_200",
                        "des": ("Autonomy_Fealty", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pCelebrimbor_Fair", -0.06),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Drop a single quiet riddle about the weight of a hidden master-alloy, testing whether Celebrimbor flinches at the thought of one ring governing many.",
                "reactions": [
                    {
                        "text": "Celebrimbor's slender fingers tighten ever so slightly around the stem of his silver cup, and the warm lamplight turns cold across his cheek. Saying softly that true craft serves free hearts, he seals the secret rift between you before tomorrow's dawn.",
                        "next": "enc_200",
                        "des": ("Domination_Mercy", 0.50, "Guile_Candor", 0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pCelebrimbor_Fair", -0.12),
                            ("p2Cel_Galadriel_Sauron", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "His quiet flinch tells you everything you needed to confirm: he suspects a chain, yet still believes his hidden work stands outside your reach. You drain the golden wine with a cold inward laugh and step into the autumn night.",
                        "next": "enc_200",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.45, 0.08, ("FairForm_Terror", -0.10, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pGaladriel_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "The older smiths laugh uneasily across the lamp-lit tables, mistaking your dark riddle for clever metallurgical wit, while Celebrimbor watches your retreating back with sudden, late-awakened dread — already resolving to send swift messengers to Galadriel and Gil-galad.",
                        "next": "enc_200",
                        "des": ("Autonomy_Fealty", 0.45, "pGaladriel_Guile", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("Order_Chaos", -0.08),
                            ("Guile_Candor", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_200",
        "title": "Farewell to Ost-in-Edhil — Southward to Mordor",
        "acceptability": True,
        "prose": (
            "At first white frost, Annatar rides south through the bright holly-glens of Eregion "
            "while Celebrimbor stands alone upon Ost-in-Edhil's highest battlement, watching until "
            "your silver cloak melts into the morning mist along the Glanduin. Behind you lie the "
            "Sixteen gleaming quietly in their vaults and the Three hidden like secret stars behind "
            "elven stone. Ahead, far beyond the Gap of Calenardhon and the swift green Anduin, "
            "the black ash-plains of Gorgoroth wait beneath the rising pillars of Barad-dûr, and "
            "inside Mount Doom the volcanic throat of Sammath Naur roars for the final casting. "
            "As the holly-trees thin into bare moorland, you decide how to carry Eregion's legacy "
            "into the fire."
        ),
        "options": [
            {
                "text": "Shed the patient guise of Annatar mile by mile as you cross the southern moors, kindling your whole spirit for the forging of the One Ring in Sammath Naur.",
                "reactions": [
                    {
                        "text": "By the time the shadow of the Ephel Dúath rises across the eastern sky, the gentle tutor of Ost-in-Edhil is gone like winter frost in sun. Every alloy-law, every hidden keystone, and every measure of your own vast fëa converges now upon a single golden band in Orodruin's heart.",
                        "next": "enc_201",
                        "activate_spools": ["spool_14_war_elves"],
                        "deactivate_spools": ["spool_13_eregion_rings"],
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.45, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "The air grows warm with distant sulphur as your grey steed crosses the desolate plains toward Mordor. Behind you, Eregion believes it has won an endless autumn; ahead, the dark furnace waits to turn three centuries of silver craft into sovereign iron.",
                        "next": "enc_201",
                        "activate_spools": ["spool_14_war_elves"],
                        "deactivate_spools": ["spool_13_eregion_rings"],
                        "des": ("Morgoth_Echo", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Spurring south under iron clouds, you feel the Nine and Seven hum faintly far behind your shoulders like tuned harp-strings awaiting the master-hand. When the Black Speech rings inside Sammath Naur, all Middle-earth will answer.",
                        "next": "enc_201",
                        "activate_spools": ["spool_14_war_elves"],
                        "deactivate_spools": ["spool_13_eregion_rings"],
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.45, 0.04, ("Ring_Anchor", 0.30, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Keep the bright mask of Annatar intact even along the black ash-roads, resolving to govern Middle-earth through radiant order rather than Morgothian ruin.",
                "reactions": [
                    {
                        "text": "You hold fast to the clean white proportions learned in Ost-in-Edhil, swearing that your Master Ring will bind the world into stainless peace rather than ash. Even beneath Orodruin's red glow, your hands remain steady as an Aulëan architect's.",
                        "next": "enc_201",
                        "activate_spools": ["spool_14_war_elves"],
                        "deactivate_spools": ["spool_13_eregion_rings"],
                        "des": ("Order_Chaos", 0.50, "FairForm_Terror", 0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.12),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "Looking back once from the frost-white southern ridge where Ost-in-Edhil's distant spires gleam tiny against the snows of Caradhras, you whisper that Celebrimbor will surely understand your grand design once the Nineteen bow together in seamless harmony.",
                        "next": "enc_201",
                        "activate_spools": ["spool_14_war_elves"],
                        "deactivate_spools": ["spool_13_eregion_rings"],
                        "des": ("Craft_Sorcery", 0.45, "pCelebrimbor_Craft", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Ring_Anchor", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your polished fair form still shines unscarred beneath pale stars when the black iron gates of Mordor swing inward before you — yet the mountain's roaring smoke already tests how long luminous radiance can survive beside absolute command.",
                        "next": "enc_201",
                        "activate_spools": ["spool_14_war_elves"],
                        "deactivate_spools": ["spool_13_eregion_rings"],
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", -0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Ring_Anchor", -0.08),
                            ("pMelian_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Carry Celebrimbor's sprig of frost-touched holly inside your breastplate all the way to Orodruin, refusing to forget the brotherhood you are about to shatter.",
                "reactions": [
                    {
                        "text": "The green holly-leaf dries brittle inside your iron satchel as Gorgoroth's hot wind greets your brow, yet its quiet scent of Eregion's bright workshops lingers beside the roar of molten rock — a sharp witness as the War of the Elves and Sauron begins.",
                        "next": "enc_201",
                        "activate_spools": ["spool_14_war_elves"],
                        "deactivate_spools": ["spool_13_eregion_rings"],
                        "des": ("Domination_Mercy", -0.50, "pCelebrimbor_Fair", 0.45, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pCelebrimbor_Fair", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", -0.06),
                        ],
                    },
                    {
                        "text": "Turning away from the last distant glimpse of Eregion's silver domes, you acknowledge with bitter clarity that love of craft and hunger for dominion can no longer share one throne. Ahead lies Sammath Naur and the reckoning of an Age.",
                        "next": "enc_201",
                        "activate_spools": ["spool_14_war_elves"],
                        "deactivate_spools": ["spool_13_eregion_rings"],
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.45, 0.08, ("Domination_Mercy", 0.0, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "At the threshold of the Mountain of Fire you let the brittle holly-sprig fall into a cleft of glowing slag, watching white ash curl upward as you step toward the anvil that will bind the world.",
                        "next": "enc_201",
                        "activate_spools": ["spool_14_war_elves"],
                        "deactivate_spools": ["spool_13_eregion_rings"],
                        "des": ("Ring_Anchor", 0.45, "Morgoth_Echo", 0.45, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pCelebrimbor_Fair", -0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_13_encounters(start_index: int = 184) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_13_eregion_rings",
        specs=SPOOL_13_SPECS,
        start_creation_index=start_index,
        act_num=13,
    )
