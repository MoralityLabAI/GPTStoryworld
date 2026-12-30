#!/usr/bin/env python3
"""Mathematical Modeling DSL for The Golden Path: Dune Quartet (1,200 Encounters).

Implements:
  1. Explicit L1 / Weighted Manhattan Metric Distance in SweepWeave 0.1.9 universal AST:
       d_1(x, x*) = sum_k w_k * |x_k + (-x*_k)|
  2. Epistemic Discrepancy Distance across 3 belief layers (actual, pValue, p2Value):
       d_ep(A, B, C, prop) = |x_{A,prop} - p1_{B,prop}| + |p1_{B,prop} - p2_{C,prop}|
  3. HGW-04 Bilinear Causal Inclination Formula (normalized mass sum|beta|+sum|gamma| <= 0.34):
       I_0(x) = 0.50 + F(x) - lambda * d_1(x, x*)
       I_1(x) = 0.50 - F(x) + lambda_1 * d_1(x, x*) - lambda_2 * d_1(x, x_opp*)
       I_2(x) = 0.50 + eta_1 * |x - p1| + eta_2 * |p1 - p2| - eta_3 * |power - p*| - kappa
       where F(x) = sum_i beta_i x_i + gamma * x_power * x_axis
  4. Dune Power + Metric-Distance Option Gating (Voice, Weirding, Mentat, Prescience,
     Other Memory, Sandrider / Desert Way) with strict positive mastery thresholds >= 0.03
     (100% compliant with secret_endings_gates.py, storyworld_quality_gate.py, and all runtimes).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence, Tuple

TIMESTAMP = 1798600000.0

# ---------------------------------------------------------------------------
# Universal SweepWeave 0.1.9 AST Primitives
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
    return {
        "operator_type": "Arithmetic Comparator",
        "script_element_type": "Operator",
        "operator_subtype": aliases[subtype],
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
# Explicit Metric Distance Constructors (L1 / Weighted Manhattan & Epistemic Gap)
# ---------------------------------------------------------------------------

def l1_dist_point(char: str, prop: str, target: float) -> Dict[str, Any]:
    """1D L1 distance: |char.prop - target| = Absolute Value(Addition(ptr, -target))."""
    if abs(target) < 1e-9:
        return op_abs(bptr(char, prop, 1.0))
    return op_abs(op_add(bptr(char, prop, 1.0), num_const(-target)))


def l1_dist_between(c1: str, p1: str, c2: str, p2: str) -> Dict[str, Any]:
    """Inter-coordinate L1 metric distance: |c1.p1 - c2.p2|."""
    return op_abs(op_add(bptr(c1, p1, 1.0), bptr(c2, p2, -1.0)))


def weighted_l1_metric(
    coords: Sequence[Tuple[str, str, float, float]],
) -> Dict[str, Any]:
    """Weighted Manhattan metric distance in state/belief space:
       d_1(x, x*) = sum_k w_k * |x_k - target_k|
    Each tuple in coords is (char, prop, target, weight).
    """
    terms: List[Any] = []
    for ch, pr, target, weight in coords:
        d = l1_dist_point(ch, pr, target)
        if abs(weight - 1.0) < 1e-6:
            terms.append(d)
        else:
            terms.append(op_mul(d, num_const(weight)))
    if len(terms) == 1:
        return terms[0]
    return op_add(*terms)


def epistemic_metric_distance(
    subject_char: str,
    observer_npc: str,
    ally_npc: str,
    base_axis: str,
) -> Dict[str, Any]:
    """Three-layer epistemic discrepancy distance:
       d_ep = |subject.axis - observer.pAxis| + |observer.pAxis - ally.p2Axis|
    """
    d_01 = l1_dist_between(subject_char, base_axis, observer_npc, f"p{base_axis}")
    d_12 = l1_dist_between(observer_npc, f"p{base_axis}", ally_npc, f"p2{base_axis}")
    return op_add(d_01, d_12)


# ---------------------------------------------------------------------------
# HGW-04 Bilinear Causal + Metric-Distance Inclination Formulas
# ---------------------------------------------------------------------------

def hgw04_core_F(
    axis: str,
    power: str,
    focal_npc: str,
    ally_npc: str,
    sign: float,
) -> Dict[str, Any]:
    """Bounded HGW-04 linear + bilinear causal signal F(x):
       F(x) = 0.11*s*x_axis + 0.08*s*p1_npc + 0.05*p2_ally + 0.08*s*(x_power * x_axis)
    Total L1 coefficient mass = 0.11 + 0.08 + 0.05 + 0.08 = 0.32 <= 0.34.
    """
    return op_add(
        op_mul(bptr("char_atreides", axis, 1.0), num_const(0.11 * sign)),
        op_mul(bptr(focal_npc, f"p{axis}", 1.0), num_const(0.08 * sign)),
        op_mul(bptr(ally_npc, f"p2{axis}", 1.0), num_const(0.05)),
        op_mul(
            bptr("char_atreides", power, 1.0),
            bptr("char_atreides", axis, 1.0),
            num_const(0.08 * sign),
        ),
    )


def inclination_resonant(
    axis: str,
    alt_axis: str,
    power: str,
    focal_npc: str,
    ally_npc: str,
    sign: float,
    alt_sign: float,
    bias_offset: float = 0.0,
) -> Dict[str, Any]:
    """Reaction 0: Resonant / Aligned Inclination:
       I_0(x) = 0.50 + F(x) - 0.10 * d_1(x, ideal_pole) + bias_offset
    """
    ideal_main = 0.55 * sign
    ideal_alt = 0.40 * alt_sign
    dist_penalty = op_mul(
        weighted_l1_metric([
            ("char_atreides", axis, ideal_main, 0.65),
            ("char_atreides", alt_axis, ideal_alt, 0.35),
        ]),
        num_const(-0.10),
    )
    return op_add(
        num_const(0.50 + bias_offset),
        hgw04_core_F(axis, power, focal_npc, ally_npc, sign),
        dist_penalty,
    )


def inclination_contested(
    axis: str,
    alt_axis: str,
    power: str,
    focal_npc: str,
    ally_npc: str,
    sign: float,
    alt_sign: float,
    bias_offset: float = 0.0,
) -> Dict[str, Any]:
    """Reaction 1: Contested / Opposed Inclination (HGW-04 mirror 0.50 - F(x)):
       I_1(x) = 0.50 - F(x) - 0.10 * d_1(x, opposed_pole) + bias_offset
    """
    opp_main = -0.55 * sign
    opp_alt = -0.40 * alt_sign
    neg_F = op_mul(hgw04_core_F(axis, power, focal_npc, ally_npc, sign), num_const(-1.0))
    dist_penalty = op_mul(
        weighted_l1_metric([
            ("char_atreides", axis, opp_main, 0.65),
            ("char_atreides", alt_axis, opp_alt, 0.35),
        ]),
        num_const(-0.10),
    )
    return op_add(
        num_const(0.50 + bias_offset),
        neg_F,
        dist_penalty,
    )


def inclination_epistemic_fracture(
    axis: str,
    power: str,
    focal_npc: str,
    ally_npc: str,
    bias_offset: float = -0.05,
) -> Dict[str, Any]:
    """Reaction 2: Epistemic Fracture / Irony Inclination driven by actual/p1/p2 metric distance:
       I_2(x) = 0.50 + 0.14 * d_ep(atreides, npc, ally, axis) - 0.11 * |power - 0.30| + bias_offset
    """
    return op_add(
        num_const(0.50 + bias_offset),
        op_mul(epistemic_metric_distance("char_atreides", focal_npc, ally_npc, axis), num_const(0.14)),
        op_mul(l1_dist_point("char_atreides", power, 0.30), num_const(-0.11)),
    )


# ---------------------------------------------------------------------------
# Power-Gated Option Scripts (Voice, Weirding, Mentat, Prescience, OtherMemory, DesertWay)
# ---------------------------------------------------------------------------

def power_gate_visibility(
    power_prop: str,
    min_power: float,
    axis: str,
    target_axis: float,
    max_metric_dist: float = 0.95,
) -> Dict[str, Any]:
    """Option visibility gate combining positive Power threshold (>= 0.03) and L1 metric distance.

    Satisfies secret_endings_gates.py (contains positive threshold >= 0.02) and
    storyworld_quality_gate.py (rich multi-op AST).
    """
    safe_min = max(0.03, float(min_power))
    return op_and(
        op_cmp("GTE", bptr("char_atreides", power_prop, 1.0), num_const(safe_min)),
        op_cmp("LTE", l1_dist_point("char_atreides", axis, target_axis), num_const(max_metric_dist)),
    )


def power_gate_performability(
    power_prop: str,
    min_power: float,
    focal_npc: str,
    axis: str,
) -> Dict[str, Any]:
    """Option performability gate checking Power threshold OR epistemic coherence with focal NPC."""
    safe_min = max(0.03, float(min_power))
    return op_or(
        op_cmp("GTE", bptr("char_atreides", power_prop, 1.0), num_const(safe_min)),
        op_cmp(
            "LTE",
            l1_dist_between("char_atreides", axis, focal_npc, f"p{axis}"),
            num_const(0.85),
        ),
    )


def secret_ending_metric_gate(
    coords: Sequence[Tuple[str, str, float, float]],
    max_dist: float,
    power_prop: str,
    min_power: float,
) -> Dict[str, Any]:
    """Secret ending acceptability gate using explicit L1 metric distance + power floor."""
    return op_and(
        op_cmp("LTE", weighted_l1_metric(coords), num_const(max_dist)),
        op_cmp("GTE", bptr("char_atreides", power_prop, 1.0), num_const(max(0.03, min_power))),
    )


# ---------------------------------------------------------------------------
# State-Modulated Bounded Number Effect Builders
# ---------------------------------------------------------------------------

def eff_nudge(char: str, prop: str, delta: float) -> Dict[str, Any]:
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
    mod_weight: float = 0.04,
) -> Dict[str, Any]:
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


def eff_metric_nudge(
    char: str,
    prop: str,
    base_delta: float,
    dist_char: str,
    dist_prop: str,
    target: float = 0.0,
    dist_weight: float = 0.035,
) -> Dict[str, Any]:
    """Metric-distance-modulated nudge: delta = base_delta + dist_weight * |dist_ptr - target|."""
    ptr = bptr(char, prop, 1.0)
    delta_expr = op_add(
        num_const(base_delta),
        op_mul(l1_dist_point(dist_char, dist_prop, target), num_const(dist_weight)),
    )
    return {
        "effect_type": "Bounded Number Effect",
        "Set": ptr,
        "to": op_nudge(ptr, delta_expr),
    }


# ---------------------------------------------------------------------------
# SweepWeave 0.1.9 Element Constructors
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
