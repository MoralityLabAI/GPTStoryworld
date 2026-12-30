#!/usr/bin/env python3
"""Compiler helpers for turning 20-Spool / 300-Encounter specs into validated
SweepWeave 0.1.9 encounters with full 8-variable Depth-0/1/2 belief coupling."""

from __future__ import annotations

from typing import Any, Dict, List, Sequence

from schema import (
    add,
    build_effects,
    build_encounter,
    build_option,
    build_reaction,
    make_desirability,
    mul,
    num_const,
    resolve_ptr,
)

SPOOL_THEME_PAIRS: Dict[int, tuple[str, str]] = {
    1:  ("Order_Chaos", "Craft_Sorcery"),
    2:  ("Guile_Candor", "pAule_Craft"),
    3:  ("Morgoth_Echo", "pMelkor_Fealty"),
    4:  ("Autonomy_Fealty", "pGothmog_Order"),
    5:  ("Craft_Sorcery", "pUngoliant_Anchor"),
    6:  ("Guile_Candor", "pFingolfin_Terror"),
    7:  ("Domination_Mercy", "pThingol_Guile"),
    8:  ("FairForm_Terror", "pFinrod_Craft"),
    9:  ("Morgoth_Echo", "pGlaurung_Autonomy"),
    10: ("Autonomy_Fealty", "pMelian_Fair"),
    11: ("Domination_Mercy", "pEonwe_Echo"),
    12: ("FairForm_Terror", "pGaladriel_Guile"),
    13: ("Craft_Sorcery", "pCelebrimbor_Craft"),
    14: ("Ring_Anchor", "pCelebrimbor_Fair"),
    15: ("Order_Chaos", "pKhamul_Anchor"),
    16: ("Guile_Candor", "pPharazon_Dom"),
    17: ("Guile_Candor", "pAmandil_Guile"),
    18: ("Ring_Anchor", "pElendil_Terror"),
    19: ("Order_Chaos", "pMelian_Order"),
}


def compile_act_specs(
    spool_id: str,
    specs: Sequence[Dict[str, Any]],
    start_creation_index: int = 0,
    act_num: int = 1,
) -> List[Dict[str, Any]]:
    encounters: List[Dict[str, Any]] = []
    p_a, p_b = SPOOL_THEME_PAIRS.get(act_num, ("Order_Chaos", "Autonomy_Fealty"))

    for idx, spec in enumerate(specs):
        enc_id = spec["id"]
        c_idx = start_creation_index + idx
        compiled_opts: List[Dict[str, Any]] = []
        for o_idx, ospec in enumerate(spec["options"]):
            compiled_rxns: List[Dict[str, Any]] = []
            for r_idx, rspec in enumerate(ospec["reactions"]):
                des_raw = rspec["des"]
                if isinstance(des_raw, dict):
                    des_script = des_raw
                elif len(des_raw) == 6:
                    p1s, w1, p2s, w2, bias, anchor = des_raw
                    des_script = make_desirability(p1s, w1, p2s, w2, bias, anchor)
                else:
                    p1s, w1, p2s, w2, bias = des_raw
                    des_script = make_desirability(p1s, w1, p2s, w2, bias)

                effs = build_effects(
                    rspec["effects"],
                    coupling_spec=rspec.get("coupling", "Order_Chaos"),
                )
                compiled_rxns.append(
                    build_reaction(
                        enc_id=enc_id,
                        opt_idx=o_idx,
                        rxn_idx=r_idx,
                        text=rspec["text"],
                        consequence_id=rspec["next"],
                        desirability_script=des_script,
                        after_effects=effs,
                        activate_spools=rspec.get("activate_spools"),
                        deactivate_spools=rspec.get("deactivate_spools"),
                    )
                )

            compiled_opts.append(
                build_option(
                    enc_id=enc_id,
                    opt_idx=o_idx,
                    text=ospec["text"],
                    reactions=compiled_rxns,
                    visibility_script=ospec.get("vis", True),
                    performability_script=ospec.get("perf", True),
                    secret=bool(ospec.get("secret", False)),
                )
            )

        enc_des = spec.get("desirability")
        if enc_des is None:
            enc_des = add(
                num_const(0.28 + (idx % 4) * 0.03),
                mul(resolve_ptr(p_a), num_const(0.18)),
                mul(resolve_ptr(p_b), num_const(0.12)),
            )

        encounters.append(
            build_encounter(
                enc_id=enc_id,
                title=spec["title"],
                prose=spec["prose"],
                spool_id=spool_id,
                options=compiled_opts,
                acceptability_script=spec.get("acceptability", True),
                desirability_script=enc_des,
                earliest_turn=spec.get("earliest_turn", 0),
                latest_turn=spec.get("latest_turn", 999),
                creation_index=c_idx,
                graph_x=(act_num - 1) * 340 + (idx % 3) * 100,
                graph_y=idx * 120,
            )
        )
    return encounters
