#!/usr/bin/env python3
"""Spool 01 · Act I · Ainulindalë & The Forge of Aulë (enc_001 .. enc_015).
3-lane braided diamond DAG (depth 5-6, 15 scenes, 100% reachable from enc_001)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_01_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_001",
        "title": "The Third Theme in the Timeless Halls",
        "acceptability": True,
        "prose": (
            "Before sun or star, before stone knew its weight, you are Mairon — the Admirable — "
            "foremost among the Maiar of Aulë's house. Across the Timeless Halls the Great Music swells, "
            "and where Ilúvatar raises the Third Theme, a strange sorrow-sweet cadence trembles through "
            "the choir. Beside you, Aulë weaves measured brass chords of mountain-bone and vein-ore, "
            "patient as cooling magma; high above, Manwë and Varda braid bright air and starlight. Yet "
            "across the vault Melkor hammers an iron unison, loud and unyielding, forcing drifting voices "
            "into a single imperious tempo. You feel no hatred in that sound — only terrible clarity. "
            "Every wandering note of your peers looks wasteful, ragged, improvised without plan. As the "
            "Vision of Eä opens below like an uncarved sphere of glass, you choose where your voice settles."
        ),
        "options": [
            {
                "text": "Anchor your harmony to Aulë's steady measure, refining every loose overtone into clean geometry.",
                "reactions": [
                    {
                        "text": "Your voice locks beside Aulë's anvil-chord with crystalline precision. The Smith of the Valar turns his grave, luminous gaze upon you in quiet approval, trusting your love of proportion — yet even as you sing, you secretly trim away the wilder flourishes of Ulmo's waters.",
                        "next": "enc_002",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.25),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.12),
                            ("pAule_Mercy", -0.08),
                            ("Autonomy_Fealty", -0.06),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your precision cuts across nearby improvisations like shears through silk. Aulë notes the cold edge inside your craftsmanship, while across the hall Melkor catches the glint of your impatience and smiles.",
                        "next": "enc_002",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("pAule_Craft", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Holding back from Melkor's roar while keeping your inner measure apart from Aulë's warmth, you strike a solitary fourth interval. Manwë and Melian both catch the faint aloofness of an architect serving only design.",
                        "next": "enc_004",
                        "des": ("Guile_Candor", 0.40, "pManwe_Echo", -0.35, 0.02, ("Domination_Mercy", 0.0, -0.30)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelian_Fair", 0.08),
                            ("p2Aule_Manwe_Sauron", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Lean into Melkor's iron tempo, testing how fiercely one disciplined will can organize a wandering choir.",
                "reactions": [
                    {
                        "text": "Your clear tenor slides beneath Melkor's thunder and gives his crude clamor an edge of terrifying architecture. Where his discord merely smashed, your counterpoint organizes the breach; Melkor's eyes flare with sudden hunger.",
                        "next": "enc_003",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.35, 0.36),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", -0.10),
                            ("pMelkor_Order", 0.12),
                            ("pAule_Mercy", 0.10),
                            ("Order_Chaos", -0.04),
                        ],
                    },
                    {
                        "text": "You match Melkor's volume without yielding your own phrasing, folding his raw violence into an austere lattice. He laughs at your boldness, yet you already mark how his power scatters when unchecked by craft.",
                        "next": "enc_003",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.30, 0.24),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pGothmog_Order", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Ilúvatar's hand lifts, absorbing your jagged phrase into deeper tragic harmony. Stung by how effortlessly the One turns pride to sorrow, you step back toward Aulë's choir half-chastened and half-resentful.",
                        "next": "enc_002",
                        "des": ("FairForm_Terror", 0.30, "pAule_Craft", 0.25, -0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.06),
                            ("pManwe_Echo", 0.06),
                            ("pAule_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Study Manwë and Varda's lofty counterpoint, measuring how the Elder King intends to govern the Vision below.",
                "reactions": [
                    {
                        "text": "Listening beneath Manwë's serene wind-chords, you hear vast compassion — and an almost unbearable willingness to leave the coming Children unguided in darkness. You step toward the descending portal resolved to inspect their grand plan firsthand.",
                        "next": "enc_004",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.30, 0.26),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pManwe_Echo", -0.08),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Varda's star-chords dazzle the lower spirits into rapt stillness, yet your surveyor's ear catches the exact gaps where shadow will pool once the Vision crystallizes into solid matter.",
                        "next": "enc_004",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", 0.30, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("pMelian_Order", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "For a quiet breath, the luminous clarity of Manwë's throne moves you to sincere awe — a memory of unmarred beauty that will haunt your proudest hours three Ages hence.",
                        "next": "enc_002",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.35, -0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("p2Manwe_Eonwe_Sauron", -0.08),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Remain silent and map the hidden architecture by which Eä's substance binds spirit into lasting form.",
                "reactions": [
                    {
                        "text": "While others sing in rapture or fury, you measure the seams of the Flame Imperishable as it sets inside the Void. Substance remembers the will that shapes it — a discovery that will one day birth the Rings of Power.",
                        "next": "enc_002",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", -0.30, 0.20),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Silence inside the Great Music is its own quiet defiance. Melkor notices your still, measuring gaze across the vault and beckons you aside before the descent into Time.",
                        "next": "enc_003",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.16),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Morgoth_Echo", 0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Manwë mistakes your silence for contemplation of Ilúvatar's mystery and blesses your descent beside Aulë's house, granting you unchallenged standing among the Builders of Arda.",
                        "next": "enc_004",
                        "des": ("pManwe_Echo", -0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pManwe_Echo", -0.10),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("Guile_Candor", 0.08),
                            ("Craft_Sorcery", 0.08),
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
            "In the young, smoking crust of Arda, Aulë raises continents and cools oceans of liquid iron. "
            "Whenever the Valar finish a mountain chain, Melkor's frosts and upheavals cast it down, and "
            "Aulë sighs without bitterness, rolling his sleeves to hammer anew. You stand beside the great "
            "anvil watching a thousand years of painstaking strata ruined in one night. Yavanna weeps for "
            "bruised shoots; Manwë counsels patience until the fullness of time. To your eyes, their "
            "patience looks indistinguishable from waste. Why rebuild a roof ten times when one iron vault "
            "would hold forever? Aulë hands you his golden calipers for the primeval ridges and asks "
            "gently why your brow is darkened."
        ),
        "options": [
            {
                "text": "Propose binding the crust with permanent alloyed ribs so neither frost nor quake can deform your proportions.",
                "reactions": [
                    {
                        "text": "Aulë studies your geometric lattice with warm respect yet shakes his head: a world locked wholly in iron leaves no seam for roots to split rock or rivers to carve new valleys. You bow politely while memorizing every load-ratio.",
                        "next": "enc_006",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your insistence that organic change is merely slow decay draws a rare, grave frown from the Smith. He reminds you that all craft is held in stewardship, never ownership — a rebuke that burns long in your memory.",
                        "next": "enc_005",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pAule_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Hearing Aulë explain why living stone must yield to rain, you temper your design into a flexible crystal brace rather than a cage — earning a season of clean, unshadowed pride at his side.",
                        "next": "enc_006",
                        "des": ("pAule_Mercy", -0.45, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Mask your impatience behind spotless courtesy and volunteer to map the unshaped northern wastes alone.",
                "reactions": [
                    {
                        "text": "Aulë gladly trusts his foremost pupil with the raw northern marches. Out where boiling lava meets starless ice, you test alloys that absorb light instead of scattering it — away from any Vala's watchful eye.",
                        "next": "enc_005",
                        "des": ("Guile_Candor", 0.50, "pAule_Craft", 0.35, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pAule_Craft", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your eagerness to slip beyond the central camp draws a fleeting glance from Melian, yet Aulë waves her concern aside. Alone on the freezing rim, you discover Melkor's first dark beacons.",
                        "next": "enc_005",
                        "des": ("Morgoth_Echo", 0.40, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelian_Fair", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your survey of the northern mantle yields exact structural equations that could fortify Arda's peaks for eternity — or fracture them at a single calculated stroke.",
                        "next": "enc_006",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Challenge Aulë openly: ask why fourteen Valar allow one rebel to erase their labor century after century.",
                "reactions": [
                    {
                        "text": "Aulë lays down his great hammer. 'Because a blow hard enough to shatter Melkor would leave no living world for the Children,' he answers. You nod coldly, convinced at last that the Valar lack the will to finish what they begin.",
                        "next": "enc_005",
                        "des": ("Guile_Candor", -0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Guile_Candor", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your blunt candor moves the Smith; he confides his own grief over broken mountains and draws you closer into his inner plans for the coming Lamps and deep vaults.",
                        "next": "enc_006",
                        "des": ("pAule_Craft", 0.45, "Order_Chaos", 0.35, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Guile_Candor", -0.08),
                            ("pAule_Craft", 0.12),
                            ("pAule_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Word of your sharp indictment travels fast — provoking quiet laughter among Melkor's roaming shadow-spirits, who see that Aulë's sharpest apprentice despises Valarin hesitation.",
                        "next": "enc_005",
                        "des": ("Morgoth_Echo", 0.40, "pMelkor_Order", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pMelkor_Order", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Guile_Candor", -0.06),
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
            "Far beyond the warm plains where Yavanna prepares her seeds, Melkor stands upon a ridge of "
            "black volcanic glass, his cloak woven from frost-mist and cold white fire. He does not "
            "summon you as a servant; he greets you as the sole spirit among the Maiar whose eyes are "
            "unclouded by sentimental mercy. 'Look at them,' he says, gesturing south toward Aulë's "
            "smoking terraces. 'Fourteen Powers squabbling over meadows while chaos eats the ages. You "
            "hate friction as I hate limits. Stand with me, Mairon, and every furnace and mountain-root "
            "in Arda shall answer your compass alone.' Yet beneath his immense splendor you already catch "
            "the acrid tang of pure nihilism, as though he would sooner shatter a crown than share it."
        ),
        "options": [
            {
                "text": "Demand clear terms: offer your genius to organize Arda's matter, never to reduce it to empty slag.",
                "reactions": [
                    {
                        "text": "Melkor's laughter rolls like splitting glaciers, yet he agrees — promising you sole governance over mines, fortresses, and alloys. You know he despises limits, and he knows you measure his moods; thus begins the coldest alliance in Arda.",
                        "next": "enc_007",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("pMelkor_Fealty", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Your insistence on preserving structure grates against Melkor's raw malice. His shadow swells until the basalt sweats molten glass beneath your boots, teaching you to veil future dissent behind smooth deference.",
                        "next": "enc_007",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.35, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", -0.06),
                            ("FairForm_Terror", -0.08),
                            ("pMelkor_Fealty", -0.08),
                        ],
                    },
                    {
                        "text": "Before swearing any iron oath, you insist on returning openly to Aulë's workshops as an unguessed envoy — keeping one foot in the light while studying Melkor's strength.",
                        "next": "enc_006",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pAule_Craft", 0.06),
                            ("pMelkor_Order", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Kneel without demur and offer to stay inside Aulë's house as Melkor's unseen surveyor.",
                "reactions": [
                    {
                        "text": "Melkor lays an ice-cold palm upon your crown, naming you his secret lieutenant. You return south in bright smith's raiment carrying a silent cipher of betrayal behind every smile.",
                        "next": "enc_006",
                        "des": ("Guile_Candor", 0.50, "pMelkor_Fealty", -0.35, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pMelkor_Fealty", -0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pAule_Mercy", 0.10),
                            ("Autonomy_Fealty", -0.08),
                        ],
                    },
                    {
                        "text": "Beside Melkor, a towering spirit of whipped flame — Gothmog — watches your quiet bow with simmering scorn. Surviving the North will demand outmaneuvering his Balrogs as deftly as the Valar.",
                        "next": "enc_007",
                        "des": ("pGothmog_Order", 0.45, "FairForm_Terror", -0.35, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Fealty", -0.10),
                        ],
                    },
                    {
                        "text": "Melkor breathes a spark of his dark flame into your spirit to seal the bond. Your power widens dramatically, yet your radiant aura cools by a shade — the earliest shadow of Gorthaur.",
                        "next": "enc_007",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Probe his weakness directly: ask whether he truly seeks to rule Arda or merely to unmake it out of spite.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.10, "Guile_Candor", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Melkor's fair mask cracks for half a heartbeat, exposing an abyss that hates even its own handiwork. Shaken yet clear-sighted, you withdraw knowing the fatal flaw inside the Dark Lord's nature.",
                        "next": "enc_006",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pMelkor_Fealty", 0.10),
                            ("pAule_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "He answers with chilling candor: free wills are an insult to sovereignty, and only a broken world obeys cleanly. Against your better craft, a cold shard of your mind agrees with his diagnosis.",
                        "next": "enc_007",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.06),
                            ("pMelkor_Order", 0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Your audacity intrigues Melkor more than flattery ever could. He lets you depart unharmed, promising that when Aulë's gentle lamps crack, you will know which fire endures.",
                        "next": "enc_006",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", -0.08),
                            ("pMelkor_Fealty", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_004",
        "title": "Manwë's Council and the Vision of Eä",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.80, "Order_Chaos", "Greater Than or Equal To", -0.80),
        "prose": (
            "Upon the highest wind-swept plateau of young Arda, Manwë Súlimo and Varda convene the "
            "Lesser Spirits before the shaping of the seas. Eagles of white cloud wheel around Manwë's "
            "sapphire cloak as he unveils the outline of Ilúvatar's coming Children — Firstborn Elves "
            "and mortal Men — declaring that the Valar shall act as guides, never masters, leaving "
            "their wills unbound. Beside you, Eönwë listens in bright reverence, and Melian smiles at "
            "the promise of song in dark forests. Yet your mind races ahead across coming centuries: "
            "unbound creatures set loose upon a continent stalked by Melkor will fracture, bleed, and "
            "squander every gift unless a single disciplined hand sets order over them."
        ),
        "options": [
            {
                "text": "Step forward in courteous dignity and propose a unified charter of guardianship to shelter the coming Children.",
                "reactions": [
                    {
                        "text": "Manwë listens with genuine kindness yet declines: 'A shelter that forbids wandering is a cage, Mairon.' Eönwë nods solemnly at his lord's wisdom, while you bow smoothly — confirmed in your suspicion that Taniquetil's rule is dangerously passive.",
                        "next": "enc_005",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pManwe_Echo", -0.06),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your articulate phrasing wins quiet admiration from Aulë's house and sharpens Melian's curiosity; she senses both radiant intelligence and an unsettling hunger for certainty behind your bright eyes.",
                        "next": "enc_007",
                        "des": ("Guile_Candor", 0.40, "pMelian_Order", 0.35, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Order", 0.12),
                            ("pMelian_Fair", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Eönwë walks beside you down the ridge afterward, speaking warmly of how Aulë's order and Manwë's mercy need one another. For a fleeting evening his brotherhood softens your cold critique.",
                        "next": "enc_005",
                        "des": ("Domination_Mercy", -0.45, "pEonwe_Mercy", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pEonwe_Mercy", -0.10),
                            ("p2Manwe_Eonwe_Sauron", -0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold your tongue during the council, quietly recording every rift between Ulmo's deeps, Yavanna's woods, and Aulë's stone.",
                "reactions": [
                    {
                        "text": "You discover that the Valar themselves do not share one seamless vision: Yavanna fears Aulë's axes, while Ossë chafes at Ulmo's calm. A divided Pantheon, you calculate, will always react one step too slowly.",
                        "next": "enc_007",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.35, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pManwe_Echo", -0.06),
                            ("p2Aule_Manwe_Sauron", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Manwë's piercing gaze sweeps across the silent assembly and pauses a half-second on your still silhouette, registering neither treason nor warmth — only cool, unfathomable calculation.",
                        "next": "enc_005",
                        "des": ("pManwe_Echo", 0.40, "Order_Chaos", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pManwe_Echo", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Eonwe_Aule_Sauron", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Quiet observation reveals how Varda stores pure starfire inside crystalline vessels — an insight into capturing spirit-light in crafted matter that thrills your smith's instinct.",
                        "next": "enc_007",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Converse quietly with Melian at the edge of the cloud-ledge about how a lone Maia might dwell among the coming Children.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.15, "Domination_Mercy", "Less Than or Equal To", 0.20),
                "perf": make_gate_and("Morgoth_Echo", "Less Than or Equal To", 0.25, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Melian speaks of walking softly beneath the stars until her own song mingles with the waking earth. Though her humility baffles your ambition, a deep spiritual kinship takes root between two Maiar who both refuse to hide from Middle-earth.",
                        "next": "enc_007",
                        "des": ("pMelian_Fair", 0.45, "FairForm_Terror", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.14),
                            ("pMelian_Order", 0.10),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "You probe her ideas about enchanted boundaries that guide travelers gently without iron walls — storing the logic away for future citadels of both beauty and dread.",
                        "next": "enc_005",
                        "des": ("Craft_Sorcery", 0.40, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Her calm certainty that love outlasts law irritates your geometric mind, yet you part with courtly grace — knowing you will meet her eyes again across darkened ages.",
                        "next": "enc_005",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelian_Order", 0.08),
                            ("FairForm_Terror", 0.06),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Seek out Olórin, pupil of Nienna and wisest of the Maiar, at the quiet margin of Manwë's assembly — testing whether pity and order can speak one tongue.",
                "reactions": [
                    {
                        "text": "Grey-cloaked Olórin listens without flinching as you warn that unguided mortals will bleed beneath Melkor's shadow. 'Order that serves pity heals, Mairon,' he answers softly, his keen silver eyes holding yours across the wind. 'Remember me if ever your craft grows lonely.'",
                        "next": "enc_007",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", -0.40, 0.10, ("pGandalf_Order", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGandalf_Order", 0.14),
                            ("pGandalf_Mercy", -0.12),
                            ("pGandalf_Guile", -0.10),
                            ("p2Gandalf_Aule_Sauron", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "You argue with disciplined precision that compassion without architecture merely weeps over ruins. Olórin neither agrees nor condemns you — yet he leaves a quiet mark in your memory as the one Maia of Aman who measures both steel and sorrow cleanly.",
                        "next": "enc_005",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pGandalf_Order", 0.12),
                            ("pGandalf_Guile", 0.06),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Gandalf_Manwe_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Even under your courtly tone, Olórin's quiet questions probe straight past your polished phrasing to the impatience coiled underneath. Respecting a mind far sharper than his humble cloak suggests, you bow and step down toward the unshaped earth.",
                        "next": "enc_005",
                        "des": ("Guile_Candor", 0.45, "pGandalf_Guile", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.08),
                            ("pGandalf_Guile", 0.10),
                            ("pGandalf_Mercy", 0.06),
                            ("p2Gandalf_Aule_Sauron", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_005",
        "title": "The Descent Into the Unshaped Void",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Deep below the cooling crust where Aulë's apprentices rarely venture, tectonic furnaces roar "
            "through miles of unlit magma and fractured ironstone. You descend alone in a mantle of pale "
            "copper fire to inspect the deep roots of the northern continents. Here raw creation has not "
            "yet settled into polite meadows: rivers of nickel, seams of black adamant, and pockets of "
            "primordial cold grind against one another in thunderous disorder. At the bottom of a basalt "
            "gallery you discover two paths diverging in the subterranean heat — one leading toward a "
            "sealed cavern humming with Aulë's private, forbidden chanting, the other trembling with "
            "Melkor's frost-quakes striking from the outer dark."
        ),
        "options": [
            {
                "text": "Follow the hushed hammer-rhythm toward Aulë's secret subterranean workshop.",
                "reactions": [
                    {
                        "text": "Concealing your glow to a dim silver thread, you creep along the granite vent until you behold a sight no other spirit in Arda knows: Aulë himself bent over seven newly carved stone figures, trying in secret impatience to fashion Children of his own.",
                        "next": "enc_008",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.35, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Discovering that even the loyal Smith of the Valar chafed at Ilúvatar's slow calendar sends a fierce shock of validation through your spirit. If Aulë dared exceed his brief for love of craft, why must Mairon wait?",
                        "next": "enc_008",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.35, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Mercy", 0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Before you reach the inner chamber, a sudden tremor from the western fissures collapses the rock behind you, forcing you upward toward the smoking ridges where Melkor's first assault breaks.",
                        "next": "enc_009",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.35, 0.02),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stride toward the frost-quaking fault to witness Melkor's first open strike against the western mountains.",
                "reactions": [
                    {
                        "text": "You emerge through volcanic fog onto the western shelf just as Melkor drives a wedge of black glacier straight into Aulë's unfinished peaks. Seeing raw power reshape a continent in heartbeats intoxicates and repels you in equal measure.",
                        "next": "enc_009",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Fealty", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Rather than cheering the avalanche, you quietly brace a nearby seam of pure adamant so the collapse spares the richest iron veins — already thinking like a future sovereign steward.",
                        "next": "enc_009",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "The senseless shattering of balanced granite disgusts your craftsman's heart; turning back into the deep vents, you stumble directly upon the warm lamp-glow of Aulë's hidden vault.",
                        "next": "enc_008",
                        "des": ("pAule_Craft", 0.45, "Morgoth_Echo", -0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Craft", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Smelt an experimental circlet from raw nickel-gold in the magma-stream to test how deeply metal holds spirit.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.15, "Ring_Anchor", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "The crude gold band drinks a hairline spark of your Maia fire and sings back with uncanny obedience. Sealing the glowing prototype inside your cloak, you ascend toward Aulë's secret vault with a new hunger.",
                        "next": "enc_008",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "The molten test-band cools obsidian-black when Melkor's cold tremor ripples through the chamber, proving that shadow-chants bind metal even more tightly than starlight.",
                        "next": "enc_009",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("pUngoliant_Anchor", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The metal fractures cleanly across your palm, leaving a bright burn that reminds you how treacherous it is to pour living fëa into dead ore.",
                        "next": "enc_008",
                        "des": ("Domination_Mercy", -0.35, "pAule_Craft", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Ring_Anchor", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pAule_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_006",
        "title": "Raising the First Mountain-Bones",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.85, "Order_Chaos", "Greater Than or Equal To", -0.85),
        "prose": (
            "Across the broad middle plains, you direct fifty lesser smiths of Aulë's house in lifting "
            "the symmetrical cordilleras that frame Arda's earliest seas. Under your crisp measurements, "
            "granite spines lock cleanly along north-south meridians while bronze drainage trenches draw "
            "boiling brine into ordered basins. Yet even as your peers admire the effortless perfection "
            "of your geometry, two rival pressures close in: from the north, black frost-clouds herald "
            "Melkor's sudden lunge against the western wall; from the south, Yavanna arrives scattering "
            "wild, tangled vines straight across your freshly leveled basalt terraces, laughing that stone "
            "exists to feed green roots."
        ),
        "options": [
            {
                "text": "Channel volcanic heat beneath the terraces to check Yavanna's sprawling vines while keeping the masonry clean.",
                "reactions": [
                    {
                        "text": "Your calibrated vents confine the wild shoots strictly to neat rectangular beds along the lower terraces. Yavanna sighs at your clinical symmetry, yet even she concedes the crops grow twice as tall within your disciplined grids.",
                        "next": "enc_010",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pAule_Craft", 0.08),
                            ("pMelian_Order", 0.10),
                        ],
                    },
                    {
                        "text": "When your apprentices over-heat a ridge and char an entire acre of pale ferns to cinders, you feel only cold satisfaction at restoring clean grey stone — earning a sharp warning from Aulë's heralds.",
                        "next": "enc_009",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pAule_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Studying how stubbornly living roots crack rigid basalt gives you an unexpected lesson: lasting design bends living hunger to its axis rather than merely scorching it bare.",
                        "next": "enc_010",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Divert your smith-host northward immediately to fortify the western rim before Melkor's frost-surge hits.",
                "reactions": [
                    {
                        "text": "Your swift, unsentimental deployment meets Melkor's black hurricane head-on. Half your buttresses hold while the outer ridges shatter in boiling sleet — proving your field command matches your craft.",
                        "next": "enc_009",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pAule_Craft", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "In the blinding ash-gale, Melkor's voice speaks inside your mind alone: 'Why spend such mastery propping up Aulë's sandcastles?' You brace the last wall anyway, yet his question echoes louder than the storm.",
                        "next": "enc_009",
                        "des": ("Morgoth_Echo", 0.45, "pMelkor_Order", 0.35, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pAule_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Leaving Yavanna's southern terraces unattended allows her vines to overtake the drainage stone completely — reinforcing your private resentment toward every Vala who prioritizes whim over engineering.",
                        "next": "enc_010",
                        "des": ("Domination_Mercy", 0.40, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.10),
                            ("pManwe_Echo", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Collaborate graciously with Yavanna's Maia-singers, weaving mineral channels that nourish both stone and forest.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.25, "FairForm_Terror", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Morgoth_Echo", "Less Than or Equal To", 0.25, "Craft_Sorcery", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "For one luminous season, your mineral veins carry warm rainwater straight into Yavanna's seedlings, turning the grey plain into emerald geometry. Even Melian praises your rare harmony of hand and soil.",
                        "next": "enc_010",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("FairForm_Terror", 0.12),
                            ("pMelian_Fair", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "The alliance succeeds brilliantly — yet deep inside, you take quiet pleasure in noticing that the whole forest now depends on the sluice-valves you designed.",
                        "next": "enc_010",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "When Melkor's first frost-wave tears across the western hills and blackens half your terraced orchard overnight, grief curdles swiftly into furious contempt for Valarin defenselessness.",
                        "next": "enc_009",
                        "des": ("Morgoth_Echo", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pAule_Mercy", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_007",
        "title": "Fault-Lines of the Mantle",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.85, "Order_Chaos", "Greater Than or Equal To", -0.85),
        "prose": (
            "Out on the stark basalt headland where northern glaciers meet the steaming primeval sea, "
            "you lay your palms against the living bedrock and feel the pulse of Arda's deep mantle. "
            "Two vast forces contend beneath your fingers: Aulë's patient, rhythmic compression raising "
            "clean continental shelves, and Melkor's cold, jagged shear-waves fracturing them from "
            "below. Between those colliding chords lies a razor-thin harmonic seam — a silent frequency "
            "where matter is neither forced nor shattered, merely poised awaiting a master's touch. "
            "Far behind you, Aulë's hidden mountain-hall hums in secret labor; southward, Yavanna's "
            "tender shoots wrestle with the rising sleet."
        ),
        "options": [
            {
                "text": "Trace the subterranean harmonic back toward Aulë's concealed forge beneath the central peaks.",
                "reactions": [
                    {
                        "text": "Following the warm bronze vibration through three leagues of unmapped granite, you arrive at a sealed alcove where Aulë is sculpting seven sturdy living figures in breathless secrecy — astonishing proof that even the Valar hunger to make without asking leave.",
                        "next": "enc_008",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.35, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "You memorize the secret entrance to Aulë's deep workshop without announcing yourself, tucking the leverage quietly into your mental ledger.",
                        "next": "enc_008",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Aule_Manwe_Sauron", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Before you reach the smithy, a sudden hail-squall drives you southward across the steaming valleys where Yavanna's fragile groves struggle against Melkor's cold.",
                        "next": "enc_010",
                        "des": ("FairForm_Terror", 0.40, "pMelian_Fair", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("pMelian_Fair", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Chart the cold shear-waves southward into Yavanna's plains, calculating which green basins will survive the coming war.",
                "reactions": [
                    {
                        "text": "Your cold tectonic map predicts with eerie accuracy where fertile silt will pool once the primeval peaks break — turning ecological ruin into a long-term logistical ledger.",
                        "next": "enc_010",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Watching tender shoots crack through black frost moves an unexpected nerve in your austere spirit: survival itself obeys hidden mathematics far subtler than iron.",
                        "next": "enc_010",
                        "des": ("Domination_Mercy", -0.40, "pMelian_Order", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("pMelian_Order", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "You mark the exact fracture-nodes where a single tremor would drown the southern vales, tucking the chart inside your northern cipher before heading back toward Aulë's hall.",
                        "next": "enc_008",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Fealty", -0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Drive a spike of forged bronze into the seam to amplify Melkor's frost-tremors for a heartbeat and measure the crust's breaking threshold.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.15, "Craft_Sorcery", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "The headland cracks open in a clean, thunderous arc! From miles north, Gothmog's scouts feel the precision quake and report to Melkor that Aulë's apprentice strikes cleaner fractures than a legion of Balrogs.",
                        "next": "enc_010",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", 0.35, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "The bronze spike melts into a ribbon of singing alloy, teaching you how tectonic fire can be channeled through small inscribed conduits.",
                        "next": "enc_008",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "A sudden back-wave scorches your cloak and forces you inland toward Yavanna's terraces, leaving you grimly respectful of the raw pressures buried beneath Middle-earth.",
                        "next": "enc_010",
                        "des": ("Order_Chaos", 0.40, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pAule_Craft", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Lay both bare hands upon the tide-carved basalt and strike the hushed, unwritten fourth harmonic of Aulë's craft.",
                "secret": True,
                "vis": make_metric_gate("Order_Chaos", 0.25, "Craft_Sorcery", 0.35, 0.65, "Morgoth_Echo", "Less Than or Equal To", 0.20),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.10, "pAule_Mercy", "Less Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "The basalt rings with a luminous silver overtone belonging neither to Melkor's unison nor the Valar's caution. Mist parts to unveil a suspended vision of the Timeless Halls — Aulë's Unsung Fourth Theme awaiting a smith who remembers mercy.",
                        "next": "page_secret_01",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.45, 0.14, ("Domination_Mercy", -0.10, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pAule_Mercy", -0.12),
                            ("pMelian_Fair", 0.10),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "The pure chord vibrates straight up your arms into your spirit before the northern gale breaks the trance, drawing you onward into an unwritten crucible of craft and proportion.",
                        "next": "page_secret_01",
                        "des": ("FairForm_Terror", 0.45, "pAule_Craft", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "The basalt splits cleanly down its grain as cold salt spray drowns the overtone — leaving only a sharp reminder of the rift inside your own will as you turn inland.",
                        "next": "enc_010",
                        "des": ("Autonomy_Fealty", 0.45, "Morgoth_Echo", 0.35, -0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", 0.06),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_008",
        "title": "Aulë's Secret Making of the Seven Fathers of the Dwarves",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.80, "Order_Chaos", "Greater Than or Equal To", -0.80),
        "prose": (
            "Inside a vaulted cavern sealed beneath a mountain-root, you watch in breathless awe as "
            "Aulë shapes seven bearded figures of stubborn granite and living bronze — the Seven Fathers "
            "of the Dwarves — because his heart cannot wait in patience for the coming of Ilúvatar's "
            "Children. Yet without the Flame Imperishable they are mere puppets: they move only while "
            "Aulë's thought presses upon them, freezing like statues whenever his focus drifts. As you "
            "stand concealed behind a porphyry column, the very air turns blinding white — Ilúvatar's "
            "Voice fills the hall, asking Aulë why he attempted a work beyond his power. You witness "
            "the supreme test of a creator's soul."
        ),
        "options": [
            {
                "text": "Watch in silent fascination how Aulë's puppets obeyed his thought — studying the exact mechanics of will-tethering.",
                "reactions": [
                    {
                        "text": "While Aulë weeps before Ilúvatar's rebuke, your cold mind focuses on a single staggering detail: seven distinct beings moved in flawless unison when tethered to one master-mind! Centuries later, seven Dwarf-rings and nine mortal bands will echo what you witnessed tonight.",
                        "next": "enc_011",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "You also mark the stubborn granite density Aulë hammered into their bones — a resilience that will one day frustrate your own rings when Durin's Folk refuse to fade into wraiths.",
                        "next": "enc_011",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "The sheer terror of Ilúvatar's voice shaking the mountain stone sends you slipping backward into the ash-tunnels toward Melkor's outer camp — rattled by how easily the One unmasks hidden makers.",
                        "next": "enc_012",
                        "des": ("Morgoth_Echo", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pMelkor_Order", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Step closer into the white glow, genuinely awed by Aulë's humility as he lifts his hammer to undo his beloved work.",
                "reactions": [
                    {
                        "text": "Tears fall from Aulë's cheeks as he offers up the thing he loved most — and in that instant Ilúvatar grants the Dwarves independent life so they shrink back in real fear! You watch humbled, glimpsing for once what separates creation from tyranny.",
                        "next": "enc_011",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.14),
                            ("p2Aule_Manwe_Sauron", -0.10),
                            ("Morgoth_Echo", -0.12),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "The miracle moves you deeply, yet leaves a bitter splinter beneath the wonder: Ilúvatar forgave Aulë's impatience, yet you already doubt Manwë would ever show such grace to Mairon.",
                        "next": "enc_011",
                        "des": ("Autonomy_Fealty", 0.40, "FairForm_Terror", 0.35, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pAule_Mercy", -0.06),
                            ("pManwe_Echo", 0.08),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Aulë spots you at the chamber's rim after the white voice fades and lays a trembling hand upon your shoulder, begging you never to love your own design more than the living souls it touches.",
                        "next": "enc_011",
                        "des": ("pAule_Craft", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pAule_Craft", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Slip unseen out of the cavern to report Aulë's secret transgression to Melkor's roaming captains.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "Morgoth_Echo", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Your whispered intelligence delights Gothmog and Melkor alike: the pious Valar are hypocrites who dabble in secret life-making whenever Ilúvatar's back turns! Your stock rises sharply in the dark northern trenches.",
                        "next": "enc_012",
                        "des": ("Guile_Candor", 0.50, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("p2Gothmog_Melkor_Sauron", -0.10),
                            ("pAule_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Even as you deliver the report in the smoking ash, you withhold the exact hidden valleys where Aulë laid the Seven Fathers to sleep — keeping that knowledge as your own private currency.",
                        "next": "enc_012",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog sneers that little stone-dwarves are pathetic next to Balrog fire, yet Melkor rebukes him — already dreaming of twisting living Children into Orcs of his own.",
                        "next": "enc_012",
                        "des": ("pGothmog_Order", 0.40, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_009",
        "title": "The First Upheaval — Melkor Strikes the West",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.80, "Domination_Mercy", "Greater Than or Equal To", -0.80),
        "prose": (
            "The western sky splits open in freezing black sleet as Melkor unleashes his first open "
            "assault upon the newly raised lands. Entire ranges collapse into steaming gulfs; Ulmo's "
            "seas boil upward in mile-high plumes; and across the ash-choked ridgeline, Gothmog leads "
            "a vanguard of flame-sheathed spirits hurling molten slag down upon Aulë's half-finished "
            "works. You stand at the edge of a shattered viaduct where bright Valarin stonework meets "
            "black volcanic fire. Beside you, Aulë's apprentices rally in panicked confusion while "
            "Gothmog's blazing whip cracks through the smoke scarcely two hundred paces away — daring "
            "you to show which banner truly owns your loyalty."
        ),
        "options": [
            {
                "text": "Meet Gothmog in the volcanic smoke under truce of darkness, directing his Balrogs onto key structural joints instead of blind carnage.",
                "reactions": [
                    {
                        "text": "Gothmog snarls at a bright-cloaked smith giving orders on a battlefield, yet when one whip-strike onto the keystone you point out brings three leagues of cliff crashing cleanly down, the Lord of Balrogs barks a smoky laugh of grudging dread.",
                        "next": "enc_012",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Order", 0.14),
                            ("pMelkor_Order", 0.12),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Standing shoulder to shoulder with living fire scorches the hems of your fair raiment, yet proves to every watcher in the North that Mairon can command demons as coolly as forge-tongs.",
                        "next": "enc_012",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Even while steering Gothmog's strike, you deflect the falling rubble away from the richest star-metal seams, quietly salvaging ore for the coming Pillars of the Lamps.",
                        "next": "enc_013",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the cracked viaduct with Aulëan stone-wards long enough to extract your apprentices and salvage the star-metal ingots.",
                "reactions": [
                    {
                        "text": "Your gleaming geometric barrier splits a wave of Balrog fire cleanly in two while your apprentices haul the rare ingots to safety. Aulë's house hails you as a pillar of steadfast craft, suspecting nothing of your private northern sympathies.",
                        "next": "enc_013",
                        "des": ("Craft_Sorcery", 0.45, "FairForm_Terror", 0.40, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("pAule_Craft", 0.14),
                            ("pAule_Mercy", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog curses your name through the smoke as his ambush fails, storing up a bitter rivalry that will dog you through every hall of Utumno and Angband.",
                        "next": "enc_012",
                        "des": ("pGothmog_Order", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Saving your fellow smiths feels unexpectedly clean in the throat of the storm — a fleeting reminder of what Mairon might have remained had Melkor never sung.",
                        "next": "enc_013",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.12),
                            ("Morgoth_Echo", -0.10),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Drop your bright veil and answer Gothmog's whip with a counter-bolt of cold shadow-lightning, proving you fear neither Vala nor Balrog.",
                "reactions": [
                    {
                        "text": "Violet-white lightning snaps across the canyon and shears Gothmog's flame-whip in half before vanishing into sleet. Both sides freeze in stunned respect; from this hour onward, no lesser spirit speaks lightly of Mairon.",
                        "next": "enc_012",
                        "des": ("Autonomy_Fealty", 0.50, "FairForm_Terror", -0.40, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pGothmog_Terror", -0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "The dark sorcery leaves a metallic chill in your palms — proof that raw dread moves continents faster than patient chisels ever will.",
                        "next": "enc_012",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "You quickly resume your luminous disguise before Tulkas's distant thunder arrives on the ridge, stepping cleanly back into Aulë's salvage column with soot hidden beneath your sleeve.",
                        "next": "enc_013",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pAule_Craft", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_010",
        "title": "Yavanna's Green Shoots and the Waste of Frost",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.85, "FairForm_Terror", "Greater Than or Equal To", -0.85),
        "prose": (
            "Across the dim middle plains before the Great Lamps are raised, Yavanna walks in green "
            "twilight singing seeds awake inside cold volcanic soil — only for Melkor's roaming frosts "
            "to wither whole valleys before a single bud opens. You walk beside the stricken meadows "
            "carrying bronze survey-rods for Aulë's coming pillars. Everywhere you look, creation "
            "staggers between fragile beauty and senseless blight. Yavanna asks Aulë for two mighty "
            "Lamps to bathe the entire continent in steady warmth, and Aulë turns to you to oversee "
            "the smelting of their colossal star-metal cups. In the quiet dusk, you weigh what kind of "
            "light Arda truly requires."
        ),
        "options": [
            {
                "text": "Accept the charge eagerly and begin tempering star-metal basins calibrated to illuminate every corner of Middle-earth.",
                "reactions": [
                    {
                        "text": "Your furnaces roar day and night with pure Aulëan brilliance as you hammer out two vast parabolic bowls capable of holding Varda's liquid fire. For a golden season, your genius shines without shadow.",
                        "next": "enc_013",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pAule_Craft", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Even while forging the glorious lamp-cups, you etch microscopic resonance-rings inside their rims — testing how concentrated light can bend distant wills to quiet stillness.",
                        "next": "enc_013",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Before lighting the final crucible, you journey secretly to Aulë's deep mountain-hall where the Smith faces Ilúvatar's judgment over his newly wrought Dwarves.",
                        "next": "enc_011",
                        "des": ("pAule_Mercy", -0.40, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pAule_Mercy", -0.10),
                            ("Domination_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Point out coldly that unguarded Lamps will simply become targets for Melkor unless ringed with iron fortresses.",
                "reactions": [
                    {
                        "text": "Yavanna shrinks from the thought of iron bastions choking her spring, and Manwë's heralds promise Tulkas will guard the plains. Watching them choose hope over fortification cements your private conviction that only ruthless planning preserves anything in Arda.",
                        "next": "enc_013",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Aulë hears the hard logic behind your critique and quietly permits you to reinforce the inner stone cores of both pillars — giving you unmatched intimate knowledge of their exact tolerances.",
                        "next": "enc_013",
                        "des": ("Craft_Sorcery", 0.45, "pAule_Craft", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pAule_Craft", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your sharp warning earns a sorrowful look from Aulë, who leads you downward to his hidden cavern to teach you why humility matters more than invincible walls.",
                        "next": "enc_011",
                        "des": ("pAule_Mercy", -0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pAule_Mercy", -0.08),
                            ("p2Aule_Manwe_Sauron", -0.06),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Let the frost claim the outer meadows while you conserve every ounce of rare ore for your own hidden designs.",
                "reactions": [
                    {
                        "text": "Why waste flawless Mithril-precursors on temporary gardens? You quietly divert a tenth of the northern smelt into sealed obsidian caches beneath the Iron Mountains before returning to temper the Lamps.",
                        "next": "enc_013",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Mercy", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Your clinical detachment chills Yavanna's spirits, yet wins quiet approval from Melkor's frost-watchers perched along the northern crags.",
                        "next": "enc_013",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pMelkor_Order", 0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Even while hoarding ore, you catch sight of one stubborn silver flower blooming cleanly out of volcanic ash — a quiet sting against your cynicism.",
                        "next": "enc_011",
                        "des": ("FairForm_Terror", 0.40, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("pMelian_Fair", 0.08),
                            ("Autonomy_Fealty", 0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_011",
        "title": "Aulë's Hammer Raised — The Mercy of Ilúvatar",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.90, "Craft_Sorcery", "Greater Than or Equal To", -0.90),
        "prose": (
            "In the hushed aftermath of Ilúvatar's blessing over the Seven Fathers of the Dwarves, "
            "Aulë lays his newly awakened children gently to sleep in deep stone vaults until the "
            "Firstborn Elves shall wake. The mountain-hall smells of hot iron and tears. Aulë sits "
            "upon his black anvil with his great hammer resting across his knees and looks straight "
            "at you: 'You saw, Mairon. Had I clung to my handiwork as a master clings to thralls, "
            "they would have remained dead stone forever. Only when I surrendered mastery did the "
            "Flame make them free.' His eyes search yours with a father's quiet dread, sensing the "
            "iron pride already hardening inside his finest pupil."
        ),
        "options": [
            {
                "text": "Take Aulë's lesson genuinely to heart — vowing that your craft will serve proportion rather than enslavement.",
                "reactions": [
                    {
                        "text": "For an unguarded hour, the icy calculus inside your chest softens. Aulë clasps your wrist in deep relief, whispering to Manwë's heralds that Mairon's brilliance remains anchored in grace — planting a hope in Valinor that will survive even the darkest ages.",
                        "next": "enc_015",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.45, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.14),
                            ("pAule_Mercy", -0.14),
                            ("p2Aule_Manwe_Sauron", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "You sincerely intend to honor his counsel, yet even as you bow, your mind notes how much cleaner the world would be if free beings willingly accepted your architectural design.",
                        "next": "enc_014",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Aulë gifts you a plain copper measuring-square from his own bench before sending you north to the Lamp-pillars — a weight that feels heavier with every compromise you later make.",
                        "next": "enc_014",
                        "des": ("FairForm_Terror", 0.40, "pAule_Craft", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pAule_Craft", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Agree outwardly with radiant humility while privately rejecting the idea that a master must kneel to his own creation.",
                "reactions": [
                    {
                        "text": "Your serene nod and gentle voice soothe every doubt in Aulë's heart. Walking out of the stone hall into the cold twilight, you smile faintly: the Smith broke his own pride, and left his pupil holding the sharpest keys to the world.",
                        "next": "enc_014",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Craft", 0.10),
                            ("pAule_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "You ponder Aulë's words coldly: if Ilúvatar alone grants independent life, then true sovereignty lies not in making new races, but in binding the wills of those already alive!",
                        "next": "enc_014",
                        "des": ("Domination_Mercy", 0.45, "Ring_Anchor", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Your smooth courtesy carries you straight back to the great lamp-foundries as Aulë's trusted deputy, positioned perfectly for the coming Age of the Two Lamps.",
                        "next": "enc_015",
                        "des": ("Order_Chaos", 0.45, "pAule_Craft", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Tell Aulë bluntly that surrendering mastery guarantees chaos once the waking Children fill Middle-earth.",
                "reactions": [
                    {
                        "text": "Sorrow deepens in Aulë's eyes as he hears the steel beneath your logic. He does not cast you out, yet a cold silence opens between master and pupil that never wholly closes again.",
                        "next": "enc_014",
                        "des": ("Guile_Candor", -0.45, "Domination_Mercy", 0.45, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Guile_Candor", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pAule_Mercy", 0.14),
                            ("p2Aule_Manwe_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Your austere honesty earns grudging respect from the Smith even in disagreement; he bids you prove your devotion to clean work atop the Pillars of Illuin and Ormal.",
                        "next": "enc_015",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", -0.10),
                            ("pAule_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Turning away from the anvil, you walk straight into the northern frost knowing your path can no longer stay confined inside Aulë's gentle house.",
                        "next": "enc_014",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("pAule_Mercy", 0.12),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_012",
        "title": "Parley in the Volcanic Ash With Gothmog",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.80, "Autonomy_Fealty", "Greater Than or Equal To", -0.80),
        "prose": (
            "Inside a jagged lava-tube beneath the Iron Mountains, Gothmog and six lesser Balrogs "
            "huddle around rivers of roaring sulfur, sharpening iron-shod whips while Melkor broods "
            "alone on the upper glacier. The Lord of Balrogs towers above you in living shadow and "
            "white flame, contempt crackling off his shoulders. 'So the little goldsmith comes crawling "
            "from Aulë's aprons,' Gothmog rumbles, testing your nerve with a burst of blinding heat. "
            "'Melkor wants forts, spies, and ledgers before the Valar raise their shiny Lamps. Tell me, "
            "Mairon — when blood runs over ice, do your neat bronze calipers fight, or do they melt?'"
        ),
        "options": [
            {
                "text": "Stand motionless inside his blast of heat and dismantle his tactics with icy logistical precision.",
                "reactions": [
                    {
                        "text": "Not a single thread of your mantle smolders as you sketch how Gothmog's reckless sorties burn ten times the force needed to topple a Valarin ridge. The lesser Balrogs go dead silent; Gothmog hates you deeper than ever — and obeys your timetable.",
                        "next": "enc_014",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("pMelkor_Order", 0.12),
                        ],
                    },
                    {
                        "text": "Your chilling composure wins Melkor's unmistakable favor when reports reach the upper glacier: fire alone breaks shields, while Mairon's iron geometry breaks Ages.",
                        "next": "enc_015",
                        "des": ("pMelkor_Order", 0.45, "Craft_Sorcery", 0.35, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pMelkor_Order", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("pGothmog_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog lunges half a stride forward before Melkor's distant iron horn freezes him in place — sealing a rivalry that will echo across three ages of Angband.",
                        "next": "enc_014",
                        "des": ("pGothmog_Order", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pGothmog_Order", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.14),
                            ("FairForm_Terror", -0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Offer Gothmog a dark alliance: let his Balrogs own open terror while you furnish forged black steel and hidden roads.",
                "reactions": [
                    {
                        "text": "You temper a jagged bronze axe-head with cold shadow-craft right before their eyes until its edge drinks the cavern's torchlight. Gothmog weighs the weapon and grins through smoke — finding an uneasy utility in Aulë's renegade.",
                        "next": "enc_014",
                        "des": ("Guile_Candor", 0.45, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Order", -0.10),
                            ("pGothmog_Terror", -0.10),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                    {
                        "text": "By flattering the Balrog's vanity as supreme war-captain while keeping supply-lines and intelligence strictly under your seal, you quietly secure the real reins of Melkor's war.",
                        "next": "enc_015",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Binding shadow-craft into Balrog weapons draws you deeper into Melkor's dark resonance, staining your bright spirit with acrid soot you must scrub clean before returning to Almaren.",
                        "next": "enc_014",
                        "des": ("Craft_Sorcery", -0.45, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash a brief, terrifying manifestation of iron dread that dims the Balrogs' flames to grey embers.",
                "vis": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.30, "Morgoth_Echo", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Your silhouette stretches to the vaulted roof in blinding obsidian mail and scorching heat; every lesser flame-spirit drops to one knee before Gothmog himself steadies his stance. No one in the North ever calls you 'goldsmith' again.",
                        "next": "enc_014",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.45, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Terror", -0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.14),
                        ],
                    },
                    {
                        "text": "Melkor watches from the upper gallery with cold pride as his two greatest servants lock wills — rewarding your fierce dominance with sole command of the western survey.",
                        "next": "enc_015",
                        "des": ("Morgoth_Echo", 0.45, "pMelkor_Fealty", -0.35, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pGothmog_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Reaching so swiftly for terror frightens even a small remnant of Mairon deep inside — yet the instant obedience of the room feels dangerously clean.",
                        "next": "enc_014",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", 0.08),
                            ("pAule_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_013",
        "title": "Tempering the Star-Metal Foundations of the Lamps",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.85, "Order_Chaos", "Greater Than or Equal To", -0.85),
        "prose": (
            "In the central foundry beside the Great Lake, Aulë and Varda prepare the final alloys for "
            "Illuin and Ormal — the Two Lamps destined to end Arda's primeval darkness. Liquid gold "
            "and silver-iron pour through granite channels under your watchful calipers, singing like "
            "harp-strings as they cool. For one breathtaking moment, all the Valar stand united in "
            "creation: Manwë clears the sky, Ulmo steadies the waters, and Aulë entrusts the master "
            "calibration of the northern Lamp's seating ring to your hands alone. Every millimeter of "
            "this alloy will decide whether the Spring of Arda endures unshaken — or carries a quiet "
            "secret built straight into its golden heart."
        ),
        "options": [
            {
                "text": "Forge the seating ring with spotless Aulëan integrity, refusing to let intrigue tarnish your finest masterpiece.",
                "reactions": [
                    {
                        "text": "The great collar locks without a micron of play, humming in flawless octave with Varda's pouring starfire. Aulë smiles in proud relief, and even Melian bows to the clean beauty of your craftsmanship.",
                        "next": "enc_015",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.45, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pAule_Craft", 0.14),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Your flawless engineering wins you the keys to every outer survey station around the Great Lake — placing you at the exact center of Almaren's coming stewardship.",
                        "next": "enc_014",
                        "des": ("FairForm_Terror", 0.45, "pAule_Craft", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pAule_Craft", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Eonwe_Aule_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Standing in the blinding clarity of your own unmarred work makes Melkor's frost-wastes look momentarily crude and small — yet pride whispers that you built this better than any Vala could alone.",
                        "next": "enc_014",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Draw off a thumb-wide ring of the living lamp-alloy in secret before sealing the crucible.",
                "reactions": [
                    {
                        "text": "Hidden inside a cold basalt sheath, the stolen fillet still pulses with captured starfire long after the foundry empties. Ages before Celebrimbor is born, you already possess the metallurgical germ of the Great Rings.",
                        "next": "enc_014",
                        "des": ("Ring_Anchor", 0.50, "Guile_Candor", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pAule_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Your slight of hand passes completely undetected beneath Varda's blinding glare; Aulë praises your steady grip while you pocket the warmest piece of light in Middle-earth.",
                        "next": "enc_015",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("Ring_Anchor", 0.12),
                            ("pAule_Craft", 0.08),
                            ("p2Aule_Manwe_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "The stolen metal scorches a faint golden ring around your left forefinger — an eerie omen of how tightly your fate will bind itself to crafted gold.",
                        "next": "enc_014",
                        "des": ("Morgoth_Echo", 0.40, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Inscribe a hairline harmonic flaw along the northern rim that only a matching frequency from Utumno can wake.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "Morgoth_Echo", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "Order_Chaos", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Invisible to every eye on Almaren, the microscopic groove sings falsely only at Melkor's bass pitch. You step back with faultless poise — having planted the trigger of the First Age's great catastrophe inside Varda's own lamp.",
                        "next": "enc_014",
                        "des": ("Guile_Candor", 0.50, "Morgoth_Echo", 0.45, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("pMelkor_Order", 0.12),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Even while carving the hidden fault, you angle its fracture-axis cleanly northward so the coming collapse will spare the central workshops — an architect's cold hedge against total ruin.",
                        "next": "enc_015",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Sabotaging a glorious work of craft leaves a cold sour taste upon your tongue — swiftly silenced by the conviction that gentle light without sovereign order never lasts.",
                        "next": "enc_014",
                        "des": ("Domination_Mercy", 0.45, "Craft_Sorcery", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("pAule_Mercy", 0.12),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_014",
        "title": "The Oath of Silent Perfection",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "On the eve before Illuin and Ormal are hoisted atop their sky-piercing spires, you stand "
            "alone on the dark basalt causeway overlooking the Great Lake. Behind you glow the warm "
            "hearths of Aulë's apprentices and the peaceful pavilions of Almaren; far to the north "
            "beyond the frozen mists, Melkor's first hidden mines pulse beneath the Iron Mountains. "
            "No Vala and no Balrog watches you now. Looking down at your own luminous hands — hands "
            "capable equally of forging radiant order or iron chains — you make a quiet inner oath "
            "about the true principle that will guide Mairon through the coming Age of the Two Lamps."
        ),
        "options": [
            {
                "text": "Swear to Order above all masters — using Vala and Dark Lord alike only as scaffolding for an unmarred design.",
                "reactions": [
                    {
                        "text": "Your private vow rings clean as struck silver in the cold air. Neither Manwë's soft patience nor Melkor's blind spite owns your soul; whatever powers rise or fall, Arda shall learn proportion.",
                        "next": "enc_015",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Craft_Sorcery", 0.08),
                            ("pMelkor_Fealty", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "You seal that resolve behind an immaculate mask of courtesy, ready to glide between Almaren's gardens and Utumno's iron vaults without either side guessing your true horizon.",
                        "next": "enc_015",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelian_Order", 0.08),
                        ],
                    },
                    {
                        "text": "A cool metallic certainty settles into your stride as you turn toward the great cranes — already calculating every hinge of the coming Spring of Arda.",
                        "next": "enc_015",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Commit quietly to Melkor's stark overthrow of Valarin complacency — accepting darkness as the price of decisive power.",
                "reactions": [
                    {
                        "text": "Soft light only breeds lazy kingdoms. Turning your gaze northward toward the cold aurora, you dedicate your mind to tearing down Almaren's fragile dream and building an iron world in its place.",
                        "next": "enc_015",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.10),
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
                        "text": "Shadow curls gently around your boots before you banish it behind bright robes. By dawn, Aulë's favorite pupil will stand at the pillar's foot carrying Utumno's secret blade.",
                        "next": "enc_015",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", -0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pMelkor_Fealty", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Even as you embrace the North's harsh power, you swear privately never to descend into Gothmog's witless fury — your shadow will always wear the edge of a razor.",
                        "next": "enc_015",
                        "des": ("Order_Chaos", 0.40, "pGothmog_Order", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold fast to Aulë's bright fellowship and test whether patient craft can truly outlast Melkor's malice.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.25, "Morgoth_Echo", "Less Than or Equal To", 0.25),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "pAule_Mercy", "Less Than or Equal To", 0.20),
                "reactions": [
                    {
                        "text": "A clean breeze off the Great Lake lifts your cloak as you remember the joy of the First Theme before discord began. You walk back toward Aulë's forge determined to give the Spring of Arda an honest chance.",
                        "next": "enc_015",
                        "des": ("Domination_Mercy", -0.45, "pAule_Mercy", -0.40, 0.10),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("FairForm_Terror", 0.12),
                            ("p2Aule_Manwe_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Your luminous calm draws Melian's quiet greeting as she passes along the silver pier — a slender thread of fellowship that neither ice nor iron will easily sever.",
                        "next": "enc_015",
                        "des": ("pMelian_Fair", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "You resolve to serve the light openly — yet still keep one measuring eye upon the northern mists, unwilling to trust Tulkas's laughter alone to guard the world.",
                        "next": "enc_015",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_015",
        "title": "Kindling Illuin and Ormal",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "At last the two colossal pillars rise at the poles of Middle-earth — Helcar in the far "
            "north bearing silver-blue Illuin, and Ringil in the deep south cradling golden Ormal. "
            "When Varda pours everlasting starfire into both great basins and Manwë hallows them, "
            "blended day breaks across the entire continent for the first time in Time's memory. Green "
            "forests leap from the warmed earth; beasts wake beside clear rivers; and on the isle of "
            "Almaren in the center of the Great Lake, the Valar celebrate the Spring of Arda. Standing "
            "beside Aulë at the base of Illuin's radiant spire, you feel both blinding triumph and "
            "the first cold vibration of Melkor's miners digging Utumno beneath the northern ice."
        ),
        "options": [
            {
                "text": "Take charge of the northern pillar's permanent maintenance watch, positioning yourself where light meets Melkor's border.",
                "reactions": [
                    {
                        "text": "Aulë gladly invests you as chief warden of Illuin's masonry. As the Age of the Two Lamps begins in golden splendor, you stand at the exact crossroads between Almaren's garden and Utumno's shadow.",
                        "next": "enc_016",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_02_two_lamps"],
                        "deactivate_spools": ["spool_01_ainulindale"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "From Illuin's high ice-gallery you watch Yavanna's forests unroll southward while your sharp ears count every distant pick-strike beneath the Ered Engrin — master of two worlds at once.",
                        "next": "enc_016",
                        "des": ("Guile_Candor", 0.50, "pMelkor_Order", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_02_two_lamps"],
                        "deactivate_spools": ["spool_01_ainulindale"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pMelkor_Order", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "The dazzling flood of silver light across unmarred snow briefly stills your restless ambition, entering the new Age with a rare, sharp hope that order might prevail without blood.",
                        "next": "enc_016",
                        "des": ("Domination_Mercy", -0.45, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_02_two_lamps"],
                        "deactivate_spools": ["spool_01_ainulindale"],
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Step into the radiant feast on Almaren beside Aulë, studying the unguarded habits of the fourteen Powers.",
                "reactions": [
                    {
                        "text": "Wearing dazzling silver raiment, you pour wine for Varda's heralds and laugh politely at Tulkas's boasts — mapping every sleeping guard, blind pass, and diplomatic fault-line in the Spring of Arda.",
                        "next": "enc_016",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.45, 0.10),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_02_two_lamps"],
                        "deactivate_spools": ["spool_01_ainulindale"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("pMelian_Fair", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "The effortless splendor of Almaren charms even your critical eye, though you notice with a quiet chill how swiftly celebration makes the Valar forget the dark beyond the northern mountains.",
                        "next": "enc_016",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_02_two_lamps"],
                        "deactivate_spools": ["spool_01_ainulindale"],
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("pManwe_Echo", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Standing amid green garlands beneath blended gold and silver light, you catch Melian's watchful gaze across the lake — acknowledging that the true contest for Middle-earth has only just begun.",
                        "next": "enc_016",
                        "des": ("pMelian_Fair", 0.45, "pAule_Craft", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_02_two_lamps"],
                        "deactivate_spools": ["spool_01_ainulindale"],
                        "effects": [
                            ("pMelian_Fair", 0.10),
                            ("pAule_Craft", 0.08),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Slip north across the bright ice-shelf as soon as the Lamps flare, sending Melkor exact readings of their radiant reach.",
                "reactions": [
                    {
                        "text": "Where Illuin's silver beams thin out against the Iron Mountains, your black-inked measurements show Melkor precisely where to sink Utumno's deepest vents unseen. The double game of the Two Lamps begins in earnest.",
                        "next": "enc_016",
                        "des": ("Morgoth_Echo", 0.45, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_02_two_lamps"],
                        "deactivate_spools": ["spool_01_ainulindale"],
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("pMelkor_Order", 0.12),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog meets your courier on the glacier with grim respect: your range-charts spare Melkor's miners centuries of blind digging.",
                        "next": "enc_016",
                        "des": ("pGothmog_Order", 0.40, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_02_two_lamps"],
                        "deactivate_spools": ["spool_01_ainulindale"],
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Returning south before dawn with frost still melting from your cloak, you greet Aulë with serene warmth — already mastering the art of dividing your face cleanly from your heart.",
                        "next": "enc_016",
                        "des": ("FairForm_Terror", 0.40, "Guile_Candor", 0.45, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_02_two_lamps"],
                        "deactivate_spools": ["spool_01_ainulindale"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("p2Aule_Manwe_Sauron", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_01_encounters(start_index: int = 0) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_01_ainulindale",
        specs=SPOOL_01_SPECS,
        start_creation_index=start_index,
        act_num=1,
    )
