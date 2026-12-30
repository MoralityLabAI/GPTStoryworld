#!/usr/bin/env python3
"""Core SweepWeave 0.1.9 schema for the 300-Encounter Edition of
'Mairon: A Silmarillion of Order and Shadow'.

Exact architectural invariants:
  - 20 Spools (18 chronological Silmarillion Acts + 1 Secret Crucibles spool + 1 Endings spool)
  - 300 Encounters (276 chronological + 12 Secret Crucibles + 12 Terminal Endings)
  - 20 Characters spanning all five books of The Silmarillion
  - 12 Terminal Endings (9 major + 2 Absolute Value secret + 1 universal fallback)
  - 8 Authored Variables (depth: 2), powering Depth-0 traits, Depth-1 pValues, and Depth-2 p2Values
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence, Tuple

CREATED_TS = 1798550400.0

# ---------------------------------------------------------------------------
# EXACTLY 8 AUTHORED VARIABLES (depth: 2)
# Every Depth-0 trait, Depth-1 pValue ([var, target]), and Depth-2 p2Value
# ([var, believer, target]) across all 300 encounters uses ONLY these 8 variables.
# ---------------------------------------------------------------------------

CORE_VARIABLES: List[str] = [
    "Order_Chaos",       # +1 architectural order & law; -1 Morgothian nihilism & ruin
    "Domination_Mercy",  # +1 subjugation of wills; -1 restraint, forbearance, remorse
    "FairForm_Terror",   # +1 luminous fair guise & persuasion; -1 iron dread & monstrous form
    "Craft_Sorcery",     # +1 Aulëan smithcraft & masonry; -1 necromancy, phantoms, wraith-craft
    "Guile_Candor",      # +1 layered half-truths, masks, subversion; -1 open proclamation & candor
    "Autonomy_Fealty",   # +1 independent sovereignty; -1 submission to Melkor or the Valar
    "Ring_Anchor",       # +1 power bound into rings, vaults & matter; -1 conserved unbound fëa
    "Morgoth_Echo",      # +1 resonance with Arda Marred & the Void; -1 harmony with the First Theme
]

# ---------------------------------------------------------------------------
# Canonical Depth-1 (pValue) and Depth-2 (p2Value) belief slots built strictly
# from the 8 CORE_VARIABLES across the 20-character Silmarillion cast.
#
# Notice: All Depth-1 and Depth-2 beliefs are held on the 19 non-player cast
# members (or distinct (holder, var) pairs) so:
#   - Full keyring engines (sweepweave_engine.mjs, storyworld_reader.html,
#     preflight_first_pass.py) track every :: -joined Depth-0/1/2 slot distinctly.
#   - storyworld_quality_gate.py recognizes len(keyring)==2 as pValue and
#     len(keyring)==3 as p2Value.
#   - Legacy keyring[0] simulators (monte_carlo_rehearsal.py) NEVER collide with
#     char_sauron's 8 core Depth-0 variables!
# ---------------------------------------------------------------------------

# Shorthand -> (holder_char, var_name, target_char, init_val)
P1_BELIEFS: Dict[str, Tuple[str, str, str, float]] = {
    "pMelkor_Fealty":       ("char_melkor",      "Autonomy_Fealty",  "char_sauron",       -0.15),
    "pMelkor_Order":        ("char_melkor",      "Order_Chaos",      "char_sauron",        0.20),
    "pAule_Mercy":          ("char_aule",        "Domination_Mercy", "char_sauron",       -0.30),
    "pAule_Craft":          ("char_aule",        "Craft_Sorcery",    "char_sauron",        0.40),
    "pManwe_Echo":          ("char_manwe",       "Morgoth_Echo",     "char_sauron",       -0.15),
    "pGothmog_Order":       ("char_gothmog",     "Order_Chaos",      "char_sauron",        0.20),
    "pGothmog_Terror":      ("char_gothmog",     "FairForm_Terror",  "char_sauron",        0.15),
    "pUngoliant_Anchor":    ("char_ungoliant",   "Ring_Anchor",      "char_sauron",        0.05),
    "pFeanor_Craft":        ("char_feanor",      "Craft_Sorcery",    "char_sauron",        0.10),
    "pFingolfin_Terror":    ("char_fingolfin",   "FairForm_Terror",  "char_sauron",       -0.10),
    "pMelian_Fair":         ("char_melian",      "FairForm_Terror",  "char_sauron",        0.15),
    "pMelian_Order":        ("char_melian",      "Order_Chaos",      "char_sauron",        0.20),
    "pThingol_Guile":       ("char_melian",      "Guile_Candor",     "char_sauron",        0.10),
    "pGandalf_Mercy":       ("char_gandalf",     "Domination_Mercy", "char_sauron",        0.00),
    "pGandalf_Order":       ("char_gandalf",     "Order_Chaos",      "char_sauron",        0.20),
    "pGandalf_Guile":       ("char_gandalf",     "Guile_Candor",     "char_sauron",        0.10),
    "pFinrod_Craft":        ("char_finrod",      "Craft_Sorcery",    "char_sauron",        0.05),
    "pLuthien_Mercy":       ("char_luthien",     "Domination_Mercy", "char_sauron",        0.15),
    "pGlaurung_Autonomy":   ("char_glaurung",    "Autonomy_Fealty",  "char_sauron",        0.10),
    "pEonwe_Echo":          ("char_eonwe",       "Morgoth_Echo",     "char_sauron",       -0.10),
    "pEonwe_Mercy":         ("char_eonwe",       "Domination_Mercy", "char_sauron",       -0.10),
    "pGaladriel_Guile":     ("char_galadriel",   "Guile_Candor",     "char_sauron",        0.30),
    "pCelebrimbor_Craft":   ("char_celebrimbor", "Craft_Sorcery",    "char_sauron",        0.25),
    "pCelebrimbor_Fair":    ("char_celebrimbor", "FairForm_Terror",  "char_sauron",        0.25),
    "pKhamul_Anchor":       ("char_khamul",      "Ring_Anchor",      "char_sauron",        0.10),
    "pKhamul_Autonomy":     ("char_khamul",      "Autonomy_Fealty",  "char_sauron",        0.10),
    "pPharazon_Dom":        ("char_pharazon",    "Domination_Mercy", "char_sauron",        0.10),
    "pPharazon_Guile":      ("char_pharazon",    "Guile_Candor",     "char_sauron",        0.10),
    "pAmandil_Guile":       ("char_amandil",     "Guile_Candor",     "char_sauron",        0.20),
    "pElendil_Terror":      ("char_elendil",     "FairForm_Terror",  "char_sauron",       -0.15),
    "pElendil_Anchor":      ("char_elendil",     "Ring_Anchor",      "char_sauron",        0.10),
}

# Shorthand -> (holder_char, var_name, believer_char, target_char, init_val)
P2_BELIEFS: Dict[str, Tuple[str, str, str, str, float]] = {
    "p2Aule_Manwe_Sauron":        ("char_aule",        "Morgoth_Echo",     "char_manwe",       "char_sauron",       -0.20),
    "p2Gothmog_Melkor_Sauron":    ("char_gothmog",     "Autonomy_Fealty",  "char_melkor",      "char_sauron",        0.15),
    "p2Melkor_Gothmog_Sauron":    ("char_melkor",      "Domination_Mercy", "char_gothmog",     "char_sauron",        0.15),
    "p2Melian_Thingol_Feanor":    ("char_melian",      "Guile_Candor",     "char_finrod",      "char_feanor",        0.10),
    "p2Gandalf_Aule_Sauron":      ("char_gandalf",     "Craft_Sorcery",    "char_aule",        "char_sauron",        0.25),
    "p2Gandalf_Manwe_Sauron":     ("char_gandalf",     "Morgoth_Echo",     "char_manwe",       "char_sauron",       -0.10),
    "p2Finrod_Melian_Sauron":     ("char_finrod",      "FairForm_Terror",  "char_melian",      "char_sauron",        0.10),
    "p2Glaurung_Melkor_Sauron":   ("char_glaurung",    "Ring_Anchor",      "char_melkor",      "char_sauron",        0.10),
    "p2Eonwe_Aule_Sauron":        ("char_eonwe",       "Order_Chaos",      "char_aule",        "char_sauron",        0.20),
    "p2Galadriel_Cel_Sauron":     ("char_galadriel",   "Craft_Sorcery",    "char_celebrimbor", "char_sauron",        0.25),
    "p2Cel_Galadriel_Sauron":     ("char_celebrimbor", "Guile_Candor",     "char_galadriel",   "char_sauron",        0.20),
    "p2Khamul_Elendil_Sauron":    ("char_khamul",      "FairForm_Terror",  "char_elendil",     "char_sauron",       -0.15),
    "p2Amandil_Pharazon_Manwe":   ("char_amandil",     "Domination_Mercy", "char_pharazon",    "char_manwe",         0.15),
    "p2Pharazon_Manwe_Sauron":    ("char_pharazon",    "Order_Chaos",      "char_manwe",       "char_sauron",        0.10),
    "p2Elendil_Sauron_Anchor":    ("char_elendil",     "Ring_Anchor",      "char_sauron",      "char_elendil",       0.10),
    "p2Manwe_Eonwe_Sauron":       ("char_manwe",       "Domination_Mercy", "char_eonwe",       "char_sauron",       -0.10),
}


def build_characters() -> List[Dict[str, Any]]:
    """Build EXACTLY 20 canonical Silmarillion characters."""
    cast_specs = [
        ("char_sauron",      "Mairon (Sauron)",               "he",   {"Order_Chaos": 0.15, "Domination_Mercy": 0.00, "FairForm_Terror": 0.25, "Craft_Sorcery": 0.25, "Guile_Candor": 0.05, "Autonomy_Fealty": 0.00, "Ring_Anchor": -0.05, "Morgoth_Echo": -0.05}),
        ("char_aule",        "Aulë the Smith",                "he",   {"Order_Chaos": 0.70, "Domination_Mercy": -0.75, "FairForm_Terror": 0.65, "Craft_Sorcery": 0.95, "Guile_Candor": -0.80, "Autonomy_Fealty": -0.60, "Ring_Anchor": 0.15, "Morgoth_Echo": -0.90}),
        ("char_melkor",      "Melkor (Morgoth)",              "he",   {"Order_Chaos": -0.80, "Domination_Mercy": 0.95, "FairForm_Terror": -0.85, "Craft_Sorcery": -0.55, "Guile_Candor": 0.40, "Autonomy_Fealty": 0.95, "Ring_Anchor": 0.70, "Morgoth_Echo": 1.00}),
        ("char_manwe",       "Manwë Súlimo & Varda",          "they", {"Order_Chaos": 0.85, "Domination_Mercy": -0.90, "FairForm_Terror": 0.95, "Craft_Sorcery": 0.60, "Guile_Candor": -0.90, "Autonomy_Fealty": -0.85, "Ring_Anchor": -0.60, "Morgoth_Echo": -1.00}),
        ("char_gothmog",     "Gothmog, Lord of Balrogs",      "he",   {"Order_Chaos": -0.65, "Domination_Mercy": 0.85, "FairForm_Terror": -0.95, "Craft_Sorcery": -0.45, "Guile_Candor": -0.60, "Autonomy_Fealty": -0.45, "Ring_Anchor": -0.20, "Morgoth_Echo": 0.90}),
        ("char_ungoliant",   "Ungoliant & Thuringwethil",     "she",  {"Order_Chaos": -0.90, "Domination_Mercy": 0.80, "FairForm_Terror": -0.90, "Craft_Sorcery": -0.85, "Guile_Candor": 0.65, "Autonomy_Fealty": 0.90, "Ring_Anchor": 0.25, "Morgoth_Echo": 0.85}),
        ("char_feanor",      "Fëanor & Maedhros",             "he",   {"Order_Chaos": 0.40, "Domination_Mercy": 0.20, "FairForm_Terror": 0.60, "Craft_Sorcery": 0.95, "Guile_Candor": -0.40, "Autonomy_Fealty": 0.85, "Ring_Anchor": 0.75, "Morgoth_Echo": -0.50}),
        ("char_fingolfin",   "Fingolfin, High King",          "he",   {"Order_Chaos": 0.65, "Domination_Mercy": -0.55, "FairForm_Terror": 0.80, "Craft_Sorcery": 0.45, "Guile_Candor": -0.65, "Autonomy_Fealty": 0.20, "Ring_Anchor": -0.20, "Morgoth_Echo": -0.85}),
        ("char_melian",      "Melian & Thingol of Doriath",   "they", {"Order_Chaos": 0.55, "Domination_Mercy": -0.60, "FairForm_Terror": 0.80, "Craft_Sorcery": 0.35, "Guile_Candor": -0.25, "Autonomy_Fealty": 0.45, "Ring_Anchor": 0.15, "Morgoth_Echo": -0.80}),
        ("char_gandalf",     "Olórin (Gandalf the Grey)",     "he",   {"Order_Chaos": 0.55, "Domination_Mercy": -0.85, "FairForm_Terror": 0.70, "Craft_Sorcery": 0.50, "Guile_Candor": -0.55, "Autonomy_Fealty": 0.35, "Ring_Anchor": -0.20, "Morgoth_Echo": -0.90}),
        ("char_finrod",      "Finrod Felagund",               "he",   {"Order_Chaos": 0.45, "Domination_Mercy": -0.80, "FairForm_Terror": 0.80, "Craft_Sorcery": 0.55, "Guile_Candor": -0.45, "Autonomy_Fealty": 0.15, "Ring_Anchor": -0.15, "Morgoth_Echo": -0.80}),
        ("char_luthien",     "Lúthien Tinúviel & Huan",       "she",  {"Order_Chaos": 0.25, "Domination_Mercy": -0.85, "FairForm_Terror": 0.90, "Craft_Sorcery": -0.15, "Guile_Candor": 0.10, "Autonomy_Fealty": 0.65, "Ring_Anchor": -0.40, "Morgoth_Echo": -0.95}),
        ("char_glaurung",    "Glaurung, Father of Dragons",   "he",   {"Order_Chaos": -0.55, "Domination_Mercy": 0.90, "FairForm_Terror": -0.90, "Craft_Sorcery": -0.70, "Guile_Candor": 0.70, "Autonomy_Fealty": 0.40, "Ring_Anchor": 0.30, "Morgoth_Echo": 0.95}),
        ("char_eonwe",       "Eönwë, Herald of Manwë",        "he",   {"Order_Chaos": 0.75, "Domination_Mercy": -0.60, "FairForm_Terror": 0.85, "Craft_Sorcery": 0.35, "Guile_Candor": -0.85, "Autonomy_Fealty": -0.90, "Ring_Anchor": -0.50, "Morgoth_Echo": -0.95}),
        ("char_galadriel",   "Galadriel of the Noldor",       "she",  {"Order_Chaos": 0.50, "Domination_Mercy": -0.35, "FairForm_Terror": 0.80, "Craft_Sorcery": 0.45, "Guile_Candor": 0.35, "Autonomy_Fealty": 0.75, "Ring_Anchor": 0.20, "Morgoth_Echo": -0.75}),
        ("char_celebrimbor", "Celebrimbor of Eregion",        "he",   {"Order_Chaos": 0.60, "Domination_Mercy": -0.45, "FairForm_Terror": 0.65, "Craft_Sorcery": 0.95, "Guile_Candor": -0.25, "Autonomy_Fealty": 0.40, "Ring_Anchor": 0.65, "Morgoth_Echo": -0.60}),
        ("char_khamul",      "Witch-king & Khamûl",           "they", {"Order_Chaos": 0.20, "Domination_Mercy": 0.80, "FairForm_Terror": -0.80, "Craft_Sorcery": -0.65, "Guile_Candor": 0.45, "Autonomy_Fealty": -0.30, "Ring_Anchor": 0.85, "Morgoth_Echo": 0.65}),
        ("char_pharazon",    "Ar-Pharazôn the Golden",        "he",   {"Order_Chaos": 0.30, "Domination_Mercy": 0.70, "FairForm_Terror": 0.20, "Craft_Sorcery": 0.35, "Guile_Candor": 0.10, "Autonomy_Fealty": 0.85, "Ring_Anchor": 0.25, "Morgoth_Echo": 0.35}),
        ("char_amandil",     "Amandil & Isildur",             "they", {"Order_Chaos": 0.55, "Domination_Mercy": -0.60, "FairForm_Terror": 0.65, "Craft_Sorcery": 0.35, "Guile_Candor": 0.15, "Autonomy_Fealty": -0.30, "Ring_Anchor": -0.20, "Morgoth_Echo": -0.80}),
        ("char_elendil",     "Elendil & Gil-galad",           "they", {"Order_Chaos": 0.65, "Domination_Mercy": -0.65, "FairForm_Terror": 0.70, "Craft_Sorcery": 0.30, "Guile_Candor": -0.50, "Autonomy_Fealty": -0.35, "Ring_Anchor": -0.25, "Morgoth_Echo": -0.85}),
    ]

    chars: Dict[str, Dict[str, Any]] = {}
    for idx, (cid, name, pronoun, props) in enumerate(cast_specs):
        chars[cid] = {
            "id": cid,
            "name": name,
            "pronoun": pronoun,
            "creation_index": idx,
            "creation_time": CREATED_TS,
            "modified_time": CREATED_TS,
            "bnumber_properties": dict(props),
        }

    # Materialize initial Depth-1 and Depth-2 belief slots on holders via :: keys
    for holder, var, target, val in P1_BELIEFS.values():
        chars[holder]["bnumber_properties"][f"{var}::{target}"] = val
    for holder, var, believer, target, val in P2_BELIEFS.values():
        chars[holder]["bnumber_properties"][f"{var}::{believer}::{target}"] = val

    return [chars[spec[0]] for spec in cast_specs]


def build_authored_properties() -> List[Dict[str, Any]]:
    """Build EXACTLY 8 depth-2 bounded number variables."""
    return [
        {
            "id": name,
            "property_name": name,
            "property_type": "bounded number",
            "default_value": 0.0,
            "depth": 2,
            "attribution_target": "all cast members",
            "affected_characters": [],
            "creation_index": idx,
            "creation_time": CREATED_TS,
            "modified_time": CREATED_TS,
        }
        for idx, name in enumerate(CORE_VARIABLES)
    ]


# ---------------------------------------------------------------------------
# Universal SweepWeave 0.1.9 Script Builders (100% engine parity)
# ---------------------------------------------------------------------------

def str_const(text: str) -> Dict[str, Any]:
    return {"pointer_type": "String Constant", "script_element_type": "Pointer", "value": text}


def num_const(val: float) -> Dict[str, Any]:
    return {"pointer_type": "Bounded Number Constant", "script_element_type": "Pointer", "value": round(float(val), 4)}


def bool_const(val: bool) -> Dict[str, Any]:
    return {"pointer_type": "Boolean Constant", "script_element_type": "Pointer", "value": bool(val)}


def ptr(char: str, var: str, coeff: float = 1.0) -> Dict[str, Any]:
    assert var in CORE_VARIABLES, f"Invalid variable {var!r}"
    return {
        "pointer_type": "Bounded Number Pointer",
        "script_element_type": "Pointer",
        "character": char,
        "keyring": [var],
        "coefficient": round(float(coeff), 4),
    }


def p1(holder: str, var: str, target: str, coeff: float = 1.0) -> Dict[str, Any]:
    assert var in CORE_VARIABLES, f"Invalid variable {var!r}"
    return {
        "pointer_type": "Bounded Number Pointer",
        "script_element_type": "Pointer",
        "character": holder,
        "keyring": [var, target],
        "coefficient": round(float(coeff), 4),
    }


def p2(holder: str, var: str, believer: str, target: str, coeff: float = 1.0) -> Dict[str, Any]:
    assert var in CORE_VARIABLES, f"Invalid variable {var!r}"
    return {
        "pointer_type": "Bounded Number Pointer",
        "script_element_type": "Pointer",
        "character": holder,
        "keyring": [var, believer, target],
        "coefficient": round(float(coeff), 4),
    }


def add(*operands: Dict[str, Any]) -> Dict[str, Any]:
    return {"operator_type": "Addition", "script_element_type": "Operator", "operands": list(operands)}


def mul(*operands: Dict[str, Any]) -> Dict[str, Any]:
    return {"operator_type": "Multiplication", "script_element_type": "Operator", "operands": list(operands)}


def abs_val(operand: Dict[str, Any]) -> Dict[str, Any]:
    return {"operator_type": "Absolute Value", "script_element_type": "Operator", "operands": [operand]}


def cmp(subtype: str, left: Dict[str, Any], right: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "operator_type": "Arithmetic Comparator",
        "operator_subtype": subtype,
        "script_element_type": "Operator",
        "operands": [left, right],
    }


def land(*operands: Dict[str, Any]) -> Dict[str, Any]:
    return {"operator_type": "And", "script_element_type": "Operator", "operands": list(operands)}


def lor(*operands: Dict[str, Any]) -> Dict[str, Any]:
    return {"operator_type": "Or", "script_element_type": "Operator", "operands": list(operands)}


def nudge(target_ptr: Dict[str, Any], delta_expr: Dict[str, Any]) -> Dict[str, Any]:
    return {"operator_type": "Nudge", "script_element_type": "Operator", "operands": [target_ptr, delta_expr]}


def coupled_effect(
    target_ptr: Dict[str, Any],
    base_delta: float,
    coupling_ptr: Dict[str, Any],
    coupling_scale: float = -0.05,
) -> Dict[str, Any]:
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


def resolve_ptr(spec: str, coeff: float = 1.0) -> Dict[str, Any]:
    """Resolve shorthand trait/belief specs strictly onto our 8 CORE_VARIABLES."""
    if spec in P2_BELIEFS:
        h, var, b, t, _ = P2_BELIEFS[spec]
        return p2(h, var, b, t, coeff)
    if spec in P1_BELIEFS:
        h, var, t, _ = P1_BELIEFS[spec]
        return p1(h, var, t, coeff)
    if "." in spec:
        ch, var = spec.split(".", 1)
        return ptr(ch, var, coeff)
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
    terms: List[Dict[str, Any]] = [
        mul(resolve_ptr(primary), num_const(primary_w)),
        mul(resolve_ptr(secondary), num_const(secondary_w)),
    ]
    if abs_anchor is not None:
        a_spec, a_target, a_w = abs_anchor
        terms.append(mul(abs_val(add(resolve_ptr(a_spec), num_const(-a_target))), num_const(a_w)))
    if abs(bias) > 1e-6:
        terms.append(num_const(bias))
    return add(*terms)


def make_gate_and(spec1: str, op1: str, val1: float, spec2: str, op2: str, val2: float) -> Dict[str, Any]:
    return land(cmp(op1, resolve_ptr(spec1), num_const(val1)), cmp(op2, resolve_ptr(spec2), num_const(val2)))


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
) -> List[Dict[str, Any]]:
    effs: List[Dict[str, Any]] = []
    for i, (spec, delta) in enumerate(deltas):
        t_ptr = resolve_ptr(spec)
        if i % 2 == 0:
            effs.append(coupled_effect(t_ptr, delta, t_ptr, -0.075))
        else:
            c_spec = coupling_spec if spec != coupling_spec else (
                "Guile_Candor" if coupling_spec != "Guile_Candor" else "Craft_Sorcery"
            )
            effs.append(coupled_effect(t_ptr, delta, resolve_ptr(c_spec), 0.02))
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
        "graph_position_x": 6400,
        "graph_position_y": creation_index * 120,
        "connected_spools": ["spool_20_endings"],
        "options": [],
    }
