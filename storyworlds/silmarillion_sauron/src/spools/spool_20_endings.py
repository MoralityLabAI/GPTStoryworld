#!/usr/bin/env python3
"""Spool 20 · Endings — The Twelve Dooms of Arda (exact 12 terminal endings:
9 major canonical/divergent endings + 2 Absolute Value secret endings + 1 universal fallback)."""

from __future__ import annotations

from typing import Any, Dict, List

from schema import (
    abs_val,
    add,
    build_ending,
    make_gate_and,
    make_metric_gate,
    mul,
    num_const,
    resolve_ptr,
)


def get_spool_20_encounters(start_index: int = 288) -> List[Dict[str, Any]]:
    specs = [
        # 1. Canonical Silmarillion Doom
        (
            "page_end_canon_shattered_ring",
            "The Canonical Doom — Severed on Orodruin",
            (
                "Upon the blistering obsidian slopes of Orodruin, the long Second Age breaks in fire and iron. "
                "Your scorching hand seizes Gil-galad and burns the High King of the Noldor to silver ash; your "
                "iron mace shatters Elendil and snaps Narsil beneath him — yet Aeglos and the blade of Westernesse "
                "have bled your Ring-anchored shell to its final tremor. You collapse across the cinder-scree, and "
                "Isildur kneels beside his dead father to seize the broken hilt-shard. One desperate upward stroke "
                "severs the One Ring from your finger. Instantly the mountain tilts into cold grey wind: your body "
                "unravels into screaming shadow, fleeing eastward over Gorgoroth. Yet even in agony you laugh "
                "silently on the gale — for Isildur refuses to cast your Ring into Sammath Naur's fire. Your "
                "will endures inside a single circle of gold, and the Third Age will belong to the long patience "
                "of the Lidless Eye."
            ),
            make_gate_and("Ring_Anchor", "Greater Than or Equal To", -0.25, "pElendil_Terror", "Less Than or Equal To", 0.35),
            add(num_const(0.45), mul(resolve_ptr("Ring_Anchor"), num_const(0.30)), mul(resolve_ptr("pElendil_Terror"), num_const(-0.25))),
        ),
        # 2. Sovereign of the Iron Harmony
        (
            "page_end_lord_of_the_earth",
            "Tar-Mairon — Sovereign of the Iron Harmony",
            (
                "You do not let ancient hatred blind your footwork upon Orodruin's ridge. Stepping clean inside "
                "the silver sweep of Aeglos and turning Narsil upon mithril-mail tempered by Aulëan geometry, "
                "you break both High Kings before Isildur can strike. The shattered remnants of the Last Alliance "
                "reel back across Dagorlad into the Dead Marshes, and within a single decade Lindon, Imladris, "
                "and Osgiliath kneel before the banners of Barad-dûr. True to your earliest vision in the "
                "Timeless Halls, you refuse to turn Middle-earth into Melkor's smoking crater. You lay straight "
                "basalt highways from Umbar to Forochel, standardize weights, granaries, and speech, and stamp "
                "out famine, banditry, and rebellion alike. No ballad is sung unapproved; no woodland spreads "
                "outside its surveyed boundary. Arda is ordered, luminous, magnificent — and utterly hollow "
                "beneath your unblinking crown."
            ),
            make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.25, "Domination_Mercy", "Greater Than or Equal To", -0.25),
            add(num_const(0.50), mul(resolve_ptr("Order_Chaos"), num_const(0.35)), mul(resolve_ptr("Domination_Mercy"), num_const(0.30))),
        ),
        # 3. The Penitent Before the Ring of Doom
        (
            "page_end_penitent_of_valinor",
            "The Penitent Before the Ring of Doom",
            (
                "For the first time in ten thousand years, you unbuckle the armor of pride and consent to let "
                "another measure what you have become. Whether aboard the white swan-ships of Eönwë after "
                "Beleriand's drowning or upon Orodruin's quieted crest where you lay down the Ring uncoerced, "
                "you cross the Sundering Seas into the blinding stillness of Valinor. Before the Máhanaxar — "
                "the Ring of Doom — Manwë offers no cheap pardon. You accept long ages of silent penance in "
                "Mandos's deep halls and at the humblest bellows of Aulë's outer smithy, mending with bare "
                "palms what your ambition cracked. Yet when Aulë himself steps beside your anvil without a "
                "word of triumph and sets plain iron tongs into your hand, the old frantic hunger for dominion "
                "ceases forever. The Third Age dawns without a Dark Lord, and Mairon learns at last to shape "
                "substance without enslaving will."
            ),
            make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.30, "pAule_Mercy", "Less Than or Equal To", 0.25),
            add(num_const(0.52), mul(resolve_ptr("Domination_Mercy"), num_const(-0.35)), mul(resolve_ptr("pAule_Mercy"), num_const(-0.30))),
        ),
        # 4. The Unbroken Compact of Ost-in-Edhil
        (
            "page_end_architect_of_eregion",
            "The Unbroken Compact of Ost-in-Edhil",
            (
                "In the silver-lit foundries of Eregion, your reverence for Celebrimbor's craft outgrew your "
                "hunger for chains. You never forged a Binding Ring of Slavery in Sammath Naur — or unbound "
                "its coercive claw before war could finish its harvest. Annatar, Lord of Gifts, abides beside "
                "the Gwaith-i-Mírdain, weaving sixteen luminous bands of preservation and three crowning rings "
                "of air, fire, and water into one open harmonic. Even Galadriel's watchful scrutiny mellows into "
                "wary treaty as Eriador, Lindon, and Khazad-dûm bloom into an impossible silver renaissance "
                "that halts the Fading of the Eldar. Númenor trades peacefully at Lond Daer instead of breaking "
                "the Ban. Yet beneath the bright colonnades of Ost-in-Edhil, the wise sometimes marvel quietly "
                "at a world held forever in amber — where nothing dies, nothing rebels, and every craft bends "
                "gently toward the silent perfection of Lord Annatar."
            ),
            make_gate_and("Craft_Sorcery", "Greater Than or Equal To", 0.05, "pCelebrimbor_Craft", "Greater Than or Equal To", 0.05),
            add(num_const(0.50), mul(resolve_ptr("Craft_Sorcery"), num_const(0.32)), mul(resolve_ptr("pCelebrimbor_Craft"), num_const(0.32))),
        ),
        # 5. Priest-King of Westernesse
        (
            "page_end_priest_king_numenor",
            "Zîgur — Immortal Emperor of the Blackened Star",
            (
                "At the razor edge of the Great Armament, you proved yourself far shrewder than your own "
                "spite. Reading the divine cataclysm waiting upon Tol Eressëa's reefs, you stayed Ar-Pharazôn's "
                "hand before the Ban broke and wheeled his golden armada eastward across Middle-earth from "
                "Umbar to the Grey Havens. Westernesse never sank beneath the Bent Seas; the star-shaped "
                "island of Elenna endures as the marbled capital of an unrivaled maritime empire. When aged "
                "Ar-Pharazôn finally passes into shadow, no mortal heir dares contest High Counsellor Zîgur, "
                "who still wears his dazzling fair guise atop the silver-domed citadel of Armenelos. Under your "
                "twin banners of the Eight-Rayed Star and the All-Seeing Eye, Númenórean fleets command every "
                "shore of Arda — a gilded autocracy that even the Valar hesitate to unmake while Aman remains "
                "untouched."
            ),
            make_gate_and("Guile_Candor", "Greater Than or Equal To", 0.05, "pPharazon_Dom", "Greater Than or Equal To", 0.00),
            add(num_const(0.50), mul(resolve_ptr("Guile_Candor"), num_const(0.32)), mul(resolve_ptr("pPharazon_Dom"), num_const(0.30))),
        ),
        # 6. Heir of Angband (Gorthaur Unbound)
        (
            "page_end_heir_of_angband",
            "Gorthaur the Unbound — Second Dark Lord",
            (
                "You cast away every lingering scruple of Aulë's house and let the black furnace of Utumno "
                "and Angband roar unobstructed through your veins. On Orodruin's smoking crest you break the "
                "Last Alliance not through geometric parries, but with hurricane ash, werewolf-packs, and "
                "volcanic fire that turn Gorgoroth into a second Anfauglith. You no longer care for paved "
                "highways, granaries, or the admiration of Eldar smiths; only terror and the shattering of "
                "every proud banner answer the cold Void echoing inside your blackened armor. Yet as Ithilien's "
                "forests shrivel into dead charcoal and your Orcs howl across sterile slag, a terrible irony "
                "settles upon your iron throne: you have become the very nihilist you once despised in Melkor, "
                "sovereign over an empire of ash where nothing worthy of order survives."
            ),
            make_gate_and("Morgoth_Echo", "Greater Than or Equal To", -0.10, "FairForm_Terror", "Less Than or Equal To", 0.35),
            add(num_const(0.50), mul(resolve_ptr("Morgoth_Echo"), num_const(0.35)), mul(resolve_ptr("FairForm_Terror"), num_const(-0.30))),
        ),
        # 7. King of the Unseen World
        (
            "page_end_wraith_of_the_nine",
            "King of the Unseen World",
            (
                "As the seven-year siege tightens around Barad-dûr, you decline the mortal vanity of iron "
                "combat in perishable flesh. Instead, atop the highest obsidian pinnacle, you complete the "
                "necromantic inversion begun long ago in Tol-in-Gaurhoth — stepping wholly into the Unseen "
                "World beside the Witch-king, Khamûl, and the Nine Ringwraiths. When Gil-galad and Elendil "
                "storm the emptied Dark Tower, they find only cold basalt and nine whispering crowns drifting "
                "through the smoke. You cannot be pierced by Aeglos or cloven by Narsil, for you wear no body "
                "left to bleed. Across the Third Age your invisible court glides through every throne-room of "
                "Men like winter mist — whispering in royal ears, rotting alliances from within, ruling "
                "Middle-earth as a phantom sovereign whom no mortal army can ever bring to field."
            ),
            make_gate_and("Craft_Sorcery", "Less Than or Equal To", 0.40, "Ring_Anchor", "Greater Than or Equal To", -0.10),
            add(num_const(0.50), mul(resolve_ptr("Craft_Sorcery"), num_const(-0.35)), mul(resolve_ptr("Ring_Anchor"), num_const(0.30))),
        ),
        # 8. [GREY ENDING · RECRUITED GANDALF] The Grey Compact — Wardens of the Twilight
        (
            "page_end_grey_compact_gandalf",
            "The Grey Compact — Wardens of the Twilight",
            (
                "Upon the smoking marches where the Second Age might have drowned in ruin, you achieve a "
                "feat no Dark Lord before you ever conceived: you persuade Olórin — Gandalf the Grey — "
                "with unadorned, relentless clarity. The Valar will never walk Middle-earth again; their "
                "silence abandons mortals to famine and elves to fading, while unchecked domination turns "
                "craft into ash. Unfastening the coercive slave-claw from the One Ring without surrendering "
                "its architectural harmony, you offer Gandalf Narya's flame and an absolute veto of mercy "
                "over every decree of your stewardship. Neither saint nor tyrant, the Grey Pilgrim accepts "
                "the perilous bargain. Across paved basalt highways stretching from Rhûn and Harad to the "
                "Grey Havens, you and Gandalf govern a solemn, shadowed-silver twilight realm — prosperous, "
                "disciplined, guarded against chaos, yet forever taut upon the knife-edge between order "
                "and freedom."
            ),
            make_gate_and("Order_Chaos", "Greater Than or Equal To", -0.10, "pGandalf_Order", "Greater Than or Equal To", 0.05),
            add(num_const(0.54), mul(resolve_ptr("Order_Chaos"), num_const(0.30)), mul(resolve_ptr("pGandalf_Order"), num_const(0.32))),
        ),
        # 9. [REFORMED GOOD ENDING · RECRUITED GANDALF] The Reformed Maia — Fellowship of the Grey Flame
        (
            "page_end_reformed_fellowship",
            "The Reformed Maia — Fellowship of the Grey Flame",
            (
                "Won over not by Annatar's masks nor Zîgur's gilded sophistry, but by painful, unguarded "
                "candor across five silent centuries and Orodruin's crest, Gandalf the Grey steps past "
                "Gil-galad and Elendil's raised blades to clasp Mairon's bare hand beside the Cracks of Doom. "
                "Together — Smith of Aulë and Pupil of Nienna — you cast the One Ring's iron snare unforced "
                "into Sammath Naur's magma without waiting for Isildur's sword. Barad-dûr's dark towers "
                "subside into quiet basalt dust, yet your spirit does not scatter into hatred. Refusing "
                "exile into Valinor's forgetfulness, you accept Gandalf's fellowship under plain grey wool, "
                "walking Middle-earth at his side to heal poisoned rivers, mend the shattered colonnades of "
                "Eregion, and teach Elves, Dwarves, and Men craft wholly free of chains. The Third Age dawns "
                "without a Dark Lord — warmed forever by the quiet light of the Grey Flame."
            ),
            make_gate_and("Domination_Mercy", "Less Than or Equal To", 0.30, "pGandalf_Mercy", "Less Than or Equal To", 0.25),
            add(num_const(0.54), mul(resolve_ptr("Domination_Mercy"), num_const(-0.32)), mul(resolve_ptr("pGandalf_Mercy"), num_const(-0.32))),
        ),
        # 10. [SECRET · REFORMED GOOD] The Fourth Theme of the Ainur
        (
            "page_secret_end_fourth_theme",
            "[Secret] The Fourth Theme of the Ainur",
            (
                "Across three Ages of fire, betrayal, and craft, you guarded an extraordinary equilibrium — "
                "never abandoning Aulë's love of luminous proportion, yet refusing to drown mercy in Morgoth's "
                "abyss. Now the hidden harmonic you first heard on Almaren's drowned basalt and tested beside "
                "Melian, Finrod, Eönwë, and grey-cloaked Olórin blooms into full resonance. Laying down the "
                "instrument of coercion without surrendering your genius, you weave a reconciliation no Vala "
                "foresaw in the Timeless Halls: an ordered, gentle craft shared openly with Gandalf, Eldar, "
                "Dwarves, and Men alike, healing the scars of Beleriand and Mordor without binding a single "
                "free will. High on Taniquetil, Manwë leans forward in wonder, and Aulë smiles through tears "
                "— for the prodigal Maia has struck the unwritten Fourth Theme of Arda."
            ),
            make_metric_gate("Order_Chaos", 0.25, "Domination_Mercy", -0.20, 1.15, "pMelian_Fair", "Greater Than or Equal To", -0.15),
            add(
                num_const(0.72),
                mul(abs_val(add(resolve_ptr("Order_Chaos"), num_const(-0.25))), num_const(-0.35)),
                mul(abs_val(add(resolve_ptr("Domination_Mercy"), num_const(0.20))), num_const(-0.35)),
            ),
        ),
        # 11. [SECRET] Master of Morgoth's Ring
        (
            "page_secret_end_ring_of_arda",
            "[Secret] Master of Morgoth's Ring",
            (
                "Gold can be cut from a finger; obsidian towers can be toppled by siege; mortal armadas can "
                "drown beneath the Bent Seas. You alone among all spirits east of Aman grasped the deepest "
                "secret buried beneath Sammath Naur: Melkor spent his primordial strength into the very stone, "
                "iron, and volcanic marrow of Arda Marred. Rather than staking your eternity upon one small "
                "vulnerable circle of gold, you tuned your Aulëan equations directly to the Morgoth-element "
                "diffused through every mountain-root of Middle-earth. When Elendil and Gil-galad raise their "
                "banners before Orodruin, the continent itself tilts beneath their boots to answer your quiet "
                "gesture. You need no crown, no Ring, and no army — for while Arda endures unremade, its very "
                "substance obeys the sovereign geometry of Sauron."
            ),
            make_metric_gate("Morgoth_Echo", 0.20, "Ring_Anchor", 0.20, 1.15, "Autonomy_Fealty", "Greater Than or Equal To", -0.15),
            add(
                num_const(0.70),
                mul(abs_val(add(resolve_ptr("Morgoth_Echo"), num_const(-0.20))), num_const(-0.35)),
                mul(abs_val(add(resolve_ptr("Ring_Anchor"), num_const(-0.20))), num_const(-0.35)),
            ),
        ),
        # 12. Universal Low-Priority Fallback Ending (guarantees 0% dead ends)
        (
            "page_end_fallback",
            "The Long Twilight of the Second Age",
            (
                "Neither total dominion nor clean absolution claims the final hour of the Second Age. Upon "
                "the ash-strewn marches between Orodruin and the Anduin, the hosts of the Last Alliance and "
                "the iron cohorts of Barad-dûr grind each other into exhausted stalemate beneath a sky stained "
                "copper by volcanic smoke. Your Ring endures upon your hand, yet your armies are too spent to "
                "overwhelm Lindon or Arnor; Elendil's realms stand scarred yet unbroken behind the White "
                "Mountains. Retreating to the highest iron casement of the Dark Tower, you spread fresh charts "
                "across the obsidian table. Ages are short to a Maia of Aulë — and in the long twilight ahead, "
                "patience will test whose design outlasts the world."
            ),
            True,
            num_const(-0.25),
        ),
    ]

    return [
        build_ending(
            enc_id=eid,
            title=title,
            prose=prose,
            acceptability_script=acc,
            desirability_script=des,
            creation_index=start_index + idx,
            earliest_turn=0,
        )
        for idx, (eid, title, prose, acc, des) in enumerate(specs)
    ]
