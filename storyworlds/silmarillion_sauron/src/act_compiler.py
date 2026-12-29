#!/usr/bin/env python3
"""Compiler helpers for turning structured Act specifications into validated
SweepWeave 0.1.9 encounters with full pValue/p2Value coupling and operator variety."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence, Tuple

from schema import (
    abs_val,
    add,
    build_effects,
    build_encounter,
    build_option,
    build_reaction,
    cmp,
    land,
    make_desirability,
    make_gate_and,
    make_metric_gate,
    mul,
    num_const,
    resolve_ptr,
)


def compile_act_specs(
    spool_id: str,
    specs: Sequence[Dict[str, Any]],
    start_creation_index: int = 0,
    act_num: int = 1,
) -> List[Dict[str, Any]]:
    """Compile a list of compact encounter spec dicts into full SweepWeave 0.1.9 encounters.

    Each spec dict contains:
      id: str
      title: str
      prose: str (110-190 words of bespoke Tolkien-cadenced narrative)
      acceptability: optional script dict or True
      desirability: optional script dict
      options: list of 3-4 option dicts:
        text: str
        vis: optional gate script (ignored for opt 0 to guarantee 0% softlocks)
        perf: optional gate script (ignored for opt 0)
        secret: optional bool
        reactions: list of 3 reaction dicts:
          text: str (35-70 words bespoke consequence prose)
          next: str (direct encounter id)
          des: tuple(primary, w1, secondary, w2, bias) or 6-tuple with abs_anchor
          effects: list of 5-6 (spec, delta) tuples
          coupling: str (default 'Order_Chaos')
          activate_spools: optional list[str]
          deactivate_spools: optional list[str]
    """
    encounters: List[Dict[str, Any]] = []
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
                else:
                    if len(des_raw) == 6:
                        p1s, w1, p2s, w2, bias, anchor = des_raw
                        des_script = make_desirability(p1s, w1, p2s, w2, bias, anchor)
                    else:
                        p1s, w1, p2s, w2, bias = des_raw
                        des_script = make_desirability(p1s, w1, p2s, w2, bias)

                act_spools = rspec.get("activate_spools")
                deact_spools = rspec.get("deactivate_spools")
                effs = build_effects(
                    rspec["effects"],
                    coupling_spec=rspec.get("coupling", "Order_Chaos"),
                    activate_spools=act_spools,
                    deactivate_spools=deact_spools,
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
                        activate_spools=act_spools,
                        deactivate_spools=deact_spools,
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

        enc_acc = spec.get("acceptability", True)
        enc_des = spec.get("desirability")
        if enc_des is None:
            # Rich multi-operator encounter desirability grounded in Act themes
            primary_by_act = {
                1: ("Order_Chaos", "Craft_Sorcery"),
                2: ("Autonomy_Fealty", "pTrust_Sauron"),
                3: ("Guile_Candor", "Domination_Mercy"),
                4: ("FairForm_Terror", "pRepentance_Sauron"),
                5: ("Craft_Sorcery", "pTrust_Annatar"),
                6: ("Ring_Anchor", "Order_Chaos"),
                7: ("Guile_Candor", "pThrall_Zigur"),
                8: ("Morgoth_Echo", "pDread_Sauron"),
                9: ("Order_Chaos", "pResonance_Sauron"),
            }
            p_a, p_b = primary_by_act.get(act_num, ("Order_Chaos", "Autonomy_Fealty"))
            enc_des = add(
                num_const(0.30 + (idx % 3) * 0.04),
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
                acceptability_script=enc_acc,
                desirability_script=enc_des,
                earliest_turn=spec.get("earliest_turn", 0),
                latest_turn=spec.get("latest_turn", 999),
                creation_index=c_idx,
                graph_x=(act_num - 1) * 380 + (idx % 3) * 110,
                graph_y=idx * 130,
            )
        )
    return encounters
