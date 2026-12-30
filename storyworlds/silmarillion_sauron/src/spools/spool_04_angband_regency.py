#!/usr/bin/env python3
"""Spool 04 · Act IV · Three Ages of the Regency of Angband (enc_047 .. enc_062).
3-lane braided diamond DAG (16 scenes, 57 options, 171 reactions, 100% reachable from enc_047)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_04_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_047",
        "title": "First Age of the Regency — Counting the Survivors",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "The horns of the Valar have faded beyond the western sea-mists, bearing Melkor bound "
            "hand and foot in the chain Angainor for three long Ages of the Stars. Utumno lies broken "
            "beneath drowned ice, yet in their haste to shepherd the Firstborn westward, the Powers "
            "never plumbed the deepest iron vaults of Angband beneath the roots of the Ered Engrin. "
            "You stand alone upon a basalt balcony overlooking the smoked-choked caldera where your "
            "remnant huddles in fractured silence: seven surviving Balrogs coiled around Gothmog in "
            "the sulfurous lower fissures, huddled packs of Orc-captains sharpening salvaged iron, "
            "and cracked crucibles cooling under frost. Above the shattered gate, Varda's stars burn "
            "clear over silent Beleriand. For the first time since the Great Music, no Vala and no "
            "Dark Lord stands above your shoulder — only ruin awaiting an architect's hand."
        ),
        "options": [
            {
                "text": "Descend at once into the sulfurous fire-pits to assert iron precedence before Gothmog turns the remnant into a charred brawl.",
                "reactions": [
                    {
                        "text": "You stride down the basalt stair in unblinking silence while embers rain across your cloak without scorching a thread. The lesser Orc-captains freeze mid-quarrel as your iron voice summons Gothmog's council, proving before the first star-watch ends that Angband still answers one unbroken chain of command.",
                        "next": "enc_048",
                        "des": ("Order_Chaos", 0.48, "Autonomy_Fealty", 0.40, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your swift descent catches two Balrog captains disputing a collapsed armory gate. Rather than pleading Melkor's distant name, you issue crisp perimeter orders in your own cold authority — provoking a low rumble from Gothmog's deeper gallery as the Lord of Balrogs rises to test his new regent.",
                        "next": "enc_048",
                        "des": ("Domination_Mercy", 0.46, "pGothmog_Terror", -0.38, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("pGothmog_Terror", -0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Passing through the upper foundry halls on your descent, you find the Balrogs already sulking behind collapsed ventilation shafts — giving you an unexpected hour to inspect the unflooded ore-galleries first and claim the key to Angband's surviving iron before confronting Gothmog.",
                        "next": "enc_049",
                        "des": ("Craft_Sorcery", 0.45, "Guile_Candor", 0.35, 0.05, ("Order_Chaos", 0.25, -0.32)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Seal the breached northern vents and tally every intact crucible, ore-seam, and forge-bellows before calling the captains together.",
                "reactions": [
                    {
                        "text": "With brass calipers and obsidian chalk, you audit forty flooded shafts while the Balrogs sleep off their Valarin wounds. By the time the first bronze bell summons the garrison, you hold exact inventory of every ingot and coal-vein — leaving brute force wholly dependent upon your smithies.",
                        "next": "enc_049",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.42, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Clearing the shattered masonry awakens an ancient, clean satisfaction in your hands — far removed from Melkor's blind wrecking. Even the trembling Orc-miners work twice as swiftly once your shoring-beams silence the groaning basalt roof, whispering that the Regent builds where the Dark Lord only smashed.",
                        "next": "enc_049",
                        "des": ("pAule_Craft", 0.42, "Domination_Mercy", -0.38, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "While sealing the high air-shafts on the southern crag, you catch the distant glimmer of campfires winding west across the starlit plains of Beleriand. Leaving an overseer to shore the crucibles, you wrap yourself in grey mist and slip southward to observe Oromë's marching host.",
                        "next": "enc_050",
                        "des": ("Guile_Candor", 0.46, "FairForm_Terror", 0.36, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelian_Order", 0.08),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Ascend the blasted outer ramparts in a pale starlit cloak to watch the Valar's retreat and track the westward march of the Eldar.",
                "reactions": [
                    {
                        "text": "From the frost-rimmed spur above Ard-galen, you trace the bright dust of Oromë's golden hooves fading toward the Great Sea. Below, the long columns of the Firstborn divide across river and forest — revealing at a glance how many Elves will linger unguarded under Middle-earth's stars.",
                        "next": "enc_050",
                        "des": ("Guile_Candor", 0.48, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pManwe_Echo", -0.08),
                            ("pMelian_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "Varda's cold starlight feels strangely sharp after Utumno's smoke. Watching Manwë's heralds leave an entire continent untended while they celebrate Melkor's chains convinces you that Valinor's victory is hollow — and that patient eyes upon Beleriand will harvest more power than a hundred reckless assaults.",
                        "next": "enc_050",
                        "des": ("Autonomy_Fealty", 0.46, "pManwe_Echo", -0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("pEonwe_Echo", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Before you can descend the southern pass, an orange flare erupts from Angband's main gate-shaft — Gothmog's Balrogs have dragged out the Orc-chieftains to claim the regency by fire. Turning briskly back into the mountain smoke, you prepare to curb the Lord of Balrogs first.",
                        "next": "enc_048",
                        "des": ("Morgoth_Echo", 0.44, "pGothmog_Order", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pGothmog_Order", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hammer the First Charter of the Regency onto bronze plates, dividing fortress command, smithies, and border-spies strictly under your own seal.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.25, "Craft_Sorcery", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Every paragraph of your bronze charter rings with crisp Aulëan geometry — assigning ration-tallies, forge-quotas, and silent courier relays without once invoking Melkor's chaotic wrath. Nailing the gleaming tablets beside the deep crucible doors, you turn first to restoring Angband's drowned iron-works.",
                        "next": "enc_049",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.44, 0.14, ("Craft_Sorcery", 0.30, -0.35)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "The bronze charter grants you clean administrative cover to leave iron-bound deputies over the tunnels while you travel south in silent reconnaissance. Every spirit in Angband understands the new calendar: three Ages of patient architecture belong to Mairon alone.",
                        "next": "enc_050",
                        "des": ("Guile_Candor", 0.48, "FairForm_Terror", 0.36, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your stamped decrees barely cool before Gothmog tears the lowest bronze plate from its iron rivets and hurls it steaming into the central stairwell — forcing an immediate reckoning in the fire-halls over whether discipline or flame rules the empty throne.",
                        "next": "enc_048",
                        "des": ("pGothmog_Order", 0.48, "Morgoth_Echo", 0.36, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_048",
        "title": "Gothmog's Challenge in the Fire-Halls",
        "acceptability": make_gate_and("pGothmog_Order", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "Deep within the glowing basalt nave of Angband's fire-halls, Gothmog slams the butt of "
            "his great black axe into the molten channel until sparks shower like stinging sleet. Six "
            "lesser Valaraukar ring the dais in cloaks of living soot and white flame-manes, their "
            "many-thonged whips hissing across the wet stone. Melkor sits chained in Mandos, Gothmog "
            "roars, and the High Captain of Utumno will not take orders from Aulë's dainty goldsmith "
            "while the embers of the Valar's assault still smoke outside the gate. From the iron "
            "catwalks overhead, a hundred scarred Orc-chieftains peer down through yellow sulfur-fumes, "
            "waiting to see whose voice breaks first. If Gothmog shatters your authority tonight, the "
            "entire Regency will dissolve into blind tribal slaughter before the first Age is spent."
        ),
        "options": [
            {
                "text": "Stand motionless inside his blast of furnace-heat and strip his boast bare with cold logistical arithmetic.",
                "reactions": [
                    {
                        "text": "Not a fold of your silver-trimmed mantle chars as you recite the exact tally of cracked shafts, starved Orc-pens, and Valarin patrols outside. Fire breaks shields, you tell the silent ring, yet fire alone cannot smelt an arrow or feed a legion. Gothmog snarls, hating your cold precision — yet yields the iron ledgers.",
                        "next": "enc_052",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pGothmog_Order", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Your clinical dismissal of brute flame wins quiet awe from the Orc-captains perched on the upper walkways. Sensing the lesser Balrogs falter, Gothmog stalks back into his magma-vault swearing he will remember every slight when Melkor returns — leaving you undisputed master of the barracks.",
                        "next": "enc_052",
                        "des": ("pMelkor_Order", 0.44, "Craft_Sorcery", 0.38, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Though your logic silences the Balrogs' open mutiny, Gothmog demands proof that your cold sorcery can outhunt living flame in the dark passes. Turning toward the frozen western kennels, you resolve to breed hounds that answer thought swifter than any fiery whip.",
                        "next": "enc_051",
                        "des": ("Craft_Sorcery", -0.40, "Morgoth_Echo", 0.40, 0.04, ("Autonomy_Fealty", 0.20, -0.30)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pGothmog_Terror", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Divide the iron realm smoothly: grant Gothmog undisputed lordship of the deep fire-guard while reserving sorcery, scouts, and kennels to yourself.",
                "reactions": [
                    {
                        "text": "Gothmog weighs your parchment-free compact through narrowed embers and grunts raw approval: let the Regent play with hounds, spies, and shadowy wards while the Balrogs sharpen their whips for the Valar's return. You bow smoothly, keeping every nerve of Angband's intelligence inside your sole palm.",
                        "next": "enc_051",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.36, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Order", -0.10),
                            ("p2Gothmog_Melkor_Sauron", -0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Giving the Balrogs a proud title over the lower magma-halls costs you nothing while sparing Angband a ruinous civil war. With the fire-demons pacified behind iron seals, you descend freely to the cold kennels where Draugluin awaits a master's molding hand.",
                        "next": "enc_051",
                        "des": ("FairForm_Terror", 0.42, "Domination_Mercy", -0.35, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pGothmog_Terror", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Even beneath your formal truce, Gothmog's lesser flame-captains immediately descend upon the upper muster-halls demanding first pick of the strongest Orc-cohorts for their deep ash-forges — forcing you to assert tight written tallies across every barracks tunnel before the arrogant Balrogs strip your entire workforce bare.",
                        "next": "enc_052",
                        "des": ("pGothmog_Order", 0.44, "Domination_Mercy", 0.38, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pGothmog_Order", 0.08),
                            ("pMelkor_Order", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Shed your fair semblance completely and answer Gothmog's axe with towering obsidian dread, crushing his flame-whip to the stone.",
                "reactions": [
                    {
                        "text": "Shadow uncoils from your shoulders like freezing iron until the chamber's sulfur-torches gutter blue. When your gauntleted palm catches Gothmog's descending whip and quenches its flame in ringing silence, every lesser Balrog drops half a stride back. No creature in Angband doubts the Regent's terror again.",
                        "next": "enc_052",
                        "des": ("FairForm_Terror", -0.52, "Domination_Mercy", 0.44, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Terror", -0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.14),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "The brutal contest of wills cracks the basalt floor beneath your boots and leaves a bitter metallic scorch across your spirit. Gothmog yields the dais with murderous respect, yet you feel the bright poise of Mairon slipping further into the monstrous shadow of Gorthaur.",
                        "next": "enc_051",
                        "des": ("Morgoth_Echo", 0.48, "Craft_Sorcery", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Seeing a hundred scarred Orc-chieftains flatten themselves in trembling silence against the upper iron rails teaches you a cold, intoxicating lesson: swift and merciless theater buys instant obedience across five heartbeats where patient Aulëan ledgers and measured persuasion might spend a whole weary century.",
                        "next": "enc_052",
                        "des": ("Autonomy_Fealty", 0.44, "Domination_Mercy", 0.42, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", 0.06),
                            ("pGothmog_Terror", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Invoke Melkor's sealed mandate in solemn tones while secretly binding the lesser Balrogs' fuel-shafts and iron doors to your personal wards.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.10, "Order_Chaos", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("pGothmog_Order", "Greater Than or Equal To", -0.35, "Craft_Sorcery", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "While Gothmog grudgingly salutes the absent Dark Lord's seal, your hidden rune-pins quietly lock the air-sluices feeding his lower pits. Should the Lord of Balrogs ever raise his axe against you, one word will choke his fires cold — leaving you free to master the western kennels.",
                        "next": "enc_051",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.40, 0.14, ("Morgoth_Echo", 0.15, -0.32)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Gothmog_Melkor_Sauron", -0.10),
                            ("pMelkor_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "Invoking Melkor's chain-bound majesty traps Gothmog neatly inside his own fierce loyalty; the Lord of Balrogs cannot strike his master's sworn steward without proclaiming open rebellion before his own lesser spirits. Stepping calmly past his smoking black axe, you ascend to take undisputed charge of the Orcish barracks above.",
                        "next": "enc_052",
                        "des": ("pMelkor_Fealty", -0.45, "Order_Chaos", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                    {
                        "text": "One keen-eyed Valarauka pauses beside the bronze air-sluices and feels the faint crystalline vibration of your hidden locking-sigil inside the basalt pillars, whispering darkly afterward to Gothmog that Mairon's quiet iron snares are far deadlier than his smooth, courteous smile — while you slip undisturbed toward the western kennels.",
                        "next": "enc_051",
                        "des": ("Craft_Sorcery", 0.42, "pGothmog_Order", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pGothmog_Order", 0.12),
                            ("Guile_Candor", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_049",
        "title": "Rebuilding the Smithies of Iron and Cold Ore",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Three hundred fathoms beneath the frost-split crags of the Ered Engrin, you rekindle "
            "Angband's drowned foundries from black ash and freezing seepage. Collapsed galleries "
            "choke the richest veins of ironstone, sulfur-coal, and cold-forged silver-steel, yet for "
            "once neither Aulë's gentle sermons nor Melkor's impatient vandalism mars your drafting "
            "table. Standing before the vast leather bellows with bronze calipers and pale chalk, you "
            "trace clean drainage channels, counterweighted ore-hoists, and vaulted blast-flues that "
            "turn ragged goblin-caves into an austere citadel of industry. Then, while laying your "
            "ear against the deep eastern bedrock to sound a fresh iron-seam, you hear a faint, "
            "unmistakable cadence traveling through leagues of granite: steady, rhythmic hammer-blows "
            "ringing far off beneath the Blue Mountains of the east."
        ),
        "options": [
            {
                "text": "Rebuild the smithies on clean Aulëan principles — standardized crucibles, vented air-shafts, and uniform steel temper for every Orc cohort.",
                "reactions": [
                    {
                        "text": "Under your crisp proportions, warped cave-forges become roaring halls of clean blue flame. Where Melkor's Orcs once hacked with jagged slag, your smiths turn out balanced spears and riveted mail by the thousand — proving that disciplined craft conquers far deeper than blind rage.",
                        "next": "enc_052",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.44, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pAule_Craft", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even your own grim overseers marvel at how cleanly the vented shafts clear the suffocating soot. For one quiet season amid molten iron and ringing bronze, you almost forget you serve a fallen throne — until the first stamped stacks of black shields remind you what these smithies arm.",
                        "next": "enc_052",
                        "des": ("FairForm_Terror", 0.40, "Domination_Mercy", -0.38, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("pAule_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "As your deep drainage shafts clear the eastern granite, the distant hammer-rhythm grows sharper and unmistakably familiar — the exact anvil-cadence Aulë once taught his secret stone children. Leaving the finished furnaces humming, you turn eastward to trace those awakening smiths.",
                        "next": "enc_053",
                        "des": ("pAule_Craft", 0.45, "Autonomy_Fealty", 0.38, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pAule_Craft", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch silent mineral-scouts eastward along the deep iron-veins to uncover who strikes stone beneath the distant Blue Mountains.",
                "reactions": [
                    {
                        "text": "Your keenest shadow-surveyors creep beneath starlit ridges until they behold stone doors carved cleanly into the flanks of Ered Luin — the awakened cities of Belegost and Nogrod! Realizing Aulë's Dwarves have risen at last, you hurry east to weigh these rival master-smiths firsthand.",
                        "next": "enc_053",
                        "des": ("Guile_Candor", 0.46, "Craft_Sorcery", 0.42, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "The scouts bring back a single discarded bronze rivet dropped beside a mountain spring — tempered harder than any Sindarin blade. Your eyes gleam in the forge-light: whether as trade-targets or future quarries, Aulë's sturdy children have just altered the whole balance of Beleriand.",
                        "next": "enc_053",
                        "des": ("Autonomy_Fealty", 0.46, "Order_Chaos", 0.36, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Diverting your sharpest mineral-scouts across the eastern hills leaves the main Angband foundries unsupervised long enough for rival Orc-clans to fall into bloody brawls over coal-quotas and spear-steel — forcing you to march straight back into the smoky barracks with heavy iron tallies before fortress discipline unravels completely.",
                        "next": "enc_052",
                        "des": ("Domination_Mercy", 0.44, "Morgoth_Echo", 0.38, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pGothmog_Order", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Temper the master anvils with quiet spirit-binding alloys, testing how cold iron holds a lasting trace of its maker's sovereign will.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.10, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Pouring a thin thread of your own focused fëa into the quenching-oil makes every blade struck upon that anvil sing in muted unison. Long before Ost-in-Edhil is ever dreamed of, you discover that cold metal remembers mastery — and you turn east eager to measure Dwarvish steel against your breakthrough.",
                        "next": "enc_053",
                        "des": ("Ring_Anchor", 0.52, "Craft_Sorcery", 0.44, 0.14, ("Autonomy_Fealty", 0.25, -0.35)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pAule_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "The spirit-tempered blades chill the hands of the Orc-forgers who grip them, curbing their wild snarls into brittle, silent obedience. Carrying six gleaming test-spears upward into the barracks, you prepare to impose your iron ledgers upon the whole unruly garrison.",
                        "next": "enc_052",
                        "des": ("Domination_Mercy", 0.48, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Binding even a spark of spirit into northern ore leaves a faint hollowness behind your ribs — the earliest tuition in the dark economics of anchoring power outside oneself. Resolved to study more resilient vessels, you turn toward the stone-masters stirring in Ered Luin.",
                        "next": "enc_053",
                        "des": ("Morgoth_Echo", 0.42, "Guile_Candor", 0.38, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_050",
        "title": "The Great Journey West — Watching the Eldar Cross Beleriand",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far south of the frost-bound peaks, across the starlit meadows between the Sirion and "
            "the rushing Gelion, the Three Kindreds of the Eldar stream slowly westward beneath "
            "Oromë's blazing horn. Cloaked in pale pine-mist upon a silent ridge, you watch Vanyar, "
            "Noldor, and lingering Teleri cross like rivers of silver lantern-light under Varda's "
            "constellations. Yet not every Elf answers Ulmo's floating isle. In the dim, whispering "
            "glades of Nan Elmoth, Elwë Singollo stands motionless as carved beechwood before a tall, "
            "radiant Maia whose singing voice you knew in the Timeless Halls — Melian! While the Valar "
            "herd half the Firstborn across the Great Sea into complacent bliss, thousands of scattered "
            "Sindar remain behind in the twilight forests — shepherdless, unfortified, and ripe for "
            "whoever claims Middle-earth first."
        ),
        "options": [
            {
                "text": "Hold your northern host wholly unseen, letting Oromë's riders depart while charting every lingering Telerin camp across Beleriand.",
                "reactions": [
                    {
                        "text": "No Orc-horn disturbs the starlit crossing. While Oromë believes the northern dark swept clean, your swift ink-charts record every ford, forest clearing, and coastal haven where the Sindar settle. Patience buys you centuries of unmolested growth — and clear skies for Thuringwethil's silent wings.",
                        "next": "enc_054",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.42, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pManwe_Echo", -0.10),
                            ("p2Aule_Manwe_Sauron", -0.08),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Watching the bright hosts pass unmolested stirs a cool, detached clarity inside your mind: Melkor's frenzied raids at Cuiviénen merely drove the Elves straight into Manwë's arms. By withholding terror now, you lull Beleriand into a quiet confidence far easier to encircle later.",
                        "next": "enc_054",
                        "des": ("FairForm_Terror", 0.44, "Autonomy_Fealty", 0.38, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even while holding your northern banners strictly concealed beneath the mountain snows, you mark how swiftly and silently the lagging Telerin hunters glide through untamed starlit timber — convincing you that lean, dark-minded hound-spirits would track these deep woods far more cleanly than clumsy, squabbling Orc-bands ever could.",
                        "next": "enc_051",
                        "des": ("Craft_Sorcery", -0.40, "Domination_Mercy", 0.38, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pUngoliant_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Loose prowling shadow-beasts along the fringes of the lagging Teleri to test their starlit courage and harvest strays for Angband's kennels.",
                "reactions": [
                    {
                        "text": "Grey-pelted shadows flicker at the edge of the Telerin watch-fires, snapping lone stragglers into the misty pines before Oromë's distant trumpets can wheel back. The raid proves ordinary northern beasts too brittle against Elven bows — spurring your return to Angband to fashion Draugluin's dread lineage.",
                        "next": "enc_051",
                        "des": ("Domination_Mercy", 0.48, "Morgoth_Echo", 0.42, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Your swift probing packs rattle the eastern Telerin rear-guard so sharply beside the silver streams that entire kindreds abandon the open starlit plains for deep mossy river-caves. Studying their frightened footprints in the frost, you return north gathering stray dark-spirits for the frozen western kennels beneath Angband's eaves.",
                        "next": "enc_051",
                        "des": ("FairForm_Terror", -0.45, "Craft_Sorcery", -0.38, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pMelian_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "A piercing silver counter-song suddenly ripples outward from Nan Elmoth's starlit eaves, turning even your fiercest northern shadow-hounds whining back toward the mountain frost. Recognizing Melian's unmistakable Maia cadence across the mist, you withdraw the ground-beasts and summon Thuringwethil's high iron-clawed wings to watch from above the canopy instead.",
                        "next": "enc_054",
                        "des": ("pMelian_Fair", 0.42, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pMelian_Fair", -0.06),
                            ("pMelian_Order", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Walk near the mist-hung river-fords in austere fair raiment to learn the Sindar's tongue, songs, and budding loyalty to Elwë.",
                "reactions": [
                    {
                        "text": "Assuming the tall, luminous mien of an unhurried wanderer of the stars, you sit beside Telerin reed-fires and listen to their liquid Sindarin vowels. None guess the pale listener's true name; you depart carrying every clan-line, coastal myth, and whisper of Thingol's rising realm.",
                        "next": "enc_054",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.44, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pThingol_Guile", -0.08),
                            ("pMelian_Fair", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Hearing the Firstborn sing of sea-foam and silver starlight stirs a fleeting, bitter wonder in your breast — how swift their minds are, how bright their craft could become if guided by one steady sovereign hand rather than left drifting in dim woods!",
                        "next": "enc_054",
                        "des": ("Order_Chaos", 0.46, "pMelian_Order", 0.38, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pMelian_Order", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "A sharp-eyed Sindarin hunter pauses mid-song when the night-wind blows no shadow behind your cloak. Slipping smoothly back into the northern bracken before alarm spreads, you note that Elven senses are far keener than Orcish gossip claims — demanding swifter beasts to counter them.",
                        "next": "enc_051",
                        "des": ("pThingol_Guile", 0.44, "Autonomy_Fealty", 0.36, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pThingol_Guile", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", 0.06),
                            ("Craft_Sorcery", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pause at the twilight edge of Nan Elmoth to measure Melian's woven silence — weighing whether a Maia's love creates a bastion or a tether.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.00, "Guile_Candor", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "pMelian_Fair", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Where nightingales cease and ancient elms lean inward, you feel Melian's serene power anchoring itself into living mortal soil through Elwë's hand. Across the dim glade her starry eyes turn for a half-breath toward your hidden ridge — two Maiar recognizing each other's solitary claim upon Middle-earth.",
                        "next": "enc_054",
                        "des": ("pMelian_Fair", 0.50, "FairForm_Terror", 0.42, 0.14, ("Domination_Mercy", -0.05, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pMelian_Fair", 0.14),
                            ("pMelian_Order", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Melian has chosen to bind her immortal spirit inside a single forest and a single Elven lord. Your calculating gaze registers both the luminous beauty of her choice and its strategic cost: a power rooted in love can defend fiercely, yet can never march north to challenge Angband.",
                        "next": "enc_054",
                        "des": ("Order_Chaos", 0.46, "Guile_Candor", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.12),
                            ("pMelian_Order", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "The pure, untroubled stillness of Nan Elmoth irritates your restless geometric mind like an unanswered chord. Turning sharply northward into the chill mountain air, you resolve to forge guardians of your own whose cold howl can cut straight through Elven enchantment.",
                        "next": "enc_051",
                        "des": ("Morgoth_Echo", 0.44, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pMelian_Fair", -0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_051",
        "title": "Draugluin and the Breeding of the First Werewolves",
        "acceptability": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the frost-rimmed basalt kennels carved deep beneath Angband's western flank, you practice "
            "a darker architecture than Aulë ever named upon his anvil. Before your silver-inscribed circle crouches "
            "Draugluin — eldest and mightiest of the northern timber-wolves, his pale eyes gleaming "
            "with fierce, cornered intelligence. Unlike squabbling Orcs who scatter once the iron whip "
            "turns aside, a dread spirit bound cleanly inside living lupine sinew obeys silent thought "
            "across thirty leagues of starlit fog. The vaulted stone pit smells of iron-salt, cold marrow, "
            "and acrid incantation. One steady stroke of your will can fuse Draugluin's bloodline "
            "into swift, disciplined hunters of Beleriand's marches — yet every houseless phantom "
            "chained inside breathing flesh leaves a darker stain across your own bright spirit."
        ),
        "options": [
            {
                "text": "Bind lean, disciplined shadow-spirits into Draugluin's line with clean geometric wards, shaping fast border-hunters for the Sirion marches.",
                "reactions": [
                    {
                        "text": "No wild frenzy mars your ritual: as the cold silver circle closes, Draugluin rises taller than a warhorse, his silver-grey coat bristling with silent obedience. Dropping his muzzle to your boot, the Sire of Werewolves waits only for your hand to point south toward Thingol's river-forays.",
                        "next": "enc_055",
                        "des": ("Order_Chaos", 0.46, "Domination_Mercy", 0.42, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("pGothmog_Order", 0.08),
                        ],
                    },
                    {
                        "text": "The newly bred pack moves through the basalt corridors in utter, eerie quiet — answering subtle shifts of your gaze without a single snarl. Even Gothmog's scouts edge aside as you release Draugluin's first scouting wedge down the starlit valley of the Sirion.",
                        "next": "enc_055",
                        "des": ("Craft_Sorcery", -0.46, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Yet the moment Draugluin steps onto the frosted outer terrace and tests the far southern breeze, the great wolf emits a low, wary rumble aimed straight toward the eaves of Region — warning you that a strange, shimmering barrier of twilight enchantment is already rising around King Thingol's gathering forest capital.",
                        "next": "enc_056",
                        "des": ("pMelian_Order", 0.44, "Guile_Candor", 0.36, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.08),
                            ("pMelian_Order", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Order_Chaos", 0.08),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Steep Draugluin and his brood deeply in Utumno's dread-chants so their very howl freezes Elvish watch-fires across the western plains.",
                "reactions": [
                    {
                        "text": "When Draugluin throws back his iron-jawed head, the cry that shakes the frozen kennels carries the raw abyssal resonance of Arda Marred. Sending his howling vanguard straight toward the Sirion fords, you earn for the first time the shuddering Sindarin title: Gorthaur, Lord of Werewolves.",
                        "next": "enc_055",
                        "des": ("FairForm_Terror", -0.50, "Morgoth_Echo", 0.44, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pGothmog_Terror", -0.12),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "The terrible chorus carries south along the river-mist until even the wild birds of Neldoreth fall silent. Word reaches Angband that Thingol has summoned Dwarvish stone-wrights and Melian has thickened her twilight veil in direct answer to your howling pack.",
                        "next": "enc_056",
                        "des": ("Domination_Mercy", 0.46, "pMelian_Fair", -0.38, 0.08, ("FairForm_Terror", -0.25, -0.30)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pMelian_Fair", -0.12),
                            ("pThingol_Guile", 0.12),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Pouring naked terror into living beasts drains a sharp edge of your luminous poise, yet Gothmog grins through smoke when he hears the packs baying down the mountain passes — admitting at last that Mairon's sorcery has sharper fangs than he mocked.",
                        "next": "enc_055",
                        "des": ("pGothmog_Terror", -0.44, "p2Melkor_Gothmog_Sauron", 0.38, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pGothmog_Terror", -0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Hammer slender silver-iron collar-sigils linking Draugluin's thoughts directly to your own — an early prototype of distant will-tethering.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.35, "Ring_Anchor", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.15, "Morgoth_Echo", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "When the inscribed collar locks around Draugluin's grey throat, you suddenly see the frost-bound pine-valleys through twin yellow eyes simultaneously! Thrilled by the clean precision of the tether, you steer the great wolf south to test the shimmering perimeter rising around Menegroth.",
                        "next": "enc_056",
                        "des": ("Ring_Anchor", 0.52, "Order_Chaos", 0.40, 0.14, ("Domination_Mercy", 0.20, -0.32)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("pMelian_Order", 0.08),
                        ],
                    },
                    {
                        "text": "The silver-iron links turn twelve wolves into a single twelve-bodied mind sweeping across the northern Sirion. Watching Sindarin sentries reel from flank-strikes coordinated without a single bark, you savor a breakthrough in unified command far older than the Great Rings.",
                        "next": "enc_055",
                        "des": ("Domination_Mercy", 0.48, "Autonomy_Fealty", 0.42, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Your inscribed collar-tether holds with crystalline clarity across twenty starlit leagues until Draugluin brushes the pale outer mist encircling Melian's woods — where a clear silver harmonic snaps the mental link back against your temples like shattered glass, drawing your undivided attention southward toward Doriath's rising stone halls.",
                        "next": "enc_056",
                        "des": ("pMelian_Fair", 0.40, "Craft_Sorcery", 0.38, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pMelian_Order", 0.12),
                            ("Craft_Sorcery", 0.06),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Restrain the dark rite to Draugluin alone as silent kennel-lord, sparing your spirit deeper necromancy while sending swift hounds to scout Doriath.",
                "reactions": [
                    {
                        "text": "Remembering Aulë's ancient abhorrence of twisted, tormented husks, you refuse to bind screaming phantoms indiscriminately into dozens of tortured brutes. Draugluin alone receives your austere mark of sovereign intellect, marshaling swift natural northern wolves with crisp cunning to map Thingol's growing stone-vaults along the dark waters of the Esgalduin.",
                        "next": "enc_056",
                        "des": ("Domination_Mercy", -0.46, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("pMelian_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "Your measured restraint preserves your own luminous Aulëan aura unclouded by deeper necromancy while still forging an unmatched pack of disciplined mountain-trackers. Draugluin respects your cool economy of power, bowing his grey head once before gliding southward along the misty Sirion ridges to probe the Sindar's outer watch-lines.",
                        "next": "enc_055",
                        "des": ("Order_Chaos", 0.46, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Hearing that you halted the dark kennel-breeding after crowning a single great timber-wolf, Gothmog sneers openly across the lower fire-halls that Aulë's fine apprentice still flinches from true blood-sorcery — though the crisp, accurate scouting maps Draugluin brings back from Doriath's starlit borders swiftly silence the Balrog's jeers.",
                        "next": "enc_056",
                        "des": ("pGothmog_Order", 0.42, "p2Gothmog_Melkor_Sauron", 0.38, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGothmog_Order", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_052",
        "title": "The Iron Ledgers — Disciplining the Orc-Legions",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "Without Melkor's shattering presence brooding overhead, the multiplying Orc-clans of "
            "Angband have degenerated into vicious pit-feuds over scrap bronze, spoiled tallow-rations, "
            "and damp lower barracks tunnels. You descend into the smoky muster-galleries carrying "
            "neither burning whip nor jagged mace — only tall iron census-tablets, bronze styluses, "
            "and twelve cold-eyed Maiar overseers bearing calibrated white lantern-staves. Upon the "
            "slick flagstones lie thirty murdered smith-thralls from last night's clan brawl, their "
            "unfinished spearheads scattered in pools of soot and black blood: sheer, repulsive waste! "
            "High along the iron gantry, Gothmog chuckles through swirling ember-smoke that mutual "
            "slaughter sharpens goblin teeth, yet your austere surveyor's gaze sees the stark "
            "mathematical truth: a howling rabble that devours its own armorers will never outlast "
            "the Firstborn beneath the stars, much less hold Beleriand. Tonight the Shadow learns arithmetic."
        ),
        "options": [
            {
                "text": "Impose iron census-tallies, numbered cohorts, and impartial drill — punishing clan brawls with instant, geometric severity.",
                "reactions": [
                    {
                        "text": "Three defiant chieftains are hanged cleanly from the foundry chains before the morning watch turns; by the next star-cycle, ten thousand Orcs march in lockstep cadence by numbered brass token. With your iron logistics secured, you move south to fortify the misty river-approaches of the Pass of Sirion.",
                        "next": "enc_057",
                        "des": ("Order_Chaos", 0.52, "Domination_Mercy", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                    {
                        "text": "Removing senseless cruelty from the barracks while keeping punishment swift and predictable transforms the cowed rabble into cold, reliable builders. Under your precise ration-ledgers, sappers begin hauling dressed basalt down the western pass to anchor your first forward wards.",
                        "next": "enc_057",
                        "des": ("Craft_Sorcery", 0.46, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your newly disciplined iron cohorts prove their worth before the next star-cycle turns, slipping silently across fifty leagues of northern waste on deep reconnaissance and returning with stark, exact reports of Dwarven-carved stone halls rising beside the rushing Esgalduin beneath an impenetrable, silver-tinted twilight haze.",
                        "next": "enc_056",
                        "des": ("Guile_Candor", 0.44, "pMelian_Order", 0.38, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pMelian_Order", 0.10),
                            ("pThingol_Guile", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Redirect the clans' restless malice outward — assigning rival chieftains competing border-patrols along the southern marches near Thingol's woods.",
                "reactions": [
                    {
                        "text": "Rather than wasting blood inside Angband's tunnels, you let rival chieftains compete for iron rations by mapping every clear trail toward the Esgalduin. Within a decade their dispatches confirm astonishing news: Thingol and Melian have raised the Thousand Caves behind a living mist-wall.",
                        "next": "enc_056",
                        "des": ("Guile_Candor", 0.48, "Domination_Mercy", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pThingol_Guile", 0.10),
                            ("pMelian_Order", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog nods in smoky approval as fierce raiding bands spill out of the tunnels instead of rotting over bronze chalk-boards. Yet when the boldest vanguard wanders straight into Melian's bewildering birch-eaves and staggers back babbling, you ride south to inspect her barrier personally.",
                        "next": "enc_056",
                        "des": ("Morgoth_Echo", 0.46, "pGothmog_Order", -0.38, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pGothmog_Order", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("pMelian_Fair", -0.08),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Rivalry over bronze ration-tokens sharpens your western scouts so swiftly that two lean cohorts outflank the northern wilds and secure the misty granite island-narrows along the upper Pass of Sirion — handing you an unmatched forward choke-point waiting to be seeded with silent sorcerous wards.",
                        "next": "enc_057",
                        "des": ("Order_Chaos", 0.44, "Autonomy_Fealty", 0.38, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Erase every tribal clan-mark and issue stamped iron medallions bearing your lone Regent's sigil — binding the entire garrison to Mairon's system.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.00, "Craft_Sorcery", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.20, "pGothmog_Order", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Thirty thousand stamped medallions ring in unison as your standardized cohorts salute the Regent's emblem — not Melkor's jagged crown, not Gothmog's flame, but an immaculate iron compass. Leading the first disciplined pioneer-column south into the Sirion narrows, you begin laying foundations built to outlast Ages.",
                        "next": "enc_057",
                        "des": ("Autonomy_Fealty", 0.52, "Order_Chaos", 0.46, 0.14, ("Ring_Anchor", 0.15, -0.32)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("pMelkor_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Watching the Orc-hosts surrender tribal superstition for uniform discipline unsettles Gothmog more than any fiery threat. While the Balrogs whisper behind closed doors about your growing independence, your iron-stamped pickets seal the entire northern rim of Thingol's forest marches.",
                        "next": "enc_056",
                        "des": ("pGothmog_Order", 0.46, "Guile_Candor", 0.38, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Each stamped iron medallion bears a hair-fine harmonic notch tuned directly to your deep foundry's master-anvil — a quiet, early experiment in collective mental discipline that keeps your Orc-sappers steady and silent as they wade down into the freezing Pass of Sirion to sink your earliest obsidian survey-stones.",
                        "next": "enc_057",
                        "des": ("Ring_Anchor", 0.48, "Craft_Sorcery", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_053",
        "title": "The Awakening of the Dwarves in Belegost and Nogrod",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "pAule_Craft", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far across the starlit plains of East Beleriand, beneath the granite ribs of the Ered "
            "Luin, two proud stone cities have woken from long sleep: Gabilgathol and Tumunzahar, "
            "which the Elves name Belegost and Nogrod. They are the children of Aulë's secret cavern "
            "— broad-shouldered, bearded, clad in linked steel hauberks and grim iron war-masks, "
            "speaking a clipped, stony tongue guarded from all outsiders. Already their laden "
            "caravans wind westward toward Thingol's timber-halls, bartering peerless dragon-proof "
            "mail and broad-bladed axes for river-pearls from the Falas. Watching a torchlit "
            "column cross a mountain bridge from a high basalt ledge, you feel a sudden, piercing "
            "memory of Aulë's tears in that buried vault — and weigh whether these stubborn smiths "
            "shall prove instruments, rivals, or prey."
        ),
        "options": [
            {
                "text": "Walk the eastern mountain passes in a plain smith's cloak to examine Dwarvish steelwork and study their ring-linked armor.",
                "reactions": [
                    {
                        "text": "In a windy caravanserai above the Gelion, you barter unsmelted northern meteor-iron for a single Belegost mail-shirt and axe-head. Their quench-temper rivals your finest Angband blades — yet lacks spirit-binding resonance. Carrying their metallurgical secrets westward, you apply those stone-cutting methods to the Sirion narrows.",
                        "next": "enc_057",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "The sturdy Dwarves accept your quiet silver coins without guessing they bargain with Aulë's greatest fallen apprentice. Studying how stubbornly their granite-hard fëa resists casual mental pressure teaches you a sobering truth you will remember centuries hence when forging the Seven Rings.",
                        "next": "enc_057",
                        "des": ("Ring_Anchor", 0.46, "pAule_Craft", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Overhearing proud Nogrod teamsters boast over campfires of arming King Thingol's forest wardens with gleaming steel broad-swords sharpens your strategic urgency: before Dwarvish mail and battle-axes turn every sleepy Sindarin patrol into an iron shield-wall, you dispatch swift forward columns to test the upper Sirion borders.",
                        "next": "enc_055",
                        "des": ("Domination_Mercy", 0.42, "pThingol_Guile", 0.38, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pThingol_Guile", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Ambush a lone Nogrod supply-train at the Gelion fords with shadow-stalkers to test Dwarvish steel in real starlit combat.",
                "reactions": [
                    {
                        "text": "Your masked Orc-raiders strike in icy fog, yet the bearded merchants lock shields with terrifying stubbornness, cleaving six raiders before retreating in tight formation across the ford. Respecting their iron discipline, you redirect your skirmish-testing against the lighter Sindar along the Sirion.",
                        "next": "enc_055",
                        "des": ("Domination_Mercy", 0.48, "Morgoth_Echo", 0.42, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pAule_Mercy", 0.12),
                            ("pAule_Craft", -0.08),
                        ],
                    },
                    {
                        "text": "The captured pack-mules yield twelve gleaming shirts of linked steel and maps of the Dwarf-road straight into East Beleriand. Bloodied steel in hand, you immediately turn those eastern trails against the unarmored Sindar patrolling the northern Sirion marches.",
                        "next": "enc_055",
                        "des": ("Order_Chaos", 0.44, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", 0.06),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Examining a cloven Nogrod war-mask by cold torchlight after the river-ford skirmish reveals ingeniously layered acoustic baffles and rune-tempered steel joints — priceless Aulëan engineering clues that you carry straight westward across the highlands to reinforce your buried obsidian wards along the misty approaches of Tol Sirion.",
                        "next": "enc_057",
                        "des": ("Craft_Sorcery", 0.44, "Autonomy_Fealty", 0.36, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Meet a Belegost master-smith beneath the stars under an ancient Aulëan forge-sign, exchanging rare northern flux for stone-ward lore.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.00, "Craft_Sorcery", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.20, "pAule_Craft", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "When your long fingers trace Aulë's forgotten three-stroke caliper mark in the dust, the old Belegost master bows in hushed reverence, mistaking you for an unfallen herald of Mahal. Over glowing charcoal you trade pure northern flux for subterranean vault-ward geometry — carrying clean secrets back to Tol Sirion's approaches.",
                        "next": "enc_057",
                        "des": ("Craft_Sorcery", 0.50, "FairForm_Terror", 0.44, 0.14, ("pAule_Craft", 0.35, -0.35)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pAule_Craft", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Speaking once more of alloys, load-arches, and crystal grain with true artisans warms an almost-forgotten chamber of Mairon's soul. Parting courteously before dawn, you vow privately that such gifted hands belong beneath ordered patronage — not squandered on King Thingol's forest vanity.",
                        "next": "enc_057",
                        "des": ("Domination_Mercy", -0.44, "Order_Chaos", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("Order_Chaos", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "From the grey-bearded master-smith's guarded remarks beside the charcoal brazier, you quietly extract an exact reckoning of how many thousand steel-tipped spears Nogrod has contracted to deliver to Thingol by century's close — prompting immediate, methodical border-probing along the upper Sirion before those gleaming caravans arrive.",
                        "next": "enc_055",
                        "des": ("Guile_Candor", 0.46, "pThingol_Guile", 0.38, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pThingol_Guile", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Seed quiet rumors along the Dwarf-roads about Sindarin scorn and hoarded Falas pearls, planting long-burning distrust between Nogrod and Thingol.",
                "reactions": [
                    {
                        "text": "Whispered by hooded salt-peddlers at mountain waystations, your subtle barbs strike straight at both peoples' proudest nerves: Dwarves grow touchier over fair payment, while Elven wardens eye bearded smiths as greedy stone-delvers. With distrust sown behind them, you move to test the Sirion borders.",
                        "next": "enc_055",
                        "des": ("Guile_Candor", 0.50, "pThingol_Guile", 0.42, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pThingol_Guile", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "A well-placed lie costs zero Orc-lives and corrodes alliances across centuries. Watching the first stiff argument break out between a Nogrod factor and a Sindarin toll-captain, you smile faintly — planting the distant seed that will one day drown Menegroth in blood.",
                        "next": "enc_055",
                        "des": ("Autonomy_Fealty", 0.44, "Morgoth_Echo", 0.38, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pMelian_Fair", -0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "While your hooded whisper-agents tangle the eastern Dwarf-roads in bitter toll-disputes and veiled distrust, your own silent engineers slip wholly unmolested down the misty western flank of the Pass of Sirion to anchor your earliest inscribed listening-stones deep within the cold granite shingle of the riverbed.",
                        "next": "enc_057",
                        "des": ("Order_Chaos", 0.44, "Ring_Anchor", 0.36, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_054",
        "title": "Thuringwethil's Wings Over Thingol's Beleriand",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "pMelian_Fair", "Greater Than or Equal To", -0.95),
        "prose": (
            "At the cold midnight watch atop Angband's wind-scoured northern spire, a silhouette "
            "broader than a war-banner blots out Varda's stars. Thuringwethil folds her vast "
            "iron-clawed vampire-wings and lands lightly beside your brazier, her silver-and-soot "
            "voice humming with ancient shadow. For two long Ages she has wheeled silently over "
            "Beleriand — mapping King Thingol's gathering Sindar in Region, Círdan's white-masted "
            "shipyards along the Falas, and every sea-tale drifting eastward from Tol Eressëa. "
            "Tonight she brings twin tidings that tighten the winter air around your spire: Melian "
            "has begun weaving an unseen twilight wall around Thingol's rising stone halls, and "
            "across the Sundering Sea a Noldorin smith named Fëanor has trapped the living light of "
            "Valinor's Two Trees inside three unbreakable jewels."
        ),
        "options": [
            {
                "text": "Send Thuringwethil south over Neldoreth and Region to map every seam of Melian's rising boundary before it closes tight.",
                "reactions": [
                    {
                        "text": "Gliding noiseless above the silver beech-crowns, Thuringwethil traces the exact river-bends where Melian's enchanted mist thickens into a living maze. Her cold sketches reach your desk before dawn — revealing that while armies cannot force Menegroth's woods, the rest of Beleriand lies wide open.",
                        "next": "enc_056",
                        "des": ("Order_Chaos", 0.48, "Guile_Candor", 0.42, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pMelian_Order", 0.12),
                            ("pUngoliant_Anchor", 0.08),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Thuringwethil returns with frost-rime stiffening her wing-tips and dark malice shining in her eyes: Melian's Girdle repelled even her shadow-flight at the Esgalduin's eaves! Intrigued by a fellow Maia's defiant craft, you ride south to inspect Doriath's rising perimeter yourself.",
                        "next": "enc_056",
                        "des": ("pMelian_Fair", 0.44, "Autonomy_Fealty", 0.38, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pMelian_Order", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Even while wheeling silently above King Thingol's pale beech-woods, Thuringwethil stoops upon a lone courier fresh from Círdan's western havens carrying breathless verses praising Fëanor's newly forged Silmarils — turning your austere thoughts urgently westward across the Sundering Sea toward the simmering storms of distant Valinor.",
                        "next": "enc_058",
                        "des": ("pFeanor_Craft", 0.44, "Craft_Sorcery", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pFeanor_Craft", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.08),
                            ("p2Melian_Thingol_Feanor", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch her west to the Havens of Brithombar and Eglarest to harvest every sea-whisper about Fëanor's jewels and Melkor's doom in Aman.",
                "reactions": [
                    {
                        "text": "Perched unseen among the salt-crusted rafters of Eglarest's tide-towers, Thuringwethil drinks in every sailor's whisper from across the sea: Fëanor's Silmarils burn brighter than starfire, and Melkor's three-age sentence in Mandos draws near its close. You brace Angband for a coming tempest.",
                        "next": "enc_058",
                        "des": ("Guile_Candor", 0.50, "pFeanor_Craft", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pFeanor_Craft", 0.12),
                            ("pMelkor_Order", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Learning that a mortal-born Elven smith achieved what not even Aulë's bright workshops attempted — trapping living Tree-light inside flawless silima crystal — jolts your pride like cold lightning. You summon your finest bronze drafting-plates to dissect every rumor pouring out of distant Tirion.",
                        "next": "enc_058",
                        "des": ("Craft_Sorcery", 0.48, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pFeanor_Craft", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pAule_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "On her silent return flight from the salt-spray of the Falas, Thuringwethil shadows a pearl-laden Sindarin embassy marching steadily inland straight toward the rushing Esgalduin — drawing your immediate strategic gaze to the glittering thousand-caved stone realm King Thingol is raising beneath Melian's woven shade.",
                        "next": "enc_056",
                        "des": ("pThingol_Guile", 0.42, "Order_Chaos", 0.38, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pThingol_Guile", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pMelian_Order", 0.08),
                            ("p2Melian_Thingol_Feanor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Bind a woven shadow-thread beneath Thuringwethil's wing-feathers so her night-flight serves as your living far-sight across Beleriand.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.10, "pUngoliant_Anchor", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.45, "Autonomy_Fealty", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Thuringwethil shivers once with dark amusement as your thin filament of shadow-sorcery knits into her pinions. Standing motionless upon Angband's cold roof, you look through her soaring eyes across sea-mist and harbor-lanterns — catching the first dazzling whispers of Tirion's Silmarils directly from the western wind.",
                        "next": "enc_058",
                        "des": ("Ring_Anchor", 0.48, "pUngoliant_Anchor", 0.42, 0.14, ("Guile_Candor", 0.25, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("pUngoliant_Anchor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Through her soaring midnight vision you behold Menegroth's freshly carved beech-doors and the luminous ring of twilight mist encircling all Doriath as cleanly as a bronze map spread upon your table — marking every unguarded eastern river-pass where Thingol's allies and Denethor's Green-elves remain wholly exposed.",
                        "next": "enc_056",
                        "des": ("Order_Chaos", 0.46, "Domination_Mercy", 0.38, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "Binding your own mind so intimately to an ancient vampire-spirit leaves a cold, metallic hunger humming behind your eyes long after Thuringwethil folds her wings — a faint, unsettling premonition of the far vaster spider-darkness already coiling in starless Avathar across the Sundering Waters.",
                        "next": "enc_058",
                        "des": ("Morgoth_Echo", 0.46, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pUngoliant_Anchor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Dismiss Thuringwethil's dark wings and walk alone in luminous fair form to Doriath's starlit eaves, sounding a silent chord of recognition toward Melian.",
                "secret": True,
                "vis": make_metric_gate("FairForm_Terror", 0.20, "pMelian_Fair", 0.20, 0.72, "Guile_Candor", "Greater Than or Equal To", -0.35),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "Morgoth_Echo", "Less Than or Equal To", 0.45),
                "reactions": [
                    {
                        "text": "Leaving cloak, iron, and vampire-shadow behind on the mountain, you step barefoot to the pale birch-rim of Neldoreth in unmarred silver light and strike a clear, solitary interval from the First Theme. The twilight mist parts like quiet silk — drawing you into an unwritten parley between two Maiar who refused to abandon Middle-earth.",
                        "next": "page_secret_04",
                        "des": ("FairForm_Terror", 0.48, "pMelian_Fair", 0.46, 0.16, ("Order_Chaos", 0.20, -0.35)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pMelian_Fair", 0.14),
                            ("pMelian_Order", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Across the starlit Esgalduin, Melian's soft counter-chord answers yours without fear or hatred — only sorrowful clarity. For one suspended breath outside the marching Ages, the mist folds round you both and opens the hidden crucible of what ordered guardianship might have been without Melkor's shadow.",
                        "next": "page_secret_04",
                        "des": ("Order_Chaos", 0.46, "Domination_Mercy", -0.44, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.12),
                            ("pMelian_Fair", 0.12),
                            ("pAule_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "A sharp, salt-laden wind off the western sea snaps the delicate harmonic before Melian's silver veil parts — carrying instead a distant, unmistakable tremor of Fëanor's oath-bound fire across the Sundering Waters and pulling your gaze back toward Tirion's gathering storm.",
                        "next": "enc_058",
                        "des": ("Autonomy_Fealty", 0.44, "pFeanor_Craft", 0.38, -0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_055",
        "title": "Testing the Sindar Borders — Skirmishes Along the Sirion",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "pThingol_Guile", "Greater Than or Equal To", -0.95),
        "prose": (
            "Across the mist-hung shallows of the upper Sirion and the whispering reed-fens of "
            "Aelin-uial, your first disciplined probing columns strike the grey-cloaked march-wardens "
            "of King Thingol. Armed now with steel hauberks and broad curved blades forged by the "
            "Dwarves of Belegost and Nogrod, the Sindar fight with eerie silence beneath Varda's "
            "stars — far deadlier than the startled forest-wanderers Melkor's scouts once harried "
            "beside Cuiviénen. Yet every brief clash along the starlit riverbanks yields priceless "
            "measurements to your waiting chart-table: how swiftly Thingol's silver signal-horns "
            "relay east toward Denethor's green-clad Laiquendi in Ossiriand, how fiercely Draugluin's "
            "wolves rattle their spear-walls, and how cleanly one lone Regent can conduct field war "
            "across Beleriand without Melkor's thunderous hand."
        ),
        "options": [
            {
                "text": "Drive a swift two-pronged pincer eastward across the Gelion, exploiting the wide gap between Thingol's spears and Denethor's lightly armed Laiquendi.",
                "reactions": [
                    {
                        "text": "While your western feint pins Thingol's Dwarf-mailed wardens against the Sirion fords, three ranked Orc-legions slip silently across East Beleriand under frost-fog. By the time Denethor's wooden horns sound along the seven rivers, your iron crescent is already tightening around the slopes of Amon Ereb.",
                        "next": "enc_059",
                        "des": ("Order_Chaos", 0.48, "Domination_Mercy", 0.42, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pThingol_Guile", 0.10),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "The eastern march exposes every flaw in Elvish bordercraft: proud lords dwelling apart behind mist and river instead of beneath one unified banner. Watching your standard-bearers encircle Ossiriand's vanguard, you prepare to deliver the First Battle of Beleriand on ground wholly of your choosing.",
                        "next": "enc_059",
                        "des": ("Autonomy_Fealty", 0.46, "Guile_Candor", 0.38, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pGothmog_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Though your eastern probes crush two outposts cleanly, an unexpected lull falls across the plains as Thingol withdraws behind Melian's shade — leaving you returning to Angband's hushed throne-hall to reckon the weight of three Ages spent ruling alone.",
                        "next": "enc_060",
                        "des": ("pMelkor_Fealty", 0.42, "FairForm_Terror", 0.36, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pThingol_Guile", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Recall your forward columns cleanly into the highland mist, logging every Sindarin patrol cadence before returning to Angband's empty dais.",
                "reactions": [
                    {
                        "text": "Why expend veteran cohorts in premature slaughter when complete maps of Beleriand's fords and patrol watches are already inked in your brass portfolio? Withdrawing without losing a single banner, you return north to Angband's vaulted hall — where three Ages without a master have quietly sharpened your own claim.",
                        "next": "enc_060",
                        "des": ("Order_Chaos", 0.48, "Guile_Candor", 0.44, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your restrained withdrawal leaves Thingol's border-captains uncertain whether the dark bands were a lost remnant or a waking empire. Back inside the quiet iron galleries of Angband, you weigh how effortlessly you govern this citadel without Melkor's chaotic hand.",
                        "next": "enc_060",
                        "des": ("FairForm_Terror", 0.42, "Autonomy_Fealty", 0.42, 0.08, ("Domination_Mercy", 0.05, -0.32)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pThingol_Guile", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Yet your overeager eastern captains forget your order of cold restraint when a green-cloaked hunting band stumbles straight into their foggy bivouac above the river Aros — igniting a widening midnight clash that draws Denethor's light-armed Laiquendi headlong onto the lonely, blood-destined slopes of Amon Ereb.",
                        "next": "enc_059",
                        "des": ("Morgoth_Echo", 0.44, "Domination_Mercy", 0.38, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pGothmog_Order", -0.08),
                            ("Order_Chaos", -0.06),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash Draugluin's pack and iron-clad Orc-archers in synchronized starlit raids to shatter the Sindar's outer watch-camps before their alliances harden.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("pGothmog_Order", "Greater Than or Equal To", -0.35, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Black-fletched Orc-arrows rain out of the starlit river-haze in crisp, metered volley-intervals while Draugluin's howling wolves tear clean through the staggered flank-pickets. Driven southward in bloody disorder, Thingol's shattered eastern scouts summon Denethor's nimble Green-elves straight into your closing iron crescent below the crest of Amon Ereb.",
                        "next": "enc_059",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.42, 0.14),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Terror", -0.10),
                            ("pThingol_Guile", 0.12),
                        ],
                    },
                    {
                        "text": "The clockwork devastation along the river proves how terrifying Aulëan discipline becomes when wedded to Utumno's beasts. Even Gothmog's heralds return wide-eyed to Angband, reporting that no captain of Melkor ever bled the Elves with such chilling economy.",
                        "next": "enc_060",
                        "des": ("Order_Chaos", 0.46, "p2Melkor_Gothmog_Sauron", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Dark blood steams across the frosted river-reeds as King Thingol's hard-pressed march-wardens fall back stubbornly behind interlocked Dwarvish shield-walls — forcing the Lord of Doriath to send urgent silver horns east of the Sirion summoning Denethor's kindred to meet your advancing iron vanguard in open starlit battle.",
                        "next": "enc_059",
                        "des": ("FairForm_Terror", -0.46, "Craft_Sorcery", -0.36, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pMelian_Fair", -0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_056",
        "title": "Menegroth Rises Beneath the Girdle of Melian",
        "acceptability": make_gate_and("pMelian_Order", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Beside the plunging waters of the Esgalduin, King Thingol and the hired master-masons "
            "of Belegost have hollowed out Menegroth — the Thousand Caves — where stone pillars "
            "branch into carved beech-boughs, crystal lamps burn beneath vaulted domes, and silver "
            "fountains chime through labyrinthine galleries. Yet it is not granite masonry that halts "
            "your border-captains at the forest's pale rim. Around all Neldoreth and Region, Melian "
            "has woven an invisible maze of twilight bewilderment: Orc-bands wander in blind circles "
            "until exhaustion drops them, and even Draugluin's fiercest wolves whimper and slink back "
            "from the silent birch-line. Standing alone upon a starlit hill beyond her eaves, you "
            "measure a fellow Maia's masterpiece — a sovereign boundary raised wholly from song and "
            "patient will without a single iron spike."
        ),
        "options": [
            {
                "text": "Respect the unbroken geometry of Melian's Girdle and swing your iron legions cleanly around Doriath's eastern flank toward Ossiriand.",
                "reactions": [
                    {
                        "text": "Only a fool hammers his fist against a Maia's perfected ward when unguarded plains lie twenty leagues east. Leaving small watch-posts to bottle Thingol inside his enchanted cage, you wheel your disciplined regiments across the Aros straight toward Denethor's exposed forest-elves.",
                        "next": "enc_059",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelian_Order", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "By calmly turning Doriath's impregnable twilight shield into a self-imposed woodland prison, you strip all East Beleriand of Melian's guarding enchantment without spending a single iron cohort. King Thingol watches grimly from his carved caves as your disciplined black standards swing unhindered across the Aros toward Amon Ereb.",
                        "next": "enc_059",
                        "des": ("Guile_Candor", 0.46, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelian_Order", 0.08),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Yet even as your disciplined columns wheel eastward across the frosted river-meadows, a shudder colder than any winter gale ripples down from the northwest sea — warning your sharp senses that darker powers beyond Beleriand have just shattered the long peace of Aman.",
                        "next": "enc_061",
                        "des": ("Morgoth_Echo", 0.44, "pUngoliant_Anchor", 0.36, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pUngoliant_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelian_Fair", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Study the silent harmonic lattice of Melian's Girdle from the outer ridge, dissecting how one Maia anchors a whole realm in living air.",
                "reactions": [
                    {
                        "text": "Sitting still as carved porphyry through three starlit nights, you map the subtle phase-shifts of Melian's boundary-song. She pours no brute violence into the trees — she binds space itself to a single quiet center. The realization shakes your craft to its roots just as the far western sky abruptly darkens over Avathar.",
                        "next": "enc_061",
                        "des": ("Craft_Sorcery", 0.48, "Ring_Anchor", 0.44, 0.12, ("pMelian_Order", 0.25, -0.32)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pMelian_Order", 0.14),
                            ("pMelian_Fair", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Watching Melian shelter an entire woodland kingdom with pure proportion wakes a keen, austere respect in Mairon's breast — and an even sharper jealousy. Before your notebooks close, a freezing shockwave off the western sea blots out the distant glow of Valinor.",
                        "next": "enc_061",
                        "des": ("FairForm_Terror", 0.44, "pMelian_Fair", 0.42, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("pMelian_Fair", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your patient harmonic measurements expose one stark geographic fault-line: Melian's enchanted Girdle halts cleanly along the shining curve of the Aros river-bank, leaving King Thingol's eastern kin utterly exposed beneath bare stars. Folding your silver-chalk diagrams neatly into your coat, you order the iron assault toward Denethor's green hills.",
                        "next": "enc_059",
                        "des": ("Order_Chaos", 0.44, "Domination_Mercy", 0.38, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pThingol_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hurl a wedge of terror-chanting wolves and shadow-phantoms straight against the silver birch-line to test whether dread cracks Melian's ward.",
                "vis": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.35, "Craft_Sorcery", "Less Than or Equal To", 0.40),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Your howling pack slams into the twilight mist like iron breakers on bright glass — and rebounds in blinding silver sparks as Melian's unseen choir turns their own terror back upon their throats! Stung yet wiser, you pivot the enraged vanguard eastward to break Denethor upon Amon Ereb.",
                        "next": "enc_059",
                        "des": ("Morgoth_Echo", 0.48, "FairForm_Terror", -0.44, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pMelian_Fair", -0.14),
                            ("Craft_Sorcery", -0.10),
                        ],
                    },
                    {
                        "text": "The clash of two Maia wills shakes dead leaves across ten leagues of Doriath before Melian's quiet melody seals the breach tighter than adamant. Even in stalemate, the dark shockwave resonates weirdly with a far vaster eclipse suddenly swelling across the western sea.",
                        "next": "enc_061",
                        "des": ("Domination_Mercy", 0.46, "pMelian_Fair", -0.42, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pMelian_Fair", -0.12),
                            ("pMelian_Order", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pUngoliant_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Though your howling shadow-phantoms shatter harmlessly against the silver threshold of Melian's Girdle itself, the sheer freezing dread of your assault flushes Thingol's outer border-levies out from beneath the protective trees in fractured haste — opening the unwarded eastern river-approaches straight before your advancing columns of iron-mailed Orc-spears.",
                        "next": "enc_059",
                        "des": ("Order_Chaos", 0.40, "Craft_Sorcery", -0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pThingol_Guile", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send veiled whisper-couriers along the Dwarf-roads outside the Girdle to poison Thingol's pride against both Belegost's smiths and the distant Noldor.",
                "reactions": [
                    {
                        "text": "No wall of mist stops a clever rumor carried inside a merchant's mouth. Your silver-tongued spies whisper of haughty Noldorin princes hoarding jewels across the sea and Dwarvish artisans coveting Menegroth's vaults — quietly turning Thingol's proud sanctuary inward even as the western horizon turns ink-black.",
                        "next": "enc_061",
                        "des": ("Guile_Candor", 0.52, "p2Melian_Thingol_Feanor", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pThingol_Guile", 0.12),
                            ("p2Melian_Thingol_Feanor", 0.14),
                            ("FairForm_Terror", 0.08),
                            ("pMelian_Fair", -0.06),
                        ],
                    },
                    {
                        "text": "Stung by your whispered poison, King Thingol bars his carved river-gates earlier each winter and quarrels stiffly with Belegost's proud smith-factors over pearl-wages — leaving the open eastern meadows beyond Doriath tragically slow to answer when your ranked iron legions suddenly sweep down upon Denethor's lonely green hill.",
                        "next": "enc_059",
                        "des": ("pThingol_Guile", 0.46, "Domination_Mercy", 0.38, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pThingol_Guile", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("p2Melian_Thingol_Feanor", 0.10),
                        ],
                    },
                    {
                        "text": "Even Melian's far-seeing mind catches the faint, cold acid of malice seeping along the mountain trade-roads outside her borders, yet before she can trace the masked whisperer back toward Angband, a dreadful silence drops across the western waters as devouring Unlight suddenly swallows the Two Trees of Valinor.",
                        "next": "enc_061",
                        "des": ("Autonomy_Fealty", 0.44, "pMelian_Order", 0.38, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelian_Order", 0.08),
                            ("pUngoliant_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_057",
        "title": "Forging the First Sorcerous Wards of Tol Sirion's Approaches",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Craft_Sorcery", "Greater Than or Equal To", -0.95),
        "prose": (
            "Where the cold Pass of Sirion narrows between the western Shadowy Mountains and the "
            "pine-clad heights of Dorthonion, pale river-fogs curl around a stark granite eyot set "
            "dead center in the rushing stream. Centuries hence, a Noldorin king will raise white "
            "Minas Tirith upon this rock — and after him, your own dread tower of Tol-in-Gaurhoth "
            "shall crown it. Tonight, beneath Varda's ancient stars, no Elf yet guards these misty "
            "narrows. You wade through ankle-deep shingle carrying inscribed obsidian plinths and "
            "silver-iron tuning pins forged in Angband's deepest vaults. Whoever commands this "
            "choke-point holds the master sluice-gate between northern wastes and southern Beleriand "
            "— and you decide what unseen lock to bury deep inside the river's living bones."
        ),
        "options": [
            {
                "text": "Sink crisp Aulëan surveyor-beacons and acoustic iron pins beneath the shingle to monitor every footstep down the Pass of Sirion.",
                "reactions": [
                    {
                        "text": "Each buried iron pin locks cleanly into the bedrock fault-line, humming softly back to Angband's listening-vaults whenever hoof or sandal crosses the ford. Pleased by a masterwork of silent engineering that uses zero messy cruelty, you return north to your quiet throne-hall after three Ages of solitary stewardship.",
                        "next": "enc_060",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.44, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pAule_Craft", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Your buried network turns the entire river-pass into an extension of your own calm mind — proof that sovereign architecture outlives loud invasions. Riding back toward Angband's iron gates, you feel the growing weight of an empire built strictly by Mairon's compass.",
                        "next": "enc_060",
                        "des": ("Autonomy_Fealty", 0.46, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "The exact heartbeat your final calibrated iron pin locks into the granite riverbed, its clear acoustic hum shivers wildly beneath a freezing tectonic shockwave sweeping eastward across the Sundering Sea — warning your attuned senses instantly that ravenous Unlight has just fallen over the Two Trees of Valinor.",
                        "next": "enc_061",
                        "des": ("pUngoliant_Anchor", 0.42, "Morgoth_Echo", 0.38, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pUngoliant_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave chilling sorcerous mist-wards into the river-stones so any hostile marcher feels creeping dread whenever northern clouds gather.",
                "reactions": [
                    {
                        "text": "As your cold incantation seals the submerged obsidian monoliths, the white mist over the eyot curdles grey and silent; even river-birds swerve wide of the narrows. Just as the ward snaps shut, a vast, devouring chill sweeps down from the far western horizon — answering your shadow with Unlight over Avathar.",
                        "next": "enc_061",
                        "des": ("Craft_Sorcery", -0.48, "Morgoth_Echo", 0.44, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "The sunken curse clings permanently to the granite narrows, laying down the earliest dark foundation upon which Tol-in-Gaurhoth will stand ages hence. Looking up from the freezing stream, you suddenly see the pale western sky gutter out behind an oncoming wall of pitch-black frost.",
                        "next": "enc_061",
                        "des": ("FairForm_Terror", -0.46, "Domination_Mercy", 0.40, 0.08, ("Morgoth_Echo", 0.25, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("pGothmog_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Testing your cold river-ward against wandering mountain stags and prowling northern cats confirms how effortlessly anchored sorcery hollows out living courage without expending a single Orc-spear — drawing you northward back to Angband's empty obsidian dais quietly convinced that your own disciplined shadow now rivals chained Melkor's.",
                        "next": "enc_060",
                        "des": ("Autonomy_Fealty", 0.44, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pour a measured spark of your own sovereign fëa into a concealed keystone beneath the eyot — testing whether anchored spirit outlives Ages.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.15, "Guile_Candor", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "A sharp silver-amber pulse leaves your palms and sinks straight into the dark keystone beneath the Sirion's current. Instantly the entire valley hums in serene obedience to your unspoken will — a breathtaking rehearsal for Mount Doom's master-band! Returning to Angband's quiet dais, you feel sovereignty burning in your own veins.",
                        "next": "enc_060",
                        "des": ("Ring_Anchor", 0.54, "Autonomy_Fealty", 0.44, 0.14, ("Order_Chaos", 0.25, -0.35)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pMelkor_Fealty", 0.12),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The bound keystone vibrates against your heartbeat even twenty leagues north — and when the distant Two Trees are suddenly slain across the sea, that anchored stone warns you a full hour before any scout sees the blackened clouds rolling off Avathar.",
                        "next": "enc_061",
                        "des": ("Ring_Anchor", 0.48, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.10),
                            ("pUngoliant_Anchor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Anchoring even a slender sliver of immortal Maia spirit inside cold granite river-stone teaches you a deep, sobering law of sub-creation: whatever material vessel holds your poured essence multiplies your sovereign reach across leagues, yet binds your own enduring fate inseparably to the crafted stone that guards it.",
                        "next": "enc_060",
                        "des": ("Craft_Sorcery", 0.44, "Domination_Mercy", -0.36, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_058",
        "title": "Whispers of the Silmarils Born in Distant Tirion",
        "acceptability": make_gate_and("pFeanor_Craft", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "From salt-crusted spies crouching beneath Círdan's western wharves, electrifying news "
            "reaches your starlit study deep inside Angband. Across the Sundering Seas, in white "
            "Tirion upon green Túna, Fëanor son of Finwë — greatest craftsman ever born of the "
            "Children — has forged three living jewels of crystal silima holding the blended, "
            "unmarred light of Laurelin and Telperion: the Silmarils! Yet a second, far darker "
            "whisper rides upon the same sea-wind: Melkor's Three Ages of captivity in Mandos have "
            "expired, and Manwë's boundless mercy has loosed the Black Enemy on parole to walk free "
            "through the gilded streets of Valinor! Setting down your bronze stylus upon the "
            "regency ledgers, you hear the entire First Age groaning toward its breaking-point."
        ),
        "options": [
            {
                "text": "Study Fëanor's feat with keen Aulëan curiosity — dissecting how an Elven smith imprisoned living Valarin light inside finite crystal.",
                "reactions": [
                    {
                        "text": "Three gems whose radiance endures even in the darkest void! Spreading parchment across your lamp-lit table, you sketch crystalline refraction-angles until dawn. Fëanor trapped passive beauty inside silima; your own sovereign mind already sees how hammered gold might trap active will instead — drawing you back to your solitary throne.",
                        "next": "enc_060",
                        "des": ("Craft_Sorcery", 0.52, "pFeanor_Craft", 0.44, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pFeanor_Craft", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "A genuine spark of Aulëan admiration cuts through your northern coldness: the Children of Ilúvatar are no mere clay puppets, but makers whose pride can rival Maiar themselves! Measuring your own three Ages of regency against Fëanor's fiery genius, you ascend to the empty dais.",
                        "next": "enc_060",
                        "des": ("FairForm_Terror", 0.44, "Domination_Mercy", -0.38, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pFeanor_Craft", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("pAule_Craft", 0.10),
                        ],
                    },
                    {
                        "text": "Yet you know Melkor's devouring heart too well to think those three jewels will remain uncoveted for long. Hardly have your crystalline diagrams dried when a freezing eclipse rises above the western ocean, swallowing the far glow of Aman.",
                        "next": "enc_061",
                        "des": ("Morgoth_Echo", 0.44, "pMelkor_Order", 0.38, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("pMelkor_Order", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Focus ruthlessly on Melkor's pardon in Valinor — alerting Angband's high watches for the catastrophe certain to erupt when his envy meets Fëanor's hoard.",
                "reactions": [
                    {
                        "text": "Manwë actually pardoned Melkor! A dry, chilling laugh escapes your throat inside the quiet chamber. The Elder King understands malice no better than a sheep understands frost. Ordering every western watch-spire doubled, you are already standing upon the parapet when the sky turns ink-black over Avathar.",
                        "next": "enc_061",
                        "des": ("Guile_Candor", 0.48, "pManwe_Echo", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pManwe_Echo", 0.10),
                            ("p2Aule_Manwe_Sauron", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Knowing Melkor cannot walk beside the Two Trees and the Silmarils without plotting ruin, you quietly verify the bolts of Angband's outer gates and test Gothmog's readiness — just in time to catch the first seismic tremor rolling eastward from ruined Valinor.",
                        "next": "enc_061",
                        "des": ("Morgoth_Echo", 0.46, "pMelkor_Fealty", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.10),
                            ("Order_Chaos", 0.10),
                            ("pGothmog_Order", 0.08),
                            ("pUngoliant_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Bracing Angband's outer gates for Melkor's possible escape forces a stark, uncomfortable reckoning inside your quiet study first: after three full Ages raising smithies, legions, and wards by your own sole hand, will you truly bow your silver-crowned neck again to the reckless master who let Tulkas chain him?",
                        "next": "enc_060",
                        "des": ("Autonomy_Fealty", 0.48, "Order_Chaos", 0.38, 0.04, ("pMelkor_Fealty", 0.15, -0.32)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Draft your own private blueprint for crafted vessels that surpass Fëanor's bright baubles — rings designed to harmonize living wills rather than hoard starlight.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.05, "Ring_Anchor", "Greater Than or Equal To", -0.20),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "By pale mineral-oil lamplight, your stylus traces three concentric golden circles nested inside a single master-axis — the earliest silent diagram of the Rings of Power! Fëanor's jewels only dazzle eyes; your design will govern empires. Locking the bronze sheet inside your vault, you stride toward the empty throne.",
                        "next": "enc_060",
                        "des": ("Ring_Anchor", 0.54, "Craft_Sorcery", 0.44, 0.14, ("Autonomy_Fealty", 0.30, -0.35)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pFeanor_Craft", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The sheer elegance of your hidden design convinces you that Melkor's crude wars are already obsolete — yet before the ink dries, an abyssal cold drops across the western stars, heralding the Dark Lord's desperate flight back toward Middle-earth.",
                        "next": "enc_061",
                        "des": ("Order_Chaos", 0.46, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Measuring your austere geometric circles against sailors' breathless hymns to Fëanor's blazing silima jewels leaves a sharp, incandescent sting in your Aulëan smith's pride — sealing a quiet private vow that one bright Age hence, the proudest princes of the Noldor themselves shall beg to learn craft beside your anvil.",
                        "next": "enc_060",
                        "des": ("pFeanor_Craft", 0.46, "FairForm_Terror", 0.38, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pFeanor_Craft", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Release masked Falas rumors eastward into Doriath, contrasting Fëanor's haughty Noldorin glory with Thingol's ancient claim over Beleriand.",
                "reactions": [
                    {
                        "text": "Even before a single Noldorin keel ever touches the eastern shores, your quiet harbor-gossip plants cold suspicion inside Menegroth's proud court: should Finwë's fiery sons ever return from Aman, Thingol will greet them as rivals rather than kin — a fracture already ripening as the western sky goes dark.",
                        "next": "enc_061",
                        "des": ("Guile_Candor", 0.50, "p2Melian_Thingol_Feanor", 0.42, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Melian_Thingol_Feanor", 0.14),
                            ("pThingol_Guile", 0.10),
                            ("pFeanor_Craft", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Playing unseen strings across an entire ocean fills you with crisp, sovereign detachment. Returning to Angband's empty iron seat, you wonder what use a bellowing master in Mandos could ever be to a strategist who shapes Ages with whispered words.",
                        "next": "enc_060",
                        "des": ("Autonomy_Fealty", 0.46, "Guile_Candor", 0.42, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pThingol_Guile", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pMelian_Fair", -0.06),
                        ],
                    },
                    {
                        "text": "While your hooded coastal agents deftly fan old kin-jealousies between Sindarin shipwrights and distant Noldorin princes along the Falas, Círdan's white harbour-towers suddenly clang with frantic iron alarm-bells — not for marching armies, but for an unnatural, star-eating night sweeping steadily eastward from Avathar across the Sundering Sea.",
                        "next": "enc_061",
                        "des": ("Morgoth_Echo", 0.42, "pUngoliant_Anchor", 0.38, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("p2Melian_Thingol_Feanor", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_059",
        "title": "The First Battle of Beleriand — Denethor Falls on Amon Ereb",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "Beneath the keen silver stars of East Beleriand, three Ages of quiet preparation break "
            "at last in clashing iron. Your eastern host — ranked Orc-legions clad in Angband's "
            "newly smelted black mail, flanked by Draugluin's silent wolf-packs — sweeps down the "
            "meadows between the Aros and the Gelion. Upon the lonely green crown of Amon Ereb, "
            "Denethor Lord of the Laiquendi stands encircled by iron shields, his forest-folk armed "
            "only with yew bows and unarmored birch-spears while King Thingol's heavy Dwarf-mailed "
            "Sindar race north from Region too late to break your ring. As Denethor falls beneath a "
            "whistling hail of black-fletched shafts, a bitter triumph rises in the smoke — yet "
            "Thingol's furious counter-charge is already slamming into your southern flank, and "
            "Dwarven axes gleam along the eastern foothills."
        ),
        "options": [
            {
                "text": "Sound the iron recall horns once Denethor falls, executing a crisp fighting withdrawal northward to preserve your veteran cohorts intact.",
                "reactions": [
                    {
                        "text": "Your brass horns cut cleanly above the battle-din; rank by rank, your black-shielded companies disengage in textbook echelon before Thingol's wrathful Sindar and the Dwarves of Ered Luin can close the trap. Ossiriand is shattered forever, your legions survive unbroken, and you march home to open Angband's gates for coming thunder.",
                        "next": "enc_062",
                        "des": ("Order_Chaos", 0.52, "Autonomy_Fealty", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Order", 0.12),
                            ("pThingol_Guile", 0.10),
                        ],
                    },
                    {
                        "text": "Even Thingol's grim captains halt at the edge of the smoking plain, startled by how cleanly northern Orcs withdrew under disciplined command instead of routing in panic. Returning to Angband's iron bastion, you find the great gates already trembling with news of Melkor's imminent return.",
                        "next": "enc_062",
                        "des": ("Guile_Candor", 0.44, "pMelkor_Order", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pMelkor_Order", 0.12),
                            ("pGothmog_Order", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Halfway up the frost-bitten northern highlands, your disciplined retreating vanguard halts dead in its iron tracks as the bright western constellations abruptly wink out behind a towering, pitch-black cloud rolling swiftly eastward from Avathar — pulling your sharp gaze away from Beleriand straight toward the stricken ocean.",
                        "next": "enc_061",
                        "des": ("Morgoth_Echo", 0.44, "pUngoliant_Anchor", 0.38, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the smoking ridge of Amon Ereb to gauge Thingol's Dwarf-mailed Sindar and measure the full martial weight of Beleriand's alliance.",
                "reactions": [
                    {
                        "text": "Standing coolly amid singing arrows, you watch Belegost axes and Thingol's ash-spears crush your eastern rear-guard — paying three cohorts of Orcs to learn every formation, signal-call, and armor seam of your enemies. Then a monstrous tremor splits the western night sky, calling you north toward Avathar's gathering Unlight.",
                        "next": "enc_061",
                        "des": ("Order_Chaos", 0.46, "Craft_Sorcery", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pThingol_Guile", 0.12),
                            ("pAule_Craft", 0.08),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Watching proud Elves weep over Denethor's broken banner before their grim counter-assault drives you off the hill stirs neither pity nor rage — only clinical certainty that Beleriand's lords will never yield except to overwhelming shadow. Far westward, the darkening horizon seems to echo that verdict.",
                        "next": "enc_061",
                        "des": ("Domination_Mercy", 0.46, "Morgoth_Echo", 0.40, 0.08, ("FairForm_Terror", -0.15, -0.30)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pMelian_Fair", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Though fierce Dwarven axe-men from Mount Dolmed cut down your ragged stragglers along the misty eastern foothills, the unbroken core of your iron-stamped host punches cleanly across the northern plain — marching beneath Angband's towering doors just as Gothmog's deep war-horns announce Melkor's fiery return from Valinor.",
                        "next": "enc_062",
                        "des": ("pGothmog_Order", 0.44, "Autonomy_Fealty", 0.38, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pGothmog_Order", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("p2Gothmog_Melkor_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Drive Draugluin's wolves and your iron vanguard straight into the broken Green-elves without quarter, carving Gorthaur's terror into Beleriand's memory.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.10, "FairForm_Terror", "Less Than or Equal To", 0.30),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.15, "Order_Chaos", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "No mercy touches the slopes of Amon Ereb. Your howling pack scatters the surviving Laiquendi so thoroughly that Ossiriand vows never to march openly to war again! Blood-streaked and feared from coast to mountains, you return north to Angband's iron gates as the true scourge of Middle-earth.",
                        "next": "enc_062",
                        "des": ("Domination_Mercy", 0.52, "FairForm_Terror", -0.46, 0.14),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("pGothmog_Terror", -0.12),
                            ("pMelian_Fair", -0.12),
                            ("pAule_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "Your ruthless slaughter atop Amon Ereb buys lasting terror across East Beleriand, yet leaves your overextended wolf-vanguard bleeding heavily when King Thingol's armored Sindar slam into your flank — forcing a grim midnight retreat across frozen moors beneath a western sky suddenly turning pitch-black over ruined Avathar.",
                        "next": "enc_061",
                        "des": ("Morgoth_Echo", 0.48, "Order_Chaos", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Order_Chaos", -0.08),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pThingol_Guile", 0.12),
                        ],
                    },
                    {
                        "text": "Even Gothmog's smoke-wreathed heralds strike their bronze breastplates in fierce salute before your blood-crusted standard as you march across the freezing expanse of Ard-galen back to Angband's towering doors — recognizing at last that Aulë's once-luminous pupil has forged an iron terror entirely his own.",
                        "next": "enc_062",
                        "des": ("p2Melkor_Gothmog_Sauron", 0.46, "Autonomy_Fealty", 0.38, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pGothmog_Terror", -0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_060",
        "title": "Three Ages Without a Master — Temptation of the Sovereign Throne",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "pMelkor_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Three full Ages of the Stars have wheeled above the silent crags of the Iron Mountains "
            "since Tulkas dragged Melkor westward in the chain Angainor. Stand now in the vast, "
            "torchlit basalt hall you raised from drowned ruin and take the true measure of your "
            "work: forty flooded shafts drained clean, deep smithies humming in Aulëan cadence, "
            "disciplined Orc-legions marching by stamped iron tallies, Draugluin's kennels obeying "
            "your whistle, and even Gothmog's Balrogs held neatly behind bronze seals. Not once in "
            "three thousand years did Melkor lay one stone, temper one spear, or tally one ration "
            "here. Before you rises the empty obsidian dais where your chained master once sat — "
            "and a cool, piercing clarity fills the chamber: why ever surrender this ordered kingdom "
            "back to a lord whose sole instinct is to burn?"
        ),
        "options": [
            {
                "text": "Ascend the cold obsidian dais for one solitary watch, claiming the Regency as your own creation while keeping the crown poised for Melkor's uncertain fate.",
                "reactions": [
                    {
                        "text": "Your palm rests lightly upon the freezing basalt armrest without flinching. From this height, every shaft, forge, and border-trail in Angband aligns like spokes around your private will. You do not cast Melkor's banner down yet — yet when the great iron gates groan open at last, you will greet him as an architect, never a beaten thrall.",
                        "next": "enc_062",
                        "des": ("Autonomy_Fealty", 0.52, "Order_Chaos", 0.44, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Seated in silence where the First Dark Lord once raged, you feel how effortlessly pure proportion outweighs raw thunder. When distant horns suddenly roar across the northern ice heralding Melkor's flight from Valinor, you rise composed and unhurried to ready the iron doors.",
                        "next": "enc_062",
                        "des": ("Order_Chaos", 0.48, "FairForm_Terror", 0.38, 0.08, ("Autonomy_Fealty", 0.35, -0.32)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pMelkor_Order", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Gothmog's towering shadow pauses motionless beneath the far basalt archway and beholds you seated in cool, unhurried stillness upon Melkor's own black throne — storing that single unmistakable image like white-hot coals inside his jealous memory even as urgent war-horns erupt from the outer iron gate.",
                        "next": "enc_062",
                        "des": ("pGothmog_Order", 0.44, "p2Gothmog_Melkor_Sauron", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pGothmog_Order", 0.12),
                            ("p2Gothmog_Melkor_Sauron", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Step down cleanly from the dais and seal your regency ledgers in Melkor's name — judging his raw power still indispensable against the Valar.",
                "reactions": [
                    {
                        "text": "Pride without proportion is merely another form of chaos. You know the sheer abyssal weight of Manwë's host; no lone Maia can yet break fourteen Valar unaided. Bowing once to the empty obsidian seat, you lock your spotless iron tallies and stride forth to prepare the gates for your master's return.",
                        "next": "enc_062",
                        "des": ("Autonomy_Fealty", -0.46, "pMelkor_Fealty", -0.42, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Autonomy_Fealty", -0.10),
                            ("pMelkor_Fealty", -0.12),
                            ("pMelkor_Order", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Even as you step down cleanly and leave the cold basalt throne untouched in spotless outward fealty, a thin, quiet smile curves beneath your silver composure: Melkor may wear the jagged iron crown, yet every roaring smithy, wolf-kennel, and watch-chain across Angband responds solely to Mairon's inked tallies.",
                        "next": "enc_062",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pMelkor_Fealty", -0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                    {
                        "text": "Your disciplined public restraint silences every whispered accusation brewing inside the deep Balrog fire-halls; when the frozen northwestern sky suddenly splits beneath Melkor's distant cry of agony from Lammoth, even proud Gothmog falls squarely behind your crisp deployment orders as the great iron doors groan open.",
                        "next": "enc_062",
                        "des": ("Morgoth_Echo", 0.44, "pGothmog_Order", -0.36, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pGothmog_Order", -0.08),
                            ("pMelkor_Fealty", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Lock private iron vaults, loyalist forge-keys, and hidden ring-craft notebooks behind your personal cipher — carving a secret empire inside Melkor's own stronghold.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", -0.05),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.20, "pMelkor_Fealty", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Behind false porphyry masonry beneath the seventh crucible, you seal your private alloy-tables, loyalist cohort tallies, and silent blueprints for sovereign rings. Let Melkor thunder back across the ice and spend himself against Elves and Valar alike; when his ruin finishes, your hidden empire will rise untouched.",
                        "next": "enc_062",
                        "des": ("Autonomy_Fealty", 0.52, "Guile_Candor", 0.46, 0.14, ("Ring_Anchor", 0.25, -0.35)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Your hidden basalt cipher leaves every public bronze ledger spotless for Melkor's jealous inspection while reserving Angband's cleanest metallurgical alloys and ring-craft notebooks strictly to yourself — allowing you to stride smoothly toward the opening iron doors with two distinct crowns balanced effortlessly inside your quiet mind.",
                        "next": "enc_062",
                        "des": ("Craft_Sorcery", 0.46, "Ring_Anchor", 0.42, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("p2Gothmog_Melkor_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Sealing your deepest sovereign loyalty cleanly away from both Manwë's gentle stars and Melkor's blind fury leaves an austere, crystalline solitude humming behind your ribs — the unmistakable birth of the solitary Dark Lord who will one day outlast Morgoth's ruin and reshape Middle-earth alone.",
                        "next": "enc_062",
                        "des": ("Domination_Mercy", 0.44, "Autonomy_Fealty", 0.42, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Walk out onto the starlit northern balcony remembering Aulë's unmarred craft — briefly tempted to cast off the Iron Hell and govern Middle-earth in open, luminous law.",
                "reactions": [
                    {
                        "text": "Under Varda's silver stars, the sulfur stench of Angband briefly turns sickening. You picture clean white roads across Beleriand, Sindar and Dwarves united in serene craftsmanship without whip or werewolf — until a sudden, howling pillar of Balrog fire erupts across the ice, announcing that Melkor has returned to reclaim his servant.",
                        "next": "enc_062",
                        "des": ("Domination_Mercy", -0.48, "FairForm_Terror", 0.44, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("FairForm_Terror", 0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("pMelian_Fair", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "For ten quiet heartbeats Mairon stands almost wholly unshadowed upon the frosted ledge, weighing open surrender to ordered mercy against three Ages of iron work. Then the northern horns blow Melkor's dark homecoming — and you turn slowly back toward the gates carrying that unforgotten ache inside.",
                        "next": "enc_062",
                        "des": ("pAule_Mercy", -0.44, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pAule_Mercy", -0.10),
                            ("Domination_Mercy", -0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Aule_Manwe_Sauron", -0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Even as you dismiss that starlit yearning as soft Valarin folly and turn back inside the reeking smoke, a sharp, enduring resolve crystallizes beneath your silver cloak: whatever Melkor's blind spite shatters in the coming wars, you will never forget how clean an ordered empire ought to look.",
                        "next": "enc_062",
                        "des": ("Craft_Sorcery", 0.44, "Autonomy_Fealty", 0.38, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Eonwe_Aule_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_061",
        "title": "The Northern Sky Turns Black Over Avathar",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "pUngoliant_Anchor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Without warning, the uttermost western horizon beyond the Sundering Sea dies. Even "
            "from Angband's highest frost-crowned bastion you feel the shockwave roll across the "
            "cold ocean like a severed heartbeat: the faint gold-and-silver shimmer that lingered for "
            "Ages above Aman vanishes inside a blot of living Unlight so ravenous it drinks the very "
            "stars over the Helcaraxë. Thuringwethil drops shrieking onto the ice-stones beside your "
            "boots, her ancient shadow-wings trembling before a void-hunger older than Melkor himself "
            "— Ungoliant! Then across the grinding glacier-waste of Lammoth to the far northwest, a "
            "vast, discordant cry of agony and fury splits the darkened sky: Melkor is fleeing home "
            "across the ice from ruined Valinor, tangled in webs spun by a spider-shadow swollen with "
            "the sap of the Two Trees!"
        ),
        "options": [
            {
                "text": "Sound Angband's great bronze war-horns and loose Gothmog's Balrogs from the deep fire-pits to race northwest toward Lammoth's cry.",
                "reactions": [
                    {
                        "text": "Your clear bronze trumpets shatter three Ages of quiet inside the Iron Mountains. Up from the red abyss burst Gothmog and the Valaraukar like roaring meteors of whipped flame, streaking northwest across the frozen strait to tear Ungoliant's webs off their screaming lord — while you marshal the iron gates behind them.",
                        "next": "enc_062",
                        "des": ("Morgoth_Echo", 0.48, "pMelkor_Fealty", -0.42, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("pMelkor_Order", 0.10),
                            ("pGothmog_Order", -0.08),
                            ("p2Melkor_Gothmog_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Sending the Balrogs roaring into the freezing gloom serves two crisp ends at once: Melkor's life is saved, and Gothmog's fiery horde bleeds its fury against Ungoliant's foul webs while your own disciplined legions stand untouched to welcome the Dark Lord at Angband's doors.",
                        "next": "enc_062",
                        "des": ("Order_Chaos", 0.48, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pUngoliant_Anchor", -0.10),
                            ("pMelkor_Order", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even as the blazing Balrog column vanishes into the swirling ice-dark, a cold tremor passes through your mind: Melkor had to scream for rescue against a spider of the Void! Turning down to the iron threshold, you already know your master returns diminished.",
                        "next": "enc_062",
                        "des": ("Autonomy_Fealty", 0.46, "Domination_Mercy", 0.36, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Fealty", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pUngoliant_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the outer bastions sealed for a calculated breath, measuring the devouring signature of Ungoliant's Unlight before risking your disciplined garrisons.",
                "reactions": [
                    {
                        "text": "While Gothmog's impatient Balrogs already surge upward on their own fiery instinct, you stand motionless upon the wind-lashed parapet analyzing the hideous void-vacuum radiating from Avathar's cloud. That emptiness is the exact opposite of Aulëan craft — pure negation! Recording every tremor, you descend calmly to open the iron gates.",
                        "next": "enc_062",
                        "des": ("Order_Chaos", 0.50, "pUngoliant_Anchor", 0.44, 0.12, ("Craft_Sorcery", 0.20, -0.32)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pUngoliant_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your calculated hesitation costs Melkor one bitter, shrieking extra minute tangled inside Ungoliant's suffocating webs before Gothmog's racing Balrogs reach the ice of Lammoth — yet preserves every disciplined Orc-cohort and iron watch-turret in spotless battle readiness as the darkened sky finally clears above Ard-galen.",
                        "next": "enc_062",
                        "des": ("Autonomy_Fealty", 0.48, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Watching the hallowed light of Laurelin and Telperion extinguished forever across the Sundering Sea strikes a strange, icy hush inside your breast — for even fallen Mairon remembers the clean, unmarred splendor of those golden and silver boughs before Melkor's blind spite ruined them.",
                        "next": "enc_062",
                        "des": ("Domination_Mercy", -0.44, "FairForm_Terror", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("pUngoliant_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch Gothmog's Balrogs loudly toward Lammoth's shriek while quietly scrubbing your private archives and ring-craft furnaces before Melkor crosses the gate.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "pUngoliant_Anchor", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "While fiery whips tear across the northern ice-fields to drive Ungoliant southward into Ered Gorgoroth, you cool your secret alloy-crucibles and slide your sovereign blueprints behind seamless basalt blocks. By the time Melkor's charred banner nears the threshold, only immaculate regency tallies lie open on your desk.",
                        "next": "enc_062",
                        "des": ("Guile_Candor", 0.52, "Autonomy_Fealty", 0.44, 0.14),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pMelkor_Order", 0.08),
                            ("p2Gothmog_Melkor_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Even Thuringwethil admires your icy poise: amidst a cataclysm that darkened the entire world, you neither panicked nor surrendered one secret of your private craft — descending to the great iron doors wholly prepared for the Age of the Silmarils.",
                        "next": "enc_062",
                        "des": ("Order_Chaos", 0.48, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pUngoliant_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Leaving the wild, fiery rescue amid the cliffs of Lammoth wholly to Gothmog's roaring Balrogs deepens the High Captain's immediate claim upon Melkor's hot gratitude — yet secures your own far deeper, indispensable grip upon every roaring forge, sealed vault, and secret archive inside Angband's iron heart.",
                        "next": "enc_062",
                        "des": ("p2Gothmog_Melkor_Sauron", 0.44, "Craft_Sorcery", 0.38, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("p2Gothmog_Melkor_Sauron", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pMelkor_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_062",
        "title": "Preparing the Iron Gates for Melkor's Return",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Upon freshly greased iron hinges, the colossal doors of Angband groan wide, spilling "
            "crimson smelter-light across the freezing dust of Ard-galen. Far out beneath the "
            "starless northern sky, Balrog-flames stream like falling comets as Gothmog's vanguard "
            "escorts a towering, smoke-scarred figure home from the ice of Lammoth: Melkor — whom "
            "Fëanor in distant ruin has already cursed as Morgoth, the Black Foe of the World. "
            "Locked forever now inside a tyrant's terrible form, he clutches a charred iron casket "
            "whose searing white brilliance leaks between his blackened fingers, scorching his own "
            "flesh with the stolen Silmarils. Behind your shoulders stand three Ages of perfected "
            "architecture — legions, wolves, wards, and forges wrought by your sole hand. As the "
            "returning Shadow crosses the threshold of your realm, you choose how Mairon greets him."
        ),
        "options": [
            {
                "text": "Present the complete bronze ledgers of the Three Ages with austere precision — greeting Melkor as indispensable architect and rightful chief lieutenant.",
                "reactions": [
                    {
                        "text": "As Morgoth's burning eyes sweep your ranked legions, roaring smithies, and clean bronze tallies, a grim, possessive laugh rattles his iron chest. He sees at once that Gothmog's whips kept him alive in Lammoth, yet Mairon's genius built him an empire — confirming you supreme lieutenant as the Age of the Silmarils begins.",
                        "next": "enc_063",
                        "des": ("Order_Chaos", 0.50, "pMelkor_Order", 0.44, 0.12),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_05_silmarils"],
                        "deactivate_spools": ["spool_04_angband_regency"],
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("pMelkor_Order", 0.14),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pMelkor_Fealty", -0.08),
                        ],
                    },
                    {
                        "text": "Handing over the gleaming inventory plates without trembling before the blinding casket in his hands proves your nerve unbroken. Morgoth nods sharply, already demanding your smith-craft to forge an iron crown worthy of holding the three blazing jewels of Fëanor.",
                        "next": "enc_063",
                        "des": ("Craft_Sorcery", 0.46, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_05_silmarils"],
                        "deactivate_spools": ["spool_04_angband_regency"],
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pFeanor_Craft", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Even as you present your faultless bronze reckoning across the smoking threshold, one keen surveyor's glance at the blackened, never-healing burns creeping up Morgoth's iron wrists reveals a secret worth a whole Age: the hallowed Silmarils he coveted are already consuming their captor slowly from within.",
                        "next": "enc_063",
                        "des": ("Guile_Candor", 0.46, "pFeanor_Craft", 0.38, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_05_silmarils"],
                        "deactivate_spools": ["spool_04_angband_regency"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pMelkor_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Kneel in flawless, veiled humility beside the iron threshold while secretly measuring Morgoth's charred hands and the raging light inside his casket.",
                "reactions": [
                    {
                        "text": "Your graceful knee touches the frosted basalt at the exact moment Morgoth's shadow falls across the lintel, soothing his wounded pride after Ungoliant's humiliation. Beneath lowered lashes, however, your cool gaze misses nothing — his diminished majesty, his scorched grip, and the terrible vulnerability of an exiled Vala trapped in flesh.",
                        "next": "enc_063",
                        "des": ("Guile_Candor", 0.52, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_05_silmarils"],
                        "deactivate_spools": ["spool_04_angband_regency"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pMelkor_Fealty", -0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Gothmog_Melkor_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Morgoth lays a smoking iron gauntlet briefly upon your shoulder, praising the sole servant who kept Angband strong while Manwë dreamed. Rising smoothly beside his throne-train, you slip straight into the inner council of the coming war over the Silmarils.",
                        "next": "enc_063",
                        "des": ("pMelkor_Fealty", -0.46, "Morgoth_Echo", 0.42, 0.08),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_05_silmarils"],
                        "deactivate_spools": ["spool_04_angband_regency"],
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pMelkor_Fealty", -0.12),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "Feeling the searing, unmarred purity of Varda's hallowed Silmarils leak like living white fire even through thick forged iron awakens a quiet, piercing shiver of awe inside your chest — reminding you as the new Age dawns that the clean light you left behind still outshines Angband's furnaces.",
                        "next": "enc_063",
                        "des": ("Domination_Mercy", -0.44, "pAule_Mercy", -0.38, 0.04),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_05_silmarils"],
                        "deactivate_spools": ["spool_04_angband_regency"],
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pFeanor_Craft", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Stand upright in gleaming iron-and-silver panoply before your ranked legions — letting both Morgoth and Gothmog see that Angband endured by Mairon's genius alone.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.10, "Order_Chaos", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("pMelkor_Order", "Greater Than or Equal To", -0.30, "pGothmog_Order", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "Ten thousand iron-stamped spears clash in a single thunderous salute at the flick of your wrist before you incline your head one measured inch to the returning Dark Lord. Morgoth's fiery scowl flashes with jealous suspicion — yet looking upon your spotless citadel, he knows he cannot afford to break the Regent who saved his northern crown.",
                        "next": "enc_063",
                        "des": ("Autonomy_Fealty", 0.54, "Order_Chaos", 0.44, 0.14, ("Domination_Mercy", 0.25, -0.32)),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_05_silmarils"],
                        "deactivate_spools": ["spool_04_angband_regency"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pMelkor_Fealty", 0.14),
                            ("p2Gothmog_Melkor_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Gothmog's blazing eyes narrow in bitter fury as your unbowed composure steals the triumph of his Lammoth rescue. Stepping squarely beside Morgoth into the echoing throne-hall, you enter the Age of the Silmarils neither as slave nor clerk — but as a dangerous co-architect of Shadow.",
                        "next": "enc_063",
                        "des": ("pGothmog_Order", 0.46, "Domination_Mercy", 0.42, 0.08),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_05_silmarils"],
                        "deactivate_spools": ["spool_04_angband_regency"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pGothmog_Order", 0.12),
                            ("p2Melkor_Gothmog_Sauron", 0.12),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your candid display of strength forces Morgoth to deal with you on crisp terms from the very first hour: he brings the stolen Silmarils and the wrath of returning Noldor, while you command the iron geometry that alone can turn his war into dominion.",
                        "next": "enc_063",
                        "des": ("pMelkor_Order", 0.46, "Craft_Sorcery", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_05_silmarils"],
                        "deactivate_spools": ["spool_04_angband_regency"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pMelkor_Order", 0.12),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_04_encounters(start_index: int = 46) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_04_angband_regency",
        specs=SPOOL_04_SPECS,
        start_creation_index=start_index,
        act_num=4,
    )
