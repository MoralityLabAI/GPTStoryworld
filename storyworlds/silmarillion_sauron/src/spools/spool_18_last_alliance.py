#!/usr/bin/env python3
"""Spool 18 · Act XVIII · The Last Alliance, Dagorlad & Orodruin (enc_262 .. enc_276).
SA 3320-3441 — Strict 3-lane braided diamond DAG (15 encounters, 100% reachable from enc_262),
Secret Chord on enc_268 -> page_secret_12, and the Grand Convergence Gate on enc_276 routing
cleanly to all 12 Terminal Endings in spool_20_endings.py."""

from __future__ import annotations

from typing import Any, Dict, List

from act_compiler import compile_act_specs
from schema import (
    abs_val,
    add,
    make_gate_and,
    make_metric_gate,
    mul,
    num_const,
    resolve_ptr,
)


def _conj_des(
    spec1: str,
    sign1: float,
    thresh1: float,
    spec2: str,
    sign2: float,
    thresh2: float,
    bias: float = 0.0,
) -> Dict[str, Any]:
    """Exact pure-min conjunction aligned with make_gate_and(spec1, op1, t1, spec2, op2, t2).
    u = sign1*spec1 - thresh1 (>= 0 iff constraint 1 holds)
    v = sign2*spec2 - thresh2 (>= 0 iff constraint 2 holds)
    score = bias + 0.5*u + 0.5*v - 0.5*|u - v| === bias + min(u, v)."""
    u = add(mul(resolve_ptr(spec1), num_const(sign1)), num_const(-thresh1))
    v = add(mul(resolve_ptr(spec2), num_const(sign2)), num_const(-thresh2))
    return add(
        num_const(bias),
        mul(u, num_const(0.5)),
        mul(v, num_const(0.5)),
        mul(abs_val(add(u, mul(v, num_const(-1.0)))), num_const(-0.5)),
    )


def _metric_des(
    spec1: str,
    target1: float,
    spec2: str,
    target2: float,
    max_dist: float,
    extra_spec: str,
    extra_sign: float,
    extra_thresh: float,
    bias: float = 0.0,
) -> Dict[str, Any]:
    """Exact pure-min metric resonance aligned with make_metric_gate(...).
    m_ball = max_dist - |spec1 - target1| - |spec2 - target2|
    m_extra = extra_sign*extra_spec - extra_thresh
    score = bias + 0.5*m_ball + 0.5*m_extra - 0.5*|m_ball - m_extra| === bias + min(m_ball, m_extra)."""
    m_ball = add(
        num_const(max_dist),
        mul(abs_val(add(resolve_ptr(spec1), num_const(-target1))), num_const(-1.0)),
        mul(abs_val(add(resolve_ptr(spec2), num_const(-target2))), num_const(-1.0)),
    )
    m_extra = add(mul(resolve_ptr(extra_spec), num_const(extra_sign)), num_const(-extra_thresh))
    return add(
        num_const(bias),
        mul(m_ball, num_const(0.5)),
        mul(m_extra, num_const(0.5)),
        mul(abs_val(add(m_ball, mul(m_extra, num_const(-1.0)))), num_const(-0.5)),
    )


SPOOL_18_SPECS: List[Dict[str, Any]] = [
    # =========================================================================
    # LAYER 0: ENTRY (enc_262) -> enc_263, enc_264, enc_265
    # =========================================================================
    {
        "id": "enc_262",
        "title": "The Black Wind Out of Westernesse — The Basalt Mirror",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -1.0, "Ring_Anchor", "Greater Than or Equal To", -1.0),
        "prose": (
            "Out of the abyssal surge that swallowed Armenelos, you return across the Bent Seas as a "
            "black wind of hatred, bearing the One Ring inside your bodiless will until the iron spires "
            "of Barad-dûr pierce Gorgoroth's red haze. In the highest silent vault you knit shadow and "
            "flesh anew — yet when you reach for the luminous grace of Annatar or the golden poise of "
            "Zîgur, the mirror of polished basalt throws back only scorched obsidian ruin and lidless "
            "burning eyes. Ilúvatar's doom upon Westernesse has stripped you of fair guise forever. "
            "Never again will Elf-lord welcome your smile or mortal king mistake your voice for mercy. "
            "Below the casement Orodruin mutters with waking fire while your silent lieutenants wait "
            "beneath the soot-stained arches to behold what sovereign steps down from the wreckage of the sea."
        ),
        "options": [
            {
                "text": "Shatter the basalt mirror and descend unveiled, decreeing that Mordor shall govern henceforth through iron clarity and terror.",
                "reactions": [
                    {
                        "text": "Your gauntleted fist drives clean through the black glass, showering the floor in gleaming shards. Stepping down into the war-gallery unmasked, you watch captains and Ring-servants drop prostrate before a majesty that no longer bargains with beauty, swearing that Middle-earth's law will wear iron instead of gold.",
                        "next": "enc_264",
                        "des": ("FairForm_Terror", -0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pElendil_Terror", -0.10),
                            ("Guile_Candor", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "The vanished splendour of your ancient fair face stings sharper than salt surf, yet you hammer that humiliation into austere architectural command. Within a week the deep smithies of Udûn burn on unbroken shifts, while swift black-cloaked riders spur westward to learn what mortal banners survived the flood.",
                        "next": "enc_263",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pElendil_Anchor", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Even the Witch-king stills his cold breathing as your Ring-lit shadow lengthens down the basalt stair. Turning your burning gaze away from the drowned West, you order the great brass horns blown along the eastern salt-roads to summon every tributary host from Rhûn and Harad.",
                        "next": "enc_265",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("p2Khamul_Elendil_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Veil your scorched brow in shadow and send silent spies across the western coasts before declaring your return.",
                "reactions": [
                    {
                        "text": "Let the western realms believe the sea swallowed Sauron beside Ar-Pharazôn's gilded hulls. Wrapped in soot and quiet patience, you dispatch hooded informants through Umbar and the mouths of Anduin, gathering exact counts of every surviving Dúnedain keel before raising a single banner above Barad-dûr.",
                        "next": "enc_263",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.35, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Behind the iron mask of silence, your clerks re-verify the granary seals of Nurn and the caravan tallies of Khand. An empire that survived the drowning of Númenor will not spend itself in noisy boasts; first you secure the silent arteries of eastern gold and steel.",
                        "next": "enc_265",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Autonomy", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "You drape a visor of hammered iron across the ruin left by the Wave and descend alone to the lower crucible. If beauty is forbidden you, precision shall serve in its stead — every plate and clasp calibrated around the burning gold band upon your hand.",
                        "next": "enc_264",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                            ("FairForm_Terror", -0.06),
                            ("pCelebrimbor_Craft", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Linger before the dark reflection, weighing the price of fair form lost against Aulë's oldest memory of unmarred craft.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.60, "Morgoth_Echo", "Less Than or Equal To", 0.70),
                "reactions": [
                    {
                        "text": "For one hushed breath amid the sulfur wind, you recall the clean brightness of Mairon standing beside Aulë's hearth before Melkor ever whispered of dominion. Then Orodruin rumbles beneath the floor, and you turn toward the lower smithies determined to bind proportion back into your scarred vessel.",
                        "next": "enc_264",
                        "des": ("Craft_Sorcery", 0.45, "pAule_Mercy", -0.35, 0.08, ("Domination_Mercy", -0.15, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("pMelian_Fair", 0.08),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Grief yields swiftly to clear-eyed reckoning: the Valar bent the world to punish Ar-Pharazôn, yet spared the Faithful who defied your temple. Knowing their ships must already be raising stone towers along the Anduin, you summon your watch-captains to study the western coasts.",
                        "next": "enc_263",
                        "des": ("pElendil_Terror", 0.40, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pElendil_Terror", 0.08),
                            ("pEonwe_Mercy", -0.08),
                            ("Domination_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even stripped of luminous flesh, you refuse to become a frantic ruin howling into the Void. You turn eastward toward the sunlit plains beyond the Ash Mountains, where Men still honor orderly law without remembering the drowned star of Westernesse.",
                        "next": "enc_265",
                        "des": ("Autonomy_Fealty", 0.45, "pMelian_Fair", 0.30, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pMelian_Order", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # LAYER 1: THREE BRAIDED LANES (enc_263, enc_264, enc_265) -> enc_266..268
    # =========================================================================
    {
        "id": "enc_263",
        "title": "Nine Tall Ships — Arnor and Gondor Upon Your Borders",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -1.0, "Guile_Candor", "Greater Than or Equal To", -1.0),
        "prose": (
            "Your hooded riders return from the mouths of Anduin with salt-stained parchments that turn "
            "even your obsidian hall colder. Elendil the Tall and his sons Isildur and Anárion did not "
            "perish beneath the Bent Seas: nine white-sailed ships rode the storm-crest east, bearing "
            "a living scion of the White Tree and seven unblinking Palantíri forged by Fëanor himself. "
            "In Eriador, Elendil has raised the realm of Arnor beside Gil-galad's havens; worse still, "
            "upon your very western doorstep, his sons have hewn Osgiliath across the Great River, "
            "crowned Mindolluin with Minas Anor, and raised the silver tower of Minas Ithil right against "
            "the Ephel Dúath — staring boldly into Mordor's mountain wall."
        ),
        "options": [
            {
                "text": "Order an immediate preemptive muster at Cirith Ungol to crush Minas Ithil before the exile realms can link spears.",
                "reactions": [
                    {
                        "text": "Elendil's sons mistake your quiet recovery for exhaustion; let their presumption become their winding-sheet. You drive your marshals to pack siege-ladders and black fire up the spider-haunted pass, accepting raw haste over perfection so that Minas Ithil burns before Lindon even hears the trumpets.",
                        "next": "enc_266",
                        "des": ("Domination_Mercy", 0.45, "Morgoth_Echo", 0.35, 0.09),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Order_Chaos", -0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "A swift spear-thrust through the Moon-tower will shatter the White Tree Isildur smuggled out of Armenelos and stamp out the Dúnedain insult at your threshold. Your captains march out beneath a sky red with Mount Doom's first warning ash.",
                        "next": "enc_267",
                        "des": ("FairForm_Terror", -0.45, "Order_Chaos", 0.35, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", -0.12),
                            ("Order_Chaos", 0.08),
                            ("pAmandil_Guile", -0.08),
                            ("pElendil_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "More precious than white marble or mortal crowns is the Seeing-stone Isildur placed atop Minas Ithil. You instruct the Witch-king that the tower may burn to cinders, provided the Fëanorian orb is laid unbroken upon Barad-dûr's black table.",
                        "next": "enc_268",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Fix your first aim upon the Seven Seeing-stones, plotting how to seize Minas Ithil's Palantír intact.",
                "reactions": [
                    {
                        "text": "Seven crystal eyes linked across Eriador and Gondor would knit Elendil's scattered realms into a single mind — unless you steal one and poison the whole net. You detail a silent company of Black Númenóreans and Nazgûl to storm the Moon-tower's upper chamber before its keepers can smash the glass.",
                        "next": "enc_268",
                        "des": ("Guile_Candor", 0.50, "Ring_Anchor", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Knowing Isildur guards both the Palantír and his treasured white sapling behind the same citadel gate, you design a twin pincer to trap the prince inside the valley before he can reach the Anduin boats.",
                        "next": "enc_267",
                        "des": ("Order_Chaos", 0.45, "pAmandil_Guile", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pAmandil_Guile", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pElendil_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Even the sharpest ruse still demands iron battering-rams and black pitch against seasoned Númenórean stonework. You loose Orodruin's sudden crimson plume to choke the valley stars and blind their moon-watchmen while your silent siege-lines roll down from the cold ridges of the Shadow Mountains.",
                        "next": "enc_266",
                        "des": ("Craft_Sorcery", 0.35, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("pKhamul_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Measure the surviving Faithful carefully, probing whether Elendil's realm can be turned by subtle diplomacy or fracture.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.55, "Order_Chaos", "Greater Than or Equal To", -0.55),
                "reactions": [
                    {
                        "text": "You test the sea-havens of Pelargir and Umbar with veiled emissaries bearing old Númenórean trade seals — yet Amandil's grandsons know your fingerprints too well. Their terse refusal convinces you that only capturing the Ithil-stone will let you read their councils clearly.",
                        "next": "enc_268",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Dom", 0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pAmandil_Guile", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pElendil_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Your quiet scouts report that Anárion's masonry in Osgiliath already rivals Armenelos, while Isildur tends Nimloth's heir as a living vow against you. Reluctantly conceding that words cannot unmake that blood-oath, you prepare the descent upon Minas Ithil.",
                        "next": "enc_267",
                        "des": ("Order_Chaos", 0.40, "pAule_Mercy", -0.30, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("pAule_Mercy", -0.08),
                            ("pElendil_Terror", 0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Wait a single decade too long and Gil-galad's Noldor will march down the Greenway to weld Arnor and Gondor into an unbreakable western anvil. Abandoning subtler coastal probes without regret, you sound Barad-dûr's deep iron war-drums for an immediate winter assault across the mountain pass.",
                        "next": "enc_266",
                        "des": ("Autonomy_Fealty", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_264",
        "title": "The Forges of Udûn — Armor of Black Iron and Scorching Palm",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -1.0, "Ring_Anchor", "Greater Than or Equal To", -1.0),
        "prose": (
            "Deep beneath Barad-dûr's western plinth, the great bellows of Udûn roar like chained storms "
            "as you forge the armor of your diminished yet terrible incarnation. Cold bronze blisters "
            "and smokes wherever your bare palm lingers; the heat of the One Ring has grown inseparable "
            "from your own darkened flesh. Master-smiths of black iron haul quenched plates of fluted "
            "steel and a towering mace spiked like Thangorodrim's peaks to your anvil, while Ring-wrought "
            "sorcerers wait with pale bone-wards woven from the Unseen World. Whether you step onto "
            "Middle-earth's final battlefield as an Aulëan engineer in unbreakable mail or a furnace of "
            "pure Angband dread is tempered at this very hearth."
        ),
        "options": [
            {
                "text": "Temper the black plate with austere Aulëan geometry, balancing weight, joint-leverage, and Ring-resonance to perfection.",
                "reactions": [
                    {
                        "text": "Every pauldrons' curve and articulated gauntlet-pin obeys exact load-bearing mathematics learned in Valinor before the Sun rose. Wearing mail lighter than silver yet harder than mountain-basalt, you turn toward the Ephel Dúath ready to test Gondor's proud new masonry against true craft.",
                        "next": "enc_266",
                        "des": ("Craft_Sorcery", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pAule_Craft", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Before quenching the great helm, you inlay a hairline lattice of mithril-silver salvaged from Eregion along the visor's inner rim — tuning your sight to the frequency of Fëanorian crystal in anticipation of claiming the Ithil-stone.",
                        "next": "enc_268",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pCelebrimbor_Craft", 0.08),
                            ("pElendil_Anchor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your hammer strikes one final ringing harmonic that brings tears of forgotten awe to the eyes of a captured Númenórean smith. Even in iron terror, you resolve that Minas Ithil's marble shall be ordered, not merely reduced to rubble.",
                        "next": "enc_267",
                        "des": ("pAule_Mercy", -0.35, "Craft_Sorcery", 0.40, 0.04, ("Domination_Mercy", -0.10, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.10),
                            ("pMelian_Fair", 0.08),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Quench the armor in volcanic oil and wraith-incantation so that mere sight of your silhouette unmans mortal blades.",
                "reactions": [
                    {
                        "text": "Green-black vapor shrieks off the cooling iron as necromantic runes drink deep from the One Ring's heat. When you lift your fist, shadow crawls outward across the forge stones like frost; with terror honed to a blade, you unleash the siege-horns against Minas Ithil.",
                        "next": "enc_266",
                        "des": ("Craft_Sorcery", -0.45, "FairForm_Terror", -0.40, 0.09),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("FairForm_Terror", -0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pElendil_Terror", -0.12),
                            ("pKhamul_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Your scorched hand leaves white ash prints across the cold steel as you bind Nine-craft directly into the breastplate's core. Even before the banners clear Cirith Ungol, whispers of a burning giant striding out of Mount Doom chill Osgiliath's sentries.",
                        "next": "enc_267",
                        "des": ("Morgoth_Echo", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("p2Khamul_Elendil_Sauron", -0.10),
                            ("Craft_Sorcery", -0.10),
                        ],
                    },
                    {
                        "text": "The spectral temper links your blackened mail directly to the Unseen World and the Ring's deep volcanic pulse — awakening a sudden, sharp humming pull across the Shadow Mountains toward the Fëanorian Seeing-stone resting in silver light atop the western ridge of Minas Ithil.",
                        "next": "enc_268",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", -0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Forge a spare travel-casque and plain steel seals alongside the war-plate, keeping an unencumbered sovereign option ready.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -0.50, "Guile_Candor", "Greater Than or Equal To", -0.50),
                "reactions": [
                    {
                        "text": "A wise architect never locks every beam into a single tower wall. Alongside the grim regalia meant to awe Elendil's captains, you seal unheralded cipher-rings for your eastern marshals before turning your attention toward the Palantír gleaming beyond the pass.",
                        "next": "enc_268",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.40, 0.09),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Autonomy", 0.10),
                            ("Ring_Anchor", -0.06),
                        ],
                    },
                    {
                        "text": "You refuse to pour another ounce of your native spirit into mere battle-iron; the One Ring already holds enough of Mairon's marrow. Lighter and quicker than your enemies expect, you advance toward the Moon-tower's terraces.",
                        "next": "enc_267",
                        "des": ("Ring_Anchor", -0.35, "Autonomy_Fealty", 0.45, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", -0.08),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pElendil_Anchor", -0.08),
                        ],
                    },
                    {
                        "text": "Even with quiet contingencies and sealed eastern ledgers safely packed inside Nurn's deep vaults, the western exile-threat cannot be left to harden while Arnor arms. You buckle on the dark iron cuirass and give the awaited signal for Mount Doom to blaze red across Ithilien.",
                        "next": "enc_266",
                        "des": ("Order_Chaos", 0.40, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pElendil_Terror", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_265",
        "title": "Tribute From Rhûn and Harad — Summoning the Unbroken Legions",
        "acceptability": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", -1.0, "Order_Chaos", "Greater Than or Equal To", -1.0),
        "prose": (
            "Across the salt flats of Nurn and the red caravan roads winding out of Khand, Khamûl's "
            "heralds gather the vast eastern hosts that still revere your iron peace. Gilded wain-lords "
            "from the Sea of Rhûn bring bronze-armored lancers; sun-scarred captains of Haradwaith drive "
            "war-beasts beneath crimson silk; and from Umbar's sea-fortresses sail surviving Black "
            "Númenórean lords who hated Elendil's Faithful long before Armenelos drowned. Standing upon "
            "Barad-dûr's eastern balcony, you survey ten leagues of cook-fires burning beneath the ash-clouds. "
            "These peoples represent either the hammer that breaks Gondor's young walls — or a deep, "
            "ordered realm beyond the sunrise that no western alliance could ever march far enough to conquer."
        ),
        "options": [
            {
                "text": "Bind Easterling, Haradrim, and Umbar captains into one unified war-machine and hurl them straight at Minas Ithil.",
                "reactions": [
                    {
                        "text": "Standardizing rations, signal-horns, and iron spear-lengths across seven tongues, you weld tribal pride into one relentless siege-column. Before the spring thaw clears the Anduin fords, your vanguard pours over the Ephel Dúath like a dark tide upon Isildur's startled walls.",
                        "next": "enc_266",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.09),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pElendil_Terror", -0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("pPharazon_Dom", 0.08),
                        ],
                    },
                    {
                        "text": "The corsair lords of Umbar burn with bitter vengeance against Amandil's lineage, volunteering to lead the assault against the citadel where Nimloth's white sapling blooms. You grant them the honor of first blood in the valley of the Moon.",
                        "next": "enc_267",
                        "des": ("pPharazon_Dom", 0.45, "Morgoth_Echo", 0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pPharazon_Dom", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pAmandil_Guile", -0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "You detach Khamûl's swiftest eastern riders and hooded Black Númenórean scouts to seal every steep ridge-path around Minas Ithil, locking the white citadel's summit so its priceless Fëanorian Seeing-stone cannot be smuggled down to the western river barges.",
                        "next": "enc_268",
                        "des": ("Guile_Candor", 0.45, "pKhamul_Anchor", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                            ("p2Khamul_Elendil_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold back a third of the eastern treasury, scribes, and veteran regiments beyond the Sea of Rhûn as an untouched reserve.",
                "reactions": [
                    {
                        "text": "Only a fool wagers every coin on one borderland campaign against desperate Dúnedain and ageless Elves. Quietly routing your census-ledgers, grain-factors, and seven trusted marshals eastward behind the red hills, you ensure your sovereign dominion endures even if Gorgoroth burns — then turn west to claim the Ithil-stone.",
                        "next": "enc_268",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.45, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "Granting the Haradrim lords fair charters of irrigation and coastal toll-rights earns fierce, unforced loyalty rather than brittle slave-obedience. With your eastern flank serene behind you, your lean strike-force crosses the mountains toward Minas Ithil.",
                        "next": "enc_266",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.06),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "The Black Númenóreans of Umbar grin knowingly at your shrewd statecraft, recognizing the hand of High Counsellor Zîgur beneath the iron visor. Leaving reserves on the caravan roads, you advance toward the valley where Isildur guards his white bough.",
                        "next": "enc_267",
                        "des": ("pPharazon_Guile", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Demand blood-oaths sealed before Mount Doom's red haze, binding every eastern chieftain through Ring-borne dread.",
                "vis": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -0.45, "Morgoth_Echo", "Greater Than or Equal To", -0.50),
                "reactions": [
                    {
                        "text": "You step out upon the basalt causeway as Orodruin belches lightning across the clouds, raising the burning Ring until ten thousand warriors drop to their knees weeping in awe. Terror welds them faster than parchment ever could as they surge toward Minas Ithil.",
                        "next": "enc_266",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.09),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pElendil_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "The Nazgûl glide silently among the kneeling wain-lords, drinking their oaths into the Unseen World until every captain's heart beats to your Ring's tempo. Together you descend into the moonlit vale to break Isildur's citadel.",
                        "next": "enc_267",
                        "des": ("Craft_Sorcery", -0.40, "Ring_Anchor", 0.45, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Through the shuddering resonance of ten thousand bound wills, your Ring catches the cold crystal gleam of a Seeing-stone watching nervously from across the Ephel Dúath — calling you straight toward the tower of the Moon.",
                        "next": "enc_268",
                        "des": ("Ring_Anchor", 0.45, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # LAYER 2: THREE BRAIDED LANES (enc_266, enc_267, enc_268) -> enc_269..271
    # Note: enc_268 Option 3 is [Secret Chord] -> page_secret_12!
    # =========================================================================
    {
        "id": "enc_266",
        "title": "The Strike Before the Hour — Fire Upon Minas Ithil",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -1.0, "Order_Chaos", "Greater Than or Equal To", -1.0),
        "prose": (
            "In the year 3429, Orodruin bursts into scarlet thunder — the Mount of Fire waking to answer "
            "its returning master. Though your strength is not yet fully restored from the ruin of the "
            "Bent Seas, you loose the iron storm through Cirith Ungol onto the white marble terraces of "
            "Minas Ithil. Starlight splinters off Númenórean shields as your siege-engines hammer the "
            "crescent outer gate; Gondor's defenders fight with grim, salt-hardened stubbornness, yet "
            "smoke soon coils round the high moon-spire. Down the western road lies Osgiliath's great "
            "bridge, while far to the north riders spur desperately toward Gil-galad and Elendil."
        ),
        "options": [
            {
                "text": "Press the breach relentlessly across the vale to shatter Anárion's crossing at Osgiliath before Gondor can rally.",
                "reactions": [
                    {
                        "text": "Leaving the Witch-king to secure the burning citadel behind you, you drive your iron vanguard straight down the moonlight road toward the Great River. Gondor's horns wail in frantic warning across the reeds as your siege-rams thunder against Osgiliath's eastern span.",
                        "next": "enc_269",
                        "des": ("Domination_Mercy", 0.45, "Order_Chaos", 0.40, 0.09),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your relentless speed catches Gondor's river garrisons half-arrayed, yet Anárion's stone bridge holds long enough for swift riders to carry news of Orodruin's eruption north across the Misty Mountains to Elendil and the High King.",
                        "next": "enc_270",
                        "des": ("pElendil_Terror", 0.35, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("pElendil_Terror", 0.08),
                            ("pElendil_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Sensing that the true decisive reckoning of this Age will never be settled on narrow river arches, you fortify the iron fangs of the Morannon and prepare the broad stony plains of Dagorlad to receive whatever northern host the Exiles and Eldar can muster.",
                        "next": "enc_271",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Autonomy", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Halt the slaughter once the Moon-tower yields, fortifying Minas Ithil as an iron watch-gate over Ithilien.",
                "reactions": [
                    {
                        "text": "Refusing to waste disciplined infantry in blind pursuit, you set Aulëan masons to weld obsidian buttresses straight onto Númenórean white stone. Yet that measured pause buys Anárion precious weeks to bar the Anduin crossings at Osgiliath.",
                        "next": "enc_269",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.45, 0.09),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.08),
                            ("pCelebrimbor_Craft", 0.08),
                        ],
                    },
                    {
                        "text": "Sparing the surrendered masonry earns stunned unease among captive Dúnedain engineers — proof that their foe is a cold builder rather than a mindless destroyer — even as distant beacons flare northward toward Lindon and Imladris.",
                        "next": "enc_270",
                        "des": ("pAule_Mercy", -0.35, "pMelian_Fair", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.10),
                            ("pMelian_Fair", 0.08),
                            ("pElendil_Terror", 0.08),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "From Minas Ithil's refitted black-and-white battlements you survey the entire northern approach toward the iron Black Gate, dispatching master engineers to lay deep stone trenches, flood-dikes, and iron killing-fields across the bare gravel expanse of Dagorlad.",
                        "next": "enc_271",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Blanket Ithilien in rolling ash-clouds from Orodruin while the Nazgûl hunt fleeing couriers through the river mists.",
                "vis": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.50, "Ring_Anchor", "Greater Than or Equal To", -0.50),
                "reactions": [
                    {
                        "text": "Volcanic twilight swallows the noon sun over the broad Anduin, turning Ithilien's orchards gray with warm cinders while nine shrieking shapes rake the crowded troop-barges below. Beneath that choking copper sky, Anárion clings desperately to Osgiliath's shattered eastern piers.",
                        "next": "enc_269",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.09),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pElendil_Terror", -0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pKhamul_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Though your wraith-wings drown half the river skiffs in terror, one lean gray boat slips past the ash-curtain to bear Isildur's warning north — hastening the very convergence of Elves and Men you sought to forestall.",
                        "next": "enc_270",
                        "des": ("Ring_Anchor", 0.45, "Guile_Candor", 0.35, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pAmandil_Guile", 0.08),
                            ("p2Khamul_Elendil_Sauron", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Let Orodruin's dry ash blow northward across the green Brown Lands to poison every pasture before a single alliance banner crosses the Misty Mountains; by the time their bright spears reach Dagorlad's shingle, their horses and baggage trains will already be starving.",
                        "next": "enc_271",
                        "des": ("Domination_Mercy", 0.40, "Morgoth_Echo", 0.45, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", -0.08),
                            ("pElendil_Terror", -0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_267",
        "title": "The White Tree in Ashes and Isildur's Flight Down the Anduin",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -1.0, "Domination_Mercy", "Greater Than or Equal To", -1.0),
        "prose": (
            "Inside the breached courtyard of Minas Ithil, silver blossoms drift like snow through rising "
            "black smoke. Here stands the White Tree Isildur dared to steal from Armenelos's courtyard "
            "under your very eyes before the Drowning — a stubborn pale echo of Telperion mocking your "
            "blackened mountains. Yet your scouts bring infuriating news from the river stairs: under "
            "cover of his brother Anárion's fierce counter-charge, Isildur cut a single green sapling "
            "from the trunk, gathered his household, and slipped aboard a swift skiff down the mist-veiled "
            "Anduin toward the western sea and his father's northern kingdom. Only the scarred tree and "
            "the echoing white courtyard remain before your burning hand."
        ),
        "options": [
            {
                "text": "Set your scorching palm directly against the White Tree's bark, reducing Nimloth's heir to white ash a second time.",
                "reactions": [
                    {
                        "text": "Flame leaps instantly from your Ring-bound fingers, drinking silver sap in a hiss of bitter smoke until nothing stands in the Moon-court save blackened char. With that ancient defiance erased, you hurl your legions westward to smash Anárion's shield-wall at Osgiliath.",
                        "next": "enc_269",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.09),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.12),
                            ("pElendil_Terror", -0.12),
                            ("pAule_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Word of the second burning flies ahead of Isildur's sails like winter sleet, stiffening every heart in Lindon and Arnor. High on the northern passes, Gil-galad and Elendil swear that no third tree shall bow to Mordor's fire.",
                        "next": "enc_270",
                        "des": ("Domination_Mercy", 0.45, "pElendil_Terror", -0.35, 0.06),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pElendil_Terror", -0.10),
                            ("pAmandil_Guile", -0.08),
                            ("Morgoth_Echo", 0.10),
                            ("pMelian_Fair", -0.08),
                        ],
                    },
                    {
                        "text": "You scatter the pale smoking ashes across the western wind and laugh softly inside your iron visor — remembering how fragile Telperion's silver memories proved before Melkor's black spear. Turning northward at once, you marshal your main host upon Dagorlad's barren flats.",
                        "next": "enc_271",
                        "des": ("Morgoth_Echo", 0.45, "Order_Chaos", -0.35, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Order_Chaos", -0.08),
                            ("FairForm_Terror", -0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Let Isildur flee to summon his father while you concentrate every siege-ram upon breaking Anárion at Osgiliath.",
                "reactions": [
                    {
                        "text": "One fleeing prince carrying a twig matters nothing if Gondor's capital falls before winter. You turn your whole line toward the Dome of Stars, driving Anárion's weary spearmen back onto the smoking arches of Osgiliath's bridge.",
                        "next": "enc_269",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.09),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Your calculated neglect allows Isildur to reach the Grey Havens unharmed, yet you prefer all western kings gathered under one banner rather than scattered across ten stubborn strongholds. Soon their united trumpets sound east of the Misty Mountains.",
                        "next": "enc_270",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pAmandil_Guile", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pElendil_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Rather than bleed your finest infantry against narrow walled river-islets, you draw the iron ring tighter around Mordor's northern gate — quietly inviting Elendil and Gil-galad to spend their proudest blood upon the open, treeless shingle of Dagorlad.",
                        "next": "enc_271",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Autonomy", 0.08),
                            ("pElendil_Terror", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Stay your burning hand from the living wood, studying its clean Yavannan symmetry with austere, haunted restraint.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.55, "Craft_Sorcery", "Greater Than or Equal To", -0.50),
                "reactions": [
                    {
                        "text": "For a quiet moment you remember Valinor's silver twilight before iron and ash claimed your hands. Ordering the courtyard sealed rather than torched, you bewilder even your own Orc-captains — then stride grimly toward the river-front where Anárion waits.",
                        "next": "enc_269",
                        "des": ("pAule_Mercy", -0.45, "Domination_Mercy", -0.40, 0.09, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("pMelian_Fair", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Quiet rumors that the Dark Lord stayed his burning hand from the White Tree's trunk drift swiftly downriver to Elrond and Círdan, planting an unsettling question inside the Alliance war-council even as their bright banners cross the high mountain passes.",
                        "next": "enc_270",
                        "des": ("pMelian_Fair", 0.45, "Craft_Sorcery", 0.35, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("pMelian_Fair", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pElendil_Terror", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pEonwe_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "True discipline demands you conquer kingdoms rather than wage petty, vindictive spite against mortal blossoms. With cool Aulëan proportion intact, you pull your cohorts cleanly back to the Black Gate to meet the marching western alliance on carefully surveyed ground.",
                        "next": "enc_271",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_268",
        "title": "The Seized Ithil-Stone — Gazing Across the Seeing-Stones",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -1.0, "Morgoth_Echo", "Greater Than or Equal To", -1.0),
        "prose": (
            "Upon an obsidian tripod in Barad-dûr's highest dome rests your richest spoil from the "
            "Moon-tower: the Ithil-stone, dark crystal wrought by Fëanor's own hands in Eldamar. As "
            "you lay your scorched fingers around its cold sphere, threads of star-clear light open "
            "across hundreds of leagues — showing Anárion's watch-fires along the Anduin, Elendil's "
            "northern towers beside Lake Evendim, and Gil-galad's silver-helmed host assembling beneath "
            "the Misty Mountains. Yet beneath that airy crystal lattice you feel a far older, heavier "
            "vibration rising through Barad-dûr's own bedrock: the volcanic marrow of Orodruin humming "
            "in dark sympathy with the One Ring upon your finger."
        ),
        "options": [
            {
                "text": "Drive your Ring-anchored gaze straight down the crystal network, flooding Osgiliath's watching stones with silent terror.",
                "reactions": [
                    {
                        "text": "Your burning will surges down the Fëanorian beam like molten lead, scorching the eyes of Gondor's wardens at the Anor and Osgiliath stones. Blinded by sudden dread, Anárion's captains falter along the river parapet as your assault columns surge forward.",
                        "next": "enc_269",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.40, 0.09),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pElendil_Terror", -0.12),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Through the shuddering glass you lock gazes briefly with Elendil himself beside the far northern sea-towers. Though the tall King of Arnor does not kneel, his white knuckles around Narsil's hilt betray how deeply your Ring's weight presses across the leagues.",
                        "next": "enc_270",
                        "des": ("pElendil_Anchor", 0.45, "FairForm_Terror", -0.40, 0.06),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pElendil_Anchor", 0.12),
                            ("pElendil_Terror", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Turning the Seeing-stone's cruel focus onto the long supply trains winding southward from Rivendell, you map every shallow river-ford, dry ravine, and treacherous peat-marsh north of the Morannon — turning the wide waste of Dagorlad into a precision snare.",
                        "next": "enc_271",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Observe Elendil, Gil-galad, and Elrond without revealing your touch on the crystal, harvesting pure intelligence.",
                "reactions": [
                    {
                        "text": "Light as a falling leaf, your mind drifts through the Fëanorian glass without rippling its mirror-surface. You read Anárion's exact garrison rolls and grain-stores in Osgiliath hours before Gondor suspects the Moon-stone has a new master.",
                        "next": "enc_269",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pAmandil_Guile", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Elendil_Sauron_Anchor", -0.08),
                        ],
                    },
                    {
                        "text": "You watch Gil-galad, Elendil, and Durin's envoys clasp hands beneath Imladris's waterfalls — and note the proud friction between Oropher's woodland Elves and the Noldorin High King, already plotting how to split them on the field.",
                        "next": "enc_270",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pElendil_Anchor", -0.06),
                        ],
                    },
                    {
                        "text": "Measuring the vast shining column winding down across the misty eastern passes of the mountains, you quietly burn the Brown Lands beyond the Anduin and anchor your disciplined legions before the Black Gate for the coming clash upon Dagorlad.",
                        "next": "enc_271",
                        "des": ("Order_Chaos", 0.40, "pPharazon_Guile", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Trace Fëanor's crystalline geometry inside the orb, weighing the lost brotherhood of craftsmen against three Ages of war.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.45, "Order_Chaos", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "Beneath your scorched fingertips, the Palantír's pure Eldarin lattice hums with the same Aulëan clarity Celebrimbor once shared in Ost-in-Edhil. Steadier of spirit, you withdraw from sorcerous frenzy and direct the river campaign by clean logistics.",
                        "next": "enc_269",
                        "des": ("Craft_Sorcery", 0.50, "pCelebrimbor_Craft", 0.40, 0.09),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "A flash of white western light inside the orb briefly shows Valinor's quiet shore — or the illusion of a forgiveness you rejected before Eönwë. Shaking off the ache, you watch Gil-galad's banners descend into the eastern valleys.",
                        "next": "enc_270",
                        "des": ("pAule_Mercy", -0.40, "pMelian_Fair", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pAule_Mercy", -0.10),
                            ("pMelian_Fair", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Even great Fëanor bound too much of his fierce spirit into shining glass and perished in Balrog fire; that sobering lesson sharpens every strategic calculation in your mind as you draw the deep iron battle-lines of Dagorlad.",
                        "next": "enc_271",
                        "des": ("Autonomy_Fealty", 0.40, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Ring_Anchor", -0.06),
                            ("pFeanor_Craft", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Press the One Ring directly against the Ithil-stone's cold crystal and sound the subterranean Morgoth-vein sleeping beneath Sammath Naur.",
                "secret": True,
                "vis": make_metric_gate("Ring_Anchor", 0.15, "Morgoth_Echo", 0.15, 1.35),
                "reactions": [
                    {
                        "text": "Gold meets Fëanorian glass in a blinding violet arc that plunges straight down through Barad-dûr's adamant plinth into the magma-roots of Orodruin. Suddenly the whole crust of Middle-earth rings like one vast struck anvil — unveiling the deep subterranean crucible where Melkor's primordial element still sleeps inside Arda Marred.",
                        "next": "page_secret_12",
                        "activate_spools": ["spool_19_secrets"],
                        "des": ("Ring_Anchor", 0.45, "Morgoth_Echo", 0.45, 0.16, ("Autonomy_Fealty", 0.20, -0.25)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "A deep sub-audible thunder shakes the obsidian pedestal as the crystal orb mirrors not distant armies, but the molten iron veins beneath Gorgoroth itself. Drawn downward by an older resonance than gold, you descend past Sammath Naur's doors into the hidden foundation of Morgoth's Ring.",
                        "next": "page_secret_12",
                        "activate_spools": ["spool_19_secrets"],
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.40, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "The Ithil-stone cracks with a hairline flash of starlight, throwing back your Ring's resonance before the subterranean seam can open. Shaking black sparks from your gauntlet, you turn back to the northern war-maps as the horns of Dagorlad begin to sound.",
                        "next": "enc_271",
                        "des": ("Order_Chaos", 0.35, "Craft_Sorcery", 0.35, -0.18),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("Ring_Anchor", 0.06),
                            ("Morgoth_Echo", 0.06),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # LAYER 3: THREE BRAIDED LANES (enc_269, enc_270, enc_271) -> enc_272, enc_273
    # =========================================================================
    {
        "id": "enc_269",
        "title": "Osgiliath's Broken Bridge — Anárion Holds the River",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -1.0, "Domination_Mercy", "Greater Than or Equal To", -1.0),
        "prose": (
            "Where Osgiliath's great white bridge spans the broad Anduin beneath the Dome of Stars, "
            "Anárion proves himself the hardest anvil in Elendil's house. Three times your black-armored "
            "pikemen gain the eastern piers; three times Gondor's sea-steel shield-wall throws them "
            "back into the foaming current until Anárion breaks the central arches himself, turning "
            "the Great River into a burning moat. Behind the western bank his couriers buy the fatal "
            "years Gil-galad and Elendil need to march out of Eriador — and when the northern alliance "
            "finally breaks through Dagorlad and rolls up to Gorgoroth, the long siege closes around Barad-dûr."
        ),
        "options": [
            {
                "text": "Pull your bruised legions cleanly back behind the Morannon and prepare Barad-dûr for a multi-year war of iron attrition.",
                "reactions": [
                    {
                        "text": "Let the Elves and Men exhaust their youth against Ring-bound obsidian walls that no mortal battering-ram can crack. Stocking the deep cisterns and ash-granaries of Gorgoroth, you seal Barad-dûr's iron gates as the white-and-silver standards of the Last Alliance encircle the Dark Tower.",
                        "next": "enc_272",
                        "des": ("Order_Chaos", 0.45, "Ring_Anchor", 0.40, 0.09),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Your orderly withdrawal saves two full Easterling corps from drowning in the Anduin and denies Anárion any cheap triumph — yet you mark that stubborn prince's silver-winged helm carefully for the coming siege beneath your southern bastion.",
                        "next": "enc_273",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("pAmandil_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Even as the Alliance presses into Mordor behind your steady rearguard, your iron engineers calibrate every counterweight trebuchet and timber mantlet along Barad-dûr's upper curtain, turning the approaching seven-year siege into a slow, crushing mathematical vise.",
                        "next": "enc_272",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Mark Anárion personally through the Ithil-stone, instructing your stone-throwers and Nazgûl to break Gondor's stubborn prince.",
                "reactions": [
                    {
                        "text": "Elendil's elder son fled north for aid, but Anárion is the iron keystone holding Gondor's spirit unbroken. Through years of grinding retreat to Barad-dûr's base, your artillery captains track the tall prince's white plume until the fatal range closes beneath your southern wall.",
                        "next": "enc_273",
                        "des": ("Domination_Mercy", 0.50, "Morgoth_Echo", 0.40, 0.10),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.14),
                            ("Morgoth_Echo", 0.10),
                            ("pElendil_Terror", -0.12),
                            ("FairForm_Terror", -0.10),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Focusing your wraiths relentlessly upon Anárion bleeds his silver-armored household guard down to bitter remnants, yet the northern western host still pushes past the shattered Morannon to plant their deep siege-trenches around the smoking basalt plinth of Barad-dûr.",
                        "next": "enc_272",
                        "des": ("Craft_Sorcery", -0.40, "pKhamul_Anchor", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.10),
                            ("pKhamul_Anchor", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("p2Khamul_Elendil_Sauron", -0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Cold, patient cruelty governs your vengeance across the seasons: you refuse reckless river assaults against stone arches and instead lure Anárion's proud white-winged banner straight beneath the black shadow of your own high artillery ramparts.",
                        "next": "enc_273",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", -0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("pElendil_Terror", -0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send a terse parley-arrow across the broken bridge offering Anárion safe stewardship of Osgiliath if Gondor breaks with Lindon.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.50, "Domination_Mercy", "Less Than or Equal To", 0.65),
                "reactions": [
                    {
                        "text": "Anárion snaps your sealed parchment across his knee and hurls the pieces into the churning Anduin, yet his refusal leaves a bitter curiosity among his exhausted men as the war grinds eastward into seven long winters beneath Barad-dûr.",
                        "next": "enc_272",
                        "des": ("Guile_Candor", 0.45, "pAule_Mercy", -0.35, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pAule_Mercy", -0.10),
                            ("pElendil_Terror", 0.08),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Even rejecting your sealed treaty out of hand, Anárion fights henceforth with grim awareness that his ancient enemy can offer cool terms as easily as ash — until fate draws his silver-winged helm beneath Barad-dûr's falling stones.",
                        "next": "enc_273",
                        "des": ("Order_Chaos", 0.40, "pMelian_Fair", 0.35, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pMelian_Fair", 0.08),
                            ("pElendil_Terror", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Your silent scouts use the brief parley truce beneath Osgiliath's shattered white arches to copy every western river-fleet signal and beacon code before slipping east — buying valuable months of cold preparation for the great siege ahead.",
                        "next": "enc_272",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pAmandil_Guile", 0.08),
                            ("Craft_Sorcery", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_270",
        "title": "The Last Alliance Crosses the Misty Mountains",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -1.0, "Autonomy_Fealty", "Greater Than or Equal To", -1.0),
        "prose": (
            "Out of Imladris's hidden cleft pours the fairest and most terrible army Middle-earth has "
            "beheld since the Host of the Valar marched on Thangorodrim. Gil-galad rides beneath silver "
            "stars with his cold spear Aeglos; Elendil towers beside him in sea-blue mail bearing Narsil, "
            "forged by Telchar of Nogrod; Elrond and Círdan marshal the ancient Noldor; Oropher and "
            "Amdír lead the greenwood bows; and even Durin's Folk stride forth from Khazad-dûm's eastern "
            "gate in grim mail. To slow their descent down the Anduin vale, you lay waste the fertile "
            "gardens of the Entwives into a smoking desert — the Brown Lands — yet still the Last Alliance "
            "marches relentlessly toward your black gates."
        ),
        "options": [
            {
                "text": "Burn the Brown Lands to sterile cinder and fortify Barad-dûr's inner rings to bleed the Alliance dry over years of siege.",
                "reactions": [
                    {
                        "text": "Ash buries the ancient terraced orchards until not a single green blade remains to feed mortal horses or Elven scouts. Though the Alliance forces the Morannon at appalling cost, they arrive before Barad-dûr hungry, blackened, and trapped in a seven-year winter beneath your impenetrable foundations.",
                        "next": "enc_272",
                        "des": ("Order_Chaos", 0.45, "Morgoth_Echo", 0.40, 0.09),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Starving their long baggage trains across the blackened Brown Lands forces Elendil's sons to lead exposed foraging columns right beneath the southern ramparts of Gorgoroth — granting your high siege-engineers their deadly window against Anárion's banner.",
                        "next": "enc_273",
                        "des": ("Guile_Candor", 0.45, "Domination_Mercy", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.12),
                            ("pElendil_Terror", -0.10),
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Even as smoke rolls across the blasted plains, a chill stirs inside your old Aulëan memory at the sheer waste of living soil destroyed — yet you harden your will and close the adamant gates of the Dark Tower.",
                        "next": "enc_272",
                        "des": ("pAule_Mercy", -0.35, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.08),
                            ("pAule_Mercy", -0.08),
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Drive wedges of pride and shadow-craft between Silvan bows, Dwarven axes, and Dúnedain spears as they approach Mordor.",
                "reactions": [
                    {
                        "text": "Whispered rumors and false beacon-fires play mercilessly upon Oropher's distrust of Noldorin command, luring two-thirds of the woodland hosts into premature slaughter before the gates. Still Gil-galad and Elendil press onward into Gorgoroth to ring Barad-dûr in steel.",
                        "next": "enc_272",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.40, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.10),
                            ("pGaladriel_Guile", 0.10),
                            ("pAmandil_Guile", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "While Elves and Dwarves untangle your feigned eastern sorties along the smoking ash-plains, Gondor's weary shield-line stretches dangerously thin along Barad-dûr's steep southern scree — leaving Anárion's tall white banner exposed directly beneath your highest stone-casting bastion.",
                        "next": "enc_273",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Domination_Mercy", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Through the cold mist of the Unseen World, your Nine Nazgûl weave phantom war-horns and black despair into the Alliance's night watches, wearing down mortal nerves and sleepless eyes long before the first siege-winter closes in.",
                        "next": "enc_272",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("p2Khamul_Elendil_Sauron", -0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Spare the green gardens of the Entwives and meet the Alliance strictly as a sovereign defending surveyed borders.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.45, "Order_Chaos", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Refusing Morgoth's habit of poisoning what he cannot rule, you withdraw cleanly behind the Ephel Dúath without scorching the valley orchards. Your enemies march into Mordor faster and better fed, yet Elrond notes with uneasy awe that the Dark Lord still honors proportion.",
                        "next": "enc_272",
                        "des": ("pAule_Mercy", -0.45, "Order_Chaos", 0.45, 0.09, ("Domination_Mercy", -0.20, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("pMelian_Fair", 0.10),
                            ("Morgoth_Echo", -0.12),
                            ("pElendil_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "Because your supply-discipline remains unbroken and your forward garrisons stand unexhausted by pointless burning across the western valleys, Barad-dûr's high stone-throwers greet the arriving Gondorian cohorts with cold, devastating geometric accuracy along every exposed southern siege-trench.",
                        "next": "enc_273",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Unmarred by blind Melkorian fury, your swift eastern couriers ride smoothly along the unburned river roads behind the mountains, ensuring that even beneath seven years of siege your far realms in Rhûn and Harad remain orderly and loyal.",
                        "next": "enc_272",
                        "des": ("Autonomy_Fealty", 0.45, "pMelian_Order", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pMelian_Order", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_271",
        "title": "The Battle of Dagorlad — Months of Fire and the Drowning Dead",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -1.0, "FairForm_Terror", "Greater Than or Equal To", -1.0),
        "prose": (
            "Before the iron fangs of the Morannon, the stony waste of Dagorlad turns crimson for months "
            "without pause. Every living kind of Middle-earth clashes beneath a sky choked with volcanic "
            "smoke: Gil-galad's Noldorin lances shatter your vanguard, yet Oropher falls charging ahead "
            "of the signal, and Amdír's Sylvan host is driven into the sucking peat-fens where dead "
            "faces — Elf, Man, and Orc alike — sink forever beneath pale marsh-candles. Your Ring pulses "
            "hot against your iron gauntlet as the Morannon's outer teeth finally crack under Narsil's "
            "white fire, forcing you to decide how to spend your remaining armies as the Alliance pours into Gorgoroth."
        ),
        "options": [
            {
                "text": "Execute a disciplined fighting retreat into Barad-dûr, preserving your Ring-bound fortress for a relentless seven-year siege.",
                "reactions": [
                    {
                        "text": "Abandoning the broken gravel of Dagorlad before your elite guards are encircled, you draw fifty thousand survivors back behind Barad-dûr's obsidian curtains. Let Gil-galad pay for every yard of volcanic ash with seven winters of blood and cold starvation.",
                        "next": "enc_272",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.09),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("pElendil_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "During the bitter fighting withdrawal through Gorgoroth's choking volcanic ash-defiles, your rear-guard engineers carefully survey every blind stone hollow beneath Barad-dûr's southern wall — marking the exact ballistic arc and wind-drift that will later shatter Anárion's silver-winged helm.",
                        "next": "enc_273",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.35, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pElendil_Terror", -0.08),
                            ("pCelebrimbor_Craft", 0.06),
                        ],
                    },
                    {
                        "text": "Even the grim, blood-spattered survivors of Dagorlad marvel at the cold precision with which your black legions disengage across smoking slag — no panic, no broken rout, only disciplined iron geometry folding cleanly back around the Dark Tower.",
                        "next": "enc_272",
                        "des": ("Domination_Mercy", 0.40, "pKhamul_Autonomy", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pKhamul_Autonomy", 0.08),
                            ("Order_Chaos", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash the Nine Ringwraiths and volcanic ash-storms across the Dead Marshes to drown the Alliance's southern flank in terror.",
                "reactions": [
                    {
                        "text": "Black flame leaps from Orodruin while the Nazgûl scream low over the peat-pools, turning victory on Dagorlad into a nightmare that will haunt the drowned faces in the mire for three thousand years. Though Elendil's line holds to invest Barad-dûr, Anárion's battered vanguard bleeds terribly along the southern approach.",
                        "next": "enc_273",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("pElendil_Terror", -0.12),
                            ("Craft_Sorcery", -0.10),
                            ("pKhamul_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "The howling sorcerous tempest swallows whole companies of Gondorians and Silvan archers in suffocating sulfur dark, buying your battered servants precious days to seal Barad-dûr's adamant gates as the long seven-year siege settles across the plateau.",
                        "next": "enc_272",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("p2Khamul_Elendil_Sauron", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Through the blinding red soot rolling over Dagorlad, your burning will reaches out through the One Ring to weigh Gil-galad and Elendil from afar — feeling their bright, stubborn defiance flame straight back across the slain field.",
                        "next": "enc_273",
                        "des": ("Ring_Anchor", 0.45, "pElendil_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Slip sealed dispatches and gold chests south toward Nurn and Rhûn during the chaos of the Morannon breach.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", -0.50, "Autonomy_Fealty", "Greater Than or Equal To", -0.50),
                "reactions": [
                    {
                        "text": "While Gil-galad's lances spend themselves breaking your front ranks at the Black Gate, seven hooded wagons rattle quietly down the unguarded ash-tracks toward Nurnen — securing your eastern realm before the siege-ring locks shut around Barad-dûr.",
                        "next": "enc_272",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.45, 0.09),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Autonomy", 0.10),
                            ("Domination_Mercy", -0.06),
                        ],
                    },
                    {
                        "text": "False iron standards planted along your smoked eastern flank deceive Anárion's eager outriders into over-committing deep beneath Barad-dûr's steep southern basalt cliffs, setting the deadly range-trap that will soon shatter Gondor's young prince beneath falling black stone.",
                        "next": "enc_273",
                        "des": ("Guile_Candor", 0.50, "Order_Chaos", 0.35, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pAmandil_Guile", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Even amid Dagorlad's roaring red carnage, your silent clerks keep clean wax tallies of fallen western banners and surviving maritime treaties with Umbar — preserving the dry, unshakable architecture of empire beneath the volcanic ash.",
                        "next": "enc_272",
                        "des": ("pPharazon_Dom", 0.40, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pPharazon_Dom", 0.10),
                            ("pPharazon_Guile", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # LAYER 4: TWO CONVERGING LANES (enc_272, enc_273) -> enc_274, enc_275
    # =========================================================================
    {
        "id": "enc_272",
        "title": "The Seven-Year Siege of Barad-dûr",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -1.0, "Ring_Anchor", "Greater Than or Equal To", -1.0),
        "prose": (
            "Seven bleak winters grind past beneath the smoking shadow of Barad-dûr. Because the Dark "
            "Tower's deepest plinths were laid with the power of the One Ring, neither Dwarven sappers "
            "nor Númenórean siege-rams can topple its black adamant core; yet Elendil and Gil-galad "
            "refuse to break. Their watch-fires ring Gorgoroth like cold stars through sulfur snow, "
            "answer every midnight sortie with silver spear and western steel, and slowly choke every "
            "cistern and tunnel feeding your garrison. Above the battlement, your Ring burns hotter with "
            "each passing year as both besieger and besieged are stripped down to bare bone and will."
        ),
        "options": [
            {
                "text": "Tighten iron rationing and launch disciplined night sorties to shatter the Alliance's siege-engines and break their morale.",
                "reactions": [
                    {
                        "text": "Month after month, your black-clad shock-companies strike at the turn of the moon, burning mantlets and dragging broken banners back through the postern. Yet by the seventh winter even iron discipline reaches its thin edge, and you gird yourself to stride forth onto Orodruin's slopes in person.",
                        "next": "enc_275",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.09),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pElendil_Terror", -0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Your relentless sorties keep the Alliance pinned behind soot-stained timber gabions, yet high inside the dark pinnacle your Nazgûl whisper that mortal iron will soon breach the outer hornwork — summoning you to weigh the Witch-king's shadow counsel.",
                        "next": "enc_274",
                        "des": ("Ring_Anchor", 0.45, "pKhamul_Anchor", 0.40, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("p2Khamul_Elendil_Sauron", -0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "In the quiet pauses between sorties, you study the unwavering courage of Elrond's banner and Gil-galad's guard with cold professional respect — knowing that only your own Ring-lit presence on the field can settle this war.",
                        "next": "enc_275",
                        "des": ("Craft_Sorcery", 0.40, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pElendil_Terror", 0.06),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Withdraw into the highest black pinnacle with the Nine, letting sorcerous famine and shadow-craft gnaw at the siege-lines.",
                "reactions": [
                    {
                        "text": "Ash-fever and whispering nightmares creep outward from your throne-room until mortal sentries weep over their own spear-shafts. At the peak of the seventh winter, the Witch-king and Khamûl kneel beneath the violet dome to unveil their final veil into the Unseen World.",
                        "next": "enc_274",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Through the dark winters your silent agents slip cipher-scrolls under the southern scree to keep Rhûn and Umbar poised on your word — yet when the Witch-king calls council at the spire, the siege has narrowed to one last decision.",
                        "next": "enc_274",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.45, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pKhamul_Autonomy", 0.10),
                            ("pPharazon_Dom", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                    {
                        "text": "Sorcery rots mortal bone, yet Gil-galad's Noldor endure the shadow with stubborn starlight in their eyes until their sappers reach your inner stair — forcing you out of the dark dome to meet them in fire and iron.",
                        "next": "enc_275",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pElendil_Terror", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Gaze out over seven winters of sterile ruin and ask yourself whether victory over ash still resembles Mairon's vision.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.55, "Morgoth_Echo", "Less Than or Equal To", 0.60),
                "reactions": [
                    {
                        "text": "Bones of Men, Elves, and Orcs pave the cinder-plain below like broken mosaic tiles — Melkor's mockery of order rather than Aulë's clean craft. Quiet and terribly lucid, you descend from the casement to face Gil-galad and Elendil with eyes wide open.",
                        "next": "enc_275",
                        "des": ("pAule_Mercy", -0.45, "Domination_Mercy", -0.40, 0.09, ("Order_Chaos", 0.25, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pMelian_Fair", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pEonwe_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Quiet memory of Ost-in-Edhil's silver peace and Melian's veiled boundary-song lingers briefly inside the soot-stained chamber before the Nine glide through the iron doors, forcing you to weigh their spectral bargain against what survives of your craft.",
                        "next": "enc_274",
                        "des": ("Craft_Sorcery", 0.45, "pMelian_Fair", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pMelian_Fair", 0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Yet even austere sorrow cannot unmake ancient pride: if the long Second Age must close upon Orodruin's blackened slope, you will stride forth and meet both High Kings personally rather than crouch behind crumbling basalt walls.",
                        "next": "enc_275",
                        "des": ("Autonomy_Fealty", 0.40, "pElendil_Terror", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pElendil_Terror", 0.08),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("p2Manwe_Eonwe_Sauron", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_273",
        "title": "The Stone From the Dark Tower — The Slaying of Anárion",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -1.0, "FairForm_Terror", "Greater Than or Equal To", -1.0),
        "prose": (
            "In the sixth winter of siege, a single heavy boulder loosed from Barad-dûr's high southern "
            "bastion whistles down through the red ash and shatters Anárion's silver-winged helm. "
            "Gondor's stubborn shield falls silent beside the trenches; a terrible horn-lament rises "
            "from the Dúnedain lines and echoes off the cliffs of Orodruin. Watching through the slit "
            "of your dark tower, you see Elendil stride bare-headed beside his slain son's bier while "
            "Isildur's hand locks white around his hilt. Yet grief does not scatter the Last Alliance — "
            "instead, white-hot fury drives their siege-towers right up against your inner barbican as "
            "the seventh and final year begins."
        ),
        "options": [
            {
                "text": "Press the shock of Anárion's death at once, preparing to burst out of Barad-dûr yourself and shatter the grieving High Kings.",
                "reactions": [
                    {
                        "text": "Elendil's heart is raw with a father's rage — and rage makes even a seven-foot sea-king lunge a hair too far forward. You call for your spiked iron mace and let the One Ring blaze white-gold, preparing your personal sally toward Orodruin's obsidian ridge.",
                        "next": "enc_275",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.45, 0.09),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pElendil_Terror", -0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "You refuse to hide behind stone while the western kings press within bowshot of Sammath Naur. Ordering every surviving iron banner arrayed behind your own cloak, you step down toward the shattered gate to break the siege by your own hand.",
                        "next": "enc_275",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("pElendil_Terror", -0.08),
                            ("Domination_Mercy", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Before descending into the drifting crimson smoke around the shattered barbican, you summon the Witch-king and Khamûl to the dark stair to confirm whether the Nine can pin Isildur and Elrond aside while you claim both High Kings.",
                        "next": "enc_274",
                        "des": ("Ring_Anchor", 0.45, "pKhamul_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.10),
                            ("p2Khamul_Elendil_Sauron", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Read the cold steel in Elendil's grief as a warning — convening the Nine in the black pinnacle to weigh unseen or eastern escapes.",
                "reactions": [
                    {
                        "text": "Men broken by terror flee; men hardened by grief fight past death itself. Rather than stake your eternity against Narsil and Aeglos at once, you ascend to the Nine's silent council chamber to test their shadow-veil and your hidden roads east.",
                        "next": "enc_274",
                        "des": ("Guile_Candor", 0.50, "Autonomy_Fealty", 0.45, 0.10),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("pKhamul_Autonomy", 0.10),
                            ("pElendil_Terror", 0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "The Witch-king's whisper curls like cold smoke around the obsidian rafters: why offer mortal blades a physical heart to pierce when the Unseen World already crowns you king? You step into the pinnacle to weigh the inversion.",
                        "next": "enc_274",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("FairForm_Terror", -0.08),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Yet even your shrewdest counsel sees that Elendil's outer cordons have sealed the lower passes too tightly for easy flight; if a road is to open tonight, your own burning mace must carve it first.",
                        "next": "enc_275",
                        "des": ("Order_Chaos", 0.40, "p2Elendil_Sauron_Anchor", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Ring_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Grant the grieving Dúnedain an hour's silence to bear Anárion's body from the wall — a rare, chilling act of austere honor.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.50, "Order_Chaos", "Greater Than or Equal To", -0.40),
                "reactions": [
                    {
                        "text": "Your raised gauntlet silences every horn and catapult along the dark curtain while Elendil and Isildur carry their dead beneath a rain of grey ash. Neither side forgets that hushed hour as you prepare to step down to Orodruin's final meeting.",
                        "next": "enc_275",
                        "des": ("pAule_Mercy", -0.45, "Domination_Mercy", -0.40, 0.09, ("pMelian_Fair", 0.25, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("pMelian_Fair", 0.12),
                            ("pElendil_Terror", 0.10),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "Your Nazgûl hiss in cold bewilderment at your forbearance, compelling you to ascend to the pinnacle and re-assert over the Nine that Mairon remains master of his own judgment, not a blind hound of Melkor.",
                        "next": "enc_274",
                        "des": ("Autonomy_Fealty", 0.45, "pAule_Mercy", -0.35, 0.06),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Across the hushed, ash-drifting battlefield, Elrond's clear, far-seeing eyes lift slowly toward your towering dark silhouette atop the basalt wall — sensing an ancient, fractured craft still breathing faintly inside the dreaded Lord of Mordor.",
                        "next": "enc_275",
                        "des": ("Craft_Sorcery", 0.45, "pMelian_Fair", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pMelian_Fair", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("pEonwe_Mercy", -0.08),
                            ("Domination_Mercy", -0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # LAYER 5: PRE-CLIMAX CONVERGENCE (enc_274, enc_275) -> enc_276
    # Note: page_secret_12 rejoins enc_274!
    # =========================================================================
    {
        "id": "enc_274",
        "title": "The Witch-King's Shadow-Veil — Council of the Nine",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -1.0, "Autonomy_Fealty", "Greater Than or Equal To", -1.0),
        "prose": (
            "High in the black pinnacle of Barad-dûr, where volcanic red light trembles through narrow "
            "iron slits, your Nine Ringwraiths form a silent semicircle around the throne. Their mortal "
            "faces faded long ago into pale crowns burning beneath empty hoods; yet tonight the "
            "Witch-king and Khamûl test the very shape of your doom. Below, the outer walls of Barad-dûr "
            "groan under Elendil's rams while Orodruin's summit blazes two leagues away. The Witch-king "
            "offers to weave a shadow-veil drawing you cleanly into the Unseen World beyond mortal steel; "
            "Khamûl lays out the secret southern ash-tunnels toward Rhûn; and the One Ring burns against "
            "your palm, demanding to meet the High Kings upon the mountain where it was made."
        ),
        "options": [
            {
                "text": "Test the Witch-king's shadow-veil — tuning your Ring-craft toward the Unseen World while keeping the Nine tightly bound.",
                "reactions": [
                    {
                        "text": "Pale violet fire rims your black gauntlet as you step half-way across the threshold of the Unseen, feeling mortal walls grow translucent as mist. Neither Witch-king nor Khamûl dares raise a thought against your grip; carrying that spectral edge in reserve, you descend toward Orodruin's smoking ridge.",
                        "next": "enc_276",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.10),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Ring_Anchor", 0.12),
                            ("pKhamul_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("p2Khamul_Elendil_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "As the Nine intone their cold chorus, the subterranean hum of Orodruin answers straight through the basalt floor — reminding you that deeper forces than mere wraith-craft sleep beneath the mountain as you stride out to the final reckoning.",
                        "next": "enc_276",
                        "des": ("Morgoth_Echo", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pKhamul_Anchor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "The shadow-veil sharpens your dread to an unbearable edge, yet you refuse to vanish like a thief before Gil-galad's face — sweeping downward with the Nine at your heels toward the glowing slopes of Mount Doom.",
                        "next": "enc_276",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pElendil_Terror", -0.10),
                            ("Ring_Anchor", 0.08),
                            ("Craft_Sorcery", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Inspect Khamûl's eastern escape maps and Umbar maritime seals, preparing a quiet strategic pivot beyond the West's reach.",
                "reactions": [
                    {
                        "text": "You memorize every ventilation-shaft running from Sammath Naur's underside out to Nurn's dry riverbeds and seal the final orders for your eastern marshals. Whether you break the Alliance or outwait its exhaustion from Rhûn and Harad, your sovereignty arrives at Orodruin uncornered.",
                        "next": "enc_276",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.45, 0.10),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pKhamul_Autonomy", 0.10),
                            ("pPharazon_Guile", 0.08),
                        ],
                    },
                    {
                        "text": "Khamûl lays beside the eastern charts the gilded maritime treaties still honored by Umbar's Black Númenórean captains — proof that Zîgur's autocracy never fully sank with Armenelos as you advance toward the mountain's fiery rim.",
                        "next": "enc_276",
                        "des": ("Guile_Candor", 0.45, "pPharazon_Dom", 0.40, 0.06),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Dom", 0.12),
                            ("pPharazon_Guile", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Commanding the Nine to hold the lower bridge while your treasury slips clear, you march out upon Orodruin's blackened scree with cool detachment — ready to choose battle, flight, or grand bargain on your own terms.",
                        "next": "enc_276",
                        "des": ("Order_Chaos", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pElendil_Anchor", -0.06),
                            ("pAmandil_Guile", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Dismiss the Nine from your side and descend alone toward Orodruin, refusing to let wraiths dictate Mairon's final hour.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.50, "Craft_Sorcery", "Greater Than or Equal To", -0.50),
                "reactions": [
                    {
                        "text": "At a single quiet word, the Nine Ringwraiths recoil into the wall-shadows like blown smoke. Stripped of spectral flatterers, you walk alone down the obsidian stair toward Sammath Naur — remembering at last the clean anvil of Aulë and the silver forges of Ost-in-Edhil.",
                        "next": "enc_276",
                        "des": ("Craft_Sorcery", 0.50, "pAule_Mercy", -0.40, 0.09, ("Domination_Mercy", -0.20, -0.30)),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pMelian_Fair", 0.10),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "Alone upon the dark causeway, every layer of false guile falls away. You meet the rising glare of Mount Doom neither as Melkor's slave nor a spectral coward, but as an architect answering for three Ages of design.",
                        "next": "enc_276",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.06),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", -0.08),
                            ("pMelian_Order", 0.10),
                            ("pEonwe_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Even without the Nine silent shapes trailing behind your cloak, the One Ring burns steady as a captured star upon your bare finger, pulling the whole volcanic ridge into tight equilibrium as Gil-galad and Elendil ascend to meet you.",
                        "next": "enc_276",
                        "des": ("Ring_Anchor", 0.40, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pElendil_Terror", 0.06),
                            ("pCelebrimbor_Fair", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_275",
        "title": "Breaking the Siege — The March to Orodruin's Slopes",
        "acceptability": make_gate_and("FairForm_Terror", "Greater Than or Equal To", -1.0, "Order_Chaos", "Greater Than or Equal To", -1.0),
        "prose": (
            "In the seventh year of the siege, the outer barbicans of Barad-dûr finally splinter beneath "
            "the relentless hammers of the Last Alliance, and the iron ring closes to the very plinth "
            "of the Dark Tower. You wait no longer. Buckling on your fluted black plate, lifting the "
            "great iron mace, and letting the One Ring blaze bare upon your scorching hand, you stride "
            "personally through the shattered main gate. Banners whip sideways in the hot ash-wind; "
            "lesser ranks scatter like dry leaves before your terrible stature as you carve a burning "
            "road across Gorgoroth and draw Gil-galad, Elendil, Elrond, Círdan, and Isildur up the "
            "obsidian scree of Orodruin itself — straight to the fiery threshold where the Ring was forged."
        ),
        "options": [
            {
                "text": "Stride up Orodruin's volcanic shoulder in cold geometric mastery, choosing the exact high ground where the Ring's power peaks.",
                "reactions": [
                    {
                        "text": "You measure slope, footing, and wind-blown ash like a master draftsman, drawing both High Kings onto narrow glassy basalt where numbers cannot aid them. Behind you the mouth of Sammath Naur breathes amber fire as the Second Age narrows to a single ridge.",
                        "next": "enc_276",
                        "des": ("Order_Chaos", 0.50, "Domination_Mercy", 0.40, 0.10),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Each heavy iron tread sends ripples down the obsidian scree, waking the volcanic heat beneath your soles until every nerve sings with Aulëan precision. Ahead through the drifting sparks rise the silver spear Aeglos and the white star-light of Narsil.",
                        "next": "enc_276",
                        "des": ("Craft_Sorcery", 0.45, "Order_Chaos", 0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pCelebrimbor_Craft", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("pElendil_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you claim the lethal vantage, you keep one cool eye on the volcanic flank descending toward Nurn and the Unseen Veil shimmering around the lava vents — leaving every grand path open on the crest.",
                        "next": "enc_276",
                        "des": ("Autonomy_Fealty", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unchain the full furnace of Angband and Orodruin as you ascend, turning the mountain itself into a roaring wall of dread.",
                "reactions": [
                    {
                        "text": "Lightning forks down through the ash-plume to crown your iron helm in crimson flame, and the scree splits with sulfurous thunder beneath your boots. Even veteran Noldor flinch back a pace as the true Heir of Angband turns at Sammath Naur's rim to face the kings.",
                        "next": "enc_276",
                        "des": ("Morgoth_Echo", 0.50, "FairForm_Terror", -0.45, 0.10),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.12),
                            ("pElendil_Terror", -0.12),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "The terrible heat radiating off your blackened hand turns drifting soot into bright sparks and sets the One Ring humming in deep mineral unison with the primordial Morgoth-vein buried far inside the molten volcano's heart.",
                        "next": "enc_276",
                        "des": ("Ring_Anchor", 0.45, "Morgoth_Echo", 0.45, 0.06),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pElendil_Anchor", 0.10),
                            ("p2Elendil_Sauron_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Yet Elendil and Gil-galad refuse to yield a single pace before your roaring hurricane of volcanic fire, marching shoulder to shoulder up through the glowing ash with Elrond, Círdan, and grim-faced Isildur close behind their raised shields.",
                        "next": "enc_276",
                        "des": ("pElendil_Terror", 0.40, "Ring_Anchor", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pElendil_Terror", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("pAmandil_Guile", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Pause halfway up the smoking ash-road to listen past the clamor of spears for the quiet harmonic of three Ages.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.55, "Order_Chaos", "Greater Than or Equal To", -0.50),
                "reactions": [
                    {
                        "text": "Above the roar of magma and steel, an older cadence trembles inside your spirit — Aulë's gentle anvil, Melian's silver border, and Eönwë's unforgotten call to Valinor. Steadier than hatred has ever made you, you climb the final yards onto the obsidian crest.",
                        "next": "enc_276",
                        "des": ("pAule_Mercy", -0.45, "pMelian_Fair", 0.40, 0.09, ("Domination_Mercy", -0.20, -0.30)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("pMelian_Fair", 0.12),
                            ("Morgoth_Echo", -0.12),
                            ("Order_Chaos", 0.08),
                            ("pEonwe_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "You grip the hilt of your mace without striking the trailing Dúnedain stragglers, letting only the five great captains follow you to the lip of Sammath Naur — where craft, remorse, or dominion may be spoken face to face.",
                        "next": "enc_276",
                        "des": ("Craft_Sorcery", 0.45, "Domination_Mercy", -0.40, 0.06),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pCelebrimbor_Craft", 0.10),
                            ("pElendil_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "That brief suspended stillness strips away every hurried strategic blunder of the long war, leaving your mind crystal-sharp as the crimson glow pouring from the Cracks of Doom illuminates the five champions climbing up to confront you.",
                        "next": "enc_276",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Manwe_Eonwe_Sauron", -0.08),
                            ("pAule_Mercy", -0.08),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # LAYER 6: GRAND CONVERGENCE GATE (enc_276) -> ALL 12 ENDINGS (spool_20_endings)
    # =========================================================================
    {
        "id": "enc_276",
        "title": "The Grand Crucible of Orodruin — The Reckoning of Three Ages",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -1.0, "Autonomy_Fealty", "Greater Than or Equal To", -1.0),
        "prose": (
            "Upon the blistering obsidian scree beside the glowing throat of Sammath Naur, three Ages "
            "of the world narrow to a single smoking ledge. Before you stands Gil-galad, High King of "
            "the Noldor, lifting silver-flaming Aeglos; beside him towers Elendil the Tall with Narsil "
            "blazing white like starlight upon the sea; and close at their backs press Elrond, Círdan "
            "of the Havens, and grim-eyed Isildur. Behind your shoulder the Cracks of Doom roar with "
            "the primordial fire in which you bound the One Ring — while every chord since the Timeless "
            "Halls, from Aulë's clean anvil and Melkor's unison to Melian's Girdle, Celebrimbor's forge, "
            "and drowned Westernesse, trembles in balance upon your scorching hand. Strike, vanish, "
            "yield, or sound the deep counter-harmony: the Second Age ends here."
        ),
        "options": [
            # Option 0 (unconditional): Iron mace & Ring-blazing hand on Orodruin's scree
            {
                "text": "Step forth with iron mace and Ring-blazing hand upon Orodruin's scree to decide the Second Age against Gil-galad and Elendil.",
                "reactions": [
                    {
                        "text": "Cold Aulëan geometry governs every step across the lava scree: you slip cleanly inside Aeglos's silver arc, shatter Narsil against your fluted mithril-iron plate, and break both High Kings before Isildur can strike. Across Gorgoroth the Alliance recoils as Middle-earth bends at last beneath Tar-Mairon's iron harmony.",
                        "next": "page_end_lord_of_the_earth",
                        "des": _conj_des("Order_Chaos", 1.0, 0.00, "Domination_Mercy", 1.0, 0.00, bias=0.05),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("pElendil_Terror", -0.10),
                            ("pKhamul_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "You cast away every lingering measure of Valinor and loose the roaring furnace of Angband straight through your blackened mail. Volcanic hurricane and blinding terror engulf Orodruin's ridge, breaking spear and king alike as Gorthaur ascends unchained over an empire of sterile ash.",
                        "next": "page_end_heir_of_angband",
                        "des": _conj_des("Morgoth_Echo", 1.0, 0.00, "FairForm_Terror", -1.0, -0.25, bias=-0.08),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "Your burning hand seizes Gil-galad to silver ash and your iron mace breaks Elendil beside shattered Narsil — yet their final blades bleed your Ring-bound shell onto the cinders. Isildur strikes with the broken hilt-shard and cuts the One Ring free, scattering your screaming spirit eastward even as his heart yields to gold.",
                        "next": "page_end_canon_shattered_ring",
                        "des": _conj_des("Ring_Anchor", 1.0, -0.18, "pElendil_Terror", -1.0, -0.28, bias=-0.16),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pElendil_Anchor", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Though Gil-galad falls and Narsil breaks beneath Elendil, your shadow fails to cow the quiet clarity standing beside Isildur at Sammath Naur's lip. Heeding Elrond and Círdan's stern plea, the prince hurls the severed Ring straight into the chasm — unmaking Barad-dûr and scattering your spirit on a clean western wind.",
                        "next": "page_end_unmaking_in_fire",
                        "des": _conj_des("pElendil_Terror", 1.0, -0.38, "Domination_Mercy", -1.0, -0.38, bias=-0.20),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("pElendil_Terror", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("Ring_Anchor", -0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Iron mace clashes against silver spear and star-forged sword until Orodruin's sudden tremor splits the ridge in blinding smoke. Both High Kings and Dark Lord recoil down opposite flanks of the smoking mountain, locking Middle-earth into an exhausted copper twilight.",
                        "next": "page_end_fallback",
                        "des": ("Order_Chaos", 0.015, "Autonomy_Fealty", -0.015, -0.015),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Order_Chaos", 0.04),
                            ("Autonomy_Fealty", 0.04),
                            ("Ring_Anchor", 0.04),
                            ("pElendil_Terror", -0.04),
                        ],
                    },
                ],
            },
            # Option 1 (unconditional): Unseen World / Rhûn & Harad / Arda's bedrock / Zîgur
            {
                "text": "Refuse mortal combat — dissolve into the Unseen World beside the Nine, withdraw east to Rhûn and Harad, or bend the Morgoth-element in Arda's bedrock.",
                "reactions": [
                    {
                        "text": "You refuse to stake eternity upon one fragile circle of gold or one duel on bare stone. Pressing your palm to the volcanic rock, you tune your Aulëan equations directly to the primordial Morgoth-element diffused through Middle-earth's crust — tilting the mountain itself beneath the High Kings' boots.",
                        "next": "page_secret_end_ring_of_arda",
                        "des": _metric_des("Morgoth_Echo", 0.20, "Ring_Anchor", 0.20, 1.05, "Autonomy_Fealty", 1.0, -0.08, bias=0.01),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Inverting the Ring's necromantic tether completely, you shed perishable flesh like charred ash and step wholly into the Unseen World beside the Witch-king and Khamûl. Aeglos and Narsil cleave empty smoke as an untouchable phantom sovereign glides out across the thrones of Men.",
                        "next": "page_end_wraith_of_the_nine",
                        "des": _conj_des("Craft_Sorcery", -1.0, -0.32, "Ring_Anchor", 1.0, -0.04, bias=0.02),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.08),
                            ("pKhamul_Anchor", 0.10),
                            ("p2Khamul_Elendil_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Raising a blinding wall of volcanic soot across Sammath Naur's path, you slip unseen down the hidden Nurnen vents with your seals and census-ledgers intact. Conceding smoking Gorgoroth to exhausted western kings, you ride eastward to reign for millennia over Rhûn and Harad.",
                        "next": "page_end_shadow_of_the_east",
                        "des": _conj_des("Autonomy_Fealty", 1.0, 0.00, "Guile_Candor", 1.0, 0.04, bias=0.05),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Autonomy", 0.08),
                            ("pElendil_Anchor", -0.06),
                        ],
                    },
                    {
                        "text": "Across the burning scree you unveil the deep maritime charters and gilded oaths still binding Umbar and the old lords of Westernesse — fracturing mortal resolve before steel can settle the hour and restoring the gilded autocracy of High Counsellor Zîgur.",
                        "next": "page_end_priest_king_numenor",
                        "des": _conj_des("Guile_Candor", 1.0, 0.08, "pPharazon_Dom", 1.0, 0.04, bias=0.04),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pPharazon_Dom", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pPharazon_Guile", 0.06),
                        ],
                    },
                    {
                        "text": "Choking ash-clouds and shifting volcanic rock frustrate every covert withdrawal alike: Elendil's watchful outriders seal the southern passes even as your Ring-anchored towers defy final assault, suspending West and East in an uneasy, smoldering copper stalemate.",
                        "next": "page_end_fallback",
                        "des": ("Guile_Candor", 0.015, "Ring_Anchor", -0.015, -0.015),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Guile_Candor", 0.04),
                            ("Ring_Anchor", 0.04),
                            ("Autonomy_Fealty", 0.04),
                            ("Order_Chaos", 0.04),
                        ],
                    },
                ],
            },
            # Option 2 (unconditional): Lower burning hand — Fourth Theme / Penitent / Architect / Unmaking
            {
                "text": "Lower your burning hand at the rim of Sammath Naur and weigh what remains of Mairon — repentance, unbroken craft, or the Fourth Theme.",
                "reactions": [
                    {
                        "text": "Setting down the iron mace upon bare basalt, you strike aloud the hushed Fourth Theme guarded across three Ages — Aulë's bright proportion wedded at last to uncoerced mercy. Even Orodruin's roar stills as Elrond, Círdan, and distant Taniquetil recognize the prodigal Maia healing Arda without chains.",
                        "next": "page_secret_end_fourth_theme",
                        "des": _metric_des("Order_Chaos", 0.25, "Domination_Mercy", -0.20, 1.05, "pMelian_Fair", 1.0, -0.08, bias=-0.16),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("pMelian_Fair", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("pEonwe_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Unclasping the iron helm and laying the burning band unforced upon the ash between you, you ask Círdan for passage aboard a white ship to the Máhanaxar. Pride breaks at last before the stillness of the West, and Mairon returns to Aulë's humblest bellows.",
                        "next": "page_end_penitent_of_valinor",
                        "des": _conj_des("Domination_Mercy", -1.0, -0.25, "pAule_Mercy", -1.0, -0.20, bias=-0.06),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Domination_Mercy", -0.12),
                            ("pAule_Mercy", -0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pEonwe_Mercy", -0.08),
                            ("p2Manwe_Eonwe_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Instead of raising iron, you lift the unmarred silver calibration-key wrought beside Celebrimbor in Ost-in-Edhil — offering to strip every coercive hook from the Great Rings and halt the Fading in open covenant. Stunned by the alloy's pure harmony, the Noldor lower their spears to parley with Lord Annatar.",
                        "next": "page_end_architect_of_eregion",
                        "des": _conj_des("Craft_Sorcery", 1.0, 0.08, "pCelebrimbor_Craft", 1.0, 0.08, bias=0.05),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pCelebrimbor_Craft", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.06),
                            ("pCelebrimbor_Fair", 0.08),
                        ],
                    },
                    {
                        "text": "Too much blood stains Dagorlad and Anárion's broken helm for late restraint to stay western steel. As you falter in rare remorse, Gil-galad and Elendil strike home, and Isildur — steadied by Elrond and Círdan at the chasm's rim — hurls the severed Ring into Sammath Naur's fire.",
                        "next": "page_end_unmaking_in_fire",
                        "des": _conj_des("pElendil_Terror", 1.0, -0.38, "Domination_Mercy", -1.0, -0.38, bias=-0.16),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("pElendil_Terror", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("Ring_Anchor", -0.10),
                            ("Morgoth_Echo", -0.08),
                            ("pElendil_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Your quiet gesture pauses the spears for one startled breath without melting seven winters of blood-grief. Both sides draw back across the glowing cinders into a bitter, watchful twilight where neither mercy nor iron claims the day.",
                        "next": "page_end_fallback",
                        "des": ("Craft_Sorcery", 0.015, "Domination_Mercy", -0.015, -0.015),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Craft_Sorcery", 0.04),
                            ("Domination_Mercy", -0.04),
                            ("Order_Chaos", 0.04),
                            ("pAule_Mercy", -0.04),
                        ],
                    },
                ],
            },
            # Option 3 (gated): Deep counter-harmony of the Ages — final wager
            {
                "text": "Invoke the deep counter-harmony of the Ages in one final wager — summoning either the unwritten Fourth Theme or the sleeping Ring of Arda.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.45, "Autonomy_Fealty", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "Striking the luminous interval born upon Almaren's drowned shore and tempered beside Melian and Eönwë, you unbind the iron knot inside your own heart without surrendering Aulë's genius. High above the clouds of Orodruin, the unwritten Fourth Theme opens a gentle, sovereign peace across Middle-earth.",
                        "next": "page_secret_end_fourth_theme",
                        "des": _metric_des("Order_Chaos", 0.25, "Domination_Mercy", -0.20, 1.05, "pMelian_Fair", 1.0, -0.08, bias=-0.12),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("pMelian_Fair", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("pAule_Mercy", -0.08),
                            ("pEonwe_Mercy", -0.08),
                        ],
                    },
                    {
                        "text": "Instead of fighting for a single ring of gold, your resonant command wakes the vast mineral vein Melkor poured into Arda's bones before the Sun rose. Beneath Elendil and Gil-galad's stunned boots, the continent itself bows to the sovereign equations of Sauron.",
                        "next": "page_secret_end_ring_of_arda",
                        "des": _metric_des("Morgoth_Echo", 0.20, "Ring_Anchor", 0.20, 1.05, "Autonomy_Fealty", 1.0, -0.08, bias=0.03),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.08),
                            ("pKhamul_Anchor", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.08),
                            ("pElendil_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "The grand counter-chord breaks half-sung as Aeglos and Narsil crash home together against your Ring-bound mail. You cast down both High Kings in fire and iron before falling across the obsidian scree — where Isildur's broken blade severs the One Ring and opens the long patience of the Third Age.",
                        "next": "page_end_canon_shattered_ring",
                        "des": _conj_des("Ring_Anchor", 1.0, -0.18, "pElendil_Terror", -1.0, -0.28, bias=-0.16),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pElendil_Terror", -0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pElendil_Anchor", 0.08),
                            ("p2Elendil_Sauron_Anchor", 0.06),
                        ],
                    },
                    {
                        "text": "Orodruin answers your invocation with a single blinding cataract of ash that drives both hosts choking down the mountain's flanks — leaving the Ring upon your hand, Elendil's realms scarred yet standing, and the reckoning deferred into a long copper twilight.",
                        "next": "page_end_fallback",
                        "des": ("Morgoth_Echo", 0.015, "Order_Chaos", -0.015, -0.01),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_20_endings"],
                        "deactivate_spools": ["spool_18_last_alliance"],
                        "effects": [
                            ("Morgoth_Echo", 0.04),
                            ("Order_Chaos", 0.04),
                            ("Autonomy_Fealty", 0.04),
                            ("Ring_Anchor", 0.04),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_spool_18_encounters(start_index: int = 261) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_18_last_alliance",
        specs=SPOOL_18_SPECS,
        start_creation_index=start_index,
        act_num=18,
    )
