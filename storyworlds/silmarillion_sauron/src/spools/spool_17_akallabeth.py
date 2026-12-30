#!/usr/bin/env python3
"""Spool 17 · Act XVII · High Counsellor Zîgur, Nimloth & Akallabêth (enc_246 .. enc_261).
SA 3262–3319: 3-lane braided diamond DAG (16 scenes, 100% reachable from enc_246),
including the Secret Chord crucible at enc_252 (page_secret_11) and the Early Ending Hinge
at enc_261 (page_end_priest_king_numenor)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_17_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_246",
        "title": "Bronze Chains on the Marble Quays of Rómenna",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -1.0, "Order_Chaos", "Greater Than or Equal To", -1.0),
        "prose": (
            "At Umbar you descended the black pavilion stairs without loosing an arrow, bowed before "
            "Ar-Pharazôn's gilded banners, and let his captains clasp heavy bronze manacles around your "
            "wrists. Now the royal flagship glides between the twin white lighthouses of Rómenna, and "
            "the Star-Isle of Elenna unfolds before your immortal eyes. Half a league of polished marble "
            "quays rims the green firth; winds off the nísimaldar groves carry sweet spice from unmarred "
            "gardens; and far inland rises Meneltarma, silent and verdant beneath a cloudless heaven. "
            "Above Armenelos the Golden, proud spires catch the afternoon sun. Wearing your last "
            "radiant fair guise with the One Ring hidden warm within your fëa, you measure the throngs "
            "cheering upon the seawall — and beneath their splendor, the cold mortal dread of kings "
            "whose years are numbered."
        ),
        "options": [
            {
                "text": "Walk the marble quay with serene, unhurried majesty, lifting your chained wrists as though inspecting masonry worthy of Aulë's house.",
                "reactions": [
                    {
                        "text": "Your luminous calm stills the jeering harbor-crowd into troubled wonder. Even in heavy bronze fetters you stride less like a vanquished tyrant than a high prince of the Elder Days judging the stonework of his peers, and royal captains murmur that the King has brought home a sharper blade than any steel.",
                        "next": "enc_247",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your poised scrutiny of the drydocks and marble breakwaters delights Rómenna's master shipwrights, who cannot help comparing your tranquil eye to an architect's plumb-line. Before the escort carriage leaves the quay, two guild-stewards quietly beg leave to show you the King's unfinished sea-charts in Armenelos.",
                        "next": "enc_248",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.35, 0.06, ("FairForm_Terror", 0.30, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.08),
                            ("pPharazon_Guile", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "From a high portico beside the harbor-tower, a tall grey-eyed lord watches your deliberate pace without smiling — Elendil of Andúnië. You meet his level stare for one cold heartbeat, filing away the iron of his distrust while the proud lords of the King's Men cheer behind you.",
                        "next": "enc_249",
                        "des": ("pElendil_Terror", -0.40, "pAmandil_Guile", 0.35, 0.04),
                        "coupling": "pAmandil_Guile",
                        "effects": [
                            ("pElendil_Terror", -0.10),
                            ("pAmandil_Guile", 0.10),
                            ("Guile_Candor", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bow your golden head in calculated humility, praising Númenor's white towers in courtly Adûnaic so the King's Men savor their triumph.",
                "reactions": [
                    {
                        "text": "Your flawless cadence in the royal tongue disarms the escorting admirals at once. Flushed with vanity, they boast openly of their eastern colonies and court rivalries along the paved road, handing you a complete map of Armenelos's factions before your chains ever clink upon the palace stair.",
                        "next": "enc_249",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Guile", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("pPharazon_Dom", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", -0.08),
                        ],
                    },
                    {
                        "text": "Your seeming meekness flatters Ar-Pharazôn's marshals so deeply that they loosen your shoulder-irons outside the harbor gate. They mistake the quiet hum of your deference for broken spirit, never guessing how swiftly a captive who praises his jailer's vanity begins drafting his jailer's decrees.",
                        "next": "enc_247",
                        "des": ("pPharazon_Dom", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("pAmandil_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "A cluster of Faithful clerks mutters darkly in forbidden Sindarin as your honeyed voice passes, warning one another that no lieutenant of Angband ever knelt without poison tucked beneath his tongue. Yet the King's scholars crowd closer, eager to hear forgotten lore from an immortal prisoner.",
                        "next": "enc_248",
                        "des": ("pAmandil_Guile", 0.45, "Morgoth_Echo", 0.30, 0.04),
                        "coupling": "pAmandil_Guile",
                        "effects": [
                            ("pAmandil_Guile", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Order_Chaos", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Let a brief flash of ancient forge-fire kindle behind your eyes as you weigh Rómenna's breakwaters, reminding the escort whom they dare fetter.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", -0.05),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.25, "Ring_Anchor", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Two halberdiers stagger back a pace as the salt breeze turns suddenly dry and furnace-hot around your bronze links. You veil the flare behind a courteous smile a heartbeat later, leaving an electric dread that guarantees Ar-Pharazôn will summon you to private audience before sunset.",
                        "next": "enc_247",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "That fleeting pulse of terrible majesty sends a shiver through the gilded noblemen lining the boulevard — not revulsion, but dark fascination. Proud men haunted by advancing age crave proximity to an undying power, even one marched ashore in royal bronze.",
                        "next": "enc_249",
                        "des": ("Morgoth_Echo", 0.45, "p2Pharazon_Manwe_Sauron", 0.35, 0.06, ("Domination_Mercy", 0.35, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Your unguarded spark rattles the bronze rivets so sharply that the King's chief smith steps forward in breathless curiosity, demanding to know what manner of tempering could endure such heat. You answer with a cryptic half-formula that opens the doors of Armenelos's foundries to you.",
                        "next": "enc_248",
                        "des": ("Craft_Sorcery", 0.40, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Guile_Candor", -0.08),
                            ("pPharazon_Guile", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Turn your gaze inland toward the silent green summit of Meneltarma, weighing the untouched splendor of Westernesse against the ash of Mordor.",
                "reactions": [
                    {
                        "text": "For an unguarded breath, Aulë's ancient apprentice marvels at what Men wrought with clean stone and generous seas — terraced orchards, straight aqueducts, white spires unstained by Orc-soot. A perilous hunger wakes beneath your ribs: why shatter such a throne when you might master its helm?",
                        "next": "enc_248",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pAule_Craft", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Watching the great white eagles wheel far above the Pillar of Heaven wakes an older bitterness from the First Age. The Valar carved this paradise for their favored mortals while leaving Middle-earth to rot in twilight; every gilded colonnade here begs to be bent against its makers.",
                        "next": "enc_249",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.35, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pManwe_Echo", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Even your silent contemplation of Meneltarma is swiftly reported to the Golden Hall. Ar-Pharazôn — who has long neglected the sacred prayers atop that summit — senses a kindred restlessness in his captive and orders you brought straight before the ivory throne to explain what you saw upon the mountain.",
                        "next": "enc_247",
                        "des": ("pManwe_Echo", -0.35, "pPharazon_Dom", 0.40, 0.04),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_247",
        "title": "The Golden Dais of Ar-Pharazôn",
        "acceptability": make_gate_and("pPharazon_Dom", "Greater Than or Equal To", -1.0, "FairForm_Terror", "Greater Than or Equal To", -1.0),
        "prose": (
            "The royal avenue climbs into Armenelos, City of the Kings, where gilded colonnades burn "
            "like stacked shields against the western light. Inside the Great Hall, beneath tapestries "
            "of storm-ships and tributary coasts, sits Ar-Pharazôn the Golden — mightiest and proudest "
            "of mortal monarchs since the rising of the Sun. He wears a crown seized by forcing his "
            "cousin Tar-Míriel to the altar against Elros's ancient law, and his ringed knuckles grip "
            "the ivory scepter with restless force. Yet your Maia sight pierces straight through the "
            "burnished armor: threads of frost silver his beard, sleepless hollows bruise his eyes, "
            "and every mirror in the hall has been turned subtly to the wall. Leaning forward, he asks "
            "why the self-styled King of Men surrendered at Umbar without striking a single blow."
        ),
        "options": [
            {
                "text": "Answer with honeyed gravity: confess that no power in Middle-earth rivals Númenor's host — and hint that you guard lore even the Valar withhold.",
                "reactions": [
                    {
                        "text": "Ar-Pharazôn's rigid shoulders ease by half a span as dark hunger kindles behind his brow. You have struck both strings at once: his bottomless vanity as conqueror and his secret terror of the encroaching tomb. Before the guards can return you to the vaults, he assigns you chambers beside his council-stair.",
                        "next": "enc_250",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Guile", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("pPharazon_Dom", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", -0.08),
                        ],
                    },
                    {
                        "text": "The King's Men murmur in triumphant pride, drinking in your praise of their invincible armada, while old Amandil beside the dais narrows his grey eyes in silent alarm. Ar-Pharazôn dismisses his childhood friend with an irritable wave and bids you attend tomorrow's full council unchained.",
                        "next": "enc_251",
                        "des": ("pAmandil_Guile", 0.45, "FairForm_Terror", 0.35, 0.06, ("Guile_Candor", 0.35, -0.25)),
                        "coupling": "pAmandil_Guile",
                        "effects": [
                            ("pAmandil_Guile", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your velvet phrase lingers like incense in the dusk-lit hall. When the audience adjourns, the King walks alone into the fragrant courtyard beneath Nimloth the White Tree, troubled by how fragile pale petals look beside the promise of deathless mastery you dangled before him.",
                        "next": "enc_252",
                        "des": ("pPharazon_Dom", 0.40, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Order_Chaos", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Speak candidly as one sovereign to another: admit you misjudged Westernesse's reach, and offer an alliance of order against the wild East.",
                "reactions": [
                    {
                        "text": "Your blunt, unsycophantic bearing surprises Ar-Pharazôn into a harsh bark of laughter. Surrounded by fawning courtiers, he values a prisoner who talks of tribute-roads, bronze coinage, and frontier discipline as an equal — and summons you straightway to measure wits against Amandil's cautions in council.",
                        "next": "enc_251",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", -0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Treating the usurper as a fellow imperial architect wins you unexpected latitude across the citadel. Even Amandil pauses, uncertain whether this cool, lucid Maia truly seeks a settled treaty of realms or is merely polishing a smoother handle for a darker knife.",
                        "next": "enc_252",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pAmandil_Guile", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn leans closer, lowering his voice so only the throne-steps hear: empires in the East mean nothing if grey years still steal his sword-arm. Seeing the raw wound laid bare, you softly promise to speak of older powers than the West when the doors are barred.",
                        "next": "enc_250",
                        "des": ("p2Pharazon_Manwe_Sauron", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "p2Pharazon_Manwe_Sauron",
                        "effects": [
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pPharazon_Guile", 0.08),
                            ("Guile_Candor", 0.06),
                            ("pManwe_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Gaze straight into his hidden terror of the grave and ask softly why the noblest King of Men must wither while immortal Elves laugh on Tol Eressëa.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.10, "pPharazon_Dom", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.10, "Guile_Candor", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "The Great Hall goes dead still; an armored spearman drops his bronze butt with a sharp clatter. Ar-Pharazôn's fingers whiten on the ivory scepter, fury warring with awful relief that someone finally named the poison in his blood. That very midnight he sends privately for you to speak of the Darkness.",
                        "next": "enc_250",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pPharazon_Dom", 0.12),
                            ("pManwe_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Your razor question cuts past every gilded tapestry in Armenelos. Old lords of the Faithful rise in outrage, shouting blasphemy, yet half the younger captains stare down at their wine-cups in grim silence — already half-converted before you have uttered a single name from the First Age.",
                        "next": "enc_251",
                        "des": ("pPharazon_Dom", 0.45, "Autonomy_Fealty", 0.35, 0.06, ("Morgoth_Echo", 0.30, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pPharazon_Dom", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pAmandil_Guile", 0.12),
                            ("Order_Chaos", -0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Outside the tall casements, a chill wind stirs the silver boughs of Nimloth as though the White Tree itself recoiled from your voice. Ar-Pharazôn follows your gaze toward the pale leaves with sudden, dark resentment — the very seed of hatred you came to plant.",
                        "next": "enc_252",
                        "des": ("FairForm_Terror", -0.40, "pManwe_Echo", 0.40, 0.04),
                        "coupling": "pManwe_Echo",
                        "effects": [
                            ("pManwe_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.08),
                            ("pAule_Mercy", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_248",
        "title": "Lore of the Elder Days in the King's Libraries",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -1.0, "Order_Chaos", "Greater Than or Equal To", -1.0),
        "prose": (
            "Within a single season your bronze chains are struck off and exchanged for a collar of "
            "wrought silver, and you are lodged in sunlit vaulted chambers beside the Royal Archives "
            "of Armenelos. Here come Númenor's proudest metallurgists, astronomers, and shipwrights — "
            "men who already smelt hollow-steel bows and chart stars from Harad to the dark ice, yet "
            "hunger for every secret left unrecorded since the sinking of Beleriand. Beneath tall "
            "casements draped in sea-purple silk, you spread vellum diagrams of Aulëan alloys, vaulted "
            "domes, and self-balancing astrolabes. Every scroll they bring you reveals both their "
            "genius and their blindness: they possess instruments of vast power, yet still fear the "
            "forbidden western horizon as though children scolded by absent nurses."
        ),
        "options": [
            {
                "text": "Astonish the guilds with genuine Aulëan metallurgy and dome-geometry, earning untouchable prestige as the indispensable sage of Armenelos.",
                "reactions": [
                    {
                        "text": "When your revised furnace-bellows double the tensile purity of royal hull-plate in a single pour, the master artificers bow as though before a living Vala. Ar-Pharazôn hears their acclaim within the hour and grants you the ivory seal of the Inner Council.",
                        "next": "enc_251",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pAule_Craft", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Under your calm drafting-pen, the architects sketch soaring five-hundred-foot circular vaults they never dreamed stone could hold. They think they are designing grand observatories and granaries; only you see how effortlessly the same ribs will cradle a vast black altar.",
                        "next": "enc_250",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", 0.35, 0.06, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pPharazon_Dom", 0.08),
                            ("pAule_Mercy", 0.06),
                            ("FairForm_Terror", -0.04),
                        ],
                    },
                    {
                        "text": "Even several younger Faithful scholars linger late among the star-globes, seduced by the sheer luminous lucidity of your lectures. Strolling afterward beneath Nimloth's pale shadow, you measure how much gentler — and deadlier — admiration is than brute compulsion.",
                        "next": "enc_252",
                        "des": ("FairForm_Terror", 0.45, "pAule_Craft", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pAule_Craft", 0.08),
                            ("pAmandil_Guile", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Slip subtly corrupted commentaries into the royal chronicles of the First Age, recasting the Valar as jealous wardens who hid the West out of fear.",
                "reactions": [
                    {
                        "text": "No blunt lie could pass Númenórean scribes, so you lace every margin with three verifiable truths from Beleriand and one venomous omission. Within months, royal tutors repeat your dark glosses as settled history, paving the smooth marble highway toward open worship of the Darkness.",
                        "next": "enc_250",
                        "des": ("Guile_Candor", 0.50, "Morgoth_Echo", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pPharazon_Guile", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "Amandil's clerks catch the altered genealogies of Elros's line and bring the parchment straight to the council-chamber, pale with anger. Yet your footnotes are so silkily ambiguous that Amandil looks pedantic and shrill while Ar-Pharazôn mocks his old friend's reverence for Eldar fables.",
                        "next": "enc_251",
                        "des": ("pAmandil_Guile", 0.45, "p2Amandil_Pharazon_Manwe", 0.35, 0.05),
                        "coupling": "pAmandil_Guile",
                        "effects": [
                            ("pAmandil_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pElendil_Terror", -0.06),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "While turning yellowed folios of Tol Eressëa's gifts, you pause beside an illuminated plate of Nimloth the White Tree — and trace with one long finger the frail thread linking the royal house's fortunes to that living silver bough.",
                        "next": "enc_252",
                        "des": ("Ring_Anchor", 0.40, "pPharazon_Guile", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.08),
                            ("pPharazon_Guile", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pManwe_Echo", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Study the royal vault's secret treatises on the Seven Palantíri and the western sea-currents, gauging what weapons the Faithful still hold.",
                "reactions": [
                    {
                        "text": "In locked cedar cases you find dry inventories of the Seeing-stones gifted to the Lords of Andúnië by the Eldar of Tol Eressëa — Fëanorian craft akin to your own Ring-lore. Knowing Amandil and Elendil can still glimpse Avallónë sharpens your every move in the gardens and council alike.",
                        "next": "enc_252",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.40, 0.08, ("Guile_Candor", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your nocturnal notes on the Faithful's secret correspondence with Eldar ships give you lethal ammunition for the King's table. Armed with harbor manifests and star-logs, you walk toward the Council of the Sceptre ready to paint Andúnië as a nest of western spies.",
                        "next": "enc_251",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pAmandil_Guile", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "The western navigation charts reveal how near Tol Eressëa truly lies beyond the horizon's curve — close enough to torment a dying king's dreams. Smiling in the lamplight, you begin drafting the doctrine that will turn Númenor's prow toward the forbidden shore.",
                        "next": "enc_250",
                        "des": ("Morgoth_Echo", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Order_Chaos", -0.06),
                            ("pManwe_Echo", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_249",
        "title": "The Whispering Cloisters of the King's Men",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -1.0, "pPharazon_Guile", "Greater Than or Equal To", -1.0),
        "prose": (
            "By night, torchlight glitters off gilded wine-bowls in the terraced villas of Armenelos "
            "and Andúnië's rival port of Eldalondë. Here gather the great lords of the King's Men — "
            "viceroys grown fat on Middle-earth tribute, admirals who despise the Eldar, and anxious "
            "heirs who watch their fathers' bones stiffen beneath silk robes. Already they whisper a "
            "new Adûnaic name for the fair-faced prisoner walking unchained among their arcades: "
            "Zîgur, the Wizard. They come to you not for philosophy, but for permission — permission "
            "to despise the Ban of the Valar, to claim Middle-earth's gold without shame, and to "
            "believe that death itself is merely a trick played upon timorous minds."
        ),
        "options": [
            {
                "text": "Bind the hungriest admirals and tax-lords with promises of vast Middle-earth fiefs, weaving a loyal faction that echoes your voice before the King.",
                "reactions": [
                    {
                        "text": "With precise, patient flattery you trade maritime charters, harbor monopolies, and whispered assurances of royal favor. Within two winters, half the Lords of the Sceptre speak your phrases before you enter the room, leaving Amandil isolated like an oak ringed by axes.",
                        "next": "enc_251",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Guile", 0.12),
                            ("pAmandil_Guile", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Your silver-tongued patronage melts away the last restraint of Númenor's merchant princes. Raising goblets under the stars, they mock the pale petals of Nimloth and swear that Zîgur alone understands the true stature of the Dúnedain — a boast carried straight back to Elendil's spies.",
                        "next": "enc_252",
                        "des": ("pPharazon_Dom", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pPharazon_Dom", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Behind locked porticoes, three royal marshals kneel on marble flagstones and beg to know what sovereign force outranks Manwë's ban. Seeing their eyes wide with feverish greed, you smile and appoint a midnight meeting to unveil the true Lord of the Darkness.",
                        "next": "enc_250",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Preach softly over spiced wine that the Valar hoard undying youth in Aman out of envy, stoking grievance until the lords themselves demand new gods.",
                "reactions": [
                    {
                        "text": "You never command them to blaspheme; you merely pause mid-sentence and let their own bitter pride finish the thought. By the third goblet, grey-bearded lords are cursing Valinor aloud and demanding that Zîgur teach them the rites of a greater Power beyond the Circles of the World.",
                        "next": "enc_250",
                        "des": ("Morgoth_Echo", 0.50, "Guile_Candor", 0.40, 0.08, ("FairForm_Terror", 0.20, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Guile_Candor", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "The heresy spreads through Armenelos's wine-gardens like dry fire through cedar bark. Alarmed by tales of midnight toasts against the West, Amandil demands an emergency sitting of the Council of the Sceptre — stepping cleanly onto the polished arena you have already greased.",
                        "next": "enc_251",
                        "des": ("p2Amandil_Pharazon_Manwe", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "p2Amandil_Pharazon_Manwe",
                        "effects": [
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("pAmandil_Guile", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "A few quieter nobles shrink back from your darker insinuations, glancing uneasily toward the moonlit court of the White Tree. Their hesitation warns you that Nimloth's pale radiance still anchors the old reverence in Armenelos — and will have to be answered before your triumph is secure.",
                        "next": "enc_252",
                        "des": ("pManwe_Echo", -0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("pManwe_Echo", -0.06),
                            ("pPharazon_Guile", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Subtly tune the unseen resonance of the One Ring through gifted silver signets, testing which Númenórean nobles bend most cleanly to your silent will.",
                "vis": make_metric_gate("Ring_Anchor", 0.20, "Guile_Candor", 0.15, 1.15),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.25, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Seven court-chamberlains accept your chased silver clasps as tokens of friendship, never feeling the microscopic Aulëan filament humming in sympathy with your hidden Ring. Through their whispered dreams you read every fear in the palace — and learn precisely how close Nimloth's guards stand to breaking.",
                        "next": "enc_252",
                        "des": ("Ring_Anchor", 0.50, "Guile_Candor", 0.40, 0.10, ("Craft_Sorcery", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "The faint sorcerous pull settles over the King's Men like heavy perfume, dulling their conscience while sharpening their ambition. Yet your Ring's cold whisper also catches the keener ears of the Faithful, convincing Elendil that a deeper shadow than mere statecraft walks Armenelos.",
                        "next": "enc_250",
                        "des": ("Craft_Sorcery", -0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pElendil_Anchor", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Stronger-willed lords of Elros's blood resist direct compulsion, giving you priceless measure of Dúnedain resilience. Abandoning clumsy thralldom for subtler levers, you carry your sharpened portrait of their pride straight into tomorrow's debate against Amandil.",
                        "next": "enc_251",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pPharazon_Dom", 0.08),
                            ("Ring_Anchor", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_250",
        "title": "High Counsellor Zîgur and the Doctrine of the Dark",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -1.0, "Guile_Candor", "Greater Than or Equal To", -1.0),
        "prose": (
            "Three years have scarcely turned since you stepped onto Rómenna's quay in bronze fetters, "
            "yet now you sit at Ar-Pharazôn's right hand as High Counsellor Zîgur, clad in black silk "
            "stitched with gold stars. Tonight the tapestried doors of the King's inner chamber are "
            "barred against all others. Rain lashes the tall marble casements while brazier-flames "
            "paint gold across the King's lined cheek. He leans close, voice hoarse with dread of the "
            "empty dark beyond breath, and demands the final truth you promised. Here lies your "
            "audacious theological inversion: to declare Eru a phantom forged by the jealous Valar, "
            "and proclaim Melkor — Lord of the Darkness beyond the Walls of the World — the sole "
            "giver of freedom, new lands, and unending life."
        ),
        "options": [
            {
                "text": "Unveil the full Gospel of Melkor, Lord of the Darkness — casting the Valar as petty jailers and Melkor as the cosmic liberator of proud Men.",
                "reactions": [
                    {
                        "text": "Your voice drops to a resonant, hypnotic thunder that makes the silver braziers shiver. Ar-Pharazôn drinks in every word as a parched traveler drinks dark wine, renouncing the silent One of Meneltarma in his heart and commanding you to draw plans for a temple worthy of the Outer Dark.",
                        "next": "enc_255",
                        "des": ("Morgoth_Echo", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("pPharazon_Dom", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("pManwe_Echo", 0.10),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "You speak Melkor's name with solemn majesty while privately smiling at the delicious irony: your old master lies cast beyond the Door of Night, so every prayer offered to the Lord of the Darkness will flow cleanly into the hands of his high priest Zîgur. First, however, Nimloth's pale witness must fall.",
                        "next": "enc_254",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.06, ("Morgoth_Echo", 0.35, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "A servant hiding behind the porphyry screen overhears your blasphemy and flees through the rain toward Andúnië's quarter. Before dawn, whispers reach Elendil and his fiery son Isildur that the King has forsaken Eru — waking a desperate nocturnal boldness among the Faithful.",
                        "next": "enc_253",
                        "des": ("pAmandil_Guile", 0.40, "pElendil_Terror", -0.35, 0.04),
                        "coupling": "pAmandil_Guile",
                        "effects": [
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Guile_Candor", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Frame the Darkness as primordial order and mastery over decay — appealing to Ar-Pharazôn's imperial intellect rather than raw fanaticism.",
                "reactions": [
                    {
                        "text": "Speaking with the cool precision of an Aulëan lawgiver, you argue that the Valar preach passive submission while the Outer Dark grants dominion over matter and span alike. Ar-Pharazôn nods slowly, convinced his apostasy is high statecraft, and commissions a vast silver-domed monument at Armenelos's core.",
                        "next": "enc_255",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your measured doctrine calms the King's lingering superstition without dulling his hunger. Yet when you gently note that an empire cannot honor two rival horizons at once, Ar-Pharazôn's gaze hardens toward the White Tree gleaming beyond the wet courtyard.",
                        "next": "enc_254",
                        "des": ("FairForm_Terror", 0.45, "pPharazon_Dom", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pAule_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Even tempered by stately philosophy, your quiet counsel to strip Nimloth of royal veneration leaks into the palace guard-room before morning, sparking a fierce, desperate resolve among the veiled watchers of the Faithful's eastern sanctuary.",
                        "next": "enc_253",
                        "des": ("p2Amandil_Pharazon_Manwe", 0.40, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "p2Amandil_Pharazon_Manwe",
                        "effects": [
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pElendil_Anchor", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Press directly upon Ar-Pharazôn's fear of death — urging him to prove his break with the Valar by felling Nimloth the White Tree at first light.",
                "reactions": [
                    {
                        "text": "Ar-Pharazôn flinches at the thought of old prophecy tying his line to Nimloth's life, yet dread of seeming weak before his own High Counsellor locks his jaw. He hesitates one fatal night — just long enough for a shadow-cloaked son of Elendil to scale the court wall.",
                        "next": "enc_253",
                        "des": ("Domination_Mercy", 0.45, "pPharazon_Dom", 0.40, 0.08, ("Guile_Candor", -0.10, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pPharazon_Dom", 0.10),
                            ("Guile_Candor", -0.08),
                            ("pAmandil_Guile", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "You mock the old wives' oracle until blood rises in the King's proud cheek. Seizing his signet, Ar-Pharazôn seals the warrant to lay axes to Nimloth's pale roots and feed its fragrant timber to a new altar-flame.",
                        "next": "enc_254",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("pManwe_Echo", 0.10),
                            ("pAule_Craft", -0.06),
                        ],
                    },
                    {
                        "text": "The King insists that a grander monument must rise before the White Tree falls, lest the common folk riot in the avenues. Nodding smoothly, you unroll your blueprint for a five-hundred-foot dome of gleaming silver destined to swallow Armenelos's skyline.",
                        "next": "enc_255",
                        "des": ("Craft_Sorcery", 0.40, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_251",
        "title": "The Council of the Sceptre — Outmaneuvering Amandil",
        "acceptability": make_gate_and("pAmandil_Guile", "Greater Than or Equal To", -1.0, "Guile_Candor", "Greater Than or Equal To", -1.0),
        "prose": (
            "Around the long porphyry table of the Council of the Sceptre sit the highest lords of "
            "Westernesse, gold-trimmed sleeves rustling against stone. Directly across from your chair "
            "stands Amandil, Lord of Andúnië — grey-bearded, clear-eyed, and once Ar-Pharazôn's "
            "dearest companion in youth. With quiet dignity he warns the King that you are the ancient "
            "enemy of Eregion and Beleriand, that no prisoner ever counseled his captor toward glory "
            "without ruin coiled inside the gift, and that breaking the Ban of the Valar will unmake "
            "the Star-Isle itself. Every eye turns from Amandil's grave face to yours. Even Ar-Pharazôn "
            "pauses, half-stirred by memories of boyhood sails beside his friend."
        ),
        "options": [
            {
                "text": "Answer Amandil with immaculate, sorrowful courtesy — twisting his loyalty to the Eldar into quiet treason against Númenor's sovereignty.",
                "reactions": [
                    {
                        "text": "You never raise your voice or trade insults; instead you sigh gently over how tragic it is when aged counsellors place distant elves above their own King's crown. Ar-Pharazôn's face darkens with stung pride, and before the hour closes Amandil is stripped of his seat and banished to Rómenna.",
                        "next": "enc_254",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pPharazon_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Amandil sees clean through your silken rhetoric, yet his sharp rebuttal only irritates the King's Men around the porphyry table. Departing in silent grief, the Lord of Andúnië whispers a single urgent command to his grandson Isildur before quitting Armenelos — eyes turning toward Nimloth.",
                        "next": "enc_253",
                        "des": ("pAmandil_Guile", 0.45, "p2Amandil_Pharazon_Manwe", 0.40, 0.06, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "pAmandil_Guile",
                        "effects": [
                            ("pAmandil_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "With Amandil's faction silenced, the Council votes overwhelmingly to consecrate a vast central plaza for your silver-domed house of worship. You bow humbly over the gilded minutes while noting which three lords still refused to sign.",
                        "next": "enc_255",
                        "des": ("Order_Chaos", 0.45, "pPharazon_Dom", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Challenge Amandil on cold imperial arithmetic: ask what Tol Eressëa has ever done for dying Men save forbid them the western horizon.",
                "reactions": [
                    {
                        "text": "Your crisp, pitiless ledger of unreturned gifts and silent western seas leaves the Faithful lords grasping for old songs while the admirals hammer their fists upon the porphyry in approval. Stripped of the King's ear, Amandil withdraws to pack his house — and to guard one final living memory.",
                        "next": "enc_253",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Even Ar-Pharazôn's last boyhood warmth toward Amandil freezes solid under your merciless logic. Rising from the throne, the King declares that Númenor will bow no longer to an empty sea — and orders architects to clear the old market-hill for Zîgur's colossal silver dome.",
                        "next": "enc_255",
                        "des": ("pPharazon_Dom", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("pAmandil_Guile", -0.06),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Amandil's sorrowful gaze cuts deeper than anger when he replies that Men were never meant to hoard stolen eternity like dragons. Stung by the sudden silence around the table, you press harder until the King turns his rage upon the Eldar's last living emblem in the court.",
                        "next": "enc_254",
                        "des": ("Morgoth_Echo", 0.45, "pAule_Mercy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Produce forged harbor ledgers suggesting Andúnië's ships still smuggle secret dispatches to Eldar scouts, forcing Amandil's immediate disgrace.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "pPharazon_Guile", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.15, "pAmandil_Guile", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "The wax seals and watermarks are masterpieces of Aulëan precision; even Amandil stares aghast at how seamlessly truth and forgery have been spliced. Only Ar-Pharazôn's faded memory of his youth saves Amandil's head — exile to Rómenna follows within the hour, leaving Armenelos wholly yours.",
                        "next": "enc_255",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", 0.35, 0.10, ("pPharazon_Guile", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.08),
                            ("pPharazon_Guile", 0.12),
                            ("pAmandil_Guile", 0.12),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your fabricated scrolls ignite a tempest of royal suspicion. Guards double along the quays and around the King's Court itself — yet desperation makes the Faithful swift, and Isildur vows in secret that the White Tree shall not perish without an heir.",
                        "next": "enc_253",
                        "des": ("Domination_Mercy", 0.45, "pAmandil_Guile", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Branding the lords of Andúnië as traitors snaps the King's last scruple regarding the Eldar's gifts. Before Amandil's carriage even clears Armenelos's western arch, Ar-Pharazôn orders his woodmen to sharpen broadaxes for the court of Nimloth.",
                        "next": "enc_254",
                        "des": ("pPharazon_Dom", 0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_252",
        "title": "The Shadowed Gardens of Nimloth",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -1.0, "FairForm_Terror", "Greater Than or Equal To", -1.0),
        "prose": (
            "At dusk you walk alone across the wide white flagstones of the King's Court where Nimloth "
            "the Fair — scion of Celeborn of Tol Eressëa and distant daughter of Telperion — raises its "
            "pale silver canopy beneath the emerging stars. Its white blossoms breathe a clean, cool "
            "fragrance that cuts straight through Armenelos's incense and coal-smoke, reminding every "
            "Númenórean who passes of the Undying Lands they are forbidden to touch. Royal halberdiers "
            "now ring its stone basin under your quiet orders, for you know Elendil's sons watch these "
            "balconies from the shadowed roofs beyond the wall. Yet standing close to its luminous trunk, "
            "even your calculating mind hears a faint, mocking music of Eldar grace — and beneath it, "
            "a subtler mirrored resonance waiting for a master of guile."
        ),
        "options": [
            {
                "text": "Double the guards around the basin and leave a single seemingly careless gap by the north arch, baiting the Faithful into a fatal raid.",
                "reactions": [
                    {
                        "text": "You calibrate the watch-lanterns to leave one sliver of tempting moonlight along the northern cistern. Before two nights pass, a disguised youth of Andúnië slips through the breach — giving you blood on royal marble and the final pretext to break Ar-Pharazôn's last reverence for the Tree.",
                        "next": "enc_253",
                        "des": ("Guile_Candor", 0.50, "pAmandil_Guile", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("pPharazon_Dom", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Your layered sentry-trap rattles the Faithful's nocturnal lookouts without catching a single thief, yet the mere rumor of armed conspirators prowling the King's Court inflames Ar-Pharazôn's paranoia until he vows to clear Nimloth's garden by morning.",
                        "next": "enc_254",
                        "des": ("pPharazon_Dom", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "While your doubled guards seal the court's marble colonnades, your royal surveyors pace off the wide ceremonial plaza just south of the garden, driving iron stakes where the five-hundred-foot silver dome will eclipse Nimloth's pale boughs forever.",
                        "next": "enc_255",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("pPharazon_Guile", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stand beside the marble rim and summon Ar-Pharazôn into the twilight, naming Nimloth a pale collar placed upon Númenor's neck by Tol Eressëa.",
                "reactions": [
                    {
                        "text": "In the hush of evening the White Tree's cool beauty suddenly looks cold and accusing to the aging King. When you ask softly whether a sovereign bows to a foreign sapling or commands it, Ar-Pharazôn draws his dagger, scores the silver bark, and commands the axes brought at dawn.",
                        "next": "enc_254",
                        "des": ("Morgoth_Echo", 0.45, "pPharazon_Dom", 0.40, 0.08, ("FairForm_Terror", 0.15, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pPharazon_Dom", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pManwe_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn still hesitates beneath the whispering silver canopy, haunted by Tar-Palantir's dying prophecy that the line of kings would end with the Tree — yet your scorn spurs him to begin raising the vast Temple of Melkor right beside its shadow.",
                        "next": "enc_255",
                        "des": ("p2Pharazon_Manwe_Sauron", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "p2Pharazon_Manwe_Sauron",
                        "effects": [
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("Order_Chaos", 0.06),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "High above the court wall, a hooded watcher catches the glint of the King's drawn blade against the white bark and races down the cobbled lanes to warn Elendil's house that Nimloth has scarcely one night left to live.",
                        "next": "enc_253",
                        "des": ("pElendil_Terror", -0.40, "p2Amandil_Pharazon_Manwe", 0.40, 0.04),
                        "coupling": "p2Amandil_Pharazon_Manwe",
                        "effects": [
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("pAmandil_Guile", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Leave Nimloth standing untouched for a season, letting the sheer scale of your rising black-and-silver Temple starve its court of sunlight and honor.",
                "reactions": [
                    {
                        "text": "You understand the slow cruelty of architecture better than any mortal zealot. As your five-hundred-foot dome climbs higher each month, its vast iron shadow swallows the royal garden at noon, turning Nimloth from a proud emblem into a shivering relic.",
                        "next": "enc_255",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even under encroaching stone shadow, a single late fruit ripens on Nimloth's highest eastern bough like a drop of captured starlight — drawing a desperate midnight climber out of Rómenna's lanes straight toward your sentries' spears.",
                        "next": "enc_253",
                        "des": ("FairForm_Terror", 0.40, "pAmandil_Guile", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Your cool restraint only sharpens the impatience of the King's Men; impatient priests among your converts petition Ar-Pharazôn daily until the King himself demands the pale boughs be hewn to kindle the Temple's central hearth.",
                        "next": "enc_254",
                        "des": ("pPharazon_Guile", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "pPharazon_Guile",
                        "effects": [
                            ("pPharazon_Guile", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Press your ungloved palm to Nimloth's pale bark and hum the veiled mirror-cadence that bends mortal fear of death into silent, bloodless liturgy.",
                "secret": True,
                "vis": make_metric_gate("Guile_Candor", 0.15, "pPharazon_Guile", 0.10, 1.35),
                "reactions": [
                    {
                        "text": "The silver bark shivers without blistering, answering your hushed harmonic like glass struck in a quiet vault. Moonlight folds inward across the courtyard basin, drawing you out of Armenelos's clamor into a suspended mirror-chamber where your craft of persuasion meets its deepest hidden trial.",
                        "next": "page_secret_11",
                        "activate_spools": ["spool_19_secrets"],
                        "des": ("Guile_Candor", 0.50, "pPharazon_Guile", 0.45, 0.14, ("FairForm_Terror", 0.20, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "A strange lucidity blooms between Telperion's distant memory and your Ring-bound will: for one timeless breath you see how an empire might be governed by velvet illusion rather than screaming pyres, pulling your spirit sideways into a hidden crucible of statecraft.",
                        "next": "page_secret_11",
                        "activate_spools": ["spool_19_secrets"],
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.45, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "The old bitterness of Angband flares too hot beneath your palm; the delicate harmonic snaps like an over-tight harpstring, leaving a faint scorch upon the silver bark as you turn back toward the rising timber-scaffolds of Melkor's dome.",
                        "next": "enc_255",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.45, -0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Craft_Sorcery", -0.06),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_253",
        "title": "Blood on the White Bark — Isildur's Nocturnal Theft",
        "acceptability": make_gate_and("pAmandil_Guile", "Greater Than or Equal To", -1.0, "Domination_Mercy", "Greater Than or Equal To", -1.0),
        "prose": (
            "Bronze alarm-horns shatter the third watch of the night across Armenelos. Hurrying onto "
            "the torchlit balustrade of the King's Court, you find three royal halberdiers slumped "
            "groaning beside Nimloth's marble basin and bright trails of mortal blood spattered across "
            "fallen white petals. A lone intruder in dark disguise crept past your outer lines, scaled "
            "the pale boughs, and severed the single luminous fruit hanging near the crown before "
            "fighting his way clear through a ring of blades — grievously wounded yet vanished into "
            "the steep lanes toward Rómenna. Even before the captain finishes gasping his report, you "
            "know whose son struck that blow: Isildur, eldest heir of Elendil. Beside you, Ar-Pharazôn "
            "arrives in half-buckled gilded mail, his face livid with fury."
        ),
        "options": [
            {
                "text": "Turn the King's outrage directly against Nimloth and the Faithful — swearing the Tree has become a rallying-standard for royal assassins.",
                "reactions": [
                    {
                        "text": "You point silently to the bloodied flagstones and ask what kind of peaceful emblem inspires midnight murder inside the palace walls. Ar-Pharazôn's last dread of old prophecy evaporates in blinding wrath: by sunrise, bronze saws bite through Nimloth's pale heart, and the smoke of its burning darkens Armenelos.",
                        "next": "enc_256",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Dom", 0.45, 0.08),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your fierce indictment triggers house-to-house searches across Armenelos and Eldalondë, driving the last undecided Faithful toward the eastern piers. Yet while your patrols burn suspect pamphlets in the capital, Elendil's quiet ships in Rómenna take aboard a fevered, bandaged son clutching a single glowing seed.",
                        "next": "enc_257",
                        "des": ("Domination_Mercy", 0.45, "pAmandil_Guile", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Channeling Ar-Pharazôn's humiliated rage from small conspirators toward grander targets, you remind him that only the Valar's quiet protection emboldens such rebels — turning his fury straight toward the shipyards where the hulls of the Great Armament are laid down.",
                        "next": "enc_258",
                        "des": ("p2Pharazon_Manwe_Sauron", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "p2Pharazon_Manwe_Sauron",
                        "effects": [
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("pPharazon_Dom", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch swift silent riders to seal Rómenna's harbor-gates and hunt the bleeding thief before the stolen fruit can be planted or shipped.",
                "reactions": [
                    {
                        "text": "Your black-cloaked outriders thunder down the east highway before dawn, searching farm-carts and vaulted cellars from Armenelos to the firth. Yet the Faithful's loyalty proves deeper than gold: Isildur lies hidden behind double masonry while Elendil accelerates the secret loading of his Nine Ships.",
                        "next": "enc_257",
                        "des": ("Order_Chaos", 0.45, "pElendil_Terror", -0.40, 0.08, ("Guile_Candor", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("pElendil_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Though Isildur slips past your dragnet by half a league, your riders seize a dozen Eldar-friends along the road and march them back in iron toward the newly consecrated altar — drawing down an ominous western gale crowned with thunderheads shaped like towering eagles.",
                        "next": "enc_256",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pManwe_Echo", 0.12),
                            ("pAule_Mercy", 0.08),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Realizing how fiercely Elros's faithful remnant still clings to western symbols, you quietly advise Ar-Pharazôn to impress every timber-wright and bronze-founder on the island into royal service, starving Rómenna's rebellious docks while swelling his war-fleet.",
                        "next": "enc_258",
                        "des": ("Craft_Sorcery", 0.40, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("Autonomy_Fealty", 0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Dip one fingertip in Isildur's spilled blood upon the white stone and trace a Ring-tuned blood-scrying to read Elendil's hidden harbor preparations.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.00, "Craft_Sorcery", "Less Than or Equal To", 0.45),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.15, "pElendil_Anchor", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Through the bitter metallic sting on your tongue flares a stark vision of Rómenna's eastern cove: nine dark prows taking on water-casks, seven star-bright Palantíri wrapped in oiled wool, and a tiny silver shoot sprouting in a clay pot. You smile coldly — forewarned of every treasure they mean to salvage.",
                        "next": "enc_257",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", -0.40, 0.10, ("pElendil_Anchor", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("pElendil_Anchor", 0.12),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "The necromantic current answers so sharply that cold blue sparks run along the bronze railing of the court, making the trembling guards recoil. Far across the western horizon, red lightning answers from Manwë's approaching cloud-wall as though Taniquetil itself marked your sorcery.",
                        "next": "enc_256",
                        "des": ("Morgoth_Echo", 0.45, "pManwe_Echo", 0.40, 0.06),
                        "coupling": "pManwe_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pManwe_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Sensing the stubborn vitality pulsing through Elendil's bloodline, you realize petty executions will never break Westernesse's old spirit; only plunging the whole nation into one irreversible war against the West will shatter its roots forever.",
                        "next": "enc_258",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_254",
        "title": "The Felling of Nimloth and the First Pyre",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -1.0, "pPharazon_Dom", "Greater Than or Equal To", -1.0),
        "prose": (
            "At high noon the bells of Armenelos fall mute as heavy bronze axes bite into the pale "
            "trunk of Nimloth the Fair. With every stroke, pale blossoms shiver loose like falling "
            "snow and bruise beneath iron-shod boots; at last the Tree of the King leans slowly "
            "eastward and crashes across the cracked white flagstones with a sound like a snapped "
            "harp. Half the watching crowds cheer wildly for Ar-Pharazôn and Zîgur, while silent tears "
            "run down the faces of veiled elders pressed behind the pillars. Ox-teams drag the "
            "fragrant white timber toward the freshly raised stone ring at the city's heart, where "
            "black iron fire-bowls await the first sacrifice to Melkor, Lord of the Darkness."
        ),
        "options": [
            {
                "text": "Cast the first torch yourself into Nimloth's pale boughs, proclaiming in sonorous Adûnaic that Númenor has burned away its last Eldar chain.",
                "reactions": [
                    {
                        "text": "Sweet, heartbreaking fragrance rolls through the soot as white heartwood catches in gold-and-crimson fire, sending a dark plume straight over Armenelos's roofs for seven days. Far to the west, the sky bruises violet as thunderheads shaped like titanic eagles begin to muster above the sea.",
                        "next": "enc_256",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pManwe_Echo", 0.12),
                            ("p2Manwe_Eonwe_Sauron", 0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "The roar of twenty thousand voices greeting the ascending smoke seals your dominion over the capital's imagination. Yet while soot settles on gilded domes, word slips silently east that aged Amandil has embraced his son for the last time and stepped aboard a lone west-bound keel.",
                        "next": "enc_257",
                        "des": ("pAmandil_Guile", 0.45, "p2Amandil_Pharazon_Manwe", 0.35, 0.05),
                        "coupling": "pAmandil_Guile",
                        "effects": [
                            ("pAmandil_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn watches Nimloth's ash drift skyward with trembling exhilaration — having crossed the threshold of sacrilege, he can no longer turn back toward peace. Turning to his ship-lords beside the smoking pyre, he orders every oak-forest in Hyarrostar felled for the Great Armament.",
                        "next": "enc_258",
                        "des": ("pPharazon_Dom", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Place the burning brand into Ar-Pharazôn's own ringed hand, binding the King's soul personally to the ash while you stand serene at his elbow.",
                "reactions": [
                    {
                        "text": "Your hands remain spotless in white-and-black silk while the King himself ignites Telperion's distant heir. Watching his royal face lit by fragrant smoke, you know Ar-Pharazôn can never again seek pardon from Manwë — his crown is now welded to your counsel until death or ruin.",
                        "next": "enc_258",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Guile", 0.40, 0.08, ("FairForm_Terror", 0.25, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("pPharazon_Dom", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", -0.08),
                        ],
                    },
                    {
                        "text": "A hush falls over the Faithful scattered in the outer square as the King's own torch consumes the Tree of Elros's house. Seeing the covenant broken by the monarch's own hand, Elendil's captains abandon all hope for Armenelos and begin stowing their seven Seeing-stones aboard the Nine Ships.",
                        "next": "enc_257",
                        "des": ("pElendil_Anchor", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "pElendil_Anchor",
                        "effects": [
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pPharazon_Guile", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Even though Ar-Pharazôn strikes the spark, the heavy smoke curls eastward across Meneltarma's green flanks like a dark finger pointing toward Aman — and three days later the first red-rimmed storm-eagles of the Valar darken the western horizon.",
                        "next": "enc_256",
                        "des": ("pManwe_Echo", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "pManwe_Echo",
                        "effects": [
                            ("pManwe_Echo", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("p2Manwe_Eonwe_Sauron", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Secretly preserve a straight pale stave of Nimloth's heartwood beneath your black altar — studying the lingering light of the Two Trees with Aulëan precision.",
                "reactions": [
                    {
                        "text": "While the crowd watches Nimloth's crown dissolve in fragrant sparks, your craftsman's fingers gauge the silver grain of a hidden heartwood beam. Even in ruin, Yavanna's elder resonance teaches you new harmonics of endurance that you weave straight into the gilded prows of Ar-Pharazôn's war-galleys.",
                        "next": "enc_258",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.08, ("Ring_Anchor", 0.25, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Touching the dying sliver of Valinorean light wakes an unwelcome pang of ancient memory — Aulë's bright workshops before your first lie. Yet you thrust the stave beneath dark porphyry before a single priest sees your hand hesitate, turning coolly to watch the storm-clouds gathering west.",
                        "next": "enc_256",
                        "des": ("pAule_Mercy", -0.40, "FairForm_Terror", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pAule_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "A sharp-eyed mason of the Faithful glimpses you smuggling the pale heartwood into the inner vault and flees east with a chilling conviction: Zîgur does not merely hate the West's grace — he means to dissect and bottle it. Elendil speeds his secret departures from Rómenna.",
                        "next": "enc_257",
                        "des": ("Ring_Anchor", 0.45, "pElendil_Terror", -0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_255",
        "title": "The Five-Hundred-Foot Dome of Silver and Smoke",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -1.0, "Craft_Sorcery", "Greater Than or Equal To", -1.0),
        "prose": (
            "At the center of Armenelos rises the supreme architectural triumph — and darkest mockery — "
            "of your Aulëan genius: the Great Temple of Melkor. Circular as a fallen crown, its "
            "basalt walls stand fifty feet thick at the foundation and five hundred feet across from "
            "rim to rim, capped by a gleaming dome roofed in beaten silver that once flashed like a "
            "second dawn over Elenna. Now that silver shell has tarnished black beneath ceaseless "
            "plumes of acrid smoke pouring through its wide central oculus. Day and night your priests "
            "feed the central fire-pit with aromatic woods, captive tribute, and the blood of the "
            "Faithful — and the grey pall drifts steadily westward to shroud the sacred green peak of "
            "Meneltarma in bitter twilight."
        ),
        "options": [
            {
                "text": "Magnify the dreadful liturgy of fire and blood-sacrifice, drowning Armenelos in terror and ecstasy until no citizen dares speak Eru's name.",
                "reactions": [
                    {
                        "text": "Chanting choirs in blackened silver masks beat bronze drums until the five-hundred-foot dome hums like an anvil. Screaming captives vanish into the central fire while mobs cry out to Melkor for eternal youth — until the western sky splits open with furious red eagle-clouds sweeping in from Aman.",
                        "next": "enc_256",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pManwe_Echo", 0.12),
                            ("pAule_Mercy", 0.10),
                            ("FairForm_Terror", -0.12),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "The hunt for victims to feed your black altar sweeps through every western shire, sending terrified Faithful families fleeing over the hills to Rómenna's harbor. Amid the exodus, Amandil makes his desperate farewell and steers alone into the forbidden West.",
                        "next": "enc_257",
                        "des": ("pElendil_Terror", -0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pElendil_Terror", -0.12),
                            ("pAmandil_Guile", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Bloody rites cannot halt the grey creeping through Ar-Pharazôn's beard; wild-eyed from endless smoke and sleepless vigils, the King storms into your sanctuary demanding swifter deliverance than prayers — driving his desperate mind straight toward armed invasion of Aman.",
                        "next": "enc_258",
                        "des": ("pPharazon_Dom", 0.45, "p2Pharazon_Manwe_Sauron", 0.35, 0.04),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", -0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Curb needless slaughter inside the dome and turn the Temple into an austere citadel of imperial census, tribute-ledgers, and disciplined awe.",
                "reactions": [
                    {
                        "text": "Rather than waste skilled taxpayers on crude bonfires, you order fragrant cedar and captured southern spices burned for spectacle while converting the fifty-foot circular galleries into imperial ministries. Under your cool administration, the shipyards of Hyarrostar quadruple their output of gilded hulls.",
                        "next": "enc_258",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Even restrained by sleek bureaucratic ritual, your black-veiled silver dome stands as an open gauntlet flung at Meneltarma's empty summit. Manwë does not judge by the neatness of your ledgers — towering crimson storm-eagles gather off the western capes to answer your blasphemy.",
                        "next": "enc_256",
                        "des": ("pManwe_Echo", 0.40, "FairForm_Terror", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pManwe_Echo", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your cold efficiency unsettles the Faithful far more deeply than vulgar cruelty ever could: seeing Armenelos transformed into a gilded machine of apostasy, Elendil realizes no reform can rescue Westernesse and accelerates the provisioning of his Nine Ships in Rómenna.",
                        "next": "enc_257",
                        "des": ("Guile_Candor", 0.45, "pAmandil_Guile", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pAmandil_Guile", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pElendil_Anchor", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Run hidden silver-and-iron lightning conductors from the Temple's pinnacle deep into bedrock, preparing the dome to drink sky-fire unharmed.",
                "vis": make_metric_gate("Craft_Sorcery", 0.20, "Order_Chaos", 0.15, 1.20),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.20, "Ring_Anchor", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Remembering Aulë's oldest lessons on metallic conduction and storm-charge, you braid seamless copper veins inside the blackened silver ribs and sink their roots deep into the basalt cisterns below. When Manwë's wrath finally strikes from the western sky, your stage will be rigged to perfection.",
                        "next": "enc_256",
                        "des": ("Craft_Sorcery", 0.50, "Guile_Candor", 0.40, 0.10, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "The hidden metalwork hums softly whenever salt gales sweep off the Sundering Seas, impressing Ar-Pharazôn's chief engineers into near-worship. Convinced your craft can outwit the very elements of the West, the King orders bronze-plated keels forged for an assault upon Tol Eressëa.",
                        "next": "enc_258",
                        "des": ("pPharazon_Guile", 0.45, "Ring_Anchor", 0.35, 0.06),
                        "coupling": "pPharazon_Guile",
                        "effects": [
                            ("pPharazon_Guile", 0.12),
                            ("Ring_Anchor", 0.08),
                            ("Craft_Sorcery", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Word of your uncanny bronze-veined dome reaches Rómenna through a terrified apprentice mason, convincing Amandil that the hour of divine warning is already upon them — and that someone must sail west before lightning turns to flood.",
                        "next": "enc_257",
                        "des": ("p2Amandil_Pharazon_Manwe", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "p2Amandil_Pharazon_Manwe",
                        "effects": [
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("pManwe_Echo", 0.06),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Step onto the high soot-blackened gallery and gaze westward toward Meneltarma's veiled crest, listening for any stirring of the Valar beyond the horizon.",
                "reactions": [
                    {
                        "text": "Far above the choking smoke-band, the great white eagles of Manwë have vanished from their eyries upon the Pillar of Heaven — replaced at dusk by towering copper-edged anvil clouds riding a dead, unnatural calm. You smile sharply, feeling the Elder King's warning gather.",
                        "next": "enc_256",
                        "des": ("pManwe_Echo", 0.45, "Autonomy_Fealty", 0.40, 0.08, ("Morgoth_Echo", 0.25, -0.25)),
                        "coupling": "pManwe_Echo",
                        "effects": [
                            ("pManwe_Echo", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Manwe_Eonwe_Sauron", 0.08),
                            ("Order_Chaos", 0.06),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Through the thinning evening mist to the east, your immortal eyes pick out the distant twin lights of Rómenna and nine unusually tall masts clustered outside the inner breakwater — silent proof that Elendil's house is preparing for more than ordinary coastal trade.",
                        "next": "enc_257",
                        "des": ("pElendil_Anchor", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Below in the torchlit boulevards, wagons groan under cedar masts and stacks of hammered bronze shields bound for the coastal drydocks. You measure the immense pride of this island — and know that one final whisper into Ar-Pharazôn's aging ear will decide its fate.",
                        "next": "enc_258",
                        "des": ("pPharazon_Dom", 0.40, "Order_Chaos", 0.40, 0.04),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_256",
        "title": "The Eagle-Clouds and the Lightning on the Spire",
        "acceptability": make_gate_and("pManwe_Echo", "Greater Than or Equal To", -1.0, "Autonomy_Fealty", "Greater Than or Equal To", -1.0),
        "prose": (
            "Out of the Undying West drive monstrous cloud-banks shaped like the Great Eagles of "
            "Manwë, their vast pinions rimmed in blood-red sunset fire as though Taniquetil itself "
            "bent down in judgment. Hurricane gusts strip gilded tiles from Armenelos's palaces; "
            "forked lightning splits marble towers and slays panic-stricken nobles in the avenues; "
            "and terrified multitudes stampede toward the plaza crying that the Valar have come to "
            "unmake the Isle. This is the razor instant that could shatter your entire hold over "
            "Númenor — or exalt you beyond mortal kings. Mounting the narrow spiral stair through "
            "stinging soot, you emerge alone upon the exposed crown of the blackened silver dome "
            "just as a blinding pillar of white sky-fire plunges straight toward your brow."
        ),
        "options": [
            {
                "text": "Spread your bare arms upon the dome's pinnacle and meet Manwë's bolt unblinking — standing unharmed amid rebounding blue sparks while the crowds fall to their knees.",
                "reactions": [
                    {
                        "text": "Thunder hammers the city flat as blinding radiance wraps your silver-black robes, cracks the gilded finial at your heels, and cascades harmlessly off the dome in sizzling rivers. When the glare clears, you stand untouched and smiling — and fifty thousand trembling voices hail Zîgur as a living god above the storm.",
                        "next": "enc_260",
                        "des": ("Autonomy_Fealty", 0.50, "FairForm_Terror", -0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pPharazon_Dom", 0.12),
                            ("pManwe_Echo", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Your serene defiance turns Manwë's warning upside down inside Ar-Pharazôn's heart. If Zîgur himself shrugs off the Elder King's lightning, what fear should the mightiest mortal armada feel before Aman's reefs? Before the rain dries, the King sets the launch-day for the Great Armament.",
                        "next": "enc_259",
                        "des": ("pPharazon_Dom", 0.45, "Guile_Candor", 0.40, 0.06, ("Autonomy_Fealty", 0.35, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pAule_Mercy", 0.06),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                    {
                        "text": "Even as the rebounding arc burns ozone into your nostrils and leaves a faint tremor along your Ring-bound fingers, you force your voice steady down the wet stone steps — concealing how much fiercer Manwë's breath felt than any mortal steel.",
                        "next": "enc_260",
                        "des": ("Ring_Anchor", 0.45, "pManwe_Echo", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pManwe_Echo", 0.10),
                            ("p2Manwe_Eonwe_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Channel the lightning cleanly through your Aulëan silver ribs and preach from the steaming parapet that the Valar's wrath is mere cowardice.",
                "reactions": [
                    {
                        "text": "Fire dances along the dome's blackened seams without scorching a single hair of your head. Raising your luminous voice above the gale, you mock the Valar as frightened monarchs throwing sparks from afar — firing the admirals below with fierce eagerness to weigh anchor and sail west.",
                        "next": "enc_259",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your cool theatrical mastery turns a night of terror into an instrument of iron discipline. Streets clear, fires are doused in orderly brigades, and every doubter in Armenelos whispers that Zîgur governs sky-fire as effortlessly as he governs the King's council.",
                        "next": "enc_260",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Only Elendil's watchers on the eastern heights see through the spectacle, shivering as the eagle-shaped clouds withdraw westward in grim silence — knowing the next answer from beyond the Sundering Seas will not be mere thunder.",
                        "next": "enc_259",
                        "des": ("pElendil_Terror", -0.40, "p2Manwe_Eonwe_Sauron", 0.35, 0.04),
                        "coupling": "p2Manwe_Eonwe_Sauron",
                        "effects": [
                            ("p2Manwe_Eonwe_Sauron", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("pAmandil_Guile", 0.08),
                            ("Order_Chaos", 0.06),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Laugh upward into the red eagle-wings and shout a direct First Age challenge to Manwë Súlimo in the Black Speech, defying Taniquetil face to face.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", 0.00, "pManwe_Echo", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "The harsh syllables of Mordor rip across the gale like grinding iron. A second blinding bolt slams the silver spire, fusing bronze railing into slag at your boots yet failing to bow your spine — and a dreadful, unearthly stillness suddenly falls over the western sea, far colder than any storm.",
                        "next": "enc_260",
                        "des": ("Morgoth_Echo", 0.50, "Autonomy_Fealty", 0.45, 0.10, ("pManwe_Echo", 0.30, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pManwe_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Even Ar-Pharazôn's bravest captains blanch at the inhuman ring of your voice echoing off the storm-clouds, yet dread binds them tighter than affection ever did. By dawn, tens of thousands march obediently toward the harbors to board the golden ships.",
                        "next": "enc_259",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.45, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pPharazon_Dom", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "As the last crimson feather of cloud dissolves over the strait, an ancient shudder passes through your own fëa: you remember Eönwë's trumpets at Thangorodrim and realize you have woken powers far deeper than a mortal king's war.",
                        "next": "enc_260",
                        "des": ("pEonwe_Echo", 0.40, "p2Manwe_Eonwe_Sauron", 0.40, 0.04),
                        "coupling": "pEonwe_Echo",
                        "effects": [
                            ("pEonwe_Echo", 0.10),
                            ("p2Manwe_Eonwe_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_257",
        "title": "The Empty Berth of Amandil and the Nine Ships of Rómenna",
        "acceptability": make_gate_and("pAmandil_Guile", "Greater Than or Equal To", -1.0, "pElendil_Anchor", "Greater Than or Equal To", -1.0),
        "prose": (
            "Dawn mist clings to Rómenna's eastern firth when your hooded informers lay a salt-stained "
            "report across your obsidian desk. Three nights past, aged Amandil slipped out beyond the "
            "sea-wall aboard a single small vessel with three loyal servants, steering first east to "
            "deceive the coastal patrols before turning his prow straight into the forbidden West — "
            "hoping like his forefather Eärendil to reach Aman and beg mercy for Númenor. He will "
            "never return. Meanwhile his son Elendil has quietly anchored Nine tall black-and-silver "
            "ships in the outer haven, loading women, chronicles, the seven Palantíri gifted by "
            "Tol Eressëa, and a tender white sapling sprouted from Isildur's stolen fruit. They "
            "refuse to board the King's war-fleet, poised upon the eastern tide like gulls sensing "
            "an earthquake."
        ),
        "options": [
            {
                "text": "Urge Ar-Pharazôn to send fire-ships into Rómenna's outer bay at once, drowning Elendil's Nine Ships, the Palantíri, and Nimloth's last shoot together.",
                "reactions": [
                    {
                        "text": "Yet Ar-Pharazôn — gripped by feverish impatience to launch the Great Armament against Valinor — refuses to divert a single squadron eastward for what he calls a handful of weeping cowards. Stung by his blindness, you watch Elendil's sails stay whole as the King's banners unfurl on the western coast.",
                        "next": "enc_259",
                        "des": ("Domination_Mercy", 0.45, "pElendil_Terror", -0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("pPharazon_Dom", -0.06),
                            ("pElendil_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Your harbor-captains launch two swift pitch-bark cutters after dusk, yet a sudden roaring east wind off Meneltarma drives them back upon the stone jetty while Elendil's nine tall hulls ride clean beyond bowshot — leaving you grimly certain some unseen grace shields the Faithful's prows.",
                        "next": "enc_260",
                        "des": ("pManwe_Echo", 0.45, "p2Amandil_Pharazon_Manwe", 0.40, 0.06, ("Domination_Mercy", 0.30, -0.25)),
                        "coupling": "pManwe_Echo",
                        "effects": [
                            ("pManwe_Echo", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "Though the harbor raid fails to catch Elendil's keel, your warning puts a cold terror into Ar-Pharazôn's court: if Amandil truly sailed west to plead with the Valar, the King swears his Great Armament will strike Aman before any elder pity can bar the shore.",
                        "next": "enc_259",
                        "des": ("p2Pharazon_Manwe_Sauron", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "p2Pharazon_Manwe_Sauron",
                        "effects": [
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pPharazon_Dom", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Let Elendil's Nine Ships linger untouched in Rómenna's bay, mocking Amandil's mad voyage so Ar-Pharazôn keeps every spear pointed solely at Valinor.",
                "reactions": [
                    {
                        "text": "You dismiss nine merchant-hulls as chaff unworthy of an emperor's wrath; why waste royal arrows on exiles when all Westernesse stands poised to hurl itself against the Ban? Yet deep beneath your contempt, you secretly note the seven Seeing-stones — Fëanorian glass that will one day trouble Mordor.",
                        "next": "enc_259",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Leaving the eastern harbor open wins you quiet gratitude from frightened coastal merchants who think Zîgur less bloodthirsty than rumored, while giving you undisturbed mastery over Armenelos once the King's host marches west to board the golden ships.",
                        "next": "enc_260",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("pPharazon_Guile", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "On the high deck of his flagship, Elendil watches your patrols pull back from the seawall and feels no comfort — only the chill of a shrewd hunter watching a grander snare close over the whole island.",
                        "next": "enc_260",
                        "des": ("pElendil_Anchor", 0.45, "p2Elendil_Sauron_Anchor", 0.40, 0.04),
                        "coupling": "p2Elendil_Sauron_Anchor",
                        "effects": [
                            ("p2Elendil_Sauron_Anchor", 0.12),
                            ("pElendil_Anchor", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", 0.06),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Reach quietly across the bay with your Ring-sharpened mind toward the seven veiled Palantíri aboard Elendil's ships, tasting their resonance before the storm breaks.",
                "reactions": [
                    {
                        "text": "Even wrapped in black wool inside cedar chests, Fëanor's dark globes ring like distant tuning-forks against the One Ring's frequency. You cannot seize them across the water, yet you memorize their harmonic signature down to the hairline — a seed of future mastery planted for the Third Age.",
                        "next": "enc_260",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.08, ("p2Elendil_Sauron_Anchor", 0.25, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.12),
                            ("pElendil_Anchor", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "At the touch of your unseen probe, the Master-stone of Avallónë flashes faintly through the western mist — and for half a heartbeat you glimpse Amandil's tiny sail swallowed by luminous fog beyond the Shadowy Seas. Whether Manwë heard him or not, the final hour of Westernesse has struck.",
                        "next": "enc_259",
                        "des": ("p2Amandil_Pharazon_Manwe", 0.45, "pManwe_Echo", 0.35, 0.05),
                        "coupling": "p2Amandil_Pharazon_Manwe",
                        "effects": [
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("pManwe_Echo", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "Elendil's youngest lookout cries out as the covered Palantír grows ice-cold beneath his palm; within an hour, all nine captains haul their anchor-chains short and keep sails half-loosed against the coming tempest, while across the island Ar-Pharazôn's war-horns sound for embarkation.",
                        "next": "enc_259",
                        "des": ("pElendil_Terror", -0.40, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pElendil_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_258",
        "title": "The Iron Arsenals and the Dying Crown",
        "acceptability": make_gate_and("pPharazon_Dom", "Greater Than or Equal To", -1.0, "Order_Chaos", "Greater Than or Equal To", -1.0),
        "prose": (
            "Nine years of feverish forging transform Elenna into one roaring shipyard. Ar-Pharazôn "
            "has passed his second century; despite elixirs, gilded breastplates, and bloody incense "
            "beneath the silver dome, he feels the frost of mortal age tightening inside his joints "
            "and dreads the dark hour when his breath must fail. Across the coastlands of Hyarrostar "
            "and Andúnië, ancient cedar groves crash down to build the Great Armament — towering "
            "multi-banked galleys plated in burnished bronze, crowned with siege-castles and gilded "
            "banners of the Sun. Beside the drydocks stands the flagship Alcarondas, Castle of the "
            "Sea, awaiting only one final word from High Counsellor Zîgur to point ten thousand "
            "oars straight into the Ban of the Valar."
        ),
        "options": [
            {
                "text": "Whisper beside the King's trembling hand that the Valar hold undying life behind Tol Eressëa's cliffs — and only war will tear immortality from their grasp.",
                "reactions": [
                    {
                        "text": "Every last vestige of Elros's prudence dies in Ar-Pharazôn's eyes. Clenching his ringed fist until blood beads on gold, he swears before the marshals that the Lords of the West shall yield him everlasting days or see Aman burn — sealing the sailing orders for the Great Armament.",
                        "next": "enc_259",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Dom", 0.45, 0.08),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.14),
                            ("Guile_Candor", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "As the royal heralds proclaim the Great Armament's muster across every province, you quietly arrange to remain behind in Armenelos as Regent of the Temple — ensuring your own feet stay planted on marble while Ar-Pharazôn's golden prows test the thunder of the Valar.",
                        "next": "enc_260",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.06, ("pPharazon_Guile", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "At the moment the King signs the declaration of war against the West, a hollow subterranean boom rolls beneath Meneltarma, spilling wine-jars from the arsenal benches — a warning Ar-Pharazôn answers only with a bitter, defiant curse.",
                        "next": "enc_259",
                        "des": ("Morgoth_Echo", 0.45, "pManwe_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pManwe_Echo", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Perfect the bronze rams, keel-braces, and supply trains of Alcarondas with austere Aulëan precision — ensuring the fleet is truly the greatest mortal host ever launched.",
                "reactions": [
                    {
                        "text": "Under your tireless eye, Númenor's arsenals achieve mechanical perfection: interlocking bronze prows, counterweighted ballistae, and waterproofed grain-barrels capable of crossing the Sundering Seas without losing an oar. Seeing his invincible sea-castle gleam at anchor, Ar-Pharazôn mounts the gangplank in terrible pride.",
                        "next": "enc_259",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pAule_Craft", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even as you polish the deadliest armada ever built by Men, you build quiet contingencies into the royal garrisons left ashore — loyal officers answering only to Zîgur, ready whether the King returns victorious or vanishes beyond the Shadowy Seas.",
                        "next": "enc_260",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Watching the gilded hulls slide down greased ways into the smoking surf, you calculate the collision ahead like an engineer weighing two falling mountains: if the Valar smash Westernesse, your sole rival in Middle-earth dies at a stroke; if Aman hesitates, you inherit both shores.",
                        "next": "enc_260",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Secretly seed sealed eastern sailing-orders among Alcarondas's loyal signal-captains, keeping one clean lever to wheel the armada back toward Middle-earth at the final league.",
                "vis": make_metric_gate("Guile_Candor", 0.25, "Order_Chaos", 0.20, 1.25),
                "perf": make_gate_and("pPharazon_Guile", "Greater Than or Equal To", 0.00, "pPharazon_Dom", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "While the King sleeps, twelve fleet-signallers hand-picked from your Temple guard stow waxed scarlet pennants inside Alcarondas's lantern-locker. Should the western sky grow too dark with Ilúvatar's silence, a single beacon from Armenelos can still swing ten thousand golden prows back toward an unbroken empire.",
                        "next": "enc_259",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Dom", 0.40, 0.10, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Dom", 0.10),
                            ("pPharazon_Guile", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your layered hedge of secret signal-flags delights your Aulëan taste for clean, reversible contingencies: never stake an entire Age on Melkor's blind spite when one veiled rudder can turn approaching catastrophe into perpetual imperial dominion.",
                        "next": "enc_260",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even your hand-picked captains feel the wild fever radiating off Ar-Pharazôn's gilded armor and wonder privately whether any scarlet pennant on earth could hold back a dying king once Tol Eressëa's white cliffs gleam on the bow.",
                        "next": "enc_259",
                        "des": ("pPharazon_Dom", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "pPharazon_Dom",
                        "effects": [
                            ("pPharazon_Dom", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_259",
        "title": "The Launching of the Great Armament",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -1.0, "Autonomy_Fealty", "Greater Than or Equal To", -1.0),
        "prose": (
            "On a breathless autumn morning of Year 3319, the western strait vanishes beneath a "
            "forest of ten thousand golden masts. Brass trumpets shatter the heavy air as "
            "Ar-Pharazôn the Golden climbs the ivory-and-gold castle-deck of Alcarondas, crowned "
            "and armed as though marching to storm Angband itself. Behind the departing host, "
            "dark smoke curls lazily from the forbidden green summit of Meneltarma, and faint "
            "tremors ripple the wine-cups along the marble sea-wall. Far on the opposite side of "
            "the island, Elendil's Nine Ships ride with tight-reefed sails off Rómenna, waiting "
            "for the wind of doom. Standing upon the high headland in black-and-gold raiment, you "
            "watch the sun strike ten thousand oars sweeping together toward the Ban of the Valar."
        ),
        "options": [
            {
                "text": "Raise both hands in solemn blessing over the departing prows, sealing Ar-Pharazôn's oath to plant Númenor's standard upon the white sands of Aman.",
                "reactions": [
                    {
                        "text": "A deafening roar rises from a hundred thousand armored throats as gilded oars bite green water and drive straight into the forbidden west. Satisfied that no mortal regret can recall them now, you turn calmly back toward Armenelos's blackened silver dome to await the breaking of the world.",
                        "next": "enc_261",
                        "des": ("Morgoth_Echo", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pManwe_Echo", 0.10),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "As Alcarondas's towering standard clears the western cape, a sudden unnatural east wind springs out of nowhere, filling every sail with terrible speed as though the sea itself pulled them eagerly toward judgment. Even your calm brow cools at how swiftly the trap closes.",
                        "next": "enc_261",
                        "des": ("p2Pharazon_Manwe_Sauron", 0.45, "pManwe_Echo", 0.40, 0.05),
                        "coupling": "p2Pharazon_Manwe_Sauron",
                        "effects": [
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("pManwe_Echo", 0.10),
                            ("p2Manwe_Eonwe_Sauron", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your golden-trimmed sleeves flutter in the gathering gale while you count the days until Númenor's armies smash against Valinor's silence — leaving Middle-earth's western coasts stripped bare of every garrison that once humbled Mordor at Umbar.",
                        "next": "enc_261",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.40, 0.04, ("Morgoth_Echo", 0.30, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Mount the highest coastal signal-tower and watch the western horizon through an Aulëan lens, keeping one hand poised upon the scarlet recall-lanterns.",
                "reactions": [
                    {
                        "text": "Through ground crystal you watch the golden fleet slice cleanly past the Enchanted Isles and enter the grey hushed calm of the Shadowy Seas. Measuring every knot of wind and the terrifying silence gathering beyond Tol Eressëa, you prepare for the single breath when either empire or abyss must choose.",
                        "next": "enc_261",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your luminous poise atop the headland reassures the royal regents left behind in Armenelos, who already look to Zîgur's nod rather than the absent King's deputies — placing the entire unbroken machinery of Westernesse one gesture from your palm.",
                        "next": "enc_261",
                        "des": ("FairForm_Terror", 0.45, "pPharazon_Dom", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "A sudden tremor snaps the glass inside your brass spyglass with a sharp chime; looking down from the headland, you see the tide already sucking backward from the limestone cliffs in a long, dreadful breath that no mortal beacon may outrun.",
                        "next": "enc_261",
                        "des": ("pManwe_Echo", 0.40, "Craft_Sorcery", -0.35, 0.04),
                        "coupling": "pManwe_Echo",
                        "effects": [
                            ("pManwe_Echo", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Guile_Candor", 0.08),
                            ("p2Manwe_Eonwe_Sauron", 0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Turn your eyes briefly eastward across the trembling island toward Rómenna's harbor, measuring Elendil's nine dark sails against the rising copper clouds.",
                "reactions": [
                    {
                        "text": "Even from the high ridge you sense the grim steadiness of Elendil's captains holding their cables taut in the eastern bay. If Ar-Pharazôn's folly pulls the wrath of Heaven down upon Elenna, those nine tall hulls will carry Númenor's defiance straight back onto Middle-earth's shores.",
                        "next": "enc_261",
                        "des": ("pElendil_Anchor", 0.45, "pElendil_Terror", -0.40, 0.08, ("Guile_Candor", 0.20, -0.25)),
                        "coupling": "pElendil_Anchor",
                        "effects": [
                            ("pElendil_Anchor", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your hidden Ring pulses warm against your spirit like a living coal buried in dark basalt, reminding you that mortal kings and their white ships are fleeting sparks compared to an undying will anchored in Orodruin's fire.",
                        "next": "enc_261",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "A red bolt splits the smoke-plume over Meneltarma's summit as the last gilded sail disappears into the western haze. You gather your black-and-gold mantle and descend swiftly toward the Temple's high seat to meet the climax of the Second Age.",
                        "next": "enc_261",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pManwe_Echo", 0.08),
                            ("pAule_Mercy", 0.06),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_260",
        "title": "The Black Seat Above the Trembling Isle",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -1.0, "Ring_Anchor", "Greater Than or Equal To", -1.0),
        "prose": (
            "Nine-and-thirty days after the Great Armament sailed, an unearthly hush descends over "
            "emptied Armenelos. Wordless portents rack the Star-Isle: fissures spider across marble "
            "avenues, Meneltarma's sacred summit vomits pillar after pillar of dark volcanic ash, "
            "and along Rómenna's harbor the green tide sucks half a mile seaward, exposing gasping "
            "reefs never seen since the Elder Days. Alone within the vast five-hundred-foot dome of "
            "the Temple of Melkor, you ascend the obsidian steps to the high black seat above the "
            "smoking altar-pit. You laugh aloud — savoring how cleanly one chained prisoner lured "
            "the proudest kingdom of Men to shatter itself against Aman. Yet beneath your laughter "
            "creeps a dread older than Manwë's eagles: the sudden, absolute stillness of Ilúvatar "
            "Himself stepping into Arda."
        ),
        "options": [
            {
                "text": "Sit enthroned upon the high black seat and laugh into the groaning silver vault, savoring the utter ruin of Númenor even as the flagstones heave.",
                "reactions": [
                    {
                        "text": "Your cold triumph rings off the fifty-foot basalt walls while frightened priests flee screaming into the cracking plaza below. You have outmatched the mightiest mortal realm since the dawn of the Sun — yet as the bronze chains of the fire-bowls snap, you realize too late you counted on Manwë's wrath, not the One's hand.",
                        "next": "enc_261",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "Clenching the obsidian armrests, you lock every filament of your immortal spirit tightly around the hidden One Ring — swearing that even if Elenna itself splits like an eggshell, the core of Sauron's sovereignty will never drown with mortal stone.",
                        "next": "enc_261",
                        "des": ("Ring_Anchor", 0.50, "Autonomy_Fealty", 0.40, 0.06, ("Morgoth_Echo", 0.30, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "A sharp, crystalline crack splits the silver dome overhead from crown to rim, letting in a blinding strip of copper sky — and far across the roaring western strait, you feel the exact heartbeat when Ar-Pharazôn's armored boot touches the forbidden sand of Aman.",
                        "next": "enc_261",
                        "des": ("pManwe_Echo", 0.45, "p2Manwe_Eonwe_Sauron", 0.40, 0.04),
                        "coupling": "pManwe_Echo",
                        "effects": [
                            ("pManwe_Echo", 0.12),
                            ("p2Manwe_Eonwe_Sauron", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Rise swiftly from the throne and scan the western horizon from the dome's cracked rim, calculating whether one final signal can still snatch Westernesse from the abyss.",
                "reactions": [
                    {
                        "text": "Every Aulëan instinct inside you screams that the very geometry of Arda is about to bend — a cataclysm far beyond petty vengeance. Gripping the parapet stone as dust showers down, you weigh whether to let Númenor drown or spend every last ounce of guile to turn the King's prow back.",
                        "next": "enc_261",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pPharazon_Dom", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your luminous fair form catches the eerie copper glare off the receding ocean as you step onto the terrace — the last moment in the history of the world when your face still wears the beauty of Mairon before fire and sea strip it away.",
                        "next": "enc_261",
                        "des": ("FairForm_Terror", 0.45, "pAule_Craft", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Looking east past Armenelos's collapsing towers, you catch the glint of nine white sails lifting upon the first monstrous swell out of Rómenna — knowing Elendil's house is already riding the rim of the storm toward Middle-earth.",
                        "next": "enc_261",
                        "des": ("pElendil_Anchor", 0.40, "p2Elendil_Sauron_Anchor", 0.40, 0.04),
                        "coupling": "p2Elendil_Sauron_Anchor",
                        "effects": [
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Cast aside mortal pageantry and bind your fëa tightly to the iron core of the One Ring, bracing for the shockwave as the Walls of the World shift.",
                "reactions": [
                    {
                        "text": "You feel no panic, only fierce, razor-cold concentration as you draw every stray spark of your spirit inward around the gold band forged in Sammath Naur. Flesh and marble are replaceable vessels; so long as the Ring endures, the Dark Lord will rise again east of the sea.",
                        "next": "enc_261",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.35, 0.08, ("Autonomy_Fealty", 0.35, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pAule_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "As the bronze fire-pit overturns and black smoke roars up through the cracked oculus, the ancient memory of Thangorodrim's breaking flashes behind your eyes — reminding you that survival belongs to the spirit who yields not an inch to despair.",
                        "next": "enc_261",
                        "des": ("Autonomy_Fealty", 0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", -0.06),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Through the shattering dome sweeps a cold, grief-laden wind bearing the faint scent of burnt Nimloth petals — one fleeting echo of what Aulë's fairest student has traded away before the green mountain of water blots out the sky.",
                        "next": "enc_261",
                        "des": ("pAule_Mercy", -0.40, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pAule_Mercy", -0.08),
                            ("Domination_Mercy", -0.06),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_261",
        "title": "Akallabêth — The Bending of the World",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -1.0, "Autonomy_Fealty", "Greater Than or Equal To", -1.0),
        "prose": (
            "Far across the Shadowy Seas, Ar-Pharazôn sets his gilded boot upon the white shore of "
            "Aman near Túna and cries that the Undying Land is his — and in that dreadful instant "
            "Manwë calls upon Ilúvatar, and the Valar lay down their guardianship of the World. The "
            "One Himself puts forth His hand and changes the fashion of Arda: a bottomless chasm "
            "yawns between Númenor and Aman, swallowing the Great Armament whole while falling hills "
            "bury Ar-Pharazôn in the Caves of the Forgotten. Across the roaring strait a green-black "
            "wall of water taller than Meneltarma rises to erase Armenelos and the silver Temple "
            "forever — bending the flat seas round and stripping Valinor from the circles of the "
            "world. In the final heartbeat before stone dissolves into abyss, you meet the Downfall."
        ),
        "options": [
            {
                "text": "Stand defiant upon the cracking black seat as the roaring green wall shatters the silver dome, clutching the One Ring to your fëa while your fair flesh perishes in the abyss.",
                "reactions": [
                    {
                        "text": "Roaring ocean tears the five-hundred-foot Temple apart like wet paper and drags your splendid fair body down into lightless fire and brine — never to be worn again. Yet out of the boiling foam rises a dreadful black spirit clutching the One Ring, swept eastward on the tempest back toward the smoking peak of Orodruin.",
                        "next": "enc_262",
                        "activate_spools": ["spool_18_last_alliance"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("Ring_Anchor", 0.50, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Salt water and falling silver beams crush the mortal vessel you wore since Eregion, burning away every trace of Annatar's mild beauty forever. Stripped down to naked malice and iron will, your dark shadow vaults the drowning summit of Meneltarma and races east to rebuild Barad-dûr in terrible wrath.",
                        "next": "enc_262",
                        "activate_spools": ["spool_18_last_alliance"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.45, 0.06, ("Ring_Anchor", 0.35, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.14),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", -0.08),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Even as the abyss swallows your throne and the flat world curves round beneath you, cold Aulëan clarity holds your spirit intact around the gold band. Númenor is dead; its invincible fleets are drowned; and across the eastern storm you already plot the reclamation of Mordor.",
                        "next": "enc_262",
                        "activate_spools": ["spool_18_last_alliance"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.12),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Fix your burning gaze upon Elendil's Nine Ships lifted skyward upon the giant wave toward Middle-earth, binding your fleeing spirit to a bitter vow of reckoning.",
                "reactions": [
                    {
                        "text": "Through blinding spray you see the nine tall black-and-silver prows crest the monstrous wave unbroken, bearing Elendil, Isildur, the seven Palantíri, and Nimloth's white sapling east toward Lindon and the Anduin. Howling across the gale as a bodiless storm-cloud, you swear to hunt the last exiles of Westernesse into ash.",
                        "next": "enc_262",
                        "activate_spools": ["spool_18_last_alliance"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("pElendil_Terror", -0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pElendil_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Even while your fair form dissolves in collapsing marble and boiling brine, your sharp strategist's mind counts every surviving hull riding the east wind: nine ships mean kingdoms in exile — Gondor and Arnor in embryo — and you surge back toward Gorgoroth resolved to strike before their white towers can harden.",
                        "next": "enc_262",
                        "activate_spools": ["spool_18_last_alliance"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("Order_Chaos", 0.45, "pElendil_Anchor", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pElendil_Anchor", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "As the Star-Isle vanishes forever beneath newly curved seas, the pale sapling aboard Isildur's ship flashes once like a defiant star against the black sky. Bearing the Ring through howling dark, you flee eastward to forge a harsher body of black heat and terror.",
                        "next": "enc_262",
                        "activate_spools": ["spool_18_last_alliance"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("pAmandil_Guile", 0.40, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pAmandil_Guile", 0.08),
                            ("FairForm_Terror", -0.12),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stay Ar-Pharazôn's prow short of Tol Eressëa's reefs — wheeling the golden Great Armament eastward to crown yourself Immortal Emperor of an unbroken Westernesse.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.30, "pPharazon_Dom", "Greater Than or Equal To", 0.18),
                "reactions": [
                    {
                        "text": "Reading Ilúvatar's gathering stillness before a single keel touches Aman's white sand, you fire the scarlet recall-beacons and send your veiled word straight into Ar-Pharazôn's trembling heart. Short of Tol Eressëa's reefs the golden armada wheels eastward — sparing Elenna from the abyss and delivering an unbroken maritime empire into Zîgur's ageless hands.",
                        "next": "page_end_priest_king_numenor",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("Guile_Candor", 0.55, "pPharazon_Dom", 0.55, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Dom", 0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your scarlet recall-flares burn desperately across the western headland, yet the fever of Melkor's gospel you poured into Ar-Pharazôn's veins burns hotter than obedience. Defying your last counsel, the dying King drives Alcarondas straight onto Aman's cliffs — and the sea splits open, hurling your stripped spirit eastward to Mordor.",
                        "next": "enc_262",
                        "activate_spools": ["spool_18_last_alliance"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, -0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.12),
                            ("pPharazon_Dom", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Even as Alcarondas's signal-captains haul wildly on their scarlet halyards, a sudden western gale off Taniquetil snaps the mainmast and drives the proud hulls helplessly across the Ban. Westernesse founders in emerald thunder, and your scarred shadow streaks back across the newly curved sea toward Barad-dûr.",
                        "next": "enc_262",
                        "activate_spools": ["spool_18_last_alliance"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("pManwe_Echo", 0.45, "FairForm_Terror", -0.35, -0.12, ("Order_Chaos", -0.20, -0.25)),
                        "coupling": "pManwe_Echo",
                        "effects": [
                            ("pManwe_Echo", 0.10),
                            ("FairForm_Terror", -0.12),
                            ("Order_Chaos", -0.08),
                            ("Guile_Candor", 0.06),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Pour the last flame of your Ring-anchored will into the collapsing Temple's iron foundations, cursing Meneltarma and the Valar as the World bends round beneath your shadow.",
                "reactions": [
                    {
                        "text": "Black fire bursts upward through the shattered silver dome to meet the descending wall of water in a pillar of scalding steam. Though your fair guise is burned away forever in the churning gulf, your unrepentant fëa carries the One Ring across the eastern dark to kindle Orodruin anew.",
                        "next": "enc_262",
                        "activate_spools": ["spool_18_last_alliance"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("Morgoth_Echo", 0.50, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.14),
                            ("Ring_Anchor", 0.10),
                            ("pManwe_Echo", 0.10),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "With one final volcanic tremor you shatter the obsidian altar rather than surrender it whole to Ulmo's abyss, wrenching your Ring-bound essence clear of the sinking marble and streaking east like a dark comet toward the waiting captains of the Nine.",
                        "next": "enc_262",
                        "activate_spools": ["spool_18_last_alliance"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("Ring_Anchor", 0.45, "pKhamul_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "As the last gleaming spire of Armenelos tilts beneath the green foam, you hear the deep iron groan of Arda curving into a sphere — and flee east through the storm knowing that with Valinor removed beyond mortal reach, Middle-earth now stands alone before the Dark Lord of Mordor.",
                        "next": "enc_262",
                        "activate_spools": ["spool_18_last_alliance"],
                        "deactivate_spools": ["spool_17_akallabeth"],
                        "des": ("Domination_Mercy", 0.45, "p2Pharazon_Manwe_Sauron", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("FairForm_Terror", -0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_17_encounters(start_index: int = 245) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_17_akallabeth",
        specs=SPOOL_17_SPECS,
        start_creation_index=start_index,
        act_num=17,
    )

