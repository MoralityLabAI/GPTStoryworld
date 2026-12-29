#!/usr/bin/env python3
"""Act VII · Akallabêth — The Prisoner of Armenelos (enc_083 .. enc_097).
From bronze chains on Rómenna's marble quays and the theology of Melkor the Giver
of Freedom, through Nimloth's hewing, the Five-Hundred-Foot Temple, Manwë's
lightning, and the Great Armament to the World Made Round."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


ACT7_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_083",
        "title": "Chains of Bronze on the Marble Quays of Rómenna",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "At Umbar you descended the black steps of your pavilion without drawing steel, knelt "
            "before Ar-Pharazôn's golden banners, and let his captains clasp heavy bronze manacles "
            "around your wrists. Now the royal flagship glides between the twin stone lighthouses "
            "of Rómenna, and for the first time your eyes drink in the Star-Isle of Elenna. White "
            "marble quays stretch half a league along the green firth; fragrant winds from the "
            "nísimaldar groves carry the salt-sweet scent of an unmarred paradise; and far inland "
            "rises Meneltarma, silent and verdant beneath a cloudless dome. Even bound, you tower "
            "above the tallest Dúnedain guards, wearing your last radiant fair guise like forged "
            "sunlight, the One Ring sleeping warm and unseen against your fëa. Thousands crowd the "
            "balustrades to stare at the captive Lord of Mordor. Every face holds pride — and "
            "beneath pride, the faint mortal tremor of Men who know their splendid years are "
            "counted. How you take your first steps onto Westernesse will set the cadence of its "
            "fall."
        ),
        "options": [
            {
                "text": "Walk the marble quay with serene, unhurried majesty, lifting your chained hands as though inspecting an empire worthy of your craft.",
                "reactions": [
                    {
                        "text": "Your poise unsettles the jeering harbor-crowd into hushed awe. Even in bronze fetters you look less like a beaten tyrant than an exiled prince of the Eldar Days measuring the stonework of his peers. Captains whisper that the King has brought home a jewel sharper than any blade.",
                        "next": "enc_084",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("pRead_Pharazon", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "From a high portico beside the harbor-master's tower, a grey-eyed lord watches your deliberate stride without smiling — Elendil of Andúnië. You meet his gaze for a single measured heartbeat and file away the cold steel of his resolve before turning toward the royal carriage.",
                        "next": "enc_085",
                        "des": ("pRead_Elendil", 0.40, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "The bronze links ring softly against your forearms like scales on an Aulëan balance. Beneath your calm smile you test the hidden anchor of the One Ring across the Sundering Seas and rejoice: even on blessed Elenna, your mastery over gold and will remains wholly unbroken.",
                        "next": "enc_084",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pThrall_Zigur", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bow your golden head in apparent contrition, praising the harbor's masonry in flawless Adûnaic to flatter the King's Men.",
                "reactions": [
                    {
                        "text": "Your flawless mastery of the royal tongue disarms the escorting admirals at once. They laugh with sudden vanity, trading boasting tales of their colonial fortresses while you glean every flaw in their harbor chains, grain ledgers, and court rivalries before reaching the road to Armenelos.",
                        "next": "enc_085",
                        "des": ("Guile_Candor", 0.50, "pRead_Pharazon", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pRead_Pharazon", 0.12),
                            ("pThrall_Zigur", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("p2Pharazon_Fear_Valar", 0.06),
                        ],
                    },
                    {
                        "text": "Your meek bow gratifies Ar-Pharazôn's marshals so deeply that they loosen your shoulder-shackles before the city gate. They mistake the quiet hum of your flattery for surrender, never realizing how swiftly a prisoner who flatters his jailers begins writing their orders.",
                        "next": "enc_084",
                        "des": ("pThrall_Zigur", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "pThrall_Zigur",
                        "effects": [
                            ("pThrall_Zigur", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", -0.04),
                        ],
                    },
                    {
                        "text": "A cluster of Faithful shipwrights spits quietly into the green tide as your honeyed voice passes, muttering in forbidden Sindarin that no servant of Angband ever knelt without a dagger behind his sleeve. Their stubborn mistrust marks them immediately as your first enemies.",
                        "next": "enc_085",
                        "des": ("pDread_Sauron", 0.45, "pRead_Elendil", 0.35, 0.04),
                        "coupling": "pDread_Sauron",
                        "effects": [
                            ("pDread_Sauron", 0.12),
                            ("pRead_Elendil", 0.10),
                            ("Guile_Candor", 0.08),
                            ("p2Elendil_Weakness_Sauron", -0.06),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Let a brief flash of ancient Aulëan fire flare behind your eyes as you study Rómenna's breakwaters, reminding the guards whom they dare chain.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", 0.10, "Autonomy_Fealty", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.45, "Morgoth_Echo", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Two halberdiers stumble back a pace as the salt air turns suddenly dry and furnace-warm around your chains. You sheath the blaze behind a courteous smile a heartbeat later, leaving an electric dread behind that ensures Ar-Pharazôn will summon you to private audience before sunset.",
                        "next": "enc_084",
                        "des": ("FairForm_Terror", -0.40, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.08),
                        ],
                    },
                    {
                        "text": "Your flash of iron majesty sends a shiver through the gilded noblemen lining the quay — not merely fear, but a dark fascination. Men terrified of old age crave proximity to an immortal power, even one brought ashore in fetters of royal bronze.",
                        "next": "enc_084",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "Morgoth_Echo", 0.35, 0.06, ("FairForm_Terror", 0.0, -0.25)),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pThrall_Zigur", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "The outburst alerts the watchful lords of Andúnië sooner than prudence advised; riders gallop ahead toward Armenelos to warn Amandil that the King has carried a living furnace inside the island's walls. You walk on smiling, welcoming a sharper contest of wills.",
                        "next": "enc_085",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", -0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", -0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("pRead_Elendil", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Gaze inland toward the quiet green summit of Meneltarma, weighing the untouched beauty of this island against the bitter ruin of Middle-earth.",
                "reactions": [
                    {
                        "text": "For an unguarded breath, Aulë's old apprentice marvels at what Men achieved when gifted fertile stone and clean proportion — terraced vineyards, straight aqueducts, white towers untainted by Orc-soot. A strange, dangerous ambition stirs: why destroy such a kingdom when you might inherit its helm?",
                        "next": "enc_085",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pRemorse_Sauron", 0.06),
                            ("pRead_Pharazon", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Watching the eagles wheel silently above the sacred mountain wakes an old, cold bitterness from the elder days. The Valar raised this paradise solely for their favorite mortals while leaving Middle-earth to rot in twilight; every marble terrace here is an insult begging to be turned inside out.",
                        "next": "enc_084",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("pRemorse_Sauron", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your quiet, unhurried scrutiny of Meneltarma's sacred stillness catches the keen eye of an aged Faithful chronicler standing beside the marble stairs, who wonders with a troubled frown whether the Dark Lord of Mordor feels bitter envy or unexpected, dangerous reverence for Eru's green altar.",
                        "next": "enc_085",
                        "des": ("pRemorse_Sauron", 0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pRead_Elendil", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_084",
        "title": "First Audience With Ar-Pharazôn the Golden",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "pRead_Pharazon", "Greater Than or Equal To", -0.85),
        "prose": (
            "The royal avenue climbs into Armenelos, City of the Kings, where gilded pillars catch "
            "the western afternoon like stacked shields. Within the Great Hall, beneath tapestries "
            "of storm-ships and conquered Umbar, sits Ar-Pharazôn the Golden — mightiest and "
            "proudest of all mortal kings since the rising of the Sun. He wears a crown won by "
            "seizing his cousin Míriel against the laws of Elros, and his knuckles grip the ivory "
            "scepter with iron impatience. Yet your Maia eyes pierce right through the gilded mail: "
            "silver threads creep through his beard, faint lines of sleeplessness carve the corners "
            "of his mouth, and every mirror in the hall has been turned subtly to the wall. He does "
            "not hate you; he envies your ageless brow. Leaning forward on his dais, he asks why "
            "the self-styled King of Men surrendered without loosing a single arrow."
        ),
        "options": [
            {
                "text": "Answer with honeyed gravity: confess that no sovereign of Middle-earth could rival Númenor's majesty — and hint that you know secrets even the Valar withhold.",
                "reactions": [
                    {
                        "text": "Ar-Pharazôn's rigid shoulders ease by half an inch, and his eyes kindle with dangerous hunger. You have struck both notes at once: his towering vanity as conqueror and his secret panic before the approaching grave. Before the guards can lead you back to the cells, he bids them set you in a guarded chamber near his council-stair.",
                        "next": "enc_086",
                        "des": ("Guile_Candor", 0.50, "pThrall_Zigur", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("pRead_Pharazon", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "The King's Men murmur in triumphant approval, drinking in your praise of their unmatched navy, while Ar-Pharazôn leans closer to ask softly what manner of lore survives from before the Sun. You answer just enough to leave him sleepless until dawn.",
                        "next": "enc_087",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "From the shadowed left pillar, an older councillor — Amandil of Andúnië — shifts his hand to his sword-pommel as your silver cadence fills the hall. Ar-Pharazôn ignores his boyhood friend's warning glance, already leaning toward the strange light in your eyes.",
                        "next": "enc_086",
                        "des": ("pRead_Elendil", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "pThrall_Zigur",
                        "effects": [
                            ("pThrall_Zigur", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Speak as one sovereign engineer to another: offer to rebuild Númenor's harbors, mines, and eastern tribute-ledgers in exchange for freedom of the palace.",
                "reactions": [
                    {
                        "text": "Ar-Pharazôn laughs sharply, impressed by your audacity, and tests your claim on the spot with figures from Pelargir's customs-rolls. Within ten minutes you expose three leaks in his colonial treasury. Impressed despite himself, the King orders your chains removed inside the palace walls.",
                        "next": "enc_086",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your practical brilliance wins the greedy admirals faster than any dark spell could. Already they picture iron-clad galleys and boundless gold flowing from Harad — while you calculate how easily an empire built on appetite can be steered toward the western horizon.",
                        "next": "enc_087",
                        "des": ("pRead_Pharazon", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn accepts your administrative counsel with cool, measured reserve, reminding you before his bannermen that sovereign kings of Westernesse do not bargain with eastern captives. Yet when he dismisses the glittering court at dusk, he keeps your wax-tablet of harbor equations right beside his wine-goblet.",
                        "next": "enc_086",
                        "des": ("Autonomy_Fealty", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Strike directly at his unspoken wound: remark softly that an Emperor who humbled Mordor should not have to grow old and die like a beggar.",
                "vis": make_gate_and("pRead_Pharazon", "Greater Than or Equal To", 0.22, "p2Pharazon_Fear_Valar", "Greater Than or Equal To", 0.18),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "Domination_Mercy", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Silence drops like an iron portcullis across the gilded hall. Ar-Pharazôn's hand freezes white upon his scepter; for one terrible instant the guards expect him to order your head struck off. Instead his voice drops to a hoarse whisper: 'Clear the hall. Leave the prisoner standing before me.'",
                        "next": "enc_087",
                        "des": ("p2Pharazon_Fear_Valar", 0.50, "pRead_Pharazon", 0.45, 0.10, ("Guile_Candor", 0.35, -0.25)),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("pRead_Pharazon", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn flushes dark with fury at your insolence and threatens to cast you into the deepest vault of Armenelos — yet his eyes betray him, darting back to your unlined face with desperate jealousy. By midnight a royal messenger quietly unlocks your door for private discourse.",
                        "next": "enc_086",
                        "des": ("Domination_Mercy", 0.45, "Guile_Candor", -0.30, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pThrall_Zigur", 0.10),
                            ("Guile_Candor", -0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "The daring arrow pierces straight to the marrow of Númenor's sickness. Across the hall, King's Men exchange feverish glances — for you have spoken aloud the one grievance every proud Dúnadan nurses in the dark against the West.",
                        "next": "enc_087",
                        "des": ("Morgoth_Echo", 0.40, "pThrall_Zigur", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pThrall_Zigur", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("FairForm_Terror", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Speak little and let the quiet resonance of the hidden One Ring weigh subtly upon the King's gilded council.",
                "reactions": [
                    {
                        "text": "Without uttering a threat, you let the warm golden gravity of your hidden Ring ripple gently through the hall's incense. Courtiers find themselves leaning forward whenever you breathe, unable to name why Ar-Pharazôn's golden throne suddenly feels slightly smaller beside your stillness.",
                        "next": "enc_086",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.35, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.04),
                        ],
                    },
                    {
                        "text": "The King feels the faint, unfamiliar weight of a greater will pressing against his pride and mistaking it for solemn reverence, rises to grant you courtesy of speech. Only Amandil shivers as though a northern wind passed through the sun-warmed hall.",
                        "next": "enc_087",
                        "des": ("FairForm_Terror", 0.40, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pDread_Sauron", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Reaching quietly through the hidden One Ring inside this sacred island costs a subtle, telling spark of effort, reminding you that Elenna was raised from the deep by the Valar themselves. Better to bend these proud mortal minds through cunning words than brute sorcery alone.",
                        "next": "enc_086",
                        "des": ("Order_Chaos", 0.40, "pRead_Pharazon", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Ring_Anchor", 0.08),
                            ("pRead_Pharazon", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_085",
        "title": "Measuring the Court — Amandil and the King's Men",
        "acceptability": make_gate_and("pRead_Elendil", "Greater Than or Equal To", -0.80, "Order_Chaos", "Greater Than or Equal To", -0.90),
        "prose": (
            "In your first turning of the seasons within Armenelos, you are granted leave to walk "
            "the terraced gardens under light guard — and you waste not an hour. Númenor's great "
            "court is already split along a hairline fault wider than any sea-chasm. On the sunlit "
            "colonnades gather the King's Men: proud mariners, tax-lords of the southern colonies, "
            "and scholars who curse the Eldar in whispers for possessing ageless life. In the "
            "quieter cypress walks stands a dwindling remnant of the Faithful, led by Amandil, "
            "Lord of Andúnië — once Ar-Pharazôn's dearest friend — and his tall, clear-eyed son "
            "Elendil. Amandil still keeps the King's ear by force of ancient affection, though "
            "every day grows colder between them. To become master of Westernesse, you must judge "
            "how to fracture that old friendship without tipping Amandil into premature rebellion."
        ),
        "options": [
            {
                "text": "Cultivate the ambitious young captains of the King's Men with lessons in metallurgy, navigation, and siege-craft.",
                "reactions": [
                    {
                        "text": "Within months, the brightest naval lords crowd your shaded cloister like eager apprentices. You gift them improved bronze-alloys and star-charts while casually framing the Faithful as timid antiques clinging to Elvish apron-strings. Before Ar-Pharazôn notices, half his court speaks in your cadences.",
                        "next": "enc_086",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pRead_Pharazon", 0.08),
                        ],
                    },
                    {
                        "text": "Your practical Aulëan genius effortlessly outshines every royal minister in Armenelos. The ambitious sea-captains marvel aloud that a defeated eastern king teaches cleaner hull-framing and alloy-tempering than their own venerable guilds, turning their gratitude into zealous loyalty before you have whispered a single dark heresy.",
                        "next": "enc_087",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.06),
                        ],
                    },
                    {
                        "text": "Tall Elendil observes your burgeoning academy from the shaded cypress terrace and warns his father in grave whispers that you are forging Númenor's martial pride into an iron bridle. Amandil doubles his private counsels with the King, forcing you to sharpen your political wedge.",
                        "next": "enc_086",
                        "des": ("pRead_Elendil", 0.40, "pDread_Sauron", 0.40, 0.04),
                        "coupling": "pRead_Elendil",
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("p2Elendil_Weakness_Sauron", -0.06),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Approach Amandil directly in the cypress walk with faultless courtesy, testing how deeply his loyalty to the King still holds.",
                "reactions": [
                    {
                        "text": "Amandil meets your luminous smile with steady, sorrowful eyes that remind you uncomfortably of Finrod Felagund. He refuses every bait of philosophy, yet in guarding his tongue he betrays his true vulnerability: he will never lift a blade against his boyhood friend Ar-Pharazôn.",
                        "next": "enc_087",
                        "des": ("pRead_Elendil", 0.50, "Guile_Candor", 0.35, 0.08, ("FairForm_Terror", 0.35, -0.25)),
                        "coupling": "pRead_Elendil",
                        "effects": [
                            ("pRead_Elendil", 0.14),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pRead_Pharazon", 0.08),
                        ],
                    },
                    {
                        "text": "Your polite conversation under the cypresses is observed by royal spies — exactly as you planned. By evening, jealous courtiers whisper to Ar-Pharazôn that the Lord of Andúnië parleys secretly with state prisoners, sowing the first thorn of distrust between old friends.",
                        "next": "enc_086",
                        "des": ("Guile_Candor", 0.50, "pRead_Pharazon", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pThrall_Zigur", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Amandil speaks one quiet sentence before departing: 'All fairest things fade in Middle-earth, prisoner, save honor — and you have forgotten its shape.' For a fleeting breath the reproach brushes an old Aulëan nerve before you bury it beneath iron amusement.",
                        "next": "enc_087",
                        "des": ("pRemorse_Sauron", 0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("pDread_Sauron", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Feed covert colonial dossiers to Ar-Pharazôn's chamberlains accusing Faithful ship-masters of smuggling Elvish letters from Tol Eressëa.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.15, "Domination_Mercy", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("pRead_Pharazon", "Greater Than or Equal To", 0.15, "pRead_Elendil", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "Half-truths grafted onto real harbor manifests work like slow mercury. Ar-Pharazôn's paranoia flares against the western ports, ordering Andúnië's ships inspected by his own wardens. Amandil's influence cracks visibly while your reputation for sharp statecraft climbs toward the throne.",
                        "next": "enc_086",
                        "des": ("Guile_Candor", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "The quiet purges drive the remaining Faithful steadily eastward toward the great firth of Rómenna, concentrating Amandil's noble house in a single walled harbor where your paid informants can count every keel and sail — though Elendil's watchful captains grow far harder to infiltrate.",
                        "next": "enc_087",
                        "des": ("Order_Chaos", 0.45, "pRead_Elendil", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Even the King's Men pause briefly at the cold surgical neatness of your frame-up. You watch them accept the lie anyway — proving once again that Men who desire an excuse for cruelty will gladly rent a Maia's pen.",
                        "next": "enc_086",
                        "des": ("Morgoth_Echo", 0.40, "pThrall_Zigur", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_086",
        "title": "The Theology of the Void — Naming Melkor the Giver of Freedom",
        "acceptability": make_gate_and("pThrall_Zigur", "Greater Than or Equal To", -0.60, "Guile_Candor", "Greater Than or Equal To", -0.75),
        "prose": (
            "Three winters have passed since your chains fell away, and tonight you stand alone with "
            "Ar-Pharazôn in the cedar-scented star-chamber atop Armenelos's citadel. Outside, white "
            "moonlight silvers the sleeping roofs of the greatest city of Men; inside, a single "
            "brazier burns between you. The King has asked the question he dared pose to no priest "
            "of Meneltarma: who truly rules the Darkness beyond the Encircling Seas, and why must "
            "kings who conquered the earth crumble into bone? A cold, exquisite irony curls behind "
            "your fair smile. You despise Melkor's blind nihilism — the broken Vala howling in "
            "exile beyond the Door of Night — yet his name is the sharpest lever ever forged to pry "
            "Númenor from Eru and the West. Tonight you unveil the gospel of the Dark: that Ilúvatar "
            "is a phantom devised by the jealous Valar to keep Men meek, while Melkor alone is Lord "
            "of All and Giver of Freedom."
        ),
        "options": [
            {
                "text": "Preach Melkor as the cosmic Liberator who defied Manwë's monopoly, naming Eru a fairy-tale spun by Elvish priests to justify mortal death.",
                "reactions": [
                    {
                        "text": "Your silver voice weaves blasphemy into dazzling metaphysics. Ar-Pharazôn drinks down every syllable like spiced wine: if the One is merely a Valarin lie, then rebellion is no sin, only courage! As dawn greys the windows, the King embraces you as his foremost prophet and dark counsellor.",
                        "next": "enc_088",
                        "des": ("Guile_Candor", 0.50, "pThrall_Zigur", 0.45, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pThrall_Zigur", 0.14),
                            ("Guile_Candor", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pRemorse_Sauron", -0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Inside your chest, a silent laugh chills your own breath: you are elevating your ruined, despised former master into a shining savior of mortal autonomy solely to make Ar-Pharazôn kneel to your altar. Never in three Ages has an Aulëan smith forged so crooked a masterpiece.",
                        "next": "enc_089",
                        "des": ("pRead_Melkor", 0.45, "Autonomy_Fealty", 0.40, 0.06, ("Morgoth_Echo", 0.30, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pThrall_Zigur", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you name the Void sovereign, the faint echo of the Timeless Halls stirs uncomfortably beneath your ribs — for you alone in this room know with terrible certainty that Ilúvatar is no fable. You smother the tremor beneath cool eloquence.",
                        "next": "enc_088",
                        "des": ("pRemorse_Sauron", 0.35, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pThrall_Zigur", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("pRemorse_Sauron", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Frame the Void as uncarved raw matter awaiting imperial will — promising Ar-Pharazôn an architecture of eternity built by Men and Maiar together.",
                "reactions": [
                    {
                        "text": "You speak less of wild chaos than of grand imperial craft: new realms beyond the world's rim, unbroken by decay, where kings rule without fading. Ar-Pharazôn's statesman-pride leaps to meet your vision, binding his throne to your blueprint of gilded dominion.",
                        "next": "enc_088",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Pharazon", 0.12),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "By draping Melkor's cold shadow in luminous Aulëan geometry, you make the dark doctrine intoxicating and palatable even to sober royal scholars of Armenelos. Only the dwindling Faithful recognize the ancient poison of Angband coiled cleanly inside your crisp architectural metaphors of mastery.",
                        "next": "enc_089",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn nods eagerly, yet his greedy questions reveal he cares far less for building new worlds than for plundering the Undying Lands already gleaming west of his horizon. You note the narrow compass of his vanity and adjust your snare.",
                        "next": "enc_089",
                        "des": ("pRead_Pharazon", 0.45, "p2Pharazon_Fear_Valar", 0.35, 0.04),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pThrall_Zigur", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Perform a subtle conjuration over the brazier — letting the dark smoke open a brief, dizzying window into the timeless starless Void.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", 0.10, "Craft_Sorcery", "Less Than or Equal To", 0.55),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.00, "pThrall_Zigur", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "The brazier flame turns indigo, and for three heartbeats the stone ceiling dissolves into a vast wheel of unmade dark humming with forbidden power. Ar-Pharazôn drops to one knee, shaken to his bones, convinced you are no mere mortal wizard but the sole herald of the True Dark.",
                        "next": "enc_088",
                        "des": ("Morgoth_Echo", 0.50, "Craft_Sorcery", -0.35, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("pThrall_Zigur", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "A ripple of cold sorcery escapes the tower casement and makes the leaves of Nimloth shudder in the court below. Down in the shadows, Isildur and Elendil's watchers sense at once that a black priesthood has been born inside the palace.",
                        "next": "enc_089",
                        "des": ("pDread_Sauron", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Calling openly upon the ancient Morgoth-shadow wakes an old, hungry resonance inside your own immortal veins — intoxicating, corrosive, and recklessly vast. You quench the indigo brazier sharply before Ar-Pharazôn's dazzled eyes, reminding yourself silently that you wear Melkor's myth as a mask, never as a collar.",
                        "next": "enc_088",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("pTrust_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Avoid naming Melkor boldly at first; instead erode Ar-Pharazôn's faith in Meneltarma with patient Socratic questions until he demands a darker god himself.",
                "reactions": [
                    {
                        "text": "Every time the King praises Eru's gift of the island, you ask mildly why a loving Father locks His strongest children behind a sea-fence while granting Elves eternal spring. By midnight Ar-Pharazôn himself slams his wine-cup down and cries out for a Power that rewards daring — walking straight into your open hands.",
                        "next": "enc_088",
                        "des": ("pRead_Pharazon", 0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.14),
                            ("Guile_Candor", 0.14),
                            ("pThrall_Zigur", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Because the proud King believes he uncovered this liberating heresy through his own piercing intellect, he defends it with tenfold royal stubbornness against Amandil's anguished pleas. Your patient, invisible artistry leaves not a single telltale fingerprint anywhere along the widening fracture in the court.",
                        "next": "enc_089",
                        "des": ("FairForm_Terror", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Your relentless, quiet questions leave Ar-Pharazôn haunted rather than triumphant — pacing the moonlit marble floor until dawn in grey terror of the silent, unanswering sky. You watch serenely from the shadows; mortal fear of death is an even surer leash than imperial ambition.",
                        "next": "enc_088",
                        "des": ("p2Pharazon_Fear_Valar", 0.50, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("pRead_Pharazon", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_087",
        "title": "Whispering of the Ban and the Undying West",
        "acceptability": make_gate_and("p2Pharazon_Fear_Valar", "Greater Than or Equal To", -0.75, "FairForm_Terror", "Greater Than or Equal To", -0.80),
        "prose": (
            "From the high western headland of Andustar, the Great Sea lies flat as hammered gold "
            "beneath a dying sun. On crystal evenings such as this, keen-eyed Dúnedain swear they "
            "can glimpse the pale lantern-gleam of Avallónë upon Tol Eressëa — the farthest rim of "
            "the Undying Lands, forever forbidden to mortal keels by the Ban of the Valar. Beside "
            "you on the wind-scoured parapet stands Ar-Pharazôn, his crimson mantle snapping behind "
            "him, staring westward with the fierce, bitter hunger of a dying eagle. 'Why should the "
            "Lords of the West hoard endless years upon that single shore,' he mutters, 'while the "
            "rulers of the world wither like dry reeds?' You know the truth: the soil of Aman does "
            "not make mortals immortal; it would only scorch them faster like moths in a candle. "
            "Yet one lie whispered into this salt wind could turn the mightiest fleet in Arda "
            "against the Valar themselves."
        ),
        "options": [
            {
                "text": "Tell the exquisite, fatal lie: promise him that whoever sets foot upon the Undying Shore claims everlasting life by right of conquest.",
                "reactions": [
                    {
                        "text": "You paint Aman as a hoarded treasury of youth guarded solely by timid heralds who dread the spears of Westernesse. Ar-Pharazôn's breathing quickens; the silver strands in his beard seem suddenly unbearable. On that cliff-edge, the seed of the Great Armament strikes root in his blood.",
                        "next": "enc_088",
                        "des": ("Guile_Candor", 0.50, "p2Pharazon_Fear_Valar", 0.45, 0.08),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Even as your smooth voice drips honeyed certainty into the sea-wind, you quietly weigh the catastrophic wager behind it: should Ar-Pharazôn's gilded armada actually sail west against Aman, the Valar themselves must destroy their favorite mortal children — leaving Middle-earth stripped of its sole rival empire.",
                        "next": "enc_089",
                        "des": ("pRead_Pharazon", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Far down the headland road, a watchman of Andúnië sees the King pointing westward beside your pale cloak and rides hard for Rómenna. Elendil's kin hear the chilling rumor that the Ban itself is now spoken of with scorn at court.",
                        "next": "enc_089",
                        "des": ("pDread_Sauron", 0.45, "pRead_Elendil", 0.35, 0.04),
                        "coupling": "pDread_Sauron",
                        "effects": [
                            ("pDread_Sauron", 0.12),
                            ("pRead_Elendil", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Counsel strategic patience: warn him that breaching the Ban rashly invites needless ruin while the boundless kingdoms of Middle-earth still wait for imperial order.",
                "reactions": [
                    {
                        "text": "Your unexpected sobriety startles Ar-Pharazôn — and makes him trust your judgment twice as deeply. If even the Dark Lord of Mordor weighs the West with cool caution, then surely your guidance is statecraft rather than madness! Yet his eyes still drift back to the distant western glow.",
                        "next": "enc_088",
                        "des": ("Order_Chaos", 0.50, "pRead_Pharazon", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("pRead_Pharazon", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("p2Pharazon_Fear_Valar", -0.06),
                        ],
                    },
                    {
                        "text": "You sketch an intoxicating alternative: an unbroken maritime empire stretching from Lindon to the Utter South, with Armenelos as eternal capital and yourself as immortal Regent beside the throne. Ar-Pharazôn listens intently, torn between earthly glory and terror of the grave.",
                        "next": "enc_088",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Your unexpected strategic moderation briefly puzzles the Faithful spies listening intently from the terraced orchards below the cliff — could High Counsellor Zîgur truly seek to preserve Númenor intact as his own gilded imperial throne rather than shatter Westernesse upon Aman's white cliffs?",
                        "next": "enc_089",
                        "des": ("FairForm_Terror", 0.45, "pRead_Elendil", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Remind him venomously of Eönwë and the Valar's cold silence after the War of Wrath, kindling raw resentment against the Eldar of Tol Eressëa.",
                "reactions": [
                    {
                        "text": "Speaking from genuine ancient grievance gives your voice terrifying heat. You recall the proud silver banners of the West and how lightly they abandoned Middle-earth once their victory was won. Ar-Pharazôn's jaw tightens in kindred rage; from tonight, Elvish ships will never again find harbor in Elenna.",
                        "next": "enc_088",
                        "des": ("Morgoth_Echo", 0.45, "p2Pharazon_Fear_Valar", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pThrall_Zigur", 0.10),
                            ("p2Eonwe_Mercy_Sauron", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "The King commands that every chronicle praising the Eldar be locked from public view, and looks upon Nimloth the White Tree in his palace court with sudden, uneasy suspicion — a reminder of gifts from shores that now bar him out.",
                        "next": "enc_089",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.30, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("p2Pharazon_Fear_Valar", 0.10),
                        ],
                    },
                    {
                        "text": "Naming Eönwë on the salt wind brings back a sharp, unbidden memory of the sunlit shore after Beleriand's ruin — and the mercy you fled out of pride. You turn sharply away from the western glare before the King can read your face.",
                        "next": "enc_088",
                        "des": ("p2Eonwe_Mercy_Sauron", 0.40, "pRemorse_Sauron", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Eonwe_Mercy_Sauron", 0.06),
                            ("pRemorse_Sauron", 0.06),
                            ("Guile_Candor", 0.08),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Slip up to Armenelos's white star-observatory after midnight and lay your palms upon the veiled Palantír of Andúnië to gaze across the Straight Road.",
                "secret": True,
                "vis": make_metric_gate("Guile_Candor", 0.30, "FairForm_Terror", 0.25, 0.80, "pThrall_Zigur", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("pRead_Pharazon", "Greater Than or Equal To", 0.10, "p2Pharazon_Fear_Valar", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "The cedar latch yields silently to a touch of Aulëan craft. Beneath the dome of stars, the dark globe drinks the pressure of your palms and wakes in pale silver fire — drawing your gaze straight across the forbidden waters toward the gleaming white tower of Avallónë.",
                        "next": "page_secret_04",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.45, 0.12, ("pThrall_Zigur", 0.35, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("pThrall_Zigur", 0.08),
                        ],
                    },
                    {
                        "text": "The Seeing-stone hums against your fingertips with a resonance older than Númenor itself — Fëanor's craft answering Aulë's foremost pupil across an Age of exile. Sea-mists part inside the crystal, pulling you into a stark, breathless communion with the Undying West.",
                        "next": "page_secret_04",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "As your hands hover above the veiled globe, footsteps echo on the marble stair below — Faithful guards changing watch around Nimloth's court! You draw the silk pall swiftly back over the stone and descend into the midnight courtyard before any eye sees you.",
                        "next": "enc_089",
                        "des": ("pDread_Sauron", 0.40, "Autonomy_Fealty", 0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_088",
        "title": "High Counsellor Zîgur and the Silencing of the Faithful",
        "acceptability": make_gate_and("pThrall_Zigur", "Greater Than or Equal To", -0.60, "Order_Chaos", "Greater Than or Equal To", -0.85),
        "prose": (
            "The bronze manacles have been melted down and recast into a golden chain of office "
            "resting lightly across your shoulders. In the crowded streets of Armenelos, heralds "
            "proclaim you Zîgur — the Wizard, High Counsellor to the Sceptre — and lords who once "
            "spurned easterners now elbow one another to catch your smile. At your quiet urging, "
            "Ar-Pharazôn has dismissed aged Amandil from the Royal Council, driving the last "
            "unbought voice of Andúnië back to the eastern harbor of Rómenna. The Elven tongues "
            "of Quenya and Sindarin are now barred by edict; white swans no longer beat northward "
            "from Tol Eressëa; and spies in silver-gilt cloaks walk every quay. Yet the Faithful "
            "remain unbroken in spirit behind closed shutters, whispering of Eru and the ancient "
            "oaths of Elros. Now that you hold the royal seal itself, you must choose how harshly "
            "to close the vise upon Elendil's kindred."
        ),
        "options": [
            {
                "text": "Isolate the Faithful in Rómenna under strict harbor-tolls and informers, keeping them alive as useful scapegoats for the King's wrath.",
                "reactions": [
                    {
                        "text": "Cold statecraft serves you better than clumsy massacre. By penning Amandil's house in the eastern haven and seizing their inland estates, you keep Ar-Pharazôn constantly enraged against an internal enemy while your tax-collectors strip their wealth into the Temple treasury.",
                        "next": "enc_090",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Elendil", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your measured exile leaves Elendil's captains room to breathe by the eastern docks — a calculated leniency that prevents desperate riots in Armenelos, yet unwittingly leaves the Faithful near the very ships they will one day need to flee.",
                        "next": "enc_091",
                        "des": ("pRead_Elendil", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "pRead_Elendil",
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.08),
                        ],
                    },
                    {
                        "text": "Behind the harbor-wardens' complacent backs, tall Elendil gathers the dwindling remnant of the Faithful into quiet, unyielding steel discipline. Disquieting word reaches your cedar desk that even in exile and disgrace, the Lords of Andúnië refuse to let Nimloth the White Tree stand unwatched.",
                        "next": "enc_090",
                        "des": ("pDread_Sauron", 0.45, "p2Elendil_Weakness_Sauron", -0.35, 0.04),
                        "coupling": "pDread_Sauron",
                        "effects": [
                            ("pDread_Sauron", 0.12),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                            ("pRead_Elendil", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash the King's Men to seize Faithful households by night, breaking their resistance through open terror and public confiscation.",
                "reactions": [
                    {
                        "text": "Torches flare along the marble terraces as armed bands drag Elf-friends from their courtyards in iron collars. The screams shatter Armenelos's ancient peace forever; Ar-Pharazôn watches from his balcony grim and unyielding, now bound to your shadow by blood he cannot wash clean.",
                        "next": "enc_091",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("pThrall_Zigur", 0.12),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Your swift terror breaks the timid houses at once; lords who prayed on Meneltarma a year ago now race to denounce their neighbors and subscribe gold to your coming sanctuary. Only the iron core around Elendil endures unbroken in the dark.",
                        "next": "enc_090",
                        "des": ("pThrall_Zigur", 0.45, "pDread_Sauron", 0.40, 0.05),
                        "coupling": "pThrall_Zigur",
                        "effects": [
                            ("pThrall_Zigur", 0.14),
                            ("pDread_Sauron", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("p2Pharazon_Fear_Valar", 0.08),
                        ],
                    },
                    {
                        "text": "Watching terrified noblemen burn their own heirloom Elvish scrolls and star-charts in the marble plazas wakes a cold, bitter satisfaction — yet beneath it stirs a fleeting pang of Aulëan distaste at watching so much fine ancient lore reduced to swirling, smoky ash.",
                        "next": "enc_091",
                        "des": ("Craft_Sorcery", 0.35, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Seduce the younger sons of Faithful houses with appointments in your new royal academies, hollowing out Amandil's faction from within without shedding blood.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.20, "FairForm_Terror", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("pThrall_Zigur", "Greater Than or Equal To", 0.20, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Your fair, tireless brilliance accomplishes what clubs could never do: ambitious youths from Andúnië trade their fathers' quiet prayers for your lectures on star-navigation and deep metallurgy. Amandil ages ten winters in a single season watching his own kin turn away from the West.",
                        "next": "enc_091",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.10, ("Domination_Mercy", 0.15, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Elendil", 0.10),
                        ],
                    },
                    {
                        "text": "Not all yield — Isildur and Anárion reject your gilded chairs with blazing scorn — yet your bloodless conquest leaves Armenelos orderly, productive, and fiercely devoted to High Counsellor Zîgur as the true architect of Westernesse's golden noon.",
                        "next": "enc_090",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your gentle, bloodless conversion of Westernesse's noblest youth briefly alarms jealous Ar-Pharazôn himself, who notices with narrowed eyes how eagerly the royal academy cheers Zîgur's name before his own. You swiftly bow low and dedicate every gleaming charter solely to the Golden King's eternal glory.",
                        "next": "enc_091",
                        "des": ("pRead_Pharazon", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pThrall_Zigur", 0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_089",
        "title": "The Midnight Raid on Nimloth — Isildur's Fruit",
        "acceptability": make_gate_and("pRead_Elendil", "Greater Than or Equal To", -0.80, "pDread_Sauron", "Greater Than or Equal To", -0.75),
        "prose": (
            "In the walled Courts of the King stands Nimloth the Fair, child of Celeborn of Tol "
            "Eressëa and living emblem of the Eldar's grace. Since your shadow fell across "
            "Armenelos, the White Tree has ceased to blossom and its silver leaves hang silent in "
            "the warm air; yet Ar-Pharazôn still shrinks from the axe, haunted by old Tar-Palantir's "
            "prophecy that the line of the Kings shall end when Nimloth dies. You set iron-mailed "
            "guards around the court to ensure no Faithful hand nears it. Then, on a moonless "
            "midnight, horns shrill and steel rings across white marble! A lone disguised youth — "
            "Isildur, elder son of Elendil — has scaled the portico, plucked a single pale fruit "
            "from the sacred boughs, and carved his way through six of your chosen wardens, "
            "leaving blood bright upon the flagstones as he vanishes into the terraced alleys. "
            "You step onto the colonnade with the spilled blood still steaming."
        ),
        "options": [
            {
                "text": "Seize the raid as your decisive proof of Faithful treason and wake Ar-Pharazôn at once to demand Nimloth's immediate felling.",
                "reactions": [
                    {
                        "text": "Before the blood dries on the marble, you lead the sleepless King into the desecrated court and show him his slain guards. Fury eclipses old superstition in a heartbeat. Ar-Pharazôn swears by the Dark that no Elvish relic shall ever again mock his throne, sealing the White Tree's doom before sunrise.",
                        "next": "enc_090",
                        "des": ("Guile_Candor", 0.50, "pThrall_Zigur", 0.45, 0.08),
                        "coupling": "pThrall_Zigur",
                        "effects": [
                            ("pThrall_Zigur", 0.14),
                            ("Guile_Candor", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "You turn the stinging embarrassment of your own guards' failure into a razor-sharp political blade: furious Ar-Pharazôn blames Amandil's former leniency for the midnight intrusion and grants your Temple-architects full royal warrant to clear the central hill of Armenelos without further delay.",
                        "next": "enc_091",
                        "des": ("Order_Chaos", 0.45, "pRead_Pharazon", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pRead_Pharazon", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you stoke the King's outrage, a cold unease lingers in your mind: a single mortal youth bled through six veteran blades to save one white seed. You mark the name Isildur in iron ink inside your memory.",
                        "next": "enc_090",
                        "des": ("pRead_Elendil", 0.50, "pDread_Sauron", 0.35, 0.04),
                        "coupling": "pRead_Elendil",
                        "effects": [
                            ("pRead_Elendil", 0.14),
                            ("pDread_Sauron", 0.10),
                            ("p2Elendil_Weakness_Sauron", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash shadow-hounds and dark sorcery through the alleys of Armenelos to hunt the bleeding thief before the white fruit can be planted.",
                "reactions": [
                    {
                        "text": "Your midnight phantoms sweep the lower wards in a howling squall, tearing open cellar doors and shattering lanterns until half the city cowers beneath its beds. Yet Elendil's kin smuggle the dying Isildur through a sea-drain toward Rómenna just ahead of your fangs — leaving the fruit hidden and your terror unmistakable.",
                        "next": "enc_091",
                        "des": ("Craft_Sorcery", -0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("Domination_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Though bleeding Isildur escapes half-dead into the sea-mist before dawn, your dark midnight hunt captures three Faithful couriers and lays bare their hidden river-stairs. For the first time in Armenelos's bright history, pale citizens whisper behind bolted shutters of werewolf-shadows stalking the white marble walls.",
                        "next": "enc_090",
                        "des": ("Domination_Mercy", 0.45, "pDread_Sauron", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("pRead_Elendil", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "Drawing openly upon your ancient Tol-in-Gaurhoth sorcery inside the sunlit white city costs you a subtle veil of fair glamour; Ar-Pharazôn's own mailed guards recoil half a step when your lengthened shadow glides across the silent fountain, awed and deeply chilled in equal measure.",
                        "next": "enc_091",
                        "des": ("Ring_Anchor", 0.40, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pThrall_Zigur", 0.08),
                            ("p2Pharazon_Fear_Valar", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Inspect the severed bough closely with Aulëan precision, tracing the faint silver sap-trail and gauging the stubborn vitality of Elendil's bloodline.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.15, "pRead_Elendil", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "You touch a drop of glowing white sap beside dark mortal blood on the stone and read the entire night like a blueprint: the raiders came from Rómenna, not Andúnië, and they mean to save a seed for exile beyond the sea. Knowledge of their hidden readiness is worth ten dead youths.",
                        "next": "enc_090",
                        "des": ("pRead_Elendil", 0.50, "Order_Chaos", 0.45, 0.10, ("Craft_Sorcery", 0.35, -0.25)),
                        "coupling": "pRead_Elendil",
                        "effects": [
                            ("pRead_Elendil", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Studying the silent, grieving Tree reminds you of Yavanna's bright saplings on Almaren before the Lamps fell. For one quiet instant you admire the fierce courage of Isildur's theft — a rival craftsman refusing to let a masterpiece vanish from Arda.",
                        "next": "enc_090",
                        "des": ("pRemorse_Sauron", 0.40, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pRead_Elendil", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "You seal the blood-spattered courtyard quietly before sunrise and dispatch cool, systematic watch-ledgers to the eastern roads — ensuring that while your masons clear Armenelos's central hill for the Great Temple, your unseen informants already count every hull in Elendil's quiet shipyards at Rómenna.",
                        "next": "enc_091",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pThrall_Zigur", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dismiss the stolen fruit with cold scorn: let the Faithful hoard a dry twig while you take the entire island and its King.",
                "reactions": [
                    {
                        "text": "You laugh softly beside the cooling marble. What is one stolen pip against three hundred leagues of golden harbors, ten thousand bronze-prowed warships, and an Emperor eating from your hand? By sunrise you turn Ar-Pharazôn's attention straight to laying the foundations of your monumental dome.",
                        "next": "enc_091",
                        "des": ("Autonomy_Fealty", 0.45, "pThrall_Zigur", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pRead_Elendil", -0.04),
                        ],
                    },
                    {
                        "text": "Your serene, effortless contempt calms the shaken palace wardens at once and persuades proud Ar-Pharazôn that the Faithful have sunk into desperate night-burglars — hastening his fierce royal decree to fell the White Tree and erase every lingering trace of Elvish memory from his courts.",
                        "next": "enc_090",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Arrogance carries a hidden price: unpursued in the grey hours before dawn, the white fruit is planted in secret in Rómenna and puts forth its first silver shoot — a small, luminous defiance that will outlive Armenelos itself.",
                        "next": "enc_091",
                        "des": ("p2Elendil_Weakness_Sauron", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("pDread_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", -0.04),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_090",
        "title": "The Hewing of the White Tree",
        "acceptability": make_gate_and("pThrall_Zigur", "Greater Than or Equal To", -0.75, "Domination_Mercy", "Greater Than or Equal To", -0.85),
        "prose": (
            "Noon burns pale and motionless over the King's Courts. At last Ar-Pharazôn has "
            "yielded his final scruple, and six towering woodsmen of the King's Men step forward "
            "with broad-bladed axes of polished Númenórean steel. Before them stands Nimloth the "
            "Fair — older than half the dynasties of Westernesse, its bark pale as moonlit silver, "
            "its quiet boughs bearing the distant kinship of Telperion itself. Thousands press "
            "against the gilded rails in breathless hush. Ar-Pharazôn watches from his ivory chair, "
            "his knuckles white, half-expecting thunder to crack the cloudless sky at the first "
            "blow. When the first wedge bites deep, no lightning falls; only bright white chips "
            "scatter across the porphyry paving, filling the air with a sharp, heartbreaking scent "
            "of spring gardens far beyond the Sea. As the great trunk groans and tilts toward the "
            "stones, all eyes turn to you."
        ),
        "options": [
            {
                "text": "Command Nimloth's pale timber carried directly to the central altar-pit as the inaugural fuel for Melkor's sacred fire.",
                "reactions": [
                    {
                        "text": "The White Tree crashes down in a shuddering sigh of silver leaves, and before the dust settles, your acolytes bind its fragrant limbs in black bronze chains. When the first white wood catches fire upon the Temple hill, the bitter-sweet smoke tells every citizen that the Old World is dead.",
                        "next": "enc_092",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pThrall_Zigur", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pRemorse_Sauron", -0.12),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn exhales a ragged laugh as the heavens stay mute above the fallen trunk. Seeing no Vala strike him down convinces the King that your theology of the Void is true — and seals his absolute surrender to your counsel.",
                        "next": "enc_092",
                        "des": ("pThrall_Zigur", 0.50, "p2Pharazon_Fear_Valar", 0.40, 0.05),
                        "coupling": "pThrall_Zigur",
                        "effects": [
                            ("pThrall_Zigur", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "High across the pale western sky, a single razor-thin cirrus cloud stretches out like the shadow of a great eagle's wingtip — unnoticed by the cheering, blood-flushed crowd below, yet unmistakable to your immortal sight. Manwë atop Taniquetil has witnessed the steel axe bite into Telperion's last heir.",
                        "next": "enc_093",
                        "des": ("pRead_Pharazon", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("p2Eonwe_Mercy_Sauron", -0.10),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Proclaim the Tree's fall as the birth of a new Age of Men, turning the spectacle into an imperial ceremony of triumph rather than petty spite.",
                "reactions": [
                    {
                        "text": "Raising both fair hands above the fallen silver boughs, you declare that Westernesse has outgrown Elvish tutelage at last. Trumpets blare; wine pours through the avenues; even waverers among the nobles cheer as sacrilege is dressed in the clean marble robes of imperial destiny.",
                        "next": "enc_092",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Pharazon", 0.08),
                        ],
                    },
                    {
                        "text": "You command the King's finest masons to pave over Nimloth's pale severed stump with fitted slabs of black basalt inlaid with an eight-rayed star of beaten gold — erasing the White Tree's memory with cold architectural finality while preparing Armenelos's eyes for your colossal dome.",
                        "next": "enc_092",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "At the edge of the plaza, thunder rumbles faintly out of a clear western sea just as your triumphant oration ends. Courtiers glance uneasily at the darkening horizon, looking instantly to you for reassurance against the anger of the West.",
                        "next": "enc_093",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Quietly preserve a splinter of Nimloth's pale heartwood inside your sleeve before the torches take it, studying how Aman's light endures inside mortal matter.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.15, "Ring_Anchor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.00, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Even an enemy of the Valar does not waste rare substance. Beneath your golden robe, the fragrant silver chip pulses faintly against the One Ring's heat — teaching you new harmonics of preservation and decay even as the rest of Nimloth feeds the smoking pit.",
                        "next": "enc_092",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.40, 0.10, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "The cool, poignant fragrance of Eldamar clinging to your fingertips wakes a sudden, solitary memory of Yavanna's bright unmarred groves in the forgotten Spring of Arda. You seal the pale wooden relic inside a cold lead tube before such perilous nostalgia can soften your hand.",
                        "next": "enc_093",
                        "des": ("pRemorse_Sauron", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "As you tuck the silver sliver away, a sudden gust from the west whips across the fallen leaves and scatters white ash straight into Ar-Pharazôn's eyes. The King curses the Valar aloud, driving Armenelos straight toward the storm-clouds gathering over the sea.",
                        "next": "enc_093",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("pThrall_Zigur", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_091",
        "title": "Raising the Five-Hundred-Foot Temple of Melkor",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.85, "Craft_Sorcery", "Greater Than or Equal To", -0.85),
        "prose": (
            "Now Aulë's fallen apprentice unleashes his full architectural majesty upon the central "
            "hill of Armenelos. Under your compass and tireless oversight, ten thousand Númenórean "
            "masons quarry black basalt and pale marble to raise a circular temple unmatched in "
            "the annals of Men. Its floor spans more than five hundred feet from rim to rim; its "
            "windowless outer walls stand fifty feet thick, pierced only by bronze doors taller "
            "than ship-masts; and crowning the vast drum rises a soaring dome roofed in beaten "
            "silver that blazes like a second moon across Elenna. Yet at the very center of the "
            "dome you leave a wide circular oculus above a sunken altar-pit of porphyry and iron. "
            "For all its blinding silver splendor today, you know that once the great fires burn "
            "beneath that opening, soot and dark smoke will blacken the shining dome until it looms "
            "over Armenelos like a charred crown. Standing beneath the unfinished vault, you choose "
            "the hidden nature woven into its stones."
        ),
        "options": [
            {
                "text": "Bind the temple's colossal masonry with subtle Ring-geometry so every chant inside amplifies awe and obedience toward your throne.",
                "reactions": [
                    {
                        "text": "Every acoustic curve of the five-hundred-foot rotunda focuses whisper and drumbeat back onto your high obsidian seat. When the silver dome closes overhead, mortals stepping through the bronze doors feel their knees weaken before a single word is spoken — your greatest instrument of psychological dominion.",
                        "next": "enc_092",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pThrall_Zigur", 0.14),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "The flawless Aulëan acoustics and towering proportions leave even bitter rivals breathless. Ar-Pharazôn proclaims the Temple the supreme wonder of the world, never guessing that its hidden geometric focal point locks onto your One Ring rather than his golden scepter.",
                        "next": "enc_092",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "No sooner do the last hammered silver plates gleam bright across your finished five-hundred-foot pinnacle than brooding western storm-clouds darken into menacing eagle-shapes above the harbors — as though the Lords of Aman recognize the exact ancient Aulëan craft now turned in defiance against their sky.",
                        "next": "enc_093",
                        "des": ("p2Pharazon_Fear_Valar", 0.40, "pDread_Sauron", 0.40, 0.04),
                        "coupling": "pDread_Sauron",
                        "effects": [
                            ("pDread_Sauron", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Crown the silver pinnacle with brazen lightning-rods and dark iron wards designed to drink the wrath of Manwë's approaching storms.",
                "reactions": [
                    {
                        "text": "Knowing the Elder King's fury of old, you lace the silver dome with concealed copper veins running down through fifty feet of stone into the bedrock. Let the clouds gather over Andustar; when thunder strikes Armenelos, your pinnacle will stand unbroken as a miracle before mortal eyes.",
                        "next": "enc_093",
                        "des": ("Craft_Sorcery", 0.50, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pThrall_Zigur", 0.10),
                            ("pRead_Pharazon", 0.08),
                        ],
                    },
                    {
                        "text": "You weave cold sorcerous wards directly alongside your copper metalwork so the soaring silver pinnacle answers approaching western squalls with crackling, eerie violet fire. Watchers aboard ships ten leagues out at sea swear the new Temple dome gleams like a lidless eye staring straight back at Taniquetil.",
                        "next": "enc_093",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", 0.06),
                            ("pDread_Sauron", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.10),
                        ],
                    },
                    {
                        "text": "Your preparations for heavenly assault do not escape Ar-Pharazôn's anxious gaze. When he asks quietly if the Lords of the West truly dare strike his city, you smile and invite him to consecrate the altar-pit beneath the open oculus.",
                        "next": "enc_092",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("pRead_Pharazon", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Carve secret subterranean vaults beneath the altar-pit stocked with nautical charts, ciphers, and mithril alloys — preparing either eternal rule or rapid flight.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.15, "Autonomy_Fealty", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.10, "pRead_Pharazon", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "Just as you once sank unmarked shafts beneath Angband, you seal private chambers below the porphyry floor where no priest or King's Man may set foot. Whether Westernesse becomes your eternal citadel or drowns in western fury, Mairon never builds without a contingency.",
                        "next": "enc_092",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.45, 0.10, ("Order_Chaos", 0.40, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "From those quiet, lamp-lit vaults you also trace secret sight-lines toward Rómenna's eastern harbor and the high beacon-towers of Andustar — laying the exact hidden infrastructure needed should you ever choose to hijack or redirect Ar-Pharazôn's coming royal fleet.",
                        "next": "enc_093",
                        "des": ("pRead_Pharazon", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pThrall_Zigur", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Digging so deep beneath Armenelos's central hill makes the ancient volcanic bedrock hum with a faint, uneasy subterranean tremor — as though the drowned stone pillar of Elenna itself still remembers the cold abyss out of which Ossë once raised it.",
                        "next": "enc_092",
                        "des": ("pRead_Elendil", 0.40, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("p2Pharazon_Fear_Valar", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dedicate the towering sanctuary with grim, thunderous grandeur — letting the sheer scale of blackened stone dwarf even Meneltarma's silent peak in mortal minds.",
                "reactions": [
                    {
                        "text": "Once the silver dome rises above the royal terraces, no eye in Armenelos turns upward toward Eru's green mountain anymore. Every avenue funnels toward your bronze doors, and the first dark wreaths of furnace-smoke begin staining the gleaming roof to bruised pewter and soot.",
                        "next": "enc_092",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Your monumental architectural defiance challenges the western sky itself: the moment the final silver keystone settles cleanly into the central oculus, the sea-wind rises hot and sulfurous, rattling every bronze shutter along the marble coast as unseen eagles shriek above the gathering clouds.",
                        "next": "enc_093",
                        "des": ("FairForm_Terror", -0.40, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Standing alone under the vast darkened vault, you feel a chilling echo of Angband's iron rotunda reborn here in gilded marble and beaten silver — grander, smoother, and far deadlier because these proud mortal builders raised their own prison with cheering hands.",
                        "next": "enc_092",
                        "des": ("pThrall_Zigur", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "pThrall_Zigur",
                        "effects": [
                            ("pThrall_Zigur", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_092",
        "title": "Smoke Over Armenelos and the Altars of Sacrifice",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.80, "pThrall_Zigur", "Greater Than or Equal To", -0.60),
        "prose": (
            "The silver dome of your great Temple is silver no longer. Month after month, greasy "
            "plumes have climbed from the central oculus until the gleaming plates turned black "
            "as pitch, and a bitter cloud now hangs low over the gilded avenues of Armenelos, "
            "drifting even across the abandoned slopes of Meneltarma where no white-robed king "
            "dares ascend to pray. First the fragrant wood of Nimloth burned in the porphyry pit; "
            "soon the King's Men brought bound captives from their southern colonies — and then "
            "denounced Faithful dragged from Rómenna's alleys — casting living men into the dark "
            "fire while chanting that Melkor might deliver Númenor from Death. Yet Death does not "
            "stay its hand; sickness, madness, and brawling knives stalk the shadowed streets "
            "faster than before. Standing at the rim of the smoking pit in fair, unstained robes, "
            "you judge how far to drive this blood-fever."
        ),
        "options": [
            {
                "text": "Preside personally over the fiery liturgy, binding Ar-Pharazôn's guilt so deeply to the altar that he can never retreat toward the Valar.",
                "reactions": [
                    {
                        "text": "You speak the dark invocations in ringing Adûnaic while the fire reflects bright gold off your calm, unlined face. Watching the sacrifices, Ar-Pharazôn crosses the final invisible bridge: after such smoke has risen toward Taniquetil, no pardon can ever wait for him in the West — only war.",
                        "next": "enc_094",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("pRemorse_Sauron", -0.14),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Your relentless fiery ritual drives the last undecided noble houses into frantic devotion or terrified, shuttered silence. Far east in Rómenna, aged Amandil weeps openly beneath the soot-poisoned sky and begins secretly provisioning a swift, unmarked barque for a desperate western crossing.",
                        "next": "enc_095",
                        "des": ("pDread_Sauron", 0.45, "pRead_Elendil", 0.40, 0.05),
                        "coupling": "pDread_Sauron",
                        "effects": [
                            ("pDread_Sauron", 0.14),
                            ("pRead_Elendil", 0.10),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "The theatrical cruelty works with frightening speed across Armenelos, yet even beneath your cool fair mask you feel the coarse Morgothian poison seeping into your own pristine design — turning an orderly maritime empire of master craftsmen into a feverish, brawling slaughterhouse.",
                        "next": "enc_094",
                        "des": ("Order_Chaos", -0.35, "Morgoth_Echo", 0.45, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Order_Chaos", -0.08),
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pThrall_Zigur", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Channel the frantic zeal away from random slaughter and into strict imperial mobilization — turning dread of death into shipyards, foundries, and disciplined ranks.",
                "reactions": [
                    {
                        "text": "You curb the mob's drunken bloodlust with sharp Aulëan decrees: Melkor despises wasted labor, you proclaim, and demands hulls of oak, bronze rams, and unbreakable discipline. Armenelos's hysteria hardens overnight into cold, terrifying industrial purpose as the Great Armament begins.",
                        "next": "enc_094",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "By substituting measured colonial tribute and disciplined shipyard conscription for endless public executions, you keep Númenor's master shipwrights and navigators wholly intact — preserving a formidable maritime empire whether you hurl it against Aman or bend it eastward under your own steady hand.",
                        "next": "enc_094",
                        "des": ("pRead_Pharazon", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                    {
                        "text": "Your sudden cold administrative restraint startles Elendil's watchful scouts in the eastern harbor; they realize with a chill that High Counsellor Zîgur is no raving blood-fanatic, which only deepens their sober dread of the patient, calculating immortal intelligence now guiding Armenelos.",
                        "next": "enc_095",
                        "des": ("pRead_Elendil", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Quietly spare select Faithful captives from the altar behind closed doors, extracting their sea-lore and knowledge of Amandil's hidden movements.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.20, "pRead_Elendil", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.65, "Order_Chaos", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Behind the Temple's smoke-veiled lower arches, your quiet interrogations yield gold far richer than ash: you learn of Elendil's nine secret vessels riding at anchor beyond Rómenna's cape and of Amandil's whispered intention to dare the western mist himself.",
                        "next": "enc_095",
                        "des": ("Guile_Candor", 0.50, "pRead_Elendil", 0.45, 0.10, ("Domination_Mercy", 0.15, -0.30)),
                        "coupling": "pRead_Elendil",
                        "effects": [
                            ("pRead_Elendil", 0.14),
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                    {
                        "text": "A few shaken Faithful captives purchase their quiet release by mapping Andúnië's hidden coves and eastern anchorages for your imperial naval clerks. Even in apparent mercy, your calculation remains utterly glacial — wasting neither mortal blood nor intelligence when either can purchase leverage.",
                        "next": "enc_094",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pThrall_Zigur", 0.08),
                            ("pRead_Elendil", 0.10),
                        ],
                    },
                    {
                        "text": "One grey-haired shipwright of Andúnië spits quietly at your unstained silken hem and walks toward the roaring altar-pit anyway, praising Ilúvatar in forbidden Quenya until the dark smoke steals his breath. His stubborn, unbreakable serenity unsettles your spirit far more than any drawn sword.",
                        "next": "enc_095",
                        "des": ("pRemorse_Sauron", 0.40, "pDread_Sauron", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.08),
                            ("pDread_Sauron", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Domination_Mercy", -0.04),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_093",
        "title": "Eagle-Clouds of Manwë — Standing Unscathed in the Lightning",
        "acceptability": make_gate_and("p2Pharazon_Fear_Valar", "Greater Than or Equal To", -0.75, "Autonomy_Fealty", "Greater Than or Equal To", -0.85),
        "prose": (
            "Then out of the Utter West come the final warnings of the Lords of Aman. Vast "
            "storm-clouds shaped like giant eagles sweep across the sea, their wings edged with "
            "blood-red twilight and cold golden fire, towering until their pinions shadow half "
            "Elenna. Beneath them the earth groans; tremors crack marble aqueducts, and a thin "
            "feather of smoke curls unbidden from the green crown of Meneltarma itself. Suddenly "
            "jagged spears of white lightning plunge through the crimson dusk, striking down "
            "boastful captains in the plazas and shattering gilded masts in the western havens. "
            "Citizens fall weeping to the paving-stones, crying out that Manwë has come in wrath. "
            "Then a blinding pillar of blue-white fire splits the zenith and slams squarely onto "
            "the blackened silver dome of your Temple, wrapping the pinnacle in roaring radiance. "
            "You step straight out onto the brazen cupola through the blistering static, robes "
            "whipping in the gale, wholly unscathed."
        ),
        "options": [
            {
                "text": "Spread your fair arms wide inside the dying corona of lightning and laugh aloud, proclaiming Melkor's triumph over Manwë's hollow thunder.",
                "reactions": [
                    {
                        "text": "Ozone scorches the parapet around your boots, yet not a hair upon your radiant brow is singed. Ten thousand trembling voices roar from the avenues below, hailing Zîgur not merely as counsellor, but as a living god whom even the Elder King's thunderbolts cannot touch.",
                        "next": "enc_094",
                        "des": ("pThrall_Zigur", 0.50, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "pThrall_Zigur",
                        "effects": [
                            ("pThrall_Zigur", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("p2Eonwe_Mercy_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Standing untouched inside Manwë's fire thrills you with fierce, reckless pride. Ar-Pharazôn watches from the palace balcony as his last lingering awe of the West evaporates; before midnight he summons his admirals to lay the keels of the Great Armament.",
                        "next": "enc_094",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pRemorse_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "From the eastern cliffs above Rómenna, Elendil and Amandil watch your blazing silhouette crowning the blackened dome and know that the hour of grace has closed. Amandil turns quietly to his son to speak of a final, forbidden voyage west.",
                        "next": "enc_095",
                        "des": ("pDread_Sauron", 0.45, "pRead_Elendil", 0.40, 0.04),
                        "coupling": "pDread_Sauron",
                        "effects": [
                            ("pDread_Sauron", 0.14),
                            ("pRead_Elendil", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Channel the lightning smoothly through your concealed Aulëan grounding-rods into the bedrock, turning heavenly wrath into serene theatrical mastery.",
                "reactions": [
                    {
                        "text": "The blazing bolt pours through hidden copper veins beneath your soles and vanishes silently into the hill, leaving you framed in a clean halo of golden sparks. To the awe-struck King's Men it looks like effortless divinity; to you it is simply superior engineering.",
                        "next": "enc_094",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Even while playing the miracle-worker for the cheering plazas, your cool mind measures the exact force of Manwë's strike: it was a warning shot, not an execution — proving the Valar still hesitate to slay the Children of Ilúvatar outright.",
                        "next": "enc_094",
                        "des": ("pRead_Pharazon", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pRead_Pharazon", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.08),
                        ],
                    },
                    {
                        "text": "You descend smoothly from the smoking silver cupola with unruffled regal composure and dispatch mounted couriers eastward along the coast road to watch Rómenna's frightened Faithful, anticipating accurately that aged Amandil will read Manwë's eagle-clouds as a final summons to act.",
                        "next": "enc_095",
                        "des": ("pRead_Elendil", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pThrall_Zigur", 0.08),
                            ("p2Elendil_Weakness_Sauron", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Absorb the violent charge straight into the One Ring upon your hidden hand, testing your forged anchor against the living thunder of Taniquetil.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.15, "Autonomy_Fealty", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.10, "pThrall_Zigur", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "The golden band burns white-hot against your palm, drinking Manwë's lightning until the dome hums like a struck anvil and every shadow in Armenelos snaps razor-sharp. Your Ring holds — proving your craft can endure even the storm-breath of the Elder King.",
                        "next": "enc_094",
                        "des": ("Ring_Anchor", 0.55, "Autonomy_Fealty", 0.40, 0.10, ("Craft_Sorcery", 0.30, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "A shuddering shock runs straight through your Ring-tether, momentarily flashing an involuntary image of Mount Doom's molten heart beneath the crimson sky. You master the recoil swiftly, yet remember with sober respect how vast a gulf separates a Maia from the One.",
                        "next": "enc_095",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "The absorbed lightning blows back outward in a dazzling ring of violet flame that tears the low eagle-clouds apart for a full league around Armenelos's hill. Far below in the rain-slick avenues, the frantic populace drops trembling to its knees in terror and adoration alike.",
                        "next": "enc_094",
                        "des": ("FairForm_Terror", -0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Descend calmly into the terrified plaza below and steady Ar-Pharazôn's trembling lords, painting the eagle-clouds as a desperate bluff by fading western powers.",
                "reactions": [
                    {
                        "text": "Your soft, reassuring cadence stills the screaming crowd faster than royal trumpets. Look around, you tell them gently: the clouds already fray and the island stands whole! Shame replaces fear on the lords' faces, hardening their resolve to answer the West with bronze prows.",
                        "next": "enc_094",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.08),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn grips your forearm beneath the smoking portico, his fingers cold with age and defiance alike. 'They dare threaten me in my own city,' he hisses. You bow gently and offer him nine years of shipwright blueprints already inked in your sleeve.",
                        "next": "enc_094",
                        "des": ("pRead_Pharazon", 0.45, "p2Pharazon_Fear_Valar", 0.40, 0.05),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "While your calm, honeyed voice stills the panic across Armenelos's avenues, the crimson western gale strips half the fragrant silver blossoms from Andustar's noble groves and carries a cold, unmistakable portent of coming ruin straight across the island to Amandil's quiet doorstep in Rómenna.",
                        "next": "enc_095",
                        "des": ("pRead_Elendil", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "pRead_Elendil",
                        "effects": [
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("p2Pharazon_Fear_Valar", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_094",
        "title": "Nine Years of the Great Armament",
        "acceptability": make_gate_and("pThrall_Zigur", "Greater Than or Equal To", -0.55, "Order_Chaos", "Greater Than or Equal To", -0.80),
        "prose": (
            "Ar-Pharazôn is growing old. He counts two hundred winters now, and though royal "
            "balms still gloss his heavy armor, you hear the dry catch in his breath when he "
            "climbs the ivory stair. Terror of the waiting dark consumes every thought he holds, "
            "and at your whisper he has committed all Westernesse to an enterprise never seen "
            "before or since in Arda: the Great Armament. For nine relentless years the ancient "
            "forests of Elenna crash beneath bright axes; foundries belch soot day and night from "
            "Eldalondë to Rómenna; and floating castles of gilded oak, iron prows, and crimson "
            "sails choke the bays until the sea itself disappears beneath timber. In the center "
            "of the harbor rises the King's colossal many-oared throne-ship, Alcarondas. Walking "
            "the roaring slipways beside your draftsmen, you hold Númenor's entire destiny in your "
            "ink-stained hands — to launch it straight onto Aman's doom, or bend its helm to a "
            "colder design."
        ),
        "options": [
            {
                "text": "Drive the nine-year shipbuilding fever to maximum scale and speed, ensuring Ar-Pharazôn's armada sails west too colossal to turn back.",
                "reactions": [
                    {
                        "text": "Your logistical mastery turns an entire island into one gleaming shipyard. Ten thousand sails stitch red against the smoke; captains vie madly for the vanguard toward Tol Eressëa. You smile behind your ledger: whether the Valar smash them or bleed trying, Mordor's sole earthly rival is sailing straight into a furnace.",
                        "next": "enc_096",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "As the forests strip bare and war-horns ring across the firths, reports reach your tent from Rómenna: old Amandil has quietly vanished seaward, and Elendil's nine vessels sit loaded with chests and pale saplings beyond the eastern cape.",
                        "next": "enc_095",
                        "des": ("pRead_Elendil", 0.45, "pDread_Sauron", 0.40, 0.05),
                        "coupling": "pRead_Elendil",
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Your relentless nine-year pace leaves aged Ar-Pharazôn trembling with exultant, sleepless madness as he inspects the colossal bronze rams of his flagship Alcarondas. Not a single royal councillor dares whisper caution anymore; all Westernesse has become an iron arrow drawn to the very breaking point.",
                        "next": "enc_096",
                        "des": ("p2Pharazon_Fear_Valar", 0.50, "pThrall_Zigur", 0.40, 0.04),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("pThrall_Zigur", 0.12),
                            ("FairForm_Terror", -0.06),
                            ("Morgoth_Echo", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Tighten naval cordons around Rómenna and the eastern capes to trap Elendil's Faithful before the fleet sails.",
                "reactions": [
                    {
                        "text": "You divert fast interceptor-galleys and temple spies toward the eastern firth, determined that no heirloom, Seeing-stone, or rebel prince escapes the coming reckoning. Yet Elendil's captains know every fog-bank of their native coast, setting up a tense game of shadows on the eve of launch.",
                        "next": "enc_095",
                        "des": ("pRead_Elendil", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Elendil", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Your tightened eastern watch intercepts whispered rumors of Amandil's desperate voyage before the grey lord's small barque clears the outer harbor skerries — giving your intelligence clerks a crisp, clear picture of the Faithful's final gamble even as the great western war-trumpets begin to sound.",
                        "next": "enc_095",
                        "des": ("Guile_Candor", 0.45, "pDread_Sauron", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pRead_Elendil", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "While your watchful spies scour Rómenna's fog-bound docks for hidden sails, aging Ar-Pharazôn grows fiercely impatient for immortal glory and orders the main armada weighed ahead of schedule — surging out of the western bays in a glittering, seemingly unstoppable golden crescent.",
                        "next": "enc_096",
                        "des": ("pRead_Pharazon", 0.40, "p2Pharazon_Fear_Valar", 0.40, 0.04),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pThrall_Zigur", 0.08),
                            ("pDread_Sauron", 0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Secretly place your own hand-picked Temple navigators aboard the vanguard squadrons and rig a hidden recall-beacon atop Andustar's cliff — keeping a last-second eastern pivot open.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.15, "Order_Chaos", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("pThrall_Zigur", "Greater Than or Equal To", 0.20, "pRead_Pharazon", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "Behind the roar of war-drums, you construct a masterwork of quiet contingency: two hundred sworn admirals carry your sealed signal-ciphers, ready to break off the western crossing at one green flare from the headland and wheel the greatest armada in history straight toward Middle-earth instead.",
                        "next": "enc_095",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.45, 0.10, ("pThrall_Zigur", 0.40, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Pharazon", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Even if Ar-Pharazôn's mortal frenzy sweeps blindly past your green recall-cipher at the brink of Aman, your hand-picked Temple navigators ensure that every eastern sea-chart, bullion-chest, and armed colonial garrison in Umbar and Pelargir answers Zîgur's private seal once the western storm breaks.",
                        "next": "enc_096",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Standing high atop Andustar's wind-scoured beacon-tower looking down across the glittering thousand-ship horizon, you feel a cold, crystalline thrill of pure Aulëan control: for the first time in three Ages, you hold both total devastation and unbroken empire balanced cleanly upon one fingertip.",
                        "next": "enc_096",
                        "des": ("pRead_Pharazon", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_095",
        "title": "Amandil's Last Voyage and the Breaking of the Ban",
        "acceptability": make_gate_and("pRead_Elendil", "Greater Than or Equal To", -0.80, "p2Pharazon_Fear_Valar", "Greater Than or Equal To", -0.75),
        "prose": (
            "The hour of breaking arrives in golden silence and bronze thunder. First comes "
            "breathless word from Rómenna: grey-haired Amandil has slipped past your harbor-chains "
            "with three devoted servants in a swift unbannered barque, sailing eastward at dawn "
            "to fool your spies before wheeling sharply west into the forbidden mists — daring "
            "to play Eärendil once more and beg mercy from the Valar for his doomed people. "
            "Meanwhile, his son Elendil holds nine black-sailed vessels riding quietly off "
            "Rómenna's eastern cape, packed with heirloom Palantíri and the young white shoot of "
            "Nimloth, waiting on a rising wind. And on the western coast, Ar-Pharazôn climbs "
            "aboard the towering castle-ship Alcarondas in full gilded panoply. Ten thousand "
            "silver trumpets shatter the still air as the Great Armament lifts anchor and breaks "
            "the Ban of the Valar forever."
        ),
        "options": [
            {
                "text": "Let Amandil vanish into the western mist and ignore Elendil's nine ships: keep every eye fixed on Ar-Pharazôn's breaking of the Ban.",
                "reactions": [
                    {
                        "text": "One old man in a skiff cannot halt ten thousand oars driven by imperial panic, and nine fugitive hulls mean nothing beside the ruin of Westernesse. You return calmly to Armenelos's blackened Temple to await the moment Ar-Pharazôn's heel touches the white sand of Aman.",
                        "next": "enc_096",
                        "des": ("pThrall_Zigur", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pThrall_Zigur", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even as the trumpets fade westward, your scorn for nine small ships plants a future iron harvest: unharried off Rómenna's eastern cape, Elendil's captains lash down the seven Seeing-stones and the White Sapling, ready to ride whatever tempest rises.",
                        "next": "enc_096",
                        "des": ("p2Elendil_Weakness_Sauron", 0.45, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("p2Elendil_Weakness_Sauron", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pRead_Elendil", -0.06),
                        ],
                    },
                    {
                        "text": "Suddenly the wind dies utterly across the whole island, and the western sky turns the bruised color of iron before the storm. The sea begins to pull away from Rómenna's marble quays far faster than any mortal fleet can sail.",
                        "next": "enc_097",
                        "des": ("p2Pharazon_Fear_Valar", 0.50, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch your swiftest fire-galleys and black-cloaked marines to board Elendil's nine ships off Rómenna before they can weigh anchor.",
                "reactions": [
                    {
                        "text": "Your interceptors race across the glassy firth with grappling-irons raised — yet before they close to bowshot, a strange sudden wind leaps straight out of the West, filling Elendil's sails alone and thrusting his nine hulls cleanly beyond reach while your galleys wallow in the trough.",
                        "next": "enc_096",
                        "des": ("pRead_Elendil", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pRead_Elendil", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("p2Elendil_Weakness_Sauron", -0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Though the nine Faithful ships escape the cordon, your archers burn their shore-stores and force Elendil to cut his cables in desperate haste — ensuring the exiles reach Middle-earth battered, scattered, and deeply haunted by your relentless pursuit.",
                        "next": "enc_096",
                        "des": ("Order_Chaos", 0.45, "pDread_Sauron", 0.45, 0.05),
                        "coupling": "pDread_Sauron",
                        "effects": [
                            ("pDread_Sauron", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "As your baffled marines curse the sudden howling eastern gale lifting Elendil's nine dark keels cleanly clear of the reef, a deafening subterranean crack rolls across the entire island from the west — the first unmistakable roar of the great chasm splitting the sea itself!",
                        "next": "enc_097",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pDread_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Cast a cold, far-reaching veil of sorcerous fog across the Straight Road to swallow Amandil's lonely barque before his plea can reach Valinor.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.45, "Morgoth_Echo", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "You pour a sliver of your Ring's shadow into the twilight sea-mists; Amandil's little barque disappears forever into nameless grey waters, never heard of again in song or tale. Yet whether he perished or somehow reached Aman's quiet strand, the Valar have already seen Alcarondas cross the line.",
                        "next": "enc_096",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.10, ("Ring_Anchor", 0.35, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pDread_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Your cold sorcerous chill tangles the twilight western currents around Amandil's wake, yet far beyond the misty horizon you feel something unimaginably vaster than Manwë's wind stir in terrible answer — an absolute stillness that freezes even your dark chant half-spoken in your throat.",
                        "next": "enc_097",
                        "des": ("Ring_Anchor", 0.45, "p2Pharazon_Fear_Valar", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "No messenger returns from the fog, and Elendil stands pale upon his high poop-deck watching the west swallow his father forever — swearing a cold, quiet oath against your name that will echo down to the slopes of Orodruin.",
                        "next": "enc_096",
                        "des": ("pDread_Sauron", 0.50, "pRead_Elendil", 0.35, 0.04),
                        "coupling": "pDread_Sauron",
                        "effects": [
                            ("pDread_Sauron", 0.14),
                            ("pRead_Elendil", 0.10),
                            ("p2Elendil_Weakness_Sauron", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stand beside Ar-Pharazôn's parting barge to offer a final golden benediction — locking eyes with the King one last time to read whether any leash still holds him.",
                "reactions": [
                    {
                        "text": "Ar-Pharazôn grips your fair shoulders with trembling, iron-gauntleted hands, his eyes blazing like hot coals beneath his grey brows. 'Keep my throne until I return deathless, Zîgur!' he cries. You bow gracefully, measuring the exact fragile thread of thralldom still linking his flagship to your shore-beacons.",
                        "next": "enc_096",
                        "des": ("pRead_Pharazon", 0.50, "pThrall_Zigur", 0.45, 0.08),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("p2Pharazon_Fear_Valar", 0.10),
                        ],
                    },
                    {
                        "text": "As the royal barge pulls away toward Alcarondas's gilded ladder, you see that fear of death has already half-unseated his reason. Should you choose to hold or break this empire at the final heartbeat, you know precisely which chord to strike.",
                        "next": "enc_096",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pRead_Pharazon", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even before the last golden sails clear Andustar's western headland, the coastal tide drops ten full cubits in a single breathless hush, stranding anchored harbor-craft groaning upon wet white mud. The final act of Westernesse has broken upon you sooner than any mortal or Maia calculation foretold.",
                        "next": "enc_097",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("pThrall_Zigur", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_096",
        "title": "The Golden Fleet Lands on Aman — Laughter in the Black Dome",
        "acceptability": make_gate_and("pThrall_Zigur", "Greater Than or Equal To", -0.65, "Morgoth_Echo", "Greater Than or Equal To", -0.80),
        "prose": (
            "The crimson sails of the Great Armament have vanished beyond the western rim, and "
            "an unnatural, glass-still calm lies over Armenelos. Alone atop your obsidian throne "
            "at the center of the blackened five-hundred-foot Temple, you close your eyes and "
            "stretch your Maia senses westward across the hushed strait. You see it all with "
            "piercing clarity: Ar-Pharazôn's innumerable prows ringing silent Tol Eressëa, "
            "gliding beneath the cold shadow of Taniquetil, and grounding at last upon the "
            "immortal sands of Aman. The King of Men strides ashore proclaiming the Undying "
            "Lands his own, pitching golden pavilions around silent Tirion upon Túna. No arrow "
            "flies from Valinor. Instead you feel the Valar themselves lay down their ancient "
            "guardianship of Arda and call directly upon Ilúvatar! You throw back your fair "
            "head beneath the soot-stained dome and laugh aloud — exulting that your mortal "
            "rivals are utterly undone — until a terrible silence cracks the bedrock beneath "
            "your feet."
        ),
        "options": [
            {
                "text": "Exult in your dark triumph beneath the blackened dome, gripping the One Ring tightly as your laughter rings off the fifty-foot walls.",
                "reactions": [
                    {
                        "text": "Never since the sundering of the Two Lamps has a single mind toppled so mighty an empire without lifting a spear! Yet even as your triumphant laugh echoes back from the soot-black vault, the porphyry floor shears clean in half — and for the first time in an Age, ice pierces your immortal certainty.",
                        "next": "enc_097",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pRemorse_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "You expected Manwë's eagles or Tulkas's wrath upon the beaches of Aman — never this! Through the soles of your boots you feel the entire flat geometry of Arda groan and begin to bend, and your mocking grin freezes into stark shock.",
                        "next": "enc_097",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pThrall_Zigur", 0.08),
                        ],
                    },
                    {
                        "text": "Your hubris holds you seated a heartbeat too long while the sky beyond the oculus turns the color of drowning emerald. When the Temple's bronze doors blow inward, you realize too late that Ilúvatar is not striking merely the fleet — He is unmaking the island itself.",
                        "next": "enc_097",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "Order_Chaos", -0.35, 0.04),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Order_Chaos", -0.06),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Cut your laughter short at the first tremor and brace your spirit around the One Ring, preparing an emergency severance of your fair body.",
                "reactions": [
                    {
                        "text": "Aulëan instinct overrides vanity in half a breath: you recognize the harmonic of Eru's direct intervention from the Timeless Halls! Dropping every royal ornament, you gather the core of your fëa around the warm golden band on your hand just as Meneltarma erupts in white fire.",
                        "next": "enc_097",
                        "des": ("Order_Chaos", 0.50, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "With glacial, unsentimental composure you accept the unavoidable price of survival: this luminous fair shell that charmed both Eregion's smiths and Armenelos's kings will never endure the coming abyss. You begin methodically loosening its spiritual seams before the first black wave clears the western cliffs.",
                        "next": "enc_097",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Even as you gather your will to flee eastward across the breaking sea, a sharp pang of unexpected regret pierces you for the impending loss of this luminous masterpiece of flesh — never again across all turning Ages will you walk fair among Men or Elves.",
                        "next": "enc_097",
                        "des": ("FairForm_Terror", 0.45, "pRemorse_Sauron", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.06),
                            ("Ring_Anchor", 0.10),
                            ("pRemorse_Sauron", 0.06),
                            ("Order_Chaos", 0.08),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Race up the narrow bronze stair to the high beacon-gallery above the dome, seizing the green fire-lanterns while the last instant remains before the sea splits.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.18, "pThrall_Zigur", "Greater Than or Equal To", 0.20),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "pRead_Pharazon", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "Three steps at a time you climb into the breathless crimson twilight, your mind moving faster than lightning: the vanguard ships still hear your Seeing-stone and beacon-relays off Tol Eressëa's outer reefs! One razor-thin heartbeat separates eternal sovereignty from cosmic drowning.",
                        "next": "enc_097",
                        "des": ("Guile_Candor", 0.50, "pThrall_Zigur", 0.45, 0.10, ("Order_Chaos", 0.40, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pRead_Pharazon", 0.12),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "From the high balustrade you behold a sight burned forever into immortal memory: the entire western sea curling upward like a black green wall ten miles high while Elendil's nine tiny hulls catch an eastern wind and rocket toward Middle-earth.",
                        "next": "enc_097",
                        "des": ("pRead_Pharazon", 0.45, "pRead_Elendil", 0.40, 0.05),
                        "coupling": "pRead_Pharazon",
                        "effects": [
                            ("pRead_Pharazon", 0.12),
                            ("pRead_Elendil", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your steady fingers close tight around the brass recall-flint even as the blackened silver dome-plates shriek and buckle beneath your boots. All nine relentless years of craft, honeyed flattery, and dark theology narrow down in one breathless second to a single blinding decision.",
                        "next": "enc_097",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_097",
        "title": "The World Made Round — Akallabêth",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Ilúvatar Himself answers. Between Númenor and the Undying Lands, the ocean floor "
            "splits into a bottomless smoking abyss that swallows the Great Armament whole, "
            "while upon Aman's shore the Falling Hills crash down to bury Ar-Pharazôn and his "
            "mortal host until the Last Battle. In one inconceivable wrench of divine geometry, "
            "the flat earth bends into a sphere, tearing Valinor forever out of the circles of "
            "the world! A towering emerald-black wall of water engulfs Meneltarma's flaming "
            "summit, rolls straight across the marble terraces of Armenelos, and smashes the "
            "five-hundred-foot dome of your Temple into screaming rubble. Never had you dreamed "
            "the One would unmake the very shape of Arda. Boiling brine floods the obsidian "
            "sanctuary and begins tearing your fair body limb from luminous limb — forever "
            "stripping away your power to wear a guise pleasing to Men or Elves. Everything "
            "you forged across two Ages hangs upon this final breath."
        ),
        "options": [
            {
                "text": "Cling fiercely to the One Ring as Armenelos plunges into the boiling abyss, tearing your disembodied spirit free through the roaring surf.",
                "reactions": [
                    {
                        "text": "The silver dome collapses over your head and boiling water shreds your golden flesh to nothingness — never again shall you wear fair form! Yet your fierce will locks around the One Ring like iron tongs; a black storm-spirit bearing a single burning band of gold shoots eastward across the bent seas toward Mordor.",
                        "next": "enc_098",
                        "des": ("Ring_Anchor", 0.55, "Order_Chaos", 0.35, 0.06),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_act8_last_alliance"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Screaming saltwater strips every trace of Annatar and Zîgur away in a single blinding instant, leaving only naked malice bound to forged gold. Rising like a pillar of volcanic soot above the whirlpool, you race across the ruined ocean behind Elendil's nine storm-tossed hulls toward Barad-dûr's waiting spires.",
                        "next": "enc_098",
                        "des": ("Ring_Anchor", 0.45, "Morgoth_Echo", 0.45, 0.04),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_act8_last_alliance"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "You clutch desperately for the One Ring inside the crushing dark, yet your overstretched fëa lacks the tether to hold metal against the bending of the world! The golden band slips from your dissolving fingers into the cold abyssal trench, leaving your shattered will to scatter helplessly upon the salt wind.",
                        "next": "page_end_drowned_crown",
                        "des": ("Ring_Anchor", -0.55, "p2Pharazon_Fear_Valar", 0.40, -0.22),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("Ring_Anchor", -0.14),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("FairForm_Terror", -0.14),
                            ("Order_Chaos", -0.10),
                            ("Autonomy_Fealty", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Expend your fair shell deliberately as an ablative shield, casting it into the wave to ride the eastern storm-front cleanly back to Gorgoroth.",
                "reactions": [
                    {
                        "text": "With icy Aulëan precision you unbind your own radiant body before the crushing wall strikes, letting the gilded husk absorb the sea's first fury while your core fëa and Ring vault cleanly atop the roaring eastern gale. Stripped of beauty forever, you reach Orodruin intact and terrifyingly clear-headed.",
                        "next": "enc_098",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_act8_last_alliance"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", -0.14),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Sacrificing your fair mask without hesitation buys you swift passage over the churning foam. Passing unseen above Elendil's nine battered ships as they drive toward Middle-earth's drowned coasts, you mark their landfalls with cold precision before descending into the dark foundries of Barad-dûr.",
                        "next": "enc_098",
                        "des": ("pRead_Elendil", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "pRead_Elendil",
                        "activate_spools": ["spool_act8_last_alliance"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", -0.14),
                            ("Ring_Anchor", 0.10),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "The deliberate severance burns like white-hot iron across your spirit, leaving you forever terrible in aspect — a towering dark figure of blackened skin and scorching heat. Yet your mind survives wholly unclouded as the red ash of Gorgoroth rises ahead.",
                        "next": "enc_098",
                        "des": ("Autonomy_Fealty", 0.45, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act8_last_alliance"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Issue the secret recall-beacon before the armada touches Aman, commanding your sworn navigators to wheel Ar-Pharazôn's golden empire eastward instead.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.35, "pThrall_Zigur", "Greater Than or Equal To", 0.28),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.15, "pRead_Pharazon", "Greater Than or Equal To", 0.22),
                "reactions": [
                    {
                        "text": "An emerald blaze erupts from Andustar's cliff and flashes through the veiled Palantír straight into the vanguard's cabin! Your sworn admirals seize the helms one league short of Aman's strand; stunned by Zîgur's voice commanding the sea itself, Ar-Pharazôn turns his golden armada eastward — sparing Elenna and crowning you eternal master of Westernesse.",
                        "next": "page_end_priest_king_numenor",
                        "des": ("Guile_Candor", 0.50, "pThrall_Zigur", 0.50, 0.12, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "pThrall_Zigur",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("pThrall_Zigur", 0.14),
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.14),
                            ("pRead_Pharazon", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Autonomy_Fealty", 0.12),
                        ],
                    },
                    {
                        "text": "Your green recall-flare splits the twilight, yet Ar-Pharazôn's terror of death has outrun even your leash! Roaring that no wizard shall rob him of eternity, the Golden King strikes down your signal-officer and drives Alcarondas onto Aman's white sand — unleashing the Wave that rips away your fair body and flings you back to Mordor.",
                        "next": "enc_098",
                        "des": ("p2Pharazon_Fear_Valar", 0.55, "Domination_Mercy", 0.35, 0.06),
                        "coupling": "p2Pharazon_Fear_Valar",
                        "activate_spools": ["spool_act8_last_alliance"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Ring_Anchor", 0.12),
                            ("pRead_Pharazon", -0.06),
                            ("Morgoth_Echo", 0.12),
                        ],
                    },
                    {
                        "text": "Too well did you kindle mortal pride: Ar-Pharazôn refuses to turn back even at Zîgur's urgent command, stepping ashore beneath Taniquetil's shadow as the ocean yawns wide! Armenelos plunges beneath the green mountain of water, forcing your Ring-bound spirit to flee east in ragged smoke toward Gorgoroth.",
                        "next": "enc_098",
                        "des": ("Morgoth_Echo", 0.50, "pRead_Pharazon", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_act8_last_alliance"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Ring_Anchor", 0.12),
                            ("pThrall_Zigur", -0.08),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                ],
            },
            {
                "text": "Stand atop the collapsing silver dome defying the wrath of Ilúvatar until the towering emerald wave breaks straight over your crown.",
                "reactions": [
                    {
                        "text": "You refuse to kneel even as the sky splits and the world bends beneath your heels! Raising your Ring-hand into the roaring wall of green water, you curse the Valar until the dome explodes beneath you — tearing free as a blackened hurricane of shadow and ash driving straight for Mount Doom.",
                        "next": "enc_098",
                        "des": ("Morgoth_Echo", 0.50, "Ring_Anchor", 0.45, 0.06),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_act8_last_alliance"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Ring_Anchor", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("pRemorse_Sauron", -0.14),
                        ],
                    },
                    {
                        "text": "The colossal wave shatters fifty-foot stone and melts your fair guise into boiling foam, yet your defiant will refuses to yield its grip on the One Ring. Stripped forever of grace, you sweep eastward over the drowned star-isle like a thunderhead of iron hatred.",
                        "next": "enc_098",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act8_last_alliance"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.14),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.12),
                        ],
                    },
                    {
                        "text": "Pride outruns tether in the storm of the One: without a deep enough Ring-anchor to survive the full impact of the falling sea, your brazen defiance shatters your spirit clean from the golden band! The One Ring plunges into the sunken gulf while your spent shadow dissolves into salt-mist.",
                        "next": "page_end_drowned_crown",
                        "des": ("Ring_Anchor", -0.60, "Morgoth_Echo", 0.30, -0.22),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act7_akallabeth"],
                        "effects": [
                            ("Ring_Anchor", -0.14),
                            ("FairForm_Terror", -0.14),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", -0.10),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_act7_encounters(start_index: int = 82) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_act7_akallabeth",
        specs=ACT7_SPECS,
        start_creation_index=start_index,
        act_num=7,
    )

