#!/usr/bin/env python3
"""Act III · The Siege of Beleriand (enc_027 .. enc_041).
From Dagor-nuin-Giliath and the Leaguer of Angband through Maedhros's torment,
Hildórien's dawn, Menegroth's poison, Glaurung's debut, Arda Marred,
Dagor Bragollach, Fingolfin's challenge, Tol-in-Gaurhoth, and Gorlim's betrayal."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


ACT3_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_027",
        "title": "Dagor-nuin-Giliath and the Siege-Ring of the Noldor",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Above the smoking ash of Dor Daedeloth, the first raw dawn of Anar breaks out of the West — "
            "a fierce golden vessel sailing through heaven while the hosts of Fingolfin pour south from the "
            "grinding ice of Helcaraxë. Only ten days ago, beneath the stars of Dagor-nuin-Giliath, Fëanor "
            "burned out his proud fëa on the northern marches after Gothmog's Balrogs struck him down in blood "
            "and smoke. Yet the victory tastes of rust. Across the wide green plain of Ard-galen, Noldorin "
            "banners are already drawing an iron crescent from the shadows of Ered Wethrin to the cold hill "
            "of Himring. In the war-vault beneath Thangorodrim, Gothmog boasts of slaying the Jewel-smith while "
            "Morgoth fumes behind shuttered iron gates, hating the new Sun with a blind, volcanic rage. "
            "Your ledgers show three legions broken and the outer passes sealed. You must set Angband's first "
            "doctrine for the coming Siege."
        ),
        "options": [
            {
                "text": "Audit the shattered Orc-legions, seal the forward vents, and turn Angband into an unbreakable logistical engine.",
                "reactions": [
                    {
                        "text": "You override Gothmog's swagger with cold tallies of iron, grain-tribute, and subterranean ventilation. Morgoth watches in sullen silence as you map every siege-camp from Hithlum to Lothlann, conceding that sheer fury broke against Noldorin spears while disciplined fortification can outlast four centuries of Elven vigilance.",
                        "next": "enc_028",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("pRivalry_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your methodical rationing restores order to the panicked mines, yet the Balrog captains sneer that Aulë's runaway clerk prefers slate tablets to hot blood. Still, when the Sun climbs higher, it is your shaded subterranean roads that keep Angband's forges fed without faltering.",
                        "next": "enc_029",
                        "des": ("pRivalry_Sauron", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRivalry_Sauron", 0.12),
                            ("pRead_Melkor", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Studying the bright Noldorin watchfires from the high slits of Thangorodrim, you feel an austere admiration for their discipline — smith-princes of Aman arrayed in clean geometry. You resolve to match their steel not with chaos, but with a tighter, colder calculus of siege-craft.",
                        "next": "enc_028",
                        "des": ("Craft_Sorcery", 0.40, "pRemorse_Sauron", 0.30, 0.04, ("Domination_Mercy", 0.10, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRemorse_Sauron", 0.06),
                            ("pAwe_Sauron", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Urge Morgoth to exploit the feud between Fëanor's sons and Fingolfin before their siege-ring hardens.",
                "reactions": [
                    {
                        "text": "Your scouts have already tracked the scorched hulls at Losgar and the bitter gulf dividing the Noldorin houses. Morgoth's shadowed face twists into slow approval as you propose offering false parley to Fëanor's eldest heir, turning proud grief into a snare far deadlier than open battle.",
                        "next": "enc_028",
                        "des": ("Guile_Candor", 0.50, "pTrust_Sauron", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog growls that Elves understand only the whip of fire, yet even Morgoth admits the Noldor stand too strong while the new Sun dazzles his servants. Your honeyed counsel wins the table, setting hidden emissaries toward Mithrim while the Balrogs brood in the dark.",
                        "next": "enc_028",
                        "des": ("FairForm_Terror", 0.40, "pRivalry_Sauron", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pRivalry_Sauron", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "While sketching Noldorin rivalries on black slate, you quietly notice a wider prize: the Sun that burns Morgoth's eyes also wakes distant lands far to the east. You slip an extra dispatch for eastern scouts into the sealed orders before leaving the iron throne.",
                        "next": "enc_029",
                        "des": ("Autonomy_Fealty", 0.45, "pRead_Melkor", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.06),
                            ("p2Melkor_Fealty_Sauron", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Turn your gaze eastward beyond the Sun-bleached plains, tracking what new waking the dawn has summoned.",
                "reactions": [
                    {
                        "text": "While Morgoth curses the burning lamp of Arien and Gothmog sharpens black axes, you trace a subtler tremor rippling across the continent's eastern rim. Fresh voices, brief and mortal, are kindling fires beyond the inland sea — a second race unguarded by Valar or Eldar.",
                        "next": "enc_029",
                        "des": ("pRead_Melkor", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "pRead_Melkor",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.12),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "When you lay reports of the eastern awakening before the Dark Throne, Morgoth's eyes flare with sudden, jealous avarice. He leaves the siege-wall to your command while his own vast shadow gathers for a secret road toward the rising Sun, trusting none but himself to corrupt them.",
                        "next": "enc_029",
                        "des": ("pTrust_Sauron", 0.45, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Morgoth snaps that distant mortals can wait until the proud Noldor are ground into dust at his doorstep. Forced to keep one eye on Ard-galen's bright pavilions, you bind your eastern scouts to covert silence and turn back to the northern iron gates.",
                        "next": "enc_028",
                        "des": ("Domination_Mercy", 0.40, "Morgoth_Echo", 0.35, 0.03),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Weave ash-clouds from Thangorodrim's vents to blot Anar's light and cloak a probing strike at Mithrim.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", 0.05, "Domination_Mercy", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.55, "pTrust_Sauron", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "Black sulfur-plumes vomit across the sky until noon turns bruised and livid above Ard-galen. Under that choking pall your wolves test the Noldorin flank and drag back high-born prisoners — yet the sorcerous exertion anchors your fëa another inch deeper into Thangorodrim's volcanic fume.",
                        "next": "enc_028",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.08),
                            ("pTrust_Sauron", 0.10),
                            ("pAwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Gothmog begrudgingly salutes the storm-veil as his Balrog outriders harry Fingolfin's vanguard under cover of soot. Though the Elves hold their ridge with cold tenacity, your shadow-craft buys Angband precious months to dig deeper galleries beneath the Iron Mountains.",
                        "next": "enc_028",
                        "des": ("pRivalry_Sauron", -0.35, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pRivalry_Sauron", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Your ash-banner rolls far beyond Beleriand, riding high eastern winds until its grey smear crosses a newborn horizon where bewildered mortals huddle beneath the first clouds they have ever seen. Even without marching east, your terror arrives ahead of you.",
                        "next": "enc_029",
                        "des": ("FairForm_Terror", -0.45, "pDread_Sauron", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("pDread_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_028",
        "title": "Maedhros on the Precipice of Thangorodrim",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Taken at a treacherous parley where Morgoth promised a Silmaril and delivered Balrog whips instead, "
            "Maedhros the Tall — eldest heir of Fëanor — now hangs high on the sheer black precipice of "
            "Thangorodrim. A band of iron forged in your own deep furnaces encircles his right wrist, riveted "
            "so cleanly into living basalt that no file or chisel can bite it without tearing flesh from bone. "
            "Wind-whipped ash scours his copper hair, yet whenever you ascend the narrow gallery to inspect "
            "the rivet, his grey eyes meet yours with unbroken Noldorin defiance. Morgoth delights in leaving "
            "him visible as bait to fracture the besiegers. Tonight, however, faint notes of a Valinorean harp "
            "drift up through the gale from the foothills below, and high above the smoke-plumes the shadow of "
            "a vast eagle wheels against the stars."
        ),
        "options": [
            {
                "text": "Interrogate Maedhros coolly at the ledge, harvesting every fissure in the Noldorin houses rather than breaking his body.",
                "reactions": [
                    {
                        "text": "You bring water instead of tongs and speak in the clipped tongue of Aulë's apprentices, noting how his father's Oath already poisons cousin against cousin. Maedhros guards his secrets bitterly, yet his flinch at the name of Alqualondë gives you a far deadlier weapon than any confession.",
                        "next": "enc_030",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pResonance_Sauron", 0.08),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                    {
                        "text": "Measuring how even half-starved Elven pride endures steel, you conclude that flesh-pain is clumsy compared to turning an enemy's own kin against him. Before descending, you examine the mountain-wind and wonder what creature of fire could shatter such stubborn banners from afar.",
                        "next": "enc_031",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Melkor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pTrust_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "A strange echo of old Valinor troubles you as Maedhros spits the name of Aulë back into your teeth. You lock your expression into polished bronze, yet for a heartbeat you wonder what grand architecture the Noldor might have built had they bowed to ordered rule.",
                        "next": "enc_030",
                        "des": ("pRemorse_Sauron", 0.40, "Domination_Mercy", -0.35, 0.03),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.08),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Let the unseen harper climb undisturbed — if Fingon rescues his rival, let the freed prince carry terror back to Hithlum.",
                "reactions": [
                    {
                        "text": "You hold back the Orc-archers on the outer parapet and watch from a shadow-slit as Fingon severs Maedhros's bound hand and Thorondor stoops out of the gale to bear them south. Morgoth rages when he learns the crag is empty, yet you have already planted darker rumors behind them.",
                        "next": "enc_030",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pTrust_Sauron", -0.06),
                            ("pRead_Melkor", 0.10),
                            ("pAwe_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "When Maedhros yields the High Kingship to Fingolfin in gratitude, the Siege tightens harder than you calculated. Morgoth's fury shakes the iron pillars, driving him back to his deepest breeding-pits where a new, scaled horror is already cracking its basalt shell.",
                        "next": "enc_031",
                        "des": ("Morgoth_Echo", 0.40, "p2Melkor_Fealty_Sauron", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("p2Melkor_Fealty_Sauron", -0.08),
                            ("pTrust_Sauron", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Seeing an Elf sever his dearest friend's wrist rather than leave him to rot teaches you a sobering lesson about loyalty that terror alone cannot buy. You file the memory carefully beneath your calm mask and redirect your spies toward softer, divided courts.",
                        "next": "enc_030",
                        "des": ("Domination_Mercy", -0.35, "pRead_Melkor", 0.40, 0.04, ("FairForm_Terror", 0.25, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("pRead_Melkor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pRemorse_Sauron", 0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Sound the iron horn, flood the cliff-ledges with shadow-hounds, and force the mountain-air to boil with dread.",
                "reactions": [
                    {
                        "text": "Your wolves surge along the scree, howling beneath a sudden pall of sorcerous night, yet Thorondor's colossal pinions beat back the mist and snatch both princes from the precipice. Morgoth commends your vigilance while nursing black hatred for the Great Eagles of Manwë.",
                        "next": "enc_031",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "The severed right hand still clamped in your iron band stays riveted to the cliff as a grisly relic. Gothmog laughs at the bloody token, and you order the smith-pits stoked hotter — for mere Orcs clearly cannot match the audacity of Aman's exiles.",
                        "next": "enc_031",
                        "des": ("Morgoth_Echo", 0.45, "pRivalry_Sauron", -0.30, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pRivalry_Sauron", -0.08),
                            ("Craft_Sorcery", -0.08),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Though the rescue slips your hounds, you capture a stray grey arrow fletched in Sindarin craft dropped near the foothills — proof that Doriath's hidden king still eyes the northern exiles warily. Your thoughts turn south toward the caves of Menegroth.",
                        "next": "enc_030",
                        "des": ("Guile_Candor", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pResonance_Sauron", 0.08),
                            ("pTrust_Sauron", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Inscribe a microscopic resonance-rune inside the iron wrist-band so Maedhros's surviving pain leaks echoes of Noldorin councils.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.10, "Ring_Anchor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.10, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Even after Fingon hews the hand free and bears his kinsman away, the iron cuff retains a faint harmonic imprint of Fëanorian despair. Studying that cold chime in your private vault teaches you how a metal band can bridge wills across a hundred leagues.",
                        "next": "enc_031",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "Before the rescue arrives, the sympathetic iron transmits jagged flashes of memory from Maedhros's fevered mind — burning white ships, red foam at the Swan-haven, and Thingol's cold suspicion. You copy every detail onto vellum for your southern couriers.",
                        "next": "enc_030",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pResonance_Sauron", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Binding even a sliver of your subtle craft into an instrument of torment leaves a sour tarnish across your fingers. The experiment works brilliantly, yet you feel Aulë's clean anvil receding further behind a veil of cold necromancy.",
                        "next": "enc_031",
                        "des": ("Craft_Sorcery", -0.35, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("pRemorse_Sauron", -0.10),
                            ("p2Aule_Hope_Mairon", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_029",
        "title": "The Shadow Reaches Hildórien",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "pRead_Melkor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far beyond the inland waters of Rhûn, in the sun-warmed vale of Hildórien, the Aftercomers "
            "have opened their eyes. Unlike the Firstborn at Cuiviénen, no Oromë rides to summon them west; "
            "they wake raw, brief-lived, and bewildered beneath a vast sky, kindling timid campfires against "
            "the cold. Morgoth has vanished from Angband's iron throne without fanfare, stealing eastward in "
            "secret to plant his dark majesty before their cradle while leaving you regent over the Siege of "
            "Beleriand. From your shadow-birds and silent scouts beyond the mountains, word returns of mortal "
            "tribes bowing in terror before a towering veiled lord — while stubborn bands turn westward toward "
            "the light, whispering that a dark voice broke their first peace. You hold the reins of Angband "
            "and the eastern couriers both; how do you shape the Shadow's grip on Men?"
        ),
        "options": [
            {
                "text": "Send measured tutors in fair, gilded guise behind Morgoth's wake, offering Men law, metallurgy, and tribute-order.",
                "reactions": [
                    {
                        "text": "Where Morgoth left shivering dread and blood-altars, your silver-tongued servants leave bronze plows, walled granaries, and strict oaths of fealty to the Lord of Gifts in the North. The eastern tribes kneel not merely in panic, but in grateful awe of a mind that makes winter survivable.",
                        "next": "enc_032",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pThrall_Zigur", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "When Morgoth returns gaunt and sour from Hildórien, he sneers at your tidy census of mortal tribes — yet he cannot deny that well-fed vassals breed better spies than cowed savages. In secret you keep the deepest eastern ciphers solely in your own hand.",
                        "next": "enc_032",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("pTrust_Sauron", 0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your hooded envoys report that the proudest mortal clans reject even fair-spoken servitude, packing their meager herds to march steadily westward across the Blue Mountains toward Beleriand's green valleys. Anticipating their swift welcome among the Elves, you begin drafting subtle poisons of suspicion to greet them in Doriath and Nargothrond.",
                        "next": "enc_030",
                        "des": ("Guile_Candor", 0.40, "pResonance_Sauron", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("pAwe_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Reinforce Morgoth's terror-cults in the East, hunting down every mortal tribe that dares turn toward the West.",
                "reactions": [
                    {
                        "text": "Wolf-riders and night-phantoms harry the westward roads until the very word for night becomes a curse on mortal lips. Hundreds bend the knee to the Black Throne, yet the hardiest survivors — Bëor's and Haleth's forebears — cross the passes scarred with an undying hatred of Angband.",
                        "next": "enc_032",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("pTrust_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Morgoth returns well-pleased with the ash-rings around the eastern shrines, praising your fidelity while he stood abroad. Yet in watching mortal prayers curdle into madness, you note how swiftly unguided terror burns out the very usefulness of its slaves.",
                        "next": "enc_032",
                        "des": ("pTrust_Sauron", 0.45, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pRead_Melkor", 0.08),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Fleeing your howling wolf-packs across the eastern passes, exhausted mortal wanderers stumble straight into Finrod Felagund's starlit hunting-camps in green Ossiriand, bearing breathless tales of a dark shadow behind them. You realize Beleriand's Elven lords will soon gain stubborn mortal allies unless you crack their fragile unity from within.",
                        "next": "enc_030",
                        "des": ("pAwe_Sauron", 0.40, "Guile_Candor", 0.35, 0.04, ("Order_Chaos", 0.15, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pAwe_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pDread_Sauron", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave Hildórien's cruder worship to Morgoth and study mortal mortality itself — how brief lives crave permanence.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.10, "pRead_Melkor", "Greater Than or Equal To", 0.20),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.00, "Guile_Candor", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "You dissect the reports like an Aulëan treatise: Elves cling to memory, whereas Men burn hot against an approaching grave. Whoever offers them dominion over decay — or a band of gold that stays the hand of age — will own their kings without drawing a single sword.",
                        "next": "enc_032",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRead_Melkor", 0.12),
                            ("pThrall_Zigur", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Your cool detachment during Morgoth's eastern absence sharpens your hold over Angband's inner bureaus. When your master returns obsessed with mortal defiance, you already see how his blind hatred misses the simplest lever in mortal hearts: the terror of dying unremembered.",
                        "next": "enc_032",
                        "des": ("Autonomy_Fealty", 0.45, "pRead_Melkor", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("p2Pharazon_Fear_Valar", 0.08),
                        ],
                    },
                    {
                        "text": "Comparing mortal fragility with Elven pride reveals an immediate opening closer to home: if Men are won by fear of death, the Sindar of Doriath can be split by grief over murdered kin. You turn your desk lamps southward toward the hidden forest of Thingol.",
                        "next": "enc_030",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pResonance_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_030",
        "title": "The Whisper of Alqualondë Sent to Menegroth",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "FairForm_Terror", "Greater Than or Equal To", -0.95),
        "prose": (
            "South of the mountains, no Orc-host can pierce the Girdle of Melian — that shimmering labyrinth "
            "of mist and quiet power woven by your fellow Maia around King Thingol's Thousand Caves of Menegroth. "
            "Yet walls of enchantment stop steel, never rumors. Through tortured Noldorin captives and loose "
            "tongues in the border-marshes, you have uncovered a scarlet secret buried beneath the exiles' "
            "noble banners: before ever setting foot in Beleriand, Fëanor's host butchered Thingol's own "
            "sea-kin, the Teleri of Alqualondë, to steal their swan-ships. Inside Menegroth right now, Finrod "
            "and sharp-eyed Galadriel sit as honored guests beside Melian's chair. A single poisoned truth "
            "dropped into Círdan's havens or Doriath's border-wards will split the Sindar from the Noldor "
            "more cleanly than ten Balrogs — if Melian's gaze does not trace the whisper back to your hand."
        ),
        "options": [
            {
                "text": "Release broken Noldorin thralls near the Havens of the Falas, primed to babble the true tale of the Swan-ships.",
                "reactions": [
                    {
                        "text": "No lie is needed — only unvarnished grief spilled at Círdan's quays and carried swift as gulls to Menegroth. Thingol's face turns stone-cold; he bans the Quenya tongue across his realm and bars Fëanor's sons forever. Without losing a single Orc, you have severed Doriath from the Siege.",
                        "next": "enc_033",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pAwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "The truth ignites Thingol's wrath as cleanly as dry heather, yet behind her veil Melian feels the cold architectural cadence shaping the rumor's timing. Beside her, Galadriel studies the northern horizon with narrowed eyes, suspecting a mind far subtler than Morgoth's.",
                        "next": "enc_033",
                        "des": ("pResonance_Sauron", 0.40, "pSuspicion_Annatar", 0.35, 0.05),
                        "coupling": "pResonance_Sauron",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pResonance_Sauron", 0.12),
                            ("pSuspicion_Annatar", 0.10),
                            ("p2Sauron_Mask_Eregion", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Morgoth laughs when word reaches Angband that Thingol has turned his back on the northern watch, yet his impatient pride demands blood as well as division. Already he inspects the warm subterranean caverns where young Glaurung scrapes talons against basalt.",
                        "next": "enc_031",
                        "des": ("Morgoth_Echo", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pTrust_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pRead_Melkor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Exaggerate the Kinslaying into a dark slander claiming Finrod and Fingolfin plotted Thingol's throne as well.",
                "reactions": [
                    {
                        "text": "Your woven half-truths nearly snap Thingol's restraint, yet Melian's clear discernment sifts the malice from the fact and shields Finarfin's house from total ruin. Still, suspicion lingers like swamp-mist in the Thousand Caves, chilling every Noldorin embassy thereafter.",
                        "next": "enc_033",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pResonance_Sauron", 0.10),
                            ("pSuspicion_Annatar", 0.12),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Overplaying your hand alerts Finrod Felagund that Angband wields tongues sharper than spears; he hastens work on his gleaming river-tower on Tol Sirion and delves hidden halls in Nargothrond. Morgoth scowls at the delay and demands a fiercer terror on Ard-galen.",
                        "next": "enc_031",
                        "des": ("pAwe_Sauron", 0.40, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pAwe_Sauron", 0.12),
                            ("pTrust_Sauron", 0.06),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Beneath the beech-pillars of Menegroth, sharp-eyed Galadriel marks the exact polish of your woven slander — far too smooth for Orcish tongues, far too disciplined for Morgoth's crude spite. Centuries before Eregion's forges ever wake, a cold seed of wary recognition takes root between you and Finarfin's vigilant daughter.",
                        "next": "enc_033",
                        "des": ("pSuspicion_Annatar", 0.45, "p2Sauron_Mask_Eregion", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pSuspicion_Annatar", 0.14),
                            ("p2Sauron_Mask_Eregion", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pResonance_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the Kinslaying quiet for now and instead map the Girdle of Melian's weak river-fords along Sirion.",
                "reactions": [
                    {
                        "text": "You send shadow-moths and silent wolf-scouts skimming the silver mist-wall where Esgalduin meets Sirion. You cannot breach Melian's song — she was ever your peer in subtlety — yet you chart every pass around her borders, marking Tol Sirion as the keystone of the entire valley.",
                        "next": "enc_033",
                        "des": ("Order_Chaos", 0.45, "pResonance_Sauron", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pResonance_Sauron", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pAwe_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "While your surveyors probe the misty eaves of Doriath, Morgoth grows bored with invisible fences and focuses his malice on the open northern plain. He summons you back to the Iron Gate to witness the first outing of his molten-bellied worm.",
                        "next": "enc_031",
                        "des": ("pRead_Melkor", 0.40, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pRead_Melkor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pTrust_Sauron", 0.08),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                    {
                        "text": "Listening from afar to the gentle, unmarred cadence of Melian's barrier stirs an unwanted ache of memory from Lórien's gardens before the Lamps fell. You withdraw your scouts cleanly, refusing to waste strength against an enchantment you respect.",
                        "next": "enc_033",
                        "des": ("pRemorse_Sauron", 0.40, "FairForm_Terror", 0.35, 0.04, ("Morgoth_Echo", -0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.10),
                            ("pResonance_Sauron", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Cast a feather-light harmonic echo across the Girdle — letting Melian herself sense the unhealed blood-guilt of Alqualondë.",
                "vis": make_metric_gate("Guile_Candor", 0.35, "FairForm_Terror", 0.25, 0.85, "pResonance_Sauron", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "No Orc speaks a word; instead, a single sorrowful chord from the First Theme brushes Melian's border-mist, carrying the salt scent of Telerin blood. Melian turns pale within Menegroth and questions Galadriel directly — tearing the Elven alliance apart with pure, surgical music.",
                        "next": "enc_033",
                        "des": ("pResonance_Sauron", 0.50, "Guile_Candor", 0.40, 0.10),
                        "coupling": "pResonance_Sauron",
                        "effects": [
                            ("pResonance_Sauron", 0.14),
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pSuspicion_Annatar", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Melian recognizes your subtle signature at once — Mairon's unmistakable counterpoint beneath Gorthaur's shadow. She seals her Girdle tighter yet cannot stop the truth from breaking Thingol's trust in the Noldor; even in defeat, you and she remain artists among brutes.",
                        "next": "enc_033",
                        "des": ("FairForm_Terror", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("pRemorse_Sauron", 0.06),
                            ("Guile_Candor", 0.10),
                            ("pDefiance_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "The quiet triumph in Doriath convinces Morgoth that your webs are too patient for his wrath; envious of an unseen blow he cannot watch bleed, he orders the iron portcullis raised to unleash his half-grown fire-drake upon Ard-galen.",
                        "next": "enc_031",
                        "des": ("pRead_Melkor", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "pRead_Melkor",
                        "effects": [
                            ("pRead_Melkor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pTrust_Sauron", 0.06),
                            ("p2Melkor_Fealty_Sauron", -0.04),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_031",
        "title": "Glaurung's First Crawl from the Iron Gate",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "Two hundred and sixty years into the Siege, the iron doors of Angband groan wide in the middle "
            "of the night and Glaurung — first of the Urulóki, Father of Dragons — drags his smoking belly "
            "out onto the green grass of Ard-galen. Even half-grown, his golden-black coils blister the dew "
            "into scalding steam and send the Elven pickets scattering toward Ered Wethrin and Dorthonion. "
            "Yet from the basalt watch-gallery you spot the fatal flaw at a single glance: his flank-plates "
            "have not yet cooled into impenetrable iron-scale. Already Fingon's mounted archers are sweeping "
            "out of Hithlum in disciplined crescents, loosing steel shafts into the tender seams beneath his "
            "jaw. Beside you, Morgoth snarls in wounded pride as his prized monster recoils toward the gate "
            "trailing foul black smoke."
        ),
        "options": [
            {
                "text": "Counsel Morgoth coolly to seal Glaurung in the deep ovens for two more centuries until his armor tempers.",
                "reactions": [
                    {
                        "text": "You speak like a master metallurgist condemning a premature quench: steel drawn too early cracks on the first hammer-blow. Morgoth's rage nearly scorches the gallery, yet the smoking hide below proves you right; Glaurung is chained back in the magma-pits to grow terrible in secret.",
                        "next": "enc_034",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("pTrust_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "While the wounded worm sulks underground, you point out the quiet gift hidden inside Fingon's triumph: the Noldor now grow proud, believing Angband's worst surprises can be turned with mere horse-bows. You advise filling the Long Peace with invisible spies instead.",
                        "next": "enc_033",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Examining the raw spirit Morgoth poured into the dragon's burning eyes sends a chill through your smith's bones. To animate a beast of such bulk, your master has bled away another vast fraction of his own native majesty into brute flesh.",
                        "next": "enc_034",
                        "des": ("pRead_Melkor", 0.45, "Ring_Anchor", 0.35, 0.05),
                        "coupling": "pRead_Melkor",
                        "effects": [
                            ("pRead_Melkor", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Loose your werewolf-packs and Orc-skirmishers to cover Glaurung's retreat and harry Fingon's flank.",
                "reactions": [
                    {
                        "text": "Your hounds race out through the smoke-veil, snapping at Elven stirrups until the great drake drags his blistered coils safely behind the portcullis. Gothmog grudgingly nods at your swift field-craft, and Morgoth rewards your loyalty with wider command over Angband's dungeons.",
                        "next": "enc_033",
                        "des": ("Domination_Mercy", 0.45, "pTrust_Sauron", 0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pRivalry_Sauron", -0.08),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "In the brief clash on the scorched turf, your packs drag back three wounded archers from Hithlum alive. While Morgoth broods over Glaurung's humiliation, you march the captives down to your quiet vaults to break their tongues and map Fingon's watch-posts.",
                        "next": "enc_033",
                        "des": ("Guile_Candor", 0.40, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("pAwe_Sauron", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Standing beside the panting dragon inside the gate, you smell the acrid sulfur of Morgoth's spent essence leaking from its wounds. Even your fiercest werewolves whimper and back away from the abyssal malice radiating from that unfinished belly.",
                        "next": "enc_034",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("pRead_Melkor", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stand apart in cold silence while Morgoth rages, measuring the cost of his reckless haste against your own designs.",
                "reactions": [
                    {
                        "text": "Fingon's horns ring mockingly across Ard-galen as the gates slam shut. Listening to Morgoth shatter a basalt pillar in sterile fury, you see with crystalline clarity how far the mightiest of the Ainur has fallen from the proud rebel of the First Music.",
                        "next": "enc_034",
                        "des": ("Autonomy_Fealty", 0.45, "pRead_Melkor", 0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pRead_Melkor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("p2Melkor_Fealty_Sauron", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your cool silence irritates Gothmog, who snaps that werewolves and spies win no crowns on open grass. You answer softly that broken pride wins even fewer — and turn back to your quiet desk where real victories are tallied line by line.",
                        "next": "enc_033",
                        "des": ("pRivalry_Sauron", 0.40, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRivalry_Sauron", 0.10),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Before leaving the gallery you scrape a flake of Glaurung's shed, half-molten scale into an iron vial. Where Morgoth wastes his soul breeding uncontrollable beasts, you begin pondering how fire, malice, and precision might be distilled into a far smaller vessel.",
                        "next": "enc_034",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.35, 0.05, ("Morgoth_Echo", 0.10, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bind a subtle command-spell over Glaurung's smoking skull before the drake returns underground, testing dragon-will against your own.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", 0.10, "Craft_Sorcery", "Less Than or Equal To", 0.50),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.00, "Morgoth_Echo", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Your sorcerous tether bites into the wyrm's yellow eyes for three breathless heartbeats — enough to feel the blistering, hypnotic furnace inside Glaurung's mind before he snaps free with a hiss. You stagger back smiling: dragon-glamour is merely domination made audible.",
                        "next": "enc_034",
                        "des": ("Domination_Mercy", 0.50, "Craft_Sorcery", -0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pRead_Melkor", 0.10),
                        ],
                    },
                    {
                        "text": "The recoil scorches your sleeve and warns Morgoth that his lieutenant reaches too boldly toward his private creations. You bow smoothly, claiming you sought only to calm the wounded beast's panic, and swiftly retreat to your safer province of captive intelligence.",
                        "next": "enc_033",
                        "des": ("Guile_Candor", 0.45, "p2Melkor_Fealty_Sauron", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("p2Melkor_Fealty_Sauron", -0.08),
                            ("pTrust_Sauron", -0.06),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Inside the young dragon's blistering skull you hear no independent spirit — only a fractured, screaming echo of Morgoth's own will trapped beneath molten scales. The discovery sobers you deeply as the iron gates close: every vast monster Morgoth births hollows out another piece of his own ancient stature.",
                        "next": "enc_034",
                        "des": ("pRead_Melkor", 0.50, "Order_Chaos", 0.35, 0.05),
                        "coupling": "pRead_Melkor",
                        "effects": [
                            ("pRead_Melkor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.06),
                            ("pRemorse_Sauron", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_032",
        "title": "Dark Emissaries Among the Easterlings",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Out of the sun-bleached marches beyond Ered Luin come fresh tribes of swarthy, short-limbed Men — "
            "later kindreds whom the Elves name Easterlings, shaped beneath shadows far older than Beleriand's "
            "green valleys. Already the Sons of Fëanor welcome their spears in East Beleriand: Maedhros binds "
            "the steadfast chieftain Bór to his banners, while proud Caranthir takes Ulfang the Black and his "
            "grasping sons — Uldor, Ulfast, and Ulwarth — into guarded vassalage. Yet Caranthir treats mortals "
            "with brittle condescension, and Ulfang's eyes glitter whenever Noldorin silver passes before his "
            "tent. From your watch-room beneath Thangorodrim you study the hill-passes east of Gelion. If you "
            "buy Ulfang's house cleanly now, a hidden knife will sit inside the Noldorin battle-line for the "
            "day Angband finally unseals its gates."
        ),
        "options": [
            {
                "text": "Send fair-spoken envoys bearing gilded arm-rings to Ulfang and Uldor, promising them lordship over fertile Hithlum.",
                "reactions": [
                    {
                        "text": "Your hooded couriers meet Uldor beside a dry riverbed at dusk, speaking not in Orcish threats but in the measured cadence of imperial patronage. Ulfang's sons swear their secret oath to Angband over black gold, smiling dutifully at Caranthir by morning while memorizing every supply-wagon and muster-signal.",
                        "next": "enc_033",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pTrust_Sauron", 0.12),
                            ("pThrall_Zigur", 0.10),
                        ],
                    },
                    {
                        "text": "Uldor proves an apt pupil of resentment, feeding you detailed counts of Fëanorian horsemen and Bór's suspicious patrols. Knowing the eastern flank is already rotted from within, you begin drafting the final timetables for a sudden winter stroke across Ard-galen.",
                        "next": "enc_035",
                        "des": ("Order_Chaos", 0.45, "p2Melkor_Fealty_Sauron", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Watching how swiftly mortal chieftains sell their oaths for promised land and shining bronze confirms your quiet thesis: Men do not need to be driven with whips when vanity and envy leash them so effortlessly to a master's hand.",
                        "next": "enc_033",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.35, 0.04, ("Domination_Mercy", 0.20, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Melkor", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Bind Ulfang's emissaries with night-oaths and wolf-signs of dread so fear prevents them ever turning coat twice.",
                "reactions": [
                    {
                        "text": "In a sunken cairn east of Amon Ereb, your werewolf-captains bare red fangs around Ulfang's kin until sweat freezes on their throats. Broken by terror, Uldor vows unwavering treachery against the Elves — though your spies note his trembling hands could betray nervousness before sharp Noldorin eyes.",
                        "next": "enc_033",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pTrust_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog grunts in rare approval when he hears how cleanly wolf-terror silenced Easterling haggling beneath the dark cairns. Satisfied that Caranthir's eastern flank is rotted to the bone, Morgoth declares Ard-galen ripe for slaughter and commands the subterranean lava-sluices beneath Thangorodrim primed for the blackest winter solstice.",
                        "next": "enc_035",
                        "des": ("Morgoth_Echo", 0.45, "pRivalry_Sauron", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pRivalry_Sauron", -0.08),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Whispers of your night-cairns and wolf-oaths drift past Bór's watchful border-scouts, hardening that steadfast chieftain's stubborn devotion to Maedhros upon the ridge of Himring. Yet Ulfang's greedy house stays securely collared in your copper ledger, waiting like dry winter tinder beneath the proud banners of the eastern marches.",
                        "next": "enc_033",
                        "des": ("pDread_Sauron", 0.40, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pDread_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Infiltrate both Bór's and Ulfang's camps with rival whispered slanders so Easterling blood poisons Noldorin trust.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.15, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.25, "pRead_Melkor", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "Your agents slip forged Caranthir decrees into Bór's baggage and jealous whispers into Ulfang's cups. Within three winters, Elven captains no longer know which swarthy spearman guards their flank and which counts their arrows for Angband — an entire border paralyzed by mutual suspicion.",
                        "next": "enc_033",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("pAwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "With the eastern cavalry distracted chasing phantom traitors among their own mortal auxiliaries, the watch-fires along Lothlann thin dangerously. Seeing the gap open on your slate map, you carry the signal straight to Angband's iron war-room to unleash the fires.",
                        "next": "enc_035",
                        "des": ("Domination_Mercy", 0.40, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.08),
                        ],
                    },
                    {
                        "text": "Only Finrod Felagund's keenest couriers riding north from hidden Nargothrond notice how cleanly the tangled Easterling quarrels serve the timing of a single distant architect. Yet even their urgent dispatches cannot heal the widening gulf of suspicion between high-born Eldar and the mortal houses marching beside them.",
                        "next": "enc_035",
                        "des": ("pAwe_Sauron", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pAwe_Sauron", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_033",
        "title": "The Ledger of Spies and Captive Thralls",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Nearly four centuries of the Long Peace have passed beneath the watchful stars, yet peace is "
            "only a word the Noldor tell themselves while Angband digests them from within. In your lamp-lit "
            "scriptorium beneath the basalt vaults rests a copper-bound ledger written in fine Valarin script: "
            "every Elven miner taken on Ard-galen, every mortal scout broken in the iron pits, and every "
            "deliberately freed thrall sent limping home to Hithlum, Dorthonion, and Nargothrond. Behind "
            "their grateful eyes sits Morgoth's silent mind-shadow — a cold hook of dread that compels them "
            "to whisper ruin even when they believe themselves loyal. Tonight, dispatches converge from six "
            "borders at once. The Noldor trust their returning kin no longer, their watch-lines bristle with "
            "unease, and Morgoth's subterranean furnaces are groaning beneath unbearable pressure."
        ),
        "options": [
            {
                "text": "Tighten the ledger into a quiet web of sleeper-agents, hoarding intelligence without triggering Morgoth's premature wrath.",
                "reactions": [
                    {
                        "text": "You catalog every garrison strength, grain cellar, and horse-breed from Barad Eithel to Minas Tirith on Tol Sirion with obsessive precision. When you descend to deliver the summary to the Dark Throne, however, the hollow trembling in Morgoth's own voice stops you cold at the threshold.",
                        "next": "enc_034",
                        "des": ("Order_Chaos", 0.50, "pRead_Melkor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("pRead_Melkor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Your restraint turns suspicion into a permanent frost across Beleriand: true escapees from Angband are shunned as spies, leaving Elven councils deaf to real warnings. Yet your own private notes already look beyond Morgoth's erratic moods toward an empire governed by ledger rather than flame.",
                        "next": "enc_034",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("pAwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you counsel patience, your dispatches reveal Dorthonion's northern slopes thinly held and winter storms blinding the Elf-pickets. Morgoth seizes the map from your fingers, declaring the Long Peace over and ordering the fire-sluices opened before dawn.",
                        "next": "enc_035",
                        "des": ("pTrust_Sauron", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pull every mental hook simultaneously — loosing panic, false beacons, and sudden sabotage ahead of a winter assault.",
                "reactions": [
                    {
                        "text": "Across forty leagues of snowbound watch-posts, broken thralls kindle misdirected signal-fires and cut bridle-leathers in the dark. Before Fingolfin's riders can sort rumor from treason, Thangorodrim's black peaks split open and rivers of liquid fire thunder down upon Ard-galen.",
                        "next": "enc_035",
                        "des": ("Domination_Mercy", 0.50, "Guile_Candor", 0.35, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pTrust_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Gothmog roars in savage delight from the inner stair as your synchronized web of thrall-sabotage blinds the northern Elven watch-towers moments before his whipping Balrogs pour through the shattered gates. For one blazing midwinter night, brute fire and silent espionage strike Beleriand's shield as a single clean hammer.",
                        "next": "enc_035",
                        "des": ("pRivalry_Sauron", -0.40, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pRivalry_Sauron", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Pulling every released captive's mind-spell at once reveals a startling, chilling fragility: the dark tether binding their terror back to Angband pulses thinly, as though Morgoth's own indwelling will has stretched paper-weak across too many leagues of corrupted iron, rock, and bone. You descend immediately to measure your master's decline.",
                        "next": "enc_034",
                        "des": ("pRead_Melkor", 0.45, "Ring_Anchor", 0.35, 0.05, ("Craft_Sorcery", -0.10, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("pRead_Melkor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Re-weave Morgoth's crude terror-spells on the captives into quiet, resonant chains tied solely to your own mind.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.10, "Ring_Anchor", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.15, "Domination_Mercy", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Where Morgoth's spell bruised a thrall's wits into twitching ruin, your refined thread sits silent as spider-silk — undetectable even to Finrod's keen counselors. You build an intelligence empire inside an empire, answering first to Mairon and only afterward to the Dark Throne.",
                        "next": "enc_034",
                        "des": ("Autonomy_Fealty", 0.50, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRead_Melkor", 0.10),
                        ],
                    },
                    {
                        "text": "Refining that silent mental tether pulls your own craft steadily closer to cold necromancy — bending living fëar like annealed copper wire in the dark. Yet the surgical precision of your sleeper network leaves Beleriand's northern watchtowers blind and naked before the impending eruption of the Sudden Flame.",
                        "next": "enc_035",
                        "des": ("Craft_Sorcery", -0.40, "Domination_Mercy", 0.45, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "One released thrall stumbling near Doriath's pale river-border triggers a sharp silver ripple across Melian's watchful mist. She catches the unmistakable harmonic cadence of your private weave at once and sends grave word to Finrod that a second, colder mind now governs Angband's hidden eyes.",
                        "next": "enc_034",
                        "des": ("pResonance_Sauron", 0.45, "pAwe_Sauron", 0.35, 0.04),
                        "coupling": "pResonance_Sauron",
                        "effects": [
                            ("pResonance_Sauron", 0.12),
                            ("pAwe_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pSuspicion_Annatar", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_034",
        "title": "Morgoth's Spreading Shadow — The Price of Arda Marred",
        "acceptability": make_gate_and("pRead_Melkor", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the deepest basalt vault beneath Thangorodrim, where the Iron Crown burns heavy upon a "
            "brooding brow, you confront a secret far graver than any Noldorin army. Melkor — once the "
            "mightiest of the Ainur, striding across the Timeless Halls like a mountain of flame and ice — "
            "is shrinking. To poison the very dust of Middle-earth, to bend gold and basalt to his malice, "
            "and to animate ten thousand Orcs, trolls, and fire-drakes, he has poured his native spirit "
            "outward into the physical fabric of Arda Marred itself. Now he sits permanently trapped inside "
            "one scorched tyrant-body, clutching his crown in jealous dread of every bird above the peaks, "
            "hating the cosmos so blindly that he would smash the world merely to quiet it. Watching him "
            "rave over his maps, you realize all Middle-earth has become Morgoth's vast, leaking ring — "
            "and he can no longer recall the power he squandered."
        ),
        "options": [
            {
                "text": "Record the metaphysical law in cold privacy: never disperse your power into raw matter — concentrate it.",
                "reactions": [
                    {
                        "text": "Standing in the iron torchlight, a dazzling theorem crystallizes behind your eyes. Morgoth bled himself across whole continents and grew weak; a true architect would anchor his potency in a single, portable work of supreme smithcraft — keeping all his will focused, sovereign, and intact.",
                        "next": "enc_037",
                        "des": ("Ring_Anchor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pRead_Melkor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.10),
                        ],
                    },
                    {
                        "text": "You bow with immaculate courtesy while inwardly detaching your future from your master's madness. Even if the Valar one day drag Morgoth down in chains, the engineer who understands how spirit binds to matter will still inherit Middle-earth.",
                        "next": "enc_036",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pRead_Melkor", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Seeing the once-glorious rebel reduced to a paranoid jailer stirs a sudden, austere disgust for chaos itself. For the first time since the fall of the Lamps, Aulë's ghost whispers clearly inside your ribs — reminding you that ruin is the coward's substitute for mastery.",
                        "next": "enc_037",
                        "des": ("pRemorse_Sauron", 0.45, "Morgoth_Echo", -0.35, 0.04, ("Order_Chaos", 0.40, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("pRead_Melkor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Flatter Morgoth's wounded majesty and request independent command of the western pass down the River Sirion.",
                "reactions": [
                    {
                        "text": "You tell the Dark Lord precisely what his paranoid heart craves: that his mighty presence must anchor Thangorodrim while his humble servant seals the western valley against Noldorin insolence. Relieved not to leave his deep vault, Morgoth grants you full authority over the Sirion campaign.",
                        "next": "enc_037",
                        "des": ("Guile_Candor", 0.50, "p2Melkor_Fealty_Sauron", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.10),
                        ],
                    },
                    {
                        "text": "Gothmog snarls from the shadows that you angle for a private kingdom far from Angband's iron ceiling, yet Morgoth waves the Balrog silent. Even diminished, the Dark Lord values a lieutenant who shields him from stepping under open sky.",
                        "next": "enc_037",
                        "des": ("pRivalry_Sauron", 0.40, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRivalry_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pTrust_Sauron", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Before your southern expedition can even muster on the iron causeway, a single desperate silver trumpet splits the smoky dusk outside Angband's outer door — High King Fingolfin riding alone across the burning ash to test whether diminished Morgoth still dares draw steel beneath the open sky.",
                        "next": "enc_036",
                        "des": ("pTrust_Sauron", 0.35, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "pRead_Melkor",
                        "effects": [
                            ("pRead_Melkor", 0.10),
                            ("pTrust_Sauron", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Draw upon the ambient Morgoth-element saturating Arda's stone and blood to supercharge your own sorcerous rites.",
                "reactions": [
                    {
                        "text": "You sink your palms into the black basalt and drink the diffuse malice your master spilled into the bedrock. Phantom-fire flares icy green around your wrists; your power over wolves, mists, and disembodied spirits surges violently, though your fair Mairon-face cools another degree toward shadow.",
                        "next": "enc_037",
                        "des": ("Morgoth_Echo", 0.50, "Craft_Sorcery", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Channeling Arda Marred's poisoned resonance through your open palms binds your spirit another degree tighter to Angband's iron rhythm. Across the vault Morgoth senses your fierce dark attunement and nods with grim satisfaction — never noticing how deftly you siphon latent strength from the very bedrock he squandered.",
                        "next": "enc_036",
                        "des": ("Domination_Mercy", 0.45, "pTrust_Sauron", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("pTrust_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pRemorse_Sauron", -0.10),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "As the heavy dark harmonic hums upward through your wrist-bones, you taste Morgoth's own secret terror of the West — a sharp, sour panic vibrating beneath all his volcanic cruelty. You sever the link quickly before his creeping paranoia can infect your cleaner, far-reaching ambition.",
                        "next": "enc_036",
                        "des": ("pRead_Melkor", 0.45, "Morgoth_Echo", 0.30, 0.04),
                        "coupling": "pRead_Melkor",
                        "effects": [
                            ("pRead_Melkor", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("p2Eonwe_Mercy_Sauron", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "[Architect's Calculus] Measure the exact harmonic leakage between the Silmarils in Morgoth's Iron Crown and his waning spirit.",
                "secret": True,
                "vis": make_metric_gate("Craft_Sorcery", 0.35, "pRead_Melkor", 0.45, 0.85, "Order_Chaos", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.05, "Ring_Anchor", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "The Three Jewels burn Morgoth's blackened hands not merely by Varda's hallowing, but because pure concentrated light rejects a scattered, nihilistic will. Studying that blazing contrast grants you an intoxicating certainty: a vessel forged in harmony with your own focused intent will never betray its maker.",
                        "next": "enc_037",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.45, 0.10, ("Order_Chaos", 0.45, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pRead_Melkor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "You watch the Silmarils blister Morgoth's brow and perceive why he clings to jewels he cannot enjoy: his own splendor is gone, leaving only possession without mastery. Swearing silently never to become such a hoarder of ash, you prepare your expedition down the Sirion.",
                        "next": "enc_037",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.45, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.14),
                            ("pRead_Melkor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pRemorse_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Just as your calipers finish sketching the light-refraction of the Iron Crown from memory, the outer vaults tremble under a deafening horn-blast from Anfauglith — someone stands alone before Angband's gate calling your diminished master out into the open.",
                        "next": "enc_036",
                        "des": ("pRead_Melkor", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Melkor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_035",
        "title": "The Night of Rivers of Flame — Dagor Bragollach",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "On a starless midwinter night when the frost lies brittle across Ard-galen, Thangorodrim tears "
            "open its iron throat. Rivers of white-hot magma roar south faster than Balrog-steeds, boiling "
            "the green pasture into a choking desert of cinders forever afterward named Anfauglith, the Gasping "
            "Dust. Out of the suffocating fume strides Glaurung — full-grown now, his golden plates proof against "
            "Elven steel — flanked by Gothmog's whipping Balrogs and numberless Orc-hosts. The four-hundred-year "
            "Siege shatters in a single red hour. On the burning slopes of Dorthonion, Angrod and Aegnor fall "
            "amid smoking pines; down in the Fen of Serech, Orcs encircle Finrod Felagund until Barahir's mortal "
            "spears hack a bloody road out for the Elven king. From the iron ridge you command the western wing "
            "as Beleriand's northern shield collapses in flame."
        ),
        "options": [
            {
                "text": "Drive your werewolf vanguard straight toward the Fen of Serech to trap Finrod Felagund before he escapes south.",
                "reactions": [
                    {
                        "text": "Your hounds tear through the choking reeds under crimson smoke, yet Barahir's desperate men form a wall of ash-wood shields that buys Finrod his escape — sealing an oath between Elf and Man sealed with a green-eyed serpent ring. Even so, your pack claims the river-fords and sends terror racing toward Tol Sirion.",
                        "next": "enc_037",
                        "des": ("Domination_Mercy", 0.45, "pAwe_Sauron", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pAwe_Sauron", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("pTrust_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Though Finrod slips south to Nargothrond, you capture wounded Dorthonion scouts who confirm Orodreth now holds Minas Tirith alone with shaken garrisons. Your gaze locks upon the gleaming white watchtower on the river-island like a falcon sighting a crippled swan.",
                        "next": "enc_037",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pAwe_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Returning northward over the blackened ridges to report the broken pass, you hear a wild silver horn ring across the smoldering plain: hearing of Dorthonion's slaughter, High King Fingolfin has snapped free of council and rides alone upon Rochallor toward Angband's iron door.",
                        "next": "enc_036",
                        "des": ("pRead_Melkor", 0.40, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pRead_Melkor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pTrust_Sauron", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Channel the Orc-columns with cold tactical geometry, sparing the fertile passes while sealing Dorthonion's exits.",
                "reactions": [
                    {
                        "text": "Where Gothmog's Balrogs burn every orchard and granary to sterile slag, your divisions seize intact bridges, timber-roads, and clear springs along the Sirion flank. You mean to rule Beleriand, not inherit a barren cinder-pit — and your disciplined corps stands poised for Minas Tirith.",
                        "next": "enc_037",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pRivalry_Sauron", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Morgoth's own captains marvel at how cleanly your pickets cut off Hithlum from East Beleriand without wasting a legion in pointless carnage. Yet back at the Iron Gate, an unpredicted fury breaks across your neat chessboard as Fingolfin's white steed thunders out of the ash.",
                        "next": "enc_036",
                        "des": ("pTrust_Sauron", 0.45, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pRead_Melkor", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Watching three centuries of verdant highland pine blackened into screaming ash in an hour leaves a sharp distaste in your Aulëan core. You salvage what roads you can, quietly swearing your own reign will bind lands intact rather than ash them.",
                        "next": "enc_037",
                        "des": ("pRemorse_Sauron", 0.40, "Craft_Sorcery", 0.35, 0.04, ("Morgoth_Echo", -0.10, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.12),
                            ("pRemorse_Sauron", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Join Gothmog and Glaurung on the blazing center to smash the Noldorin line in sheer overwhelming terror.",
                "reactions": [
                    {
                        "text": "Cloaked in iron dread and wolf-shadow, you ride beside Glaurung's smoking flanks as the pine-ridges of Dorthonion collapse in firestorms. Angrod and Aegnor fall beneath a tide of ash, and even Gothmog lifts his black whip in fierce brotherhood before the shattered Elven banners.",
                        "next": "enc_036",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.12),
                            ("pRivalry_Sauron", -0.12),
                            ("pTrust_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "The sheer exhilaration of shattering four centuries of Elven insolence in one night drowns out every quiet scruple of order. When the smoke clears over Anfauglith, Morgoth points his gauntleted hand down the smoking vale of Sirion and names Tol Sirion your personal prize.",
                        "next": "enc_037",
                        "des": ("Domination_Mercy", 0.45, "pTrust_Sauron", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("pTrust_Sauron", 0.12),
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Out of the burning ruin rises an unexpected shadow of defiance: high above the ash-clouds the horns of Hithlum refuse to fall silent, and a lone blue-and-silver rider breaks straight through your stunned Orc-pickets toward the foot of Thangorodrim.",
                        "next": "enc_036",
                        "des": ("pAwe_Sauron", 0.35, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pAwe_Sauron", 0.10),
                            ("pDefiance_Sauron", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Weave phantom-mists across the burning plain to turn fleeing Noldorin regiments blindly into each other's spears.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.45, "Guile_Candor", "Greater Than or Equal To", 0.10),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", 0.05, "Morgoth_Echo", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Your cold illusions mingle with volcanic soot until veteran riders of Dorthonion mistake their own kinsmen for Balrog silhouettes and scatter into the ravines. Without losing half a battalion, you shatter the moral spine of the northern defense and claim the approaches to Sirion.",
                        "next": "enc_037",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", -0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Guile_Candor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pAwe_Sauron", 0.12),
                            ("pTrust_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The phantoms drink deep of the freshly slain fëar drifting above Anfauglith, teaching you a chilling new craft: unhoused terror lingers longest where grief is sharpest. Already you foresee how such shadows will break the defenders of Minas Tirith.",
                        "next": "enc_037",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.35, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Only one furious spirit riding across the smoking ash of Anfauglith slices effortlessly through your choking phantom-fog — High King Fingolfin, eyes blazing with terrible Valinorean wrath as he spurs white Rochallor straight through your panicked pickets toward the brass-bound doors of Angband.",
                        "next": "enc_036",
                        "des": ("pRead_Melkor", 0.40, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "pRead_Melkor",
                        "effects": [
                            ("Craft_Sorcery", -0.08),
                            ("pRead_Melkor", 0.10),
                            ("pDefiance_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_036",
        "title": "Fingolfin at the Gates of Angband",
        "acceptability": make_gate_and("pRead_Melkor", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "Across the smoking dust of Anfauglith rides a single Elf upon a white stallion, his silver-blue "
            "shield gleaming so fiercely through the ash that your own Orc-captains drop their spears and "
            "flee crying that Oromë himself has come in wrath. High King Fingolfin blows his great horn "
            "before the iron doors of Angband, smites the brass-bound lintel seven times, and calls Morgoth "
            "craven and lord of slaves before all his captains. From the black watch-gallery you witness what "
            "no chronicle of the Elves will ever forget: Morgoth hesitates — afraid. Shame alone forces him "
            "out beneath the sky in black armor clutching Grond, the Hammer of the Underworld. Seven times "
            "Ringil bites him; seven times the Dark Lord cries in pain as black blood steams on the dust; and "
            "even as Morgoth crushes the king beneath his boot, Fingolfin's dying stroke hews his foot forever, "
            "before Thorondor stoops to rake talons across Morgoth's face and bear the king away."
        ),
        "options": [
            {
                "text": "Watch in cold, motionless appraisal from the parapet, cataloging every limp and flinch of your scarred master.",
                "reactions": [
                    {
                        "text": "Morgoth hobbles back through the iron gate leaning on Grond, black ichor trickling down his slashed cheek, swearing never to step beyond Thangorodrim again. In that silent heartbeat you know the truth: the First Dark Lord is broken in spirit, and the future belongs to whoever stands unmaimed beside his throne.",
                        "next": "enc_038",
                        "des": ("pRead_Melkor", 0.50, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "pRead_Melkor",
                        "effects": [
                            ("pRead_Melkor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.10),
                            ("p2Melkor_Fealty_Sauron", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "No victory shout rises from Angband's battlements; even Gothmog stares silently at the seven smoking craters hammered by Grond. Turning away from the bloodstained dust, you set your compass toward Dorthonion's highland woods — determined to finish what Morgoth's clumsy hammer merely bruised.",
                        "next": "enc_039",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRead_Melkor", 0.12),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pRivalry_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "A sharp, unwelcome awe pierces your detachment as Thorondor's wings vanish southward with the dead king. That a single Child of Ilúvatar could wound a Vala seven times warns you never to underestimate the fierce light still burning in Eldar blood.",
                        "next": "enc_038",
                        "des": ("pRemorse_Sauron", 0.35, "pAwe_Sauron", 0.40, 0.04, ("Domination_Mercy", -0.05, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pAwe_Sauron", 0.10),
                            ("pDefiance_Sauron", 0.08),
                            ("pRemorse_Sauron", 0.06),
                            ("pRead_Melkor", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Step forward to steady Morgoth at the inner threshold, tending his wounds while locking his reliance upon you.",
                "reactions": [
                    {
                        "text": "While Gothmog glares helplessly at the festering gash on Morgoth's ankle, you bring chilled iron-salves and steady counsel, masking every flicker of judgment behind dutiful gravity. Humiliated before his captains, Morgoth leans more heavily than ever on the sole lieutenant who can govern the southern war in his stead.",
                        "next": "enc_038",
                        "des": ("Guile_Candor", 0.50, "pTrust_Sauron", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pTrust_Sauron", 0.14),
                            ("p2Melkor_Fealty_Sauron", 0.14),
                            ("pRivalry_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Morgoth whispers through clenched teeth that Dorthonion's surviving forests must be choked into nightmare so no proud rebel ever looks down on Anfauglith again. You bow smoothly and accept full dominion over both the Pass of Sirion and the highlands east of it.",
                        "next": "enc_039",
                        "des": ("p2Melkor_Fealty_Sauron", 0.45, "Domination_Mercy", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("p2Melkor_Fealty_Sauron", 0.12),
                            ("pTrust_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Touching the searing, unhealing light-burn left by Ringil on Morgoth's foot teaches you more than a decade of study: once a spirit commits fully to one mortal-scaled shell, every scar becomes permanent history. You resolve never to risk your own person in vulgar duels.",
                        "next": "enc_038",
                        "des": ("Craft_Sorcery", 0.40, "pRead_Melkor", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pRead_Melkor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Loose your werewolf-packs over the ash the instant Fingolfin falls to seize the king's body and mock the Eagles.",
                "reactions": [
                    {
                        "text": "Your wolves lunge snapping toward the dead monarch, yet Thorondor's thunderous stoop scatters them howling across the cinders and bears Fingolfin cleanly beyond your jaws. Though the trophy escapes you, your savagery delights Morgoth's bruised pride and cements your terror across the southern marches.",
                        "next": "enc_039",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pTrust_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Draugluin's scarred hounds return licking stray drops of black Vala-blood and Elven silver from the crater-rims, wilder and crueler than before. You kennel them swiftly for the march southward — ready to make the Isle of Sirion howl under your banner.",
                        "next": "enc_038",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.12),
                            ("pAwe_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Seeing your packs recoil from a single stoop of Manwë's Great Eagle reminds you sharply that the Lords of the West still watch Beleriand from afar. You order your scouts eastward beneath the thick pine-canopy of Dorthonion where eagle-eyes cannot pierce.",
                        "next": "enc_039",
                        "des": ("pRead_Melkor", 0.40, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Melkor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Eonwe_Mercy_Sauron", -0.06),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Harvest the spilled shadow-ichor from Ringil's craters in obsidian phials before the wind cools it, studying wounded Vala-substance.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.00, "pRead_Melkor", "Greater Than or Equal To", 0.25),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.05, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Sealed in cold glass beneath your cloak, the smoking ichor pulses with terrifying potency — proof that even Morgoth's spilled essence can be distilled and governed by a steadier hand. You carry the phials south toward Tol Sirion like a private crown in waiting.",
                        "next": "enc_038",
                        "des": ("Ring_Anchor", 0.50, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("pRead_Melkor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Pouring even three drops of that dark essence into your wolf-pits turns ordinary hounds into towering dread-beasts whose eyes burn like coal. With such stock you turn toward Dorthonion's pines, ready to transform highland woods into living nightmare.",
                        "next": "enc_039",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "The glass burns cold against your ribs as you analyze how Ringil's Elven temper bit through Morgoth's black steel. Even in victory, you take to heart an Aulëan warning: superior craft can wound an immortal lord if arrogance leaves him exposed.",
                        "next": "enc_038",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRead_Melkor", 0.12),
                            ("pAwe_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_037",
        "title": "The Assault on Minas Tirith of Tol Sirion",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "Two winters after the Sudden Flame, Morgoth turns his scarred gaze down the narrow Pass of "
            "Sirion and grants you sole command of its conquest. Rising sheer from a green river-isle between "
            "the Shadowy Mountains and Dorthonion's dark eaves stands Minas Tirith — the gleaming watchtower "
            "Finrod Felagund raised in bright marble to guard the western road into Beleriand. Now Finrod's "
            "brother Orodreth commands its ramparts with thinned, exhausted companies while silver horns echo "
            "warning across the foaming rapids. No Balrog marches at your elbow today; this triumph belongs "
            "wholly to Gorthaur. As dusk bleeds purple across the gorge, Draugluin's bristling pack gathers "
            "along the western bank while your Orc-engineers wheel iron pontoons toward Finrod's bridge. "
            "You look up at the pale spire and decide how Tol Sirion shall fall."
        ),
        "options": [
            {
                "text": "Unleash an overwhelming tide of sorcerous dread ahead of your wolves so Orodreth's garrison breaks before steel meets stone.",
                "reactions": [
                    {
                        "text": "You pour cold, suffocating darkness across the rushing waters until the very stones of Finrod's tower seem to groan with despair. Elven archers drop their strung bows weeping; Orodreth sounds a ragged retreat across the southern causeway toward Nargothrond, yielding Tol Sirion intact beneath your unstained banner.",
                        "next": "enc_038",
                        "des": ("FairForm_Terror", -0.50, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("pAwe_Sauron", 0.14),
                            ("pTrust_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "The cloud of terror rolls past the island into the ravines of eastern Dorthonion, sending birds flapping blind through the firs. While Orodreth flees south in panic, you watch the highland woods drink your shadow and begin turning foul beneath the rising moon.",
                        "next": "enc_039",
                        "des": ("Morgoth_Echo", 0.45, "Craft_Sorcery", -0.35, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.12),
                            ("pAwe_Sauron", 0.10),
                            ("pResonance_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Taking Finrod's fortress with pure mental force rather than clumsy siege-rams delights your pride — proof that fear shaped with precision conquers what Gothmog's whips could only smash. Yet the psychic strain anchors a sharp fragment of your will into the island's cold granite.",
                        "next": "enc_038",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pRivalry_Sauron", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Execute a methodical night-crossing with iron pontoons and wolf-flankers, preserving Finrod's masonry unbroken.",
                "reactions": [
                    {
                        "text": "Your engineers lock chains across the foaming weir with quiet discipline while Draugluin's hounds scale the lower quay behind smoke-pots. Outmaneuvered on every stair, Orodreth withdraws southward to save his kin, leaving you an unscarred marble fortress engineered by Noldorin masters.",
                        "next": "enc_038",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("pAwe_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Even as your garrison secures the watchtower's drawbridge, your scouts track a stubborn band of mortal bowmen slipping eastward from the pass into Dorthonion's dense pines. You set wolf-pickets along the eastern ridge before the survivors can rally.",
                        "next": "enc_039",
                        "des": ("Order_Chaos", 0.40, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Running your bare palm over Finrod's luminous, seamless stonework fills you with a cold craftsman's appreciation. Unlike Morgoth, you do not shatter beauty merely because Elves raised it — you simply bend its clean geometry to serve a stronger sovereign.",
                        "next": "enc_038",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.04, ("Morgoth_Echo", -0.10, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("pRemorse_Sauron", 0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Send a fair-seeming herald to the bridge offering Orodreth safe passage south if he surrenders the tower unburned.",
                "reactions": [
                    {
                        "text": "Orodreth scorns your silver-voiced offer with trembling wrath, yet the uncanny calm of your masked envoy unnerves his younger soldiers far worse than howling Orcs. By midnight half the outer wall gives way to panic, and Finrod's brother flees south cursing your double tongue.",
                        "next": "enc_038",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.14),
                            ("pAwe_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "While parley holds Orodreth's eyes on the western arch, your silent wolf-packs ford the cold rapids downstream and cut off the mountain trail toward Dorthonion. The tower falls by dawn, though word of your honeyed treachery races ahead to Nargothrond and Doriath.",
                        "next": "enc_039",
                        "des": ("Guile_Candor", 0.45, "pAwe_Sauron", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pAwe_Sauron", 0.12),
                            ("pResonance_Sauron", 0.08),
                            ("pSuspicion_Annatar", 0.08),
                            ("pTrust_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Back beneath Thangorodrim, Gothmog's Balrog messengers sneer openly that you wasted silver words parleying with fleeing Elves instead of flaying them upon the bridge. Yet Morgoth cares little for bruised Balrog pride so long as the vital Pass of Sirion now wears his black seal.",
                        "next": "enc_038",
                        "des": ("pRivalry_Sauron", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRivalry_Sauron", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pTrust_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bind the white mist of Sirion itself into a phantom-song mimicking Finrod's fallen brothers to shatter Orodreth's nerve.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.15, "Craft_Sorcery", "Less Than or Equal To", 0.40),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", 0.10, "pAwe_Sauron", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Luminous ghosts shaped like Angrod and Aegnor drift weeping across the river-spray, crying that Nargothrond burns behind them. Orodreth staggers backward from the battlements in sheer grief-stricken dread, surrendering Minas Tirith to your howling pack without loosing a second volley.",
                        "next": "enc_038",
                        "des": ("Craft_Sorcery", -0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Guile_Candor", 0.14),
                            ("pAwe_Sauron", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "The cold, surgical mastery of grief-phantoms intoxicates your thoughts — why hammer stubborn marble with iron rams when longing itself unlocks every fortress gate? Turning your eyes east toward Dorthonion's darkened pines, you already plan how one remembered face will break Barahir's stubborn outlaws.",
                        "next": "enc_039",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pTrust_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Many leagues southward beyond the misty eaves of Doriath, Lúthien shudders at the cold, mocking cadence echoing down the river-water while great Huan growls low beside Celegorm's distant hunting-camp. Even at the apex of your triumph, unseen counter-notes are already waking against your song.",
                        "next": "enc_038",
                        "des": ("pDefiance_Sauron", 0.45, "pResonance_Sauron", 0.35, 0.05),
                        "coupling": "pResonance_Sauron",
                        "effects": [
                            ("pDefiance_Sauron", 0.12),
                            ("pResonance_Sauron", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Guile_Candor", 0.10),
                            ("pAwe_Sauron", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_038",
        "title": "Raising the Banner of Tol-in-Gaurhoth",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "The silver banners of Finarfin's house burn to grey curls on the bridge of Sirion, and in their "
            "place rises your own dark standard above the tall river-spire: Tol-in-Gaurhoth, the Isle of "
            "Werewolves. For the first time since the founding of Angband, you stand in a citadel wholly "
            "yours, far from Morgoth's brooding shadow and Gothmog's jealous eyes. Beneath the white marble "
            "halls you carve deeper granite pits echoing to the surge of the river, where Draugluin — eldest "
            "sire of werewolves — pads restless beside iron cages filled with fierce, unhoused spirits "
            "bound into lupine bone. From this single island-fortress you throttle the western highway between "
            "Hithlum and Nargothrond, watching every pass and forest-track. Now you must decide what kingdom "
            "you forge inside Finrod's stolen tower."
        ),
        "options": [
            {
                "text": "Turn Tol-in-Gaurhoth into a ruthless fortress of sorcery and werewolf-packs, binding fell spirits to guard every ford.",
                "reactions": [
                    {
                        "text": "You chant over iron bowls in the flooded cellars until disembodied spirits howl inside giant lupine hides, answering Draugluin's growl and your lifted hand alone. Soon the mere whisper of Tol-in-Gaurhoth freezes Elven couriers from Hithlum to Doriath, while your patrols drag a haunted mortal prisoner up from Dorthonion.",
                        "next": "enc_040",
                        "des": ("Craft_Sorcery", -0.50, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pAwe_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your dread-beasts prowl both banks of Sirion until neither beast nor bird dares sing within five leagues of the bridge. Standing at the spire's pinnacle with Draugluin coiled beneath your throne, you feel your own dark sovereignty settle heavy and complete over the valley.",
                        "next": "enc_041",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pTrust_Sauron", 0.10),
                            ("pDefiance_Sauron", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Binding unwilling spirits into wolf-flesh demands a steep necromantic price: your voice carries an iron rasp now when anger strikes, and Aulë's clear cadence recedes into distant memory. Yet no fortress in Beleriand stands more feared than your howling isle.",
                        "next": "enc_040",
                        "des": ("Morgoth_Echo", 0.45, "pRemorse_Sauron", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("pRemorse_Sauron", -0.12),
                            ("p2Aule_Hope_Mairon", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Build an austere imperial citadel of surveillance, watch-mirrors, and disciplined garrisons answering solely to you.",
                "reactions": [
                    {
                        "text": "You scrub away Orcish filth, rebuild Finrod's breached arches in sleek black basalt, and organize every beacon, bridge-toll, and river-patrol into clockwork order. From your clean map-chamber you track the last outlaw fires blinking in Dorthonion's pines and lay a patient snare for their weakest heart.",
                        "next": "enc_040",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Melkor_Fealty_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Tol-in-Gaurhoth becomes a cold, immaculate laboratory of dominion — proof that Mairon rules more cleanly in one river-tower than Morgoth rules from three smoking peaks. Even Morgoth's inspectors leave impressed, yet secretly uneasy at how little your fortress resembles Angband's chaos.",
                        "next": "enc_041",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("pRivalry_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Preserving Finrod Felagund's tall, vaulted observatory window at the summit lets you read the southern stars above Doriath without Angband's bitter smoke blinding your sight. Gazing across Melian's pale mist-wall, you plot a far subtler dominion of wills rather than crude slaughter.",
                        "next": "enc_041",
                        "des": ("FairForm_Terror", 0.40, "pResonance_Sauron", 0.35, 0.04, ("Domination_Mercy", 0.15, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pResonance_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Weave a deep harmonic anchor through the tower's foundation-stones so your own will resonates across every hall and dungeon.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.05, "Autonomy_Fealty", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "pRead_Melkor", "Greater Than or Equal To", 0.15),
                "reactions": [
                    {
                        "text": "Remembering Morgoth's fatal error of scattering his spirit across all Middle-earth, you bind only a calibrated resonance into Tol-in-Gaurhoth's central keystone — holding the tower by your singing will alone. Should a rival ever break that song, the stones themselves would know it.",
                        "next": "enc_041",
                        "des": ("Ring_Anchor", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("pDefiance_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "The resonant granite masonry amplifies every fearful breath and muttered prayer spoken inside your river-dungeons into crystalline clarity — a devastating instrument of interrogation the night your hunters drag a grief-broken mortal outlaw from Dorthonion's dark pines before your high iron chair.",
                        "next": "enc_040",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pAwe_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Tethering your power directly to the island's white tower gives you absolute mastery over Sirion's bridge — yet deep in your ribs you feel the quiet vulnerability of every anchored work: what holds your strength can also be challenged at its root.",
                        "next": "enc_041",
                        "des": ("pRead_Melkor", 0.40, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "pRead_Melkor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_039",
        "title": "Dorthonion Choked in Pine-Shadow",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "Eastward across the foaming Sirion, the sunlit pine-highlands of Dorthonion have rotted beneath "
            "your creeping spell into Taur-nu-Fuin — the Forest under Nightshade. Black fir-boughs lock out "
            "the sky, trails twist upon themselves in sickly green mist, and phantom voices whisper between "
            "dead roots until mortal woodsmen lose their wits. Most of the House of Bëor have fled or fallen "
            "since the Sudden Flame, yet twelve stubborn outlaws led by Barahir — wearing the green-eyed "
            "serpent-ring of Finrod Felagund — still defy Angband from some hidden refuge in the upper "
            "heaths. With Barahir ride his fierce young son Beren and a gaunt, grief-haunted hunter named "
            "Gorlim whose wife vanished in the sack. Morgoth demands the highlands swept spotless; your scouts "
            "report fresh boot-prints near a ruined homestead on the forest's rim."
        ),
        "options": [
            {
                "text": "Spin a delicate lamplit phantom of Gorlim's lost wife Eilinel inside his ruined cottage to draw him alive into your net.",
                "reactions": [
                    {
                        "text": "You study the hunter's lingering footprints with clinical patience: iron breaks bodies slowly, whereas desperate love opens a man's skull in a single glance. By midnight a pale, weeping illusion stands framed in warm window-light above the brambles — and Gorlim steps straight into your waiting chains.",
                        "next": "enc_040",
                        "des": ("Guile_Candor", 0.50, "Craft_Sorcery", -0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", 0.06),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your Orc-trackers snicker nervously at the eerie softness of the snare, unable to fathom why the Lord of Werewolves conjures warm hearth-light instead of burning the woods. Yet before dawn Gorlim kneels shivering in Tol-in-Gaurhoth without a single soldier lost.",
                        "next": "enc_040",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Shaping a dead woman's remembered tenderness out of cold river-mist leaves an odd, metallic bitterness along your tongue — a flicker of Aulëan distaste for hollow puppetry. Yet the sheer, bloodless elegance of turning mortal grief into an exact military lever proves utterly irresistible.",
                        "next": "enc_040",
                        "des": ("Domination_Mercy", 0.45, "pRemorse_Sauron", -0.35, 0.04, ("FairForm_Terror", 0.0, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("pRemorse_Sauron", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash sweeping rings of Orc-trackers and Draugluin's wolves to burn and scour every tarn across the plateau.",
                "reactions": [
                    {
                        "text": "Flaming pitch and howling packs sweep the heather for three freezing nights. Barahir's outlaws slip through the first cordon like mountain foxes, yet your hounds corner a lone straggler lingering near a collapsed hearth — Gorlim, dragged back alive to your island hall.",
                        "next": "enc_040",
                        "des": ("FairForm_Terror", -0.45, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Your wolves choke the southern ridges in fear until even the clear mirror of Tarn Aeluin grows ringed with patrol-fires. Driven into the last corner of Dorthonion, Barahir's band stands numbered on your slate — though one swift hunter's shadow eludes every net southward.",
                        "next": "enc_041",
                        "des": ("Morgoth_Echo", 0.45, "Order_Chaos", -0.30, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", -0.06),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pDefiance_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Blackening half the highland pine-timber merely to flush twelve starving mortal hunters out of the heather strikes you afterward as crude Morgothian waste. You call the fire-teams back across Sirion's bridge, swearing to hunt down the remaining outlaws with cleaner, quieter snares.",
                        "next": "enc_040",
                        "des": ("Order_Chaos", 0.40, "pRead_Melkor", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("pRead_Melkor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Seal the high passes with patient shadow-wards and let isolation and winter starve Barahir's band into betraying themselves.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.10, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "Domination_Mercy", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "You refuse to spend good soldiers chasing ghosts through pine-thickets; instead you choke every deer-run and spring-head with quiet patrol-towers. Within two moons hunger and loneliness peel away the most desperate heart among them, delivering Gorlim weeping to your outer watch.",
                        "next": "enc_040",
                        "des": ("Order_Chaos", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your cold encirclement leaves Taur-nu-Fuin silent as a tomb under winter fog. When the snare finally closes around Tarn Aeluin, Dorthonion stands wholly pacified — save one fierce young outlaw bearing Finrod's ring who leaps southward into the horror of Ered Gorgoroth.",
                        "next": "enc_041",
                        "des": ("Autonomy_Fealty", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pTrust_Sauron", 0.10),
                            ("pAwe_Sauron", 0.08),
                            ("pDefiance_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Observing how twelve desperate mortal men endure winter snow, creeping shadow, and utter hopelessness solely out of sworn fidelity to a fallen realm deepens your quiet fascination with the Secondborn: fragile as blown glass in body, yet strangely harder to break than Morgoth ever guessed.",
                        "next": "enc_040",
                        "des": ("pRead_Melkor", 0.40, "pRemorse_Sauron", 0.35, 0.04),
                        "coupling": "pRead_Melkor",
                        "effects": [
                            ("pRead_Melkor", 0.10),
                            ("pRemorse_Sauron", 0.06),
                            ("Order_Chaos", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_040",
        "title": "Gorlim the Unhappy and the Phantom of Eilinel",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the vaulted chamber of Tol-in-Gaurhoth, where cold river-mist curls past black iron braziers, "
            "Gorlim son of Angrim kneels in chains before your high seat. For days your Orc-gaolers worked "
            "him with pincers and bitter lashes and drew nothing but bloody silence — until you stepped down "
            "from the dais in a still, terrible calm and spoke the single name that unhinged his courage: "
            "Eilinel. Drawn back to his ruined cottage by the lamplit phantom of his lost wife, Gorlim did "
            "not break for pain, but for the aching shred of hope that she yet lived in your halls. Now he "
            "has whispered every hidden path to Barahir's refuge beside clear Tarn Aeluin — asking only one "
            "price in return: that you honor your vow and give him back to Eilinel. His eyes shine with "
            "pitiful, desperate faith as your guards await your sign."
        ),
        "options": [
            {
                "text": "Smile coldly, reveal that Eilinel is long dead, and slay Gorlim swiftly — keeping your literal word to reunite them.",
                "reactions": [
                    {
                        "text": "'Small price for so great a treachery,' you tell him, watching hope die inside his eyes before the blade falls. 'Depart now to Eilinel, for she is dead.' Your Orc-captains march straight to Tarn Aeluin by night, and the cruel precision of your jest echoes in mortal songs for an age.",
                        "next": "enc_041",
                        "des": ("Domination_Mercy", 0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pRemorse_Sauron", -0.12),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Your literal fulfillment of the vow leaves even Draugluin's captains hushed in awe: you never lied, you merely traded on a mortal's blindness. Yet as Gorlim's spirit flees the hall, a cold whisper warns that a betrayed man's ghost can still speak in dreams to the living.",
                        "next": "enc_041",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pDefiance_Sauron", 0.10),
                            ("pTrust_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "You order the sentence executed with clean, bloodless detachment — neither hot anger nor mocking pity ruffling your level voice. Barahir's hidden tarn is laid bare on your map, the letter of your oath is discharged to the syllable, and Tol-in-Gaurhoth closes another unruly account without disorder.",
                        "next": "enc_041",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Spare his broken body and cast him loose into Taur-nu-Fuin bearing the knowledge of Eilinel's death and his own treason.",
                "reactions": [
                    {
                        "text": "You tell him the cold truth without raising a knife, letting him stumble weeping back into the pine-darkness knowing he sold twelve friends for an empty ghost. Yet remorse drives the wretched man to warn Barahir's son Beren in his dying breath before your wolves overtake him.",
                        "next": "enc_041",
                        "des": ("Domination_Mercy", -0.45, "Guile_Candor", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("pDefiance_Sauron", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("Order_Chaos", -0.04),
                        ],
                    },
                    {
                        "text": "Letting a traitor live with his shame feels subtler than swift steel — a living sermon on the futility of resisting Angband. Your Orcs still butcher Barahir's camp by Tarn Aeluin, though Morgoth frowns when he hears you indulged even a sliver of theatrical forbearance.",
                        "next": "enc_041",
                        "des": ("FairForm_Terror", 0.40, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pTrust_Sauron", -0.06),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Watching wretched Gorlim crawl away across Sirion's bridge broken by nothing more than the weight of his own betrayed heart teaches you a colder lesson than any torture-iron: remembered guilt chains mortal minds far tighter than Angband's deepest bronze shackles ever could.",
                        "next": "enc_041",
                        "des": ("pRead_Melkor", 0.40, "Order_Chaos", 0.35, 0.04, ("Domination_Mercy", -0.15, -0.25)),
                        "coupling": "pRead_Melkor",
                        "effects": [
                            ("pRead_Melkor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Bind Gorlim's terror-broken spirit to your phantom-wards after death so his voice lures other fugitives down from the hills.",
                "reactions": [
                    {
                        "text": "You strike his throat beneath a dark incantation, trapping the bitter echo of his longing inside the stones of Tol-in-Gaurhoth. Thus the Necromancer's craft deepens: not content with breaking flesh, you turn even departed mortal sorrow into a sentry along the Sirion.",
                        "next": "enc_041",
                        "des": ("Craft_Sorcery", -0.50, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pRemorse_Sauron", -0.12),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "Draugluin's gaunt werewolves howl in chilling chorus from the flooded cellars as Gorlim's captured wraith settles trembling into the outer parapet. Barahir's remaining outlaws are butchered beside Tarn Aeluin before dawn, while a deeper, colder shadow blankets every road passing beneath your dark watchtower.",
                        "next": "enc_041",
                        "des": ("FairForm_Terror", -0.45, "Morgoth_Echo", 0.45, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("pTrust_Sauron", 0.12),
                            ("pAwe_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Tampering directly with an Atani fëa — meant by Ilúvatar to depart beyond the circles of the world — sparks a sharp, stinging recoil across your hands. You suppress the shudder, yet recognize you have crossed a boundary few Maiar ever dared touch.",
                        "next": "enc_041",
                        "des": ("p2Eonwe_Mercy_Sauron", -0.40, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("p2Eonwe_Mercy_Sauron", -0.12),
                            ("pRepentance_Sauron", -0.10),
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "[Fair-Guise Mercy] Grant him a swift, painless end inside a gentle illusion of Eilinel's sunlit hearth — cruelty polished into mercy.",
                "secret": True,
                "vis": make_metric_gate("FairForm_Terror", 0.25, "Guile_Candor", 0.35, 0.90, "Domination_Mercy", "Less Than or Equal To", 0.55),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "pRemorse_Sauron", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "You step down in luminous, gentle guise and wrap his final breath in warm summer lamplight so he passes smiling at an illusion of home — even as your silent blade ends his pulse. It is the purest distillation of Annatar before the name is born: domination dressed so tenderly that victims thank their executioner.",
                        "next": "enc_041",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.10, ("Domination_Mercy", 0.10, -0.30)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("pTrust_Annatar", 0.10),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Your guards stare baffled at the quiet, painless death — expecting blood and screams, finding instead a stillness colder than torture. You wipe your blade cleanly and dispatch the strike-force toward Tarn Aeluin, convinced that painless mastery outstrips brute hatred in every age.",
                        "next": "enc_041",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Even wrapped in soft illusion, the faint tremor of Gorlim's gratitude pricks an ancient nerve from Aulë's bright halls. You dismiss the unease before stepping onto the parapet, yet the memory of how easily mortals long for peace lingers quietly inside your calculations.",
                        "next": "enc_041",
                        "des": ("pRemorse_Sauron", 0.45, "p2Aule_Hope_Mairon", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.10),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_041",
        "title": "Master of the Pass of Sirion",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "The snare at Tarn Aeluin has snapped shut, and Barahir's outlaws lie cold beneath Dorthonion's "
            "dark heather. Yet when your Orc-captain kneels upon the marble floor of Tol-in-Gaurhoth, his "
            "tribute carries one ragged flaw: Barahir's son Beren was away scouting when the blow fell, "
            "tracked the killers alone through the night, slew your captain's vanguard to reclaim Finrod's "
            "serpent-ring, and vanished southward across the haunted precipices of Ered Gorgoroth toward "
            "Doriath. You dismiss the trembling Orc and ascend alone to the highest pinnacle of your island "
            "fortress. Below you Sirion rushes dark between snow-veiled cliffs; behind you Angband's smoke "
            "blots the northern stars; ahead, far down the misty valley, glimmers Melian's silver Girdle "
            "and the hidden road to Nargothrond. At the zenith of your First Age power — Lord of Werewolves, "
            "Master of Phantoms, Warden of the Pass — you set your watch for whoever next dares your bridge."
        ),
        "options": [
            {
                "text": "Tighten the werewolf-watch on Sirion's bridge and prepare to interrogate every covert traveler creeping north from Nargothrond.",
                "reactions": [
                    {
                        "text": "Draugluin's keenest sentries line every arch and reed-bed while your scrying-fires burn steady through the fog. You send word north that Dorthonion is broken and Sirion sealed — little guessing that an Elven king and a mortal son of Barahir will soon step straight beneath your tower in stolen Orc-helms.",
                        "next": "enc_042",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_act3_siege_beleriand"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pTrust_Sauron", 0.10),
                            ("pAwe_Sauron", 0.10),
                            ("p2Melkor_Fealty_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your relentless vigilance turns the river-pass into a trap of iron and shadow: not a stray wolf or hooded wanderer passes unweighed. Standing above the rushing water, you feel a cold thrill of anticipation — Finrod Felagund's house still owes you an accounting for this stolen spire.",
                        "next": "enc_042",
                        "des": ("pAwe_Sauron", 0.45, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pAwe_Sauron", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pDefiance_Sauron", 0.08),
                        ],
                        "activate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_act3_siege_beleriand"],
                    },
                    {
                        "text": "You seal your dispatches to Morgoth with measured deference while keeping your deepest intelligence-ledgers locked inside Tol-in-Gaurhoth. Whatever storm breaks next out of Doriath or Nargothrond, you intend to meet it as a sovereign power in your own right.",
                        "next": "enc_042",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Melkor_Fealty_Sauron", 0.06),
                        ],
                        "activate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_act3_siege_beleriand"],
                    },
                ],
            },
            {
                "text": "Send dark scouts down to the borders of Doriath to trace Beren's trail and probe the quiet songs stirring inside Menegroth.",
                "reactions": [
                    {
                        "text": "Your shadow-birds wheel along the silver edge of Melian's Girdle, catching strange rumors of a mortal fugitive standing before Thingol's throne and speaking mad words of a Silmaril. You smile into the cold dusk: if pride drives them north, every road to Angband runs right past your bridge.",
                        "next": "enc_042",
                        "des": ("Guile_Candor", 0.50, "pResonance_Sauron", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pResonance_Sauron", 0.12),
                            ("pDefiance_Sauron", 0.10),
                            ("pRead_Melkor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                        "activate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_act3_siege_beleriand"],
                    },
                    {
                        "text": "Among the whispers drifting north from Doriath comes a clearer, sharper chime — the voice of Melian's own daughter Lúthien, and beside her the deep baying of a hound born in Valinor. For an instant your hand tightens on the stone parapet as old prophecies prick your memory.",
                        "next": "enc_042",
                        "des": ("pDefiance_Sauron", 0.45, "Morgoth_Echo", 0.35, 0.06, ("FairForm_Terror", -0.10, -0.25)),
                        "coupling": "pResonance_Sauron",
                        "effects": [
                            ("pDefiance_Sauron", 0.14),
                            ("pResonance_Sauron", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                        "activate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_act3_siege_beleriand"],
                    },
                    {
                        "text": "Tracking Beren's impossible passage over Ered Gorgoroth convinces you that mortal desperation is the one force Morgoth never truly understood. You sharpen both your wolf-packs and your songs of power, waiting for the hunter to walk back north into your valley.",
                        "next": "enc_042",
                        "des": ("Domination_Mercy", 0.40, "pDread_Sauron", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pAwe_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                        "activate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_act3_siege_beleriand"],
                    },
                ],
            },
            {
                "text": "Practice the ancient Songs of Mastery in the spire's high vault, tuning your voice to break even Noldorin enchantment.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.55, "Autonomy_Fealty", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.00, "Guile_Candor", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Alone beneath the cold stars, you weave syllables of uncovering, betrayal, and chains — sharpening a terrible counter-music against every fair guise an Elf might wear. When a band of strangely silent Orcs soon crosses Sirion's fog below, your voice will be ready to peel their masks to the bone.",
                        "next": "enc_042",
                        "des": ("Craft_Sorcery", -0.45, "Domination_Mercy", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Domination_Mercy", 0.12),
                            ("pAwe_Sauron", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                        ],
                        "activate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_act3_siege_beleriand"],
                    },
                    {
                        "text": "Blending Aulëan cadence with Angband's iron resonance gives your song an eerie double edge — able to summon beauty and snap it into horror within a single breath. You step out onto the watch-balcony, wholly ready for the trials of Tol-in-Gaurhoth.",
                        "next": "enc_042",
                        "des": ("FairForm_Terror", 0.40, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.12),
                            ("pResonance_Sauron", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                        "activate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_act3_siege_beleriand"],
                    },
                    {
                        "text": "Deep beneath your dark harmony, one clear, stubborn echo of the First Theme refuses to break — reminding you that you were once Mairon, and that even at Tol-in-Gaurhoth's height, a greater music still waits to test your pride.",
                        "next": "enc_042",
                        "des": ("pRemorse_Sauron", 0.40, "pResonance_Sauron", 0.40, 0.05),
                        "coupling": "pResonance_Sauron",
                        "effects": [
                            ("pRemorse_Sauron", 0.08),
                            ("pResonance_Sauron", 0.10),
                            ("pRepentance_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                        "activate_spools": ["spool_act4_tol_in_gaurhoth"],
                        "deactivate_spools": ["spool_act3_siege_beleriand"],
                    },
                ],
            },
        ],
    },
]


def get_act3_encounters(start_index: int = 26) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_act3_siege_beleriand",
        specs=ACT3_SPECS,
        start_creation_index=start_index,
        act_num=3,
    )
