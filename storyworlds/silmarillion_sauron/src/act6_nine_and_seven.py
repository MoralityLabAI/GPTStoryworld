#!/usr/bin/env python3
"""Act VI · The Nine, The Seven & Shadow of the East (enc_071 .. enc_082).
From the bitter retreat through Calenardhon after the Gwathló through the forging
of the Nazgûl, the stubborn defiance of Aulë's Dwarves, the imperial ordering of
Rhûn and Harad, the schism of Númenor, Ar-Pharazôn's golden armada at Umbar, and
Sauron's audacious unarmed descent from Barad-dûr."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


ACT6_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_071",
        "title": "Retreat Through Calenardhon — The Lesson of Sea-Power",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Ring_Anchor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Rain drives slantwise across the empty green plains of Calenardhon as your broken host "
            "limps southeast from the blood-choked fords of the Gwathló. Behind you, Eregion lies in "
            "smoking ruin and Celebrimbor's banner hangs torn — yet the victory tastes of cold ash. "
            "You had measured Gil-galad's spears to the last shaft; you had not reckoned on the white "
            "sails of Tar-Minastir and Admiral Ciryatur pouring up the Greyflood like a tidal wall of "
            "steel bows and seven-foot mariners. Scarce a guard of black-armored Orcs remains beside "
            "your stirrup as the jagged teeth of the Ephel Dúath rise ahead. Still, upon your gloved "
            "finger the One Ring pulses steady as magma, and inside an iron coffer strapped to your "
            "saddle rest Sixteen Great Rings wrested from Ost-in-Edhil. Sea-power barred the West; "
            "the East and South lie unguarded. As Mordor's black gates open, you decide which lesson "
            "of the Gwathló will govern the coming millennium."
        ),
        "options": [
            {
                "text": "Catalog every flaw of your Eriador campaign and turn immediately to mortal kings whose hunger outstrips their wisdom.",
                "reactions": [
                    {
                        "text": "Inside Barad-dûr's obsidian map-room you pin Númenórean sea-charts beside the eastern river-valleys. Elves resist chains through memory and pride, yet mortal kings live in terror of the grave. With Nine rings tuned to the One, you will raise servants who never break when white sails appear on the horizon.",
                        "next": "enc_072",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pRead_Pharazon", 0.12),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Defeat strips away the last lingering vanity of your fair-tongued Eregion triumph. Watching cold rain wash gray soot from your scorched gauntlets across the rolling grass, you resolve never again to spend iron legions where nine subtle rings can hollow out proud mortal kingdoms from their golden thrones downward.",
                        "next": "enc_072",
                        "des": ("Guile_Candor", 0.45, "pRead_Pharazon", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pDread_Sauron", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "A scarred Easterling chieftain rides silently beside your stirrup across the flooded meadows, stunned that you neither execute retreating captains nor howl like Morgoth in blind defeat. Your glacial composure amid the wreck of Eriador wins fierce, lasting devotion throughout the surviving vanguard of Mordor.",
                        "next": "enc_072",
                        "des": ("Autonomy_Fealty", 0.40, "pRivalry_Sauron", -0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pRivalry_Sauron", -0.08),
                            ("Domination_Mercy", -0.04),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Look first to the Seven Rings and the iron-rich halls of the Dwarves, whose forges could match Númenórean steel.",
                "reactions": [
                    {
                        "text": "Before you seek mortal captains, your mind turns back to Aulë's other heirs beneath the mountains. Khazad-dûm's gates closed behind the Noldor at the height of battle, proving the Naugrim prize their own stone above Elven quarrels. Bind their Seven Houses, and western bronze will never outmatch Mordor's iron.",
                        "next": "enc_073",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.35, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("p2Aule_Hope_Mairon", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Handling the Seven gem-set bands beside Orodruin's vents, you feel the lingering signature of Celebrimbor's hammer-strokes. Even in defeat you admire the craftsmanship — and vow to turn Aulë's stubborn children into the armored anvil of your eastern dominion.",
                        "next": "enc_073",
                        "des": ("Ring_Anchor", 0.45, "pRead_Celebrimbor", 0.35, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Celebrimbor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pRemorse_Sauron", -0.04),
                        ],
                    },
                    {
                        "text": "Your surviving Orc-captains mutter bitterly that the Dwarves slew half their black-armored kin outside Moria's west gate, yet you silence them with one raised iron hand. Blind hatred wastes good ore; cool, patient calculation turns stubborn ancient enemies into tributary smiths serving your eastern design.",
                        "next": "enc_073",
                        "des": ("Domination_Mercy", 0.35, "FairForm_Terror", 0.35, 0.04, ("Morgoth_Echo", 0.0, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("pRivalry_Sauron", 0.06),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Swear an oath of cold vengeance against Westernesse upon the blackened stones of Dagorlad, vowing to shatter their pride from within.",
                "reactions": [
                    {
                        "text": "The One Ring flares crimson in the dusk above the dead marshes as you speak a quiet vow against the Isle of Gift. You will never meet Ciryatur's ships on open water again — instead you will poison the sea-kings' pride until they sail straight into their own doom.",
                        "next": "enc_072",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Standing amid rain-beaten reeds along the marches of Dagorlad, you recall how Melkor once raged impotently at the Sundering Sea while the Valar stood beyond reach. You smile without warmth: unlike Morgoth, you know that mortal arrogance builds its own golden bridge straight toward self-inflicted ruin.",
                        "next": "enc_073",
                        "des": ("pRead_Melkor", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Melkor", 0.12),
                            ("Guile_Candor", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pThrall_Zigur", 0.08),
                        ],
                    },
                    {
                        "text": "Black thunder rolls down from Mount Doom in answer to your oath, sending carrion crows wheeling over the Anduin. Far to the west in Lindon, Gil-galad wakes from uneasy sleep sensing that the shadow has merely coiled tighter.",
                        "next": "enc_072",
                        "des": ("FairForm_Terror", -0.40, "pDread_Sauron", 0.40, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("pDread_Sauron", 0.12),
                            ("pSuspicion_Annatar", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Inspect captured Númenórean wreckage along the Greyflood's edge, reverse-engineering their steel hulls and coastal supply lines.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("pRead_Pharazon", "Greater Than or Equal To", 0.10, "Autonomy_Fealty", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "By lantern-light you measure the laminated timber ribs and tempered hollow-ground arrow-tips salvaged from a stranded Númenórean galley. Their craft approaches the Noldor's finest — proof that Westernesse can only be unmade by turning its kings' own minds against the Valar who taught them.",
                        "next": "enc_073",
                        "des": ("Craft_Sorcery", 0.45, "pRead_Pharazon", 0.45, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pRead_Pharazon", 0.14),
                            ("Order_Chaos", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Beneath a drowned mariner's salt-stiffened tunic you uncover a silver harbor-ledger tallying timber-leases stripped from Minhiriath and heavy tribute quotas exacted from coastal tribes. The Sea-Kings of Westernesse are no longer benevolent teachers as in Aldarion's youth; imperial greed has already taken root in their western harbors.",
                        "next": "enc_072",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pRead_Pharazon", 0.12),
                            ("pThrall_Zigur", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Even while admiring the flawless timber joinery of their stranded hull, you sense the quiet ache of mortality inside the somber elegies engraved upon their bronze sword-hilts. Proud men who carve prayers against gray old age onto their weapons are half-conquered before the first emissary knocks.",
                        "next": "enc_072",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("FairForm_Terror", 0.08),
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
        "id": "enc_072",
        "title": "Choosing the Nine Mortal Kings",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Nine rings of pale gold and elf-wrought mithril lie in a crescent upon black basalt inside "
            "the highest vault of Barad-dûr, each humming with a faint harmonic tuned beneath the pitch "
            "of mortal hearing to the One upon your hand. Before you spread scrolls gathered by silent "
            "couriers from every coast and steppe of Middle-earth: proud colonial lords of Númenórean "
            "blood ruling walled havens in the South, impatient with the graying of their beards; "
            "Khamûl, a ruthless war-prince of the Easterlings beside the inland sea of Rhûn; sorcerer-kings "
            "of Haradwaith and iron-crowned border chieftains who despise the distant lords of Lindon. "
            "Elves heard your thought the instant you spoke the Binding Verse, yet Men are swift to die "
            "and fierce to grasp whatever promises to lengthen their fleeting hour. You weigh how to "
            "place the Nine."
        ),
        "options": [
            {
                "text": "Distribute the Nine evenly across great warriors, sorcerers, and coastal princes — three of Númenórean blood and Khamûl foremost in the East.",
                "reactions": [
                    {
                        "text": "You balance your council with an architect's eye: three towering lords of Westernesse to pierce the maritime havens, Khamûl to weld the horse-lords of Rhûn, and five dark kings of the southern roads. None suspect the quiet phase-lock turning their crowns into extensions of your will.",
                        "next": "enc_074",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Each recipient receives his ring wrapped in fair counsel tailored to his private hunger — ageless strength for the sea-lords, unbreakable dominion over rival clans for Khamûl. Within a decade, nine banners move across the continent in silent geometric harmony.",
                        "next": "enc_074",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pThrall_Zigur", 0.08),
                            ("p2Elendil_Weakness_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Even as the nine couriers depart through Mordor's eastern passes, your gaze drifts back to the remaining seven rings in your iron coffer. Mortal men will bend quickly; Aulë's Dwarves beneath the roots of the mountains will prove a sharper test.",
                        "next": "enc_075",
                        "des": ("Craft_Sorcery", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Aule_Hope_Mairon", -0.04),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Deliver the Nine yourself in luminous fair guise as Tar-Mairon, offering immortal wisdom to cure the swift decay of mortal realms.",
                "reactions": [
                    {
                        "text": "Clad in silver-white raiment untouched by smoke, you enter marble palaces in Umbar's hinterland and gilded tents by Rhûn as a radiant messenger of the Valar's forgotten mercy. Kings weep with gratitude as they slip the bright bands over their knuckles, blind to the cold filament coiling around their fëar.",
                        "next": "enc_074",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.10),
                            ("pThrall_Zigur", 0.12),
                            ("pSuspicion_Annatar", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "For a fleeting evening beside a dying Easterling king's bedside, you feel a perverse echo of Aulëan pity at how briefly mortal genius burns before turning to dust. Then you slide the ring onto his hand and watch his pulse steady into yours.",
                        "next": "enc_074",
                        "des": ("Domination_Mercy", -0.35, "pRemorse_Sauron", 0.35, 0.04, ("FairForm_Terror", 0.35, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.04),
                            ("FairForm_Terror", 0.10),
                            ("pRemorse_Sauron", 0.06),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Whispers of a radiant eastern benefactor bearing rings of ageless preservation soon drift northward along the Great River to the stone doors of Khazad-dûm. Suspicious Dwarf-wardens remember the burning of Eregion, sharpen their mattocks beneath the snow-peaks, and double-bar their inner halls against smooth-tongued strangers.",
                        "next": "enc_075",
                        "des": ("pSuspicion_Annatar", 0.40, "pRead_Elendil", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pSuspicion_Annatar", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pRead_Elendil", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Steep the Nine in dark sorcery beneath Orodruin first, sharpening their terror so each bearer becomes a living dread-weapon.",
                "reactions": [
                    {
                        "text": "You draw the nine Elf-wrought bands slowly through black volcanic fume beneath Mount Doom, twisting Celebrimbor's subtle preservation spells into predatory shadow-hunger. When the nine mortal kings slip them onto their fingers, their sorcery swells overnight, turning whole river-provinces pale at the first blast of their iron trumpets.",
                        "next": "enc_074",
                        "des": ("Craft_Sorcery", -0.45, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "The dark volcanic tempering scorches away half the delicate harmonic balance of Eregion's gold, accelerating the mortal bearers' slide into cold shadow. You gain terrifying marshals centuries sooner than originally planned, though subtle courtly diplomacy will no longer sit easily upon their chill, mail-gloved gauntlets.",
                        "next": "enc_074",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("pRivalry_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Bitter black smoke from your volcanic rite drifts far northward across the windy passes of the Misty Mountains. Keen-eared Dwarf-smiths tending the deep forges of Durin's Folk recognize the harsh metallic resonance of Angband's old furnaces and harden their stubborn hearts against every emissary you send.",
                        "next": "enc_075",
                        "des": ("pRemorse_Sauron", -0.40, "Order_Chaos", -0.30, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pRemorse_Sauron", -0.10),
                            ("p2Aule_Hope_Mairon", -0.10),
                            ("pDread_Sauron", 0.10),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Target the proudest Númenórean colonial governors first, crafting their three rings to amplify envy of the Undying West.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "pRead_Pharazon", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.00, "p2Pharazon_Fear_Valar", "Greater Than or Equal To", 0.10),
                "reactions": [
                    {
                        "text": "Three high-born sea-lords of Elros's blood accept the shimmering bands in secret chambers overlooking the southern bays. Their dread of fading hair and brittle bone turns into burning fury against the Valar — and the fiercest of them begins studying the black arts of the North.",
                        "next": "enc_074",
                        "des": ("pRead_Pharazon", 0.45, "p2Pharazon_Fear_Valar", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Pharazon", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("pThrall_Zigur", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Through those three high-born Númenórean minds you peer directly into the marble intrigue of Armenelos: every jealous court faction, every whispered heresy muttered against the Valar's Ban, and every royal shipbuilding ledger laid open before you as though you already walked the white terraces of Westernesse.",
                        "next": "enc_074",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Elendil", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Before the three colonial sea-lords fade wholly into the Unseen World, their merchant-captains carry dazzling rumors of your unmatched mineral wealth and deep-earth craft into the fortified Dwarf-markets of the East, subtly smoothing the road for your next gambit among Aulë's Seven Houses.",
                        "next": "enc_075",
                        "des": ("Craft_Sorcery", 0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("pRead_Pharazon", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_073",
        "title": "Seven Rings for the Stone-Halls of Aulë's Children",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "Far beneath Caradhras's snow-horns and eastward into the red iron spires of the Orocarni, "
            "the Seven Fathers' heirs hammer mithril and gold in echoing delvings lit by crystal lamps. "
            "You know their bloodline better than any spirit east of the Sea, for it was your own former "
            "master Aulë who carved them in secret beneath the mountains to endure Melkor's malice. "
            "Hard-headed, secretive, slow to trust, they kept their gates barred when Eregion burned; "
            "even Durin's line claims their own ring came straight from Celebrimbor's friendship rather "
            "than your hand. Yet every one of the Seven bears the deep alloy-coupling you taught the "
            "Gwaith-i-Mírdain. Seven dark-gemmed bands await dispatch to the stone-halls of the Longbeards, "
            "Broadbeams, Ironfists, and eastern clans. How do you test Aulë's stubborn workmanship?"
        ),
        "options": [
            {
                "text": "Dispatch masked merchant-smiths offering the Seven as pledges of non-aggression and shared mineral rights across the eastern peaks.",
                "reactions": [
                    {
                        "text": "The Dwarf-lords inspect your envoys' ingots with suspicious eyes, yet the sheer purity of the seven rings silences their council-halls. Greed for deeper mithril-veins outweighs caution; one by one the Seven Houses lock the bands onto thick, calloused fingers while you listen through the One for their thoughts to bend.",
                        "next": "enc_074",
                        "des": ("Guile_Candor", 0.45, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("p2Aule_Hope_Mairon", 0.04),
                        ],
                    },
                    {
                        "text": "Even as your masked envoys seal copper trade-tallies with the Ironfists and Blacklocks beneath the red spires of the Orocarni, your keen-eyed surveyors quietly map every eastern caravan pass linking deep mountain iron to the windy steppes of Rhûn — laying the logistic spine of an empire.",
                        "next": "enc_076",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Through the One Ring you feel a jarring shock as the Dwarf-kings don the Seven: their minds ring back like cold granite struck by a chisel, fiercely resisting the leash. Yet a fiery hunger for gold blazes instantly behind their eyes.",
                        "next": "enc_074",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pRead_Celebrimbor", 0.08),
                            ("pRemorse_Sauron", -0.04),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Flood the eastern passes with armed heralds, offering each Dwarf-house a stark choice: accept a Ring of alliance or watch Orc-legions starve their trade roads.",
                "reactions": [
                    {
                        "text": "Steel helmets gleam along every mountain defile while your black banners snap in the frost. Too pragmatic to waste their halls in a needless siege, the four eastern clans accept the rings with stony silence — though Durin's West-gate answers only with drawn bolts and cold contempt.",
                        "next": "enc_076",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pDread_Sauron", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Your grim show of Mordor's iron breaks the ancient barter-alliance between the eastern Dwarf-mansions and the horse-riding Men of the northern plains, funneling smelted copper, mountain coal, and seasoned mercenary bands directly toward your newly fortified supply-depots rising along the shores of Rhûn.",
                        "next": "enc_076",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pRivalry_Sauron", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Open coercion only sharpens the Khazad's legendary, granite-hearted obstinacy. Watching bearded Dwarf-lords refuse to flinch beneath your iron threats reminds you uncomfortably of Aulë's own unyielding anvil in the Dawn of Days — prompting you to lean all the harder upon your fading mortal Nine.",
                        "next": "enc_074",
                        "des": ("Autonomy_Fealty", 0.40, "p2Aule_Hope_Mairon", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("p2Aule_Hope_Mairon", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Walk to the eastern iron-gates yourself as a master smith of Aulë's own lore, testing whether craft-brotherhood can bend what iron cannot.",
                "vis": make_metric_gate("Craft_Sorcery", 0.40, "FairForm_Terror", 0.25, 0.95, "Order_Chaos", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", -0.45, "Guile_Candor", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "Speaking Khuzdul cadences remembered from the first age of Aulë's secret forge, you startle the grey-bearded lords of the Red Mountains into hushed awe. They accept the seven rings as tribute from an older master — though even your voice cannot soften the stubborn core Aulë hammered into their fëar.",
                        "next": "enc_076",
                        "des": ("Craft_Sorcery", 0.50, "FairForm_Terror", 0.40, 0.08, ("pRemorse_Sauron", 0.15, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Standing amid clean roaring furnaces beside bearded Dwarf-smiths who love living stone and bright ore without desiring to conquer the sky above them, an unwelcome memory of Mairon's vanished innocence brushes your mind. You depart swiftly before old sentiment dulls the crisp edge of your imperial ledger.",
                        "next": "enc_074",
                        "des": ("pRemorse_Sauron", 0.45, "p2Aule_Hope_Mairon", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.12),
                            ("p2Aule_Hope_Mairon", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Even under a fair mask, you use the parley to inspect their secret ventilation shafts and vault-locks. Should the Seven fail to enslave the Khazad, you now know exactly where their mountain hoards lie ripe for older predators.",
                        "next": "enc_076",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_074",
        "title": "The First Fading of the Nazgûl",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.95, "Domination_Mercy", "Greater Than or Equal To", -0.95),
        "prose": (
            "Five centuries turn beneath a reddening sun, and in the dim colonnade of Barad-dûr nine "
            "tall figures kneel where living kings once stood in scarlet wool and beaten gold. The "
            "mortal years they thought they had cheated did not vanish; the Rings merely stretched their "
            "brief fëar thinner and thinner until flesh grew translucent and slipped wholly into the "
            "Unseen World. Now only black robes give them outline to mortal eyes, though to your Maia "
            "sight they burn pale and terrible in ancient royal crowns — the Úlairi, the Nazgûl, "
            "your Ringwraiths. Foremost kneels a towering lord of Númenórean blood, crowned in "
            "invisible frost, with Khamûl of the East at his left heel. Unlike Gothmog's brawling "
            "Balrogs or fickle Orc-chieftains, these nine wills vibrate in pure resonance with the One "
            "Ring. Yet terror bleeds off them like winter rot. You decree how the Nine shall serve."
        ),
        "options": [
            {
                "text": "Take back their Nine rings into your own vault and bind their phantom wills as disciplined marshals of your eastern empire.",
                "reactions": [
                    {
                        "text": "One by one the pale hands surrender their shining bands into your palm, sealing their servitude beyond rebellion or theft. Without a whisper of rivalry, the Witch-king and Khamûl ride forth to enforce your tribute-rolls and drill ten provinces into flawless obedience.",
                        "next": "enc_077",
                        "des": ("Order_Chaos", 0.50, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pRivalry_Sauron", -0.10),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Holding nine resonant wraith-threads within one gloved hand feels like conducting an immense orchestra of cold iron across a silent continent. No mortal governor dares embezzle tribute-grain or defy your eastern census when a tall hooded shadow might glide soundlessly across his marble threshold before dawn.",
                        "next": "enc_077",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Yet as you lock the Nine into your iron chest, the contrast with the stubborn Seven rankles like a pebble in your boot. Before declaring yourself King of Men, you turn your gaze north toward Durin's unbent halls.",
                        "next": "enc_075",
                        "des": ("Craft_Sorcery", 0.35, "pRead_Celebrimbor", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.08),
                            ("p2Aule_Hope_Mairon", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash the Nine openly along the western marches and coastal roads so Men learn a new, marrow-deep dread of Mordor.",
                "reactions": [
                    {
                        "text": "Black steeds burst from the Morannon at moonrise, their riders' thin shrieks freezing blood in every watchtower from the Anduin to Minhiriath. Coastal garrisons abandon whole forts without loosing a dart; the Dark Years gain a name that mothers whisper only behind bolted shutters.",
                        "next": "enc_077",
                        "des": ("FairForm_Terror", -0.50, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("pDread_Sauron", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "The pale Witch-king shatters three defiant coastal warbands in a single fog-choked night merely by lifting his cold sword beneath the stars, yet the terrifying spectacle also jolts the complacent Númenórean colonial governors into fortifying Umbar and Pelargir behind towering double walls of cut stone.",
                        "next": "enc_077",
                        "des": ("pDread_Sauron", 0.45, "pRead_Elendil", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pDread_Sauron", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("pRead_Elendil", 0.10),
                            ("pSuspicion_Annatar", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Watching whole armored tribes scatter in screaming panic at the Nine's approach convinces you to test the same phantom dread against the stubborn stone-gates of Aulë's Dwarves — dispatching Khamûl of the East northward with black riders toward the frozen passes of the Grey Mountains.",
                        "next": "enc_075",
                        "des": ("Domination_Mercy", 0.45, "Craft_Sorcery", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Veil the Nine in cloaks of subtle glamour and station them as unseen watchers beside the courts of coastal lords and eastern princes.",
                "reactions": [
                    {
                        "text": "Rather than squandering their phantom nature on crude terror, you wrap the Úlairi in illusion and whispered intrigue. The three Númenórean wraiths slip through Umbar's shadow-alleys untouched by mortal eyes, feeding dark dreams straight into ambitious captains' pillows.",
                        "next": "enc_077",
                        "des": ("Guile_Candor", 0.50, "pThrall_Zigur", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pThrall_Zigur", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Hidden behind velvet curtains in Rhûn and Harad, your nine ghosts ensure no succession crisis or peasant revolt ever matures beyond a whisper. Your empire runs like oiled brass while western chroniclers barely glimpse who pulls the wires.",
                        "next": "enc_077",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Two veiled wraiths linger invisibly outside the heavily barred eastern trade-gates of the Khazad, returning to Barad-dûr with a troubling puzzle: the Seven Dwarf-lords wear their dark-gemmed rings openly in broad forge-light, growing neither pale nor obedient by a single stubborn hair.",
                        "next": "enc_075",
                        "des": ("pRead_Celebrimbor", 0.40, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pRead_Celebrimbor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave the Witch-king a calculated sliver of tactical autonomy, tuning his crown-resonance to think like a general rather than a hollow puppet.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.10, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.05, "Domination_Mercy", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "You loosen one harmonic thread in the chief wraith's binding so his Númenórean strategic intellect survives intact beneath absolute loyalty. Unlike Morgoth's screaming beasts, the Witch-king rises as a cold, lucid prince of war who anticipates enemies ten leagues ahead.",
                        "next": "enc_077",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.45, 0.08, ("Domination_Mercy", 0.25, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("pRivalry_Sauron", -0.08),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "The Witch-king bows his unseen frost-crown with eerie courtly grace, offering you a chilling strategic insight into his former countrymen across the sea: Westernesse fears no eastern lance or fortress, only the cold gray shadow of death creeping quietly into its royal bedchambers.",
                        "next": "enc_077",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "pRead_Pharazon", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("pRead_Pharazon", 0.12),
                            ("pThrall_Zigur", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "At his first shadowed staff-briefing in Barad-dûr, the Witch-king calmly spreads a carved stone map of Moria before your iron seat, warning that Aulë's Dwarves have shrugged off the Seven and must be boxed inside their own gold-fever before you march west.",
                        "next": "enc_075",
                        "des": ("Craft_Sorcery", 0.40, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pRead_Elendil", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_075",
        "title": "Stubborn Durin's Folk and the Dragon-Lure of Gold",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.95, "Morgoth_Echo", "Greater Than or Equal To", -0.95),
        "prose": (
            "A rare, stinging check disrupts your immaculate ledgers: Aulë's craft has outlasted your "
            "chain. Across the deep halls of Khazad-dûm, the Grey Mountains, and the iron ridges of "
            "the Orocarni, not a single Dwarf-lord has faded into the Unseen World, nor bent his knee "
            "when you struck the One Ring's summons across the dark. Aulë forged the Khazad in times of "
            "peril to withstand Morgoth's domination; their spirits refuse to be turned to shadow, "
            "shrugging off your command like rain off granite. Yet your spies report a compensating "
            "rot: each of the Seven Rings has kindled an insatiable, feverish lust for gold and bright "
            "gems, piling up seven towering mountain-hoards whose metallic scent drifts northward toward "
            "the cold-drakes and fire-worms still brooding in the Withered Heath. How do you answer "
            "Aulë's stubborn masterpiece?"
        ),
        "options": [
            {
                "text": "Accept the failure gracefully and isolate Khazad-dûm through gold-fever, ensuring Durin's Folk never again march to aid Lindon.",
                "reactions": [
                    {
                        "text": "You tilt your balance-sheet without wasting a single Orc-regiment against Moria's impossible doors. Let Durin's heirs dig ever deeper for mithril and lock their wealth behind jealous bars; an inward-gazing Dwarf-kingdom leaves Gil-galad's flank bare while your real titles take shape across Middle-earth.",
                        "next": "enc_077",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("p2Elendil_Weakness_Sauron", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Studying how Aulë's design deflected your ring-harmonics brings a grudging flash of admiration for your old master. You note the exact resonance difference in your black grimoire — then pivot your gaze westward toward the Númenórean havens where softer wills await.",
                        "next": "enc_078",
                        "des": ("Craft_Sorcery", 0.45, "p2Aule_Hope_Mairon", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("p2Aule_Hope_Mairon", 0.08),
                            ("pRemorse_Sauron", 0.06),
                            ("pRead_Pharazon", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your smooth-tongued eastern tax-farmers quietly purchase immense heaps of surplus ironwork, spearheads, and tempered mail from the gold-drunk Dwarf-clans of the Orocarni at steep discounts — turning Aulë's unbent, proud children into unwitting armorers equipping Mordor's own legions for the western marches.",
                        "next": "enc_077",
                        "des": ("Autonomy_Fealty", 0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.06),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Strike back in wrath — send Orc-raiders to choke the mountain passes and hunt down every Ring-bearer who dares walk beneath open sky.",
                "reactions": [
                    {
                        "text": "Your wounded pride refuses to let Aulë's defiance go unanswered. Black cohorts choke the high passes of the Misty Mountains, ambushing Dwarf-caravans and swearing a blood-feud that echoes in stone-halls for an age — though Moria's gates hold grimly shut.",
                        "next": "enc_077",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pRemorse_Sauron", -0.12),
                            ("p2Aule_Hope_Mairon", -0.12),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your bitter mountain skirmishes recover not a single one of the Seven Rings, yet they school your surviving Orc-captains in relentless siegecraft along wind-scoured cliffs. Meanwhile, dark tales of Dwarf-blood staining the high passes drift down the Anduin to Pelargir, confirming Elendil's worst fears about the East.",
                        "next": "enc_078",
                        "des": ("pDread_Sauron", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pDread_Sauron", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pRead_Elendil", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", -0.04),
                        ],
                    },
                    {
                        "text": "Even your pale Nazgûl captains advise against bleeding Mordor's disciplined legions against impervious dwarven granite when softer, richer mortal prizes lie wholly exposed along the southern coasts. Grinding your teeth, you recall the battered mountain regiments and channel your wounded fury into imperial proclamation.",
                        "next": "enc_077",
                        "des": ("Order_Chaos", 0.35, "pRivalry_Sauron", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("pRivalry_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Breathe whispers of seven bursting treasuries northward into the Withered Heath, waking Morgoth's stray dragons to do what rings could not.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", 0.00, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("pRead_Melkor", "Greater Than or Equal To", 0.15, "Ring_Anchor", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "You send shadow-moths carrying the sweet, metallic musk of heaped Dwarf-gold into the freezing caverns of the far North. Great winged worms uncoil from centuries of torpor; you cannot command a dragon cleanly, yet you know with cold precision where its hunger will fly.",
                        "next": "enc_078",
                        "des": ("Morgoth_Echo", 0.45, "Guile_Candor", 0.45, 0.08, ("Order_Chaos", 0.20, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Guile_Candor", 0.12),
                            ("pRead_Melkor", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pDread_Sauron", 0.12),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Years later, smoke rises from a looted northern Dwarf-mansion and one of the Seven melts inside a fire-drake's belly. A tiny pang of wasted craft crosses your face — swiftly buried beneath satisfaction that no rebel mountain-army will ever threaten your northern flank.",
                        "next": "enc_077",
                        "des": ("Domination_Mercy", 0.40, "pRead_Melkor", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "While newly wakened cold-drakes stalk the misty northern ranges and the Seven Houses seal their iron doors in fearful isolation, your quiet intelligence network slips uncontested down the Great River toward Umbar and Pelargir — where the true contest for dominion over Middle-earth is ripening.",
                        "next": "enc_078",
                        "des": ("pRead_Pharazon", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Pharazon", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pRead_Elendil", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_076",
        "title": "Roads, Granaries, and Tribute Across Rhûn and Harad",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "The western annals call these long centuries the Dark Years, yet from Barad-dûr's eastern "
            "loggia you look down upon a vast design Melkor never possessed the patience to imagine. "
            "Around the bitter waters of the Sea of Núrnen, terraced wheat-fields fed by stone "
            "aqueducts ripple in measured rows; beyond the Ephel Dúath, paved imperial highways run "
            "arrow-straight into the golden steppes of Rhûn, the red mesas of Khand, and the sun-baked "
            "river deltas of Haradwaith. Where petty chieftains once burned each other's harvests in "
            "endless blood-feuds, your magistrates enforce standardized bronze weights, irrigated "
            "granaries, and regular tribute-tallies. Men bow before your basalt obelisks not solely "
            "from terror, but because your couriers keep the roads clear of bandits and your storehouses "
            "open in lean winters — at the price of absolute obedience and dark temple-fires. You "
            "set the charter of your eastern sovereignty."
        ),
        "options": [
            {
                "text": "Bind Rhûn and Harad in an iron bureaucracy of standardized law, paved roads, and predictable levies — order above cruelty.",
                "reactions": [
                    {
                        "text": "Your imperial statutes carve out the cleanest administration Middle-earth has seen since the Spring of Arda. Caravans of amber, cedar, and war-elephants roll smoothly to Mordor's gates; eastern kings proudly send their sons to study geometry and siegecraft beneath Barad-dûr's towering shadow.",
                        "next": "enc_077",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even sharp-eyed coastal merchants sailing upriver from Pelargir whisper uneasily in harbor inns that Mordor's paved highways are safer, cleaner, and more faithfully policed than Westernesse's grasping tax-colonies — a stinging rebuke to Armenelos's vaunted pride that your hidden agents amplify in every tavern.",
                        "next": "enc_078",
                        "des": ("FairForm_Terror", 0.40, "pRead_Pharazon", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Your meticulous bronze ledgers and straight granite milestones delight your lingering Aulëan soul, yet every stubborn steppe-village that resists your tax-collectors or breaks your standard measure is erased overnight with surgical calm — revealing how effortlessly immaculate order curdles into cold, absolute tyranny.",
                        "next": "enc_077",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pDread_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Require every tributary city to raise black obsidian shrines naming you God-King, fusing civic order with ecstatic worship.",
                "reactions": [
                    {
                        "text": "Smoke of cedar and blood-oil curls from a hundred stepped altars from Khand to Far Harad. Mortal men need more than clean roads; they crave an undying pillar to kneel before, and when you proclaim yourself Lord of the Earth, ten nations roar back as one throat.",
                        "next": "enc_077",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pDread_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Beneath the incense-clouded vaults of your black shrines you carefully rehearse sweeping liturgies of forbidden fire, defiant pride, and promised ascent beyond death — dark ceremonial craft that will serve you with devastating potency should you ever walk inside a certain white marble capital across the Sea.",
                        "next": "enc_078",
                        "des": ("Guile_Candor", 0.45, "pThrall_Zigur", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pThrall_Zigur", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                    {
                        "text": "Your mortal high-priests rival one another in fanatical zeal to raise taller obsidian spires in your honor across Khand and Harad, leaving no cracks for sedition — though alone at night you note how much thinner mortal adoration tastes than true, clean Aulëan craft.",
                        "next": "enc_077",
                        "des": ("pRivalry_Sauron", 0.35, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pRivalry_Sauron", 0.06),
                            ("Order_Chaos", 0.06),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Turn the eastern granaries and merchant caravans into a dense intelligence web aimed directly at Númenor's southern ports.",
                "reactions": [
                    {
                        "text": "Every low-slung grain-barge drifting past the arid capes of Harad carries two neatly inked ledgers: one tallying millet, spices, and beaten copper, and a second ciphered roll recording Umbar's dry-docks, garrison strength, and the swelling bitterness of colonial governors squeezed by Armenelos.",
                        "next": "enc_078",
                        "des": ("Guile_Candor", 0.50, "pRead_Pharazon", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pRead_Pharazon", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("pThrall_Zigur", 0.08),
                        ],
                    },
                    {
                        "text": "Through well-paid harbor-pilots and quiet coastal smugglers you identify precisely which proud shoreline tribes chafe hardest beneath Númenórean slave-tribute and timber-levies, secretly arming their chieftains with Mordor-forged steel spearheads and tempting promises of honorable liberation beneath your eastern banner.",
                        "next": "enc_078",
                        "des": ("p2Pharazon_Fear_Valar", 0.40, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "The astonishing reach of your coastal trade-spies emboldens your eastern satraps and Haradrim princes to hail you by ever loftier titles in Barad-dûr's hall — murmuring openly that no distant western island-king possesses any legitimate claim to tax the shores of Middle-earth.",
                        "next": "enc_077",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pDread_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Enact the Silver Charter of Rhûn: outlaw blood-sacrifice, fund irrigation works, and prove Mairon can govern mortals by pure architecture.",
                "vis": make_metric_gate("Order_Chaos", 0.45, "Craft_Sorcery", 0.35, 0.95, "Morgoth_Echo", "Less Than or Equal To", 0.45),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.50, "FairForm_Terror", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "For three golden centuries Rhûn and Near Harad bloom with bronze sluices, terraced orchards, and flood-proof granaries engineered by your own compass. Mortal chroniclers hymn Tar-Mairon as healer of the dry lands — a dazzling triumph that still rests wholly on one immortal will.",
                        "next": "enc_077",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.45, 0.10, ("Domination_Mercy", -0.10, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.14),
                            ("FairForm_Terror", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "Your orderly, bloodless prosperity alarms the harsh Númenórean tax-collectors garrisoned at Umbar far more deeply than burning frontier villages ever could. Proud coastal princes along Harondor quietly desert Westernesse's grasping governors one by one to seek protection beneath your fairer eastern charter.",
                        "next": "enc_078",
                        "des": ("FairForm_Terror", 0.45, "pThrall_Zigur", 0.35, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even your Orc-overseers murmur in confusion as you punish cruel tax-gatherers with cold impartiality. For a fleeting age you glimpse the peaceful empire Mairon dreamed of in Aulë's hall — yet still you refuse to share sovereignty with anyone.",
                        "next": "enc_077",
                        "des": ("Autonomy_Fealty", 0.45, "p2Aule_Hope_Mairon", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_077",
        "title": "The Style of King of Men and Lord of the Earth",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Order_Chaos", "Greater Than or Equal To", -0.95),
        "prose": (
            "From the iron crown-balcony of Barad-dûr, the continent lies unrolled like a conquered "
            "parchment. Your armies hold every highway from the inland sea of Rhûn to the deserts of "
            "Harad; your nine Ringwraiths ride unseen through the river mists; Gil-galad keeps to the "
            "narrow coast of Lindon behind watchful wards. Only the proud white havens of Númenor — "
            "Umbar, Pelargir, and Lond Daer — still defy your writ along the western surf, levying "
            "tribute from mortal tribes as though the whole world were their fief. Now your heralds "
            "await sealed bronze plaques to ride west and nail your new imperial style to every "
            "border-pillar: no longer a hidden smith or mere lieutenant of Morgoth, you intend to "
            "claim the titles *King of Men* and *Lord of the Earth*. You know the words will strike "
            "Armenelos like a drawn blade. How do you pitch the proclamation?"
        ),
        "options": [
            {
                "text": "Proclaim yourself bluntly as King of Men and Lord of the Earth, challenging the Sea-Kings to abandon Middle-earth's coasts.",
                "reactions": [
                    {
                        "text": "Brass trumpets announce your titles at every ford along the Anduin while your vanguard probes the outer towers of Umbar. Across the sea, word of your defiance hits the pride-swollen court of Armenelos like dry tinder meeting flint.",
                        "next": "enc_080",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", -0.35, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.12),
                            ("pRead_Pharazon", 0.10),
                        ],
                    },
                    {
                        "text": "In the white harbors of Westernesse, the proud King's Men roar in fury that an eastern sorcerer dares claim supremacy over the royal heirs of Elros — accelerating the bitter political breach between Armenelos's grasping imperialists and the quiet, watchful Faithful of Andúnië.",
                        "next": "enc_079",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Your stark imperial candor stirs an intoxicating, cold exhilaration within your own spirit: for the first time since the fall of the Two Lamps, you stand wholly beneath your own sovereign style — neither Aulë's obedient apprentice nor Melkor's shadowy lieutenant.",
                        "next": "enc_080",
                        "des": ("FairForm_Terror", -0.35, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", -0.08),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Frame the title in lofty philosophy as 'Tar-Mairon, Steward of Mortal Order,' casting Númenor's tax-fleets as foreign plunderers.",
                "reactions": [
                    {
                        "text": "Your polished edicts circulate from Pelargir to Rómenna, painting your eastern realm as an orderly haven against Númenórean greed. The Faithful shudder at your sweet phrasing — recognizing Annatar's cadence — while furious King's Men demand an armada to silence you forever.",
                        "next": "enc_079",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("pSuspicion_Annatar", 0.08),
                        ],
                    },
                    {
                        "text": "Sun-bronzed coastal tribes along the borders of Harondor rally gladly beneath your gleaming bronze eagle-standards, slamming their harbor-chains shut against Númenórean tribute-ships and forcing the proud court of Armenelos to choose between humiliating retreat and a colossal war across the sea.",
                        "next": "enc_080",
                        "des": ("Order_Chaos", 0.45, "pRead_Pharazon", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRead_Pharazon", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "In the sea-washed halls of Andúnië, Lord Amandil and young Elendil study your fair-spoken manifesto in grim silence and recognize its deadly brilliance: you are not merely claiming tribute-lands, you are baiting Ar-Pharazôn's swollen vanity onto a board you already control.",
                        "next": "enc_079",
                        "des": ("pRead_Elendil", 0.45, "p2Elendil_Weakness_Sauron", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Accompany the proclamation with lightning raids against Númenor's undefended timber-ports, proving your writ in smoke and steel.",
                "reactions": [
                    {
                        "text": "Your black-sailed corsairs and hooded Nazgûl captains put three southern timber-yards to the torch before the autumn equinox, driving terrified royal tax-collectors headlong back to their galleys. The blazing outrage ensures Númenor's proudest king will answer in person rather than through timid envoys.",
                        "next": "enc_080",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Smoldering wharves and charred cedar-piles along the southern bays turn the hardline nobles of Armenelos incandescent with royal fury. Moderate counselors who dare urge cautious peace with Middle-earth are shouted down in council or branded weak-hearted traitors to the Golden Sceptre.",
                        "next": "enc_079",
                        "des": ("Morgoth_Echo", 0.40, "p2Pharazon_Fear_Valar", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("Order_Chaos", -0.04),
                        ],
                    },
                    {
                        "text": "Amid the smoking beams of a sacked Númenórean shipyard your iron-helmed captains seize fresh copper-bound sea-rutters charting the western trade-winds all the way to the Star-shaped Isle — handing you exact seasonal timetables for how swiftly an armada can cross Belegaer.",
                        "next": "enc_080",
                        "des": ("Order_Chaos", 0.40, "pRead_Pharazon", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Pharazon", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.06),
                            ("pDread_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Inscribe the proclamation in high Adûnaic — the very forbidden royal tongue of Armenelos — to pierce Ar-Pharazôn's vanity like a scalpel.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "pRead_Pharazon", "Greater Than or Equal To", 0.20),
                "perf": make_gate_and("p2Pharazon_Fear_Valar", "Greater Than or Equal To", 0.15, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Every syllable of your Adûnaic bronze tablet mocks the usurper-king in his own proud speech, pairing your title King of Men with a velvet hint that only ancient wisdom can defeat the shadow of the grave. Ar-Pharazôn slams his golden goblet into the marble and swears to fetch you in chains.",
                        "next": "enc_080",
                        "des": ("Guile_Candor", 0.50, "pRead_Pharazon", 0.45, 0.08, ("p2Pharazon_Fear_Valar", 0.45, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pRead_Pharazon", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "Your brazen Adûnaic bronze scroll widens the jagged wound inside Númenor overnight: furious King's Men hiss that an eastern godling dares steal their sacred royal tongue, while the Faithful tremble to behold how intimately Mordor understands their king's secret midnight terror.",
                        "next": "enc_079",
                        "des": ("pThrall_Zigur", 0.45, "p2Pharazon_Fear_Valar", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pThrall_Zigur", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pRead_Elendil", 0.10),
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Even before a single gilded keel leaves the timber-slips of Rómenna, your surgical Adûnaic provocation has already planted the whispered title *Zîgur* — the Wizard, the Wise One of the East — deep inside the uneasy midnight counsel of Armenelos's proudest lords.",
                        "next": "enc_080",
                        "des": ("FairForm_Terror", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pThrall_Zigur", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_078",
        "title": "Spies in Umbar and Pelargir — The Shadow on Westernesse",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.95, "pRead_Pharazon", "Greater Than or Equal To", -0.95),
        "prose": (
            "In a damp cipher-chamber beneath Barad-dûr, dispatches sealed with black wax arrive from "
            "the stone wharves of Umbar and the bustling river-quays of Pelargir. For centuries you "
            "have studied Westernesse with the patience of a diamond-cutter hunting a single cleavage "
            "plane, and tonight your agents lay that flaw bare across your desk. The tallest, proudest "
            "Men ever born are rotting from dread of death. Their triple lifespans have begun to ebb; "
            "their greatest architects build vast marble mausoleums instead of halls for the living; "
            "their alchemists boil bitter herbs trying to halt gray hair while sailors stare westward "
            "at Tol Eressëa's forbidden gleam with burning resentment. They sail to Middle-earth no "
            "longer as teachers, but as greedy tax-lords enslaving the coasts. You decide how to turn "
            "this western sickness to your hand."
        ),
        "options": [
            {
                "text": "Seed Umbar's taverns and noble lodges with subtle whispers questioning why the Valar hoard immortality behind an unjust Ban.",
                "reactions": [
                    {
                        "text": "Your agents never mention Mordor; they merely repeat bitter questions already half-formed on every captain's tongue. Within a generation, sea-lords return to Armenelos muttering that the Gift of Ilúvatar is a cruel sentence — priming Westernesse for a darker theology.",
                        "next": "enc_079",
                        "des": ("Guile_Candor", 0.50, "p2Pharazon_Fear_Valar", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Your subtle, honeyed heresy spreads like dry fire from Umbar's coastal barracks across the sea to the royal shipyards of Rómenna, hardening the King's Men against every Elven syllable and driving the outnumbered Faithful down into secret cellars along the western cliffs.",
                        "next": "enc_079",
                        "des": ("pThrall_Zigur", 0.45, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pThrall_Zigur", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Yet the very restlessness you stoke kindles a dazzling imperial fever inside Armenelos's new sovereign: convinced he can wrench endless youth and eastern homage from fate alike, Ar-Pharazôn doubles the cedar-felling across Westernesse's hills to launch an unprecedented golden war-fleet.",
                        "next": "enc_080",
                        "des": ("pRead_Pharazon", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRead_Pharazon", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pDread_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Concentrate your watchers on Pelargir's Faithful captains, mapping their hidden alliances with Gil-galad and Lindon.",
                "reactions": [
                    {
                        "text": "Your spies tally every white-sailed courier slipping north from Pelargir to the Grey Havens and record the quiet steadiness of Amandil and his son Elendil. These Elendili do not fear death as the King's Men do — making them far more dangerous to your long design.",
                        "next": "enc_079",
                        "des": ("pRead_Elendil", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Elendil", 0.14),
                            ("Order_Chaos", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pRead_Pharazon", 0.08),
                        ],
                    },
                    {
                        "text": "By slipping carefully doctored cargo-manifests of Elendil's secret Lindon correspondence into the hands of Ar-Pharazôn's jealous harbor-spies, you inflame the Golden King's dark paranoia against the Faithful — driving a permanent, poisoned wedge between Westernesse's throne and its wisest sea-lords.",
                        "next": "enc_079",
                        "des": ("Guile_Candor", 0.45, "pRead_Pharazon", 0.40, 0.05, ("pRead_Elendil", 0.35, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pRead_Elendil", 0.10),
                            ("pRead_Pharazon", 0.12),
                            ("p2Elendil_Weakness_Sauron", -0.06),
                            ("pThrall_Zigur", 0.10),
                        ],
                    },
                    {
                        "text": "Intercepted Pelargir harbor-dispatches warn you many months in advance of the colossal cedar hull-keels being laid down inside Armenelos's bay, giving your war-planners ample time to calculate whether Mordor's mortal armies could ever withstand a direct Númenórean landing.",
                        "next": "enc_080",
                        "des": ("Craft_Sorcery", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pRead_Elendil", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Smuggle forbidden embalming-lore and whispered fragments of Melkor's old mastery over the Void into Umbar's death-obsessed lodges.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.05, "Craft_Sorcery", "Less Than or Equal To", 0.55),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "pThrall_Zigur", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Masked apothecaries peddle black-ink treatises copied from Utumno's oldest tombs: rites that preserve dead flesh without decay while whispering that Melkor, Lord of the Dark, alone holds the key to outliving the Valar. Umbar's rich lords drink the poison eagerly.",
                        "next": "enc_079",
                        "des": ("Morgoth_Echo", 0.50, "pThrall_Zigur", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("Guile_Candor", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "The forbidden black-ink scrolls travel westward aboard incense-laden spice-galleys straight into the echoing marble crypts of Armenelos, quietly priming the aging royal mind to welcome a soaring black dome of dark worship long before your foot ever touches Númenórean stone.",
                        "next": "enc_080",
                        "des": ("Guile_Candor", 0.45, "p2Pharazon_Fear_Valar", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pThrall_Zigur", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Guile_Candor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pRead_Melkor", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you weaponize Morgoth's ancient grave-lore across the southern ports, a cold, fastidious shiver of distaste crosses your spirit for your former master's crude necro-cults — reminding yourself that the Elder Dark is merely a sharp crowbar to pry open Westernesse's arrogance.",
                        "next": "enc_079",
                        "des": ("pRead_Melkor", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRead_Melkor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_079",
        "title": "The Split of the King's Men and the Faithful",
        "acceptability": make_gate_and("p2Pharazon_Fear_Valar", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "At the crest of the Third Millennium, a swift black-sailed sloop brings news from "
            "Rómenna that makes you set down your iron stylus in sudden stillness. Tar-Palantir the "
            "Repentant is dead, and his fierce nephew Pharazôn has seized the silver sceptre by forcing "
            "his cousin Míriel into marriage, crowning himself *Ar-Pharazôn the Golden* — mightiest "
            "and most grasping sovereign since Elros Tar-Minyatur. Westernesse is now cracked cleanly "
            "down the spine: the *King's Men* bar Elven speech, scorn the Valar's Ban, and hunger for "
            "undying empire; the *Elendili*, the Faithful led by Lord Amandil and his tall son Elendil "
            "of Andúnië, guard the drooping White Tree Nimloth and keep secret watch toward the West. "
            "Across the sundering waves you sense Ar-Pharazôn's roaring pride — and the hollow terror "
            "of mortality beneath it. Already his fleets are massing. You choose how to play the schism."
        ),
        "options": [
            {
                "text": "Feed Ar-Pharazôn's imperial arrogance through double-agents so he sails east personally to crush you — putting the King within arm's reach.",
                "reactions": [
                    {
                        "text": "Whispered reports of your splendor and insolence pour into Armenelos until Ar-Pharazôn refuses to trust any admiral with the glory of humbling you. He orders the Great Armament forged in gold and steel, blind to the truth that he is marching straight onto your board.",
                        "next": "enc_082",
                        "des": ("Guile_Candor", 0.50, "pRead_Pharazon", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pRead_Pharazon", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your double-agents paint Mordor's western marches as both fabulously rich in iron and outrageously defiant toward Armenelos, luring the Golden King personally out of his island stronghold while your eastern field-armies brace uneasily for the storm gathering beyond the plains.",
                        "next": "enc_081",
                        "des": ("Order_Chaos", 0.45, "p2Pharazon_Fear_Valar", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pRead_Pharazon", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "You already rehearse the exact angle of your bow and the exact timbre of your voice when the Golden King demands your homage. Let him dream of dragging a broken tyrant home in chains; he will instead carry fire into his own citadel.",
                        "next": "enc_082",
                        "des": ("FairForm_Terror", 0.45, "pThrall_Zigur", 0.40, 0.04, ("Guile_Candor", 0.40, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pRead_Pharazon", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Muster every Easterling, Haradrim, and Orc legion to the western passes to test whether Ar-Pharazôn's divided realm can endure a continental war.",
                "reactions": [
                    {
                        "text": "War-horns boom from Gorgoroth to the Sea of Rhûn as a hundred thousand spears converge below the Ephel Dúath. You hope a divided Númenor will falter at the first bloody pass — yet when the gilded standards crest Harondor's ridges, the sheer majesty of Westernesse chills your vanguard's marrow.",
                        "next": "enc_081",
                        "des": ("Domination_Mercy", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pDread_Sauron", 0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Your thunderous mobilization along the Ash Mountains briefly unites Ar-Pharazôn's quarreling noble houses in thrilled, reckless imperial zeal; even cautious captains along Rómenna's quays cheer aloud as the Golden Armada hoists crimson sails to settle sovereignty over Men once and for all.",
                        "next": "enc_081",
                        "des": ("FairForm_Terror", -0.40, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pDread_Sauron", 0.12),
                            ("pRead_Pharazon", 0.06),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Standing on Barad-dûr's battlement watching your levies sweat beneath copper skies, you realize before a single horn blows that raw numbers will not hold against Men untouched by shadow. Quietly, you lay out your fair silver robes in an inner vault.",
                        "next": "enc_082",
                        "des": ("Order_Chaos", 0.40, "pRead_Pharazon", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pRead_Pharazon", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Urge your eastern cult-envoys in Umbar to smear Amandil and Elendil as traitors plotting with Gil-galad to surrender Númenor's colonies.",
                "reactions": [
                    {
                        "text": "Poisoned letters reach Armenelos's council just as Ar-Pharazôn inspects his war-fleet, driving him to strip the Faithful of royal posts and banish Elendil's kin toward Rómenna. With wise voices silenced at court, no counselor remains to warn the King against taking you aboard his flagship.",
                        "next": "enc_082",
                        "des": ("Guile_Candor", 0.50, "pRead_Elendil", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pRead_Elendil", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                        ],
                    },
                    {
                        "text": "The bitter royal purge fractures Westernesse's naval command just widely enough to keep Pelargir's Faithful ships away from Umbar's landing — yet the fierce King's Men alone still field a blinding golden host that sends your frontline garrisons recoiling pale-faced toward Mordor.",
                        "next": "enc_081",
                        "des": ("Domination_Mercy", 0.40, "p2Pharazon_Fear_Valar", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Far in the misty eastern haven of Rómenna, tall Elendil silently provisions his nine swift ships and locks his ancestral Palantíri into cedar chests in grim foresight — sensing the unmistakable velvet hand of the Lord of Gifts driving Armenelos toward ruin.",
                        "next": "enc_082",
                        "des": ("pDread_Sauron", 0.40, "pSuspicion_Annatar", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pDread_Sauron", 0.12),
                            ("pSuspicion_Annatar", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send a discreet, fair-spoken scholar to Andúnië's agents in Pelargir, testing whether the Faithful can be tempted into a neutral treaty.",
                "vis": make_gate_and("FairForm_Terror", "Greater Than or Equal To", 0.05, "pRead_Elendil", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.00, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "Elendil's captains refuse your envoy's silver scroll without breaking its wax seal, answering in pure Quenya that no covenant stands between the faithful of Eru and the shadow of Angband. Their iron clarity confirms you cannot seduce the Faithful — only drown the King's Men who rule over them.",
                        "next": "enc_082",
                        "des": ("pRead_Elendil", 0.50, "FairForm_Terror", 0.35, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRead_Elendil", 0.14),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pRead_Pharazon", 0.10),
                        ],
                    },
                    {
                        "text": "Though the quiet parley ends in stern refusal, your keen-eyed scholar maps every river-shoal, stone beacon-tower, and hidden sea-cove around Pelargir — returning with priceless charts showing how methodically Elendil's house is already preparing for exile beyond a doomed island.",
                        "next": "enc_081",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Something in the Faithful captains' calm, unbribable poise reminds you painfully of Finrod Felagund and Melian in older, brighter ages. You feed the unread draft treaty to a smoking iron brazier, harden your resolve, and prepare to meet Ar-Pharazôn alone.",
                        "next": "enc_082",
                        "des": ("pRemorse_Sauron", 0.40, "pResonance_Sauron", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.08),
                            ("pResonance_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("pRead_Elendil", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_080",
        "title": "The Golden Armada Anchors at Umbar",
        "acceptability": make_gate_and("pRead_Pharazon", "Greater Than or Equal To", -0.95, "Autonomy_Fealty", "Greater Than or Equal To", -0.95),
        "prose": (
            "In the autumn of the year 3261, the southern sea vanishes beneath gold. For five years "
            "the royal yards of Rómenna and Andúnië stripped entire cedar forests to answer your "
            "defiance; now Ar-Pharazôn's Great Armament glides into the mighty natural haven of Umbar "
            "under acres of black, scarlet, and gilded silk. Seven days and seven nights their silver "
            "and brass trumpets shake the sandstone cliffs until seabirds flee inland. Your spies watch "
            "in mute awe as columns of seven-foot sea-men disembark in mirror-bright scale, hollow-ground "
            "steel bows strapped across broad backs, banners snapping like sunlit lightning above "
            "rolling siege-towers. No mortal host since the Dawn of the Sun — nor any army save the "
            "Host of the Valar at Thangorodrim — has matched this splendor as it marches north through "
            "Harondor toward Mordor's gates. You weigh your answer before the first outpost falls."
        ),
        "options": [
            {
                "text": "Hold your outer armies in disciplined skirmish lines along the Harondor road, testing whether fear of Mordor slows the golden march.",
                "reactions": [
                    {
                        "text": "Your eastern horse-archers and Haradrim spearmen form disciplined shields across the dusty hills, yet the Númenórean vanguard advances like an unstoppable tide of white fire and bronze horns. Watching your own scouts tremble, you see the outcome days before the banners meet.",
                        "next": "enc_081",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pRead_Pharazon", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("pDread_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn rides beneath a sun-canopy of beaten gold, scanning the ash-hazed horizon for a monster worthy of his legend. Your delaying skirmishes confirm a vital truth: his force is irresistible in open steel, yet brittle with theatrical pride.",
                        "next": "enc_081",
                        "des": ("pRead_Pharazon", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Pharazon", 0.14),
                            ("Guile_Candor", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pThrall_Zigur", 0.08),
                        ],
                    },
                    {
                        "text": "A coded rider from Umbar's crowded anchorage notes that even Elros's tallest, steel-armored captains lower their voices and mutter anxiously whenever Orodruin's high ash-plume blots out the noon sun — revealing that Westernesse's blazing splendor masks a deep, superstitious dread.",
                        "next": "enc_082",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "Morgoth_Echo", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("pThrall_Zigur", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Withdraw your garrisons without fighting and prepare a dazzling diplomatic gamble: surrender yourself in fair form to be carried straight to Armenelos.",
                "reactions": [
                    {
                        "text": "The boldness of the stratagem takes even your own breath away. If a hundred thousand Númenóreans cannot be broken on land, then let their proudest king carry the serpent directly into his own golden bedchamber — where one Maia whisper can topple an entire civilization.",
                        "next": "enc_082",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.45, 0.08, ("pThrall_Zigur", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("pRead_Pharazon", 0.12),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "With unhurried precision you seal Barad-dûr's deepest obsidian treasury-vaults, entrust Mordor's silent regency to the Witch-king and Khamûl, and gaze steadily into polished volcanic glass as your jagged black war-plate melts seamlessly away into serene, luminous, silver-crowned majesty.",
                        "next": "enc_082",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", 0.12),
                            ("Guile_Candor", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your outer legions along the Harondor hills, mistaking a disciplined strategic withdrawal for imperial panic, break ranks and melt backward through the narrow mountain passes in pale disarray — sparing you the effort of staging a convincing rout when Ar-Pharazôn's silver horns blow.",
                        "next": "enc_081",
                        "des": ("pRead_Pharazon", 0.40, "Domination_Mercy", -0.30, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("pDread_Sauron", -0.06),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send the Witch-king alone under flag of parley to Umbar's camp to measure Ar-Pharazôn's nerve eye-to-eye before your armies commit.",
                "vis": make_gate_and("Ring_Anchor", "Greater Than or Equal To", 0.10, "p2Pharazon_Fear_Valar", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.15, "pRead_Pharazon", "Greater Than or Equal To", 0.20),
                "reactions": [
                    {
                        "text": "Through the One Ring you look out from behind the Witch-king's black hood straight into Ar-Pharazôn's glittering eyes. The Golden King does not flinch at the wraith's chill — yet beneath his steel poise you sense a desperate, aging man terrified of dying like common clay.",
                        "next": "enc_082",
                        "des": ("p2Pharazon_Fear_Valar", 0.50, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("pRead_Pharazon", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn answers the hooded Ringwraith with a deafening roar of brass war-trumpets, bidding your master descend Barad-dûr unarmed and swear absolute fealty or watch his black fortress torn down stone by stone. The King's blazing arrogance hands you the exact door you sought.",
                        "next": "enc_081",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pRead_Pharazon", 0.12),
                            ("pDread_Sauron", 0.08),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Even the towering, mail-clad Númenórean bodyguards shuddered involuntarily as the pale former countryman wheeled his black charger back into the gathering twilight, whispering afterward that Mordor's lord commands forbidden secrets over time itself — a seed already sprouting before you speak a word.",
                        "next": "enc_082",
                        "des": ("pThrall_Zigur", 0.45, "Guile_Candor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pThrall_Zigur", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_081",
        "title": "Your Legions Flee Without Drawing Steel",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Ar-Pharazôn pitches his pavilion of cloth-of-gold upon a green rise within clear sight of "
            "the black wall of the Ephel Dúath, his crimson and sun-gold banners snapping above a "
            "hundred thousand tall warriors clad in flawless mail. Below Barad-dûr's outer causeway, "
            "the vast armies you spent fifteen centuries drilling — Easterling lancers, Haradrim "
            "charioteers, and iron-helmed Orc cohorts — look once upon Westernesse at the blazing noon "
            "of its strength. They hear seven days of silver trumpets echo off Mount Doom, feel the "
            "ground tremble beneath disciplined boots, and simply break. Without a single arrow loosed "
            "or blade wet with blood, your legions abandon their trenches and melt silently back into "
            "the eastern passes. Even your captains glance upward at your dark spire in shaken awe. "
            "From the green hill, Ar-Pharazôn's heralds summon you forth to kneel. Pride screams for "
            "fire; cold intellect sees the greatest trap in Arda's history."
        ),
        "options": [
            {
                "text": "Swallow the sting of humiliation completely — turn the flight of your legions into the opening act of a masterpiece of guile.",
                "reactions": [
                    {
                        "text": "You watch your panicked vanguard vanish into the dust without anger or curse. Morgoth would have drowned ten leagues in magma out of wounded vanity; you smile coldly instead, letting Ar-Pharazôn believe Mordor is broken so he will lower every shield of suspicion around his throne.",
                        "next": "enc_082",
                        "des": ("Guile_Candor", 0.50, "pRead_Melkor", 0.40, 0.08, ("Autonomy_Fealty", 0.35, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pRead_Melkor", 0.12),
                            ("pRead_Pharazon", 0.12),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("pThrall_Zigur", 0.10),
                        ],
                    },
                    {
                        "text": "While Númenórean trumpets thunder triumph over a bloodless conquest across the dusty plain, you already calculate the autumn currents of Belegaer: a vainglorious king always carries his noblest trophy home to parade before his court, handing you unhindered entry to Armenelos's high council.",
                        "next": "enc_082",
                        "des": ("Order_Chaos", 0.45, "pRead_Pharazon", 0.45, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRead_Pharazon", 0.14),
                            ("pThrall_Zigur", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                        ],
                    },
                    {
                        "text": "Only one cold, bitter splinter lingers beneath your calm as you turn from the high battlement: your mortal levies fled before unshadowed Men without loosing a shaft, proving your iron empire still lacked the deeper awe you intend to shatter forever in Westernesse.",
                        "next": "enc_082",
                        "des": ("Domination_Mercy", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                            ("pRead_Pharazon", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send silent Ring-commands through the Witch-king to rally your retreating cohorts behind the Sea of Núrnen, ensuring Mordor endures your absence.",
                "reactions": [
                    {
                        "text": "One pulse from the One Ring steadies the nine unseen captains along the ash-ridges. While Ar-Pharazôn's scouts see only empty trenches, your core legions regroup cleanly beyond the Ash Mountains, guarding granaries, forges, and highways against the day your spirit returns.",
                        "next": "enc_082",
                        "des": ("Ring_Anchor", 0.50, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pRivalry_Sauron", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Khamûl locks the iron treasury-gates of the East and hides your secret alloy-ledgers three hundred fathoms beneath Barad-dûr's volcanic roots. Even if Westernesse's legions topple the outer watchtowers in your absence, the deep architectural heart of your empire will wait wholly intact.",
                        "next": "enc_082",
                        "des": ("Craft_Sorcery", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Leaving the nine Nazgûl behind across an impassable sea without their master's physical presence stretches your Ring-tether to an untested span, yet the nine phantom wills hold steady as cold northern stars while you unbuckle your armor and prepare to descend alone.",
                        "next": "enc_082",
                        "des": ("Domination_Mercy", 0.40, "pDread_Sauron", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Order_Chaos", 0.10),
                            ("p2Elendil_Weakness_Sauron", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Issue secret orders allowing select border-satraps to surrender loudly to Númenor, planting loyal sleepers inside Ar-Pharazôn's triumphal retinue.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.10, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("pRead_Pharazon", "Greater Than or Equal To", 0.20, "Autonomy_Fealty", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "Three suave Haradrim interpreters and a dozen scribes kneel weeping before Ar-Pharazôn's officers, offering to translate eastern archives aboard the royal ships. Before you even step down Barad-dûr's stair, you already own eyes and whispered tongues inside the Golden King's household.",
                        "next": "enc_082",
                        "des": ("Guile_Candor", 0.50, "pThrall_Zigur", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("pRead_Pharazon", 0.12),
                            ("Order_Chaos", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                        ],
                    },
                    {
                        "text": "Your planted Haradrim heralds murmur awestruck legends beside the campfires of the Númenórean vanguard — claiming your dominion springs not from brutish orcish filth, but from forbidden Valinorean wisdom predating the Sun. Hungry curiosity quietly edges out martial contempt across the golden camp.",
                        "next": "enc_082",
                        "des": ("FairForm_Terror", 0.45, "p2Pharazon_Fear_Valar", 0.40, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "One sharp-eyed Númenórean ship-captain warns beside the pavilion door that your legions' sudden collapse looks far too clean by half, yet Ar-Pharazôn laughs away his caution — wholly intoxicated by the glory of taking the Dark Lord alive without losing a single spearman.",
                        "next": "enc_082",
                        "des": ("pRead_Elendil", 0.40, "p2Elendil_Weakness_Sauron", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Elendil", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("pRead_Pharazon", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_082",
        "title": "Descending Barad-dûr Unarmed",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -0.95, "Guile_Candor", "Greater Than or Equal To", -0.95),
        "prose": (
            "Inside the high obsidian chamber of Barad-dûr you unbuckle the black iron breastplate, "
            "set aside the spiked helm of terror, and summon for the last, most breathtaking time the "
            "luminous fair form of Mairon. Tall, grave, and noble as an angelic counsellor of Valinor, "
            "clad in clean silver-gilt raiment untouched by smoke, you slip the One Ring beneath a "
            "subtle veil of glamour upon your bare hand — warm, quiet, and wholly concealed from "
            "mortal eyes. Then, alone and wholly unarmed, you descend the great winding stair of the "
            "Dark Tower and walk down the black causeway into the dazzling sunlight of Ar-Pharazôn's "
            "camp. A hush rolls across a hundred thousand battle-hardened mariners stunned by the "
            "unexpected majesty of their foe. Upon a high seat of ivory and gold, Ar-Pharazôn waits "
            "expecting a snarling ogre — and beholds a godlike prince walking calmly into his chains. "
            "You choose the posture with which you enter Westernesse."
        ),
        "options": [
            {
                "text": "Kneel with faultless, dignified grace and speak words of honeyed reverence — praising Ar-Pharazôn as the true sovereign of Men.",
                "reactions": [
                    {
                        "text": "Your clear, musical voice carries across the hushed pavilion, saluting the Golden King's splendor while conceding defeat with breathtaking poise. Ar-Pharazôn's suspicion melts instantly into vainglorious delight; he orders you bound only in ceremonial silver and brought aboard his own flagship for Armenelos.",
                        "next": "enc_083",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("pRead_Pharazon", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.10),
                        ],
                    },
                    {
                        "text": "Beneath your gentle flattery, the veiled One Ring hums against your palm, nudging the Golden King's pride one subtle degree higher. As the gilded sails unfurl from Umbar toward the setting sun, the hunter believes he is carrying a trophy — never seeing the hook buried in his own jaw.",
                        "next": "enc_083",
                        "des": ("Ring_Anchor", 0.45, "pThrall_Zigur", 0.45, 0.05),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pThrall_Zigur", 0.14),
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Only a small knot of stern-browed sea-officers from Andúnië remain wholly uncharmed by your smooth silver cadence, exchanging dark, uneasy glances as you step lightly onto the gilded cedar deck — their chilled intuition already sharpening the secret night-watch of the Faithful.",
                        "next": "enc_083",
                        "des": ("pRead_Elendil", 0.40, "pDread_Sauron", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("pThrall_Zigur", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Stand tall before the ivory throne rather than groveling, offering homage as an equal master of ancient craft who yields only to superior power.",
                "reactions": [
                    {
                        "text": "You incline your silver-crowned head just far enough to satisfy royal etiquette without surrendering an ounce of majesty. Intrigued by a prisoner who neither whimpers nor snarls, Ar-Pharazôn resolves to keep this dazzling eastern sage close to his throne rather than rotting in a dungeon.",
                        "next": "enc_083",
                        "des": ("Autonomy_Fealty", 0.50, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("pRead_Pharazon", 0.12),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "Your grave, unshaken composure quietly unsettles the Golden King's bravest marshals, who realize with sudden chill that this stately hostage is no snarling eastern chieftain, but an immortal architect calmly measuring their bronze armor, hulls, and pride as the fleet turns westward.",
                        "next": "enc_083",
                        "des": ("Craft_Sorcery", 0.45, "pRead_Pharazon", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Pharazon", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Ar-Pharazôn's knuckles tighten briefly on his sceptre at your proud stance, yet pride forbids him to strike an unarmed envoy. By the time Umbar's cliffs sink behind the stern, he is already summoning you to his cabin to debate the history of the First Age.",
                        "next": "enc_083",
                        "des": ("p2Pharazon_Fear_Valar", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pThrall_Zigur", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Swear the oath of hostage with solemn gravity while quietly hinting that you possess ancient Valinorean lore about the conquest of death.",
                "reactions": [
                    {
                        "text": "You drop a single silver sentence about the hidden fire beyond the Ban as your knee touches the turf. Ar-Pharazôn's breath catches audibly; the gray hairs at his temples seem to burn beneath his golden diadem, and he commands his guards to treat you as a royal guest aboard ship.",
                        "next": "enc_083",
                        "des": ("p2Pharazon_Fear_Valar", 0.50, "pThrall_Zigur", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("Guile_Candor", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pRead_Pharazon", 0.10),
                        ],
                    },
                    {
                        "text": "Word of your whispered hint ripples through the senior officers before the anchor-chains even clear Umbar's mud. As the Great Sea opens westward, the golden armada carries both a captive and a fever that will soon consume the Star-shaped Isle.",
                        "next": "enc_083",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pThrall_Zigur", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "Even as you speak the bait, a strange salt wind off Belegaer brushes your face — reminding you that you have not crossed the Sundering Sea since the Fall of the Lamps, and that the Valar still watch beyond the western haze.",
                        "next": "enc_083",
                        "des": ("p2Eonwe_Mercy_Sauron", 0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("p2Eonwe_Mercy_Sauron", 0.08),
                            ("pRead_Pharazon", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Embrace the wager with serene clarity — stepping aboard Ar-Pharazôn's ship with a complete blueprint already drafted to make Westernesse destroy itself against the Ban.",
                "vis": make_metric_gate("Guile_Candor", 0.35, "FairForm_Terror", 0.25, 0.95, "pRead_Pharazon", "Greater Than or Equal To", 0.15),
                "perf": make_gate_and("p2Pharazon_Fear_Valar", "Greater Than or Equal To", 0.15, "Order_Chaos", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Every hinge of the coming Akallabêth clicks cleanly into place inside your mind as the golden prow cuts westward through silver spray: first counsel, then priesthood, then the White Tree's ash, and finally a golden fleet hurled straight into the wrath of the Undying West.",
                        "next": "enc_083",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.45, 0.10, ("pThrall_Zigur", 0.35, -0.30)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.14),
                            ("pThrall_Zigur", 0.14),
                            ("pRead_Pharazon", 0.14),
                            ("p2Pharazon_Fear_Valar", 0.14),
                            ("FairForm_Terror", 0.10),
                        ],
                    },
                    {
                        "text": "Standing at the gilded rail watching Middle-earth sink beneath the eastern horizon, you marvel at the irony of your gamble: only by laying down iron and kneeling in sunlight could you unlock the mightiest fortress mortal Men ever built.",
                        "next": "enc_083",
                        "des": ("FairForm_Terror", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pThrall_Zigur", 0.12),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Only one thin variable escapes your calculation: what the One beyond the Circles of the World might do if mortal pride actually sets foot on Aman's shore. You dismiss the chill beneath serene confidence as the white spires of Armenelos rise ahead.",
                        "next": "enc_083",
                        "des": ("pRead_Melkor", 0.40, "pRemorse_Sauron", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_act7_akallabeth"],
                        "deactivate_spools": ["spool_act6_nine_and_seven"],
                        "effects": [
                            ("pRead_Melkor", 0.10),
                            ("pRead_Pharazon", 0.12),
                            ("p2Pharazon_Fear_Valar", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_act6_encounters(start_index: int = 70) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_act6_nine_and_seven",
        specs=ACT6_SPECS,
        start_creation_index=start_index,
        act_num=6,
    )
