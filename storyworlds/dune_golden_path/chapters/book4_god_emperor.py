#!/usr/bin/env python3
"""Book IV: God Emperor of Dune (13,724 AG) — Complete 32-Encounter Builder.

Exports:
    build_book4(start_index: int) -> list[dict]

Assembles:
  - 17 encounters from book4_part1.py (spool_b4_act1 [8] + spool_b4_act2_siona [9])
  - 14 encounters from book4_part2.py (spool_b4_act2_hwi [9] + first 5 of spool_b4_act3_climax)
  - 1 culminating Grand Ending Router (b4_golden_path_reckoning) built directly with
    4 options x 4 reactions = 16 bespoke reactions routing cleanly to all 13 Book IV endings.
"""

from __future__ import annotations

from typing import Any, Dict, List

from encounter_factory import build_authored_encounter
from schema_dsl import (
    bptr,
    des_linear,
    eff_coupled_nudge,
    eff_nudge,
    eff_tension_nudge,
    gate_or_sum,
    make_encounter,
    make_option,
    make_reaction,
    num_const,
    op_abs,
    op_and,
    op_cmp,
    op_or,
)

try:
    from .book4_part1 import PART1_SCENES
    from .book4_part2 import PART2_SCENES
except ImportError:
    from book4_part1 import PART1_SCENES
    from book4_part2 import PART2_SCENES


def _build_golden_path_reckoning(creation_index: int) -> Dict[str, Any]:
    """Build the culminating Book IV Grand Ending Router (4 options x 4 reactions = 16 routes)."""
    enc_id = "b4_golden_path_reckoning"
    prose = (
        "\"Every empire dies on a riverbank; only the seed it releases decides whether the desert "
        "sleeps or sings.\" — Dar-es-Balat Codex, Final Crystal.\n\n"
        "Blue-white steam rises off the gravel shore of the Idaho River as three thousand five "
        "hundred years of Atreides rule dissolve into wet pebbles and fleeing sandtrout. Above "
        "you stand Siona and Duncan, eyes bright with grief and sudden freedom; upstream lie "
        "Moneo's unbroken loyalty and Hwi Noree's gentle sacrifice; far beyond the canyon wait "
        "Ixian no-ships, Bene Gesserit archives, Tleilaxu tanks, and Fish Speaker altars. In "
        "this last breathless heartbeat before darkness closes, every choice from Caladan to "
        "Tuono weighs down the scale."
    )

    enc_acc = gate_or_sum(
        "char_atreides", "Golden_Path", -1.0,
        "char_siona", "pTyranny_Scattering", -1.0,
        cmp1="GTE", cmp2="GTE",
    )
    enc_des = des_linear(
        [
            ("char_atreides", "Golden_Path", 0.50),
            ("char_atreides", "Tyranny_Scattering", 0.45),
            ("char_siona", "p2Prescience_Humility", -0.35),
        ],
        bias=0.50,
        abs_term=("char_atreides", "Prescience_Humility", -0.20),
    )

    # -------------------------------------------------------------------------
    # Option 0 (ALWAYS OPEN): Release the sandtrout & shatter Leto's Peace
    # Routes: the_scattering, pearls_of_shai_hulud, siona_duncan_republic, fallback
    # -------------------------------------------------------------------------
    opt0_rxns = [
        make_reaction(
            rxn_id=f"opt_{enc_id}_0_r0",
            text=(
                "Your final sigh breaks the last seal of the Golden Path. Ten thousand sandtrout "
                "pour southward into dry clay while Siona's unseen bloodline ignites the Famine "
                "Times and drives humanity across unmapped stars forever."
            ),
            consequence_id="page_end_the_scattering",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Golden_Path", 0.90),
                    ("char_atreides", "Tyranny_Scattering", 0.90),
                    ("char_siona", "pTyranny_Scattering", 0.30),
                ],
                bias=-0.88,
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Golden_Path", 0.14, "char_siona", "pTyranny_Scattering", 0.05),
                eff_tension_nudge("char_atreides", "Tyranny_Scattering", 0.14, "char_atreides", "Golden_Path", 0.05),
                eff_nudge("char_siona", "Tyranny_Scattering", 0.12),
                eff_coupled_nudge("char_siona", "pTyranny_Scattering", 0.12, "char_atreides", "Tyranny_Scattering", 0.04),
                eff_nudge("char_moneo", "p2Golden_Path", 0.10),
                eff_nudge("char_atreides", "pPrescience_Humility", -0.08),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_0_r1",
            text=(
                "Every escaping sandtrout carries a quiet pearl of your dreaming awareness down "
                "beneath Rakis's dry bedrock. As your royal shell crumbles to desert dust, ancient "
                "Fremen water-discipline stirs awake inside the reborn erg."
            ),
            consequence_id="page_end_pearls_of_shai_hulud",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Ecology_Spice", 0.90),
                    ("char_atreides", "Fremen_Empire", 0.85),
                    ("char_stilgar", "pFremen_Empire", 0.30),
                ],
                bias=-0.92,
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Ecology_Spice", 0.14, "char_stilgar", "pFremen_Empire", 0.05),
                eff_tension_nudge("char_atreides", "Fremen_Empire", 0.12, "char_atreides", "Ecology_Spice", 0.05),
                eff_nudge("char_stilgar", "Ecology_Spice", 0.12),
                eff_coupled_nudge("char_stilgar", "pFremen_Empire", 0.12, "char_atreides", "Fremen_Empire", 0.04),
                eff_nudge("char_siona", "p2Ecology_Spice", 0.10),
                eff_nudge("char_atreides", "pEcology_Spice", 0.09),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_0_r2",
            text=(
                "Siona and Duncan refuse both throne and oracle over your steaming gravel bank, "
                "breaking Fish Speaker command into open councils. Free at last from prophetic "
                "scripts, the Known Universe stumbles into loud human self-rule."
            ),
            consequence_id="page_end_siona_duncan_republic",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Prescience_Humility", -0.85),
                    ("char_atreides", "Bene_Gesserit_Autonomy", 0.90),
                    ("char_duncan", "p2Tyranny_Scattering", 0.30),
                ],
                bias=-0.65,
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Prescience_Humility", -0.14, "char_siona", "p2Prescience_Humility", 0.05),
                eff_tension_nudge("char_atreides", "Bene_Gesserit_Autonomy", 0.14, "char_atreides", "Tyranny_Scattering", 0.05),
                eff_nudge("char_duncan", "Bene_Gesserit_Autonomy", 0.12),
                eff_coupled_nudge("char_duncan", "p2Tyranny_Scattering", 0.12, "char_atreides", "Bene_Gesserit_Autonomy", 0.04),
                eff_nudge("char_siona", "pBene_Gesserit_Autonomy", 0.10),
                eff_nudge("char_atreides", "p2Bene_Gesserit_Autonomy", 0.08),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_0_r3",
            text=(
                "Your fractured intentions pull simultaneously toward desert wildness, cautious "
                "mercy, and unfinished compromise. As steam disperses above the rapids, no single "
                "prophecy claims your dust—leaving historians to quarrel across silent dunes."
            ),
            consequence_id="page_end_fallback",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Golden_Path", -0.55),
                    ("char_atreides", "Ecology_Spice", -0.55),
                    ("char_moneo", "p2Golden_Path", -0.30),
                ],
                bias=0.38,
                abs_term=("char_atreides", "Tyranny_Scattering", -0.35),
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Golden_Path", -0.06, "char_moneo", "p2Golden_Path", 0.04),
                eff_tension_nudge("char_atreides", "Tyranny_Scattering", -0.06, "char_atreides", "Prescience_Humility", 0.04),
                eff_nudge("char_moneo", "Golden_Path", -0.05),
                eff_coupled_nudge("char_siona", "pTyranny_Scattering", -0.06, "char_atreides", "Tyranny_Scattering", 0.04),
                eff_nudge("char_duncan", "p2Golden_Path", -0.06),
                eff_nudge("char_atreides", "pFremen_Empire", 0.05),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
    ]

    # -------------------------------------------------------------------------
    # Option 1 (ALWAYS OPEN): Cling to the Throne, Church, or Hwi's tenderness
    # Routes: eternal_worm_stasis, hwi_mortal_elegy, fish_speaker_theocracy, abomination_awakening
    # -------------------------------------------------------------------------
    opt1_rxns = [
        make_reaction(
            rxn_id=f"opt_{enc_id}_1_r0",
            text=(
                "Even on the razor edge of collapse, your prescient reflex overrides sacrifice. "
                "Recalled Fish Speakers seal the gorge, bind Siona alive, and preserve the silent, "
                "suffocating calm of Leto's Peace for ten thousand more winters."
            ),
            consequence_id="page_end_eternal_worm_stasis",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Prescience_Humility", 0.95),
                    ("char_atreides", "Tyranny_Scattering", -0.95),
                    ("char_moneo", "pGolden_Path", 0.35),
                ],
                bias=0.56,
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Prescience_Humility", 0.14, "char_moneo", "pGolden_Path", 0.05),
                eff_tension_nudge("char_atreides", "Tyranny_Scattering", -0.15, "char_atreides", "Prescience_Humility", -0.05),
                eff_nudge("char_moneo", "Prescience_Humility", 0.11),
                eff_coupled_nudge("char_moneo", "pGolden_Path", 0.12, "char_atreides", "Prescience_Humility", 0.04),
                eff_nudge("char_siona", "p2Tyranny_Scattering", -0.12),
                eff_nudge("char_atreides", "pTyranny_Scattering", -0.10),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_1_r1",
            text=(
                "Surrendering the grand design for one unyielding act of human love, you shield "
                "Hwi Noree from shattering masonry and boiling spray. She lives to curate your "
                "true voice—leaving destiny trembling on mortal mercy."
            ),
            consequence_id="page_end_hwi_mortal_elegy",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Golden_Path", -0.90),
                    ("char_atreides", "Ancestral_Self", 0.80),
                    ("char_hwi", "p2Ancestral_Self", 0.40),
                ],
                bias=-0.24,
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Golden_Path", -0.14, "char_hwi", "pGolden_Path", 0.05),
                eff_tension_nudge("char_atreides", "Ancestral_Self", 0.14, "char_atreides", "Jihad_Restraint", 0.05),
                eff_nudge("char_hwi", "Ancestral_Self", 0.12),
                eff_coupled_nudge("char_hwi", "p2Ancestral_Self", 0.14, "char_atreides", "Ancestral_Self", 0.05),
                eff_nudge("char_duncan", "pGolden_Path", -0.10),
                eff_nudge("char_atreides", "pAncestral_Self", 0.10),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_1_r2",
            text=(
                "Before river mist clears from your cooling scales, Fish Speaker commanders "
                "proclaim your martyrdom sacred liturgy. Siona's rebels are hunted as heretics "
                "while the Church of the Divided God locks down every spice vault."
            ),
            consequence_id="page_end_fish_speaker_theocracy",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Fremen_Empire", -0.90),
                    ("char_atreides", "Jihad_Restraint", 0.90),
                    ("char_alia", "Ancestral_Self", -0.40),
                ],
                bias=0.74,
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Fremen_Empire", -0.14, "char_alia", "pAncestral_Self", -0.05),
                eff_tension_nudge("char_atreides", "Jihad_Restraint", 0.14, "char_atreides", "Fremen_Empire", 0.05),
                eff_nudge("char_alia", "Jihad_Restraint", 0.12),
                eff_coupled_nudge("char_alia", "pAncestral_Self", -0.12, "char_atreides", "Jihad_Restraint", -0.04),
                eff_nudge("char_moneo", "p2Fremen_Empire", -0.10),
                eff_nudge("char_atreides", "pJihad_Restraint", 0.10),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_1_r3",
            text=(
                "As boiling water shatters Harum's fragile inner pact, Baron Harkonnen and ten "
                "thousand predatory ancestors burst free inside your dying mind—staining every "
                "fleeing sandtrout with the fevered chorus of Abomination."
            ),
            consequence_id="page_end_abomination_awakening",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Ancestral_Self", -1.10),
                    ("char_alia", "Ancestral_Self", -0.45),
                    ("char_harkonnen", "pAncestral_Self", -0.30),
                ],
                bias=0.70,
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Ancestral_Self", -0.16, "char_harkonnen", "pAncestral_Self", 0.05),
                eff_tension_nudge("char_atreides", "Golden_Path", -0.10, "char_atreides", "Ancestral_Self", -0.05),
                eff_nudge("char_alia", "Ancestral_Self", -0.13),
                eff_coupled_nudge("char_alia", "p2Ancestral_Self", -0.14, "char_atreides", "Ancestral_Self", 0.04),
                eff_nudge("char_harkonnen", "pAncestral_Self", -0.12),
                eff_nudge("char_atreides", "p2Ancestral_Self", -0.10),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
    ]

    # -------------------------------------------------------------------------
    # Option 2 (GENEROUSLY GATED): Confront Ix, Tleilaxu tanks, and Kralizec
    # Routes: kralizec_extinction, ixian_tleilaxu_dominion, siona_duncan_republic, fallback
    # -------------------------------------------------------------------------
    opt2_vis = op_or(
        op_cmp("LTE", bptr("char_atreides", "Ecology_Spice", 1.0), num_const(0.45)),
        op_cmp("LTE", bptr("char_atreides", "Golden_Path", 1.0), num_const(0.45)),
        op_cmp("GTE", bptr("char_atreides", "Bene_Gesserit_Autonomy", 1.0), num_const(-0.15)),
    )
    opt2_perf = op_or(
        op_cmp("LTE", bptr("char_guild_tleilax", "pEcology_Spice", 1.0), num_const(0.25)),
        op_cmp("GTE", op_abs(bptr("char_atreides", "Golden_Path", 1.0)), num_const(0.05)),
    )
    opt2_rxns = [
        make_reaction(
            rxn_id=f"opt_{enc_id}_2_r0",
            text=(
                "The Worm falls too soon while fanaticism still burns bright and Siona's shield "
                "stays unseeded across space. Unleashed from Ixian laboratories, prescient "
                "hunter-seekers sweep through Kralizec until every human star falls silent."
            ),
            consequence_id="page_end_kralizec_extinction",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Golden_Path", -0.95),
                    ("char_atreides", "Jihad_Restraint", 0.95),
                    ("char_guild_tleilax", "p2Prescience_Humility", 0.40),
                ],
                bias=0.68,
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Golden_Path", -0.15, "char_guild_tleilax", "p2Prescience_Humility", -0.05),
                eff_tension_nudge("char_atreides", "Jihad_Restraint", 0.14, "char_atreides", "Golden_Path", 0.05),
                eff_nudge("char_guild_tleilax", "Prescience_Humility", 0.12),
                eff_coupled_nudge("char_guild_tleilax", "p2Prescience_Humility", 0.14, "char_atreides", "Jihad_Restraint", 0.04),
                eff_nudge("char_siona", "pGolden_Path", -0.12),
                eff_nudge("char_atreides", "p2Golden_Path", -0.10),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_2_r1",
            text=(
                "Too few sandtrout survive the wet canyons to reclaim green Rakis, shattering the "
                "ancient desert monopoly forever. Synthetic Tleilaxu melange and Ixian navigation "
                "machines inherit the stars in cold, bloodless industrial dominion."
            ),
            consequence_id="page_end_ixian_tleilaxu_dominion",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Bene_Gesserit_Autonomy", -0.95),
                    ("char_atreides", "Ecology_Spice", -0.95),
                    ("char_guild_tleilax", "pEcology_Spice", -0.40),
                ],
                bias=0.68,
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Ecology_Spice", -0.15, "char_guild_tleilax", "pEcology_Spice", 0.05),
                eff_tension_nudge("char_atreides", "Bene_Gesserit_Autonomy", -0.14, "char_atreides", "Ecology_Spice", -0.05),
                eff_nudge("char_guild_tleilax", "Ecology_Spice", -0.12),
                eff_coupled_nudge("char_guild_tleilax", "pEcology_Spice", -0.14, "char_atreides", "Ecology_Spice", 0.04),
                eff_nudge("char_jessica", "p2Bene_Gesserit_Autonomy", -0.10),
                eff_nudge("char_atreides", "pEcology_Spice", -0.10),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_2_r2",
            text=(
                "Rather than surrender humanity to Bandalong's tanks or Ixian machines, Siona and "
                "Duncan throw open the imperial spice vaults to free cities and assemblies—buying "
                "a loud, unpredicted republic out of industrial shadow."
            ),
            consequence_id="page_end_siona_duncan_republic",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Prescience_Humility", -0.80),
                    ("char_atreides", "Bene_Gesserit_Autonomy", 0.85),
                    ("char_duncan", "p2Tyranny_Scattering", 0.35),
                ],
                bias=-0.64,
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Bene_Gesserit_Autonomy", 0.14, "char_duncan", "p2Tyranny_Scattering", 0.05),
                eff_tension_nudge("char_atreides", "Prescience_Humility", -0.14, "char_atreides", "Bene_Gesserit_Autonomy", -0.05),
                eff_nudge("char_duncan", "Tyranny_Scattering", 0.12),
                eff_coupled_nudge("char_duncan", "p2Tyranny_Scattering", 0.12, "char_atreides", "Bene_Gesserit_Autonomy", 0.04),
                eff_nudge("char_guild_tleilax", "pBene_Gesserit_Autonomy", 0.10),
                eff_nudge("char_atreides", "pPrescience_Humility", -0.09),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_2_r3",
            text=(
                "Guild, Ix, Sisterhood, and rebel councils lock into wary deadlock around your "
                "cooling carcass, each too wary of Kralizec to seize absolute command. Dust blows "
                "over Tuono while humanity buys one uncertain breath."
            ),
            consequence_id="page_end_fallback",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Golden_Path", 0.55),
                    ("char_atreides", "Ecology_Spice", 0.55),
                    ("char_atreides", "Jihad_Restraint", -0.50),
                ],
                bias=-0.60,
                abs_term=("char_atreides", "Bene_Gesserit_Autonomy", -0.40),
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Ecology_Spice", 0.06, "char_guild_tleilax", "pEcology_Spice", -0.04),
                eff_tension_nudge("char_atreides", "Jihad_Restraint", -0.06, "char_atreides", "Golden_Path", -0.04),
                eff_nudge("char_guild_tleilax", "p2Ecology_Spice", 0.06),
                eff_coupled_nudge("char_moneo", "pGolden_Path", 0.05, "char_atreides", "Golden_Path", 0.04),
                eff_nudge("char_jessica", "pBene_Gesserit_Autonomy", 0.05),
                eff_nudge("char_atreides", "p2Tyranny_Scattering", 0.05),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
    ]

    # -------------------------------------------------------------------------
    # Option 3 (SECRET — EPISTEMIC / BALANCED MASTERY): Unwritten Horizon
    # Routes: count_fenring_shadow, dar_es_balat_archive, zensunni_wanderer, the_scattering
    # -------------------------------------------------------------------------
    opt3_vis = op_and(
        op_cmp("LTE", op_abs(bptr("char_atreides", "Prescience_Humility", 1.0)), num_const(0.55)),
        op_or(
            op_cmp("GTE", bptr("char_atreides", "Golden_Path", 1.0), num_const(0.05)),
            op_cmp("GTE", bptr("char_atreides", "Fremen_Empire", 1.0), num_const(0.05)),
            op_cmp("GTE", bptr("char_atreides", "Bene_Gesserit_Autonomy", 1.0), num_const(0.05)),
        ),
    )
    opt3_perf = op_or(
        op_cmp("GTE", bptr("char_moneo", "p2Golden_Path", 1.0), num_const(-0.05)),
        op_cmp("LTE", bptr("char_siona", "p2Prescience_Humility", 1.0), num_const(0.05)),
        op_cmp("GTE", bptr("char_atreides", "Ancestral_Self", 1.0), num_const(0.05)),
    )
    opt3_rxns = [
        make_reaction(
            rxn_id=f"opt_{enc_id}_3_r0",
            text=(
                "Balanced cleanly along Count Fenring's ancient blind spot, your death collapses "
                "every prescient engine, Guild chart, and breeding script into pure static. "
                "Arafel lifts off the dark ocean of stars—leaving history wholly unmapped."
            ),
            consequence_id="page_secret_count_fenring_shadow",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Bene_Gesserit_Autonomy", 0.90),
                    ("char_atreides", "Tyranny_Scattering", 0.90),
                    ("char_siona", "p2Prescience_Humility", -0.45),
                ],
                bias=-0.62,
                abs_term=("char_atreides", "Prescience_Humility", -0.85),
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Bene_Gesserit_Autonomy", 0.14, "char_siona", "p2Prescience_Humility", -0.05),
                eff_tension_nudge("char_atreides", "Tyranny_Scattering", 0.14, "char_atreides", "Prescience_Humility", -0.05),
                eff_nudge("char_siona", "Bene_Gesserit_Autonomy", 0.12),
                eff_coupled_nudge("char_siona", "p2Prescience_Humility", -0.14, "char_atreides", "Tyranny_Scattering", -0.04),
                eff_nudge("char_duncan", "pBene_Gesserit_Autonomy", 0.10),
                eff_nudge("char_atreides", "p2Prescience_Humility", -0.10),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_3_r1",
            text=(
                "Your crystal archive beneath Dar-es-Balat sleeps untouched through fifteen "
                "centuries until a chastened Bene Gesserit scholar unseals your honest confession—at "
                "last freeing the Sisterhood from its ancient hunger to breed messiahs."
            ),
            consequence_id="page_secret_dar_es_balat_archive",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Golden_Path", 0.95),
                    ("char_moneo", "p2Golden_Path", 1.20),
                    ("char_atreides", "Tyranny_Scattering", 0.50),
                ],
                bias=-0.72,
                abs_term=("char_atreides", "Prescience_Humility", -0.60),
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Golden_Path", 0.15, "char_moneo", "p2Golden_Path", 0.05),
                eff_tension_nudge("char_atreides", "Tyranny_Scattering", 0.12, "char_atreides", "Prescience_Humility", -0.05),
                eff_nudge("char_jessica", "Golden_Path", 0.12),
                eff_coupled_nudge("char_moneo", "p2Golden_Path", 0.14, "char_atreides", "Golden_Path", 0.04),
                eff_nudge("char_jessica", "pGolden_Path", 0.12),
                eff_nudge("char_atreides", "p2Golden_Path", 0.10),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_3_r2",
            text=(
                "Beneath four millennia of prophecy ran one quiet Zensunni thread untouched by "
                "fanaticism or possession. As no-ships scatter from reborn sands, small desert "
                "brotherhoods carry water-discipline and mortal humility beneath a thousand skies."
            ),
            consequence_id="page_secret_zensunni_wanderer",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Fremen_Empire", 0.85),
                    ("char_atreides", "Jihad_Restraint", -0.90),
                    ("char_atreides", "Ancestral_Self", 0.70),
                ],
                bias=-1.08,
                abs_term=("char_atreides", "Prescience_Humility", -0.45),
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Fremen_Empire", 0.14, "char_stilgar", "pFremen_Empire", 0.05),
                eff_tension_nudge("char_atreides", "Jihad_Restraint", -0.15, "char_atreides", "Ancestral_Self", -0.05),
                eff_nudge("char_atreides", "Ancestral_Self", 0.14),
                eff_coupled_nudge("char_stilgar", "pFremen_Empire", 0.12, "char_atreides", "Fremen_Empire", 0.04),
                eff_nudge("char_hwi", "p2Ancestral_Self", 0.12),
                eff_nudge("char_atreides", "pJihad_Restraint", -0.10),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
        make_reaction(
            rxn_id=f"opt_{enc_id}_3_r3",
            text=(
                "Though the sharp edge of your prescient legacy still hums across the canyon, "
                "your dying will tips the balance cleanly into wild exodus—launching billions "
                "carrying Siona's shadow past every empire's reach forever."
            ),
            consequence_id="page_end_the_scattering",
            desirability_script=des_linear(
                [
                    ("char_atreides", "Golden_Path", 0.80),
                    ("char_atreides", "Tyranny_Scattering", 0.80),
                    ("char_siona", "pTyranny_Scattering", 0.35),
                ],
                bias=-1.02,
                abs_term=("char_atreides", "Prescience_Humility", 0.55),
            ),
            after_effects=[
                eff_coupled_nudge("char_atreides", "Golden_Path", 0.13, "char_siona", "pTyranny_Scattering", 0.05),
                eff_tension_nudge("char_atreides", "Tyranny_Scattering", 0.14, "char_atreides", "Prescience_Humility", 0.05),
                eff_nudge("char_siona", "Tyranny_Scattering", 0.12),
                eff_coupled_nudge("char_siona", "pTyranny_Scattering", 0.12, "char_atreides", "Tyranny_Scattering", 0.04),
                eff_nudge("char_duncan", "p2Tyranny_Scattering", 0.10),
                eff_nudge("char_atreides", "pGolden_Path", 0.09),
            ],
            activate_spools=["spool_endings"],
            deactivate_spools=["spool_b4_act3_climax"],
        ),
    ]

    options = [
        make_option(
            opt_id=f"opt_{enc_id}_0",
            text="Release the sandtrout into the Sareer and shatter Leto's Peace into the Great Scattering.",
            reactions=opt0_rxns,
            visibility_script=True,
            performability_script=True,
            secret=False,
        ),
        make_option(
            opt_id=f"opt_{enc_id}_1",
            text="Cling to the Throne, the Church of the Divided God, or the mortal tenderness of Hwi Noree.",
            reactions=opt1_rxns,
            visibility_script=True,
            performability_script=True,
            secret=False,
        ),
        make_option(
            opt_id=f"opt_{enc_id}_2",
            text="Confront the industrial shadows of Ix, the Tleilaxu tanks, and the coming Typhoon Struggle.",
            reactions=opt2_rxns,
            visibility_script=opt2_vis,
            performability_script=opt2_perf,
            secret=False,
        ),
        make_option(
            opt_id=f"opt_{enc_id}_3",
            text="Step into the unwritten horizon of Dar-es-Balat, the Zensunni Third Way, and Count Fenring's blind spot.",
            reactions=opt3_rxns,
            visibility_script=opt3_vis,
            performability_script=opt3_perf,
            secret=True,
        ),
    ]

    return make_encounter(
        enc_id=enc_id,
        title="The Golden Path Reckoning",
        text=prose,
        connected_spools=["spool_b4_act3_climax"],
        options=options,
        creation_index=creation_index,
        earliest_turn=0,
        latest_turn=999,
        acceptability_script=enc_acc,
        desirability_script=enc_des,
        graph_x=4720,
        graph_y=0,
    )


def build_book4(start_index: int) -> List[Dict[str, Any]]:
    """Compile all 32 encounters of Book IV: God Emperor of Dune in exact spool order."""
    scenes = list(PART1_SCENES) + list(PART2_SCENES)
    assert len(scenes) == 31, f"Expected 31 standard Book IV scenes, got {len(scenes)}"

    compiled: List[Dict[str, Any]] = []
    for offset, spec in enumerate(scenes):
        compiled.append(
            build_authored_encounter(
                enc_id=spec["enc_id"],
                title=spec["title"],
                prose=spec["prose"],
                creation_index=start_index + offset,
                primary_axis=spec["primary_axis"],
                secondary_axis=spec["secondary_axis"],
                focal_npc=spec["focal_npc"],
                ally_npc=spec["ally_npc"],
                options_spec=spec["options"],
                earliest_turn=spec.get("earliest_turn", 0),
                latest_turn=spec.get("latest_turn", 999),
                is_opening=False,
                graph_x=spec.get("graph_x", 3500 + offset * 40),
                graph_y=spec.get("graph_y", 0),
            )
        )

    compiled.append(_build_golden_path_reckoning(start_index + len(scenes)))
    return compiled
