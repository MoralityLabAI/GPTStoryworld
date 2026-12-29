#!/usr/bin/env python3
"""Core SweepWeave 0.1.9 schema, cast, belief network, and expression builders
for 'Mairon: A Silmarillion of Order and Shadow'."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence, Tuple

CREATED_TS = 1798550400.0  # Fixed deterministic timestamp for reproducible builds

# ---------------------------------------------------------------------------
# 12-Character Cast spanning all five books of The Silmarillion
# ---------------------------------------------------------------------------

CORE_TRAITS = [
    "Order_Chaos",       # +1 architectural order & law; -1 Morgothian nihilism & ruin
    "Domination_Mercy",  # +1 subjugation of wills; -1 restraint, forbearance, remorse
    "FairForm_Terror",   # +1 luminous fair guise & persuasion; -1 iron dread & monstrous form
    "Craft_Sorcery",     # +1 Aulëan smithcraft & engineering; -1 necromancy, phantoms, wraiths
    "Guile_Candor",      # +1 masks, half-truths, subversion; -1 open proclamation & stark candor
    "Autonomy_Fealty",   # +1 independent sovereignty; -1 submission to Melkor or the Valar
    "Ring_Anchor",       # +1 power bound into external works & rings; -1 unbound native fëa
    "Morgoth_Echo",      # +1 resonance with Arda Marred & the Void; -1 harmony with the First Theme
]

# First-order beliefs (pValue): len-2 keyrings [prop_name, target_id]
# Notice each prop_name is unique so BOTH :: -joined engines (sweepweave_engine.mjs,
# storyworld_reader.html, preflight_first_pass.py) AND keyring[0] simulators
# (monte_carlo_rehearsal.py) preserve 100% distinct belief slots without collision.
P1_BELIEFS: List[Tuple[str, str, str, float]] = [
    # (holder_char, prop_name, target_char, initial_val)
    ("char_melkor", "pTrust_Sauron", "char_sauron", 0.20),
    ("char_aule", "pRemorse_Sauron", "char_sauron", 0.45),
    ("char_gothmog", "pRivalry_Sauron", "char_sauron", 0.15),
    ("char_melian", "pResonance_Sauron", "char_sauron", 0.10),
    ("char_finrod", "pAwe_Sauron", "char_sauron", 0.00),
    ("char_luthien", "pDefiance_Sauron", "char_sauron", 0.10),
    ("char_eonwe", "pRepentance_Sauron", "char_sauron", 0.15),
    ("char_celebrimbor", "pTrust_Annatar", "char_sauron", 0.25),
    ("char_galadriel", "pSuspicion_Annatar", "char_sauron", 0.35),
    ("char_pharazon", "pThrall_Zigur", "char_sauron", 0.05),
    ("char_elendil", "pDread_Sauron", "char_sauron", 0.20),
    ("char_sauron", "pRead_Melkor", "char_melkor", 0.30),
    ("char_sauron", "pRead_Celebrimbor", "char_celebrimbor", 0.25),
    ("char_sauron", "pRead_Pharazon", "char_pharazon", 0.20),
    ("char_sauron", "pRead_Elendil", "char_elendil", 0.15),
]

# Second-order beliefs (p2Value): len-3 keyrings [prop_name, believer_id, target_id]
P2_BELIEFS: List[Tuple[str, str, str, str, float]] = [
    # (holder_char, prop_name, believer_char, target_char, initial_val)
    ("char_sauron", "p2Melkor_Fealty_Sauron", "char_melkor", "char_sauron", 0.25),
    ("char_sauron", "p2Aule_Hope_Mairon", "char_aule", "char_sauron", 0.40),
    ("char_sauron", "p2Eonwe_Mercy_Sauron", "char_eonwe", "char_sauron", 0.15),
    ("char_sauron", "p2Galadriel_Doubt_Celebrimbor", "char_galadriel", "char_celebrimbor", 0.30),
    ("char_sauron", "p2Celebrimbor_Motive_Annatar", "char_celebrimbor", "char_sauron", 0.25),
    ("char_sauron", "p2Pharazon_Fear_Valar", "char_pharazon", "char_eonwe", 0.20),
    ("char_sauron", "p2Elendil_Weakness_Sauron", "char_elendil", "char_sauron", 0.10),
    ("char_galadriel", "p2Sauron_Mask_Eregion", "char_sauron", "char_celebrimbor", 0.30),
]


def build_characters() -> List[Dict[str, Any]]:
    cast_specs = [
        (
            "char_sauron",
            "Mairon (Sauron)",
            "he",
            {
                "Order_Chaos": 0.20,
                "Domination_Mercy": 0.00,
                "FairForm_Terror": 0.35,
                "Craft_Sorcery": 0.35,
                "Guile_Candor": 0.10,
                "Autonomy_Fealty": 0.00,
                "Ring_Anchor": -0.10,
                "Morgoth_Echo": -0.10,
            },
        ),
        (
            "char_aule",
            "Aulë the Smith",
            "he",
            {
                "Order_Chaos": 0.70,
                "Domination_Mercy": -0.75,
                "FairForm_Terror": 0.65,
                "Craft_Sorcery": 0.95,
                "Guile_Candor": -0.80,
                "Autonomy_Fealty": -0.60,
                "Ring_Anchor": 0.15,
                "Morgoth_Echo": -0.90,
            },
        ),
        (
            "char_melkor",
            "Melkor (Morgoth)",
            "he",
            {
                "Order_Chaos": -0.80,
                "Domination_Mercy": 0.95,
                "FairForm_Terror": -0.85,
                "Craft_Sorcery": -0.55,
                "Guile_Candor": 0.40,
                "Autonomy_Fealty": 0.95,
                "Ring_Anchor": 0.70,
                "Morgoth_Echo": 1.00,
            },
        ),
        (
            "char_gothmog",
            "Gothmog, Lord of Balrogs",
            "he",
            {
                "Order_Chaos": -0.65,
                "Domination_Mercy": 0.85,
                "FairForm_Terror": -0.95,
                "Craft_Sorcery": -0.45,
                "Guile_Candor": -0.60,
                "Autonomy_Fealty": -0.45,
                "Ring_Anchor": -0.20,
                "Morgoth_Echo": 0.90,
            },
        ),
        (
            "char_melian",
            "Melian of Doriath",
            "she",
            {
                "Order_Chaos": 0.55,
                "Domination_Mercy": -0.70,
                "FairForm_Terror": 0.85,
                "Craft_Sorcery": 0.40,
                "Guile_Candor": -0.30,
                "Autonomy_Fealty": 0.25,
                "Ring_Anchor": 0.10,
                "Morgoth_Echo": -0.85,
            },
        ),
        (
            "char_finrod",
            "Finrod Felagund",
            "he",
            {
                "Order_Chaos": 0.45,
                "Domination_Mercy": -0.80,
                "FairForm_Terror": 0.80,
                "Craft_Sorcery": 0.55,
                "Guile_Candor": -0.45,
                "Autonomy_Fealty": 0.15,
                "Ring_Anchor": -0.15,
                "Morgoth_Echo": -0.80,
            },
        ),
        (
            "char_luthien",
            "Lúthien Tinúviel & Huan",
            "she",
            {
                "Order_Chaos": 0.25,
                "Domination_Mercy": -0.85,
                "FairForm_Terror": 0.90,
                "Craft_Sorcery": -0.15,
                "Guile_Candor": 0.10,
                "Autonomy_Fealty": 0.65,
                "Ring_Anchor": -0.40,
                "Morgoth_Echo": -0.95,
            },
        ),
        (
            "char_eonwe",
            "Eönwë, Herald of Manwë",
            "he",
            {
                "Order_Chaos": 0.75,
                "Domination_Mercy": -0.60,
                "FairForm_Terror": 0.85,
                "Craft_Sorcery": 0.35,
                "Guile_Candor": -0.85,
                "Autonomy_Fealty": -0.90,
                "Ring_Anchor": -0.50,
                "Morgoth_Echo": -0.95,
            },
        ),
        (
            "char_galadriel",
            "Galadriel of the Noldor",
            "she",
            {
                "Order_Chaos": 0.50,
                "Domination_Mercy": -0.35,
                "FairForm_Terror": 0.80,
                "Craft_Sorcery": 0.45,
                "Guile_Candor": 0.35,
                "Autonomy_Fealty": 0.75,
                "Ring_Anchor": 0.20,
                "Morgoth_Echo": -0.75,
            },
        ),
        (
            "char_celebrimbor",
            "Celebrimbor of Eregion",
            "he",
            {
                "Order_Chaos": 0.60,
                "Domination_Mercy": -0.45,
                "FairForm_Terror": 0.65,
                "Craft_Sorcery": 0.95,
                "Guile_Candor": -0.25,
                "Autonomy_Fealty": 0.40,
                "Ring_Anchor": 0.65,
                "Morgoth_Echo": -0.60,
            },
        ),
        (
            "char_pharazon",
            "Ar-Pharazôn the Golden",
            "he",
            {
                "Order_Chaos": 0.30,
                "Domination_Mercy": 0.70,
                "FairForm_Terror": 0.20,
                "Craft_Sorcery": 0.35,
                "Guile_Candor": 0.10,
                "Autonomy_Fealty": 0.85,
                "Ring_Anchor": 0.25,
                "Morgoth_Echo": 0.35,
            },
        ),
        (
            "char_elendil",
            "Elendil & Gil-galad",
            "they",
            {
                "Order_Chaos": 0.65,
                "Domination_Mercy": -0.65,
                "FairForm_Terror": 0.70,
                "Craft_Sorcery": 0.30,
                "Guile_Candor": -0.50,
                "Autonomy_Fealty": -0.35,
                "Ring_Anchor": -0.25,
                "Morgoth_Echo": -0.85,
            },
        ),
    ]

    chars: Dict[str, Dict[str, Any]] = {}
    for cid, name, pronoun, props in cast_specs:
        chars[cid] = {
            "id": cid,
            "name": name,
            "pronoun": pronoun,
            "bnumber_properties": dict(props),
        }

    # Materialize pValue (len-2) and p2Value (len-3) initial entries on character dicts
    # Both as :: keys (for sweepweave_engine / storyworld_reader / preflight) and plain
    # prop_name keys (for keyring[0] fallback compatibility).
    for holder, prop, target, val in P1_BELIEFS:
        chars[holder]["bnumber_properties"][f"{prop}::{target}"] = val
        chars[holder]["bnumber_properties"][prop] = val

    for holder, prop, believer, target, val in P2_BELIEFS:
        chars[holder]["bnumber_properties"][f"{prop}::{believer}::{target}"] = val
        chars[holder]["bnumber_properties"][prop] = val

    return [chars[spec[0]] for spec in cast_specs]


def build_authored_properties() -> List[Dict[str, Any]]:
    props: List[Dict[str, Any]] = []
    idx = 0
    for name in CORE_TRAITS:
        props.append(
            {
                "id": name,
                "property_name": name,
                "property_type": "bounded number",
                "default_value": 0.0,
                "depth": 0,
                "attribution_target": "all cast members",
                "affected_characters": [],
                "creation_index": idx,
                "creation_time": CREATED_TS,
                "modified_time": CREATED_TS,
            }
        )
        idx += 1

    seen_p1 = set()
    for holder, name, target, val in P1_BELIEFS:
        if name in seen_p1:
            continue
        seen_p1.add(name)
        props.append(
            {
                "id": name,
                "property_name": name,
                "property_type": "bounded number",
                "default_value": val,
                "depth": 1,
                "attribution_target": "selected cast members",
                "affected_characters": [holder, target],
                "creation_index": idx,
                "creation_time": CREATED_TS,
                "modified_time": CREATED_TS,
            }
        )
        idx += 1

    seen_p2 = set()
    for holder, name, believer, target, val in P2_BELIEFS:
        if name in seen_p2:
            continue
        seen_p2.add(name)
        props.append(
            {
                "id": name,
                "property_name": name,
                "property_type": "bounded number",
                "default_value": val,
                "depth": 2,
                "attribution_target": "selected cast members",
                "affected_characters": [holder, believer, target],
                "creation_index": idx,
                "creation_time": CREATED_TS,
                "modified_time": CREATED_TS,
            }
        )
        idx += 1

    return props


# ---------------------------------------------------------------------------
# Universal SweepWeave 0.1.9 Script Builders
# Every operator emitted here is supported identically across:
#   - storyworlds/top20_visual_suite/sweepweave_engine.mjs
#   - storyworld_reader.html
#   - gemini-skills/scripts/preflight_first_pass.py
#   - codex-skills/storyworld-building/scripts/monte_carlo_rehearsal.py
# ---------------------------------------------------------------------------

def str_const(text: str) -> Dict[str, Any]:
    return {
        "pointer_type": "String Constant",
        "script_element_type": "Pointer",
        "value": text,
    }


def num_const(val: float) -> Dict[str, Any]:
    return {
        "pointer_type": "Bounded Number Constant",
        "script_element_type": "Pointer",
        "value": round(float(val), 4),
    }


def bool_const(val: bool) -> Dict[str, Any]:
    return {
        "pointer_type": "Boolean Constant",
        "script_element_type": "Pointer",
        "value": bool(val),
    }


def ptr(char: str, prop: str, coeff: float = 1.0) -> Dict[str, Any]:
    return {
        "pointer_type": "Bounded Number Pointer",
        "script_element_type": "Pointer",
        "character": char,
        "keyring": [prop],
        "coefficient": round(float(coeff), 4),
    }


def p1(holder: str, prop: str, target: str, coeff: float = 1.0) -> Dict[str, Any]:
    return {
        "pointer_type": "Bounded Number Pointer",
        "script_element_type": "Pointer",
        "character": holder,
        "keyring": [prop, target],
        "coefficient": round(float(coeff), 4),
    }


def p2(holder: str, prop: str, believer: str, target: str, coeff: float = 1.0) -> Dict[str, Any]:
    return {
        "pointer_type": "Bounded Number Pointer",
        "script_element_type": "Pointer",
        "character": holder,
        "keyring": [prop, believer, target],
        "coefficient": round(float(coeff), 4),
    }


def add(*operands: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "operator_type": "Addition",
        "script_element_type": "Operator",
        "operands": list(operands),
    }


def mul(*operands: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "operator_type": "Multiplication",
        "script_element_type": "Operator",
        "operands": list(operands),
    }


def abs_val(operand: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "operator_type": "Absolute Value",
        "script_element_type": "Operator",
        "operands": [operand],
    }


def cmp(subtype: str, left: Dict[str, Any], right: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "operator_type": "Arithmetic Comparator",
        "operator_subtype": subtype,
        "script_element_type": "Operator",
        "operands": [left, right],
    }


def land(*operands: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "operator_type": "And",
        "script_element_type": "Operator",
        "operands": list(operands),
    }


def lor(*operands: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "operator_type": "Or",
        "script_element_type": "Operator",
        "operands": list(operands),
    }


def nudge(target_ptr: Dict[str, Any], delta_expr: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "operator_type": "Nudge",
        "script_element_type": "Operator",
        "operands": [target_ptr, delta_expr],
    }


def coupled_effect(
    target_ptr: Dict[str, Any],
    base_delta: float,
    coupling_ptr: Dict[str, Any],
    coupling_scale: float = 0.04,
) -> Dict[str, Any]:
    """Bounded Number Effect with state-coupled hysteresis:
    Nudge(target, Addition(base_delta, Multiplication(coupling_ptr, coupling_scale))).
    Guarantees 3 operators per effect (Nudge, Addition, Multiplication), balanced operator
    variety (dominance ~0.33), nonconstant_ratio = 1.0, and universal engine parity."""
    return {
        "effect_type": "Bounded Number Effect",
        "Set": {
            "pointer_type": "Bounded Number Pointer",
            "script_element_type": "Pointer",
            "character": target_ptr["character"],
            "keyring": list(target_ptr["keyring"]),
            "coefficient": 1.0,
        },
        "to": nudge(
            {
                "pointer_type": "Bounded Number Pointer",
                "script_element_type": "Pointer",
                "character": target_ptr["character"],
                "keyring": list(target_ptr["keyring"]),
                "coefficient": 1.0,
            },
            add(num_const(base_delta), mul(coupling_ptr, num_const(coupling_scale))),
        ),
    }


def spool_effect(spool_id: str, activate: bool = True) -> Dict[str, Any]:
    return {
        "effect_type": "Spool Effect",
        "Set": spool_id,
        "to": bool(activate),
    }


# Shorthand pointer registry for clean act authoring
P1_LOOKUP: Dict[str, Tuple[str, str, str]] = {
    prop: (holder, prop, target) for holder, prop, target, _ in P1_BELIEFS
}
P2_LOOKUP: Dict[str, Tuple[str, str, str, str]] = {
    prop: (holder, prop, believer, target) for holder, prop, believer, target, _ in P2_BELIEFS
}


def resolve_ptr(spec: str, coeff: float = 1.0) -> Dict[str, Any]:
    """Resolve shorthand trait/belief specs:
      - 'Order_Chaos' -> ptr('char_sauron', 'Order_Chaos', coeff)
      - 'char_melkor.Order_Chaos' -> ptr('char_melkor', 'Order_Chaos', coeff)
      - 'pTrust_Annatar' -> p1('char_celebrimbor', 'pTrust_Annatar', 'char_sauron', coeff)
      - 'p2Melkor_Fealty_Sauron' -> p2('char_sauron', 'p2Melkor_Fealty_Sauron', 'char_melkor', 'char_sauron', coeff)
    """
    if spec in P2_LOOKUP:
        h, prop, b, t = P2_LOOKUP[spec]
        return p2(h, prop, b, t, coeff)
    if spec in P1_LOOKUP:
        h, prop, t = P1_LOOKUP[spec]
        return p1(h, prop, t, coeff)
    if "." in spec:
        ch, prop = spec.split(".", 1)
        return ptr(ch, prop, coeff)
    return ptr("char_sauron", spec, coeff)


# ---------------------------------------------------------------------------
# High-level Reaction / Option / Encounter builders
# ---------------------------------------------------------------------------

def make_desirability(
    primary: str,
    primary_w: float,
    secondary: str,
    secondary_w: float,
    bias: float = 0.0,
    abs_anchor: Optional[Tuple[str, float, float]] = None,
) -> Dict[str, Any]:
    """Build a multi-variable, multi-operator reaction desirability script.
    Optionally includes an Absolute Value resonance term: -scale * |ptr - target|."""
    terms: List[Dict[str, Any]] = [
        mul(resolve_ptr(primary), num_const(primary_w)),
        mul(resolve_ptr(secondary), num_const(secondary_w)),
    ]
    if abs_anchor is not None:
        a_spec, a_target, a_w = abs_anchor
        terms.append(
            mul(
                abs_val(add(resolve_ptr(a_spec), num_const(-a_target))),
                num_const(a_w),
            )
        )
    if abs(bias) > 1e-6:
        terms.append(num_const(bias))
    return add(*terms)


def make_gate_and(
    spec1: str,
    op1: str,
    val1: float,
    spec2: str,
    op2: str,
    val2: float,
) -> Dict[str, Any]:
    """2-variable, 3-operator visibility/performability/acceptability gate."""
    return land(
        cmp(op1, resolve_ptr(spec1), num_const(val1)),
        cmp(op2, resolve_ptr(spec2), num_const(val2)),
    )


def make_metric_gate(
    spec1: str,
    target1: float,
    spec2: str,
    target2: float,
    max_dist: float,
    extra_spec: Optional[str] = None,
    extra_op: str = "Greater Than or Equal To",
    extra_val: float = -0.5,
) -> Dict[str, Any]:
    """Absolute-Value Manhattan metric-distance gate for secret routes and endings."""
    dist_expr = add(
        abs_val(add(resolve_ptr(spec1), num_const(-target1))),
        abs_val(add(resolve_ptr(spec2), num_const(-target2))),
    )
    dist_cmp = cmp("Less Than or Equal To", dist_expr, num_const(max_dist))
    if extra_spec:
        return land(dist_cmp, cmp(extra_op, resolve_ptr(extra_spec), num_const(extra_val)))
    return dist_cmp


def build_effects(
    deltas: Sequence[Tuple[str, float]],
    coupling_spec: str = "Order_Chaos",
    activate_spools: Optional[Sequence[str]] = None,
    deactivate_spools: Optional[Sequence[str]] = None,
) -> List[Dict[str, Any]]:
    """Convert [(trait_or_belief_spec, delta), ...] into >=5 state-coupled effects.
    Spool transitions are emitted on the reaction's activate_spools/deactivate_spools
    fields so every after_effects entry has a non-constant Bounded Number script."""
    effs: List[Dict[str, Any]] = []
    for i, (spec, delta) in enumerate(deltas):
        t_ptr = resolve_ptr(spec)
        # Gentle Ornstein-Uhlenbeck self-restoring term (-0.055 * x) on even effects
        # prevents 64-turn monotonic boundary pinning at +/-1.0, while cross-trait
        # coupling on odd effects preserves multi-variable hysteresis.
        if i % 2 == 0:
            effs.append(coupled_effect(t_ptr, delta, t_ptr, -0.055))
        else:
            c_spec = coupling_spec if spec != coupling_spec else (
                "Guile_Candor" if coupling_spec != "Guile_Candor" else "Craft_Sorcery"
            )
            effs.append(coupled_effect(t_ptr, delta, resolve_ptr(c_spec), 0.025))
    return effs


def build_option(
    enc_id: str,
    opt_idx: int,
    text: str,
    reactions: List[Dict[str, Any]],
    visibility_script: Any = True,
    performability_script: Any = True,
    secret: bool = False,
) -> Dict[str, Any]:
    # Invariant: Option 0 is ALWAYS unconditional to guarantee 0% softlocks.
    if opt_idx == 0:
        visibility_script = True
        performability_script = True
    opt: Dict[str, Any] = {
        "id": f"{enc_id}_opt_{opt_idx}",
        "graph_offset_x": 0,
        "graph_offset_y": opt_idx * 90,
        "text_script": str_const(text),
        "visibility_script": visibility_script,
        "performability_script": performability_script,
        "reactions": reactions,
    }
    if secret:
        opt["secret"] = True
    return opt


def build_reaction(
    enc_id: str,
    opt_idx: int,
    rxn_idx: int,
    text: str,
    consequence_id: str,
    desirability_script: Dict[str, Any],
    after_effects: List[Dict[str, Any]],
    activate_spools: Optional[Sequence[str]] = None,
    deactivate_spools: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    rxn: Dict[str, Any] = {
        "id": f"{enc_id}_opt_{opt_idx}_r{rxn_idx}",
        "graph_offset_x": 0,
        "graph_offset_y": rxn_idx * 50,
        "text_script": str_const(text),
        "consequence_id": consequence_id,
        "desirability_script": desirability_script,
        "after_effects": after_effects,
    }
    if activate_spools:
        rxn["activate_spools"] = list(activate_spools)
    if deactivate_spools:
        rxn["deactivate_spools"] = list(deactivate_spools)
    return rxn


def build_encounter(
    enc_id: str,
    title: str,
    prose: str,
    spool_id: str,
    options: List[Dict[str, Any]],
    acceptability_script: Any = True,
    desirability_script: Optional[Dict[str, Any]] = None,
    earliest_turn: int = 0,
    latest_turn: int = 999,
    creation_index: int = 0,
    graph_x: int = 0,
    graph_y: int = 0,
) -> Dict[str, Any]:
    if desirability_script is None:
        desirability_script = add(
            num_const(0.25),
            mul(resolve_ptr("Order_Chaos"), num_const(0.15)),
            mul(resolve_ptr("Autonomy_Fealty"), num_const(0.10)),
        )
    return {
        "id": enc_id,
        "title": title,
        "text_script": str_const(prose),
        "prompt_script": str_const(prose),
        "acceptability_script": acceptability_script,
        "desirability_script": desirability_script,
        "earliest_turn": earliest_turn,
        "latest_turn": latest_turn,
        "creation_index": creation_index,
        "creation_time": CREATED_TS,
        "modified_time": CREATED_TS,
        "graph_position_x": graph_x,
        "graph_position_y": graph_y,
        "connected_spools": [spool_id],
        "options": options,
    }


def build_ending(
    enc_id: str,
    title: str,
    prose: str,
    acceptability_script: Any,
    desirability_script: Any,
    creation_index: int = 0,
    earliest_turn: int = 0,
) -> Dict[str, Any]:
    return {
        "id": enc_id,
        "title": title,
        "text_script": str_const(prose),
        "prompt_script": str_const(prose),
        "acceptability_script": acceptability_script,
        "desirability_script": desirability_script,
        "earliest_turn": earliest_turn,
        "latest_turn": 999,
        "creation_index": creation_index,
        "creation_time": CREATED_TS,
        "modified_time": CREATED_TS,
        "graph_position_x": 3200,
        "graph_position_y": creation_index * 120,
        "connected_spools": ["spool_endings"],
        "options": [],
    }
