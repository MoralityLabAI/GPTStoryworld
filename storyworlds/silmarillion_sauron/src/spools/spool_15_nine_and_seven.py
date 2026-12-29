#!/usr/bin/env python3
"""Spool 15 · Act XV · The Nine Nazgûl, The Seven & Eastern Kingdoms (enc_216 .. enc_230).
SA 1701–3175 (The Dark Years): Rebuilding Barad-dûr's obsidian bastions, apportioning
the Seven Rings to Aulë's stone-hearted Dwarves, binding nine mortal kings into the
Nazgûl, forging the road-empires of Rhûn, Khand, and Haradwaith, and poisoning the
Númenórean havens of Umbar and Pelargir with the dread of Death.
Strict 3-lane braided diamond DAG (15 encounters, 100% reachable from enc_216)."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import make_gate_and, make_metric_gate


SPOOL_15_SPECS: List[Dict[str, Any]] = [
    # ------------------------------------------------------------------
    # LAYER 0 — Opener (enc_216 -> enc_217, enc_218, enc_219)
    # ------------------------------------------------------------------
    {
        "id": "enc_216",
        "title": "The Obsidian Scaffolding of Barad-dûr",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -1.0,
            "Ring_Anchor", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "Ash-laden wind rattles the black iron cranes rising above Gorgoroth as you rebuild "
            "Barad-dûr from its shattered western sorties. The bloody retreat across the Gwathló "
            "taught one cold arithmetic lesson: against the seven-foot mariners and steel bows of "
            "Tar-Minastir, bare Orc-hordes break like dry reeds. Yet the Númenóreans hold only the "
            "salt rim of Middle-earth. Inside your obsidian vault, set upon foundations bound to the "
            "One Ring's living heat, rests an iron-strapped coffer looted from Ost-in-Edhil: Sixteen "
            "Great Rings of Celebrimbor's forging. Before you stretch three unopened engines of "
            "dominion — the deep stone mansions of the Dwarves, the fleeting crowns of mortal kings, "
            "and the vast, unmeasured highways of the East and South. You lift the lid and decide "
            "where the Dark Years first take hold."
        ),
        "options": [
            {
                "text": "Turn first to the Seven Rings and the iron-rich halls of the Dwarves beneath the mountains.",
                "reactions": [
                    {
                        "text": "You lift seven jewel-cut bands from red velvet, tracing Celebrimbor's austere bevels with gloved fingers. Khazad-dûm slammed its west gate behind the Noldor at the height of Eriador's ruin, proving Aulë's children serve stone before Elves; bind their Seven Houses and Westernesse's steel will meet its equal.",
                        "next": "enc_217",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.14),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Craft", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Beneath Orodruin's pulsing vent you measure the harmonic weight of the Seven against the One upon your knuckle. They feel denser than the Nine, stubborn as deep basalt, yet your smith's pride flares at the challenge of bending Aulë's oldest workshop back into disciplined tribute.",
                        "next": "enc_217",
                        "des": ("Ring_Anchor", 0.45, "pAule_Craft", 0.35, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pAule_Craft", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Even as you seal the Seven into bronze caskets for mountain envoys, your eye lingers upon the Nine plain gold circles remaining beside them. Dwarves endure long in granite dark, whereas mortal kings bleed away like autumn frost and bargain recklessly for one extra winter of power.",
                        "next": "enc_218",
                        "des": ("Guile_Candor", 0.40, "pKhamul_Anchor", 0.35, 0.04, ("Order_Chaos", 0.25, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Lay out the Nine Rings upon black basalt and weigh mortal kings whose fear of death outstrips their wisdom.",
                "reactions": [
                    {
                        "text": "You arrange nine Elf-wrought bands in a razor-true arc beneath your oil-lamp, listening to their quiet phase-lock hum against the One. Elves heard your binding verse and pulled off their rings; mortal princes, haunted by gray hairs and narrow graves, will wear your gift until nothing mortal remains.",
                        "next": "enc_218",
                        "des": ("Ring_Anchor", 0.48, "Domination_Mercy", 0.38, 0.14),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pAule_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Beside the Nine you unroll parchment profiles of three proud Númenórean colonial lords and Khamûl, ruthless prince of the Easterling steppes. Defeat at the Gwathló stripped away your hunger for reckless siegecraft; nine hollowed kings will conquer whole seaboards without wasting a single black-armored battalion.",
                        "next": "enc_218",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Guile", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("pKhamul_Autonomy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Before dispatching the first nine couriers, you mark the dry caravan routes from Nûrn to Rhûn in crimson ink. Rings alone breed scattered tyrants unless straight roads, granary ledgers, and swift relay garrisons weld those nine separate thrones into a single continental machine.",
                        "next": "enc_219",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Ride the eastern passes first, laying iron-curbed roads, grain-ledgers, and tribute garrisons across Rhûn and Harad.",
                "reactions": [
                    {
                        "text": "Leaving the iron coffer double-locked inside Barad-dûr's innermost spire, you ride out through the ash-gate with surveyors and brass astrolabes. Westernesse may rule the surf, yet behind the Ephel Dúath sprawl ten thousand leagues of pasture, copper mines, and horse-nations waiting for one unyielding compass.",
                        "next": "enc_219",
                        "des": ("Order_Chaos", 0.48, "Autonomy_Fealty", 0.35, 0.14),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pKhamul_Autonomy", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Along the brackish rim of the Sea of Nûrnen you inspect terraced barley-fields and quarry gangs hauling basalt blocks toward your rising curtain-walls. Your captains marvel at how calmly you turn humiliation at the Greyflood into disciplined logistics, forging an eastern granary no blockade can starve.",
                        "next": "enc_219",
                        "des": ("Craft_Sorcery", 0.40, "FairForm_Terror", 0.35, 0.06, ("Domination_Mercy", 0.15, -0.25)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "At the eastern spurs of the Orocarni, your road-surveyors strike rich veins of dark iron already mined by wandering eastern Dwarf-kindreds. Rather than drive them away with Orc-spears, you send back for the Seven Rings, sensing an immediate proving ground beneath the red peaks.",
                        "next": "enc_217",
                        "des": ("pAule_Craft", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pAule_Craft", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Weave Barad-dûr's iron ribs directly into Orodruin's harmonic vein, forging an architectural focus to amplify every Ring across Middle-earth.",
                "vis": make_metric_gate(
                    "Order_Chaos", 0.25, "Ring_Anchor", 0.20, 0.90,
                    "Craft_Sorcery", "Greater Than or Equal To", -0.35,
                ),
                "perf": make_gate_and(
                    "Autonomy_Fealty", "Greater Than or Equal To", -0.30,
                    "pKhamul_Anchor", "Greater Than or Equal To", -0.35,
                ),
                "reactions": [
                    {
                        "text": "Hammering alloyed black-steel ribs down into Gorgoroth's bedrock, you tune the Dark Tower itself as a vast sounding-board for the One Ring. Every dwarf-forge beneath the Red Mountains vibrates faintly along your iron strings, letting you map the Seven Houses before a single envoy departs.",
                        "next": "enc_217",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.45, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pAule_Craft", 0.08),
                            ("p2Aule_Manwe_Sauron", 0.06),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                    {
                        "text": "When the capstone locks into Barad-dûr's central spire, a chill purple shimmer arcs out across the plains toward the distant crowns of mortal warlords. You feel nine ambitious pulses answering your frequency already — proud men staring westward in envy of the undying sea-lords.",
                        "next": "enc_218",
                        "des": ("Ring_Anchor", 0.48, "Morgoth_Echo", 0.35, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pKhamul_Anchor", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "From the newly crowned pinnacle, your surveyor-sight sweeps uninterrupted past the Sea of Nûrnen to the red horizons of Khand and Rhûn. Anchored in volcanic stone, you trace straight imperial highways radiating outward like spokes of an unbreakable obsidian wheel.",
                        "next": "enc_219",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("p2Khamul_Elendil_Sauron", 0.08),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 1 — Three Braided Lanes (enc_217, enc_218, enc_219 -> enc_220, enc_221, enc_222)
    # ------------------------------------------------------------------
    {
        "id": "enc_217",
        "title": "Envoys Beneath the Mountain-Roots",
        "acceptability": make_gate_and(
            "Craft_Sorcery", "Greater Than or Equal To", -1.0,
            "Ring_Anchor", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "Seven rings set with deep-cut rubies, fire-opals, and mountain-sapphires lie cushioned in "
            "oiled sealskin before your couriers. Since Durin's folk slammed the West-gate of Khazad-dûm "
            "after Ost-in-Edhil's burning, the Seven Houses of the Dwarves have grown iron-mouthed and "
            "wary, brooding behind stone portcullises from the Misty Mountains to the distant Orocarni. "
            "Yet you remember Aulë's workshop better than any Elf ever did: you know how fiercely the "
            "Naugrim reverence clean temper, true plumb-lines, and the singing weight of unmarred ore. "
            "Durin's line already holds one bright ring from Celebrimbor's own hand — or so your spies "
            "whisper — while six kindreds hunger to rival Moria's mithril splendor. You instruct your "
            "emissaries how to lay the Seven before the stone kings."
        ),
        "options": [
            {
                "text": "Approach in austere Aulëan courtesy, presenting the Seven as masterworks of smithcraft above Elven quarrels.",
                "reactions": [
                    {
                        "text": "Your masked emissaries speak the hushed craft-idioms of deep-smelting and slag-tempering without uttering one boast of war. Even stern Dwarf-wardens beneath the Iron Hills lower their mattocks in reluctant awe, accepting the glowing bands as tribute between peerless artificers — blind to the subtle leash hidden inside their bezels.",
                        "next": "enc_220",
                        "des": ("Craft_Sorcery", 0.48, "FairForm_Terror", 0.40, 0.12),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Craft", 0.12),
                            ("Guile_Candor", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                    {
                        "text": "In the eastern halls of the Broadbeams and Stiffbeards, kings weigh your jewel-set gold on diamond balances and marvel at tolerances no mortal forge could repeat. They slip the rings onto calloused thumbs with gruff oaths of neutrality toward Mordor, already feeling gold-veins sing sharper beneath the rock.",
                        "next": "enc_220",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.35, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Craft", 0.08),
                            ("pAule_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "While the mountain envoys seal six Dwarf-pacts in stone vaults, rumors of your immaculate craft drift down into the river-courts of Men. Proud mortal sovereigns resent seeing such ageless rings spent upon subterranean beard-kings, sharpening their eagerness when your next embassy arrives.",
                        "next": "enc_221",
                        "des": ("Guile_Candor", 0.45, "pKhamul_Anchor", 0.35, 0.04, ("FairForm_Terror", 0.20, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pCelebrimbor_Craft", 0.06),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Play upon bitter jealousy among the Seven Houses, promising each king wealth that dwarfs Khazad-dûm's mithril vaults.",
                "reactions": [
                    {
                        "text": "Your silver-tongued factors lean close beside charcoal braziers in the Red Mountains, whispering that Durin's folk hoard true-silver while treating eastern kindreds as rustic cousins. Stung by ancient slights, six Dwarf-lords snatch the Seven in fierce pride, swearing to raise treasuries that shame Moria itself.",
                        "next": "enc_220",
                        "des": ("Guile_Candor", 0.48, "Domination_Mercy", 0.38, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Mercy", 0.10),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Greed spreads faster than mine-damp through the eastern ranges. As Dwarf-smiths close their gates to rival clans and forge iron doors around multiplying coin-mounds, your eastern governors note with quiet satisfaction that no Dwarf-army will ever march to aid Lindon or Pelargir.",
                        "next": "enc_222",
                        "des": ("Order_Chaos", 0.42, "pKhamul_Autonomy", -0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Autonomy", -0.08),
                            ("Morgoth_Echo", 0.08),
                            ("pAule_Craft", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Watching how swiftly envy pries open even stone-cut loyalty, you refine your pitch for the Nine mortal rings. If Aulë's taciturn children can be goaded by a rival's hoard, how effortlessly will jealous kings of Men trade away their living souls for an unbroken throne?",
                        "next": "enc_221",
                        "des": ("Ring_Anchor", 0.45, "pPharazon_Guile", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Etch a covert harmonic fault into the Seven settings beneath Orodruin, aiming to fracture Dwarven resilience from the marrow outward.",
                "vis": make_gate_and(
                    "Craft_Sorcery", "Greater Than or Equal To", -0.15,
                    "Guile_Candor", "Greater Than or Equal To", -0.15,
                ),
                "perf": make_gate_and(
                    "pAule_Craft", "Greater Than or Equal To", -0.25,
                    "Ring_Anchor", "Greater Than or Equal To", -0.30,
                ),
                "reactions": [
                    {
                        "text": "Using diamond burins tempered in Mount Doom's cinder-brine, you score microscopic counter-runes beneath each gem's foil backing. The rings shine with faultless Aulëan symmetry outside while pulsing with possessive heat within — a surgical compromise between Celebrimbor's bright geometry and Angband's dark coercion.",
                        "next": "enc_220",
                        "des": ("Craft_Sorcery", 0.42, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Guile_Candor", 0.10),
                            ("pAule_Craft", -0.08),
                            ("p2Aule_Manwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your secret stress-runes cannot crack the stony core Aulë built into the Dwarves, yet the volcanic resonance bleeds outward into their trade-towns along the Orocarni foothills. Easterling chieftains trading iron ore with those restless halls grow fiercer and more obedient to Mordor's road-wardens.",
                        "next": "enc_222",
                        "des": ("Order_Chaos", 0.40, "Domination_Mercy", 0.40, 0.06, ("Craft_Sorcery", 0.0, -0.25)),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Studying how stubbornly your micro-runes resist settling inside the Dwarven gem-settings teaches you a priceless metallurgical lesson for the Nine. Mortal blood carries none of Aulë's bedrock shielding; tuned half as sharply, the remaining nine bands will anchor straight into living spirit.",
                        "next": "enc_221",
                        "des": ("Ring_Anchor", 0.48, "pKhamul_Anchor", 0.38, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("Craft_Sorcery", -0.06),
                            ("pCelebrimbor_Craft", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_218",
        "title": "Nine Crowns for Mortal Hunger",
        "acceptability": make_gate_and(
            "Ring_Anchor", "Greater Than or Equal To", -1.0,
            "Guile_Candor", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "Nine rings of pale mithril-alloyed gold gleam in a crescent upon black slate high inside "
            "Barad-dûr, each humming silently below the threshold of mortal hearing in resonance with "
            "the One. Before you lie wax-sealed dossiers gathered by silent riders from every coast "
            "and plain: three towering lords of Númenórean blood governing walled southern havens, "
            "chief among them a grim sorcerer-prince whose craft rivals the lore-masters of Armenelos; "
            "Khamûl, an iron-willed war-king of the Easterlings beside the Sea of Rhûn; and five "
            "ambitious sovereigns of Haradwaith and Khand who chafe beneath western sea-tribute. Elves "
            "fled the binding chord; Men fear the dark grave above all things. You decide how the "
            "Nine shall be placed upon mortal fingers."
        ),
        "options": [
            {
                "text": "Apportion the Nine as a balanced continental council — three Númenórean lords, Khamûl of Rhûn, and five southern kings.",
                "reactions": [
                    {
                        "text": "With an architect's proportion you match every ring to a strategic hinge of Middle-earth: three sea-born princes to hollow Westernesse's southern colonies, Khamûl to marshal the steppe riders, and five desert and highland kings to command the roads. Within one decade, nine independent banners move in silent geometric concord.",
                        "next": "enc_221",
                        "des": ("Order_Chaos", 0.48, "Ring_Anchor", 0.42, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("pKhamul_Autonomy", -0.08),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                    {
                        "text": "Each sovereign receives his band wrapped in bespoke statecraft — immortal longevity for the graying sea-lords, unbreakable clan hegemony for Khamûl, weather-lore for Harad's caravan-kings. None suspects that their sudden golden ages are merely the opening chords of a leash held inside Mordor.",
                        "next": "enc_221",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.38, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pPharazon_Guile", 0.08),
                            ("p2Khamul_Elendil_Sauron", 0.10),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Before Khamûl even slips the black-gold band over his mail-scarred knuckle, his steppe marshals begin clearing banditry from the eastern trade-tracks in your name. You send road-engineers straight behind his banners, converting raw eastern fealty into paved tribute corridors.",
                        "next": "enc_222",
                        "des": ("Autonomy_Fealty", 0.42, "pKhamul_Autonomy", -0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Autonomy", -0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("FairForm_Terror", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Walk among mortal courts yourself in luminous fair guise as Tar-Mairon, offering ageless wisdom to mend mortal decay.",
                "reactions": [
                    {
                        "text": "Clad in silver-white raiment unsmirched by cinder, you step into sunlit colonnades south of Umbar and silk pavilions beside Rhûn as a radiant herald of forgotten grace. Kings weep openly as they slide the bright gold onto aging knuckles, mistaking the cold pull in their veins for blessing.",
                        "next": "enc_221",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.40, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pCelebrimbor_Fair", 0.08),
                            ("pAmandil_Guile", -0.06),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "For one strange dusk beside an aging Haradric astronomer's courtyard, you feel an echoing Aulëan regret at how swiftly mortal brilliance turns to dry bone. Then you tighten your fair smile, set the bright band in his trembling palm, and watch his heartbeat synchronize smoothly with the One.",
                        "next": "enc_222",
                        "des": ("Domination_Mercy", -0.38, "FairForm_Terror", 0.40, 0.05, ("pAule_Mercy", -0.10, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Domination_Mercy", -0.06),
                            ("FairForm_Terror", 0.10),
                            ("pAule_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Tales of a dazzling eastern benefactor bearing rings of ageless craft drift north across the Anduin to the watch-towers of Khazad-dûm. Remembering the white-robed deceiver of Eregion, Dwarf-lords bar their inner gates twice over and scrutinize the Seven with fierce, granite suspicion.",
                        "next": "enc_220",
                        "des": ("pGaladriel_Guile", 0.42, "pAule_Craft", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pGaladriel_Guile", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pAule_Craft", -0.06),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Steep the Nine in Orodruin's black sorcery first, sharpening their dread so every bearer becomes a living weapon of terror.",
                "reactions": [
                    {
                        "text": "Drawing the nine Elf-wrought rings slowly through Sammath Naur's sulfurous vents, you burn away Celebrimbor's silver preservation lore and replace it with predatory shadow-hunger. Within a single generation, the nine crowned bearers chill every council chamber they enter, freezing rival armies before steel is drawn.",
                        "next": "enc_221",
                        "des": ("Craft_Sorcery", -0.48, "Morgoth_Echo", 0.45, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pKhamul_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "The volcanic re-tempering coarsens the gold's delicate harmonic threads, accelerating mortal decay while stripping away courtly charm. You gain terrifying war-captains centuries sooner, though even your Orc-chieftains shrink pale when those nine messengers ride through Gorgoroth's smoke.",
                        "next": "enc_221",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.42, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pElendil_Terror", -0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "A stray resonance from Orodruin's dark tempering washes across the Seven Rings already resting in mountain vaults. Rather than breaking the Naugrim, the sudden pulse of shadow ignites smoldering, defensive fury beneath their stone ceilings, driving them deeper into armored solitude.",
                        "next": "enc_220",
                        "des": ("Morgoth_Echo", 0.40, "pAule_Craft", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pAule_Craft", -0.08),
                            ("pAule_Mercy", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Summon the foremost Númenórean sorcerer-lord privately to Barad-dûr, grooming a supreme Lieutenant to command the other Eight.",
                "vis": make_metric_gate(
                    "Guile_Candor", 0.20, "Ring_Anchor", 0.25, 0.90,
                    "Domination_Mercy", "Greater Than or Equal To", -0.30,
                ),
                "perf": make_gate_and(
                    "pKhamul_Anchor", "Greater Than or Equal To", -0.25,
                    "Autonomy_Fealty", "Greater Than or Equal To", -0.30,
                ),
                "reactions": [
                    {
                        "text": "Tall, silver-haired, and bitter against the Valar's Ban, the nameless sea-prince walks up Barad-dûr's obsidian stair without flinching. You teach him the geometry of shadow and set the chief of the Nine upon his finger — forging the future Witch-king, sharpest blade of your coming ages.",
                        "next": "enc_221",
                        "des": ("Ring_Anchor", 0.48, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Anchor", 0.14),
                            ("p2Khamul_Elendil_Sauron", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Khamûl learns of the western prince's elevation with tight-lipped Eastern pride, spurring him to prove his worth tenfold across Rhûn and Khand. Controlled rivalry between your First and Second servants keeps both sharpened like crossed shears upon the whetstone of your will.",
                        "next": "enc_222",
                        "des": ("Guile_Candor", 0.45, "pKhamul_Autonomy", 0.35, 0.06, ("Domination_Mercy", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pKhamul_Autonomy", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pPharazon_Dom", 0.08),
                        ],
                    },
                    {
                        "text": "Before departing southward, your chosen Lieutenant lingers over your sea-charts of Umbar and Pelargir, naming every ambitious cousin and debt-ridden harbor-baron in Armenelos. Through one bitter Númenórean mind you already see straight into the gilded rot inside Westernesse.",
                        "next": "enc_221",
                        "des": ("pPharazon_Guile", 0.45, "pAmandil_Guile", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pPharazon_Guile", 0.12),
                            ("pAmandil_Guile", 0.08),
                            ("Guile_Candor", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                            ("Craft_Sorcery", -0.04),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_219",
        "title": "The Iron Highways of the Sunless East",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -1.0,
            "Autonomy_Fealty", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "East of the Ash Mountains and south across the dry salt-flats of Khand, the Sun rises "
            "over kingdoms older than Númenor's white towers yet fragmented by clan feuds, monsoon "
            "famines, and wandering raiders. For generations the Sea-Kings skimmed ivory, cedar, and "
            "spices from the coast while scorning the inland peoples as lesser men. Now your black "
            "banners cross the steppes beside the Sea of Rhûn and reach down into the red caravan "
            "valleys of Haradwaith. Chieftains bow in wary awe before a tall, unaging Lord who speaks "
            "every tribal dialect without accent. You decide what foundation binds the vast eastern "
            "crescent to Barad-dûr."
        ),
        "options": [
            {
                "text": "Lay straight basalt highways, state granaries, and standardized census-posts from the Sea of Rhûn to Harad's wells.",
                "reactions": [
                    {
                        "text": "Where ox-carts once drowned in spring mud, six-horse war-wagons now roll smoothly along curbed obsidian causeways lined with mile-stones bearing the Red Eye. Banditry vanishes within ten years; grain-tithes flow into Nûrn with clockwork regularity, and eastern elders praise your stern, predictable peace.",
                        "next": "enc_222",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.38, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Domination_Mercy", 0.06),
                            ("pMelkor_Order", 0.08),
                        ],
                    },
                    {
                        "text": "Standard weights, sealed road-tolls, and iron way-stations turn a hundred feuding tribes into one disciplined hinterland. Yet every mile-marker also carries an unseen survey-sigil, allowing Barad-dûr's clerks to measure troop harvests down to the last spear and saddle-horse.",
                        "next": "enc_222",
                        "des": ("Guile_Candor", 0.42, "Domination_Mercy", 0.38, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Autonomy", -0.08),
                            ("FairForm_Terror", -0.04),
                        ],
                    },
                    {
                        "text": "Along the new northern highway beside Rhûn, Khamûl's cavalry escorts your royal surveyors in fierce pride. Impressed by the cold discipline he enforces upon unruly steppes, you mark him privately for one of the brightest rings resting inside your iron coffer.",
                        "next": "enc_221",
                        "des": ("pKhamul_Anchor", 0.45, "Ring_Anchor", 0.38, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("pKhamul_Anchor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pKhamul_Autonomy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Raise stepped obsidian fire-temples across Rhûn and Harad, proclaiming yourself God-King over every mortal tribe.",
                "reactions": [
                    {
                        "text": "Black ziggurats crowned with eternal naphtha braziers rise above the desert dunes and river-fords. Priest-governors preach that the distant Valar abandoned Men to brief, bitter decay, whereas the Lord of the Earth grants shelter, iron victory, and vengeance against the arrogant fleets of Westernesse.",
                        "next": "enc_222",
                        "des": ("Morgoth_Echo", 0.48, "Domination_Mercy", 0.42, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pManwe_Echo", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Incense-thick ritual binds disparate tongues far faster than mere tax-ledgers, turning Haradric bowmen and Variag axemen into zealots who march singing into Númenórean arrow-storms. Even Melkor's old shadow in Angband never commanded mortal worship with such crisp, administrative choreography.",
                        "next": "enc_222",
                        "des": ("Autonomy_Fealty", 0.45, "FairForm_Terror", -0.35, 0.06, ("Morgoth_Echo", 0.30, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("p2Khamul_Elendil_Sauron", 0.10),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Inside the inner sanctums of your new temples, nine anointed priest-kings bow beneath robes heavy with gold thread. Their terror of mortality deepens with every chant — preparing their hands eagerly for the nine bright circles already cooling in Barad-dûr.",
                        "next": "enc_221",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", -0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Bestow Aulëan metallurgy, steel plowshares, and bronze irrigation screws upon eastern clans in exchange for sworn garrison-rights.",
                "reactions": [
                    {
                        "text": "Dry valley-floors in Khand turn green beneath your bronze water-wheels, and eastern smiths weep over steel blades that neither notch nor rust. Yet your workshops along the Red Mountains soon brush against jealous Dwarf-miners who guard deep ore-seams with bared axes.",
                        "next": "enc_220",
                        "des": ("Craft_Sorcery", 0.48, "pAule_Craft", 0.38, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pAule_Craft", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Grateful chieftains surrender hill-forts and bridge-tolls willingly to the Lord of Gifts, never noticing how entirely their rising harvests depend upon iron parts cast solely inside Mordor's royal foundries. Prosperity proves a subtler chain than any whip.",
                        "next": "enc_222",
                        "des": ("FairForm_Terror", 0.45, "Guile_Candor", 0.40, 0.06, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("pAule_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Young princes trained in your eastern academies outgrow tribal superstition, craving not merely richer harvests but the long lifespans rumored of Westernesse. Their sharpened ambition draws them straight into the gilded snare of the Nine Rings.",
                        "next": "enc_221",
                        "des": ("pKhamul_Anchor", 0.40, "Autonomy_Fealty", 0.38, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pKhamul_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pKhamul_Autonomy", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 2 — Deepening Consequences (enc_220, enc_221, enc_222 -> enc_223, enc_224, enc_225)
    # ------------------------------------------------------------------
    {
        "id": "enc_220",
        "title": "Stone-Hearted Children of Aulë",
        "acceptability": make_gate_and(
            "Craft_Sorcery", "Greater Than or Equal To", -1.0,
            "pAule_Craft", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "Seventy winters after the Seven Rings settle upon Dwarven knuckles, you ascend Barad-dûr's "
            "highest spire at midnight and pull deliberately upon the One's binding chord. Instead of "
            "yielding spirit, your will strikes unyielding bedrock. Aulë fashioned the Naugrim in the "
            "shadow of Melkor's primeval tyranny to endure domination without breaking: they neither "
            "fade into wraiths nor bow their stiff necks to an unseen master. Yet your pull does not "
            "return empty. Across Khazad-dûm, the Iron Hills, and the Red Mountains, you feel seven "
            "fires flaring hot — not obedience, but bottomless gold-hunger, bitter feuds over gem-veins, "
            "and jealous wrath echoing through every vaulted hall. You decide how to harvest Aulë's "
            "stubborn defiance."
        ),
        "options": [
            {
                "text": "Feed the Seven's hoarding fever from afar, sealing the Dwarves inside gilded isolation so they never march for Elves or Men.",
                "reactions": [
                    {
                        "text": "If Aulë's granite children will not serve as slaves, they shall serve as self-imprisoned misers. You tune the One's pulse slightly downward until every Dwarf-ring turns its bearer's heart inward toward treasure-hoards and old slights — guaranteeing no axe-legion breaks out to aid Westernesse when the Nine ride.",
                        "next": "enc_223",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.42, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Craft", -0.08),
                            ("pAule_Mercy", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Locked behind ever-thicker mithril doors and stone portcullises, the Seven Houses cease trading steel to Pelargir's shipwrights and scoff coldly at Gil-galad's silver-cloaked border envoys. Even a partial failure of mental domination yields clean geopolitical profit when measured without wrath.",
                        "next": "enc_224",
                        "des": ("pAmandil_Guile", 0.42, "pPharazon_Guile", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pAmandil_Guile", 0.08),
                            ("pPharazon_Guile", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Rumors of staggering gold-mounds piling up beneath sealed mountain-gates drift steadily down the wide Great River to Umbar's greedy harbor-barons, stoking bitter Númenórean envy and driving royal tax-fleets ever more harshly against Middle-earth's tributary southern shores.",
                        "next": "enc_225",
                        "des": ("pPharazon_Dom", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Loosen Orc-raiders and whisper the scent of seven overflowing hoards toward the Withered Heath to wake the cold-drakes.",
                "reactions": [
                    {
                        "text": "Cold fury surges up from Angband's old memory: if the Naugrim refuse the collar, let Melkor's fire-worms melt the gold upon their bones. Your scouts carry golden crumbs and dragon-chants north toward the ice-wastes, setting ancient wings stirring above the snows while your Nine sharpen their blades.",
                        "next": "enc_223",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pAule_Craft", -0.10),
                            ("pAule_Mercy", 0.12),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Smoldering ash and wyrm-smoke soon veil two northern Dwarf-mansions, snapping trade roads across the upper Anduin. Yet as one ancient dragon swallows a Ring whole, you wince at the permanent loss of Celebrimbor's irreplaceable craft — Morgoth's vengeance always wastes what it touches.",
                        "next": "enc_223",
                        "des": ("Craft_Sorcery", -0.42, "FairForm_Terror", -0.38, 0.06, ("Morgoth_Echo", 0.35, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", -0.08),
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("p2Aule_Manwe_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Terrified mountain refugees flee south toward Númenor's fortified river-ports carrying grim tales of fire-drakes awakened by an unseen eastern malice, pushing the King's Men to wall Umbar and Pelargir behind harsher bronze bastions and restless imperial pride.",
                        "next": "enc_225",
                        "des": ("pElendil_Terror", -0.40, "pPharazon_Dom", 0.38, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pElendil_Terror", -0.10),
                            ("pPharazon_Dom", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Send skilled smith-envoys to ransom back the easternmost Dwarf-rings with iron-treaties and secret mithril-charts.",
                "vis": make_metric_gate(
                    "Craft_Sorcery", 0.20, "pAule_Craft", 0.25, 0.90,
                    "Order_Chaos", "Greater Than or Equal To", -0.30,
                ),
                "perf": make_gate_and(
                    "Guile_Candor", "Greater Than or Equal To", -0.25,
                    "Ring_Anchor", "Greater Than or Equal To", -0.25,
                ),
                "reactions": [
                    {
                        "text": "Despite your frustration, an old Aulëan respect stays your hammer. Your envoys negotiate patiently along the Red Mountains, recovering one worn band from a ruined clan-vault and winning silent access to Dwarf-forged siege chains while leaving Khazad-dûm's deep peace unbroken.",
                        "next": "enc_224",
                        "des": ("Craft_Sorcery", 0.48, "pAule_Craft", 0.42, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pAule_Craft", 0.12),
                            ("pAule_Mercy", -0.08),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Even the proudest Ironfoot lords refuse to surrender their crowns voluntarily, yet your restrained diplomacy earns grudging forbearance across the eastern ranges — freeing your Orc-captains to guard Gorgoroth as the Nine approach full wraith-maturity.",
                        "next": "enc_223",
                        "des": ("Order_Chaos", 0.42, "Domination_Mercy", -0.35, 0.06, ("pAule_Craft", 0.40, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("pAule_Craft", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Dwarf-merchants quietly trading your stamped black-iron ingots down the long rapids of the Anduin carry subtle eastern coinage straight into Pelargir and Umbar — opening an unguarded mercantile corridor for your silent spies inside Westernesse's coastal custom-houses.",
                        "next": "enc_225",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pAmandil_Guile", 0.08),
                            ("pPharazon_Guile", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_221",
        "title": "Shadows Stretched Thin as Glass",
        "acceptability": make_gate_and(
            "Ring_Anchor", "Greater Than or Equal To", -1.0,
            "pKhamul_Anchor", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "Two long centuries turn beneath the cold stars, and the Nine mortal kings neither age "
            "nor die — yet their flesh wears steadily translucent as hammered horn. Watching through "
            "the One Ring's burning aperture atop Barad-dûr, you observe their slow translation into "
            "the Unseen World. Beside the Sea of Rhûn, Khamûl strides down gilded pavilions while his "
            "cast shadow lags half a pace behind his boots; in a walled southern haven, the proudest "
            "Númenórean lord draws velvet curtains against noon light because every tapestry and "
            "living face now bleeds ghostly fire before his eyes. Whispering courtiers shudder at "
            "sleepless monarchs whose crowns hover over hollow brows. You decide how tightly to pull "
            "the nine unseen reins."
        ),
        "options": [
            {
                "text": "Ease the thinning slowly, letting the Nine rule mortal courts in living splendor while their fëar sink quietly into permanent thralldom.",
                "reactions": [
                    {
                        "text": "Patience harvests twice what haste tears apart. By feathering the One's resonant pull, you keep your three Númenórean ring-bearers seated as honored colonial princes for another century — smoothly steering trade-charters, dockyard garrisons, and secret harbors around Umbar long before anyone guesses their bodies have grown empty.",
                        "next": "enc_224",
                        "des": ("Guile_Candor", 0.48, "Order_Chaos", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Even under a gentle rein, mortal substance cannot sustain an immortal tether forever. One quiet solstice night Khamûl's silver signet slides cleanly through his pale finger, proving that the long twilight of the Nine is ending and the riders of shadow stand nearly ripe.",
                        "next": "enc_223",
                        "des": ("Ring_Anchor", 0.45, "pKhamul_Anchor", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("pKhamul_Autonomy", -0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Word of eastern kings who have defied white hair and grave-rot for two hundred years drifts westward aboard spice-galleys to Armenelos. Instead of warning the King's Men away, the rumor inflames their envious panic over mortality until marble tombs multiply across the White Isle.",
                        "next": "enc_225",
                        "des": ("FairForm_Terror", 0.40, "pPharazon_Dom", 0.38, 0.04, ("Guile_Candor", 0.25, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pPharazon_Dom", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", 0.06),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Haul fiercely upon the One Ring's binding chord, snapping every remaining mortal scruple into pure, undying wraith-dread.",
                "reactions": [
                    {
                        "text": "Across a thousand leagues of night, nine kings fall to their knees clutching burning ring-fingers as your will strips the last clinging shreds of mortal daylight from their spirits. They rise unblinking, wholly invisible beneath their crowns, answering your smallest whisper with the cold shriek of the Unseen.",
                        "next": "enc_223",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.42, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("FairForm_Terror", -0.10),
                            ("pKhamul_Autonomy", -0.12),
                        ],
                    },
                    {
                        "text": "The abrupt severance leaves terror-stricken courts behind from Rhûn to Haradwaith, where horrified heirs discover empty armor standing upright beside cold thrones. Yet no mortal warlord dares rebel once the invisible breath of a returning Ringwraith chills his tent-flaps at midnight.",
                        "next": "enc_223",
                        "des": ("FairForm_Terror", -0.45, "pElendil_Terror", -0.38, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("pElendil_Terror", -0.10),
                            ("p2Khamul_Elendil_Sauron", 0.12),
                            ("Order_Chaos", -0.06),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "At Umbar's outer keep, guards swear they watched a towering black-cloaked lord step straight through barred bronze gates without turning a latch. Terrified colonial captains double their harbor patrols while whispering of eastern necromancy no Númenórean arrow can slay.",
                        "next": "enc_224",
                        "des": ("Craft_Sorcery", -0.45, "pPharazon_Guile", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("pPharazon_Guile", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Study the exact metaphysical seam where mortal fëa tears from hröa, perfecting the wraith-equations begun at Tol-in-Gaurhoth.",
                "reactions": [
                    {
                        "text": "With clinical precision you chart every shudder along the nine invisible tethers, comparing how Númenórean longevity resists fading longer than Easterling flesh. Centuries after Finrod's song broke your werewolf-tower, you finally solve how spirit may anchor to metal without dissolving into wind.",
                        "next": "enc_223",
                        "des": ("Craft_Sorcery", -0.42, "Ring_Anchor", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Anchor", 0.12),
                            ("pElendil_Anchor", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "From your notes on mortal fading you distill hollow alchemical treatises — just potent enough to prolong a nobleman's grey agony without granting true peace — and leak them slyly to Númenórean lore-seekers yearning to cheat the Doom of Men.",
                        "next": "enc_225",
                        "des": ("Guile_Candor", 0.45, "pAmandil_Guile", 0.35, 0.06, ("Ring_Anchor", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pAmandil_Guile", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Your experiments reveal that even half-faded bearers retain keen sensitivity to bright water and running sunlight. Forewarned, you instruct your coastal agents at Pelargir and Umbar to schedule every shadow-meeting beneath storm-cloud or moonless tide.",
                        "next": "enc_224",
                        "des": ("Order_Chaos", 0.42, "p2Khamul_Elendil_Sauron", 0.38, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("p2Khamul_Elendil_Sauron", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Grant the chief Númenórean bearer autonomous tactical charters over the southern marches, testing what intellect survives wraith-fading.",
                "vis": make_gate_and(
                    "Order_Chaos", "Greater Than or Equal To", -0.10,
                    "pKhamul_Anchor", "Greater Than or Equal To", -0.15,
                ),
                "perf": make_gate_and(
                    "Autonomy_Fealty", "Greater Than or Equal To", -0.25,
                    "Ring_Anchor", "Greater Than or Equal To", -0.20,
                ),
                "reactions": [
                    {
                        "text": "Rather than crushing him into a mindless hound, you leave the dark Númenórean lord his full memory of siege-craft, harbor currents, and courtly intrigue. Though wholly bound to the One, his frost-cold strategic brilliance delights you — a general capable of outthinking kings without constant micromanagement.",
                        "next": "enc_224",
                        "des": ("Order_Chaos", 0.48, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("p2Khamul_Elendil_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Khamûl watches the western sorcerer-lord's cold freedom with silent, disciplined hunger, drilling his own eastern horsemen twice as ruthlessly so that when all Nine take horse together, neither East nor West will show a single slack link.",
                        "next": "enc_223",
                        "des": ("pKhamul_Anchor", 0.45, "Domination_Mercy", 0.38, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pKhamul_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pKhamul_Autonomy", -0.08),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Using his surviving ancestral kinship-seals from Westernesse, your dark Lieutenant dispatches coded silver-waxed letters across the Sundering Sea to dissatisfied noble houses, steadily fanning their fierce resentment of the Valar's Ban from the very heart of Armenelos.",
                        "next": "enc_225",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Guile", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_222",
        "title": "The Ledger of Rhûn, Khand, and Haradwaith",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -1.0,
            "Domination_Mercy", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "Across the red-dust steppes of Khand and the fragrant spice-quays of Far Harad, your "
            "black-sealed assessors weigh barley, copper ingots, war-elephants, and chariot-timber "
            "destined for Gorgoroth's furnaces. Yet continental empire breeds relentless friction. "
            "Proud Variag khans snarl beneath the iron tithe-tables enforced by Khamûl's garrisons, "
            "while southern merchant-princes quietly slip cedar logs and dyed wool aboard tall "
            "Númenórean galleys anchored outside Umbar's fog-bound shoals. Every coin leaked to the "
            "Sea-Kings buys another bronze-beaked warship against your western frontier. Spreading "
            "the census rolls of three nations upon your iron desk, you decide how Mordor's imperial "
            "yoke shall rest upon the East and South."
        ),
        "options": [
            {
                "text": "Enforce one impartial imperial tariff and military road-law across Rhûn, Khand, and Harad, crushing bribery with glacial rigor.",
                "reactions": [
                    {
                        "text": "You execute two corrupt Mordor tax-captains beside three smuggling Haradric princes at the same sunlit crossroads, posting bronze plaques of your fixed grain-measures above their gibbets. Astonished by an iron law that spares neither Orc nor vassal, eastern caravans fall into swift, terrified obedience.",
                        "next": "enc_225",
                        "des": ("Order_Chaos", 0.50, "Autonomy_Fealty", 0.38, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", -0.08),
                            ("Morgoth_Echo", -0.06),
                            ("pMelkor_Order", 0.10),
                        ],
                    },
                    {
                        "text": "With cedar and ivory abruptly cut off at the border road-blocks, Númenórean shipmasters in Umbar turn fiercely predatory — seizing inland villages by armed shore-raids and driving bitter southern tribes straight into Mordor's waiting recruiting-pens.",
                        "next": "enc_224",
                        "des": ("Guile_Candor", 0.42, "pPharazon_Dom", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Dom", 0.12),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pAmandil_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Uniform chariot axle-gauges, cistern-wells, and vaulted forage-depots along every desert road turn Khand and Rhûn into a spring-loaded staging ground. When the Nine finally take horse, fresh black mounts and sealed dispatches await them at every thirty-league milestone.",
                        "next": "enc_223",
                        "des": ("pKhamul_Anchor", 0.42, "Craft_Sorcery", 0.35, 0.04, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pKhamul_Autonomy", -0.08),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash ambitious Variag horsemen against Harad's coastal houses, rewarding the hungriest warlords with confiscated estates.",
                "reactions": [
                    {
                        "text": "Dust clouds rise over the southern river-towns as iron-masked Khandish riders sweep through smugglers' mansions under black banners. Splintered by carefully nurtured blood-feuds, neither Variags nor Haradrim can ever unite against Barad-dûr — while the fiercest survivors kneel eagerly beneath the riding shadow of the Nine.",
                        "next": "enc_223",
                        "des": ("Domination_Mercy", 0.48, "Morgoth_Echo", 0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", -0.08),
                            ("pKhamul_Autonomy", -0.08),
                            ("p2Khamul_Elendil_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Terrified merchant-princes flee westward toward Umbar's quays, only to find haughty King's Men demanding double harbor-gold for shelter. Watching Westernesse's greed alienate its own refugees convinces you that Númenor's noble restraint is rotting swiftly from the crown downward.",
                        "next": "enc_225",
                        "des": ("pPharazon_Dom", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                    {
                        "text": "Burned granaries along the Harad road cost you two seasons of copper shipments, forcing Barad-dûr's smiths to strip old slag-heaps. Yet the raw dread radiated by your punitive horse-columns keeps every port from Umbar southwards pinned nervously behind its coastal palisades.",
                        "next": "enc_224",
                        "des": ("FairForm_Terror", -0.42, "pElendil_Terror", -0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("pElendil_Terror", -0.08),
                            ("Order_Chaos", -0.06),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Leave Harad's coastal trade breathing on a hidden leash, converting spice-factors into covert eyes inside Umbar and Pelargir.",
                "reactions": [
                    {
                        "text": "Instead of burning cedar ships, you quietly buy their captains' debts and install cipher-clerks beside every cargo scale. Within twenty years you know the keel-length of every new Númenórean galley, the names of Pelargir's Faithful elders, and every drunken boast muttered inside Umbar's garrison taverns.",
                        "next": "enc_224",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Guile", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("pAmandil_Guile", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Packed inside sandalwood chests bound for Armenelos go subtle eastern scrolls mocking the Valar's jealousy and praising fearless kings who seize what Heaven withholds. Your merchants return with gold coin — and news that the King's Men drink your venom like vintage wine.",
                        "next": "enc_225",
                        "des": ("FairForm_Terror", 0.42, "p2Pharazon_Manwe_Sauron", 0.40, 0.06, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                    {
                        "text": "Khamûl's eastern scouts chafe at watching gilded coastal princes keep their silk awnings intact, until you show him the detailed tide-charts smuggled out of Umbar's anchorage. Seeing how subtlety maps future slaughter, your Second Lieutenant bows in cold, renewed awe.",
                        "next": "enc_223",
                        "des": ("pKhamul_Autonomy", -0.40, "Order_Chaos", 0.38, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pKhamul_Autonomy", -0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 3 — Climax of the Dark Years (enc_223, enc_224, enc_225 -> enc_226, enc_227)
    # ------------------------------------------------------------------
    {
        "id": "enc_223",
        "title": "SA 2251 — The First Riding of the Nine",
        "acceptability": make_gate_and(
            "Ring_Anchor", "Greater Than or Equal To", -1.0,
            "pKhamul_Anchor", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "In the year two thousand two hundred and fifty-one of the Second Age, the long alchemy "
            "is complete. Beneath the iron arch of the Morannon ride nine tall figures cloaked in "
            "silver-hemmed black samite atop huge black stallions bred in Mordor's cinder-vales. No "
            "living face remains inside their peaked helms and narrow iron crowns; only pale, freezing "
            "fire glimmers where mortal eyes once shone. At the head rides the Númenórean sorcerer-lord "
            "men will whisper of as the Witch-king; at his right stirrup rides Khamûl, Shadow of the "
            "East. Hoarfrost crackles across the dry grass of Dagorlad as the Úlairi — the Nazgûl — "
            "enter the terrified memory of Middle-earth. You lift your gloved hand to assign their "
            "first dark riding."
        ),
        "options": [
            {
                "text": "Send the Nine in glacial silence along the eastern roads and Anduin crossings to awe wavering vassals without senseless slaughter.",
                "reactions": [
                    {
                        "text": "No sword leaves its sheath, yet whole rebel provinces fall silent overnight as nine black horsemen pace slowly past torch-lit battlements without casting breaths into the winter air. Tribute caravans double their pace toward Gorgoroth, proving pure architectural dread requires far less blood than Morgoth's crude butcheries.",
                        "next": "enc_226",
                        "des": ("Order_Chaos", 0.48, "Ring_Anchor", 0.42, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pKhamul_Anchor", 0.12),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Along the lower Anduin, Faithful outriders from Pelargir catch one distant glimpse of nine hooded shapes passing across dead reeds beneath a sickled moon. Their panicked report races across the sea to Andúnië, warning Amandil's forebears that the Dark Years have spawned an enemy beyond mortal steel.",
                        "next": "enc_226",
                        "des": ("pElendil_Terror", -0.42, "pElendil_Anchor", 0.38, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pElendil_Terror", -0.10),
                            ("pElendil_Anchor", 0.10),
                            ("p2Khamul_Elendil_Sauron", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Even proud sea-captains anchored off Umbar feel a nameless chill sweep off the mainland cliffs at dusk. Rather than humbling the King's Men, rumors of undying sorcerers serving Mordor harden their furious envy of eternal life and accelerate their dark slide in Armenelos.",
                        "next": "enc_227",
                        "des": ("pPharazon_Dom", 0.42, "Guile_Candor", 0.38, 0.04, ("FairForm_Terror", -0.25, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pPharazon_Dom", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash the Witch-king and Khamûl openly against Númenor's southern timber-forts to test whether Sea-Kings break before undying dread.",
                "reactions": [
                    {
                        "text": "Beneath a blood-red coastal fog, the Nine burst from the Harondor scrub with voices like tearing iron. Seven-foot Númenórean bowmen drop their steel staves clutching bleeding ears while wooden blockhouses burn to black pilings. Yet at the stone breakwaters of Umbar, bronze war-horns still rally unbroken ranks — proving Westernesse remains deadly.",
                        "next": "enc_226",
                        "des": ("Domination_Mercy", 0.48, "FairForm_Terror", -0.42, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("pElendil_Terror", -0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Surviving garrison commanders limp back into Armenelos carrying frost-blackened blades and raving of crownless ghosts impervious to steel. Stung in their proudest vanity, the King's Men swear vast oaths to fortify Umbar into an unbreakable bastion and break the Lord of Mordor forever.",
                        "next": "enc_227",
                        "des": ("pPharazon_Dom", 0.48, "Morgoth_Echo", 0.38, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pPharazon_Guile", -0.06),
                            ("FairForm_Terror", -0.08),
                            ("pKhamul_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Though your Nazgûl scatter three coastal levies, you observe closely from Barad-dûr's window how bright midday glare over salt water dulls Khamûl's scent-track. Every battlefield test refines the shadow-doctrine that will guard Mordor for an Age.",
                        "next": "enc_226",
                        "des": ("Order_Chaos", 0.42, "pKhamul_Anchor", 0.38, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("p2Khamul_Elendil_Sauron", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the Witch-king beside Barad-dûr's western watch while dispatching Khamûl to break the last free chieftains beyond Rhûn.",
                "reactions": [
                    {
                        "text": "Khamûl sweeps across the freezing grass-seas beyond the Inland Sea like black hail, grinding three stubborn steppe-confederacies beneath iron wheels while the Witch-king drills Mordor's fortress-wardens along the Ephel Dúath. Between East and West, your dark crescent locks shut without a single gap.",
                        "next": "enc_226",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.42, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pKhamul_Autonomy", -0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Kept close within Barad-dûr's obsidian map-room, the Witch-king dissects every heraldic seal brought in from Umbar and Armenelos. His cold Númenórean mind anticipates how royal greed and fear of old age will soon birth a golden tyrant hungry for absolute glory.",
                        "next": "enc_227",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Guile", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Far beyond the snowy ridges of the Orocarni, Khamûl's winter riders compel defeated steppe tribes to haul endless sledges of raw iron ore straight down toward Gorgoroth's roaring smelters — replacing every ton of steel denied you by Khazad-dûm's closed gates.",
                        "next": "enc_226",
                        "des": ("Craft_Sorcery", 0.38, "Domination_Mercy", 0.38, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", -0.06),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Gather all Nine around the One upon Orodruin's cinder-rim first, locking their hollow wills into one unbreakable harmonic chorus.",
                "vis": make_metric_gate(
                    "Ring_Anchor", 0.30, "pKhamul_Anchor", 0.20, 0.90,
                    "Order_Chaos", "Greater Than or Equal To", -0.25,
                ),
                "perf": make_gate_and(
                    "Domination_Mercy", "Greater Than or Equal To", -0.20,
                    "Autonomy_Fealty", "Greater Than or Equal To", -0.25,
                ),
                "reactions": [
                    {
                        "text": "Standing within Mount Doom's roaring red throat, you lift the One Ring until nine thin threads of cold starlight bridge from your hand to their invisible crowns. Never again will distance, dawn, or rival ambition crack their unity; nine voices become nine fingers of one sovereign hand.",
                        "next": "enc_226",
                        "des": ("Ring_Anchor", 0.50, "Order_Chaos", 0.42, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pKhamul_Anchor", 0.14),
                            ("pKhamul_Autonomy", -0.12),
                            ("Craft_Sorcery", -0.08),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "The terrible unison shakes basalt slabs along the Ephel Dúath and ripples even across the Sundering Sea as a cold tremor in the dreams of Armenelos. Amandil wakes clutching his silver cloak, knowing a single sovereign will now binds the mainland.",
                        "next": "enc_227",
                        "des": ("Morgoth_Echo", 0.45, "p2Khamul_Elendil_Sauron", 0.40, 0.06, ("Ring_Anchor", 0.45, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("p2Khamul_Elendil_Sauron", 0.12),
                            ("pAmandil_Guile", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Once their harmonic lock is sealed, you test it across fifty leagues: commanding the Witch-king's silent hand to drop an unsealed warning before Umbar's high admiral without uttering a syllable. The King's Men read it as a challenge to their very godhood.",
                        "next": "enc_227",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Guile", 0.38, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_224",
        "title": "Whispers in Umbar and Pelargir",
        "acceptability": make_gate_and(
            "Guile_Candor", "Greater Than or Equal To", -1.0,
            "pPharazon_Guile", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "Twin brazen locks anchor Westernesse to the shores of Middle-earth. At the broad mouths "
            "of the Anduin stands Pelargir, white-walled haven of the Faithful who still speak the "
            "Elven-tongues and look reverently toward Valinor; far southward rises the great cliff-ringed "
            "fortress-harbor of Umbar, where the proud King's Men exact ruthless tribute in gold, "
            "timber, and captives from native tribes. Your agents walk both quays disguised as "
            "eastern spice-brokers, brass-founders, and ship-caulkers, watching the quiet hatred "
            "between Faithful and King's Men sharpen like whetted iron. You instruct your coastal "
            "network where to drive the wedge deepest."
        ),
        "options": [
            {
                "text": "Flood Umbar's gilded wine-halls with smooth flatterers assuring the King's Men they are rightful lords cheated of immortality by the Valar.",
                "reactions": [
                    {
                        "text": "Your handsome southern factors pour dark Haradric vintage for scarred naval captains, marveling aloud why men tall as demigods must rot beneath marble while frail Elves linger forever in Undying Lands. Boasts turn swiftly to blasphemy, and every returning ship carries your subtle poison straight into Armenelos.",
                        "next": "enc_227",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.42, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pPharazon_Guile", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                    {
                        "text": "Flattered into reckless arrogance, Umbar's governors double tribute levies upon coastal tribes and hang defiant chieftains from harbor cranes. Every cruelty swells the ranks of Haradric and Easterling volunteers marching eastward under your Red Eye.",
                        "next": "enc_227",
                        "des": ("pPharazon_Dom", 0.45, "Domination_Mercy", 0.38, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pAmandil_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Two drunken admirals boast too loudly of new bronze-plated keels being laid inside Rómenna's drydocks. Your listening scribes copy every beam-dimension before dawn, letting Barad-dûr's engineers reinforce Gorgoroth's western towers years ahead of any landing.",
                        "next": "enc_226",
                        "des": ("Order_Chaos", 0.42, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pPharazon_Guile", 0.08),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Plant forged harbor-ledgers and treasonous Elf-letters inside Pelargir to turn royal tax-lords fiercely against the Faithful.",
                "reactions": [
                    {
                        "text": "Using stolen Sindarin ink-seals from Eregion's ruins, your forgers slip bogus treaties promising Lindon's gold into a Faithful shipmaster's sea-chest. Royal inquisitors tear Pelargir's council apart in bitter purges, driving Amandil's allies onto the defensive while crippling Westernesse's cleanest eyes in Middle-earth.",
                        "next": "enc_227",
                        "des": ("Guile_Candor", 0.48, "pAmandil_Guile", 0.40, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pAmandil_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("pGaladriel_Guile", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Yet Amandil's sharp-eyed scholarly kindred catch one faint archaic Quenya spelling lifted from Celebrimbor's lost scriptorium. Though royal magistrates still arrest their sea-merchants, the Faithful realize an older, far deadlier mind is weaving traps behind Pelargir's drifting sea-fog.",
                        "next": "enc_226",
                        "des": ("pElendil_Anchor", 0.42, "pAmandil_Guile", 0.35, 0.06, ("Guile_Candor", 0.25, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("pAmandil_Guile", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Distracted by furious royal spy-hunts along the misty mouths of Anduin, Pelargir's swift watch-boats miss twelve low-draft black barges ferrying forged siege-iron up the eastern bank toward Ithilien's hidden cavern depots — quietly arming Mordor's forward bastions.",
                        "next": "enc_226",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("pElendil_Terror", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Use the three Númenórean Ringwraiths' blood-knowledge of Westernesse's noble houses to turn Umbar's dock-barons into secret clients.",
                "vis": make_gate_and(
                    "Ring_Anchor", "Greater Than or Equal To", -0.10,
                    "Guile_Candor", "Greater Than or Equal To", -0.15,
                ),
                "perf": make_gate_and(
                    "pKhamul_Anchor", "Greater Than or Equal To", -0.20,
                    "pPharazon_Guile", "Greater Than or Equal To", -0.20,
                ),
                "reactions": [
                    {
                        "text": "Whispered across the dark from the Witch-king's own recollection come forgotten family debts, bastard claims, and secret murder-pacts among Umbar's proudest lineages. Held gently over midnight braziers, three harbor-barons swear covert oaths to slow royal resupply and open the southern sea-gates at your word.",
                        "next": "enc_227",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", 0.45, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pPharazon_Guile", 0.14),
                            ("pKhamul_Anchor", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "One terrified port-captain collapses dead of a frozen heart after catching the pale glimmer beneath your ghostly envoy's cowl. His superstitious heirs pay double hush-gold to Mordor's collectors, while whispering that Umbar's cliffs are haunted by ancient kings who refused to die.",
                        "next": "enc_226",
                        "des": ("FairForm_Terror", -0.45, "Morgoth_Echo", 0.40, 0.06, ("Domination_Mercy", 0.25, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("p2Khamul_Elendil_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Through compromised harbor-clerks and terrified ship-factors you obtain an unbroken chain of royal dispatches straight from Armenelos — charting every bitter step as the King's Men silence the White Tree's keepers and turn their proud hearts toward absolute conquest.",
                        "next": "enc_227",
                        "des": ("Order_Chaos", 0.42, "p2Pharazon_Manwe_Sauron", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("pAmandil_Guile", 0.08),
                            ("Morgoth_Echo", -0.04),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_225",
        "title": "The Shadow Upon the White Isle",
        "acceptability": make_gate_and(
            "Guile_Candor", "Greater Than or Equal To", -1.0,
            "Morgoth_Echo", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "Across the wide Sundering Sea, the same dark tide that crowned the Nine settles openly "
            "upon Númenor itself. Tar-Atanamir refuses to lay down his life in grace, clinging to his "
            "throne in bitter dotage while speaking harsh words against the Ban of the Valar. Swift "
            "dromonds unloading timber at Umbar bring astonishing intelligence: the proudest Dúnedain "
            "now raise monumental marble houses for the dead, spending vast fortunes on vain alchemy "
            "to preserve breathless flesh while cursing the Gift of Ilúvatar as a cruel doom. Watching "
            "volcanic ash drift past Barad-dûr's slit windows, you smile coldly — mortal dread of "
            "Death is prying Westernesse open wider than any battering-ram ever forged. You choose "
            "how to fan that fever from afar."
        ),
        "options": [
            {
                "text": "Send eastern embalmers and longevity-scribes to Umbar with glittering elixirs that sharpen mortal dread without curing aging.",
                "reactions": [
                    {
                        "text": "Packed in onyx phials stamped with forgotten star-glyphs, your bittersweet tonics briefly blacken grey beards and steady trembling royal knees — before fading twice as bitterly a winter later. Desperate noblemen across Númenor grow frantic for bolder secrets, cursing Manwë's distant mountain with every grey hair.",
                        "next": "enc_227",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Guile", 0.42, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Wise physicians among the Faithful examine your onyx flasks at Pelargir and recognize the subtle shadow-taint of eastern sorcery beneath the fragrant resin. Yet when they warn the King's Men, furious lords mock them as jealous thralls of the Elves.",
                        "next": "enc_227",
                        "des": ("pAmandil_Guile", 0.45, "p2Amandil_Pharazon_Manwe", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pAmandil_Guile", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "The staggering sums of stamped Númenórean silver paid eagerly for your illusory longevity-scrolls flow straight back along Harad's caravan roads into Barad-dûr's deep treasuries — funding fresh iron curtain-walls along the Ephel Dúath with Westernesse's own panicked gold.",
                        "next": "enc_226",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.38, 0.04, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Press Haradric war-bands and black corsairs against outer colonial tribute-forts, forcing Westernesse to pour rage and gold ashore.",
                "reactions": [
                    {
                        "text": "Burning watch-towers along Harondor's dunes compel Númenor's kings to garrison Middle-earth as iron conquerors rather than teachers. Every brutal reprisal hardens the King's Men into imperial tyrants who resemble Angband's old lords more closely with every passing generation.",
                        "next": "enc_226",
                        "des": ("Domination_Mercy", 0.48, "Morgoth_Echo", 0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pPharazon_Dom", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Order_Chaos", 0.06),
                            ("pManwe_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Endless coastal skirmishes blood a whole generation of fierce young Númenórean admirals — chief among them ambitious captains of royal blood who despise cautious treaties and dream of marching east to humble the Dark Tower in person.",
                        "next": "enc_227",
                        "des": ("pPharazon_Dom", 0.48, "Autonomy_Fealty", 0.35, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pPharazon_Dom", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Each captured colonial galley dragged inland along wooden rollers yields improved brass sextants, tempered keel-bolts, and laminated hull-ribs for your naval surveyors, while your eastern legions learn at modest blood-cost how to entrench safely against seven-foot steel bowmen.",
                        "next": "enc_226",
                        "des": ("Craft_Sorcery", 0.42, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.06),
                            ("FairForm_Terror", -0.06),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Seed quiet liturgies of an Elder Darkness beyond the West — a Lord who despises the Valar's Ban — among Umbar's restless young princes.",
                "reactions": [
                    {
                        "text": "In torch-lit cellars beneath Umbar's citadel, rebellious scions of royal houses begin reciting veiled hymns to the Elder Dark that existed before the Valar drew their jealous circle around Aman. You do not even speak Melkor's name yet — only plant the hollow altar waiting for its high priest.",
                        "next": "enc_227",
                        "des": ("Morgoth_Echo", 0.48, "Guile_Candor", 0.42, 0.12),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Guile_Candor", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.12),
                            ("pManwe_Echo", 0.10),
                            ("Craft_Sorcery", -0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Your whispered creed frames rebellion against Valinor not as chaotic ruin, but as rational sovereignty — mortals reclaiming the mastery rightly owed to strong wills. Even austere scholars of Armenelos pause, troubled by how reasonable your dark doctrine sounds.",
                        "next": "enc_227",
                        "des": ("Order_Chaos", 0.42, "FairForm_Terror", 0.40, 0.06, ("Morgoth_Echo", 0.20, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("Domination_Mercy", -0.04),
                        ],
                    },
                    {
                        "text": "A stray hymn-scroll reaches Elendil's elder kin in Andúnië, confirming their bleakest dread that an ancient shadow from Angband's ruin is deliberately corrupting Westernesse's sea-lords. Yet the Faithful's warnings only deepen their own political peril.",
                        "next": "enc_226",
                        "des": ("pElendil_Anchor", 0.42, "pAmandil_Guile", 0.38, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 4 — The Gathering Storm (enc_226, enc_227 -> enc_228, enc_229)
    # ------------------------------------------------------------------
    {
        "id": "enc_226",
        "title": "The Fortress-Wall of Gorgoroth",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -1.0,
            "Autonomy_Fealty", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "A thousand years of unremitting masonry have turned Mordor from an ash-choked sanctuary "
            "into an iron-ribbed continental fortress. Barad-dûr climbs above the sulfur haze on "
            "obsidian buttresses bound to the One Ring; triple steel gates seal the Morannon at "
            "Cirith Gorgor; along Nûrn's grey inland sea vast slave-worked estates feed legions drawn "
            "from Rhûn, Khand, and Harad. Yet the Witch-king ascends your war-gallery with grave "
            "dispatches from the western shore. Under fierce King's Men monarchs, Númenor's drydocks "
            "now launch triple-decked bronze-beaked warships while Faithful lords around Amandil "
            "keep sleepless watch from Pelargir and Andúnië. Surveying your unbreached mountain "
            "ring, you choose how Mordor braces for Westernesse's rising wrath."
        ),
        "options": [
            {
                "text": "Double the obsidian bastions along the Anduin crossings and hold the Nine veiled in reserve to bleed any coastal host ashore.",
                "reactions": [
                    {
                        "text": "Black-stone redoubts rise across the eastern river-bluffs within three winters, stocked with naphtha jars, siege-bolts, and concealed horse-barns for Khamûl's vanguard. Your Orc-captains and Nazgûl alike take heart from the disciplined certainty that no landing force can march dry-shod toward Gorgoroth unpunished.",
                        "next": "enc_228",
                        "des": ("Order_Chaos", 0.48, "Craft_Sorcery", 0.40, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Watching your iron walls thicken from afar, Elendil's scouts along the Great River warn Pelargir that Mordor is no longer merely raiding coasts — it is digging in to outlast Westernesse itself. Your patient masonry commands grim, reluctant respect across the western watch-towers.",
                        "next": "enc_228",
                        "des": ("pElendil_Anchor", 0.42, "Ring_Anchor", 0.38, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Yet even your stoutest iron ribs stir a cold caution inside your chest: defensive walls win sieges against Orcs and Elves, whereas bold proclamation is needed to bait a proud mortal monarch onto the precise ground of your choosing.",
                        "next": "enc_229",
                        "des": ("Guile_Candor", 0.42, "pPharazon_Guile", 0.38, 0.04, ("Order_Chaos", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Domination_Mercy", -0.04),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Drive your banners openly against the coastal tribute-forts under the Red Eye, pushing the King's Men back to their stone piers.",
                "reactions": [
                    {
                        "text": "Black-plumed Haradric horsemen and iron-mailed Orc legions sweep down to the salt-marshes before Umbar, burning customs-houses and tearing down the White Star banner in full view of royal frigates. The open insult echoes across the Sundering Sea like a struck brass gong.",
                        "next": "enc_229",
                        "des": ("Domination_Mercy", 0.48, "FairForm_Terror", -0.40, 0.12),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pPharazon_Dom", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Guile_Candor", -0.06),
                            ("Autonomy_Fealty", 0.10),
                        ],
                    },
                    {
                        "text": "For three bloody seasons your armies reclaim half the southern coast while testing Númenor's steel bow-lines at closer range. Though your forward levies pay steeply in blood, the Witch-king returns to Barad-dûr carrying exact tallies of Westernesse's siege-drills and naval discipline.",
                        "next": "enc_228",
                        "des": ("pKhamul_Anchor", 0.42, "Morgoth_Echo", 0.38, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("p2Khamul_Elendil_Sauron", 0.10),
                            ("Order_Chaos", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Humiliated dock-governors send frantic blood-sealed scrolls back to Armenelos demanding that the Golden Crown answer your mockery in person. Your captains roar with triumph, never guessing you already measure a subtler victory far beyond the coastal beaches.",
                        "next": "enc_229",
                        "des": ("pPharazon_Dom", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("FairForm_Terror", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold Barad-dûr's main hosts veiled behind the Ephel Dúath while deploying diplomatic decoys to paint the Faithful as faint-hearted traitors.",
                "vis": make_metric_gate(
                    "Guile_Candor", 0.25, "Order_Chaos", 0.20, 0.90,
                    "FairForm_Terror", "Greater Than or Equal To", -0.35,
                ),
                "perf": make_gate_and(
                    "pAmandil_Guile", "Greater Than or Equal To", -0.25,
                    "pPharazon_Guile", "Greater Than or Equal To", -0.25,
                ),
                "reactions": [
                    {
                        "text": "Your white-cloaked envoys appear along Pelargir's outer wharves offering hollow truces strictly to Amandil's Faithful kindred while ignoring Umbar's royal captains. Outraged King's Men scream of Elf-loving treason in Armenelos, stripping Westernesse's wisest counselors of influence right before the storm breaks.",
                        "next": "enc_229",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.42, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pAmandil_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("Domination_Mercy", -0.06),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Concealed inside the volcanic valleys behind Mount Doom, your Nine Ringwraiths and eastern shock-regiments sharpen their weapons in unbroken hush, letting Westernesse underestimate the depth of Mordor's reserves while internal factional strife bleeds Armenelos from within.",
                        "next": "enc_228",
                        "des": ("Order_Chaos", 0.45, "pKhamul_Anchor", 0.38, 0.06, ("Guile_Candor", 0.35, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Though Amandil swiftly exposes your hollow peace-envoy before his own council, the poison has already done its work: proud royalist lords demand an immediate eastern crusade just to silence every moderate voice left upon the White Isle.",
                        "next": "enc_229",
                        "des": ("p2Amandil_Pharazon_Manwe", 0.45, "pPharazon_Dom", 0.38, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("pPharazon_Dom", 0.10),
                            ("pAmandil_Guile", 0.08),
                            ("FairForm_Terror", 0.06),
                            ("Craft_Sorcery", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_227",
        "title": "The Poison of the Golden Throne",
        "acceptability": make_gate_and(
            "Guile_Candor", "Greater Than or Equal To", -1.0,
            "pPharazon_Dom", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "Out of Umbar's night-tide comes your finest courier bearing a stolen gold-wax seal and "
            "verbatim speeches cried aloud beneath Armenelos's silver dome. Tar-Palantir's solitary "
            "penance has withered into dust: his fierce nephew Pharazôn — veteran commander of the "
            "southern wars, draped in hammered gold, ravenous for unmatched majesty — has seized the "
            "Sceptre by wedlock against Míriel's will. Naming himself Ar-Pharazôn the Golden, he "
            "spurns the Elven-tongues, gazes with boiling scorn at any rival crown across the sea, "
            "and dreads the cold creeping of mortal age above every power in heaven or earth. At "
            "Pelargir, Amandil's household whispers of looming ruin. You decide how to touch this "
            "new gilded king from afar."
        ),
        "options": [
            {
                "text": "Dissect Ar-Pharazôn's past southern campaign-dispatches, mapping the exact pride and mortal terror governing the usurper king.",
                "reactions": [
                    {
                        "text": "Spreading stolen naval logs across your basalt chart-table, you trace the man beneath the gilded breastplate: fearless in iron battle, brittle under mockery, and secretly haunted by the whitening at his temples. Such a sovereign cannot be broken by arrows — only mastered by kneeling cleanly before his vanity.",
                        "next": "enc_229",
                        "des": ("Guile_Candor", 0.50, "pPharazon_Guile", 0.45, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.14),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Your analysis confirms a chilling truth for your war-council: Ar-Pharazôn commands shipwrights and armored ranks far stronger than Tar-Minastir's old relief fleet. Calling the Nine together beneath Orodruin, you ensure every captain grasps that bare force alone would invite a second Gwathló.",
                        "next": "enc_228",
                        "des": ("Order_Chaos", 0.45, "pKhamul_Anchor", 0.38, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "In the margin of a captured Armenelos court-roll you circle one sentence thrice: Ar-Pharazôn believes no mortal or Maia dares claim equality with the Golden Sceptre. One calculated royal style proclaimed from Barad-dûr will draw him eastward like iron filings to a lodestone.",
                        "next": "enc_229",
                        "des": ("pPharazon_Dom", 0.45, "Autonomy_Fealty", 0.40, 0.04, ("Guile_Candor", 0.30, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.04),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch brazen heralds along the coasts proclaiming yourself King of Men and Lord of the Earth — calculated to scorch Pharazôn's pride.",
                "reactions": [
                    {
                        "text": "When your black-cloaked criers nail bronze decrees claiming sovereignty over all Men to Umbar's outer sea-gate, Ar-Pharazôn reportedly snaps his wine-goblet clean in two inside Armenelos. Blinded by offended majesty, the Golden King vows no lesser lord shall share Arda's sun — stepping willingly onto your chessboard.",
                        "next": "enc_229",
                        "des": ("Autonomy_Fealty", 0.48, "pPharazon_Dom", 0.45, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("pPharazon_Dom", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("Guile_Candor", -0.08),
                            ("FairForm_Terror", -0.06),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your ringing eastern titles electrify the road-cities of Rhûn, Khand, and Haradwaith, rallying a hundred thousand fierce levies beneath the Red Eye who believe the Lord of the Earth will finally hurl the arrogant Sea-Kings back into the surf forever.",
                        "next": "enc_228",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.38, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pKhamul_Autonomy", -0.08),
                        ],
                    },
                    {
                        "text": "Even distant Lindon shudders at the brazen challenge hurled across the sea. Gil-galad and Elendil's forebears exchange urgent raven-scrolls, sensing that the coming collision between Golden Armada and Dark Tower will shake the very pillars of the world.",
                        "next": "enc_229",
                        "des": ("pElendil_Terror", -0.42, "pElendil_Anchor", 0.38, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pElendil_Terror", -0.10),
                            ("pElendil_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Send Khamûl's shadowed couriers with eastern gold to bribe Umbar's jealous admirals, testing if Westernesse's fleet can rot at anchor.",
                "reactions": [
                    {
                        "text": "Two ambitious squadron-captains pocket your unmarked Haradric ingots with sweating palms, yet a third denounces your agent straight before the Golden King's marshals. Pharazôn's hold over his fleets proves steel-tight — convincing you that Mordor's Nine must prepare for full-scale maritime war.",
                        "next": "enc_228",
                        "des": ("pKhamul_Anchor", 0.42, "Guile_Candor", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", -0.08),
                            ("pPharazon_Dom", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Though the royal armada stays unbroken, your whispered bribes poison trust inside Umbar's admiralty. Paranoia grips Ar-Pharazôn's staff, leading him to command the eastern expedition personally rather than entrusting such dangerous glory to any subordinate.",
                        "next": "enc_229",
                        "des": ("pPharazon_Guile", 0.45, "p2Pharazon_Manwe_Sauron", 0.38, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pPharazon_Guile", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.04),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Khamûl slips unseen out of Umbar's iron-chained harbor upon a freezing midnight ebb-tide, bringing back exact mast-counts and draft-measures of five hundred towering warships under construction — naval intelligence worth ten times the gold spent testing Westernesse's loyalty.",
                        "next": "enc_228",
                        "des": ("Order_Chaos", 0.42, "p2Khamul_Elendil_Sauron", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("p2Khamul_Elendil_Sauron", 0.12),
                            ("pKhamul_Autonomy", -0.06),
                            ("Craft_Sorcery", -0.04),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send a veiled, silver-courteous scroll to Amandil's circle at Pelargir, widening the political dread between the Faithful and Pharazôn's court.",
                "vis": make_gate_and(
                    "Guile_Candor", "Greater Than or Equal To", -0.10,
                    "FairForm_Terror", "Greater Than or Equal To", -0.25,
                ),
                "perf": make_gate_and(
                    "pAmandil_Guile", "Greater Than or Equal To", -0.20,
                    "pPharazon_Guile", "Greater Than or Equal To", -0.20,
                ),
                "reactions": [
                    {
                        "text": "Couched in immaculate Quenya echoing ancient Ost-in-Edhil, your letter warns Amandil sorrowfully that Ar-Pharazôn's hubris will shatter both islands unless cooler heads intervene. Amandil burns the parchment instantly in grim disgust — yet royal informers note the eastern courier leaving his courtyard, sealing the Faithful's disgrace.",
                        "next": "enc_228",
                        "des": ("Guile_Candor", 0.48, "pAmandil_Guile", 0.42, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pAmandil_Guile", 0.14),
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("Domination_Mercy", -0.06),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Reading your exquisite phrasing between the lines, Amandil realizes a terrifying truth: the Dark Lord does not merely intend to fight Ar-Pharazôn ashore — he means to lure Westernesse's king into spiritual ruin. Yet no one in Armenelos will listen to a Faithful warning anymore.",
                        "next": "enc_229",
                        "des": ("p2Amandil_Pharazon_Manwe", 0.45, "FairForm_Terror", 0.40, 0.06, ("pAmandil_Guile", 0.35, -0.25)),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("p2Amandil_Pharazon_Manwe", 0.12),
                            ("FairForm_Terror", 0.08),
                            ("pAmandil_Guile", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "As royal inquisitors tighten their watch around Andúnië and Pelargir, Amandil's son Elendil quietly begins provisioning hidden longships — ensuring that even while you trap the Golden King, a lean steel remnant of the Faithful remains stubbornly beyond your reach.",
                        "next": "enc_228",
                        "des": ("pElendil_Anchor", 0.45, "p2Elendil_Sauron_Anchor", 0.40, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pElendil_Anchor", 0.12),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 5 — Eve of the Armada (enc_228, enc_229 -> enc_230)
    # ------------------------------------------------------------------
    {
        "id": "enc_228",
        "title": "Council of the Nine Beneath Orodruin",
        "acceptability": make_gate_and(
            "Ring_Anchor", "Greater Than or Equal To", -1.0,
            "pKhamul_Anchor", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "Deep inside Barad-dûr's vaulted war-chamber stand the Nine Ringwraiths in silent "
            "semicircle, their narrow silver crowns catching pale crimson reflections from Orodruin's "
            "open chimney. Even your black-armored Orc-marshals stay beyond the bronze doors, "
            "shivering at the frost-bite radiating from those nine motionless cloaks. Between you "
            "rests a carved ivory relief of the western seaboard from Belfalas to Umbar, pinned with "
            "crimson beads marking every shipyard smoke-plume reported by your spies. Westernesse "
            "is stripping whole provinces of cedar and bronze to build an armada greater than the "
            "swan-fleets of the War of Wrath. Your Nine await your cold verdict on how Mordor shall "
            "meet the Golden King."
        ),
        "options": [
            {
                "text": "Command the Witch-king and Khamûl to marshal every eastern road-legion while holding the Nine veiled until gilded sails appear.",
                "reactions": [
                    {
                        "text": "Nine hollow heads incline in absolute, clockwork unison. Within the hour swift black couriers pound down the basalt highways toward Rhûn, Khand, and Harad, summoning vast tribute hosts to Mordor's outer passes while your Ringwraiths slip silently into the western hills to measure the landing.",
                        "next": "enc_230",
                        "des": ("Order_Chaos", 0.48, "pKhamul_Anchor", 0.42, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("pKhamul_Autonomy", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Khamûl's dry whisper rasps like blown ash across the ivory map: eastern chariots and Haradric war-beasts outnumber the King's Men tenfold on dry land. Yet behind his pale helm-slit, the Witch-king stays ominously quiet — remembering how Númenórean steel bows cut through numbers at the Gwathló.",
                        "next": "enc_230",
                        "des": ("p2Khamul_Elendil_Sauron", 0.45, "Domination_Mercy", 0.38, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("p2Khamul_Elendil_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("Order_Chaos", 0.06),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Standing amid the nine still shadows you crafted from mortal ambition, you feel a cold architectural satisfaction: whatever happens upon the western coast, the iron spine of your eastern empire will endure unbroken for millennia.",
                        "next": "enc_230",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.40, 0.04, ("Order_Chaos", 0.35, -0.25)),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", -0.06),
                            ("Craft_Sorcery", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Remind the Nine that raw steel broke at the Gwathló; charge them to hold Mordor in silent discipline if you step alone into Pharazôn's grasp.",
                "reactions": [
                    {
                        "text": "A razor-thin tremor ripples across the nine unseen tethers — astonishment swiftly replaced by icy comprehension. The Witch-king bows deepest of all, recognizing a gambit worthy of Eregion's finest hour: let Ar-Pharazôn carry a smiling captive straight into Armenelos's heart while Barad-dûr stands guarded behind.",
                        "next": "enc_230",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.42, 0.12),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pPharazon_Guile", 0.12),
                            ("pKhamul_Anchor", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "You seal nine black-iron contingency writs with the One Ring's hot gold: should you cross the Sundering Sea unarmed, the Witch-king shall guard the Morannon, Khamûl shall hold Nûrn's granaries, and no eastern lord shall guess their Sovereign sits in gilded chains westward.",
                        "next": "enc_230",
                        "des": ("Order_Chaos", 0.45, "pKhamul_Autonomy", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pKhamul_Autonomy", 0.08),
                            ("Guile_Candor", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "For one freezing breath you weigh the hazard of leaving your One Ring — or carrying it — across wide ocean waters beyond Orodruin's hearth. Yet boldness anchored in cold mathematics has always shattered enemies who mistake armor for wisdom.",
                        "next": "enc_230",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.38, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Craft_Sorcery", -0.06),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Test the Witch-king's unbroken fealty through the One Ring, ensuring Barad-dûr cannot be betrayed to Gil-galad or Elendil in your absence.",
                "reactions": [
                    {
                        "text": "You press your ring-finger against the cold silver brow of your Chief Lieutenant until violet sparks hiss between metal and void. Not one shred of Númenórean kinship or independent hunger survives inside him — only honed malice and unbreakable fidelity tuned wholly to your pulse.",
                        "next": "enc_230",
                        "des": ("Ring_Anchor", 0.50, "Domination_Mercy", 0.42, 0.12),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("pKhamul_Autonomy", -0.12),
                            ("Craft_Sorcery", -0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Witnessing the Chief Wraith kneel motionless under your searing inspection, Khamûl and the seven southern riders draw their pale blades in silent oath. Mordor's citadel will stand locked against both Lindon's spears and Pelargir's ships for as long as the One endures.",
                        "next": "enc_230",
                        "des": ("Morgoth_Echo", 0.42, "FairForm_Terror", -0.40, 0.06, ("Ring_Anchor", 0.40, -0.25)),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pKhamul_Autonomy", -0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Khamul_Elendil_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you verify their absolute bondage, you reflect wryly on the contrast between the Nine and the Seven: Aulë's stone Dwarves defied your grip to burn in solitary gold-lust, whereas proud mortal princes traded their very breath for iron obedience.",
                        "next": "enc_230",
                        "des": ("pAule_Craft", 0.40, "Craft_Sorcery", -0.38, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", -0.08),
                            ("pAule_Craft", 0.08),
                            ("Ring_Anchor", 0.10),
                            ("pAule_Mercy", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_229",
        "title": "The Challenge of the Self-Crowned King",
        "acceptability": make_gate_and(
            "Autonomy_Fealty", "Greater Than or Equal To", -1.0,
            "Guile_Candor", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "At cold dawn you stand upon Barad-dûr's western parapet gazing over Ithilien's dark "
            "cedar ridges toward the faint metallic glint of the Great Sea. Across every paved "
            "highway from Rhûn to Haradwaith your bronze tablets now proclaim your imperial style: "
            "Tar-Mairon, King of Men, Lord of the Earth — titles hammered like iron spikes straight "
            "into the golden vanity of Armenelos. Your coastal outriders camp within bowshot of "
            "Umbar's outer dunes, taunting the Sea-Kings to defend their crumbling shore-forts. In "
            "the bitter morning air you settle the true purpose of your provocation before the sails "
            "of Westernesse lift above the western curve of the world."
        ),
        "options": [
            {
                "text": "Keep your brazen challenge ringing across Umbar's wharves, ensuring Ar-Pharazôn sails east in blazing wrath rather than wary counsel.",
                "reactions": [
                    {
                        "text": "Every harbor-wind carries your scorn straight across the Sundering Sea: that the gilded king of an island-province hides behind Valarin ships while a true Sovereign orders the wide continent. Furious beyond all prudent counsel, Ar-Pharazôn strips every harbor of timber to launch an overwhelming, pride-blinded armada.",
                        "next": "enc_230",
                        "des": ("Autonomy_Fealty", 0.48, "pPharazon_Dom", 0.45, 0.12),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pPharazon_Dom", 0.14),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Guile_Candor", -0.06),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Your eastern client-kings watch in breathless awe as you dare the greatest mortal empire ever raised to cross open ocean and face Gorgoroth. Whatever follows on the coastal plains, Rhûn and Harad will never forget whose banner stood unblinking before Westernesse.",
                        "next": "enc_230",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.38, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.08),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "In Pelargir's quiet stone archive, Amandil's scribes copy your bold eastern titles with trembling hands, perceiving clearly that you are playing Ar-Pharazôn's fierce temperament like a taut harp-string — tuning royal fury until every faithful warning drowns beneath brass trumpets.",
                        "next": "enc_230",
                        "des": ("Guile_Candor", 0.42, "pAmandil_Guile", 0.40, 0.04, ("pPharazon_Dom", 0.30, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pAmandil_Guile", 0.10),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("FairForm_Terror", -0.04),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Order your coastal captains to fall back in calculated stages, drawing any landing host far from its supply ships toward Mordor's dry wastes.",
                "reactions": [
                    {
                        "text": "Wells are salted along Harondor's chalk ridges and forward garrisons withdraw in crisp order behind the Ephel Dúath. Should Ar-Pharazôn choose iron combat over parley, his gilded legions will march hungry and waterless across cinder-dust straight beneath Barad-dûr's black arrows.",
                        "next": "enc_230",
                        "des": ("Order_Chaos", 0.48, "Craft_Sorcery", 0.38, 0.12),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Seeing your frontier banners recede without chaotic flight unsettles Umbar's sharpest tacticians, who recognize disciplined calculation rather than panic. Yet royalist flatterers quickly spin the withdrawal as cowardice — stoking Ar-Pharazôn's hunger for an easy, dazzling triumph.",
                        "next": "enc_230",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Guile", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.12),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", 0.06),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Your intact Haradric spear-columns and Variag horse-regiments settle cleanly along Nûrn's well-stocked supply lines without losing a single banner, leaving you wholly free on the decisive morning to choose either bitter iron siege or smooth, calculating diplomatic surrender.",
                        "next": "enc_230",
                        "des": ("pKhamul_Anchor", 0.42, "Autonomy_Fealty", 0.38, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pKhamul_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Autonomy", -0.06),
                            ("FairForm_Terror", -0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Polish your fairest, most majestic visage in secret obsidian mirrors — preparing a humbled sovereign's mask worthy of conquering Westernesse from inside.",
                "vis": make_metric_gate(
                    "FairForm_Terror", 0.20, "Guile_Candor", 0.25, 0.90,
                    "Order_Chaos", "Greater Than or Equal To", -0.30,
                ),
                "perf": make_gate_and(
                    "pPharazon_Guile", "Greater Than or Equal To", -0.25,
                    "Autonomy_Fealty", "Greater Than or Equal To", -0.25,
                ),
                "reactions": [
                    {
                        "text": "Behind bolted bronze doors you cast off scorched iron plates and smoke-blackened mail, reshaping your fana into tall, grave majesty — dark-haired, luminous-eyed, clad in unadorned silver-grey wool. No terrified slave, but a noble fallen emperor whose subtle counsel Ar-Pharazôn will ache to hear.",
                        "next": "enc_230",
                        "des": ("FairForm_Terror", 0.50, "Guile_Candor", 0.45, 0.12),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.14),
                            ("Guile_Candor", 0.14),
                            ("pPharazon_Guile", 0.12),
                            ("pCelebrimbor_Fair", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Even your oldest eastern guard-captains fall instinctively to one knee when you step briefly onto the balcony wearing that serene, Aulëan grace. If bronze walls could not break Westernesse at the Gwathló, this fair voice will bring Armenelos crashing down without drawing steel.",
                        "next": "enc_230",
                        "des": ("pPharazon_Guile", 0.45, "Order_Chaos", 0.40, 0.06, ("FairForm_Terror", 0.35, -0.25)),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("FairForm_Terror", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pPharazon_Guile", 0.10),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Craft_Sorcery", -0.04),
                        ],
                    },
                    {
                        "text": "Gazing into the polished obsidian glass, you feel a brief, razor-sharp twinge: wearing your fair form so closely before the wrath of the Valar may be the last time Arda ever sees Mairon unmarred. You tighten your resolve and turn toward the western stairs.",
                        "next": "enc_230",
                        "des": ("pAule_Mercy", -0.40, "Ring_Anchor", 0.38, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pAule_Mercy", -0.06),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
        ],
    },

    # ------------------------------------------------------------------
    # LAYER 6 — Act XV Finale (enc_230 -> enc_231, activates spool_16_umbar_armada)
    # ------------------------------------------------------------------
    {
        "id": "enc_230",
        "title": "White Sails Beyond the Horizon of Umbar",
        "acceptability": make_gate_and(
            "Order_Chaos", "Greater Than or Equal To", -1.0,
            "Ring_Anchor", "Greater Than or Equal To", -1.0,
        ),
        "prose": (
            "Fifteen centuries of the Dark Years crest in a single blinding sunrise. Behind your "
            "back rise the iron-ribbed obsidian walls of Barad-dûr, the Nine Nazgûl poised like "
            "sheathed winter lightning, the Seven Dwarf-hoards burning in jealous solitude beneath "
            "the mountain-roots, and the straight tribute-highways of Rhûn, Khand, and Haradwaith "
            "feeding Gorgoroth's furnaces. Now crimson beacon-fires leap peak to peak from Harondor "
            "to the Ephel Dúath: Umbar's watch-towers report a western sea blotted black and gold "
            "by ten thousand prows, purple banners, and brazen trumpets rolling thunder across the "
            "swell. Ar-Pharazôn the Golden has answered your titles with the mightiest mortal host "
            "ever launched upon Arda. Descending Barad-dûr's obsidian stair toward the western road, "
            "you choose the stance with which you will meet the Armada of Westernesse."
        ),
        "options": [
            {
                "text": "Descend in quiet, unruffled guile — ready to read Ar-Pharazôn's golden pride face-to-face and conquer Westernesse from within.",
                "reactions": [
                    {
                        "text": "Leaving iron mace and spiked helm inside your shadowed vault, you ride westward with only a light retinue while the One Ring beats steadily against your skin. Let the Golden King parade his brazen trumpets across Umbar's plain; a single humbled knee will pry open Armenelos itself.",
                        "next": "enc_231",
                        "des": ("Guile_Candor", 0.50, "FairForm_Terror", 0.42, 0.12),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_16_umbar_armada"],
                        "deactivate_spools": ["spool_15_nine_and_seven"],
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("FairForm_Terror", 0.10),
                            ("pPharazon_Guile", 0.12),
                            ("p2Pharazon_Manwe_Sauron", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Before clearing Gorgoroth's black arch, you glance back once at the Nine hooded silhouettes keeping silent vigil upon the ramparts. Your eastern empire stands sealed and ordered; now begins the sharpest diplomatic wager since your silver days in Ost-in-Edhil.",
                        "next": "enc_231",
                        "des": ("Order_Chaos", 0.45, "pKhamul_Anchor", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_16_umbar_armada"],
                        "deactivate_spools": ["spool_15_nine_and_seven"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Far to the north along Pelargir's piers, Amandil's lookouts report that no burning Orc-vanguard rushes to meet the Golden Armada. The Faithful shiver with sudden dread, realizing you have chosen a snare subtler than battle.",
                        "next": "enc_231",
                        "des": ("pAmandil_Guile", 0.45, "p2Amandil_Pharazon_Manwe", 0.38, 0.04, ("Guile_Candor", 0.35, -0.25)),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_16_umbar_armada"],
                        "deactivate_spools": ["spool_15_nine_and_seven"],
                        "effects": [
                            ("pAmandil_Guile", 0.12),
                            ("p2Amandil_Pharazon_Manwe", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Ride out clad in black mail at the head of your eastern legions and the Nine, daring the Golden King to test Mordor's iron first.",
                "reactions": [
                    {
                        "text": "Volcanic thunder answers your iron standard as seventy thousand Easterlings, Variags, and Haradrim pour through the western passes beneath nine pale banners of dread. Even if Ar-Pharazôn's gleaming steel ranks outshine every mortal host, he shall see the sovereign weight of the Dark Years before a single parley horn blows.",
                        "next": "enc_231",
                        "des": ("Domination_Mercy", 0.48, "Autonomy_Fealty", 0.42, 0.12),
                        "coupling": "Domination_Mercy",
                        "activate_spools": ["spool_16_umbar_armada"],
                        "deactivate_spools": ["spool_15_nine_and_seven"],
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pPharazon_Dom", 0.12),
                            ("Morgoth_Echo", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "As your black-armored columns crest the dry hills above Umbar and behold ten miles of gilded pavilions glinting like molten brass beside the sea, even your fiercest Haradric captains draw sharp, shaken breath — proving anew how swiftly naked strength can bend before Westernesse's splendor.",
                        "next": "enc_231",
                        "des": ("pPharazon_Dom", 0.45, "Morgoth_Echo", 0.38, 0.06),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_16_umbar_armada"],
                        "deactivate_spools": ["spool_15_nine_and_seven"],
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pElendil_Terror", -0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "The Witch-king reins his black stallion smoothly beside your stirrup along the dusty ridge, awaiting your nod to unleash cold terror or withdraw behind the mountains. Every instrument forged across fifteen centuries stands drawn and tuned as the Armada marches inland.",
                        "next": "enc_231",
                        "des": ("pKhamul_Anchor", 0.45, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_16_umbar_armada"],
                        "deactivate_spools": ["spool_15_nine_and_seven"],
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("p2Khamul_Elendil_Sauron", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pause upon Gorgoroth's western sill to anchor Barad-dûr's deep masonry and the Nine's tethers firmly to the One Ring before descending.",
                "reactions": [
                    {
                        "text": "Pressing your ringed palm once against the obsidian lintel of the Dark Tower, you verify every hidden foundation-chord from Orodruin's root to Khamûl's eastern highway. Come siege, chain, or drowning sea, your architecture in Middle-earth cannot be undone while this golden circle endures.",
                        "next": "enc_231",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.40, 0.12),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_16_umbar_armada"],
                        "deactivate_spools": ["spool_15_nine_and_seven"],
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "With your fortress sealed and your Nine ordered into deep reserve, you step down into the golden dust of the coast carrying nothing more deadly than patience, flawless memory, and the certainty that mortal fear of Death will hand you Westernesse.",
                        "next": "enc_231",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.42, 0.06, ("Ring_Anchor", 0.35, -0.25)),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_16_umbar_armada"],
                        "deactivate_spools": ["spool_15_nine_and_seven"],
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "A faint tremor ripples westward along the Unseen plane, felt dimly by Gil-galad in Lindon and Elendil in Pelargir alike: the Dark Years are closing, and the great collision between the Ring-lord and the Star-island has finally begun.",
                        "next": "enc_231",
                        "des": ("pElendil_Anchor", 0.42, "p2Elendil_Sauron_Anchor", 0.40, 0.04),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_16_umbar_armada"],
                        "deactivate_spools": ["spool_15_nine_and_seven"],
                        "effects": [
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_15_encounters(start_index: int = 215) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_15_nine_and_seven",
        specs=SPOOL_15_SPECS,
        start_creation_index=start_index,
        act_num=15,
    )

