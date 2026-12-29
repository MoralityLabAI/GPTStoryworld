#!/usr/bin/env python3
"""Act VIII · The Undying Shadow & The Last Alliance (enc_098 .. enc_112).
From the spirit's black-wind return out of drowned Númenor through the fall of
Minas Ithil, the Ithil-stone, Dagorlad, the Seven-Year Siege of Barad-dûr,
and the Grand Ending Convergence Gate upon the slopes of Orodruin."""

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
    bias: float = -0.08,
) -> Dict[str, Any]:
    """Soft-conjunction desirability aligned with make_gate_and(spec1, op1, t1, spec2, op2, t2).
    u = sign1*spec1 - thresh1 (>= 0 iff constraint 1 holds)
    v = sign2*spec2 - thresh2 (>= 0 iff constraint 2 holds)
    score = bias + 0.55*u + 0.55*v - 0.45*|u - v| = bias + 1.00*min(u, v) + 0.10*max(u, v)."""
    u = add(mul(resolve_ptr(spec1), num_const(sign1)), num_const(-thresh1))
    v = add(mul(resolve_ptr(spec2), num_const(sign2)), num_const(-thresh2))
    return add(
        num_const(bias),
        mul(u, num_const(0.55)),
        mul(v, num_const(0.55)),
        mul(abs_val(add(u, mul(v, num_const(-1.0)))), num_const(-0.45)),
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
    bias: float = -0.04,
) -> Dict[str, Any]:
    """Soft-conjunction metric resonance aligned with make_metric_gate(...).
    m_ball = max_dist - |spec1 - target1| - |spec2 - target2|
    m_extra = extra_sign*extra_spec - extra_thresh
    score = bias + 0.75*m_ball + 0.75*m_extra - 0.60*|m_ball - m_extra|."""
    m_ball = add(
        num_const(max_dist),
        mul(abs_val(add(resolve_ptr(spec1), num_const(-target1))), num_const(-1.0)),
        mul(abs_val(add(resolve_ptr(spec2), num_const(-target2))), num_const(-1.0)),
    )
    m_extra = add(mul(resolve_ptr(extra_spec), num_const(extra_sign)), num_const(-extra_thresh))
    return add(
        num_const(bias),
        mul(m_ball, num_const(0.75)),
        mul(m_extra, num_const(0.75)),
        mul(abs_val(add(m_ball, mul(m_extra, num_const(-1.0)))), num_const(-0.60)),
    )


ACT8_SPECS: List[Dict[str, Any]] = [
    {
        "id": "enc_098",
        "title": "Ash Over Gorgoroth — Forever Bereft of Fair Form",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -1.0, "Ring_Anchor", "Greater Than or Equal To", -1.0),
        "prose": (
            "Out of the abyssal wave that swallowed Armenelos, you return across the Bent Seas as a "
            "black wind of hatred, clutching the One Ring inside your bodiless will until the iron spires "
            "of Barad-dûr rise through Gorgoroth's red haze. In the highest dark chamber you gather flesh "
            "and shadow anew — yet when you reach for the luminous grace of Annatar or the golden poise "
            "of Zîgur, the mirror of polished basalt throws back only scorched ruin and burning eyes. "
            "Ilúvatar's doom on Westernesse has stripped you of fair guise forever. Never again will Elves "
            "welcome your counsel or mortal kings mistake your smile for mercy. Below your casement, "
            "Orodruin mutters with waking fire while your silent lieutenants wait to see what sovereign "
            "steps down from the wreckage of the sea."
        ),
        "options": [
            {
                "text": "Accept the stripped vessel without lament — commanding Barad-dûr's clerks and marshals to rebuild Mordor's order through terror alone.",
                "reactions": [
                    {
                        "text": "You shatter the basalt mirror with one gauntleted fist and step down into the war-gallery unveiled. Every captain falls face-down upon the obsidian tiles, trembling at the sudden clarity of a sovereign who no longer bargains with beauty. From this hour, law in Middle-earth will wear iron, not gold.",
                        "next": "enc_100",
                        "des": ("FairForm_Terror", -0.45, "Order_Chaos", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("Guile_Candor", -0.08),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "The loss of your bright face burns deeper than the salt sea ever did, yet you transmute the humiliation into cold architectural precision. Within a month the forges of Udûn roar on disciplined shifts, while silent messengers ride out toward the southern coasts to gauge who survived the drowning.",
                        "next": "enc_099",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pRead_Elendil", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "A wild gale of Morgothian fury howls down the stairways as you shed the last pretense of Mairon's gentleness. Even the Orc-captains shrink back from the charred heat radiating off your black mantle, sensing that the lieutenant of Angband has returned far more terrible than before.",
                        "next": "enc_100",
                        "des": ("Morgoth_Echo", 0.50, "Domination_Mercy", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.12),
                            ("pRemorse_Sauron", -0.12),
                            ("pDread_Sauron", 0.14),
                        ],
                    },
                ],
            },
            {
                "text": "Spend weeks testing Aulëan craft and Ring-potency to bind your wounded spirit cleanly before revealing yourself to any servant.",
                "reactions": [
                    {
                        "text": "Behind bolted doors of volcanic glass you pour patient arithmetic into your own reconstitution, anchoring every sinew to the golden band upon your hand. Though fairness never returns, the body you fashion moves with measured, tireless poise — a vessel built to endure siege and steel alike.",
                        "next": "enc_100",
                        "des": ("Craft_Sorcery", 0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Your seclusion buys stability, yet leaves the western passes unwatched during the first chaotic seasons after the Downfall. When your scouts finally climb Ephel Dúath, white sails have already made landfall along the mouth of the Great River.",
                        "next": "enc_099",
                        "des": ("Autonomy_Fealty", 0.40, "pRead_Elendil", 0.35, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Elendil", 0.08),
                            ("p2Elendil_Weakness_Sauron", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Binding yourself so tightly to the One Ring restores your stature swiftly, yet every pulse of the volcano reminds you how fragile an external anchor remains. You emerge from the foundry wary, calculating, and sharper than any blade.",
                        "next": "enc_100",
                        "des": ("Guile_Candor", 0.40, "Ring_Anchor", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRead_Elendil", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch the Nine and your swiftest spies west at once to learn what remnants of Númenor escaped the wave.",
                "reactions": [
                    {
                        "text": "Before your new hands have even cooled from the forge-smoke, winged shadows and hooded riders slip across the Anduin. They return with grim tidings: the Faithful did not drown with Ar-Pharazôn, and tall banners of star and white tree are already rising beside the Sea.",
                        "next": "enc_099",
                        "des": ("Guile_Candor", 0.45, "pRead_Elendil", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Elendil", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.08),
                            ("pDread_Sauron", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your swift reconnaissance catches the coastal garrisons of Umbar and Harad before panic can dissolve their loyalty. Black Númenórean captains swear fresh oaths to the Dark Tower, sealing your southern flank even as Elendil's exiles claim the northern havens.",
                        "next": "enc_099",
                        "des": ("pThrall_Zigur", 0.45, "Domination_Mercy", 0.35, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pThrall_Zigur", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Driving the Nazgûl afield while your own body is still half-knitted stretches your will thin across the leagues. Though you learn where Elendil landed, the Witch-king notes the faint tremor in your Ring-summons and grows bolder in his silent pride.",
                        "next": "enc_099",
                        "des": ("pRivalry_Sauron", 0.45, "Craft_Sorcery", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pRivalry_Sauron", 0.12),
                            ("Craft_Sorcery", -0.08),
                            ("pRead_Elendil", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Stand silent upon the high battlement facing the vanished West, mourning the bright Maia who once sang beside Aulë.",
                "vis": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", -0.25, "Order_Chaos", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.55, "FairForm_Terror", "Greater Than or Equal To", -0.45),
                "reactions": [
                    {
                        "text": "Across the bent curve of the sea, Valinor is gone from the circles of the world forever — and with it the fair face you wore since the dawn of Time. For one quiet breath you feel the terrible cost of pride, before turning back to face the mortal exiles at your gate.",
                        "next": "enc_099",
                        "des": ("pRemorse_Sauron", 0.50, "Domination_Mercy", -0.40, 0.08, ("Order_Chaos", 0.45, -0.25)),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("p2Aule_Hope_Mairon", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("FairForm_Terror", 0.06),
                        ],
                    },
                    {
                        "text": "Grief briefly softens the jagged edge of your spirit, awakening a faint resonance of Melian's old warning about crowns won through ruin. Yet the smoke of Orodruin curls around your shoulders, reminding you that no pardon waits across the sundered sea.",
                        "next": "enc_099",
                        "des": ("pResonance_Sauron", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pResonance_Sauron", 0.12),
                            ("pRemorse_Sauron", 0.08),
                            ("FairForm_Terror", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Even your brief sorrow turns cool and analytical: if Ilúvatar himself broke the world to thwart one island king, then Middle-earth's fate now rests wholly on disciplined endurance. You descend to the foundry resolved to never miscalculate again.",
                        "next": "enc_100",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.08),
                            ("Craft_Sorcery", 0.08),
                            ("pRemorse_Sauron", 0.04),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_099",
        "title": "The Nine Ships of Elendil — Arnor and Gondor Arise",
        "acceptability": make_gate_and("pRead_Elendil", "Greater Than or Equal To", -1.0, "Order_Chaos", "Greater Than or Equal To", -1.0),
        "prose": (
            "The sea did not keep all your enemies. Upon black parchment pinned to the obsidian war-table "
            "of Barad-dûr, your eastern and coastal spies trace the intolerable audacity of the Faithful: "
            "nine tall ships rode the storm-wall out of doomed Númenor, bearing Elendil son of Amandil "
            "and his sons Isildur and Anárion to the shores of Middle-earth. Worse still, they rescued "
            "seven Seeing-stones of Fëanor's making and a stolen seedling of the White Tree you burned "
            "in Armenelos. In the North, Elendil raises Annúminas beside Gil-galad's border; in the South, "
            "his sons crown the Anduin with Osgiliath, Minas Anor, and Minas Ithil — a white tower planted "
            "boldly against the very shoulder of your Mountains of Shadow."
        ),
        "options": [
            {
                "text": "Mobilize your eastern levies immediately to strike Minas Ithil before the Exile Kingdoms can complete their stone fortresses.",
                "reactions": [
                    {
                        "text": "You refuse to grant the grandsons of Amandil a single peaceful century to root their banner beside your border. Runners race toward Rhûn, Khand, and Gorgoroth's barracks with mobilization seals, fixing your burning gaze directly upon Isildur's newly mortared Moon-tower.",
                        "next": "enc_101",
                        "des": ("Domination_Mercy", 0.45, "pDread_Sauron", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("Order_Chaos", 0.08),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Your marshals warn in hushed tones that Mordor's legions have not yet recovered their pre-Númenor strength, yet your cold arithmetic insists that shattering a half-built fortress beats besieging a finished kingdom ten years later. Iron war-trumpets wake the smoky vale of Udûn at midnight.",
                        "next": "enc_101",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Your bitter hatred of Elendil's bloodline — the sole proud house in Armenelos that defied your blackened Temple and escaped the wave — overrides all sober timing. Crimson smoke pours upward from Mount Doom as you swear to tear Isildur's gleaming Moon-tower down stone by stone.",
                        "next": "enc_101",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Target the Palantíri first — sending Ring-bound infiltrators and shadow-scouts to trace the crystal network linking Gondor and Arnor.",
                "reactions": [
                    {
                        "text": "Stone walls crumble, yet an unbroken network of Seeing-stones lets Elendil coordinate Lindon and Osgiliath across four hundred leagues. Your spies map every guarded vault from the Tower Hills to Minas Ithil, confirming that seizing the nearest globe will blind the southern realm.",
                        "next": "enc_102",
                        "des": ("Guile_Candor", 0.45, "Ring_Anchor", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pRead_Elendil", 0.14),
                            ("Craft_Sorcery", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Remembering the crystalline harmonics you secretly studied in Armenelos's observatory, you tune a tall obsidian mirror inside Barad-dûr to catch stray reflections from the Ithil-stone. Every silent midnight, Isildur's nervous watchers feel an unseen burning weight pressing relentlessly against their cool Fëanorian glass.",
                        "next": "enc_102",
                        "des": ("Craft_Sorcery", 0.45, "pRead_Elendil", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                    {
                        "text": "Your covert focus allows Gondor's masons another year to raise the white ramparts of Osgiliath, yet buys you priceless intelligence: Elendil's sons have split their strength across two banks of the river, leaving Minas Ithil exposed on your doorstep.",
                        "next": "enc_102",
                        "des": ("Autonomy_Fealty", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Dispatch envoys under the black banners of Umbar to drive a wedge between the King's Men colonies and Elendil's Faithful.",
                "vis": make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "pThrall_Zigur", "Greater Than or Equal To", -0.10),
                "perf": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.00, "pRead_Pharazon", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Herumor and Fuinur, proud Númenórean lords who clung to the old worship of the Dark in Harad, answer your summons with cold ambition. While they tie down Gondor's southern coast with raiders and corsairs, your own path to Minas Ithil and its Seeing-stone opens clean.",
                        "next": "enc_102",
                        "des": ("pThrall_Zigur", 0.45, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pThrall_Zigur", 0.12),
                            ("Guile_Candor", 0.12),
                            ("pRead_Elendil", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "The proud southern lords gladly accept your dark iron and gold tribute, yet their haughty Númenórean captains remember Zîgur's drowning beneath the waves and drive harder bargains than before. You secure their black corsair fleets against Gondor while quietly marking their insolence for future correction.",
                        "next": "enc_101",
                        "des": ("pRivalry_Sauron", 0.40, "p2Pharazon_Fear_Valar", 0.35, 0.05),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRivalry_Sauron", 0.08),
                            ("pThrall_Zigur", 0.08),
                            ("p2Pharazon_Fear_Valar", 0.08),
                            ("Guile_Candor", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Through the Umbar captains you even send a stark warning to Osgiliath — offering peace if Gondor yields all lands east of the Great River. Anárion burns your scroll on the bridge, proving no diplomacy will hold this frontier.",
                        "next": "enc_101",
                        "des": ("Order_Chaos", 0.40, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.06),
                            ("Order_Chaos", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("pRead_Elendil", 0.10),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_100",
        "title": "The Iron Mail and the Scorching Hand",
        "acceptability": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -1.0, "FairForm_Terror", "Less Than or Equal To", 1.0),
        "prose": (
            "Deep inside the volcanic foundries beneath Barad-dûr, you forge the panoply of your final "
            "Second Age reckoning. No silk robes of Eregion, no golden diadem of Armenelos — only tall "
            "plates of blackened meteoric steel hammered on Aulëan principles and quenched in the mineral "
            "ash of Orodruin. Your rebuilt frame towers above mortal height, its very skin seared black "
            "by fire yet burning hotter than forge-coals wherever your bare hand closes. Upon your third "
            "finger glows the One Ring, singing in deep resonance with the rumbling crater five leagues "
            "west. Standing before the roaring furnace with your great iron mace cooling in the tongs, "
            "you decide what doctrine of power will temper this terrible armor."
        ),
        "options": [
            {
                "text": "Temper the black plates with exact Aulëan load-geometry so no Elven spear or Númenórean sword can find a seam.",
                "reactions": [
                    {
                        "text": "Even bereft of fair beauty, your craft remains peerless east of the Sea. Each articulated plate locks with mathematical grace, deflecting thrust and hammer-blow while keeping your stride swift and unburdened — the armor of an engineer who refuses to die through carelessness.",
                        "next": "enc_101",
                        "des": ("Craft_Sorcery", 0.48, "Order_Chaos", 0.42, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("pDread_Sauron", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "You etch microscopic stabilizing channels along the articulated steel gauntlet so the One Ring's golden resonance flows evenly across every joint of your rebuilt frame. The blackened metal hums like a drawn iron bowstring as you lift your mace and summon the vanguard captains.",
                        "next": "enc_102",
                        "des": ("Ring_Anchor", 0.45, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("FairForm_Terror", -0.06),
                        ],
                    },
                    {
                        "text": "Working once more beside the roaring forge steadies your bruised, furious spirit with the ancient measured rhythm of Aulë's distant halls — a stark, bittersweet echo that hones your tactical precision without softening the iron resolve driving your hosts toward Gondor's new frontier.",
                        "next": "enc_101",
                        "des": ("pRemorse_Sauron", 0.35, "Craft_Sorcery", 0.45, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pRemorse_Sauron", 0.06),
                            ("Order_Chaos", 0.10),
                            ("Morgoth_Echo", -0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Steep the iron mail in volcanic flame and necromantic dread until your mere shadow unstrings mortal hearts.",
                "reactions": [
                    {
                        "text": "Black smoke curls off the quenched steel like living shadow, and the fire beneath your skin flares white-hot along your knuckles. When you walk onto the parade-field, even veteran Easterling horsemen fall to their knees weeping in awe and terror.",
                        "next": "enc_101",
                        "des": ("FairForm_Terror", -0.48, "Morgoth_Echo", 0.42, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("FairForm_Terror", -0.14),
                            ("Morgoth_Echo", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("pDread_Sauron", 0.14),
                            ("Domination_Mercy", 0.12),
                        ],
                    },
                    {
                        "text": "You weave bitter wraith-incantations remembered from Tol-in-Gaurhoth into the spiked helm's narrow visor so your burning gaze pierces simultaneously into the Seen and Unseen worlds. Across Gorgoroth, the Nine Ringwraiths feel your renewed dominion tighten around their pale crowns like sudden winter frost.",
                        "next": "enc_102",
                        "des": ("Craft_Sorcery", -0.48, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pRivalry_Sauron", -0.08),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "The terrible volcanic heat scorches your own blackened palm raw beneath the golden Ring, warning you sharply that hatred spent too lavishly consumes its wielder as surely as its enemies — just as Melkor burned away his own majesty inside the iron vaults of Angband.",
                        "next": "enc_101",
                        "des": ("pRead_Melkor", 0.40, "Morgoth_Echo", 0.40, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pRead_Melkor", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Forge a twin set of command-standards and siege-engines first, preferring to direct the war from Barad-dûr rather than risk your body early.",
                "reactions": [
                    {
                        "text": "Why risk a Maia's reconstituted vessel against random arrows when nine immortal captains and ten thousand Orcs can break Minas Ithil first? You fit your armor for the high war-room and turn your mind to the strategic conquest of the Ithil-stone.",
                        "next": "enc_102",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your cool strategic detachment keeps Barad-dûr's granaries and iron supply-roads running with clockwork precision, yet bold captains mutter in the barracks that the Dark Lord fears Elendil's star-forged steel after the drowning of Westernesse. You let them whisper while silently tightening your grip on every pass.",
                        "next": "enc_101",
                        "des": ("pRivalry_Sauron", 0.40, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRivalry_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pDread_Sauron", -0.06),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Refusing the vanity of early personal combat lets you pour every ounce of your Ring-amplified will into synchronizing the vanguard's silent night march through Cirith Ungol and the high Ephel Dúath ridges, catching Isildur's unsuspecting Moon-tower sentries wholly off balance before dawn.",
                        "next": "enc_102",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("pDread_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Inlay the black crown with a hidden silver wire shaped in the old proportion of Eregion — keeping one private thread of your earlier craft.",
                "vis": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.10, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("pTrust_Annatar", "Greater Than or Equal To", 0.00, "pRemorse_Sauron", "Greater Than or Equal To", -0.25),
                "reactions": [
                    {
                        "text": "Hidden cleanly beneath the jagged iron crest runs a hair-thin filament of star-silver tuned precisely to Celebrimbor's purest Eregion alloy. No Orc-captain or Ringwraith will ever suspect its presence there, yet its quiet metallic coolness keeps your mind razor-lucid amid Orodruin's deafening volcanic roar.",
                        "next": "enc_102",
                        "des": ("Craft_Sorcery", 0.48, "pTrust_Annatar", 0.42, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pTrust_Annatar", 0.10),
                            ("Order_Chaos", 0.12),
                            ("Morgoth_Echo", -0.10),
                            ("pRemorse_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "The concealed silver thread tempers the scorching volcanic fever of your spirit just enough to let you study the captured Palantíri with cold, surgical calm — quietly marrying the refined craft of Ost-in-Edhil's master smith to the terrible iron sovereignty of Gorgoroth.",
                        "next": "enc_102",
                        "des": ("Order_Chaos", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Craft_Sorcery", 0.10),
                            ("pResonance_Sauron", 0.08),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Even as you fasten the dark helm over that secret silver thread, you smile grimly in the forge-glow at the bitter paradox: the Great Rings themselves were born of that same harmony, and now iron and silver alike march west to reclaim what the exiles stole.",
                        "next": "enc_101",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Ring_Anchor", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_101",
        "title": "The Premature Strike on Minas Ithil",
        "acceptability": make_gate_and("Domination_Mercy", "Greater Than or Equal To", -1.0, "pDread_Sauron", "Greater Than or Equal To", -1.0),
        "prose": (
            "In the dark autumn of the year 3429, Orodruin erupts in a towering crimson plume that paints "
            "the white walls of Minas Ithil the color of spilled wine. You have struck before your full "
            "strength returned from the sea, gambling that sudden fury will shatter Gondor before Gil-galad "
            "can march south from Lindon. Down the narrow gorge of the Morgulduin pour your iron-shod "
            "legions beneath the shriek of the Nazgûl. Inside the Moon-tower, Isildur fights with the "
            "desperate stubbornness of the Faithful, holding the eastern bridge while couriers race toward "
            "Osgiliath and the White Tree trembles in the burning courtyard. Every hour counts: press too "
            "blindly and Anárion will catch your flank; pause too long and Isildur escapes north to summon "
            "Elendil."
        ),
        "options": [
            {
                "text": "Throw the full shock of the Nazgûl and siege-rams against the inner citadel to take the city before dawn.",
                "reactions": [
                    {
                        "text": "The Moon-gate splinters beneath black iron rams as the Nine sweep the battlements with freezing terror. Minas Ithil falls before sunrise, yet through a hidden river-postern Isildur slips away down the Anduin carrying a white sapling in his cloak, swearing vengeance across the waters.",
                        "next": "enc_103",
                        "des": ("Domination_Mercy", 0.45, "pDread_Sauron", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "Your assault overwhelms the outer courts in ferocious close fighting, yet Anárion's disciplined counterattack from Osgiliath hammers your vanguard back from the river-crossing. You hold Minas Ithil and its dark courtyard, but the alarm-beacons are already blazing north toward Arnor.",
                        "next": "enc_104",
                        "des": ("Order_Chaos", 0.40, "pRead_Elendil", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                            ("pDread_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "The brutal haste costs three thousand Orcs in the narrow stone alleys, yet plants your black banner atop the Moon-tower within a single night. As smoke curls over the fallen citadel, you turn straight toward the courtyard where the White Tree stands.",
                        "next": "enc_103",
                        "des": ("Morgoth_Echo", 0.45, "Order_Chaos", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Order_Chaos", -0.06),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Ring the river-road first to trap Isildur and cut off Osgiliath's relief column before storming the keep.",
                "reactions": [
                    {
                        "text": "Your pincer-columns seize the western ford in disciplined silence, nearly trapping Isildur's barge beneath a storm of black arrows. Only Anárion's ferocious sortie out of Osgiliath pries open a narrow escape — confirming how dangerous Elendil's sons will be once united with the Elves.",
                        "next": "enc_104",
                        "des": ("Order_Chaos", 0.48, "pRead_Elendil", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRead_Elendil", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Severing the western river-road starves the proud Moon-tower into swift collapse while preserving your seasoned iron cohorts nearly intact. Entering the conquered citadel amid minimal smoke and ruin, you discover Gondor's young White Tree still standing unharmed inside its carved silver fountain-basin.",
                        "next": "enc_103",
                        "des": ("Craft_Sorcery", 0.40, "Order_Chaos", 0.45, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pDread_Sauron", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Your methodical, textbook encirclement crushes Minas Ithil's defenders with minimal loss, yet consumes the precious autumn weeks that allow Isildur's ship and Elendil's swift couriers to carry urgent warning across the Misty Mountains straight into Gil-galad's silver halls in Lindon.",
                        "next": "enc_104",
                        "des": ("Guile_Candor", 0.40, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pRead_Elendil", 0.10),
                            ("p2Elendil_Weakness_Sauron", -0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Offer the besieged garrison safe passage to Osgiliath if Isildur surrenders the Moon-tower and its relics intact.",
                "reactions": [
                    {
                        "text": "Isildur answers from the high parapet with cold scorn, refusing to barter with the burner of Nimloth. Yet your measured terms rattle half the lesser captains of Ithilien, who expected mindless savagery — and when the gate breaks, you claim the citadel almost whole.",
                        "next": "enc_103",
                        "des": ("Domination_Mercy", -0.40, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.08),
                            ("pRemorse_Sauron", 0.06),
                            ("pRead_Elendil", 0.10),
                        ],
                    },
                    {
                        "text": "While Isildur stalls to evacuate the women and heirloom scrolls across the river, your black standard rises uncontested over the lower terraces. Word of your uncanny composure reaches Gil-galad, who realizes he faces a calculating emperor rather than a berserker.",
                        "next": "enc_104",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("FairForm_Terror", 0.08),
                            ("Guile_Candor", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("pRead_Elendil", 0.12),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your impatient Orc-captains snarl bitterly at the brief delay, and the Witch-king watches from his black steed in frigid disapproval as Isildur slips down the dark river under cover of parley. You seize Minas Ithil cleanly, yet sense fresh restlessness simmering among your Ringwraiths.",
                        "next": "enc_103",
                        "des": ("pRivalry_Sauron", 0.45, "Domination_Mercy", -0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRivalry_Sauron", 0.12),
                            ("Domination_Mercy", -0.06),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                            ("p2Elendil_Weakness_Sauron", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Lead the midnight sally personally in black iron to shatter Isildur's resolve before the eastern bridge.",
                "vis": make_gate_and("pDread_Sauron", "Greater Than or Equal To", 0.10, "Ring_Anchor", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("FairForm_Terror", "Less Than or Equal To", 0.25, "Domination_Mercy", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Shield-walls part like dry reeds before your towering silhouette and scorching mace. Isildur barely escapes with his household across the river-mist, while the terror of your personal return flies westward ahead of every refugee, steeling Gil-galad and Elendil to forge their Last Alliance.",
                        "next": "enc_104",
                        "des": ("pDread_Sauron", 0.50, "FairForm_Terror", -0.40, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pDread_Sauron", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Your scorching black gauntlet leaves smoking palm-brands seared deep into the pale marble pillars of Minas Ithil as Gondor's exhausted defenders finally break. Standing alone in the ash-strewn inner plaza, you claim both the Moon-tower and the pale sapling trembling beside its shattered marble fountain.",
                        "next": "enc_103",
                        "des": ("Morgoth_Echo", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("pDread_Sauron", 0.12),
                            ("pRivalry_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "A heavy Númenórean steel arrow shrieks harmlessly off your Aulëan-tempered shoulder-plate, yet the sharp impact reminds you with sober clarity that ancient weapons wrought in drowned Westernesse can still wound your Ring-anchored body whenever pride tempts you to fight recklessly on the vanguard.",
                        "next": "enc_104",
                        "des": ("Craft_Sorcery", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_102",
        "title": "Claiming the Ithil-Stone — Seeing Across the Exile Realms",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -1.0, "pRead_Elendil", "Greater Than or Equal To", -1.0),
        "prose": (
            "Minas Ithil has yielded its deepest vault, and upon a black velvet tripod in Barad-dûr's "
            "highest chamber rests the prize more precious than ten legions: the Palantír of the Moon, "
            "smooth as dark glass, wrought by Fëanor in the vanished glory of Tirion. When you lay your "
            "scorched fingers over the sphere, the hidden crystal chords wake across Middle-earth. You "
            "pierce straight into the domed halls of Osgiliath where Anárion marshals his spearmen, "
            "glimpse the silver masts of Lindon swelling beneath Gil-galad's star-banner, and feel "
            "Elendil's own stern will contesting you from Annúminas. Yet far beneath your feet, deeper "
            "than the crystal's gaze, another older pulse thrums inside the basalt roots of Mount Doom."
        ),
        "options": [
            {
                "text": "Drive your Ring-amplified will down the Palantír line to break Anárion's nerve and feed false strength-counts to Gondor.",
                "reactions": [
                    {
                        "text": "You flood the Osgiliath-stone with carefully staged vistas of endless Easterling columns and black siege-towers. Though Anárion slams the shutters of his mind shut in sweating defiance, doubt ripples through Gondor's council — slowing their advance while your own armies finish massing.",
                        "next": "enc_104",
                        "des": ("Guile_Candor", 0.48, "Ring_Anchor", 0.42, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("Ring_Anchor", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("pRead_Elendil", 0.10),
                        ],
                    },
                    {
                        "text": "Elendil answers from the distant North with a clarity that briefly checks your probe — a mortal king bearing the unbent resolve of the Faithful. You withdraw with sharp respect, knowing he and Gil-galad will soon combine their hosts.",
                        "next": "enc_104",
                        "des": ("pRead_Elendil", 0.48, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Elendil", 0.14),
                            ("Order_Chaos", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Elendil_Weakness_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Forcing the proud Fëanorian crystal bends its clear light toward shadow, burning a permanent dark stain across the stone's bright heart. Satisfied that neither Anárion nor any Gondorian captain can look east again without meeting your Lidless Eye, you descend toward Minas Ithil's conquered terrace.",
                        "next": "enc_103",
                        "des": ("Domination_Mercy", 0.45, "FairForm_Terror", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Study the crystal optics silently without showing yourself, mapping every troop road from Lindon to the Anduin.",
                "reactions": [
                    {
                        "text": "Like an unseen astronomer reading the tilt of constellations, you watch Gil-galad's white ships unload at Tharbad and Elendil's banners cross the Bruinen into Imladris. Neither king suspects how completely you have counted their spears, granaries, and pride.",
                        "next": "enc_104",
                        "des": ("Order_Chaos", 0.48, "pRead_Elendil", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRead_Elendil", 0.14),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your quiet scrutiny lingers upon Fëanor's handiwork in the Palantír itself — admiring the clean, uncoercive symmetry of a jewel forged to share sight rather than bind wills. A sudden memory of Ost-in-Edhil flashes past before war reclaims your attention.",
                        "next": "enc_103",
                        "des": ("Craft_Sorcery", 0.48, "pTrust_Annatar", 0.38, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pTrust_Annatar", 0.08),
                            ("pRemorse_Sauron", 0.06),
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Watching the silver-helmed Elf-lords gather in solemn council around Gil-galad confirms beyond doubt that Galadriel and Elrond have read your grand design cleanly. No fair glamour or sweet promise can divide this alliance now; only harsh terrain, attrition, and iron discipline can break them.",
                        "next": "enc_104",
                        "des": ("pSuspicion_Annatar", 0.40, "Autonomy_Fealty", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Elendil", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.06),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Turn the Ithil-stone eastward toward Rhûn, Harad, and the old colonies of Númenor to summon every tributary army at once.",
                "reactions": [
                    {
                        "text": "Through beacons, couriers, and the terrifying immediacy of your far-seeing eye, distant warlords realize the Dark Lord sees their every hesitation. Great dust-clouds rise beyond the Sea of Rhûn as chariot-hosts and southern elephants turn west toward Mordor.",
                        "next": "enc_104",
                        "des": ("Autonomy_Fealty", 0.45, "pThrall_Zigur", 0.40, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("pThrall_Zigur", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "You allow the Western Alliance to finish marshaling across Eriador while fortifying your vital eastern supply-roads and stripping Minas Ithil's terraced orchards to feed your newly arrived levies. Whatever fortune breaks beside the Anduin, your deeper tributary realms in Rhûn and Harad will endure.",
                        "next": "enc_103",
                        "des": ("Guile_Candor", 0.45, "Autonomy_Fealty", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.08),
                            ("pThrall_Zigur", 0.08),
                        ],
                    },
                    {
                        "text": "Khamûl and the gilded eastern kings obey your summons swiftly, yet bitter tribal rivalries flare hot as twenty disparate tongues crowd the dusty war-camps around Lake Nurnen. You tighten the iron supply-ledgers and marshal patrols rigorously to keep your sprawling coalition from tearing itself apart.",
                        "next": "enc_104",
                        "des": ("pRivalry_Sauron", 0.40, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRivalry_Sauron", 0.08),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "[Secret Chord] Turn the Ithil-stone's crystal sight straight downward into the basalt roots of Orodruin, listening for the buried power Melkor poured into Arda itself.",
                "secret": True,
                "vis": make_metric_gate("Morgoth_Echo", 0.20, "Ring_Anchor", 0.15, 0.85, "Autonomy_Fealty", "Greater Than or Equal To", -0.05),
                "perf": make_gate_and("pRead_Melkor", "Greater Than or Equal To", 0.00, "Ring_Anchor", "Greater Than or Equal To", -0.05),
                "reactions": [
                    {
                        "text": "The Palantír blazes violet-black as Fëanor's glass pierces ten leagues of granite beneath Sammath Naur. There, humming in exact harmonic lock with the One Ring on your finger, sleeps the primordial marrow of Arda Marred — Morgoth's Ring awaiting a sovereign engineer bold enough to descend.",
                        "next": "page_secret_05",
                        "des": ("Morgoth_Echo", 0.48, "Ring_Anchor", 0.48, 0.12, ("Autonomy_Fealty", 0.45, -0.30)),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.12),
                            ("pRead_Melkor", 0.12),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "A vast subterranean chord shakes Barad-dûr's black spire from root to crown until fine basalt dust rains across your painted war-table. Leaving the western visions spinning inside the crystal, you descend the secret lava-stair beneath Sammath Naur to confront the immense orphaned power sleeping in Arda's bones.",
                        "next": "page_secret_05",
                        "des": ("Ring_Anchor", 0.45, "Autonomy_Fealty", 0.45, 0.06),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "The dark vein answers with a roar so vast it nearly cracks Fëanor's crystal between your palms. Pulling back just in time, you veil the Ithil-stone and return to the war-map as Gil-galad and Elendil unfurl their united banners in the West.",
                        "next": "enc_104",
                        "des": ("Order_Chaos", 0.45, "pRead_Elendil", 0.40, 0.02),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", 0.06),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_103",
        "title": "The Burning of the White Tree Again",
        "acceptability": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -1.0, "FairForm_Terror", "Less Than or Equal To", 1.0),
        "prose": (
            "In the quiet moon-washed courtyard of captured Minas Ithil stands an ancient insult that refuses to "
            "die: the young White Tree, sprouted from the single shining fruit Isildur stole out of Armenelos "
            "moments before your axe felled Nimloth for the black Temple fire. Its silver-lined leaves shiver "
            "in the hot ash-wind drifting down off Ephel Dúath, luminous even beneath Mordor's crimson cloud — "
            "a defiant living lineage stretching back across drowned Westernesse and Tol Eressëa to Telperion "
            "of Valinor itself. Your Orc-captains press forward through the shattered cloister with dripping "
            "pitch-torches, howling for a second ritual blaze, while your hooded spies whisper that Isildur has "
            "already borne yet another fresh sapling down the Great River. Standing before the pale marble "
            "basin, you weigh symbol against strategy."
        ),
        "options": [
            {
                "text": "Set your own scorching hand against the white bark and burn the Tree to ash in sight of Osgiliath's watchtowers.",
                "reactions": [
                    {
                        "text": "Pale flame leaps where your black fingers close around the trunk, filling the vale with sharp, bitter fragrance as silver petals blacken and curl into the wind. Across the Anduin, Anárion's sentries watch the red pillar rise and feel cold dread settle into their bones.",
                        "next": "enc_105",
                        "des": ("Morgoth_Echo", 0.48, "FairForm_Terror", -0.42, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.12),
                        ],
                    },
                    {
                        "text": "The Tree dies swiftly without a sound, yet the sight of its burning kindles fierce white wrath across Gondor and Lindon alike. Every waverer among the Dúnedain swears upon the ash that no peace can exist while Sauron holds the eastern bank.",
                        "next": "enc_106",
                        "des": ("pDread_Sauron", 0.42, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("p2Elendil_Weakness_Sauron", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                    {
                        "text": "As the last pale silver ember sinks quietly into the cracked marble fountain-basin, you feel neither joy nor wild malice — only the cold architectural symmetry of finishing what began upon Armenelos's altar, before turning your fast fire-columns north to ravage the Alliance's river approaches.",
                        "next": "enc_105",
                        "des": ("Order_Chaos", 0.42, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("Morgoth_Echo", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("p2Pharazon_Fear_Valar", 0.08),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Uproot the courtyard without ceremony and convert Minas Ithil at once into an iron supply-bastion overlooking the Anduin.",
                "reactions": [
                    {
                        "text": "You wave the torch-bearers aside with icy contempt for theatre. Timber is timber; masonry is war. Within three days the white fountain is paved over with siege-stone, granaries fill the vaulted halls, and your engineers prepare the scorched-earth campaign across the northern plains.",
                        "next": "enc_105",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.38, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Morgoth_Echo", -0.06),
                        ],
                    },
                    {
                        "text": "Your brisk, wholly unsentimental efficiency unnerves the captured Gondorian scouts you release across the Anduin far more deeply than howling cruelty ever could — proving to Anárion and Elendil that Mordor wages war with cold imperial calculation as both great armies converge toward Dagorlad.",
                        "next": "enc_106",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Several of the Nine Ringwraiths find your chilly indifference to ancient Valarin sacrilege strangely austere and unsettling, yet not one among them dares question the iron engineering and tight supply-ledgers that double your garrison's striking reach along the shadowed western slopes of Ephel Dúath.",
                        "next": "enc_106",
                        "des": ("Autonomy_Fealty", 0.42, "pRivalry_Sauron", -0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pRivalry_Sauron", -0.06),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Spare the White Tree behind a warded obsidian lattice — preserving a living trophy of Valinor's beauty under your sole stewardship.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.45, "Order_Chaos", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", -0.30, "Craft_Sorcery", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "You forbid any axe to touch the pale bark, setting clean basalt wind-screens around the courtyard to shield the leaves from Orodruin's soot. Even across the trenches of war, Yavanna's craft stirs a quiet ache in Mairon's memory — a strange mercy that puzzles friend and foe alike.",
                        "next": "enc_106",
                        "des": ("pRemorse_Sauron", 0.48, "Domination_Mercy", -0.40, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("pResonance_Sauron", 0.10),
                            ("FairForm_Terror", 0.08),
                        ],
                    },
                    {
                        "text": "You permit the trembling silver leaves to endure behind a locked iron-geometric cloister of your own design — proving to yourself that unlike Melkor's blind spite, you never shatter living beauty merely because foes prize it; you enclose and incorporate it into your ordered dominion.",
                        "next": "enc_105",
                        "des": ("Order_Chaos", 0.48, "Craft_Sorcery", 0.42, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("p2Aule_Hope_Mairon", 0.08),
                        ],
                    },
                    {
                        "text": "Startled rumors that the Dark Lord of Mordor left Gondor's White Tree standing untouched inside Minas Ithil travel swiftly across the river to Anárion's war-camp, sowing bewildered debate among the stern Faithful even as your fast eastern fire-riders set the northern plains ablaze.",
                        "next": "enc_105",
                        "des": ("Guile_Candor", 0.42, "pRead_Elendil", 0.38, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("pRivalry_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_104",
        "title": "The Banners of Gil-galad and Elendil Unite",
        "acceptability": make_gate_and("pRead_Elendil", "Greater Than or Equal To", -1.0, "Autonomy_Fealty", "Greater Than or Equal To", -1.0),
        "prose": (
            "From the watchtowers of Amon Sûl to the hidden vale of Imladris, the last great host of the "
            "Elder World takes the field against you. Gil-galad, High King of the Noldor, marches under "
            "silver stars bearing the dreaded spear Aeglos; beside him towers Elendil the Tall with Narsil "
            "bright at his hip, flanked by Círdan of the Havens and Elrond Half-elven. Out of Greenwood "
            "and Lórien come Oropher and Amdír with proud Silvan archers, while Durin's folk issue from "
            "Khazad-dûm in mail of mithril and tempered steel. Not since Eönwë's trumpets shook Thangorodrim "
            "have such banners moved together in Middle-earth. As their glittering column crosses the Misty "
            "Mountains and turns down the Great River, you choose how to meet the tide."
        ),
        "options": [
            {
                "text": "Send fire-columns north to lay waste the fertile eastern vales along the Anduin, starving their march before they reach the Morannon.",
                "reactions": [
                    {
                        "text": "Great banners of black smoke soon blot out the sun east of the Great River as your outriders burn orchards, granaries, and bridges across the gardens of the Entwives. The Last Alliance will reach Dagorlad hungry, parched, and forced to drag every wain through lifeless ash.",
                        "next": "enc_105",
                        "des": ("Order_Chaos", 0.45, "Domination_Mercy", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                    {
                        "text": "Your ruthless scorched-earth decree strips away every living blade of green between the stone cliffs of Emyn Muil and the northern fens. Even Gil-galad's veteran Eldar falter in silent grief when they behold thirty verdant leagues reduced to drifting grey powder under a dead sky.",
                        "next": "enc_105",
                        "des": ("Morgoth_Echo", 0.48, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pDread_Sauron", 0.12),
                            ("pRemorse_Sauron", -0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Stripping the eastern river approaches bare buys your dark engineers three vital weeks to finish the deep fire-ditches, spiked ramparts, and iron caltrop fields before the Black Gate, ensuring the coming pitched trial of arms unfolds upon hard ground of your exact choosing.",
                        "next": "enc_105",
                        "des": ("Craft_Sorcery", 0.42, "Autonomy_Fealty", 0.38, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.08),
                            ("pRead_Elendil", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Mass your entire iron host upon the open plain of Dagorlad to break the Alliance in one decisive pitched battle.",
                "reactions": [
                    {
                        "text": "You scorn timid withdrawal behind stone walls. Out of the Black Gate pour disciplined phalanxes of Orcs, Easterling chariots, and Troll-breakers arrayed in interlocking wedges — daring Gil-galad and Elendil to measure their shining legend against the sheer iron weight of Mordor.",
                        "next": "enc_106",
                        "des": ("Domination_Mercy", 0.48, "pDread_Sauron", 0.40, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("Guile_Candor", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your sharp-eyed crow-scouts report a fatal prideful seam inside the glittering Alliance ranks: proud Oropher of Greenwood fiercely resents marching beneath Gil-galad's high Noldorin banners. Deploying your iron host boldly upon Dagorlad's gravel plain invites the impatient Silvan king to break disciplined formation first.",
                        "next": "enc_106",
                        "des": ("pRead_Elendil", 0.45, "Guile_Candor", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Even your restless captains rally to the roar of the black horns before the Morannon. Standing upon the stony plain beneath a dome of volcanic ash, you summon every living creature loyal to the Eye to the Battle Plain.",
                        "next": "enc_106",
                        "des": ("Morgoth_Echo", 0.42, "pRivalry_Sauron", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pRivalry_Sauron", -0.10),
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Exploit the ancient pride between Noldor, Silvan Elves, and Dwarves with black-feathered agents and counterfeit parley-tokens.",
                "reactions": [
                    {
                        "text": "Your whisperers cannot sway Gil-galad or Elrond, yet among the Greenwood scouts and impatient Dwarven war-thanes old First Age grudges flare hot. Oropher refuses to subordinate his archers to Noldorin standards, handing you a fractured vanguard as the armies close on Dagorlad.",
                        "next": "enc_106",
                        "des": ("Guile_Candor", 0.50, "p2Elendil_Weakness_Sauron", 0.40, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("pRead_Elendil", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Galadriel's keen silver-cloaked watchers unmask half your black-feathered agents near the reedy banks of the Gladden Fields, forcing you to abandon subtle sabotage and pivot swiftly toward torching the eastern river-orchards before the Last Alliance can consolidate its heavily laden supply barges.",
                        "next": "enc_105",
                        "des": ("pSuspicion_Annatar", 0.45, "Order_Chaos", 0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pSuspicion_Annatar", 0.08),
                            ("Guile_Candor", 0.08),
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("p2Galadriel_Doubt_Celebrimbor", 0.06),
                        ],
                    },
                    {
                        "text": "Remembering the Seven Rings you dealt to the Dwarf-lords, you pulse a quiet dissonance through the One Ring — not enough to enslave Durin's hardy folk, yet enough to make their greed and stubbornness bristle at Elven commands.",
                        "next": "enc_106",
                        "des": ("Ring_Anchor", 0.48, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Send a lone unescorted herald to Imladris bearing a cold, lucid proposal: partition Middle-earth cleanly along the line of the Anduin.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.10, "Domination_Mercy", "Less Than or Equal To", 0.50),
                "perf": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", -0.35, "pTrust_Annatar", "Greater Than or Equal To", -0.15),
                "reactions": [
                    {
                        "text": "Gil-galad and Elendil reject your partition without hesitation, yet Elrond studies the faultless mathematical precision of your border-charter in troubled silence. Even as both hosts march toward Dagorlad, the wise glimpse the austere architect still breathing inside the Dark Lord's mail.",
                        "next": "enc_106",
                        "des": ("Order_Chaos", 0.48, "pRemorse_Sauron", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pRemorse_Sauron", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pResonance_Sauron", 0.08),
                            ("Guile_Candor", -0.06),
                        ],
                    },
                    {
                        "text": "Grey-bearded Círdan laughs bitterly in council that Annatar's silver tongue has somehow outlived even the drowning of his fair face, yet the brief diplomatic parley buys your fast eastern fire-riders two unhindered weeks to scour the fertile river-plains east of the Anduin utterly bare.",
                        "next": "enc_105",
                        "des": ("Guile_Candor", 0.45, "FairForm_Terror", 0.35, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("pTrust_Annatar", 0.06),
                            ("pRead_Elendil", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your austere, unyielding offer of sovereign partition only hardens Elendil's steel resolve, yet satisfies your own exacting mind that you tendered rational law before unleashing volcanic fire — leaving your conscience coldly untroubled as the deep black war-drums begin to thunder across the Battle Plain.",
                        "next": "enc_106",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("Craft_Sorcery", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_105",
        "title": "Scorched Earth Across the Brown Lands",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -1.0, "Morgoth_Echo", "Greater Than or Equal To", -1.0),
        "prose": (
            "East of the Great River, between the quiet bends of the Anduin and the southern slopes of "
            "Greenwood, lie the tilled terraces and blooming orchards of the Entwives — gentle, orderly "
            "gardens that have fed mortal tribes for a thousand summers. If Gil-galad's massive host "
            "reaches these fields intact, they can supply a ten-year war right up to your Black Gate. "
            "From a ridge of slag you watch your torch-wagons, sulphur-carts, and black-armored riders "
            "poised along the ridge-line. The iron calculus of siege warfare is unmistakable, yet even "
            "your dark captains fall silent before the prospect of turning a living garden into sterile "
            "ash forever. One lifted gauntlet decides the fate of the eastern river-plains."
        ),
        "options": [
            {
                "text": "Unleash the sulphur-winds and fire-wagons without restraint, scorching every orchard down to dead clay.",
                "reactions": [
                    {
                        "text": "Walls of orange flame roll thirty leagues across the river-plain until fruit-trees, stone dikes, and shepherd-hamlets collapse into a single gray crust. No blade of grass will sprout here for an Age; the Last Alliance arrives before your gates gaunt and furious, driving straight into a bitter siege.",
                        "next": "enc_107",
                        "des": ("Morgoth_Echo", 0.48, "Domination_Mercy", 0.42, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pRemorse_Sauron", -0.12),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "The sudden, total devastation of the river-gardens forces Elendil and Anárion to drive their vanguard forward recklessly in search of clean water and forage along Mordor's outer spurs — exposing Gondor's bold younger prince directly to your heavy stone-engines sighted along the dark volcanic ridges.",
                        "next": "enc_108",
                        "des": ("Order_Chaos", 0.42, "p2Elendil_Weakness_Sauron", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.08),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Standing amid the dead silt of the new-made Brown Lands, you note with icy detachment how easily Yavanna's slow centuries vanish under a single night of discipline — a lesson that hardens your spirit for the long siege ahead.",
                        "next": "enc_107",
                        "des": ("FairForm_Terror", -0.45, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("FairForm_Terror", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Craft_Sorcery", -0.06),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Strip the granaries and divert the irrigation canals methodically into Mordor's own cisterns, starving the invaders while harvesting their wealth.",
                "reactions": [
                    {
                        "text": "Instead of pointless volcanic spite, your engineers drain the reservoirs and haul ten thousand wagonloads of grain behind the Ephel Dúath before breaking the dikes. Barad-dûr's subterranean vaults swell with seven years of rations as the enemy closes around your walls.",
                        "next": "enc_107",
                        "des": ("Order_Chaos", 0.50, "Craft_Sorcery", 0.40, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Morgoth_Echo", -0.08),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Your disciplined imperial requisition leaves the emptied terraces dry yet unpoisoned by volcanic blight, while your veteran rearguard plants calibrated ambush-works along every drained stone canal — bleeding Gondor's impatient vanguard relentlessly all the way from the Brown Lands to the sheer cliffs beneath Barad-dûr.",
                        "next": "enc_108",
                        "des": ("Guile_Candor", 0.45, "Order_Chaos", 0.42, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.12),
                            ("pRead_Elendil", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("Craft_Sorcery", 0.08),
                        ],
                    },
                    {
                        "text": "Your unruly Orc-packs snarl and grumble bitterly at being forbidden to burn every empty hamlet on sight, yet your stern iron marshals enforce the grain-ledgers with lethal regularity — keeping Barad-dûr's deep vaults full when starving winter strikes the siege-lines ringing Gorgoroth.",
                        "next": "enc_107",
                        "des": ("Domination_Mercy", 0.40, "pRivalry_Sauron", -0.35, 0.04),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.08),
                            ("pRivalry_Sauron", -0.06),
                            ("Craft_Sorcery", 0.08),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Spare the Entwives' terraces and lure the Alliance directly into the siege-killing-ground beneath Barad-dûr's volcanic heights.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.40, "pRemorse_Sauron", "Greater Than or Equal To", -0.30),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "pRead_Elendil", "Greater Than or Equal To", 0.00),
                "reactions": [
                    {
                        "text": "Looking across the neat stone terraces and pruned rows, you recognize a kindred passion for cultivation that even war cannot persuade you to murder. Withdrawing cleanly behind the Black Gate, you let the Alliance march into the volcanic snare of Gorgoroth instead.",
                        "next": "enc_107",
                        "des": ("pRemorse_Sauron", 0.48, "Domination_Mercy", -0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("Morgoth_Echo", -0.12),
                            ("Order_Chaos", 0.10),
                            ("pResonance_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Leaving the terraced Entwife orchards green and unburned tempts Anárion's eager southern division to outpace Gil-galad's cautious Noldorin main column along the river-road — drawing Gondor's boldest prince straight beneath the lethal counterweight stone-engines sighted along Barad-dûr's dark lower volcanic ledges.",
                        "next": "enc_108",
                        "des": ("Guile_Candor", 0.45, "pRead_Elendil", 0.42, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pRead_Elendil", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("Domination_Mercy", -0.06),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "The Witch-king hisses through frost-rimmed air that sparing mortal orchards will cost Mordor two harsh winters of strategic advantage; you silence your greatest servant with a single scorching glare, reminding him coldly that a true architect preserves the living lands he intends to govern.",
                        "next": "enc_107",
                        "des": ("Autonomy_Fealty", 0.45, "Craft_Sorcery", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pRivalry_Sauron", 0.08),
                            ("Morgoth_Echo", -0.08),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_106",
        "title": "The Battle of Dagorlad and the Dead Marshes",
        "acceptability": make_gate_and("pDread_Sauron", "Greater Than or Equal To", -1.0, "Domination_Mercy", "Greater Than or Equal To", -1.0),
        "prose": (
            "Upon the vast, treeless gravel of Dagorlad before the Black Gate, the greatest battle of "
            "the Second Age grinds through blood, iron, and sulphurous smoke for weeks without respite. "
            "All living things seem divided on this field — birds and beasts alike wheeling over the "
            "slaughter as Elves, Men, and Dwarves lock shields against your howling multitudes. Ahead "
            "of the gleaming Noldorin line, King Oropher of Greenwood surges forward too swiftly with "
            "his lightly armored archers, while Amdír of Lórien presses close to the treacherous northern "
            "fens where black peat swallows horse and rider alike. Across the center, however, Gil-galad's "
            "spear Aeglos and Elendil's bright blade Narsil are steadily cleaving a wedge straight toward "
            "the Morannon's iron doors."
        ),
        "options": [
            {
                "text": "Spring your concealed reserve against Oropher and Amdír, driving the Silvan hosts into the miry northern fens.",
                "reactions": [
                    {
                        "text": "Black pikes and Easterling cavalry slam into the overextended Silvan flank like an iron gate shutting. Oropher falls on the forward ridge and Amdír's battalion is driven screaming into the drowning peat — turning the fens into the Dead Marshes where pale faces will stare upward for an Age.",
                        "next": "enc_107",
                        "des": ("Order_Chaos", 0.48, "pRead_Elendil", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Though the sudden Silvan slaughter in the mire bleeds the Last Alliance terribly, Elendil and Gil-galad refuse to waver by a single pace; their gleaming iron center smashes through the Morannon's doors at dusk, forcing your disciplined fighting retreat toward Barad-dûr's impenetrable Ring-bound walls.",
                        "next": "enc_107",
                        "des": ("Domination_Mercy", 0.42, "pDread_Sauron", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pDread_Sauron", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Order_Chaos", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "While the black sucking peat swallows half the proud Silvan archers, Anárion's silver-helmed Gondorian knights surge bravely into the smoking breach to shield young Thranduil's battered survivors — thrusting Elendil's younger son straight to the bleeding vanguard pushing into the ash of Gorgoroth.",
                        "next": "enc_108",
                        "des": ("Guile_Candor", 0.42, "p2Elendil_Weakness_Sauron", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pDread_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Focus every Troll-company, catapult, and Nazgûl shriek straight at the bright banners of Elendil and his sons in the center.",
                "reactions": [
                    {
                        "text": "The ground shakes as mountain-trolls and black-fletched volleys hammer the standard of the White Tree. Elendil holds like living bedrock, yet your relentless artillery forces Gondor's wing to pay in rivers of blood — marking Anárion as the hinge whose death will crack their line.",
                        "next": "enc_108",
                        "des": ("Domination_Mercy", 0.48, "pDread_Sauron", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "Narsil flashes red and white through the dust-storm, shearing troll-iron like tallow as Gil-galad wheels to reinforce the Dúnedain. Your assault fails to break the Kings on the plain, forcing a fighting withdrawal through the Teeth of Mordor.",
                        "next": "enc_107",
                        "des": ("Morgoth_Echo", 0.45, "FairForm_Terror", -0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Amid the deafening press of shattered shields and burning dust, your unyielding Ring-command drives ten fractious mortal and Orcish hosts steadily into Noldorin spear-points without breaking until nightfall — proving at last that only Barad-dûr's vast obsidian walls can absorb the Last Alliance's momentum.",
                        "next": "enc_107",
                        "des": ("Ring_Anchor", 0.45, "Order_Chaos", 0.35, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Execute a staged fighting retreat through the Morannon, bleeding their vanguard on iron earthworks while preserving your core garrison.",
                "reactions": [
                    {
                        "text": "Rather than squandering your best companies against Noldorin spears on open gravel, you yield Dagorlad yard by costly yard through layered ditches and fire-trenches. The Alliance cheers as the Black Gate opens — unaware they have stepped into a seven-year volcanic furnace.",
                        "next": "enc_107",
                        "des": ("Order_Chaos", 0.48, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Order_Chaos", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRead_Elendil", 0.10),
                        ],
                    },
                    {
                        "text": "Your carefully measured fighting pullback tempts Gondor's fiery forward riders to gallop recklessly across the smoking ash-plain far ahead of Elrond's wary silver-cloaked scouts — drawing Anárion's tall white-tree standard directly beneath the sighted basalt stone-batteries crowning Barad-dûr's sheer outer volcanic spur.",
                        "next": "enc_108",
                        "des": ("Guile_Candor", 0.45, "pRead_Elendil", 0.42, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pRead_Elendil", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Both the Witch-king and proud Khamûl chafe bitterly beneath their pale crowns at yielding the stony Battle Plain without one final suicidal charge, yet your cold architectural discipline preserves twenty thousand seasoned iron spears to man the towering black battlements of the Dark Tower.",
                        "next": "enc_107",
                        "des": ("pRivalry_Sauron", 0.42, "Autonomy_Fealty", 0.38, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRivalry_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pDread_Sauron", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Unleash a sorcerous storm of ash-lightning and phantom horsemen from the marshes to turn the field into blind panic.",
                "vis": make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.25, "Ring_Anchor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Morgoth_Echo", "Greater Than or Equal To", 0.00, "pDread_Sauron", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "You summon the pale corpses and cold mist-wights of the Elder Dark out of the sodden fens until men and horses scream in the choking ash-storm. Only Gil-galad's high banner of Varda's stars keeps the Alliance from total rout before they stagger into Gorgoroth.",
                        "next": "enc_107",
                        "des": ("Craft_Sorcery", -0.50, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Ring_Anchor", 0.12),
                            ("Morgoth_Echo", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("FairForm_Terror", -0.12),
                        ],
                    },
                    {
                        "text": "Inside that choking blind storm of spectral hooves and freezing marsh-wights, Gondor's steadfast shield-wall separates momentarily from Lindon's silver spears, granting your dark artillery captains atop the western spur a clean, unforgiving sightline upon Anárion's bright winged helm along the narrow volcanic causeway.",
                        "next": "enc_108",
                        "des": ("Morgoth_Echo", 0.45, "pDread_Sauron", 0.42, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("pDread_Sauron", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Ring_Anchor", 0.10),
                        ],
                    },
                    {
                        "text": "Pouring so immense a tide of cold spectral dread across Dagorlad's plain drains a perceptible mineral pulse from your own anchored fëa — leaving your will keener and deadlier inside the Unseen World, yet binding your destiny ever tighter to the survival of the One Ring.",
                        "next": "enc_107",
                        "des": ("Ring_Anchor", 0.48, "FairForm_Terror", -0.38, 0.04),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", -0.10),
                            ("FairForm_Terror", -0.10),
                            ("pDread_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_107",
        "title": "The Seven-Year Siege of Barad-dûr",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -1.0, "Ring_Anchor", "Greater Than or Equal To", -1.0),
        "prose": (
            "The Black Gate lies broken behind them, and across the cinder-flats of Gorgoroth the Last "
            "Alliance draws its shining ring of steel around Barad-dûr. Yet no battering-ram built by "
            "Men or Dwarves can unseat a single foundation-block of your Dark Tower, for its black "
            "adamant is knitted with the very potency of the One Ring. Year follows bitter year beneath "
            "Orodruin's sunless smoke: one, three, five, seven winters of ash-snow, poisoned wells, "
            "midnight sorties, and falling towers of flame. Both armies rot slowly at the edge of endurance. "
            "In the sixth year, with Elendil's siege-lines creeping closer to the iron bridge and your own "
            "eastern roads nearly severed, you stand atop the obsidian bastion deciding how to break the "
            "terrible deadlock."
        ),
        "options": [
            {
                "text": "Maintain strict iron rationing and nocturnal counter-sorties while driving the Ithil-stone relentlessly into the enemy camps' dreams.",
                "reactions": [
                    {
                        "text": "Your clockwork defense turns every yard of slag into a grinder of mortal morale. While your subterranean aqueducts keep Barad-dûr supplied, winter sickness and sleepless whispers from your Seeing-stone creep through the Dúnedain tents, wearing down captains who have watched six years vanish into ash.",
                        "next": "enc_109",
                        "des": ("Order_Chaos", 0.48, "Guile_Candor", 0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pDread_Sauron", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Even the Eldar grow gaunt beneath seven years of volcanic night, yet Elendil refuses to yield a single trench. You turn your gaze back to the Ithil-stone, ready to twist famine and despair into a sharper blade than iron.",
                        "next": "enc_109",
                        "des": ("pRead_Elendil", 0.45, "Ring_Anchor", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Order_Chaos", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "Six unforgiving winters of encirclement and ash-choked air have frayed the nerve of even Barad-dûr's innermost dark court; your gaunt black marshals and silent Nazgûl alike begin clamoring inside the high pinnacle for a decisive final breakout before the last eastern supply tunnels collapse.",
                        "next": "enc_110",
                        "des": ("pRivalry_Sauron", 0.42, "Domination_Mercy", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRivalry_Sauron", 0.10),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pDread_Sauron", 0.06),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Summon the Nine Ringwraiths to the high spire to coordinate a simultaneous terror-breakout against the outer siegeworks.",
                "reactions": [
                    {
                        "text": "Nine hooded crowns glide silently up the spiral stair of black basalt as the wind shrieks around Barad-dûr's pinnacle. Their ancient dread still turns mortal blood to ice — yet after seven years of encirclement, you measure carefully how much autonomy you dare entrust to your greatest servants.",
                        "next": "enc_110",
                        "des": ("Craft_Sorcery", -0.45, "Ring_Anchor", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.12),
                            ("Ring_Anchor", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "The Nazgûl strike the northern earthworks at midnight, scattering three companies of Men before Gil-galad's silver standard drives them back into the shadow — proving that only a council in the pinnacle can decide the war's final stroke.",
                        "next": "enc_110",
                        "des": ("Morgoth_Echo", 0.42, "pDread_Sauron", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("pDread_Sauron", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                            ("Domination_Mercy", 0.10),
                            ("pRivalry_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "Before risking the Nine Ringwraiths against Gil-galad's unbroken silver spears in open moonlight, you turn back to the dark Fëanorian crystal of the Ithil-stone — patiently probing the frozen perimeter trenches to locate the most exhausted mortal captain guarding the Alliance's eastern watch.",
                        "next": "enc_109",
                        "des": ("Guile_Candor", 0.42, "pRead_Elendil", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("Ring_Anchor", 0.08),
                            ("Craft_Sorcery", -0.08),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Pour Aulëan siege-craft into reinforcing the Ring-bound curtains and unleashing boiling volcanic slag across the sappers' trenches.",
                "reactions": [
                    {
                        "text": "Channels cut straight from Gorgoroth's fissures pour white-hot magma across the Dwarven mine-heads, sealing every breach with cooling basalt glass. Seven years in, Barad-dûr stands unscarred while the besiegers starve in the ash outside — leaving their camps ripe for psychological subversion.",
                        "next": "enc_109",
                        "des": ("Craft_Sorcery", 0.48, "Order_Chaos", 0.42, 0.08),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Your ruthless Aulëan engineering saves the outer obsidian curtain-wall from Dwarven sappers, yet binding yet more flowing volcanic conduits directly to the One Ring's golden harmonic draws another heavy, irreversible measure of your native Maia fëa down into Barad-dûr's black basalt bones.",
                        "next": "enc_110",
                        "des": ("Ring_Anchor", 0.50, "Craft_Sorcery", 0.38, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Autonomy_Fealty", 0.08),
                            ("Order_Chaos", 0.08),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                    {
                        "text": "Even Durin's miners stare upward in reluctant awe at stonework no mortal hammer can crack — yet as food dwindles on both sides of the moat, you ascend to the high council knowing the seventh year will decide all.",
                        "next": "enc_110",
                        "des": ("Autonomy_Fealty", 0.42, "Order_Chaos", 0.40, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pTrust_Annatar", 0.06),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Secretly stockpile gold, ledgers, and swift mounts behind the southeastern postern — preparing an eastern pivot should the western front crack.",
                "vis": make_gate_and("Autonomy_Fealty", "Greater Than or Equal To", 0.10, "Guile_Candor", "Greater Than or Equal To", 0.05),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "pRead_Elendil", "Greater Than or Equal To", 0.05),
                "reactions": [
                    {
                        "text": "A true sovereign never mistakes one tower for an entire empire. Behind hidden basalt arches in the Nurnen tunnel, your most trusted eastern scribes pack seals, alloys, and tribute-rolls of Rhûn and Harad — securing an escape route no western scout suspects.",
                        "next": "enc_110",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.08),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "While your hooded eastern couriers slip quietly down the hidden Nurnen vaults by night bearing sovereign wax and cipher-keys, you keep the Ithil-stone blazing fiercely westward across the trenches so watchful Elendil never suspects you are preparing to outlast his realm across whole continents.",
                        "next": "enc_109",
                        "des": ("Guile_Candor", 0.48, "pRead_Elendil", 0.40, 0.05),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pRead_Elendil", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Sharp-eyed Khamûl catches wind of your sealed gold-carts assembling behind the southeastern postern and watches your cloak with chill, calculating ambition — warning you silently that preparing retreat before proud Ring-bound kings risks waking dangerous dreams of independent crowns across the distant East.",
                        "next": "enc_110",
                        "des": ("pRivalry_Sauron", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRivalry_Sauron", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", -0.06),
                            ("pThrall_Zigur", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_108",
        "title": "The Stone That Slew Anárion",
        "acceptability": make_gate_and("pDread_Sauron", "Greater Than or Equal To", -1.0, "p2Elendil_Weakness_Sauron", "Greater Than or Equal To", -1.0),
        "prose": (
            "In the sixth bitter year of the siege, Anárion — younger son of Elendil and stubborn shield "
            "of Gondor — leads a daring assault across the obsidian causeway beneath Barad-dûr's western "
            "horn. From the highest artillery gallery, your engineers have sighted a great counterweight "
            "sling loaded with iron-banded basalt boulders directly upon the white-winged helm moving "
            "amid the breach. One crisp signal drops a thunderbolt of shaped granite straight upon the "
            "king's son, shattering Gondor's bravest commander in view of his father and brother. Yet "
            "even as your hand hovers above the release-cord, you measure how grief transforms the "
            "hearts of Númenor's last exiles: will Anárion's death break their siege — or forge an "
            "unstoppable fury?"
        ),
        "options": [
            {
                "text": "Drop the full basalt volley straight onto Anárion's standard, crushing Gondor's wing before Elendil's eyes.",
                "reactions": [
                    {
                        "text": "The great shaped stone screams down out of the ash-clouds and smashes Anárion's helm flat beside the broken ditch. A terrible wail rises from the Gondorian ranks, yet Elendil and Isildur do not break — their faces harden into cold marble as they push the siege closer than ever before.",
                        "next": "enc_109",
                        "des": ("Domination_Mercy", 0.48, "pDread_Sauron", 0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Morgoth_Echo", 0.10),
                        ],
                    },
                    {
                        "text": "With Anárion dead, Gondor's southern shield-line reels back in ragged disorder, buying Barad-dûr another winter behind its basalt curtain. Through the Ithil-stone that night, you watch Isildur weeping over his brother's crushed crown and weigh how deep the wound reaches.",
                        "next": "enc_109",
                        "des": ("Order_Chaos", 0.45, "pRead_Elendil", 0.42, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("pDread_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Your counterweight artillery's terrible, surgical precision instantly silences every muttering dark lieutenant inside Barad-dûr's barracks; the Nine Ringwraiths glide eagerly up toward the black pinnacle chamber convinced that one more merciless iron stroke will break Gil-galad and Elendil themselves before winter ends.",
                        "next": "enc_110",
                        "des": ("Morgoth_Echo", 0.45, "pRivalry_Sauron", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pRivalry_Sauron", -0.10),
                            ("Morgoth_Echo", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("FairForm_Terror", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Shatter the causeway behind Anárion instead, sealing his vanguard in a basalt trap to take Elendil's son alive as a hostage.",
                "reactions": [
                    {
                        "text": "Falling masonry shears the stone bridge behind the Gondorians, leaving Anárion ringed by black pikes — yet rather than surrender his sword to Zîgur's heir, the prince fights until a stray boulder strikes his brow. His stubborn death earns your grudging respect as you call the Nine to council.",
                        "next": "enc_110",
                        "des": ("Guile_Candor", 0.48, "Order_Chaos", 0.42, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.12),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                            ("Domination_Mercy", 0.06),
                        ],
                    },
                    {
                        "text": "Attempting live capture instead of swift, brutal slaughter grants Elrond's silver-bowed Noldorin archers precious moments to shield the shattered causeway — yet falling basalt masonry still claims Anárion's life beneath the dust, leaving grieving Isildur raw and haunted before the Ithil-stone's midnight whispers.",
                        "next": "enc_109",
                        "des": ("pRead_Elendil", 0.45, "Domination_Mercy", -0.35, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRead_Elendil", 0.12),
                            ("Domination_Mercy", -0.06),
                            ("Guile_Candor", 0.10),
                            ("pDread_Sauron", 0.08),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Standing amid the ash-dusted arches of the high war-gallery, the Witch-king hisses with frigid contempt that subtle hostage-craft belonged to Annatar's fair, vanished age; only open volcanic terror and iron ruin will ever crack the iron obstinacy of Elendil's Faithful now.",
                        "next": "enc_110",
                        "des": ("pRivalry_Sauron", 0.42, "Autonomy_Fealty", 0.35, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("pRivalry_Sauron", 0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Guile_Candor", 0.08),
                            ("pDread_Sauron", 0.06),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Hold the stone-engines back from the prince and target only the siege-ram's oak beams, refusing a needless killing that will seal reconciliation forever.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.35, "pRemorse_Sauron", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.05, "pResonance_Sauron", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "Your basalt bolts splinter the iron-shod ram to kindling without touching the fallen prince beside it — yet a second errant sling-shot from a panicked Orc-tower still strikes Anárion down in the smoke. Even amid the tragedy, your deliberate restraint leaves a quiet ache of old conscience awake inside you.",
                        "next": "enc_109",
                        "des": ("pRemorse_Sauron", 0.48, "Domination_Mercy", -0.42, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("pRemorse_Sauron", 0.12),
                            ("Domination_Mercy", -0.12),
                            ("pResonance_Sauron", 0.10),
                            ("Morgoth_Echo", -0.10),
                            ("Order_Chaos", 0.10),
                        ],
                    },
                    {
                        "text": "Splintering the heavy iron-shod siege-engines halts Gondor's assault cleanly while preserving your austere inner discipline against blind Morgothian fury. Though the bitter war grinds ruthlessly onward into its seventh winter, Elrond's keen farsighted eye notes the uncanny restraint of your fire-control across the smoking ditch.",
                        "next": "enc_109",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", -0.08),
                            ("pRemorse_Sauron", 0.08),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Your blood-hungry Orc-captains and nervous human marshals mistake that single held artillery volley for faltering will atop the Dark Tower, compelling you to summon the Nine Ringwraiths swiftly to the black pinnacle before dangerous whispers of weakness can spread down the lower stairs.",
                        "next": "enc_110",
                        "des": ("pRivalry_Sauron", 0.40, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRivalry_Sauron", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("pDread_Sauron", -0.08),
                            ("pRemorse_Sauron", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_109",
        "title": "Whispers Through the Palantír — Famine and Attrition",
        "acceptability": make_gate_and("Guile_Candor", "Greater Than or Equal To", -1.0, "pRead_Elendil", "Greater Than or Equal To", -1.0),
        "prose": (
            "The seventh winter bites down upon Gorgoroth like iron teeth. Inside the Last Alliance's "
            "camps, firewood is spent, salt-beef has turned to grey gristle, and the Men of Arnor and "
            "Gondor cough black soot into frozen cloaks while mourning comrades dead since Dagorlad. "
            "Yet inside Barad-dûr your own eastern cisterns are running low and the outer barbican has "
            "begun to crumble under ceaseless Elven assault. Seated alone before the dark globe of the "
            "Ithil-stone, you lay both scorching palms against the cool Fëanorian crystal. Across the "
            "smoke-choked plain, Elendil's own Seeing-stone answers faintly in the king's pavilion, "
            "guarded by Elrond's clear mind — offering one last battle of wills before steel meets steel."
        ),
        "options": [
            {
                "text": "Project relentless visions of endless eastern reinforcements and Barad-dûr's eternal walls to break the nerve of Gondor's weary lords.",
                "reactions": [
                    {
                        "text": "You paint the crystal with phantom armies pouring endlessly out of Rhûn and Harad until lesser Númenórean captains wake trembling from gray nightmares. Yet Elendil himself holds the stone steady without flinching, forcing you to turn to your Nine captains for the final stroke.",
                        "next": "enc_110",
                        "des": ("Guile_Candor", 0.48, "p2Elendil_Weakness_Sauron", 0.42, 0.08),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.14),
                            ("p2Elendil_Weakness_Sauron", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pRead_Elendil", 0.10),
                        ],
                    },
                    {
                        "text": "Your relentless midnight dread-craft through the stolen Seeing-stone shatters the nerve of two gaunt Arnorian flank garrisons along the southern slag-ridge, prying open a narrow, smoke-veiled ash-corridor straight toward Orodruin's blazing western slope should you choose to stride forth in iron personally.",
                        "next": "enc_111",
                        "des": ("pDread_Sauron", 0.48, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("pDread_Sauron", 0.14),
                            ("Domination_Mercy", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Ring_Anchor", 0.08),
                        ],
                    },
                    {
                        "text": "Mortal Elendil's quiet, unbreakable refusal to flinch inside Fëanor's dark glass drains far more of your fierce Maia patience than seven winters of siege-arrows ever did; you cast the black velvet shroud across the Ithil-stone and summon the Nine sharply to the pinnacle.",
                        "next": "enc_110",
                        "des": ("Morgoth_Echo", 0.42, "FairForm_Terror", -0.38, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("p2Elendil_Weakness_Sauron", -0.08),
                            ("pRead_Elendil", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Drive pure Ring-challenge straight through the crystal to Gil-galad and Elendil, goading the High Kings into a decisive personal reckoning.",
                "reactions": [
                    {
                        "text": "You drop every mask and roar your Maia challenge down the light-line until the very tripod cracks: let the kings cease hiding behind seven years of trenches and meet you on Orodruin's ridge! Across the ash-plain, Elendil draws Narsil and answers with quiet, terrible readiness.",
                        "next": "enc_111",
                        "des": ("Guile_Candor", -0.45, "pDread_Sauron", 0.45, 0.08),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Guile_Candor", -0.12),
                            ("pDread_Sauron", 0.14),
                            ("Autonomy_Fealty", 0.12),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Your unveiled psychic duel through the Seeing-stone drives the trembling mortal attendants fleeing out of Elendil's pavilion in terror, yet leaves your own scorched black fingers aching from the terrible exertion — compelling one final war-council with your Nine Ringwraiths before unbarring Barad-dûr's iron gate.",
                        "next": "enc_110",
                        "des": ("Ring_Anchor", 0.45, "Domination_Mercy", 0.40, 0.05),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Guile_Candor", -0.08),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Standing tall and unbowed before the glowing dark crystal, you feel the austere, ringing clarity of an open sovereign trial — no gilded courtiers, no stolen titles, no painted masks left between you and fate, only naked power tested beside the volcano that birthed the Ring.",
                        "next": "enc_111",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.42, 0.04),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", -0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pDread_Sauron", 0.08),
                        ],
                    },
                ],
            },
            {
                "text": "Speak softly across the crystal to Elrond and Círdan alone — recalling Aulë's craft, Melian's counsel, and the cost of drowning another Age in blood.",
                "vis": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Less Than or Equal To", 0.40),
                "perf": make_gate_and("pResonance_Sauron", "Greater Than or Equal To", -0.20, "Order_Chaos", "Greater Than or Equal To", -0.10),
                "reactions": [
                    {
                        "text": "For one hushed midnight hour, the dark crystal carries neither threat nor deceit — only the haunted, lucid cadence of Mairon speaking to Melian's distant kinsman. Elrond does not lower his guard, yet promises that if you step onto Orodruin unarmed by malice, the wise will still hear your final word.",
                        "next": "enc_111",
                        "des": ("pRemorse_Sauron", 0.48, "pResonance_Sauron", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.14),
                            ("pResonance_Sauron", 0.14),
                            ("Domination_Mercy", -0.12),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "From beside Elrond's shoulder, ancient Círdan speaks softly across the glass of Eönwë's unclosed summons beside drowned Beleriand's surf — a haunting, solemn echo that steadies your burning spirit as you summon your silent Ring-bound court to the black pinnacle one last time before dawn.",
                        "next": "enc_110",
                        "des": ("p2Eonwe_Mercy_Sauron", 0.45, "Order_Chaos", 0.40, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("p2Eonwe_Mercy_Sauron", 0.10),
                            ("pRemorse_Sauron", 0.10),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.10),
                            ("pTrust_Annatar", 0.08),
                        ],
                    },
                    {
                        "text": "Even speaking honestly leaves your throat dry with ancient pride: you cannot kneel like a beaten thrall, yet neither do you wish to leave Arda a smoking ash-heap. You veil the crystal and turn toward Orodruin's waiting fire.",
                        "next": "enc_111",
                        "des": ("Order_Chaos", 0.45, "Craft_Sorcery", 0.40, 0.04),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Craft_Sorcery", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Domination_Mercy", -0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_110",
        "title": "The Nazgûl Council in the Black Pinnacle",
        "acceptability": make_gate_and("Ring_Anchor", "Greater Than or Equal To", -1.0, "Autonomy_Fealty", "Greater Than or Equal To", -1.0),
        "prose": (
            "Above seven leagues of smoking siege-lines, the Nine Ringwraiths stand in a silent crescent "
            "around your iron seat in the topmost pinnacle of Barad-dûr. Wind off Orodruin whips their "
            "tattered black cloaks; beneath pale crowns of cold fire burn the hollow eyes of the Witch-king, "
            "Khamûl the Easterling, and seven vanished kings of Men whom your Rings bound to endless "
            "unlife. Below, the outer barbicans have fallen at last, and Gil-galad's banners glitter beside "
            "the lower causeway. The Witch-king speaks in a voice like grinding ice: your eastern levies "
            "are spent, the tower is ringed tight, and only two paths remain — unleash your full Maia might "
            "outside the gate, or abandon perishable stone altogether."
        ),
        "options": [
            {
                "text": "Order the Nine to hold the tower's flank while you prepare to descend in iron mail and crush the High Kings personally.",
                "reactions": [
                    {
                        "text": "The Witch-king bows his iron crown until its spikes touch the obsidian floor, chilled by the sudden blaze of the One Ring on your gauntlet. You dismiss the Nine to pin Elrond's archers along the moat, claiming the coming clash on Orodruin's ridge as your own.",
                        "next": "enc_111",
                        "des": ("Domination_Mercy", 0.48, "pDread_Sauron", 0.42, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("pDread_Sauron", 0.12),
                            ("pRivalry_Sauron", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("Order_Chaos", 0.08),
                        ],
                    },
                    {
                        "text": "Your blazing golden authority snaps all nine spectral wills back into flawless, terrified subordination, extinguishing every cold spark of independent ambition among the distant eastern Ring-lords before you lift your great iron mace from its basalt rest and turn toward the final descent.",
                        "next": "enc_111",
                        "des": ("Order_Chaos", 0.48, "Ring_Anchor", 0.42, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("pRivalry_Sauron", -0.10),
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Silent Khamûl lingers a single telling heartbeat too long beneath his pale crown before gliding down the spiral stair — a chill flicker of independent royal calculation that you note with icy clarity as you stride downward toward Barad-dûr's towering bronze doors.",
                        "next": "enc_111",
                        "des": ("pRivalry_Sauron", 0.45, "Guile_Candor", 0.35, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("pRivalry_Sauron", 0.10),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("pDread_Sauron", 0.08),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Draw the collective wraith-bond of all Nine Rings straight into your own spirit, preparing to step beyond flesh into the Unseen World.",
                "reactions": [
                    {
                        "text": "Nine chill streams of spectral light coil out of the Ringwraiths' empty robes and pour into the golden hoop upon your finger. The basalt chamber dims to silver shadow; when you move toward Orodruin's summit, your footsteps scarcely disturb the ash beneath your boots.",
                        "next": "enc_112",
                        "des": ("Craft_Sorcery", -0.50, "Ring_Anchor", 0.48, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Ring_Anchor", 0.14),
                            ("FairForm_Terror", -0.12),
                            ("pDread_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Drawing so hungrily upon the nine captive crowns binds your remaining fate irreversibly to the golden Rings of Power — swelling your spectral dread across the whole plateau of Gorgoroth while hollowing out the last trace of physical warmth inside your black iron-clad frame.",
                        "next": "enc_111",
                        "des": ("Ring_Anchor", 0.48, "Morgoth_Echo", 0.40, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Craft_Sorcery", -0.12),
                            ("pDread_Sauron", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                    {
                        "text": "As your scorched hand closes firmly around the nine-fold spectral tether, you pluck every enslaved lord's hidden chord and feel the entire unseen shadow-web tremble in unison — leaving you poised atop Orodruin either to crush the High Kings or vanish wholly beyond their steel.",
                        "next": "enc_112",
                        "des": ("Guile_Candor", 0.42, "Ring_Anchor", 0.42, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("Guile_Candor", 0.10),
                            ("Craft_Sorcery", -0.10),
                            ("Autonomy_Fealty", 0.10),
                            ("pRivalry_Sauron", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Divide command cleanly: send Khamûl and three wraiths east to secure Rhûn and Harad while the Witch-king guards your western pivot.",
                "reactions": [
                    {
                        "text": "Your eastern marshals vanish swiftly down the hidden Nurnen stair bearing your sovereign wax and gold-ledgers. Even if Barad-dûr's western walls crumble tomorrow, your patient dominion across the sunrise lands will stand unbroken when you confront the Alliance at Orodruin.",
                        "next": "enc_112",
                        "des": ("Autonomy_Fealty", 0.50, "Guile_Candor", 0.45, 0.08),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pThrall_Zigur", 0.08),
                            ("pRead_Elendil", 0.08),
                        ],
                    },
                    {
                        "text": "Dividing your nine greatest servants weakens the immediate dark shock-guard ringing your cloak on Gorgoroth's plain, yet buys you priceless sovereign latitude — guaranteeing that Elendil and Gil-galad cannot extinguish three thousand years of eastern empire with a single lucky sword-stroke on the ridge.",
                        "next": "enc_111",
                        "des": ("Order_Chaos", 0.45, "Autonomy_Fealty", 0.42, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.10),
                            ("Autonomy_Fealty", 0.12),
                            ("Guile_Candor", 0.10),
                            ("pDread_Sauron", -0.06),
                            ("pRead_Elendil", 0.10),
                        ],
                    },
                    {
                        "text": "Entrusting wealthy distant tributary provinces to proud ancient kings of Men while Barad-dûr's own gates smoke carries a perilous imperial seed: silent Khamûl spurs his black steed eastward already imagining vast sunrise domains where the Dark Lord's distant leash grows long and slack.",
                        "next": "enc_112",
                        "des": ("pRivalry_Sauron", 0.48, "Order_Chaos", -0.35, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("pRivalry_Sauron", 0.14),
                            ("Order_Chaos", -0.08),
                            ("Autonomy_Fealty", 0.08),
                            ("Guile_Candor", 0.08),
                            ("pDread_Sauron", -0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Command the Nine to stand down behind the basalt veil — refusing to let wraiths witness whatever reckoning you choose upon Orodruin.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", 0.00, "Autonomy_Fealty", "Greater Than or Equal To", 0.00),
                "perf": make_gate_and("Craft_Sorcery", "Greater Than or Equal To", -0.15, "pRemorse_Sauron", "Greater Than or Equal To", -0.35),
                "reactions": [
                    {
                        "text": "Silent as falling soot, the nine black figures draw back into the vaulted shadows at your gesture. Alone under the red storm-clouds, you lay your hand upon your unadorned iron belt and descend toward Orodruin answering solely to your own sovereign mind.",
                        "next": "enc_111",
                        "des": ("Autonomy_Fealty", 0.48, "Order_Chaos", 0.45, 0.08),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pRemorse_Sauron", 0.08),
                            ("Morgoth_Echo", -0.08),
                        ],
                    },
                    {
                        "text": "Dismissing the nine pale shadows strips your final reckoning of hollow necromantic clamor, clearing your mind back to the sharp, crystal brightness of Mairon's earliest days beside Aulë's forge before you descend Barad-dûr's stair and step straight onto Orodruin's smoking volcanic ridge.",
                        "next": "enc_112",
                        "des": ("pRemorse_Sauron", 0.45, "Craft_Sorcery", 0.42, 0.05),
                        "coupling": "Craft_Sorcery",
                        "effects": [
                            ("Craft_Sorcery", 0.12),
                            ("pRemorse_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("pResonance_Sauron", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "In the freezing volcanic silence behind your departing cloak, the Witch-king watches your solitary descent down the black gallery with bitter, hidden resentment — quietly wondering beneath his iron crown whether his master still holds the merciless ruthlessness required to crush the Last Alliance.",
                        "next": "enc_111",
                        "des": ("pRivalry_Sauron", 0.42, "FairForm_Terror", 0.35, 0.04),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRivalry_Sauron", 0.10),
                            ("FairForm_Terror", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("Domination_Mercy", -0.06),
                            ("pRemorse_Sauron", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_111",
        "title": "Striding Forth Onto the Slopes of Orodruin",
        "acceptability": make_gate_and("pDread_Sauron", "Greater Than or Equal To", -1.0, "Morgoth_Echo", "Greater Than or Equal To", -1.0),
        "prose": (
            "The great iron doors of Barad-dûr grind apart with a groan heard three leagues across the "
            "plain. For the first time since the breaking of the world, Sauron himself strides out into "
            "the open ash of Gorgoroth. Clad in blackened mail, crowned in jagged steel, bearing a "
            "mace whose head glows dull cherry-red from your scorching grip, you descend through the "
            "shattered siege-works toward the smoking lower cone of Orodruin — the very mountain whose "
            "heart forged the One Ring. Men drop their spears and flee before your shadow; even stalwart "
            "Noldorin captains stagger back from the wave of furnace-heat rolling ahead of your boots. "
            "Up the black scree toward the glow of Sammath Naur, only five unyielding figures step out "
            "to bar your path."
        ),
        "options": [
            {
                "text": "Advance with measured, inexorable majesty — drawing Orodruin's volcanic rhythm directly into the One Ring as you climb.",
                "reactions": [
                    {
                        "text": "Every stride up the obsidian ridge locks your footwork tighter to the mountain's roaring heart. The golden band on your finger blazes like a winter sun through soot, announcing to Gil-galad and Elendil above that they face the full unmitigated majesty of a Maia in his own furnace.",
                        "next": "enc_112",
                        "des": ("Ring_Anchor", 0.48, "pDread_Sauron", 0.45, 0.08),
                        "coupling": "Ring_Anchor",
                        "effects": [
                            ("Ring_Anchor", 0.12),
                            ("pDread_Sauron", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "You steady your volcanic pulse and keep your blazing eye cool upon every shifting crust of loose obsidian shale beneath your iron greaves — refusing to let three Ages of bitter hatred hurry a single measured stride or mace-stroke against Aeglos and Narsil.",
                        "next": "enc_112",
                        "des": ("Order_Chaos", 0.48, "Craft_Sorcery", 0.42, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("p2Elendil_Weakness_Sauron", 0.08),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Red-lit volcanic ash whirls in a roaring storm-vortex around your tall black mantle as you mount the final blistering lava-step beneath Sammath Naur, filling the choking mountain air with the raw, unmistakable primordial dread of ancient Angband reborn upon Middle-earth.",
                        "next": "enc_112",
                        "des": ("Morgoth_Echo", 0.48, "FairForm_Terror", -0.42, 0.04),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("Morgoth_Echo", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pDread_Sauron", 0.12),
                            ("Domination_Mercy", 0.10),
                            ("pRemorse_Sauron", -0.10),
                        ],
                    },
                ],
            },
            {
                "text": "Shatter the flank guards in a hurricane of iron and fire, driving straight through the smoke to isolate the High Kings.",
                "reactions": [
                    {
                        "text": "One sweeping arc of your black mace sends armored royal guards flying across the scree like broken dolls. Smoke parts before the furnace-heat of your outstretched hand, leaving Gil-galad and Elendil standing alone with Elrond, Círdan, and Isildur silhouetted against the red crack of Doom.",
                        "next": "enc_112",
                        "des": ("Domination_Mercy", 0.48, "FairForm_Terror", -0.45, 0.08),
                        "coupling": "Domination_Mercy",
                        "effects": [
                            ("Domination_Mercy", 0.12),
                            ("FairForm_Terror", -0.12),
                            ("pDread_Sauron", 0.14),
                            ("Morgoth_Echo", 0.12),
                            ("Guile_Candor", -0.08),
                        ],
                    },
                    {
                        "text": "Your ferocious iron rush sweeps the smoking ash-ridge clear in heartbeats, yet costs a sharp hairline crack across your left steel vambrace where a dying Noldorin guard's silver glaive bit deep — reminding you grimly how lethal the two waiting High Kings truly are.",
                        "next": "enc_112",
                        "des": ("pRead_Elendil", 0.42, "p2Elendil_Weakness_Sauron", -0.38, 0.05),
                        "coupling": "Morgoth_Echo",
                        "effects": [
                            ("p2Elendil_Weakness_Sauron", -0.08),
                            ("pRead_Elendil", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Morgoth_Echo", 0.10),
                            ("Domination_Mercy", 0.10),
                        ],
                    },
                    {
                        "text": "Even as bright volcanic sparks shower off your scorched black gauntlet, a cold, fierce thrill of absolute sovereignty surges through your Maia spirit: three long Ages of Aulëan craft, royal guile, and world-shaping war have distilled cleanly down to this single burning ridge.",
                        "next": "enc_112",
                        "des": ("Autonomy_Fealty", 0.45, "Ring_Anchor", 0.42, 0.04),
                        "coupling": "Autonomy_Fealty",
                        "effects": [
                            ("Autonomy_Fealty", 0.12),
                            ("Ring_Anchor", 0.10),
                            ("Domination_Mercy", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Order_Chaos", 0.06),
                        ],
                    },
                ],
            },
            {
                "text": "Pause halfway up the smoking slope to lower your mace for one quiet breath — weighing every oath you kept or broke since the Music.",
                "vis": make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.20, "Domination_Mercy", "Less Than or Equal To", 0.45),
                "perf": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", -0.30, "pResonance_Sauron", "Greater Than or Equal To", -0.30),
                "reactions": [
                    {
                        "text": "Through the sulphurous gale, you hear for an instant the far brass anvil of Aulë and the silver stillness of Melian's woods. When you lift your head toward the five figures waiting on Orodruin's crest, your iron helm hides a mind far deeper than mere conquest.",
                        "next": "enc_112",
                        "des": ("pRemorse_Sauron", 0.48, "pResonance_Sauron", 0.45, 0.08),
                        "coupling": "FairForm_Terror",
                        "effects": [
                            ("pRemorse_Sauron", 0.12),
                            ("pResonance_Sauron", 0.12),
                            ("Domination_Mercy", -0.10),
                            ("FairForm_Terror", 0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "That brief, austere stillness amid the roaring smoke strips away mortal vanity and blind fury alike, letting your surveyor's eye measure the exact span between Gil-galad's silver spear, Elendil's starlit sword, and the glowing molten fissure of Sammath Naur yawning behind them.",
                        "next": "enc_112",
                        "des": ("Order_Chaos", 0.48, "Craft_Sorcery", 0.42, 0.05),
                        "coupling": "Order_Chaos",
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Craft_Sorcery", 0.10),
                            ("pRead_Elendil", 0.10),
                            ("pRemorse_Sauron", 0.06),
                            ("Autonomy_Fealty", 0.08),
                        ],
                    },
                    {
                        "text": "Remembering the silver lantern-lit benches of Ost-in-Edhil and the drowned marble domes of Armenelos alike, you climb the last obsidian yards with quiet, terrifying poise — holding every mask, craft, and weapon ready to speak, pivot, or strike as this final hour demands.",
                        "next": "enc_112",
                        "des": ("Guile_Candor", 0.42, "pTrust_Annatar", 0.40, 0.04),
                        "coupling": "Guile_Candor",
                        "effects": [
                            ("Guile_Candor", 0.08),
                            ("pTrust_Annatar", 0.08),
                            ("pThrall_Zigur", 0.06),
                            ("Order_Chaos", 0.08),
                            ("pRemorse_Sauron", 0.06),
                        ],
                    },
                ],
            },
        ],
    },
    {
        "id": "enc_112",
        "title": "The Crucible of Orodruin — Gil-galad, Elendil, and the Ring",
        "acceptability": make_gate_and("Order_Chaos", "Greater Than or Equal To", -1.0, "Ring_Anchor", "Greater Than or Equal To", -1.0),
        "prose": (
            "Upon the blistering obsidian ridge below the glowing throat of Sammath Naur, three Ages "
            "of Arda narrow to a single volcanic breath. Before you stand the two greatest champions "
            "left east of the Sundering Seas: Gil-galad, High King of the Noldor, lifting the silver "
            "spear Aeglos through drifting sparks, and Elendil the Tall, whose blade Narsil burns with "
            "the cold mingled light of Sun and Moon. Behind them wait Elrond Half-elven, Círdan the "
            "Shipwright, and Isildur with his brother's grief still bright upon his brow. Red magma "
            "pulses beneath your boots, answering the One Ring on your scorching finger. Every theme "
            "you ever struck — Aulë's anvil, Melkor's discord, Melian's silence, Eönwë's summons, "
            "Eregion's craft, and drowned Armenelos — now demands its final chord."
        ),
        "options": [
            {
                "text": "Meet Gil-galad and Elendil in iron single combat on the ash-ridge — settling three Ages by mace, flame, and sovereign will.",
                "reactions": [
                    {
                        "text": "You crash into both High Kings like a falling spire of basalt. Your scorching grip turns Gil-galad to silver ash and your iron mace shatters Narsil beneath Elendil's breast — yet both weapons have bled your anchored form to collapse as Isildur reaches down for the broken hilt-shard.",
                        "next": "page_end_canon_shattered_ring",
                        "des": _conj_des("Ring_Anchor", 1.0, -0.08, "pDread_Sauron", 1.0, 0.00, bias=0.14),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("FairForm_Terror", -0.10),
                            ("Domination_Mercy", 0.08),
                            ("Morgoth_Echo", 0.06),
                        ],
                    },
                    {
                        "text": "Refusing blind rage, you read the exact arc of Aeglos and Narsil with cold Aulëan geometry. Stepping clean inside both strikes, you disarm the High Kings in three lethal beats and scatter their stunned captains down the cinder-slope — claiming uncontested architectural dominion over Middle-earth.",
                        "next": "page_end_lord_of_the_earth",
                        "des": _conj_des("Order_Chaos", 1.0, 0.05, "Domination_Mercy", 1.0, 0.05, bias=0.14),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Order_Chaos", 0.12),
                            ("Domination_Mercy", 0.12),
                            ("Autonomy_Fealty", 0.10),
                            ("Craft_Sorcery", 0.08),
                            ("pDread_Sauron", 0.10),
                        ],
                    },
                    {
                        "text": "Every restraint of Mairon's vanished youth snaps in volcanic roar. Clothed in blinding shadow and hurricane ash, you smash Elendil and Gil-galad down like the Balrog-lords of Angband before them — breaking the Last Alliance in pure Morgothian dread as black flame swallows Gorgoroth.",
                        "next": "page_end_heir_of_angband",
                        "des": _conj_des("Morgoth_Echo", 1.0, -0.15, "FairForm_Terror", -1.0, -0.35, bias=0.20),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Morgoth_Echo", 0.14),
                            ("FairForm_Terror", -0.14),
                            ("Domination_Mercy", 0.12),
                            ("Order_Chaos", -0.08),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "You strike down both kings in blistering fury, yet underestimate the clear, unbroken resolve waiting behind them. When Isildur severs the blazing Ring from your blackened finger, Elrond and Círdan stand steady at the volcano's lip — turning his triumph straight toward the Cracks of Doom.",
                        "next": "page_end_unmaking_in_fire",
                        "des": _conj_des("p2Elendil_Weakness_Sauron", -1.0, -0.30, "pDread_Sauron", -1.0, -0.30, bias=0.18),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("p2Elendil_Weakness_Sauron", -0.12),
                            ("pDread_Sauron", -0.12),
                            ("Ring_Anchor", -0.10),
                            ("Domination_Mercy", -0.08),
                            ("Order_Chaos", -0.06),
                        ],
                    },
                    {
                        "text": "As your mace locks against Aeglos and Narsil, you summon the reserve banners of your Nine Ring-kings to close the trap — and hear only silence from the east. Left fighting alone on the smoking ridge while jealous lieutenants carve up your outer provinces, your unified throne fractures behind you.",
                        "next": "page_end_divided_shadow",
                        "des": _conj_des("pRivalry_Sauron", 1.0, 0.12, "Order_Chaos", -1.0, -0.35, bias=0.06),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("pRivalry_Sauron", 0.12),
                            ("Order_Chaos", -0.10),
                            ("Autonomy_Fealty", -0.08),
                            ("pDread_Sauron", -0.08),
                            ("Guile_Candor", 0.06),
                        ],
                    },
                    {
                        "text": "Iron meets star-forged steel in blinding gusts of volcanic cinder until neither Maia nor High King can claim the ridge outright. Bloodied and wary, both hosts reel back from the smoking cone into a harsh, unresolved twilight across Middle-earth.",
                        "next": "page_end_fallback",
                        "des": ("Order_Chaos", 0.02, "Autonomy_Fealty", 0.02, 0.10),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Order_Chaos", 0.04),
                            ("Autonomy_Fealty", 0.04),
                            ("pRead_Elendil", 0.06),
                            ("Ring_Anchor", 0.04),
                            ("pDread_Sauron", 0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Channel the full potency of the One Ring, the Nine, and the volcanic marrow of Orodruin — bending mountain and shadow to your hand.",
                "reactions": [
                    {
                        "text": "Rather than risk perishable iron against Narsil's bright edge, you invert the Ring-chord completely and slip sideways into the Unseen World beside your Nine Ringwraiths. Gil-galad's spear pierces empty smoke as your spectral crown ascends beyond mortal steel forever.",
                        "next": "page_end_wraith_of_the_nine",
                        "des": _conj_des("Craft_Sorcery", -1.0, -0.45, "Ring_Anchor", 1.0, -0.08, bias=0.22),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Craft_Sorcery", -0.14),
                            ("Ring_Anchor", 0.12),
                            ("FairForm_Terror", -0.10),
                            ("pDread_Sauron", 0.10),
                            ("Domination_Mercy", 0.08),
                        ],
                    },
                    {
                        "text": "You pour every surviving ounce of Aulëan craft into the burning gold band until the ridge shatters beneath your foes — yet in that supreme surge, the One Ring drinks your remaining native fëa dry, binding its own maker forever to Sammath Naur's glowing chamber.",
                        "next": "page_end_broken_craftsman",
                        "des": _conj_des("Ring_Anchor", 1.0, 0.02, "Craft_Sorcery", 1.0, 0.18, bias=0.18),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Ring_Anchor", 0.14),
                            ("Craft_Sorcery", 0.12),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", -0.08),
                            ("pDread_Sauron", 0.06),
                        ],
                    },
                    {
                        "text": "At the edge of the abyssal fissure you cease fighting through one small circle of gold and strike the deep mineral harmonic beneath Orodruin. Instantly the Morgoth-element woven through all Arda Marred answers your sovereign equations — tilting the very mountain itself beneath the High Kings' boots.",
                        "next": "page_secret_end_ring_of_arda",
                        "des": _metric_des("Morgoth_Echo", 0.20, "Ring_Anchor", 0.15, 0.90, "Autonomy_Fealty", 1.0, -0.02, bias=0.12),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Morgoth_Echo", 0.08),
                            ("Ring_Anchor", 0.08),
                            ("Order_Chaos", 0.10),
                            ("pDread_Sauron", 0.12),
                        ],
                    },
                    {
                        "text": "Without sufficient anchor in the One Ring, the volcanic surge tears loose beneath your overextended will just as the Bent Seas tore Westernesse apart. The basalt ledge shears away in roaring fire, hurling your crown into the abyss while your unmoored spirit scatters on the wind.",
                        "next": "page_end_drowned_crown",
                        "des": _conj_des("Ring_Anchor", -1.0, -0.05, "p2Pharazon_Fear_Valar", 1.0, 0.12, bias=-0.04),
                        "coupling": "Morgoth_Echo",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Ring_Anchor", -0.14),
                            ("p2Pharazon_Fear_Valar", 0.10),
                            ("Autonomy_Fealty", -0.10),
                            ("FairForm_Terror", -0.08),
                            ("Order_Chaos", -0.08),
                        ],
                    },
                    {
                        "text": "Volcanic fire obeys the One Ring just long enough to sear Gil-galad and break Elendil's shield, yet the backlash splits your black mail open to Narsil's final thrust. As you fall across the ash, Isildur claims the gleaming band — sealing your long exile into the Third Age.",
                        "next": "page_end_canon_shattered_ring",
                        "des": _conj_des("Ring_Anchor", 1.0, -0.05, "pDread_Sauron", 1.0, 0.08, bias=0.14),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Ring_Anchor", 0.10),
                            ("pDread_Sauron", 0.10),
                            ("Morgoth_Echo", 0.08),
                            ("Domination_Mercy", 0.08),
                            ("FairForm_Terror", -0.08),
                        ],
                    },
                    {
                        "text": "Orodruin answers with a deafening pillar of crimson ash that drives both hosts choking down the mountain's flanks. Neither Ring nor spear breaks the stalemate tonight as you withdraw behind Barad-dûr's charred curtain to wait out another Age.",
                        "next": "page_end_fallback",
                        "des": ("Ring_Anchor", 0.02, "Morgoth_Echo", 0.02, 0.10),
                        "coupling": "Ring_Anchor",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Ring_Anchor", 0.04),
                            ("Morgoth_Echo", 0.04),
                            ("Order_Chaos", 0.04),
                            ("pDread_Sauron", 0.04),
                            ("Autonomy_Fealty", 0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Execute a sovereign strategic pivot — breaking the siege toward the East or bargaining from the Dark Tower's pinnacle.",
                "reactions": [
                    {
                        "text": "You refuse to stake three thousand years of statecraft upon one theatrical duel on bare stone. Raising a blinding veil of ash while your vanguard holds the ridge, you slip through the Nurnen tunnel with your seals and ledgers — leaving exhausted western kings to inherit smoking ruins while Rhûn and Harad bow to your dawn.",
                        "next": "page_end_shadow_of_the_east",
                        "des": _conj_des("Autonomy_Fealty", 1.0, 0.02, "Guile_Candor", 1.0, 0.12, bias=0.14),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Autonomy_Fealty", 0.14),
                            ("Guile_Candor", 0.12),
                            ("Order_Chaos", 0.10),
                            ("pRead_Elendil", 0.08),
                            ("pDread_Sauron", -0.06),
                        ],
                    },
                    {
                        "text": "From the dark parapet you unveil the unbroken maritime treaties sealed with Umbar and the surviving lords of Westernesse — revealing a golden autocracy so deeply woven into mortal ambition that Elendil's coalition fractures before a final blow is struck, crowning High Counsellor Zîgur anew.",
                        "next": "page_end_priest_king_numenor",
                        "des": _conj_des("Guile_Candor", 1.0, 0.14, "pThrall_Zigur", 1.0, 0.08, bias=0.20),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Guile_Candor", 0.12),
                            ("pThrall_Zigur", 0.14),
                            ("Order_Chaos", 0.08),
                            ("Autonomy_Fealty", 0.10),
                            ("p2Pharazon_Fear_Valar", 0.08),
                        ],
                    },
                    {
                        "text": "Lowering your mace, you lift instead the unmarred silver calibration-key forged beside Celebrimbor in Ost-in-Edhil — offering the Elves an immediate end to the Fading under a renewed compact of craft. Stunned by the unbroken harmony of the alloy, the Noldor lay down their spears to parley with Lord Annatar.",
                        "next": "page_end_architect_of_eregion",
                        "des": _conj_des("Craft_Sorcery", 1.0, 0.30, "pTrust_Annatar", 1.0, 0.30, bias=0.06),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pTrust_Annatar", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pSuspicion_Annatar", -0.10),
                        ],
                    },
                    {
                        "text": "When you signal your strategic withdrawal toward the eastern passes, you discover too late that the Witch-king and Khamûl have already seized your outer garrisons for themselves. You survive the siege of Barad-dûr, yet watch your grand imperial order splinter into feuding Ring-baronies.",
                        "next": "page_end_divided_shadow",
                        "des": _conj_des("pRivalry_Sauron", 1.0, 0.14, "Order_Chaos", -1.0, -0.35, bias=0.08),
                        "coupling": "Autonomy_Fealty",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("pRivalry_Sauron", 0.14),
                            ("Order_Chaos", -0.10),
                            ("Guile_Candor", 0.08),
                            ("Autonomy_Fealty", -0.08),
                            ("pDread_Sauron", -0.08),
                        ],
                    },
                    {
                        "text": "Neither the sunrise roads nor the western siege-lines grant clean victory tonight: Elendil's weary outriders seal the southern ash-passes while your own scarred marshals hold Barad-dûr's unbroken Ring-bound foundations, locking Elves, Men, and the Dark Tower alike into an exhausted, smoldering copper twilight.",
                        "next": "page_end_fallback",
                        "des": ("Guile_Candor", 0.02, "Autonomy_Fealty", 0.02, 0.10),
                        "coupling": "Guile_Candor",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Guile_Candor", 0.04),
                            ("Autonomy_Fealty", 0.04),
                            ("Order_Chaos", 0.04),
                            ("pRead_Elendil", 0.04),
                            ("Ring_Anchor", 0.04),
                        ],
                    },
                ],
            },
            {
                "text": "Speak across the ash to Elrond, Círdan, and the memory of Eönwë — unveiling the hidden chord you carried across three Ages.",
                "vis": make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.45, "Order_Chaos", "Greater Than or Equal To", -0.25),
                "perf": make_gate_and("pRemorse_Sauron", "Greater Than or Equal To", -0.20, "pResonance_Sauron", "Greater Than or Equal To", -0.20),
                "reactions": [
                    {
                        "text": "You set down your iron mace upon the smoking rock and strike aloud the unwritten Fourth Theme born on Almaren's drowned shore — clean Aulëan proportion married at last to free mercy. Even the roar of Orodruin hushes as Elrond and Círdan recognize the prodigal Maia healing what pride broke.",
                        "next": "page_secret_end_fourth_theme",
                        "des": _metric_des("Order_Chaos", 0.35, "Domination_Mercy", -0.25, 0.90, "pRemorse_Sauron", 1.0, 0.20, bias=-0.02),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("pRemorse_Sauron", 0.14),
                            ("Order_Chaos", 0.08),
                            ("Domination_Mercy", -0.10),
                            ("p2Aule_Hope_Mairon", 0.12),
                            ("Morgoth_Echo", -0.14),
                        ],
                    },
                    {
                        "text": "Across the cinder-wind you intone the quiet boundary-chord Melian once sang at the edge of Region — stripping the iron hook from your Ring-craft and summoning Galadriel's witness beside the Anduin. Elrond lowers his sword in wonder as two ancient Maiar legacies weave a veiled peace over Middle-earth.",
                        "next": "page_secret_end_melian_covenant",
                        "des": _metric_des("FairForm_Terror", 0.35, "pResonance_Sauron", 0.25, 0.90, "pSuspicion_Annatar", -1.0, -0.65, bias=0.06),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("pResonance_Sauron", 0.12),
                            ("FairForm_Terror", 0.10),
                            ("pSuspicion_Annatar", -0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.12),
                        ],
                    },
                    {
                        "text": "Unclasping the iron helm and laying the One Ring upon the bare basalt between you, you ask Círdan for passage upon the last white ship west to Manwë's judgment. Silence washes over Orodruin as Mairon chooses the humblest bellows of Valinor over another Age of blood.",
                        "next": "page_end_penitent_of_valinor",
                        "des": _conj_des("Domination_Mercy", -1.0, -0.15, "pRemorse_Sauron", 1.0, 0.25, bias=0.04),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Domination_Mercy", -0.14),
                            ("pRemorse_Sauron", 0.14),
                            ("pRepentance_Sauron", 0.14),
                            ("p2Eonwe_Mercy_Sauron", 0.12),
                            ("Morgoth_Echo", -0.14),
                        ],
                    },
                    {
                        "text": "You speak not as a penitent thrall but as the master smith who stood beside Celebrimbor in Ost-in-Edhil, offering to unbind every coercive chain from the Great Rings if Eldar and Maia rebuild their alliance of craft. Elrond steps forward across the ash to test your silver oath.",
                        "next": "page_end_architect_of_eregion",
                        "des": _conj_des("Craft_Sorcery", 1.0, 0.30, "pTrust_Annatar", 1.0, 0.30, bias=-0.04),
                        "coupling": "Craft_Sorcery",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Craft_Sorcery", 0.14),
                            ("pTrust_Annatar", 0.14),
                            ("Order_Chaos", 0.10),
                            ("Domination_Mercy", -0.08),
                            ("pSuspicion_Annatar", -0.08),
                        ],
                    },
                    {
                        "text": "Too much blood already stains Dagorlad and Anárion's broken helm for parley to hold; as you hesitate in rare remorse, Gil-galad and Elendil strike home together, and Isildur — bolstered by Elrond and Círdan at the chasm's lip — casts the severed Ring straight into Sammath Naur's fire.",
                        "next": "page_end_unmaking_in_fire",
                        "des": _conj_des("pDread_Sauron", -1.0, -0.25, "p2Elendil_Weakness_Sauron", -1.0, -0.30, bias=0.14),
                        "coupling": "FairForm_Terror",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("pDread_Sauron", -0.14),
                            ("p2Elendil_Weakness_Sauron", -0.14),
                            ("Ring_Anchor", -0.12),
                            ("Domination_Mercy", -0.10),
                            ("Morgoth_Echo", -0.10),
                        ],
                    },
                    {
                        "text": "Your quiet words carry across the smoke without melting the iron distrust of seven winters of siege. Both sides pull back from the glowing crack of Orodruin in grim, watchful truce — leaving the fate of Middle-earth suspended in a long, uneasy twilight.",
                        "next": "page_end_fallback",
                        "des": ("Order_Chaos", 0.02, "pRemorse_Sauron", 0.02, 0.08),
                        "coupling": "Order_Chaos",
                        "activate_spools": ["spool_endings"],
                        "deactivate_spools": ["spool_act8_last_alliance"],
                        "effects": [
                            ("Order_Chaos", 0.04),
                            ("pRemorse_Sauron", 0.04),
                            ("pResonance_Sauron", 0.04),
                            ("Domination_Mercy", -0.04),
                            ("pRead_Elendil", 0.04),
                        ],
                    },
                ],
            },
        ],
    },
]


def get_act8_encounters(start_index: int = 97) -> List[Dict[str, Any]]:
    return compile_act_specs(
        spool_id="spool_act8_last_alliance",
        specs=ACT8_SPECS,
        start_creation_index=start_index,
        act_num=8,
    )

