#!/usr/bin/env python3
"""SweepWeave 0.1.9 Script & Storyworld DSL for The Golden Path: Chronicles of Dune.

Guarantees cross-runtime compatibility across:
  - sweepweave_validator.py
  - gemini-skills/scripts/preflight_first_pass.py
  - codex-skills/storyworld-building/scripts/storyworld_quality_gate.py
  - codex-skills/storyworld-building/scripts/monte_carlo_rehearsal.py
  - storyworlds/tools/monte_carlo_spool.py
  - storyworld_reader.html
  - storyworlds/top20_visual_suite/sweepweave_engine.mjs
  - SweepWeave 0.1.9 Godot runtime

Uses strictly the universal operator subset:
  Nudge, Addition, Multiplication, Absolute Value,
  Arithmetic Comparator (full English subtypes), And, Or,
  Bounded Number Pointer, Bounded Number Constant, String Constant, boolean true/false.
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple, Union

TIMESTAMP = 1798500000.0

# ---------------------------------------------------------------------------
# Primitive Script Constructors
# ---------------------------------------------------------------------------

def str_const(text: str) -> Dict[str, Any]:
    return {
        "pointer_type": "String Constant",
        "script_element_type": "Pointer",
        "value": str(text),
    }


def num_const(value: float) -> Dict[str, Any]:
    return {
        "pointer_type": "Bounded Number Constant",
        "script_element_type": "Pointer",
        "value": round(float(value), 4),
    }


def bptr(character: str, prop: str, coefficient: float = 1.0) -> Dict[str, Any]:
    return {
        "pointer_type": "Bounded Number Pointer",
        "script_element_type": "Pointer",
        "character": character,
        "keyring": [prop],
        "coefficient": round(float(coefficient), 4),
    }


def op_add(*operands: Any) -> Dict[str, Any]:
    return {
        "operator_type": "Addition",
        "script_element_type": "Operator",
        "operands": list(operands),
    }


def op_mul(*operands: Any) -> Dict[str, Any]:
    return {
        "operator_type": "Multiplication",
        "script_element_type": "Operator",
        "operands": list(operands),
    }


def op_abs(operand: Any) -> Dict[str, Any]:
    return {
        "operator_type": "Absolute Value",
        "script_element_type": "Operator",
        "operands": [operand],
    }


def op_nudge(target_ptr: Dict[str, Any], delta_expr: Any) -> Dict[str, Any]:
    return {
        "operator_type": "Nudge",
        "script_element_type": "Operator",
        "operands": [target_ptr, delta_expr],
    }


def op_cmp(subtype: str, left: Any, right: Any) -> Dict[str, Any]:
    """Use full English operator_subtype for 100% compatibility across all runtimes."""
    aliases = {
        "GTE": "Greater Than or Equal To",
        "LTE": "Less Than or Equal To",
        "GT": "Greater Than",
        "LT": "Less Than",
        "EQ": "Equal To",
        "NEQ": "Not Equal To",
        "Greater Than or Equal To": "Greater Than or Equal To",
        "Less Than or Equal To": "Less Than or Equal To",
        "Greater Than": "Greater Than",
        "Less Than": "Less Than",
        "Equal To": "Equal To",
        "Not Equal To": "Not Equal To",
    }
    full = aliases[subtype]
    return {
        "operator_type": "Arithmetic Comparator",
        "script_element_type": "Operator",
        "operator_subtype": full,
        "operands": [left, right],
    }


def op_and(*operands: Any) -> Dict[str, Any]:
    return {
        "operator_type": "And",
        "script_element_type": "Operator",
        "operands": list(operands),
    }


def op_or(*operands: Any) -> Dict[str, Any]:
    return {
        "operator_type": "Or",
        "script_element_type": "Operator",
        "operands": list(operands),
    }


# ---------------------------------------------------------------------------
# High-Level Semantic Effect & Formula Builders
# ---------------------------------------------------------------------------

def eff_nudge(char: str, prop: str, delta: float) -> Dict[str, Any]:
    """Simple asymptotic nudge of (char, prop) by constant delta."""
    ptr = bptr(char, prop, 1.0)
    return {
        "effect_type": "Bounded Number Effect",
        "Set": ptr,
        "to": op_nudge(ptr, num_const(delta)),
    }


def eff_coupled_nudge(
    char: str,
    prop: str,
    base_delta: float,
    mod_char: str,
    mod_prop: str,
    mod_weight: float = 0.06,
) -> Dict[str, Any]:
    """State-modulated nudge: delta = base_delta + mod_weight * state(mod_char, mod_prop).

    Models psychological momentum, prescient lock-in, or epistemic resistance
    while giving rich effect operator variety (Nudge + Addition + Multiplication).
    """
    ptr = bptr(char, prop, 1.0)
    delta_expr = op_add(
        num_const(base_delta),
        op_mul(bptr(mod_char, mod_prop, 1.0), num_const(mod_weight)),
    )
    return {
        "effect_type": "Bounded Number Effect",
        "Set": ptr,
        "to": op_nudge(ptr, delta_expr),
    }


def eff_tension_nudge(
    char: str,
    prop: str,
    base_delta: float,
    tension_char: str,
    tension_prop: str,
    tension_weight: float = 0.05,
) -> Dict[str, Any]:
    """Intensity-modulated nudge using Absolute Value: base_delta + tension_weight * |tension|."""
    ptr = bptr(char, prop, 1.0)
    delta_expr = op_add(
        num_const(base_delta),
        op_mul(op_abs(bptr(tension_char, tension_prop, 1.0)), num_const(tension_weight)),
    )
    return {
        "effect_type": "Bounded Number Effect",
        "Set": ptr,
        "to": op_nudge(ptr, delta_expr),
    }


def des_linear(
    terms: Sequence[Tuple[str, str, float]],
    bias: float = 0.0,
    abs_term: Optional[Tuple[str, str, float]] = None,
) -> Dict[str, Any]:
    """Build a multi-variable non-constant desirability script with rich operator variety.

    Each term is (char, prop, weight). Optional abs_term=(char, prop, weight) adds
    weight * |char.prop| for equilibrium/extremity sensitivity.
    """
    ops: List[Any] = []
    for ch, pr, w in terms:
        ops.append(op_mul(bptr(ch, pr, 1.0), num_const(w)))
    if abs_term is not None:
        ch, pr, w = abs_term
        ops.append(op_mul(op_abs(bptr(ch, pr, 1.0)), num_const(w)))
    if abs(bias) > 1e-9 or not ops:
        ops.append(num_const(bias))
    if len(ops) == 1:
        return ops[0]
    return op_add(*ops)


def des_product_resonance(
    c1: str,
    p1: str,
    c2: str,
    p2: str,
    scale: float = 0.85,
    bias: float = 0.0,
    extra: Optional[Tuple[str, str, float]] = None,
) -> Dict[str, Any]:
    """Interaction desirability: scale * (c1.p1 * c2.p2) + extra + bias.

    Captures genuine nonlinear agreement/divergence between actual traits and p/p2 beliefs.
    """
    ops: List[Any] = [
        op_mul(bptr(c1, p1, 1.0), bptr(c2, p2, 1.0), num_const(scale)),
    ]
    if extra is not None:
        ops.append(op_mul(bptr(extra[0], extra[1], 1.0), num_const(extra[2])))
    if abs(bias) > 1e-9:
        ops.append(num_const(bias))
    return op_add(*ops) if len(ops) > 1 else ops[0]


def gate_or_sum(
    c1: str,
    p1: str,
    t1: float,
    c2: str,
    p2: str,
    t2: float,
    cmp1: str = "GTE",
    cmp2: str = "GTE",
) -> Dict[str, Any]:
    """Generous multi-operator boolean gate (3+ ops): (c1.p1 cmp1 t1) OR (c2.p2 cmp2 t2)."""
    return op_or(
        op_cmp(cmp1, bptr(c1, p1, 1.0), num_const(t1)),
        op_cmp(cmp2, bptr(c2, p2, 1.0), num_const(t2)),
    )


def gate_and_sum(
    c1: str,
    p1: str,
    t1: float,
    c2: str,
    p2: str,
    t2: float,
    cmp1: str = "GTE",
    cmp2: str = "GTE",
) -> Dict[str, Any]:
    """Dual-condition boolean gate (3+ ops): (c1.p1 cmp1 t1) AND (c2.p2 cmp2 t2)."""
    return op_and(
        op_cmp(cmp1, bptr(c1, p1, 1.0), num_const(t1)),
        op_cmp(cmp2, bptr(c2, p2, 1.0), num_const(t2)),
    )


def gate_weighted_threshold(
    terms: Sequence[Tuple[str, str, float]],
    threshold: float,
    cmp_op: str = "GTE",
) -> Dict[str, Any]:
    """Weighted linear combination gate (3-4 ops): sum(w_i * ptr_i) cmp threshold."""
    expr = des_linear(terms, bias=0.0)
    return op_cmp(cmp_op, expr, num_const(threshold))


def gate_equilibrium(
    c1: str,
    p1: str,
    max_abs: float,
    c2: str,
    p2: str,
    min_val: float,
) -> Dict[str, Any]:
    """Precision/equilibrium gate using Absolute Value (4 ops): |c1.p1| <= max_abs AND c2.p2 >= min_val."""
    return op_and(
        op_cmp("LTE", op_abs(bptr(c1, p1, 1.0)), num_const(max_abs)),
        op_cmp("GTE", bptr(c2, p2, 1.0), num_const(min_val)),
    )


# ---------------------------------------------------------------------------
# Encounter / Option / Reaction Assembly
# ---------------------------------------------------------------------------

def make_reaction(
    rxn_id: str,
    text: str,
    consequence_id: str,
    desirability_script: Any,
    after_effects: List[Dict[str, Any]],
    activate_spools: Optional[List[str]] = None,
    deactivate_spools: Optional[List[str]] = None,
) -> Dict[str, Any]:
    rxn: Dict[str, Any] = {
        "id": rxn_id,
        "graph_offset_x": 0,
        "graph_offset_y": 0,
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


def make_option(
    opt_id: str,
    text: str,
    reactions: List[Dict[str, Any]],
    visibility_script: Any = True,
    performability_script: Any = True,
    secret: bool = False,
) -> Dict[str, Any]:
    opt: Dict[str, Any] = {
        "id": opt_id,
        "graph_offset_x": 0,
        "graph_offset_y": 0,
        "text_script": str_const(text),
        "visibility_script": visibility_script,
        "performability_script": performability_script,
        "reactions": reactions,
    }
    if secret:
        opt["secret"] = True
    return opt


def make_encounter(
    enc_id: str,
    title: str,
    text: str,
    connected_spools: List[str],
    options: List[Dict[str, Any]],
    creation_index: int,
    earliest_turn: int = 0,
    latest_turn: int = 999,
    acceptability_script: Any = True,
    desirability_script: Any = None,
    graph_x: int = 0,
    graph_y: int = 0,
) -> Dict[str, Any]:
    if desirability_script is None:
        desirability_script = num_const(0.0)
    text_obj = str_const(text)
    return {
        "id": enc_id,
        "title": title,
        "text_script": text_obj,
        "prompt_script": dict(text_obj),
        "acceptability_script": acceptability_script,
        "desirability_script": desirability_script,
        "earliest_turn": earliest_turn,
        "latest_turn": latest_turn,
        "creation_index": creation_index,
        "creation_time": TIMESTAMP,
        "modified_time": TIMESTAMP,
        "graph_position_x": graph_x,
        "graph_position_y": graph_y,
        "connected_spools": list(connected_spools),
        "options": options,
    }
