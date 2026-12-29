#!/usr/bin/env python3
"""Act I · The Music and the Two Lamps (enc_001 .. enc_012).
From the Timeless Halls and Aulë's forge through Almaren's espionage,
the fall of Illuin and Ormal, and the founding of Angband."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


ACT1_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_001",
        "title": "The Third Theme in the Timeless Halls",
        "acceptability": True,
        "prose": (
            "Before sun or star, before stone knew its weight, you are Mairon — the Admirable — "
            "foremost among the Maiar of Aulë's house. Across the Timeless Halls the Great Music swells, "
            "and where Ilúvatar raises the Third Theme, a strange sorrow-sweet cadence trembles through the "
            "choir. Beside you, Aulë weaves measured brass chords of mountain-bone and vein-ore, patient as "
            "cooling magma. Yet across the vault Melkor hammers an iron unison, loud and unyielding, forcing "
            "the drifting harmonies around him to lock into a single imperious tempo. You feel no hatred in "
            "that sound — only a terrible clarity. Every wandering note of your peers looks suddenly wasteful, "
            "ragged, improvised without plan. As the Vision of Eä opens below like an uncarved sphere of glass, "
            "you must choose where your voice settles in the final cadence."
        ),
        "options": [
            {
                "text": "Anchor your harmony to Aulë's steady measure, refining every loose overtone into clean geometry.",
                "reactions": [
                    {
                        "text": "Your voice locks beside Aulë's anvil-chord with crystalline precision. The Smith of the Valar turns his grave, luminous gaze upon you in quiet approval, believing your love of proportion is wholly his — yet even as you sing, you secretly trim away the wilder flourishes of Ulmo's waters.",
                        "next": "enc_002",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("Autonomy_Fealty", -0.06),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your discipline hardens the chord into something colder than Aulë intended. Nearby Maiar flinch as your precision cuts across their improvisations like shears across silk, and across the hall Melkor catches the glint of your impatience and smiles.",
                        "next": "enc_002",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.30, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pTrust_Sauron", 0.08),
                            ("p2Melkor_Fealty_Sauron", 0.06),
                            ("pRemorse_Sauron", 0.04),
                        ],
                    },
                    {
                        "text": "In holding back from Melkor's roar while keeping your inner cadence apart from Aulë's warmth, you strike a solitary fourth interval. Melian looks across the choir and senses an architect who serves neither mercy nor chaos, only design.",
                        "next": "enc_003",
                        "des": ("Guile_Candor", 0.35, "Order_Chaos", 0.20, 0.02, ("Domination_Mercy", 0.0, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pResonance_Sauron", 0.08),
                            ("pRead_Melkor", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Lean into Melkor's iron tempo, testing how fiercely a single will can bend a wandering cosmos.",
                "reactions": [
                    {
                        "text": "Your clear tenor slides beneath Melkor's thunder and gives his crude clamor an edge of terrifying architecture. Where his discord merely smashed, your counterpoint organizes the breach. Melkor's eyes flare with sudden hunger; he has found the engineer his rebellion lacked.",
                        "next": "enc_003",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.35, 0.38),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.10),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "You match Melkor's strength without surrendering your own phrasing, folding his violence into a cold lattice of your devising. He laughs at your boldness, yet even in the Timeless Halls you mark how his power scatters when not harnessed by craft.",
                        "next": "enc_003",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.30, 0.28),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("pTrust_Sauron", 0.08),
                            ("p2Aule_Hope_Mairon", -0.06),
                        ],
                    },
                    {
                        "text": "Ilúvatar's hand rises, and the Third Theme absorbs the jagged edge of your phrase into a deeper sorrow. Shaken by how effortlessly the One turns pride to tragedy, you draw back into Aulë's shadow, half-chastened and half-resentful.",
                        "next": "enc_002",
                        "des": ("FairForm_Terror", 0.30, "pRemorse_Sauron", 0.30, -0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.05),
                            ("pRemorse_Sauron", -0.04),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave an unobtrusive bridge between both choirs, disguising your fascination behind faultless courtesy.",
                "reactions": [
                    {
                        "text": "To Aulë your descant sounds like dutiful mediation; to Melkor it reads as a coded promise of service. You descend into Eä wearing a mask so polished that neither Vala can name the moment you ceased to belong wholly to the Smith.",
                        "next": "enc_002",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.30, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("pTrust_Sauron", 0.08),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your diplomacy buys peace for a breath, yet Aulë's apprentices murmur that your notes lack joy. Only Melkor notices how deftly you mapped the fault-lines between Manwë's winds and Ulmo's deeps.",
                        "next": "enc_003",
                        "des": ("pRead_Melkor", 0.40, "Order_Chaos", 0.30, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("pTrust_Sauron", 0.06),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                    {
                        "text": "Trying to reconcile two irreconcilable wills forces you to listen to the fragile silence between them. You glimpse how small and vulnerable the coming Children of Ilúvatar will be — and feel an ambiguous pang that looks dangerously like pity.",
                        "next": "enc_002",
                        "des": ("Domination_Mercy", -0.45, "pResonance_Sauron", 0.35, 0.03),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pResonance_Sauron", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.05),
                        ],
                    },
                ],
            },
            {
                "text": "Listen in complete silence, studying the hidden architecture by which Eä's matter obeys spirit.",
                "reactions": [
                    {
                        "text": "While others sing in rapture or fury, you measure the seams of the Flame Imperishable as it sets into the Void. You learn the first great secret of the world: substance remembers the will that shapes it, and can be bound to carry that will long after the hand departs.",
                        "next": "enc_002",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", -0.30, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Aule_Hope_Mairon", 0.04),
                        ],
                    },
                    {
                        "text": "Your stillness unsettles the spirits around you, for silence in the Music is its own rebellion. Melkor marks you as a watcher who will not be satisfied with merely hammering rock at Aulë's bidding.",
                        "next": "enc_003",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pTrust_Sauron", 0.08),
                            ("pRead_Melkor", 0.10),
                            ("Morgoth_Echo", 0.05),
                        ],
                    },
                    {
                        "text": "Aulë mistakes your silence for reverence before the mystery of creation and lays a warm hand upon your shoulder as you step into Time. His trust weighs on you like unsmelted gold.",
                        "next": "enc_002",
                        "des": ("p2Aule_Hope_Mairon", 0.45, "FairForm_Terror", 0.30, 0.03),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_002",
        "title": "Aulë's Anvil and the Weight of Matter",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the young, smoking crust of Arda, Aulë raises continents and cools seas of molten iron. "
            "Every time the Valar finish a mountain chain, Melkor's frosts and upheavals cast it down, "
            "and Aulë sighs without bitterness, rolling his sleeves to build anew. You stand beside the "
            "great forge watching a thousand years of painstaking strata shattered in a single night. "
            "Yavanna weeps for bruised saplings; Manwë counsels patience until the fullness of time. "
            "To your eyes, their patience looks indistinguishable from negligence. Why repair a roof ten "
            "times when one iron dome would hold forever? Aulë hands you the calipers for the northern "
            "foundations and asks why your brow is darkened."
        ),
        "options": [
            {
                "text": "Propose binding the crust with permanent ward-veins of forged alloy so neither storm nor frost can shift it.",
                "reactions": [
                    {
                        "text": "Aulë studies your diagrams with genuine admiration for their craft, yet shakes his head: a world locked wholly in iron leaves no room for roots to crack stone or rivers to carve new valleys. You nod respectfully while filing the alloy-equations away in your memory.",
                        "next": "enc_004",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pRemorse_Sauron", 0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "Your insistence that growth is merely slow decay draws a rare frown from the Smith. He reminds you that he himself holds all craft in trust, never in ownership. The rebuke stings far deeper than you show.",
                        "next": "enc_004",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRemorse_Sauron", -0.08),
                            ("p2Aule_Hope_Mairon", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Listening to Aulë explain why living stone must yield to rain, you temper your design into a resilient lattice rather than a cage. For a season, your furnaces glow with clean, unshadowed pride.",
                        "next": "enc_005",
                        "des": ("pRemorse_Sauron", 0.45, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hide your frustration under dutiful praise and volunteer to survey the northern wastes alone.",
                "reactions": [
                    {
                        "text": "Aulë gladly entrusts the far north to his finest pupil. Beyond the sight of Almaren, where volcanic ash meets starless ice, you find Melkor's cold beacons already waiting for an architect who knows every seam in Valarin stone.",
                        "next": "enc_004",
                        "des": ("Guile_Candor", 0.45, "p2Aule_Hope_Mairon", 0.30, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("pTrust_Sauron", 0.10),
                            ("pRead_Melkor", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Your eagerness to work alone awakens a flicker of concern in Yavanna, though Aulë waves it off. Alone under the bleak northern aurora, you test darker alloys that drink light instead of reflecting it.",
                        "next": "enc_005",
                        "des": ("Craft_Sorcery", -0.35, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Craft_Sorcery", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "In the northern solitude you chart the stress-lines of Arda's mantle with surgical clarity — knowledge that could reinforce the Two Lamps forever, or bring them crashing down with a single well-placed tremor.",
                        "next": "enc_004",
                        "des": ("Order_Chaos", 0.40, "pRead_Melkor", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Guile_Candor", 0.08),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Speak bluntly: ask Aulë why the Valar refuse to crush Melkor decisively before the Children awake.",
                "reactions": [
                    {
                        "text": "Aulë sets down his hammer. 'Because a hammer that smashes its own brother leaves nothing whole for the Children to inherit,' he answers. His words ring noble — and hopelessly naive. You realize the Valar will always hesitate to wield power cleanly.",
                        "next": "enc_004",
                        "des": ("Guile_Candor", -0.40, "Domination_Mercy", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Guile_Candor", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRemorse_Sauron", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your candor moves Aulë; he concedes the grief of endless rebuilding and invites you to stand at his right hand when the great Lamps are forged. Even your impatience is softened for a time by his honesty.",
                        "next": "enc_005",
                        "des": ("pRemorse_Sauron", 0.45, "Order_Chaos", 0.30, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", -0.08),
                            ("pRemorse_Sauron", 0.10),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Rumors of your sharp question reach Tulkas, who laughs that a smith should stick to tongs, and Melkor's spies, who note that Aulë's greatest disciple despises Valarin hesitation.",
                        "next": "enc_004",
                        "des": ("Morgoth_Echo", 0.35, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pTrust_Sauron", 0.10),
                            ("pRead_Melkor", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_003",
        "title": "Melkor's Stark Counterpoint",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far beyond the green basin where Yavanna scatters her seeds, Melkor stands upon a ridge of "
            "glassy basalt, his mantle shifting between thundercloud and cold white fire. He does not "
            "summon you as a servant; he greets you as the sole spirit among the Lesser Powers who "
            "possesses eyes unblinded by sentiment. 'Look at them,' he says, gesturing south toward "
            "Almaren's half-finished terraces. 'Fourteen Lords wrangling over flowerbeds while time "
            "bleeds away. You hate waste as I hate limits. Serve me, Mairon, and I will give you "
            "uncontested dominion over all craft — no committee of Valar to undo your proportions.' "
            "Yet beneath his vast splendor you already smell the acrid smoke of sheer ruin, as though "
            "he would rather shatter a crown than share it."
        ),
        "options": [
            {
                "text": "Demand clear terms: pledge your craft to order Arda, not to reduce it to ash.",
                "reactions": [
                    {
                        "text": "Melkor's laughter rolls like cracking glaciers, yet he agrees — promising you sole stewardship over mines, furnaces, and fortresses. You know he lies about limits, and he knows you calculate his moods; thus begins the coldest partnership in Arda.",
                        "next": "enc_006",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pTrust_Sauron", 0.10),
                            ("pRead_Melkor", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Your insistence on preserving structure grates against Melkor's raw malice. His shadow expands until the basalt melts beneath your feet, forcing you to mask your disapproval behind a swift bow.",
                        "next": "enc_006",
                        "des": ("Morgoth_Echo", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Before sealing any vow, you insist on returning openly to Aulë's forge as a double envoy — keeping one foot in Almaren's light while testing Melkor's vision.",
                        "next": "enc_004",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pTrust_Sauron", 0.08),
                            ("p2Aule_Hope_Mairon", 0.06),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Kneel without reservation and offer to remain in Aulë's house as Melkor's unseen eyes.",
                "reactions": [
                    {
                        "text": "Melkor places an iron-cold hand upon your crown, naming you his foremost lieutenant in secret. You return south wearing the bright raiment of Aulë's smiths, carrying a cipher of betrayal hidden inside every measurement you take.",
                        "next": "enc_004",
                        "des": ("Guile_Candor", 0.50, "pTrust_Sauron", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pRemorse_Sauron", -0.10),
                            ("Autonomy_Fealty", -0.08),
                        ],
                    },
                    {
                        "text": "Beside Melkor, a tall spirit of whipped flame — Gothmog — watches your quiet oath with undisguised contempt. You realize instantly that surviving Melkor's court will demand outthinking his Balrogs as much as the Valar.",
                        "next": "enc_006",
                        "des": ("pRivalry_Sauron", 0.40, "FairForm_Terror", -0.30, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRivalry_Sauron", 0.14),
                            ("pTrust_Sauron", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Melkor breathes a sliver of his dark fire into your spirit to seal the bond. Your power surges, yet your fair aura cools by a shade — the first faint scar of Gorthaur beneath Mairon's face.",
                        "next": "enc_006",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Sauron", 0.12),
                        ],
                    },
                ],
            },
            {
                "text": "Refuse him coldly and test whether his promises survive a single piercing question about his hatred of the Children.",
                "vis": make_gate_and("pRead_Melkor", "Greater Than or Equal To", 0.20, "Order_Chaos", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Melkor's fair mask slips for half a heartbeat, revealing an abyss that hates even its own creations. Shaken yet intrigued, you retreat south to the Pillars of the Lamps knowing far more than he wished you to see.",
                        "next": "enc_004",
                        "des": ("Order_Chaos", 0.45, "pRead_Melkor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Melkor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", -0.08),
                            ("pTrust_Sauron", -0.08),
                            ("pRemorse_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "He replies with chilling honesty: free wills are an insult to sovereignty, and only a broken world obeys without demur. Against your better judgment, a cold piece of your mind agrees with the diagnosis if not the cure.",
                        "next": "enc_006",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.30, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.06),
                            ("p2Melkor_Fealty_Sauron", 0.04),
                        ],
                    },
                    {
                        "text": "Your defiance intrigues Melkor more than flattery ever could. He lets you depart unharmed, whispering across the frost that when Aulë's gentle lamps crack, you will know which forge still burns.",
                        "next": "enc_004",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", 0.30, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("FairForm_Terror", 0.08),
                            ("pTrust_Sauron", 0.06),
                            ("p2Aule_Hope_Mairon", 0.06),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_004",
        "title": "Raising the Pillar of Illuin",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.80, "Order_Chaos", "Greater Than or Equal To", -0.80),
        "prose": (
            "At the far north of Middle-earth, Aulë's host raises Helcar's sky-piercing spire of living "
            "stone and crystal to hold Illuin, the northern Lamp of Varda. You command the inner scaffolding "
            "where ten thousand tons of adamant lock into glacial bedrock. Above you, Varda's silver flame "
            "pours warmth across a waking continent; below, through a hair-thin fissure in the deep granite, "
            "you feel the slow, deliberate hammering of Melkor's miners digging Utumno beneath the Iron "
            "Mountains. Nobody else notices the tremor. One line of your chisel could seal the flaw in "
            "perpetuity — or map its exact load-bearing fracture for an enemy waiting in the dark."
        ),
        "options": [
            {
                "text": "Reinforce the foundation flawlessly, refusing to let even a secret pact mar a masterpiece of engineering.",
                "reactions": [
                    {
                        "text": "Your pride as a craftsman overrides every whispered intrigue. You bind the pillar's base with interlocking granite keys that sing in perfect tension; Aulë praises your handiwork before Varda herself.",
                        "next": "enc_005",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pRemorse_Sauron", 0.10),
                            ("p2Aule_Hope_Mairon", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pTrust_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "You seal the stone cleanly, yet you keep a private crystal prism attuned to the pillar's resonance — not for Melkor, but so that you alone know the pulse of the northern vault.",
                        "next": "enc_007",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.35, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor's spies beneath the ice read your reinforcement as a warning that you are not easily bought. A raven-shadow circles the summit at twilight, demanding an accounting.",
                        "next": "enc_006",
                        "des": ("pTrust_Sauron", -0.35, "pRead_Melkor", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pTrust_Sauron", -0.08),
                            ("p2Melkor_Fealty_Sauron", -0.08),
                            ("pRead_Melkor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Leave a hairline stress-seam in the northern buttress and dispatch its exact coordinates to Utumno.",
                "reactions": [
                    {
                        "text": "You disguise the fault beneath gilded filigree so brilliant that Aulë's apprentices copy your pattern in wonder. By midnight a shadow-moth carries the fracture ratio north across the ice, sealing your value to Melkor beyond dispute.",
                        "next": "enc_006",
                        "des": ("Guile_Candor", 0.50, "pTrust_Sauron", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Even as you carve the hidden flaw, you angle the shear-plane northward so the falling pillar will spare the fertile inland basins — an architect's quiet hedge against your master's blind destructiveness.",
                        "next": "enc_007",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.30, 0.06, ("Morgoth_Echo", 0.0, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pTrust_Sauron", 0.08),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                    {
                        "text": "The fault sings falsely under your own palm, and a bitter nausea brushes your spirit — the revulsion of a true smith intentionally sabotaging stone. You crush the feeling beneath cold arithmetic.",
                        "next": "enc_006",
                        "des": ("Morgoth_Echo", 0.40, "Craft_Sorcery", -0.30, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Report the subterranean tremors to Aulë, turning suspicion onto Ossë's restless seas instead of the Iron Mountains.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "FairForm_Terror", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("p2Aule_Hope_Mairon", "Greater Than or Equal To", 0.15, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Your report is so measured and seemingly candid that Aulë thanks you for your vigilance and asks Ulmo to calm his vassal Ossë. While the Valar look to the waves, Utumno's vaults deepen undisturbed.",
                        "next": "enc_007",
                        "des": ("Guile_Candor", 0.50, "p2Aule_Hope_Mairon", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Aule_Hope_Mairon", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Ossë rages at the false suspicion, stirring storms along the coasts that force the Valar into weeks of fruitless mediation. Melkor applauds your gift for turning peers against one another without lifting a blade.",
                        "next": "enc_006",
                        "des": ("Domination_Mercy", 0.40, "pRead_Melkor", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pTrust_Sauron", 0.12),
                            ("Order_Chaos", -0.04),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Melian, walking near the lamp-light, catches the faint dissonance in your explanation. She says nothing aloud, yet her grave gaze lingers on you long after the council disperses.",
                        "next": "enc_005",
                        "des": ("pResonance_Sauron", 0.40, "FairForm_Terror", 0.30, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("pRemorse_Sauron", -0.04),
                            ("pRead_Melkor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Draw a fraction of Illuin's focused heat into an experimental crucible to test how light can be bound in metal.",
                "reactions": [
                    {
                        "text": "The gold bar drinks the lamp-ray and hums with an eerie, self-sustaining warmth long after dusk. You lock the glowing ring-wire in your sleeve — centuries before Fëanor's Silmarils or Eregion's forges, the seed of Ring-lore has taken root in your palm.",
                        "next": "enc_007",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Aule_Hope_Mairon", 0.04),
                        ],
                    },
                    {
                        "text": "The experiment scorches the stone black and leaves a lingering metallic hunger in your thoughts: power distilled into small, portable vessels can outlast whole mountains.",
                        "next": "enc_006",
                        "des": ("Morgoth_Echo", 0.35, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Aulë discovers the luminous ingot and, far from anger, counsels you to pour your genius into gifts that serve rather than bind. You smile smoothly while memorizing every harmonic of the metal.",
                        "next": "enc_005",
                        "des": ("p2Aule_Hope_Mairon", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_005",
        "title": "The Spring of Arda on Almaren",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.50, "pRemorse_Sauron", "Greater Than or Equal To", -0.45),
        "prose": (
            "On the green isle of Almaren in the Great Lake, the Spring of Arda blooms beneath the blended "
            "golden and silver light of both Lamps. Beasts walk unafraid through tall fern-groves; Tulkas "
            "weds Nessa in a great feast of laughter and unguarded song. You stand at the margin of the "
            "banquet beside Melian and Aulë's apprentices, cup untouched in your hand. Here is everything "
            "the Valar claim to love — lush, joyful, utterly undefended. No watchtowers ring the lake; "
            "no census tallies the spirits who come and go; even Tulkas sleeps heavy with wine upon the "
            "meadow. Across the water, a cold northern wind carries the faint metallic scent of Melkor's "
            "gathering engines."
        ),
        "options": [
            {
                "text": "Urge Manwë's heralds to establish watch-wards and fortified marches around the Great Lake.",
                "reactions": [
                    {
                        "text": "Your warning is received with gentle pity, as though a nervous steward were asking for iron bars in a garden. Tulkas slaps your shoulder and laughs that his fists are wall enough. Their complacency convinces you that beauty without discipline invites its own slaughter.",
                        "next": "enc_008",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", -0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("pRemorse_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Aulë alone takes your counsel seriously and begins sketching bronze boundary-stones with you by lantern-light. For one brief evening you almost believe order can be built without shadow.",
                        "next": "enc_007",
                        "des": ("pRemorse_Sauron", 0.45, "Craft_Sorcery", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pRemorse_Sauron", 0.12),
                            ("p2Aule_Hope_Mairon", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Melian listens quietly and replies that walls built from fear eventually imprison their builders. Her calm assurance irritates you, yet you recognize an intellect equal to your own.",
                        "next": "enc_008",
                        "des": ("pResonance_Sauron", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Note every sleeping guard and unwarded ford, sending the feast's timing north on a night-wind.",
                "reactions": [
                    {
                        "text": "While laughter echoes across the grass, your whispered cipher rides the draft off the lake straight to Utumno's iron spires. You feel no cruelty — only the crisp certainty of a surgeon removing a soft, unsustainable illusion.",
                        "next": "enc_007",
                        "des": ("Guile_Candor", 0.50, "pTrust_Sauron", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pRemorse_Sauron", -0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "As you release the cipher, Tulkas stirs in his sleep and rolls over with a thunderous sigh. Your pulse stays steady as forged steel; you pour yourself wine and toast the bride without a tremor.",
                        "next": "enc_008",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.12),
                            ("p2Aule_Hope_Mairon", 0.06),
                            ("pTrust_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "The scent of crushed green leaves beneath your boots suddenly reminds you of what will drown when the pillars break. You still send the message, yet you hold back the password to Yavanna's seed-vault.",
                        "next": "enc_007",
                        "des": ("Domination_Mercy", -0.40, "Order_Chaos", 0.35, 0.03),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pResonance_Sauron", 0.08),
                            ("pTrust_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Converse quietly with Melian under the blossoming silver trees, probing how she weaves enchantment into living things.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.20, "pResonance_Sauron", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.10, "Morgoth_Echo", "Less Than or Equal To", 0.35),
                "reactions": [
                    {
                        "text": "Melian speaks of woven boundaries that turn straying wills gently aside without crushing them. You study the elegance of her method — a maze of perception rather than iron chains — and recognize a craft you will one day invert into terror.",
                        "next": "enc_007",
                        "des": ("pResonance_Sauron", 0.45, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pResonance_Sauron", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "She asks softly why a Maia of Aulë carries the chill of northern iron in his speech. You answer with honeyed philosophy about symmetry, and though she smiles politely, you know she is not fooled.",
                        "next": "enc_008",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.30, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pRead_Melkor", 0.06),
                        ],
                    },
                    {
                        "text": "For an hour beside the lake, the sheer grace of her singing quiets the iron metronome inside your mind. You leave the grove unsettled — realizing that beauty can bind wills as surely as law.",
                        "next": "enc_008",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("pResonance_Sauron", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_006",
        "title": "The Whisper Beneath the Iron Mountains",
        "acceptability": make_gate_and("pTrust_Sauron", "Greater Than or Equal To", 0.10, "Morgoth_Echo", "Greater Than or Equal To", -0.40),
        "prose": (
            "Deep under the black roots of the Ered Engrin, Melkor's first fortress of Utumno yawns in "
            "freezing caverns lit by sulfurous rivers. Here you meet the spirits who already answered his "
            "call: Balrogs sheathed in living smoke, Gothmog foremost among them, swinging whips of "
            "white-hot bronze while lesser demons bicker over slag and marrow. Nothing here is measured, "
            "catalogued, or rationed; their hatred burns hot and fast like wet pine. Melkor beckons you "
            "to his obsidian dais, displaying a rough iron wedge intended to split the northern Lamp. "
            "'My captains have fury,' he murmurs, 'but no discipline. Give this war a spine, Mairon — "
            "or watch Gothmog turn the North into a slaughterhouse with no throne left standing.'"
        ),
        "options": [
            {
                "text": "Draft a strict hierarchy of supply, watch-rotations, and siege engineering — placing yourself above the Balrogs' chaos.",
                "reactions": [
                    {
                        "text": "Melkor delights in the sudden precision of his legions as haphazard raids become synchronized strikes. Gothmog snarls as your iron ledgers curtail his fiery brawls, yet even the Lord of Balrogs cannot argue when your siege-engines shatter test-granite twice as fast.",
                        "next": "enc_009",
                        "des": ("Order_Chaos", 0.50, "pTrust_Sauron", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("pTrust_Sauron", 0.12),
                            ("pRivalry_Sauron", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog challenges your authority openly before the obsidian steps, lashing a pillar into molten slag. You do not flinch; you extinguish his whip-flame with a counter-word of cold Aulëan stone, winning grudging dread throughout Utumno.",
                        "next": "enc_009",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pRivalry_Sauron", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "You organize Utumno's supply-tunnels so thoroughly that half the secret galleries report solely to your seal — an emergency sanctuary already taking shape far to the west.",
                        "next": "enc_007",
                        "des": ("Guile_Candor", 0.45, "pRead_Melkor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Temper Melkor's iron wedge with dark sorcery so the Lamps' own fire turns against their pillars.",
                "reactions": [
                    {
                        "text": "You twist a smith's quenching rite inside out, pouring shadow-chants into the cooling steel until the wedge drinks light like thirsting oil. Melkor watches with fierce hunger as your Aulëan craft darkens into something wholly new.",
                        "next": "enc_009",
                        "des": ("Craft_Sorcery", -0.40, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("pTrust_Sauron", 0.12),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "The dark enchantment works too well: the anvil cracks beneath the blade's cold bite, and you feel the lingering ache of power poured out into cursed matter.",
                        "next": "enc_009",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Even Gothmog bows his horned head at the humming black iron. Yet as you wash soot from your hands, you return south to Almaren one last time to verify the Valar's blind spots.",
                        "next": "enc_007",
                        "des": ("Guile_Candor", 0.40, "pRivalry_Sauron", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pRivalry_Sauron", -0.06),
                            ("pTrust_Sauron", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Advise Melkor to seize the Lamps intact rather than smashing them, turning Varda's fire into a weapon of orderly dominion.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.20, "Craft_Sorcery", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("pRead_Melkor", "Greater Than or Equal To", 0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Melkor's face darkens with ancient jealousy: he does not want Varda's light harnessed — he wants it extinguished so nothing shines that did not come from him. Your proposal fails, yet you learn the fatal flaw in your master's mind: he prefers ruin to victory.",
                        "next": "enc_009",
                        "des": ("pRead_Melkor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Melkor", 0.16),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pTrust_Sauron", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "To soothe Melkor's sudden wrath you pivot gracefully, offering to sabotage the Lamps' foundations while quietly salvaging a shard of their crystal for your own future furnaces.",
                        "next": "enc_007",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog mocks your 'Aulëan thrift' before the throne, and Melkor lets the jibe stand. You memorize the slight with glacial calm; fire burns out quickly, while patience outlives ages.",
                        "next": "enc_009",
                        "des": ("pRivalry_Sauron", 0.45, "Domination_Mercy", 0.30, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pRivalry_Sauron", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_007",
        "title": "The Double Ledger of Aulë's Forge",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.75, "Order_Chaos", "Greater Than or Equal To", -0.75),
        "prose": (
            "The hour of rupture draws near, and you still walk openly through Aulë's workshops on Almaren "
            "while your cipher-scrolls lie locked in iron chests beneath the northern ice. Two ledgers sit "
            "side by side in your mind: one written in bright copper for the Smith who taught you how to "
            "shape steel without breaking its grain, the other etched in soot for the Dark Lord who alone "
            "dares impose a single sovereign design upon Arda. Tonight Aulë leaves the master-keys to the "
            "lamp-regulators resting on his bench while he goes to comfort Yavanna over a strange blight "
            "creeping down from the north. No eyes watch the hall. Your double life cannot survive another dawn."
        ),
        "options": [
            {
                "text": "Copy the master-keys in cold wax and leave the originals untouched, preserving your mask until the first tremor.",
                "reactions": [
                    {
                        "text": "Your hands work with effortless poise; not a mote of dust shifts on Aulë's table. When he returns, you pour him spiced water and ask kindly after Yavanna's groves — mastering the serene mask that will one day fool Eregion and Armenelos alike.",
                        "next": "enc_008",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The wax impressions capture not only the lamp-locks but Aulë's private notes on binding spirit to substance. You realize the keys are worth far more to your own future craft than to Melkor's war.",
                        "next": "enc_009",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRemorse_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "As you press the warm wax, you hesitate over the seal of Aulë's own ring-mark — remembering the joy of your earliest forging. You finish the copy anyway, yet the guilt leaves a quiet fracture beneath your pride.",
                        "next": "enc_010",
                        "des": ("pRemorse_Sauron", 0.45, "Domination_Mercy", -0.35, 0.03),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.08),
                            ("p2Aule_Hope_Mairon", 0.06),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Shatter the lamp-regulators outright and flee northward under cover of the sudden eclipse.",
                "reactions": [
                    {
                        "text": "You strike the crystal dampers with a single decisive blow. Illuin's northern glow flickers violently across the clouds — the signal Utumno awaited. By the time Tulkas vaults from the banquet hall, you are a streak of iron smoke racing over the frozen straits.",
                        "next": "enc_009",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Guile_Candor", -0.08),
                            ("pTrust_Sauron", 0.14),
                            ("pRemorse_Sauron", -0.14),
                        ],
                    },
                    {
                        "text": "The shattered crystal cuts your palm, staining your white robe with bright ichor. You do not look back at Aulë's doorway; clean breaks, you tell yourself, waste fewer centuries than lingering doubts.",
                        "next": "enc_009",
                        "des": ("Guile_Candor", -0.40, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Aule_Hope_Mairon", -0.14),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "You cast down the regulators, yet leave Aulë's personal hammer unharmed upon the anvil — a silent salute from a pupil who has outgrown his teacher's gentle philosophy.",
                        "next": "enc_010",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pRemorse_Sauron", -0.04),
                            ("pTrust_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Burn your secret cipher-ledger in Aulë's brazier and wait to confess the northern danger to him.",
                "vis": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", 0.25, "Domination_Mercy", "Less Than or Equal To", 0.25),
                "perf": make_gate_and("Morgoth_Echo", "Less Than or Equal To", 0.25, "p2Aule_Hope_Mairon", "Greater Than or Equal To", 0.20),
                "reactions": [
                    {
                        "text": "The cipher turns to blue ash, yet before you can speak your warning, the northern horizon splits in crimson thunder. Melkor struck without waiting for your signal — and as the earth heaves, you fear Aulë will never believe how close you came to repentance.",
                        "next": "enc_008",
                        "des": ("pRemorse_Sauron", 0.45, "Order_Chaos", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.14),
                            ("Domination_Mercy", -0.10),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pTrust_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Aulë enters as the last ember dies, reads the terror on your face, and draws you toward the defensive wards rather than condemning you. Yet when the Lamps fall minutes later, pride and panic still sever you from the retreating Valar.",
                        "next": "enc_010",
                        "des": ("p2Aule_Hope_Mairon", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Aule_Hope_Mairon", 0.14),
                            ("pRemorse_Sauron", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even as the parchment burns, your mind rebels at the prospect of kneeling in shame before Manwë's throne. Better to build a harsh order in the broken east than endure eternal pity in the West.",
                        "next": "enc_008",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.30, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.08),
                            ("pRemorse_Sauron", 0.04),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Alter the regulator drawings subtly so the southern Lamp Ormal will collapse slightly later, giving you time to loot Aulë's archive.",
                "reactions": [
                    {
                        "text": "Your staggered timing buys you a priceless half-hour while the Valar race to shore up Ormal's spire. In the empty vaults you gather treatises on deep-earth veins and star-metal that no other servant of Melkor will ever possess.",
                        "next": "enc_009",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "The delay saves several of Yavanna's eastern groves from the initial lava-flood, though you tell yourself it was pure tactical timing. Still, Aulë's stolen manuals feel heavy with both genius and theft.",
                        "next": "enc_008",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.30, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.04),
                            ("Guile_Candor", 0.10),
                            ("p2Aule_Hope_Mairon", -0.04),
                        ],
                    },
                    {
                        "text": "Melkor notices the split timing from afar and suspects you held something back for yourself — a suspicion you will have to soothe with iron deeds in the North.",
                        "next": "enc_009",
                        "des": ("Autonomy_Fealty", 0.45, "p2Melkor_Fealty_Sauron", -0.30, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("p2Melkor_Fealty_Sauron", -0.08),
                            ("Craft_Sorcery", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_008",
        "title": "Tulkas's Watch and the Unfinished Seal",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.55, "Guile_Candor", "Greater Than or Equal To", -0.60),
        "prose": (
            "The northern sky turns the color of bruised copper. The first roar rolls down from Helcar "
            "as Illuin's mighty pillar cracks under Melkor's assault, spilling liquid starfire across "
            "melting glaciers. On Almaren's causeway, chaos erupts: lesser spirits flee the rising "
            "steam-waves, while Tulkas charges past you with golden hair blazing, roaring Melkor's name. "
            "Oromë's horn echoes through collapsing groves. You stand between the evacuation piers — "
            "where Aulë is beckoning his house toward the western sea — and the broken northern bridge "
            "shrouded in billowing ash. One choice separates eternal subordination in Aman from an "
            "uncharted empire in Middle-earth."
        ),
        "options": [
            {
                "text": "Slip backward into the billowing ash-cloud and ride the north wind toward Melkor's lines.",
                "reactions": [
                    {
                        "text": "You dissolve your bright raiment into racing smoke before Aulë can speak your name a second time. Behind you Almaren sinks beneath boiling water; ahead, the black peaks of the Iron Mountains rise like the ribs of a new, unyielding age.",
                        "next": "enc_011",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Even in flight you keep your gaze sharp, mapping the drowning coasts and newly risen mountain chains. The Valar are abandoning Middle-earth to save their own peace — and leaving an entire continent without a steward.",
                        "next": "enc_010",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("p2Aule_Hope_Mairon", -0.08),
                        ],
                    },
                    {
                        "text": "As you pass a stranded cluster of Yavanna's forest-spirits trapped by molten stone, you cool a narrow causeway with one flick of your hand before vanishing north — a strange mercy that even you cannot fully explain.",
                        "next": "enc_010",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("pResonance_Sauron", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stay long enough to brace the evacuating smithy pier, masking your defection behind heroic sacrifice.",
                "reactions": [
                    {
                        "text": "Aulë watches you hold the cracking basalt arch until the last apprentice clears the pier, then sees the wave swallow the bridge behind you. He will mourn Mairon as lost to the flood for an age — granting you total strategic invisibility.",
                        "next": "enc_010",
                        "des": ("Guile_Candor", 0.50, "p2Aule_Hope_Mairon", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Aule_Hope_Mairon", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pRemorse_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Holding the stone against the boiling surge tests the outer limit of your Maia strength, yet proves something exhilarating: you can bend tectonic violence to deliberate balance when others merely flee.",
                        "next": "enc_010",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.06),
                            ("Ring_Anchor", 0.08),
                            ("pRemorse_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "When you finally emerge on the eastern shore soaked in steam, Melkor's scouts accuse you of lingering for Aulë's sake. You silence them with a flash of cold white fire and stride toward Angband.",
                        "next": "enc_011",
                        "des": ("FairForm_Terror", -0.35, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("pTrust_Sauron", -0.04),
                            ("Domination_Mercy", 0.08),
                            ("pRivalry_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Confront Tulkas's rear-guard openly, testing your sorcery against Valarin might before vanishing into the storm.",
                "reactions": [
                    {
                        "text": "You loose a curtain of blinding ash-lightning that slows Oromë's riders for three precious minutes while Melkor secures Utumno's gates. You retreat scorched but exultant, your name now whispered with sudden dread among the Lesser Spirits.",
                        "next": "enc_011",
                        "des": ("FairForm_Terror", -0.45, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.12),
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("Guile_Candor", -0.10),
                            ("p2Aule_Hope_Mairon", -0.14),
                        ],
                    },
                    {
                        "text": "Tulkas's roaring charge nearly shatters your physical form before you shear away into mist. The narrow escape teaches a lesson you will never forget: never meet overwhelming force head-on when guile can unmake it from within.",
                        "next": "enc_010",
                        "des": ("Guile_Candor", 0.40, "pRead_Melkor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Your delaying ward holds with clean geometric symmetry, deflecting a falling boulder away from both pursuer and pursued before you cross the strait. Even Tulkas blinks at the precision of the craft.",
                        "next": "enc_011",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Guile_Candor", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_009",
        "title": "The Sundering of the Two Lamps",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.50, "pTrust_Sauron", "Greater Than or Equal To", 0.05),
        "prose": (
            "Illuin and Ormal fall together. The earth splits from pole to pole; the crystal bowls burst "
            "into oceans of white fire that boil whole seas into scalding fog, while the mountains buckle "
            "and Middle-earth's symmetrical harmony shatters forever. You stand on a high basalt crag "
            "beside Melkor watching the Valar retreat westward across the sundering sea to raise the "
            "Pelóri around Aman. Melkor throws back his head and roars in triumph over the blackened "
            "ruin, exulting simply because nothing beautiful survived. You watch the same ash-choked "
            "horizon and feel a sharper, colder emotion: disgust at the sheer waste of melted ore, "
            "drowned plains, and broken geometry — paired with the intoxicating realization that the "
            "entire ruined continent now lies open for rebuilding."
        ),
        "options": [
            {
                "text": "Urge Melkor to fortify the western approaches immediately while the Valar are busy walling Aman.",
                "reactions": [
                    {
                        "text": "Melkor nods, still flushed with victory, and grants you command to raise a western bastion guarding Utumno's flank. Already your mind draws the vaulted pits and iron gates of Angband.",
                        "next": "enc_011",
                        "des": ("Order_Chaos", 0.50, "pTrust_Sauron", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog scoffs that walls are for cowards while Middle-earth lies conquered, yet Melkor overrules him in your favor. The Balrog's eyes burn with quiet venom as you claim the western survey.",
                        "next": "enc_011",
                        "des": ("pRivalry_Sauron", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pRivalry_Sauron", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor agrees carelessly, already turning back toward his dark pits to brood over the coming Children. Watching him ignore logistics, you quietly expand your western charter into a semi-sovereign fief.",
                        "next": "enc_010",
                        "des": ("Autonomy_Fealty", 0.45, "pRead_Melkor", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pRead_Melkor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Descend into the cooling craters of Illuin to salvage living shards of lamp-crystal and meteoric iron.",
                "reactions": [
                    {
                        "text": "While Melkor's legions howl over burned plains, you wade knee-deep through boiling slag to rescue three white-hot cores of Varda's crystal alloy. You hide two in your own vaults and deliver one to Utumno.",
                        "next": "enc_010",
                        "des": ("Craft_Sorcery", 0.50, "Ring_Anchor", 0.35, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "The salvaged crystal burns your palms until you temper it with shadow-chants, teaching you how light and malice can be alloyed without canceling one another.",
                        "next": "enc_011",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.25, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.04),
                            ("FairForm_Terror", -0.08),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Standing inside the shattered crater of Aulë's greatest work, you feel a cold, unexpected ache for the ruined symmetry of the Spring of Arda. You swear silently that whatever you build next will endure.",
                        "next": "enc_010",
                        "des": ("pRemorse_Sauron", 0.40, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRemorse_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Join Melkor's triumph and unleash winter-fumes across the surviving forests to cement his terror.",
                "reactions": [
                    {
                        "text": "Black frost rolls southward at your word, choking the last warm vales until silence grips the continent. Melkor hails you as Gorthaur — the Abhorred — and the name fits like cold iron plate.",
                        "next": "enc_011",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.14),
                        ],
                    },
                    {
                        "text": "Even as frost kills the green shoots, you carve drainage channels and survey-beacons beneath the sleet — refusing to let your terror descend into Melkor's aimless wasteland.",
                        "next": "enc_011",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pTrust_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The Balrogs roar approval as the woods turn to charcoal, yet afterward you gaze at the barren waste and feel a hollow chill: ashes pay no tribute and keep no laws.",
                        "next": "enc_010",
                        "des": ("pRead_Melkor", 0.45, "Order_Chaos", 0.30, 0.03),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Melkor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pRivalry_Sauron", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_010",
        "title": "Flight Across the Ruined Sea",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.80, "Order_Chaos", "Greater Than or Equal To", -0.80),
        "prose": (
            "The Great Sea Belegaer widens in thunder and steam, forever separating the newly walled "
            "Undying Lands of Aman from the starlit twilight of Middle-earth. You pause upon a jagged "
            "promontory above the western waves, half a world away from both Valinor's golden shores "
            "and Utumno's smoking deeps. In the west, Varda and Yavanna are already coaxing the Two "
            "Trees from the green mound of Ezellohar — radiant, secluded, turning their backs on the "
            "east. Behind you, Middle-earth lies in dark quietude, waiting for the Elves to wake. "
            "At this lonely watershed between Ages, you still hold the freedom to decide what kind of "
            "power you intend to become."
        ),
        "options": [
            {
                "text": "Turn wholly northward to raise Angband as the disciplined iron shield of Middle-earth's new master.",
                "reactions": [
                    {
                        "text": "You turn your back on the West without looking again toward Aman's faint glow. If the Valar abandon this continent to twilight, then you will become its lawgiver — first under Melkor's banner, and one day under your own.",
                        "next": "enc_011",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "You stride across the new-made fens with iron resolve, already designing the three-tiered shafts of Angband so deep that even Tulkas's wrath could never scour them clean.",
                        "next": "enc_011",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRead_Melkor", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "A dark gale lifts your mantle as you cross the frost-line, stripping away the last scent of Almaren's blossoms. From this night onward, fear will serve where persuasion falls short.",
                        "next": "enc_012",
                        "des": ("FairForm_Terror", -0.45, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Preserve your fair form and walk the dim forests first, studying the sleeping earth before taking up Melkor's banner.",
                "reactions": [
                    {
                        "text": "Wearing the serene grace of an unfallen Maia, you walk the starlit valleys where Yavanna's sleepers wait. You realize that persuasion, beauty, and timely gifts will win minds that iron chains can only break.",
                        "next": "enc_011",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your quiet journey uncovers rich seams of mithril-ore and volcanic fire far to the southeast — a ringed plateau of ash you mark in memory as Mordor, should Utumno ever fall.",
                        "next": "enc_012",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Melkor's messenger-ravens finally locate you among the dark pines, bearing a sharp summons to report to the northwest. You bow smoothly, hiding your private maps behind courteous fealty.",
                        "next": "enc_011",
                        "des": ("Guile_Candor", 0.45, "p2Melkor_Fealty_Sauron", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pTrust_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Pause by a tide-carved basalt anvil and strike the half-remembered harmonic of Aulë's unmarred craft.",
                "secret": True,
                "vis": make_metric_gate("Order_Chaos", 0.45, "Craft_Sorcery", 0.55, 0.70, "Morgoth_Echo", "Less Than or Equal To", 0.25),
                "perf": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", 0.20, "FairForm_Terror", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "The basalt rings with a clear, silver overtone that echoes neither Melkor's unison nor the Valar's retreat. Sea-mist parts to reveal an impossible memory of the Timeless Halls — the Unsung Fourth Theme awaiting an architect who remembers mercy.",
                        "next": "page_secret_01",
                        "des": ("Order_Chaos", 0.45, "pRemorse_Sauron", 0.45, 0.12, ("Domination_Mercy", -0.10, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pRemorse_Sauron", 0.14),
                            ("p2Aule_Hope_Mairon", 0.14),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "The chord vibrates deeply in your chest before the cold north wind snuffs the sound. Though you must still walk into Angband's shadow, a rare tonal harmony remains hidden in your spirit.",
                        "next": "page_secret_01",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pResonance_Sauron", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "The stone cracks cleanly down the middle, echoing the unhealed rift in your own allegiance. You turn northward toward Angband carrying a memory too subtle for Morgoth ever to comprehend.",
                        "next": "enc_011",
                        "des": ("Autonomy_Fealty", 0.40, "Morgoth_Echo", 0.35, 0.02),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("pRead_Melkor", 0.08),
                            ("pRemorse_Sauron", 0.04),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_011",
        "title": "The Naming of Angband",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.90, "Autonomy_Fealty", "Greater Than or Equal To", -0.90),
        "prose": (
            "Where the western shoulder of the Iron Mountains faces the Sundering Seas, you carve "
            "Angband — the Hells of Iron — out of black granite and volcanic vent. Unlike Utumno's "
            "sprawling chaos, every corridor here obeys your compass: hidden ventilation shafts, "
            "interlocking sluice-gates, subterranean granaries, and vaults sunk three leagues deeper "
            "than Melkor's own surveyors bother to map. Melkor names you Captain of Angband, warden "
            "against any sudden return of the Valar from the West. Gothmog prowls your newly paved "
            "hallways with simmering resentment, while lesser spirits flock to a commander whose "
            "orders actually make sense. Standing above the great iron archway, you choose the emblem "
            "and doctrine of your fortress."
        ),
        "options": [
            {
                "text": "Build secret lower vaults off Melkor's official charts — an insurance policy against any assault on Utumno.",
                "reactions": [
                    {
                        "text": "You seal three abyssal levels behind seamless basalt doors attuned solely to your voice. Should the Valar ever return in wrath to shatter Melkor's northern throne, Angband's deepest heart will survive unseen.",
                        "next": "enc_012",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Melkor", 0.10),
                        ],
                    },
                    {
                        "text": "Your hidden chambers become a private foundry where you begin testing how wills can be linked across distance through shaped metal — work far too delicate for Melkor's clumsy fury.",
                        "next": "enc_012",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "A Balrog scout nearly discovers your unmarked stair before you redirect his patrol with effortless bureaucratic authority. You make a quiet note to keep Gothmog's lieutenants far from the lowest shafts.",
                        "next": "enc_012",
                        "des": ("pRivalry_Sauron", 0.40, "p2Melkor_Fealty_Sauron", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRivalry_Sauron", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Raise Angband as an austere monument of iron discipline, drilling every garrison into mechanical obedience.",
                "reactions": [
                    {
                        "text": "Within a decade Angband operates like a single vast clockwork of iron and shadow. Melkor praises your efficiency aloud, while even reluctant spirits discover a grim pride in serving a fortress that never falters.",
                        "next": "enc_012",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Your relentless codes crush every impulse of spontaneity in your halls. Beauty fades to grey geometry, yet not a single watch-fire goes untended across three centuries of starlight.",
                        "next": "enc_012",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", 0.12),
                            ("pRemorse_Sauron", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "To keep the garrison loyal without breaking their utility, you reward competence swiftly and punish waste predictably — earning a colder, steadier respect than Melkor's erratic terror ever inspired.",
                        "next": "enc_012",
                        "des": ("FairForm_Terror", 0.35, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("pRivalry_Sauron", 0.08),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave terror-wards and shadow-beasts into the outer ramparts so the very cliffs breathe dread.",
                "reactions": [
                    {
                        "text": "You bind restless phantoms into the black basalt until birds veer away ten leagues out and clouds darken above your gates. Thus the first tales of Sauron the Sorcerer begin to whisper across the starlit east.",
                        "next": "enc_012",
                        "des": ("Craft_Sorcery", -0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Gothmog grins through smoking teeth at your newly bred kennels of dread-hounds, conceding for once that Aulë's former apprentice has a stomach for darkness.",
                        "next": "enc_012",
                        "des": ("pRivalry_Sauron", -0.35, "Morgoth_Echo", 0.45, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pRivalry_Sauron", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The sorcerous wards drain a palpable measure of your native radiance into the stone, anchoring your spirit to Angband's iron bones more deeply than you first anticipated.",
                        "next": "enc_012",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_012",
        "title": "Oath Beneath Thangorodrim's Roots",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "The Age of the Lamps is ash, and high above the silent world Varda kindles new, brighter "
            "stars — Menelmacar, Wilwarin, and the Sickle of the Valar — heralding the imminent waking "
            "of the Firstborn Children of Ilúvatar. Inside the great basalt rotunda of Angband, Melkor "
            "stands before you at the height of his terrible majesty, demanding your solemn oath as "
            "Lieutenant of the West before the coming war for Middle-earth begins. You look up into the "
            "eyes of the mightiest of the Ainur and know two truths at once: without him, you cannot "
            "defy the Valar; yet with him, you must guard your own purpose from his abyssal nihilism."
        ),
        "options": [
            {
                "text": "Swear full fealty in crisp, unwavering cadence — binding your craft openly to Melkor's war.",
                "reactions": [
                    {
                        "text": "Melkor lifts you by the wrists and invests you with the iron seal of Angband. As the Age of the Trees dawns beyond the western sea, your spies are already riding eastward under the new stars toward a far lake called Cuiviénen.",
                        "next": "enc_013",
                        "des": ("pTrust_Sauron", 0.45, "Morgoth_Echo", 0.35, 0.08),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_act2_trees_angband"],
                        "deactivate_spools": ["spool_act1_ainulindale"],
                        "effects": [
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.14),
                            ("Autonomy_Fealty", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Your oath rings like forged iron through the hall, silencing Gothmog's murmurings. You step into the Starlit Age as second only to the Dark Lord, determined to bend his brute force to your cleaner designs.",
                        "next": "enc_013",
                        "des": ("Order_Chaos", 0.45, "p2Melkor_Fealty_Sauron", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pRivalry_Sauron", 0.08),
                            ("Craft_Sorcery", 0.06),
                        ],
                        "activate_spools": ["spool_act2_trees_angband"],
                        "deactivate_spools": ["spool_act1_ainulindale"],
                    },
                    {
                        "text": "Your lips utter every syllable of devotion while your deeper will remains unchained — a vow made to Order itself, using Melkor as its present vessel.",
                        "next": "enc_013",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pRead_Melkor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                        "activate_spools": ["spool_act2_trees_angband"],
                        "deactivate_spools": ["spool_act1_ainulindale"],
                    },
                ],
            },
            {
                "text": "Frame your oath as a covenant of peers — swearing to order Middle-earth's realms under his high throne.",
                "reactions": [
                    {
                        "text": "Melkor's eyes narrow for an instant at your stately phrasing, then widen with cold amusement. He grants you wide latitude over Angband and the eastern marches, confident he can crush your pride whenever he chooses.",
                        "next": "enc_013",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("pTrust_Sauron", 0.06),
                            ("FairForm_Terror", 0.08),
                        ],
                        "activate_spools": ["spool_act2_trees_angband"],
                        "deactivate_spools": ["spool_act1_ainulindale"],
                    },
                    {
                        "text": "Your cool precision reminds Melkor that he needs an architect, not another howling beast. As the new stars flare bright above the Iron Mountains, you take command of the eastern scouts.",
                        "next": "enc_013",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                        "activate_spools": ["spool_act2_trees_angband"],
                        "deactivate_spools": ["spool_act1_ainulindale"],
                    },
                    {
                        "text": "Melkor accepts your words yet sets Balrog observers along your outer galleries. You leave the rotunda knowing the coming Age of Stars will test your guile on two fronts at once.",
                        "next": "enc_013",
                        "des": ("pRivalry_Sauron", 0.40, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRivalry_Sauron", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Melkor_Fealty_Sauron", -0.06),
                        ],
                        "activate_spools": ["spool_act2_trees_angband"],
                        "deactivate_spools": ["spool_act1_ainulindale"],
                    },
                ],
            },
            {
                "text": "Accept the seal in silence, reserving your deepest loyalty for the hidden design only you can see.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "Autonomy_Fealty", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("pRead_Melkor", "Greater Than or Equal To", 0.25, "Order_Chaos", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "Melkor reads your quiet gravity as profound awe before his majesty; only you hear the silent vow beneath it — never to become a mindless wrecking-iron like your master.",
                        "next": "enc_013",
                        "des": ("Guile_Candor", 0.50, "pRead_Melkor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("pRead_Melkor", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                        "activate_spools": ["spool_act2_trees_angband"],
                        "deactivate_spools": ["spool_act1_ainulindale"],
                    },
                    {
                        "text": "In the quiet after the ceremony you look up at Varda's newly kindled stars through Angband's vent and feel a chill of wonder — the Children of Ilúvatar are waking, and their fate will pass through your hands.",
                        "next": "enc_013",
                        "des": ("pRemorse_Sauron", 0.40, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("pResonance_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                        "activate_spools": ["spool_act2_trees_angband"],
                        "deactivate_spools": ["spool_act1_ainulindale"],
                    },
                    {
                        "text": "Silence breeds intrigue: the lower captains whisper that Mairon plans ten ages ahead of everyone else in Utumno. Carrying the iron seal, you turn eastward toward the waking waters of Cuiviénen.",
                        "next": "enc_013",
                        "des": ("Ring_Anchor", 0.40, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pTrust_Sauron", 0.06),
                        ],
                        "activate_spools": ["spool_act2_trees_angband"],
                        "deactivate_spools": ["spool_act1_ainulindale"],
                    },
                ],
            },
        ],
    },
]


def get_act1_encounters(start_index: int = 0) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_act1_ainulindale",
        specs=ACT1_SPECS,
        start_creation_index=start_index,
        act_num=1,
    )
