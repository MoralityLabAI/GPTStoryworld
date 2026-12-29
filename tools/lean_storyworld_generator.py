#!/usr/bin/env python3
"""
GPTStoryworld -> Lean 4 Formal Verification Generator & Witness Synthesizer.

Translates ANY SweepWeave 0.1.9 storyworld JSON into a standalone Lean 4 module
importing `StoryworldLean` (`lean/StoryworldLean/`) that formally verifies:

  1. Every encounter is attainable in metric distance (`EncounterMetricAttainable`)
     — or proves a kernel-checked metric obstruction (`¬ EncounterMetricAttainable`)
       when an encounter's acceptability gate lies outside the DAG's sound state enclosure.
  2. Every gated option is attainable (`GatedOptionAttainable`)
     — or proves a kernel-checked metric obstruction (`¬ GatedOptionAttainable`).
  3. Every inclination formula is relevant (`checkAllInclinationsWellScoped`,
     `OptionDecisionRelevant`, per-reaction value sensitivity & winnability).
  4. Effects are proportionate to metric distance along the DAG
     (`effectsProportionate_uniform_bound`, uniform across all `[-1, 1]^d` states,
      both anti-overshoot/Dirac energy ceiling and anti-stagnation floor, plus
      DAG topological rank certification).
  5. First-Pass Zero-Defect and Production Quality Floor standards compliance.

Every numeric calculation mirrors `StoryworldLean/SweepWeave.lean` bit-for-bit
using exact integer arithmetic at `SCALE = 10000` (zero floating-point drift).
"""

from __future__ import annotations

import argparse
import collections
import dataclasses
import heapq
import json
import os
import pathlib
import random
import re
import shutil
import subprocess
import sys
import time
from fractions import Fraction
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

SCALE = 10000


# ============================================================================
# Exact Fixed-Point Arithmetic (Bit-for-Bit Mirror of StoryworldLean.ExactRat)
# ============================================================================

def tdiv(a: int, b: int) -> int:
    """Truncated integer division toward zero (matches Lean 4 `Int.tdiv`)."""
    if b == 0:
        return 0
    q = abs(a) // abs(b)
    return -q if (a < 0) ^ (b < 0) else q


def clamp_b(x: int) -> int:
    if x < -SCALE:
        return -SCALE
    if x > SCALE:
        return SCALE
    return x


def mul_scaled(a: int, b: int) -> int:
    return tdiv(a * b, SCALE)


def to_scaled(val: Any) -> int:
    """Convert JSON float/int/str number into exact `SCALE = 10000` integer."""
    if val is None or isinstance(val, bool):
        return 0
    if isinstance(val, int):
        return val * SCALE
    try:
        frac = Fraction(str(val))
        # Exact round-half-away-from-zero to nearest 1/SCALE
        scaled_num = frac.numerator * SCALE
        den = frac.denominator
        if scaled_num >= 0:
            return (scaled_num + den // 2) // den
        return -((-scaled_num + den // 2) // den)
    except Exception:
        return int(round(float(val) * SCALE))


def lean_int(v: int) -> str:
    return f"({v})" if v < 0 else str(v)


def lean_str(s: str) -> str:
    escaped = (
        s.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", "\\n")
        .replace("\r", "")
        .replace("\t", "\\t")
    )
    return f'"{escaped}"'


def sanitize_ident(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]", "_", name).strip("_")
    if not cleaned:
        cleaned = "StoryworldCheck"
    if cleaned[0].isdigit():
        cleaned = "W_" + cleaned
    parts = [p for p in cleaned.split("_") if p]
    return "".join(p[:1].upper() + p[1:] for p in parts)


# ============================================================================
# AST Data Structures (Mirroring StoryworldLean/SweepWeave.lean)
# ============================================================================

@dataclasses.dataclass(frozen=True)
class VarSpec:
    idx: int
    id: str
    character: str
    keyring: Tuple[str, ...]
    layer: str   # "actual" | "p1" | "p2"
    weight: int  # 4 | 3 | 2
    init_val: int


@dataclasses.dataclass(frozen=True)
class EffectIR:
    kind: str  # "bnum" | "spool"
    target: int
    expr: Any = None       # NumExpr tuple for bnum
    active: bool = True    # bool for spool


@dataclasses.dataclass(frozen=True)
class ReactionIR:
    id: str
    consequence: Optional[int]
    desirability: Any  # NumExpr tuple
    effects: Tuple[EffectIR, ...]
    word_count: int


@dataclasses.dataclass(frozen=True)
class OptionIR:
    id: str
    visibility: Any      # BoolExpr tuple
    performability: Any  # BoolExpr tuple
    reactions: Tuple[ReactionIR, ...]


@dataclasses.dataclass(frozen=True)
class EncounterIR:
    idx: int
    id: str
    title: str
    is_ending: bool
    is_secret: bool
    earliest_turn: int
    latest_turn: int
    spools: Tuple[int, ...]
    acceptability: Any   # BoolExpr tuple
    desirability: Any    # NumExpr tuple
    options: Tuple[OptionIR, ...]
    word_count: int


@dataclasses.dataclass(frozen=True)
class SpoolIR:
    idx: int
    id: str
    starts_active: bool
    encounters: Tuple[int, ...]


@dataclasses.dataclass
class StoryworldIR:
    title: str
    source_path: str
    vars: List[VarSpec]
    spools: List[SpoolIR]
    encounters: List[EncounterIR]
    start_encounter: int
    enc_id_to_idx: Dict[str, int]
    var_key_to_idx: Dict[Tuple[str, Tuple[str, ...]], int]
    dangling_consequences: List[str]
    dangling_spool_refs: List[str]


# ============================================================================
# AST Lowering & Exact Evaluation
# ============================================================================

def _word_count(script: Any) -> int:
    if isinstance(script, str):
        return len(script.split())
    if isinstance(script, dict):
        if script.get("pointer_type") == "String Constant":
            return len(str(script.get("value", "")).split())
        return sum(_word_count(v) for v in script.values())
    if isinstance(script, list):
        return sum(_word_count(v) for v in script)
    return 0


def _classify_layer(keyring: Sequence[str], depth_hint: Optional[int] = None) -> Tuple[str, int]:
    prop = str(keyring[0]) if keyring else ""
    if depth_hint == 2 or len(keyring) >= 3 or prop.startswith("p2"):
        return ("p2", 2)
    if depth_hint == 1 or len(keyring) == 2 or (prop.startswith("p") and len(prop) > 1 and prop[1].isupper()):
        return ("p1", 3)
    return ("actual", 4)


def _collect_pointer_keys(node: Any, out: List[Tuple[str, Tuple[str, ...]]]) -> None:
    if isinstance(node, dict):
        if node.get("pointer_type") == "Bounded Number Pointer":
            ch = str(node.get("character", "") or "")
            kr = tuple(str(x) for x in (node.get("keyring") or []))
            if ch and kr:
                out.append((ch, kr))
        for v in node.values():
            _collect_pointer_keys(v, out)
    elif isinstance(node, list):
        for v in node:
            _collect_pointer_keys(v, out)


def parse_storyworld(data: Dict[str, Any], source_path: str = "<memory>") -> StoryworldIR:
    title = str(data.get("storyworld_title") or data.get("title") or "Untitled Storyworld")
    encounters_raw = [e for e in (data.get("encounters") or []) if isinstance(e, dict) and e.get("id")]
    enc_id_to_idx: Dict[str, int] = {str(e["id"]): i for i, e in enumerate(encounters_raw)}

    spools_raw = [s for s in (data.get("spools") or []) if isinstance(s, dict) and s.get("id")]
    spools_sorted = sorted(spools_raw, key=lambda s: s.get("creation_index", 0))
    spool_id_to_idx: Dict[str, int] = {str(s["id"]): i for i, s in enumerate(spools_sorted)}

    authored_props = {
        str(p.get("property_name") or p.get("id")): p
        for p in (data.get("authored_properties") or [])
        if isinstance(p, dict) and (p.get("property_name") or p.get("id"))
    }

    # Build variable table: declared character properties + any referenced pointer keyrings
    var_key_to_idx: Dict[Tuple[str, Tuple[str, ...]], int] = {}
    var_specs: List[VarSpec] = []

    def ensure_var(ch: str, kr: Tuple[str, ...], init_val: Optional[int] = None) -> int:
        key = (ch, kr)
        if key in var_key_to_idx:
            return var_key_to_idx[key]
        # Fallback: if len(kr) == 1 and already registered via "::" or vice versa
        idx = len(var_specs)
        ap = authored_props.get(kr[0]) if kr else None
        depth_hint = ap.get("depth") if isinstance(ap, dict) else None
        layer, wt = _classify_layer(kr, depth_hint)
        if init_val is None:
            default_v = ap.get("default_value", 0.0) if isinstance(ap, dict) else 0.0
            init_val = clamp_b(to_scaled(default_v))
        vid = f"{ch}::" + "::".join(kr)
        var_specs.append(VarSpec(idx=idx, id=vid, character=ch, keyring=kr, layer=layer, weight=wt, init_val=clamp_b(init_val)))
        var_key_to_idx[key] = idx
        return idx

    # 1. Register explicitly initialized character bnumber_properties
    for ch in (data.get("characters") or []):
        if not isinstance(ch, dict) or not ch.get("id"):
            continue
        cid = str(ch["id"])
        bprops = ch.get("bnumber_properties") or {}
        if isinstance(bprops, dict):
            for k, v in bprops.items():
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    kr = tuple(str(k).split("::")) if "::" in str(k) else (str(k),)
                    ensure_var(cid, kr, clamp_b(to_scaled(v)))
                elif isinstance(v, dict):
                    # Nested SweepWeave pValue / p2Value dict: {target: val} or {believer: {target: val}}
                    for k2, v2 in v.items():
                        if isinstance(v2, (int, float)) and not isinstance(v2, bool):
                            ensure_var(cid, (str(k), str(k2)), clamp_b(to_scaled(v2)))
                        elif isinstance(v2, dict):
                            for k3, v3 in v2.items():
                                if isinstance(v3, (int, float)) and not isinstance(v3, bool):
                                    ensure_var(cid, (str(k), str(k2), str(k3)), clamp_b(to_scaled(v3)))

    # 2. Scan all encounter/option/reaction scripts & effects for any additional referenced keyrings
    all_refs: List[Tuple[str, Tuple[str, ...]]] = []
    for e in encounters_raw:
        _collect_pointer_keys(e.get("acceptability_script"), all_refs)
        _collect_pointer_keys(e.get("desirability_script"), all_refs)
        for o in (e.get("options") or []):
            _collect_pointer_keys(o.get("visibility_script"), all_refs)
            _collect_pointer_keys(o.get("performability_script"), all_refs)
            for r in (o.get("reactions") or []):
                _collect_pointer_keys(r.get("desirability_script"), all_refs)
                for eff in (r.get("after_effects") or []):
                    _collect_pointer_keys(eff, all_refs)
    for ch, kr in all_refs:
        # Mirror sweepweave_engine.mjs fallback: if 1-element kr matches existing, reuse; else register
        ensure_var(ch, kr)

    # Lowering helpers
    def lower_num(node: Any) -> Any:
        if node is None:
            return ("const", 0)
        if isinstance(node, bool):
            return ("const", SCALE if node else 0)
        if isinstance(node, (int, float)):
            return ("const", to_scaled(node))
        if not isinstance(node, dict):
            return ("const", 0)
        pt = node.get("pointer_type")
        ot = node.get("operator_type")
        if pt == "Bounded Number Constant":
            return ("const", to_scaled(node.get("value", 0)))
        if pt == "Boolean Constant":
            return ("const", SCALE if bool(node.get("value", False)) else 0)
        if pt == "Bounded Number Pointer":
            ch = str(node.get("character", "") or "")
            kr = tuple(str(x) for x in (node.get("keyring") or []))
            if not ch or not kr:
                return ("const", 0)
            idx = ensure_var(ch, kr)
            coef_raw = node.get("coefficient", 1.0)
            coef = SCALE if coef_raw is None else to_scaled(coef_raw)
            return ("var", idx, coef)
        ops = node.get("operands") or []
        if ot == "Addition":
            if not ops:
                return ("const", 0)
            acc = lower_num(ops[-1])
            for op in reversed(ops[:-1]):
                acc = ("add", lower_num(op), acc)
            return acc
        if ot == "Subtraction":
            if not ops:
                return ("const", 0)
            if len(ops) == 1:
                return ("sub", ("const", 0), lower_num(ops[0]))
            acc = lower_num(ops[0])
            for op in ops[1:]:
                acc = ("sub", acc, lower_num(op))
            return acc
        if ot == "Multiplication":
            if not ops:
                return ("const", SCALE)
            acc = lower_num(ops[-1])
            for op in reversed(ops[:-1]):
                acc = ("mul", lower_num(op), acc)
            return acc
        if ot == "Absolute Value":
            return ("abs", lower_num(ops[0])) if ops else ("const", 0)
        if ot == "Maximum":
            if not ops:
                return ("const", 0)
            acc = lower_num(ops[-1])
            for op in reversed(ops[:-1]):
                acc = ("max", lower_num(op), acc)
            return acc
        if ot == "Minimum":
            if not ops:
                return ("const", 0)
            acc = lower_num(ops[-1])
            for op in reversed(ops[:-1]):
                acc = ("min", lower_num(op), acc)
            return acc
        if ot == "Arithmetic Mean":
            if not ops:
                return ("const", 0)
            acc = lower_num(ops[-1])
            for op in reversed(ops[:-1]):
                acc = ("add", lower_num(op), acc)
            return ("divNat", acc, len(ops))
        if ot == "Nudge":
            cur = lower_num(ops[0]) if len(ops) > 0 else ("const", 0)
            delta = lower_num(ops[1]) if len(ops) > 1 else ("const", 0)
            return ("nudge", cur, delta)
        if ot == "Blend":
            a = lower_num(ops[0]) if len(ops) > 0 else ("const", 0)
            b = lower_num(ops[1]) if len(ops) > 1 else ("const", 0)
            w = lower_num(ops[2]) if len(ops) > 2 else ("const", 0)
            return ("blend", a, b, w)
        if ot == "If Then":
            c = lower_bool(ops[0]) if len(ops) > 0 else ("bconst", False)
            t = lower_num(ops[1]) if len(ops) > 1 else ("const", 0)
            f = lower_num(ops[2]) if len(ops) > 2 else ("const", 0)
            return ("ite", c, t, f)
        if "value" in node and isinstance(node["value"], (int, float)) and not isinstance(node["value"], bool):
            return ("const", to_scaled(node["value"]))
        return ("const", 0)

    def lower_bool(node: Any) -> Any:
        if node is None:
            return ("bconst", True)
        if isinstance(node, bool):
            return ("bconst", node)
        if isinstance(node, (int, float)):
            return ("bconst", bool(node))
        if not isinstance(node, dict):
            return ("bconst", True)
        pt = node.get("pointer_type")
        ot = node.get("operator_type")
        if pt == "Boolean Constant":
            return ("bconst", bool(node.get("value", False)))
        ops = node.get("operands") or []
        if ot == "Arithmetic Comparator":
            sub = str(node.get("operator_subtype") or "")
            op_map = {
                "Greater Than or Equal To": "gte", "GTE": "gte",
                "Less Than or Equal To": "lte", "LTE": "lte",
                "Greater Than": "gt", "GT": "gt",
                "Less Than": "lt", "LT": "lt",
                "Equal To": "eq", "EQ": "eq",
                "Not Equal To": "neq", "NEQ": "neq",
            }
            cop = op_map.get(sub, "eq")
            a = lower_num(ops[0]) if len(ops) > 0 else ("const", 0)
            b = lower_num(ops[1]) if len(ops) > 1 else ("const", 0)
            return ("cmp", cop, a, b)
        if ot == "GreaterThan":
            return ("cmp", "gt", lower_num(ops[0]), lower_num(ops[1]))
        if ot == "GreaterThanOrEqualTo":
            return ("cmp", "gte", lower_num(ops[0]), lower_num(ops[1]))
        if ot in ("And", "Logical And"):
            if not ops:
                return ("bconst", True)
            acc = lower_bool(ops[-1])
            for op in reversed(ops[:-1]):
                acc = ("and", lower_bool(op), acc)
            return acc
        if ot in ("Or", "Logical Or"):
            if not ops:
                return ("bconst", False)
            acc = lower_bool(ops[-1])
            for op in reversed(ops[:-1]):
                acc = ("or", lower_bool(op), acc)
            return acc
        if ot == "Not":
            return ("not", lower_bool(ops[0])) if ops else ("bconst", True)
        if "value" in node and isinstance(node["value"], bool):
            return ("bconst", node["value"])
        return ("bconst", True)

    # Spools
    dangling_spool_refs: List[str] = []
    spools_ir: List[SpoolIR] = []
    for idx, sp in enumerate(spools_sorted):
        e_indices: List[int] = []
        for eid in (sp.get("encounters") or []):
            eid_s = str(eid)
            if eid_s in enc_id_to_idx:
                e_indices.append(enc_id_to_idx[eid_s])
            else:
                dangling_spool_refs.append(f"{sp['id']}->{eid_s}")
        spools_ir.append(
            SpoolIR(
                idx=idx,
                id=str(sp["id"]),
                starts_active=bool(sp.get("starts_active", False)),
                encounters=tuple(e_indices),
            )
        )

    # Determine start encounter (exact match to sweepweave_engine.mjs)
    start_enc = 0
    active_spools = [sp for sp in spools_ir if sp.starts_active]
    for sp in (active_spools if active_spools else spools_ir):
        if sp.encounters:
            start_enc = sp.encounters[0]
            break

    # Encounters
    dangling_consequences: List[str] = []
    encounters_ir: List[EncounterIR] = []
    for e_idx, e in enumerate(encounters_raw):
        eid = str(e["id"])
        e_title = str(e.get("title") or eid)
        opts_raw = e.get("options") or []
        is_ending = bool(e.get("is_ending")) or len(opts_raw) == 0 or eid.startswith("page_end_") or eid.startswith("page_secret_")
        is_secret = bool(e.get("is_secret_ending")) or eid.startswith("page_secret_") or (is_ending and "secret" in e_title.lower())
        earliest = int(e.get("earliest_turn") or 0)
        latest = int(e.get("latest_turn") or 0)
        c_spools = tuple(
            spool_id_to_idx[str(sid)]
            for sid in (e.get("connected_spools") or [])
            if str(sid) in spool_id_to_idx
        )
        acc_expr = lower_bool(e.get("acceptability_script", True))
        des_expr = lower_num(e.get("desirability_script", 0))
        ewords = _word_count(e.get("text_script")) + _word_count(e.get("prompt_script"))

        options_ir: List[OptionIR] = []
        for o_i, o in enumerate(opts_raw):
            oid = str(o.get("id") or f"{eid}_opt_{o_i}")
            vis_expr = lower_bool(o.get("visibility_script", True))
            perf_expr = lower_bool(o.get("performability_script", True))
            rxns_ir: List[ReactionIR] = []
            for r_i, r in enumerate(o.get("reactions") or []):
                rid = str(r.get("id") or f"{oid}_rxn_{r_i}")
                cid = r.get("consequence_id")
                cons_idx: Optional[int] = None
                if isinstance(cid, str) and cid.strip() and cid != "wild":
                    if cid in enc_id_to_idx:
                        cons_idx = enc_id_to_idx[cid]
                    else:
                        dangling_consequences.append(f"{eid}/{oid}/{rid}->{cid}")
                r_des = lower_num(r.get("desirability_script", 0))
                effs_ir: List[EffectIR] = []
                for ae in (r.get("after_effects") or []):
                    if not isinstance(ae, dict):
                        continue
                    et = ae.get("effect_type")
                    if et == "Bounded Number Effect":
                        st = ae.get("Set") or {}
                        ch = str(st.get("character", "") or "")
                        kr = tuple(str(x) for x in (st.get("keyring") or []))
                        if ch and kr:
                            tv = ensure_var(ch, kr)
                            effs_ir.append(EffectIR(kind="bnum", target=tv, expr=lower_num(ae.get("to"))))
                    elif et == "Spool Effect":
                        sid = ae.get("Set") or ae.get("spool_id") or ""
                        if isinstance(sid, dict):
                            sid = sid.get("spool") or sid.get("id") or ""
                        sid_s = str(sid)
                        if sid_s in spool_id_to_idx:
                            effs_ir.append(EffectIR(kind="spool", target=spool_id_to_idx[sid_s], active=(ae.get("to") is not False)))
                for sid in (r.get("deactivate_spools") or []):
                    if str(sid) in spool_id_to_idx:
                        effs_ir.append(EffectIR(kind="spool", target=spool_id_to_idx[str(sid)], active=False))
                for sid in (r.get("activate_spools") or []):
                    if str(sid) in spool_id_to_idx:
                        effs_ir.append(EffectIR(kind="spool", target=spool_id_to_idx[str(sid)], active=True))
                rwords = _word_count(r.get("text_script"))
                rxns_ir.append(
                    ReactionIR(
                        id=rid,
                        consequence=cons_idx,
                        desirability=r_des,
                        effects=tuple(effs_ir),
                        word_count=rwords,
                    )
                )
            options_ir.append(
                OptionIR(
                    id=oid,
                    visibility=vis_expr,
                    performability=perf_expr,
                    reactions=tuple(rxns_ir),
                )
            )
        encounters_ir.append(
            EncounterIR(
                idx=e_idx,
                id=eid,
                title=e_title,
                is_ending=is_ending,
                is_secret=is_secret,
                earliest_turn=earliest,
                latest_turn=latest,
                spools=c_spools,
                acceptability=acc_expr,
                desirability=des_expr,
                options=tuple(options_ir),
                word_count=ewords,
            )
        )

    return StoryworldIR(
        title=title,
        source_path=source_path,
        vars=var_specs,
        spools=spools_ir,
        encounters=encounters_ir,
        start_encounter=start_enc,
        enc_id_to_idx=enc_id_to_idx,
        var_key_to_idx=var_key_to_idx,
        dangling_consequences=dangling_consequences,
        dangling_spool_refs=dangling_spool_refs,
    )


# ============================================================================
# Exact Evaluator & Interval Abstract Interpreter (Bit-for-Bit Mirror of Lean)
# ============================================================================

def eval_num(state: Sequence[int], expr: Any) -> int:
    tag = expr[0]
    if tag == "const":
        return expr[1]
    if tag == "var":
        idx, coeff = expr[1], expr[2]
        v = state[idx] if 0 <= idx < len(state) else 0
        return mul_scaled(v, coeff)
    if tag == "add":
        return eval_num(state, expr[1]) + eval_num(state, expr[2])
    if tag == "sub":
        return eval_num(state, expr[1]) - eval_num(state, expr[2])
    if tag == "mul":
        return mul_scaled(eval_num(state, expr[1]), eval_num(state, expr[2]))
    if tag == "abs":
        return abs(eval_num(state, expr[1]))
    if tag == "max":
        a, b = eval_num(state, expr[1]), eval_num(state, expr[2])
        return a if a >= b else b
    if tag == "min":
        a, b = eval_num(state, expr[1]), eval_num(state, expr[2])
        return a if a <= b else b
    if tag == "divNat":
        k = expr[2]
        return 0 if k == 0 else tdiv(eval_num(state, expr[1]), k)
    if tag == "nudge":
        return clamp_b(eval_num(state, expr[1]) + eval_num(state, expr[2]))
    if tag == "blend":
        va, vb, vw = eval_num(state, expr[1]), eval_num(state, expr[2]), eval_num(state, expr[3])
        return clamp_b(tdiv(va * (SCALE - vw) + vb * (SCALE + vw), 2 * SCALE))
    if tag == "ite":
        return eval_num(state, expr[2]) if eval_bool(state, expr[1]) else eval_num(state, expr[3])
    return 0


def eval_bool(state: Sequence[int], expr: Any) -> bool:
    tag = expr[0]
    if tag == "bconst":
        return expr[1]
    if tag == "cmp":
        op, a, b = expr[1], eval_num(state, expr[2]), eval_num(state, expr[3])
        if op == "gte": return a >= b
        if op == "lte": return a <= b
        if op == "gt":  return a > b
        if op == "lt":  return a < b
        if op == "eq":  return a == b
        if op == "neq": return a != b
        return False
    if tag == "and":
        return eval_bool(state, expr[1]) and eval_bool(state, expr[2])
    if tag == "or":
        return eval_bool(state, expr[1]) or eval_bool(state, expr[2])
    if tag == "not":
        return not eval_bool(state, expr[1])
    return False


def expr_vars_num(expr: Any, out: Set[int]) -> None:
    tag = expr[0]
    if tag == "var":
        out.add(expr[1])
    elif tag in ("add", "sub", "mul", "max", "min", "nudge"):
        expr_vars_num(expr[1], out)
        expr_vars_num(expr[2], out)
    elif tag in ("abs", "divNat"):
        expr_vars_num(expr[1], out)
    elif tag == "blend":
        expr_vars_num(expr[1], out)
        expr_vars_num(expr[2], out)
        expr_vars_num(expr[3], out)
    elif tag == "ite":
        expr_vars_bool(expr[1], out)
        expr_vars_num(expr[2], out)
        expr_vars_num(expr[3], out)


def expr_vars_bool(expr: Any, out: Set[int]) -> None:
    tag = expr[0]
    if tag == "cmp":
        expr_vars_num(expr[2], out)
        expr_vars_num(expr[3], out)
    elif tag in ("and", "or"):
        expr_vars_bool(expr[1], out)
        expr_vars_bool(expr[2], out)
    elif tag == "not":
        expr_vars_bool(expr[1], out)


def is_trivially_true(expr: Any) -> bool:
    return expr == ("bconst", True)


def is_gated_option(opt: OptionIR) -> bool:
    return not (is_trivially_true(opt.visibility) and is_trivially_true(opt.performability))


def is_option_legal(state: Sequence[int], opt: OptionIR) -> bool:
    return eval_bool(state, opt.visibility) and eval_bool(state, opt.performability)


def select_reaction_idx(state: Sequence[int], rxns: Sequence[ReactionIR]) -> Optional[int]:
    if not rxns:
        return None
    best_i = 0
    best_sc = eval_num(state, rxns[0].desirability)
    for i in range(1, len(rxns)):
        sc = eval_num(state, rxns[i].desirability)
        if sc > best_sc:
            best_sc = sc
            best_i = i
    return best_i


def apply_effects(state: List[int], active_spools: Tuple[int, ...], effs: Sequence[EffectIR]) -> Tuple[List[int], Tuple[int, ...]]:
    st = list(state)
    sp = list(active_spools)
    for eff in effs:
        if eff.kind == "bnum":
            val = clamp_b(eval_num(st, eff.expr))
            if 0 <= eff.target < len(st):
                st[eff.target] = val
        elif eff.kind == "spool":
            if eff.active:
                if eff.target not in sp:
                    sp.append(eff.target)
            else:
                sp = [x for x in sp if x != eff.target]
    return st, tuple(sp)


def select_next_wild(
    w: StoryworldIR, next_turn: int, state: Sequence[int],
    active_spools: Sequence[int], visited: Set[int],
) -> Optional[int]:
    pool_ids: List[int] = []
    seen_p: Set[int] = set()
    for sid in active_spools:
        if 0 <= sid < len(w.spools):
            for eid in w.spools[sid].encounters:
                if eid not in seen_p:
                    seen_p.add(eid)
                    pool_ids.append(eid)
    all_ids = list(range(len(w.encounters)))

    def score_pool(ids: Sequence[int], check_turn: bool) -> Optional[int]:
        cands = []
        for eid in ids:
            if eid in visited or not (0 <= eid < len(w.encounters)):
                continue
            enc = w.encounters[eid]
            if check_turn:
                if next_turn < enc.earliest_turn:
                    continue
                if enc.latest_turn != 0 and next_turn > enc.latest_turn:
                    continue
            if not eval_bool(state, enc.acceptability):
                continue
            cands.append(eid)
        if not cands:
            return None
        best_e = cands[0]
        best_s = eval_num(state, w.encounters[best_e].desirability)
        for eid in cands[1:]:
            sc = eval_num(state, w.encounters[eid].desirability)
            if sc > best_s:
                best_s = sc
                best_e = eid
        return best_e

    return (
        score_pool(pool_ids if pool_ids else all_ids, True)
        or score_pool(all_ids, True)
        or score_pool(all_ids, False)
    )


@dataclasses.dataclass(frozen=True)
class ExecStatePy:
    turn: int
    current_enc: int
    state: Tuple[int, ...]
    active_spools: Tuple[int, ...]
    visited: Tuple[int, ...]


def init_exec(w: StoryworldIR) -> ExecStatePy:
    act = tuple(sp.idx for sp in w.spools if sp.starts_active)
    if not act:
        act = tuple(sp.idx for sp in w.spools)
    st = tuple(clamp_b(v.init_val) for v in w.vars)
    return ExecStatePy(turn=1, current_enc=w.start_encounter, state=st, active_spools=act, visited=(w.start_encounter,))


def step_exec(w: StoryworldIR, ex: ExecStatePy, opt_idx: int) -> Optional[ExecStatePy]:
    if not (0 <= ex.current_enc < len(w.encounters)):
        return None
    enc = w.encounters[ex.current_enc]
    if not (0 <= opt_idx < len(enc.options)):
        return None
    opt = enc.options[opt_idx]
    if not is_option_legal(ex.state, opt):
        return None
    r_idx = select_reaction_idx(ex.state, opt.reactions)
    if r_idx is None:
        return None
    rxn = opt.reactions[r_idx]
    st_list, sp_next = apply_effects(list(ex.state), ex.active_spools, rxn.effects)
    next_turn = ex.turn + 1
    vis_set = set(ex.visited)
    if rxn.consequence is not None and 0 <= rxn.consequence < len(w.encounters):
        next_enc: Optional[int] = rxn.consequence
    else:
        next_enc = select_next_wild(w, next_turn, st_list, sp_next, vis_set)
    if next_enc is None:
        return None
    next_vis = ex.visited if next_enc in vis_set else ex.visited + (next_enc,)
    return ExecStatePy(
        turn=next_turn,
        current_enc=next_enc,
        state=tuple(st_list),
        active_spools=sp_next,
        visited=next_vis,
    )


def run_trace(w: StoryworldIR, path: Sequence[int]) -> Optional[ExecStatePy]:
    ex: Optional[ExecStatePy] = init_exec(w)
    for o in path:
        if ex is None:
            return None
        ex = step_exec(w, ex, o)
    return ex


def eval_num_interval(box: Sequence[Tuple[int, int]], expr: Any) -> Tuple[int, int]:
    tag = expr[0]
    if tag == "const":
        return (expr[1], expr[1])
    if tag == "var":
        idx, coeff = expr[1], expr[2]
        lo, hi = box[idx] if 0 <= idx < len(box) else (-SCALE, SCALE)
        ps = (lo * coeff, hi * coeff)
        return (tdiv(min(ps), SCALE), tdiv(max(ps), SCALE))
    if tag == "add":
        a, b = eval_num_interval(box, expr[1]), eval_num_interval(box, expr[2])
        return (a[0] + b[0], a[1] + b[1])
    if tag == "sub":
        a, b = eval_num_interval(box, expr[1]), eval_num_interval(box, expr[2])
        return (a[0] - b[1], a[1] - b[0])
    if tag == "mul":
        a, b = eval_num_interval(box, expr[1]), eval_num_interval(box, expr[2])
        ps = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
        return (tdiv(min(ps), SCALE), tdiv(max(ps), SCALE))
    if tag == "abs":
        lo, hi = eval_num_interval(box, expr[1])
        alo = lo if lo >= 0 else (-hi if hi <= 0 else 0)
        ahi = max(abs(lo), abs(hi))
        return (alo, ahi)
    if tag == "max":
        a, b = eval_num_interval(box, expr[1]), eval_num_interval(box, expr[2])
        return (max(a[0], b[0]), max(a[1], b[1]))
    if tag == "min":
        a, b = eval_num_interval(box, expr[1]), eval_num_interval(box, expr[2])
        return (min(a[0], b[0]), min(a[1], b[1]))
    if tag == "divNat":
        k = expr[2]
        if k == 0:
            return (0, 0)
        lo, hi = eval_num_interval(box, expr[1])
        return (tdiv(lo, k), tdiv(hi, k))
    if tag == "nudge":
        a, b = eval_num_interval(box, expr[1]), eval_num_interval(box, expr[2])
        return (clamp_b(a[0] + b[0]), clamp_b(a[1] + b[1]))
    if tag == "blend":
        return (-SCALE, SCALE)
    if tag == "ite":
        c = eval_bool_interval(box, expr[1])
        if c == "alwaysTrue":
            return eval_num_interval(box, expr[2])
        if c == "alwaysFalse":
            return eval_num_interval(box, expr[3])
        t, f = eval_num_interval(box, expr[2]), eval_num_interval(box, expr[3])
        return (min(t[0], f[0]), max(t[1], f[1]))
    return (-SCALE, SCALE)


def eval_bool_interval(box: Sequence[Tuple[int, int]], expr: Any) -> str:
    tag = expr[0]
    if tag == "bconst":
        return "alwaysTrue" if expr[1] else "alwaysFalse"
    if tag == "cmp":
        op = expr[1]
        a, b = eval_num_interval(box, expr[2]), eval_num_interval(box, expr[3])
        if op == "gte":
            return "alwaysTrue" if a[0] >= b[1] else ("alwaysFalse" if a[1] < b[0] else "unknown")
        if op == "lte":
            return "alwaysTrue" if a[1] <= b[0] else ("alwaysFalse" if a[0] > b[1] else "unknown")
        if op == "gt":
            return "alwaysTrue" if a[0] > b[1] else ("alwaysFalse" if a[1] <= b[0] else "unknown")
        if op == "lt":
            return "alwaysTrue" if a[1] < b[0] else ("alwaysFalse" if a[0] >= b[1] else "unknown")
        if op == "eq":
            if a[0] == a[1] == b[0] == b[1]:
                return "alwaysTrue"
            if a[1] < b[0] or b[1] < a[0]:
                return "alwaysFalse"
            return "unknown"
        if op == "neq":
            if a[1] < b[0] or b[1] < a[0]:
                return "alwaysTrue"
            if a[0] == a[1] == b[0] == b[1]:
                return "alwaysFalse"
            return "unknown"
    if tag == "and":
        a, b = eval_bool_interval(box, expr[1]), eval_bool_interval(box, expr[2])
        if a == "alwaysFalse" or b == "alwaysFalse":
            return "alwaysFalse"
        if a == "alwaysTrue" and b == "alwaysTrue":
            return "alwaysTrue"
        return "unknown"
    if tag == "or":
        a, b = eval_bool_interval(box, expr[1]), eval_bool_interval(box, expr[2])
        if a == "alwaysTrue" or b == "alwaysTrue":
            return "alwaysTrue"
        if a == "alwaysFalse" and b == "alwaysFalse":
            return "alwaysFalse"
        return "unknown"
    if tag == "not":
        a = eval_bool_interval(box, expr[1])
        if a == "alwaysTrue": return "alwaysFalse"
        if a == "alwaysFalse": return "alwaysTrue"
        return "unknown"
    return "unknown"


def effect_max_abs_delta(box: Sequence[Tuple[int, int]], tv: int, expr: Any) -> int:
    if expr[0] == "nudge" and expr[1][0] == "var" and expr[1][1] == tv and expr[1][2] == SCALE:
        dlo, dhi = eval_num_interval(box, expr[2])
        return max(abs(dlo), abs(dhi))
    vlo, vhi = box[tv] if 0 <= tv < len(box) else (-SCALE, SCALE)
    elo, ehi = eval_num_interval(box, expr)
    elo, ehi = clamp_b(elo), clamp_b(ehi)
    return max(abs(ehi - vlo), abs(elo - vhi))


def state_l1_dist(weights: Sequence[int], s1: Sequence[int], s2: Sequence[int]) -> int:
    return sum(abs(weights[i]) * abs(s1[i] - s2[i]) for i in range(min(len(weights), len(s1), len(s2))))


def state_dirac_sq(weights: Sequence[int], s1: Sequence[int], s2: Sequence[int]) -> int:
    return sum((weights[i] ** 2) * ((s1[i] - s2[i]) ** 2) for i in range(min(len(weights), len(s1), len(s2))))


# ============================================================================
# DAG Analysis, Sound Interval Enclosure & Witness Synthesis
# ============================================================================

def compute_dag_analysis(w: StoryworldIR) -> Dict[str, Any]:
    n = len(w.encounters)
    adj: List[Set[int]] = [set() for _ in range(n)]
    indeg = [0] * n
    explicit_edge_count = 0
    wild_reaction_count = 0
    for enc in w.encounters:
        for opt in enc.options:
            for rxn in opt.reactions:
                if rxn.consequence is not None and 0 <= rxn.consequence < n:
                    explicit_edge_count += 1
                    if rxn.consequence not in adj[enc.idx]:
                        adj[enc.idx].add(rxn.consequence)
                        indeg[rxn.consequence] += 1
                else:
                    wild_reaction_count += 1

    # Kahn topological sort
    q = collections.deque(i for i in range(n) if indeg[i] == 0)
    topo: List[int] = []
    indeg_work = list(indeg)
    while q:
        u = q.popleft()
        topo.append(u)
        for v in sorted(adj[u]):
            indeg_work[v] -= 1
            if indeg_work[v] == 0:
                q.append(v)

    is_acyclic = (len(topo) == n)
    ranks = [0] * n
    cycle_edges: List[Tuple[str, str]] = []
    if is_acyclic:
        for r, u in enumerate(topo):
            ranks[u] = r
    else:
        # Best-effort BFS ranking + collect explicit back-edges
        bfs_order: List[int] = []
        seen_bfs: Set[int] = set()
        bq = collections.deque([w.start_encounter])
        seen_bfs.add(w.start_encounter)
        while bq:
            u = bq.popleft()
            bfs_order.append(u)
            for v in sorted(adj[u]):
                if v not in seen_bfs:
                    seen_bfs.add(v)
                    bq.append(v)
        for i in range(n):
            if i not in seen_bfs:
                bfs_order.append(i)
        for r, u in enumerate(bfs_order):
            ranks[u] = r
        for u in range(n):
            for v in sorted(adj[u]):
                if ranks[u] >= ranks[v]:
                    cycle_edges.append((w.encounters[u].id, w.encounters[v].id))

    # Shortest BFS depth from start on explicit graph
    depths: Dict[int, int] = {w.start_encounter: 0}
    bq = collections.deque([w.start_encounter])
    while bq:
        u = bq.popleft()
        for v in sorted(adj[u]):
            if v not in depths:
                depths[v] = depths[u] + 1
                bq.append(v)

    # Longest path depth (for acyclic DAG) or max BFS depth
    longest = dict(depths)
    if is_acyclic:
        longest_dag = {w.start_encounter: 0}
        for u in topo:
            if u not in longest_dag:
                continue
            for v in adj[u]:
                longest_dag[v] = max(longest_dag.get(v, 0), longest_dag[u] + 1)
        longest = longest_dag

    return {
        "adj": adj,
        "is_acyclic": is_acyclic,
        "ranks": ranks,
        "cycle_edges": cycle_edges,
        "bfs_depths": depths,
        "longest_depths": longest,
        "explicit_edge_count": explicit_edge_count,
        "wild_reaction_count": wild_reaction_count,
    }


def compute_sound_enclosure(w: StoryworldIR, max_iters: int = 8) -> List[List[Tuple[int, int]]]:
    """Compute a sound inductive interval enclosure `boxes[eid]` matching `checkSoundEnclosure`."""
    n_enc = len(w.encounters)
    n_var = len(w.vars)
    full: List[Tuple[int, int]] = [(-SCALE, SCALE)] * n_var
    init_box: List[Tuple[int, int]] = [(clamp_b(v.init_val), clamp_b(v.init_val)) for v in w.vars]
    # Unreached encounters start with None (empty), then widen if needed; we finalize empty -> init_box
    boxes: List[Optional[List[Tuple[int, int]]]] = [None] * n_enc
    boxes[w.start_encounter] = list(init_box)

    def join_box(a: Optional[List[Tuple[int, int]]], b: List[Tuple[int, int]]) -> Tuple[List[Tuple[int, int]], bool]:
        if a is None:
            return list(b), True
        changed = False
        out = []
        for (alo, ahi), (blo, bhi) in zip(a, b):
            nlo = min(alo, blo)
            nhi = max(ahi, bhi)
            if nlo != alo or nhi != ahi:
                changed = True
            out.append((nlo, nhi))
        return out, changed

    def apply_effs_box(b: List[Tuple[int, int]], effs: Sequence[EffectIR]) -> List[Tuple[int, int]]:
        cur = list(b)
        for eff in effs:
            if eff.kind == "bnum" and 0 <= eff.target < n_var:
                lo, hi = eval_num_interval(cur, eff.expr)
                cur[eff.target] = (clamp_b(lo), clamp_b(hi))
        return cur

    for it in range(max_iters):
        changed_any = False
        for u in range(n_enc):
            bu = boxes[u]
            if bu is None:
                continue
            enc = w.encounters[u]
            for opt in enc.options:
                for rxn in opt.reactions:
                    post = apply_effs_box(bu, rxn.effects)
                    if rxn.consequence is not None and 0 <= rxn.consequence < n_enc:
                        nb, ch = join_box(boxes[rxn.consequence], post)
                        boxes[rxn.consequence] = nb
                        changed_any = changed_any or ch
                    else:
                        # Wild transition: conservatively join into all encounters (or widen immediately)
                        for v in range(n_enc):
                            nb, ch = join_box(boxes[v], post)
                            boxes[v] = nb
                            changed_any = changed_any or ch
        if not changed_any:
            break
        # Widen to full box if still changing on last iteration to guarantee inductive soundness
        if it == max_iters - 1:
            for u in range(n_enc):
                if boxes[u] is not None:
                    boxes[u] = list(full)

    # Final pass: guarantee every encounter has a box and verify inductive closure (widen any unclosed target)
    final_boxes: List[List[Tuple[int, int]]] = [
        list(b) if b is not None else list(init_box) for b in boxes
    ]
    # Closure verification loop (guarantees `checkSoundEnclosure = true` in Lean!)
    for _ in range(n_enc + 2):
        fixed = True
        for u in range(n_enc):
            bu = final_boxes[u]
            for opt in w.encounters[u].options:
                for rxn in opt.reactions:
                    post = apply_effs_box(bu, rxn.effects)
                    targets = (
                        [rxn.consequence]
                        if (rxn.consequence is not None and 0 <= rxn.consequence < n_enc)
                        else list(range(n_enc))
                    )
                    for dst in targets:
                        bd = final_boxes[dst]
                        for i in range(n_var):
                            if post[i][0] < bd[i][0] or post[i][1] > bd[i][1]:
                                bd[i] = (-SCALE, SCALE)
                                fixed = False
        if fixed:
            break
    return final_boxes


def _gate_deficit(state: Sequence[int], expr: Any) -> int:
    """Heuristic metric distance deficit (0 iff `eval_bool(state, expr) == True`)."""
    if eval_bool(state, expr):
        return 0
    tag = expr[0]
    if tag == "bconst":
        return SCALE * 10
    if tag == "cmp":
        op, a, b = expr[1], eval_num(state, expr[2]), eval_num(state, expr[3])
        if op == "gte": return max(0, b - a)
        if op == "gt":  return max(0, b - a + 1)
        if op == "lte": return max(0, a - b)
        if op == "lt":  return max(0, a - b + 1)
        if op == "eq":  return abs(a - b)
        if op == "neq": return 1 if a == b else 0
    if tag == "and":
        return _gate_deficit(state, expr[1]) + _gate_deficit(state, expr[2])
    if tag == "or":
        return min(_gate_deficit(state, expr[1]), _gate_deficit(state, expr[2]))
    if tag == "not":
        return SCALE
    return SCALE


def synthesize_witnesses(
    w: StoryworldIR,
    dag: Dict[str, Any],
    max_states_per_enc: int = 28,
    random_rollouts: int = 350,
    seed: int = 2026,
) -> Dict[str, Any]:
    """
    Synthesize concrete legal execution witnesses for:
      - Check 1: Every encounter's metric attainability
      - Check 2: Every gated option's attainability
      - Check 3: Every multi-reaction option's inclination relevance (reachable & bounded-box flips)
    """
    n_enc = len(w.encounters)
    n_var = len(w.vars)
    weights = [v.weight for v in w.vars]
    ex0 = init_exec(w)

    enc_witness: Dict[int, List[int]] = {}
    gated_witness: Dict[Tuple[int, int], List[int]] = {}
    # Store diverse reached ExecStatePy + paths per encounter for Check 2 & Check 3
    reached_samples: Dict[int, List[Tuple[ExecStatePy, List[int]]]] = collections.defaultdict(list)
    seen_state_sigs: Dict[int, Set[Tuple[int, ...]]] = collections.defaultdict(set)
    observed_depths: Dict[int, int] = {w.start_encounter: 0}

    # Collect variables that appear in any encounter acceptability or option gate (salient coordinates)
    salient_vars: Set[int] = set()
    for enc in w.encounters:
        expr_vars_bool(enc.acceptability, salient_vars)
        for opt in enc.options:
            expr_vars_bool(opt.visibility, salient_vars)
            expr_vars_bool(opt.performability, salient_vars)
    salient_list = sorted(salient_vars)

    def record(ex: ExecStatePy, path: List[int]) -> bool:
        eid = ex.current_enc
        enc = w.encounters[eid]
        if eid not in observed_depths or len(path) < observed_depths[eid]:
            observed_depths[eid] = len(path)
        turn_ok = (enc.earliest_turn <= ex.turn) and (enc.latest_turn == 0 or ex.turn <= enc.latest_turn)
        acc_ok = eval_bool(ex.state, enc.acceptability)
        if turn_ok and acc_ok and eid not in enc_witness:
            enc_witness[eid] = list(path)
        if acc_ok:
            for oid, opt in enumerate(enc.options):
                if is_gated_option(opt) and (eid, oid) not in gated_witness:
                    if is_option_legal(ex.state, opt):
                        gated_witness[(eid, oid)] = list(path)

        # Keep diverse states per encounter
        sig = ex.state
        if sig in seen_state_sigs[eid]:
            return False
        bucket = reached_samples[eid]
        if len(bucket) < max_states_per_enc:
            seen_state_sigs[eid].add(sig)
            bucket.append((ex, list(path)))
            return True
        # Replace if strictly extremal along some salient variable
        if salient_list:
            for v_idx in salient_list:
                cur_vals = [b[0].state[v_idx] for b in bucket]
                if ex.state[v_idx] > max(cur_vals) or ex.state[v_idx] < min(cur_vals):
                    seen_state_sigs[eid].add(sig)
                    bucket.append((ex, list(path)))
                    return True
        return False

    # Phase 1: Breadth-first diverse state-space exploration
    record(ex0, [])
    queue: collections.deque[Tuple[ExecStatePy, List[int]]] = collections.deque([(ex0, [])])
    max_depth_cap = max(40, n_enc + 10)
    expansions = 0
    max_expansions = max(6000, n_enc * 90)

    while queue and expansions < max_expansions:
        ex, path = queue.popleft()
        if len(path) >= max_depth_cap:
            continue
        enc = w.encounters[ex.current_enc]
        if enc.is_ending or not enc.options:
            continue
        expansions += 1
        for oid in range(len(enc.options)):
            nx = step_exec(w, ex, oid)
            if nx is None:
                continue
            npath = path + [oid]
            added = record(nx, npath)
            if added:
                queue.append((nx, npath))

    # Phase 2: Randomized + biased rollouts (great for deep wild-spool or long 100+ encounter worlds)
    rng = random.Random(seed)
    all_gated_targets = [
        (e.idx, oid)
        for e in w.encounters
        for oid, o in enumerate(e.options)
        if is_gated_option(o)
    ]

    def missing_targets() -> Tuple[List[int], List[Tuple[int, int]]]:
        m_enc = [i for i in range(n_enc) if i not in enc_witness]
        m_opt = [pair for pair in all_gated_targets if pair not in gated_witness]
        return m_enc, m_opt

    m_enc, m_opt = missing_targets()
    if m_enc or m_opt:
        for r_i in range(random_rollouts):
            ex = ex0
            path: List[int] = []
            # Alternate between uniform random and directional option biases (e.g. always-first, always-last, biased)
            bias_mode = r_i % 6
            for _ in range(max_depth_cap):
                enc = w.encounters[ex.current_enc]
                if not enc.options:
                    break
                legal_oids = [oid for oid, o in enumerate(enc.options) if is_option_legal(ex.state, o)]
                if not legal_oids:
                    break
                if bias_mode == 0:
                    oid = rng.choice(legal_oids)
                elif bias_mode == 1:
                    # Prefer gated options when unlocked
                    gated_legal = [oid for oid in legal_oids if is_gated_option(enc.options[oid])]
                    oid = rng.choice(gated_legal) if gated_legal else rng.choice(legal_oids)
                elif bias_mode == 2:
                    oid = legal_oids[0] if rng.random() < 0.75 else rng.choice(legal_oids)
                elif bias_mode == 3:
                    oid = legal_oids[-1] if rng.random() < 0.75 else rng.choice(legal_oids)
                elif bias_mode == 4:
                    oid = legal_oids[len(legal_oids) // 2] if rng.random() < 0.75 else rng.choice(legal_oids)
                else:
                    # Maximize L1 distance from initial state (pushes toward extreme secret corners!)
                    scored = []
                    for c_oid in legal_oids:
                        cand = step_exec(w, ex, c_oid)
                        if cand is not None:
                            scored.append((state_l1_dist(weights, ex0.state, cand.state), c_oid))
                    if scored:
                        scored.sort(reverse=True)
                        top_k = scored[: max(1, min(2, len(scored)))]
                        oid = rng.choice(top_k)[1]
                    else:
                        oid = rng.choice(legal_oids)
                nx = step_exec(w, ex, oid)
                if nx is None:
                    break
                path.append(oid)
                ex = nx
                record(ex, path)
            if r_i % 25 == 24:
                m_enc, m_opt = missing_targets()
                if not m_enc and not m_opt:
                    break

    # Phase 3: Targeted Metric-Guided Beam Search for any remaining unwitnessed encounters or gated options
    m_enc, m_opt = missing_targets()
    if m_enc or m_opt:
        # Build reverse graph distances on explicit graph to guide beam toward target encounter
        rev: List[Set[int]] = [set() for _ in range(n_enc)]
        for u, nbrs in enumerate(dag["adj"]):
            for v in nbrs:
                rev[v].add(u)

        def rev_dist_to(target_eid: int) -> Dict[int, int]:
            rd = {target_eid: 0}
            dq = collections.deque([target_eid])
            while dq:
                cur = dq.popleft()
                for p in rev[cur]:
                    if p not in rd:
                        rd[p] = rd[cur] + 1
                        dq.append(p)
            return rd

        def targeted_beam(target_eid: int, target_gate: Any, beam_width: int = 24, max_steps: int = 75) -> Optional[List[int]]:
            rd = rev_dist_to(target_eid)
            is_wild_world = dag["wild_reaction_count"] > 0
            # Seed beam from initial state + any already-reached ancestor states
            frontier: List[Tuple[int, int, int, ExecStatePy, List[int]]] = []
            counter = 0

            def score_item(ex: ExecStatePy) -> Tuple[int, int]:
                gdist = rd.get(ex.current_enc, 999 if not is_wild_world else 5)
                deficit = _gate_deficit(ex.state, target_gate)
                return (0 if ex.current_enc == target_eid else 1, gdist * SCALE + deficit)

            sc0 = score_item(ex0)
            frontier.append((sc0[0], sc0[1], counter, ex0, []))
            counter += 1
            for anc_eid in rd:
                for ex_s, p_s in reached_samples.get(anc_eid, [])[:4]:
                    sc = score_item(ex_s)
                    frontier.append((sc[0], sc[1], counter, ex_s, p_s))
                    counter += 1

            visited_beam: Set[Tuple[int, Tuple[int, ...]]] = set()
            for _ in range(max_steps):
                frontier.sort(key=lambda t: (t[0], t[1], len(t[4])))
                frontier = frontier[:beam_width]
                next_frontier: List[Tuple[int, int, int, ExecStatePy, List[int]]] = []
                for _, _, _, ex, path in frontier:
                    if ex.current_enc == target_eid and eval_bool(ex.state, target_gate):
                        enc_t = w.encounters[target_eid]
                        turn_ok = (enc_t.earliest_turn <= ex.turn) and (enc_t.latest_turn == 0 or ex.turn <= enc_t.latest_turn)
                        if turn_ok:
                            return path
                    enc = w.encounters[ex.current_enc]
                    if not enc.options or len(path) >= max_depth_cap:
                        continue
                    for oid in range(len(enc.options)):
                        nx = step_exec(w, ex, oid)
                        if nx is None:
                            continue
                        if not is_wild_world and nx.current_enc not in rd:
                            continue
                        key = (nx.current_enc, nx.state)
                        if key in visited_beam:
                            continue
                        visited_beam.add(key)
                        npath = path + [oid]
                        record(nx, npath)
                        if nx.current_enc == target_eid and eval_bool(nx.state, target_gate):
                            enc_t = w.encounters[target_eid]
                            turn_ok = (enc_t.earliest_turn <= nx.turn) and (enc_t.latest_turn == 0 or nx.turn <= enc_t.latest_turn)
                            if turn_ok:
                                return npath
                        sc = score_item(nx)
                        next_frontier.append((sc[0], sc[1], counter, nx, npath))
                        counter += 1
                if not next_frontier:
                    break
                frontier = next_frontier
            return None

        for eid in m_enc:
            enc = w.encounters[eid]
            p = targeted_beam(eid, enc.acceptability)
            if p is not None:
                enc_witness[eid] = p

        for eid, oid in m_opt:
            if (eid, oid) in gated_witness:
                continue
            enc = w.encounters[eid]
            opt = enc.options[oid]
            combined = ("and", enc.acceptability, ("and", opt.visibility, opt.performability))
            p = targeted_beam(eid, combined)
            if p is not None:
                gated_witness[(eid, oid)] = p

    # Compute Check 3: Inclination Formula Relevance witnesses
    mutated_vars: Set[int] = set()
    for enc in w.encounters:
        for opt in enc.options:
            for rxn in opt.reactions:
                for eff in rxn.effects:
                    if eff.kind == "bnum":
                        mutated_vars.add(eff.target)

    flip_witnesses: Dict[Tuple[int, int], Tuple[Tuple[int, ...], Tuple[int, ...], str]] = {}
    reachable_flip_paths: Dict[Tuple[int, int], Tuple[List[int], List[int]]] = {}
    irrelevant_options: List[Dict[str, Any]] = []
    unscoped_reactions: List[Dict[str, Any]] = []
    dead_reactions: List[Dict[str, Any]] = []
    const_multi_reactions: List[Dict[str, Any]] = []

    probe_rng = random.Random(seed + 99)
    init_state_list = list(ex0.state)

    for enc in w.encounters:
        samples = reached_samples.get(enc.idx, [])
        for oid, opt in enumerate(enc.options):
            for r_i, rxn in enumerate(opt.reactions):
                rvars: Set[int] = set()
                expr_vars_num(rxn.desirability, rvars)
                if len(opt.reactions) >= 2 and not rvars:
                    const_multi_reactions.append({"encounter": enc.id, "option": opt.id, "reaction": rxn.id})
                bad_v = [v for v in sorted(rvars) if v >= n_var or v not in mutated_vars]
                if bad_v:
                    unscoped_reactions.append({
                        "encounter": enc.id,
                        "option": opt.id,
                        "reaction": rxn.id,
                        "unmutated_or_invalid_vars": [w.vars[v].id if v < n_var else str(v) for v in bad_v],
                    })

            if len(opt.reactions) < 2:
                continue

            # 1) Check actual reached states at `enc` first (strongest: reachable winner flip!)
            winners_seen: Dict[int, Tuple[Tuple[int, ...], List[int]]] = {}
            for ex_s, p_s in samples:
                win = select_reaction_idx(ex_s.state, opt.reactions)
                if win is not None and win not in winners_seen:
                    winners_seen[win] = (ex_s.state, p_s)
            if len(winners_seen) >= 2:
                w_keys = sorted(winners_seen.keys())
                s1, p1 = winners_seen[w_keys[0]]
                s2, p2 = winners_seen[w_keys[1]]
                flip_witnesses[(enc.idx, oid)] = (s1, s2, "reachable_trace")
                reachable_flip_paths[(enc.idx, oid)] = (p1, p2)

            # 2) Track winnable reactions & find bounded-state flip if not yet found
            opt_vars: Set[int] = set()
            for rxn in opt.reactions:
                expr_vars_num(rxn.desirability, opt_vars)
            ov_list = sorted(v for v in opt_vars if v < n_var)

            winnable: Dict[int, Tuple[int, ...]] = {k: v[0] for k, v in winners_seen.items()}
            base_state = samples[0][0].state if samples else tuple(init_state_list)

            def try_state(st_tuple: Tuple[int, ...]) -> None:
                win = select_reaction_idx(st_tuple, opt.reactions)
                if win is not None and win not in winnable:
                    winnable[win] = st_tuple

            try_state(base_state)
            try_state(tuple(init_state_list))
            # Coordinate-extremum & sign-flip probes over referenced variables
            if ov_list:
                for val in (-SCALE, -SCALE // 2, 0, SCALE // 2, SCALE):
                    st = list(base_state)
                    for v in ov_list:
                        st[v] = val
                    try_state(tuple(st))
                # Single-variable sweeps
                for v in ov_list:
                    for val in (-SCALE, -SCALE // 2, 0, SCALE // 2, SCALE):
                        st = list(base_state)
                        st[v] = val
                        try_state(tuple(st))
                # Pairwise opposite corners for small variable sets
                if len(ov_list) <= 6:
                    for mask in range(1 << len(ov_list)):
                        st = list(base_state)
                        for bi, v in enumerate(ov_list):
                            st[v] = SCALE if (mask >> bi) & 1 else -SCALE
                        try_state(tuple(st))
                        if len(winnable) == len(opt.reactions):
                            break
                # Random corner & interior probes if still missing any winner
                if len(winnable) < len(opt.reactions):
                    for _ in range(96):
                        st = list(base_state)
                        for v in ov_list:
                            st[v] = probe_rng.choice((-SCALE, -7500, -5000, -2500, 0, 2500, 5000, 7500, SCALE))
                        try_state(tuple(st))
                        if len(winnable) == len(opt.reactions):
                            break

            if (enc.idx, oid) not in flip_witnesses and len(winnable) >= 2:
                w_keys = sorted(winnable.keys())
                flip_witnesses[(enc.idx, oid)] = (winnable[w_keys[0]], winnable[w_keys[1]], "bounded_state")

            if (enc.idx, oid) not in flip_witnesses:
                irrelevant_options.append({
                    "encounter": enc.id,
                    "option": opt.id,
                    "reaction_count": len(opt.reactions),
                    "winnable_reactions": [opt.reactions[k].id for k in sorted(winnable.keys())],
                    "referenced_vars": [w.vars[v].id for v in ov_list],
                })
            for r_i, rxn in enumerate(opt.reactions):
                if r_i not in winnable:
                    dead_reactions.append({
                        "encounter": enc.id,
                        "option": opt.id,
                        "reaction": rxn.id,
                    })

    return {
        "enc_witness": enc_witness,
        "gated_witness": gated_witness,
        "observed_depths": observed_depths,
        "flip_witnesses": flip_witnesses,
        "reachable_flip_paths": reachable_flip_paths,
        "irrelevant_options": irrelevant_options,
        "unscoped_reactions": unscoped_reactions,
        "const_multi_reactions": const_multi_reactions,
        "dead_reactions": dead_reactions,
        "reached_samples": reached_samples,
    }


# ============================================================================
# Full Thoroughness Audit & Lean 4 Code Generation
# ============================================================================

def audit_storyworld_full(
    w: StoryworldIR,
    max_coord_num: int = 6,
    max_coord_den: int = 1,
    min_step_num: int = 1,
    min_step_den: int = 20,
    max_dirac_num: int = 36,
    max_dirac_den: int = 1,
    require_acyclic: bool = True,
    seed: int = 2026,
) -> Dict[str, Any]:
    dag = compute_dag_analysis(w)
    synth = synthesize_witnesses(w, dag, seed=seed)
    enclosure = compute_sound_enclosure(w)

    n_enc = len(w.encounters)
    n_var = len(w.vars)
    weights = [v.weight for v in w.vars]
    ex0 = init_exec(w)

    # Combine explicit BFS depths and observed wild depths
    depths_list: List[int] = []
    for i in range(n_enc):
        if i in dag["bfs_depths"]:
            depths_list.append(dag["bfs_depths"][i])
        elif i in synth["observed_depths"]:
            depths_list.append(synth["observed_depths"][i])
        else:
            depths_list.append(0)

    # Effective DAG horizon H >= 1
    max_explicit_depth = max(dag["longest_depths"].values(), default=0)
    max_observed_depth = max(synth["observed_depths"].values(), default=0)
    horizon = max(1, max_explicit_depth, max_observed_depth)

    # Check 1 breakdown: Encounters + Metric Distances + Provable Obstructions
    enc_reports = []
    unattainable_encs = []
    proven_obstructed_encs: List[int] = []
    for enc in w.encounters:
        eid = enc.idx
        if eid in synth["enc_witness"]:
            path = synth["enc_witness"][eid]
            # Trace step-by-step metric distance
            ex = ex0
            cum_l1 = 0
            for o in path:
                nx = step_exec(w, ex, o)
                assert nx is not None
                cum_l1 += state_l1_dist(weights, ex.state, nx.state)
                ex = nx
            end_l1 = state_l1_dist(weights, ex0.state, ex.state)
            end_dirac_sq = state_dirac_sq(weights, ex0.state, ex.state)
            enc_reports.append({
                "idx": eid,
                "id": enc.id,
                "status": "ATTAINABLE",
                "steps": len(path),
                "depth": depths_list[eid],
                "endpoint_l1": end_l1,
                "cumulative_l1": cum_l1,
                "endpoint_dirac_sq": end_dirac_sq,
                "path": path,
            })
        else:
            abs_full = eval_bool_interval([(-SCALE, SCALE)] * n_var, enc.acceptability)
            abs_box = eval_bool_interval(enclosure[eid], enc.acceptability)
            if abs_full == "alwaysFalse":
                reason = "PROVEN_OUT_OF_BOUNDS_METRIC_OBSTRUCTION"
                proven_obstructed_encs.append(eid)
            elif abs_box == "alwaysFalse":
                reason = "PROVEN_DAG_ENCLOSURE_METRIC_OBSTRUCTION"
                proven_obstructed_encs.append(eid)
            elif eid not in dag["bfs_depths"] and dag["wild_reaction_count"] == 0:
                reason = "DAG_UNREACHABLE"
            else:
                reason = "UNWITNESSED_WITHIN_SEARCH_BUDGET"
            rec = {"idx": eid, "id": enc.id, "status": reason, "depth": depths_list[eid]}
            enc_reports.append(rec)
            unattainable_encs.append(rec)

    # Check 2 breakdown: Gated Options + Provable Obstructions + Vacuity Check
    gated_reports = []
    unattainable_gated = []
    proven_obstructed_gated: List[Tuple[int, int]] = []
    vacuous_gated = []
    for enc in w.encounters:
        for oid, opt in enumerate(enc.options):
            if not is_gated_option(opt):
                continue
            combined_gate = ("and", opt.visibility, opt.performability)
            abs_full = eval_bool_interval([(-SCALE, SCALE)] * n_var, combined_gate)
            if abs_full == "alwaysTrue":
                vacuous_gated.append({"encounter": enc.id, "option": opt.id})
            if (enc.idx, oid) in synth["gated_witness"]:
                path = synth["gated_witness"][(enc.idx, oid)]
                ex = run_trace(w, path)
                assert ex is not None
                l1_d = state_l1_dist(weights, ex0.state, ex.state)
                opened_from_closed = not is_option_legal(ex0.state, opt)
                gated_reports.append({
                    "enc_idx": enc.idx,
                    "opt_idx": oid,
                    "encounter": enc.id,
                    "option": opt.id,
                    "status": "ATTAINABLE",
                    "steps": len(path),
                    "endpoint_l1": l1_d,
                    "requires_metric_travel": opened_from_closed and l1_d > 0,
                    "vacuously_true": abs_full == "alwaysTrue",
                    "path": path,
                })
            else:
                abs_box = eval_bool_interval(enclosure[enc.idx], combined_gate)
                if abs_full == "alwaysFalse":
                    reason = "PROVEN_OUT_OF_BOUNDS_METRIC_OBSTRUCTION"
                    proven_obstructed_gated.append((enc.idx, oid))
                elif abs_box == "alwaysFalse":
                    reason = "PROVEN_DAG_ENCLOSURE_METRIC_OBSTRUCTION"
                    proven_obstructed_gated.append((enc.idx, oid))
                else:
                    reason = "UNWITNESSED_WITHIN_SEARCH_BUDGET"
                rec = {
                    "enc_idx": enc.idx,
                    "opt_idx": oid,
                    "encounter": enc.id,
                    "option": opt.id,
                    "status": reason,
                }
                gated_reports.append(rec)
                unattainable_gated.append(rec)

    # Check 4 breakdown: Effect Proportionality Along the DAG
    full_box = [(-SCALE, SCALE)] * n_var
    overshoot_effects = []
    dirac_violations = []
    stagnant_reactions = []
    max_coord_ratio = 0.0
    max_dirac_ratio = 0.0
    for enc in w.encounters:
        du = depths_list[enc.idx]
        for opt in enc.options:
            for rxn in opt.reactions:
                if rxn.consequence is None:
                    span = 1
                else:
                    dv = depths_list[rxn.consequence] if 0 <= rxn.consequence < n_enc else du + 1
                    diff = abs(dv - du)
                    span = 1 if diff == 0 else diff

                d_sq_max = 0
                w_sq_sum = 0
                max_l1 = 0
                has_bnum = False
                for eff in rxn.effects:
                    if eff.kind != "bnum":
                        continue
                    has_bnum = True
                    d_max = effect_max_abs_delta(full_box, eff.target, eff.expr)
                    wt = w.vars[eff.target].weight if 0 <= eff.target < n_var else 4
                    d_sq_max += (wt * wt) * (d_max * d_max)
                    w_sq_sum += wt * wt
                    max_l1 += abs(wt) * d_max
                    ratio = (horizon * d_max) / (span * SCALE)
                    if ratio > max_coord_ratio:
                        max_coord_ratio = ratio
                    if horizon * d_max * max_coord_den > max_coord_num * span * SCALE:
                        overshoot_effects.append({
                            "encounter": enc.id,
                            "option": opt.id,
                            "reaction": rxn.id,
                            "var": w.vars[eff.target].id if eff.target < n_var else str(eff.target),
                            "max_abs_delta": round(d_max / SCALE, 4),
                            "horizon": horizon,
                            "dag_span": span,
                            "horizon_scaled_delta": round(ratio, 4),
                            "limit": round(max_coord_num / max_coord_den, 4),
                        })
                if w_sq_sum > 0:
                    dratio = (horizon * horizon * d_sq_max) / (span * span * w_sq_sum * SCALE * SCALE)
                    if dratio > max_dirac_ratio:
                        max_dirac_ratio = dratio
                    if (horizon * horizon * d_sq_max * max_dirac_den >
                            max_dirac_num * span * span * w_sq_sum * SCALE * SCALE):
                        dirac_violations.append({
                            "encounter": enc.id,
                            "option": opt.id,
                            "reaction": rxn.id,
                            "dirac_ratio": round(dratio, 4),
                            "limit": round(max_dirac_num / max_dirac_den, 4),
                        })
                if has_bnum and (horizon * max_l1 * min_step_den < min_step_num * span * SCALE):
                    stagnant_reactions.append({
                        "encounter": enc.id,
                        "option": opt.id,
                        "reaction": rxn.id,
                        "max_l1_step": round(max_l1 / (4 * SCALE), 6),
                        "horizon": horizon,
                        "dag_span": span,
                    })

    # Standards Checks (First-Pass Zero-Defect & Production Density)
    spools_valid = (
        bool(w.spools)
        and any(sp.starts_active for sp in w.spools)
        and all(bool(sp.encounters) for sp in w.spools)
        and not w.dangling_spool_refs
    )
    consequences_valid = not w.dangling_consequences
    anti_softlock_failures = [
        e.id for e in w.encounters
        if not e.is_ending and e.options and all(is_gated_option(o) for o in e.options)
    ]
    has_fallback_ending = any(
        (e.is_ending or not e.options) and is_trivially_true(e.acceptability)
        for e in w.encounters
    )
    first_pass_ok = (
        bool(w.encounters)
        and spools_valid
        and consequences_valid
        and not anti_softlock_failures
        and has_fallback_ending
        and all(v.weight > 0 for v in w.vars)
    )

    non_end = [e for e in w.encounters if not e.is_ending and e.options]
    total_opts = sum(len(e.options) for e in w.encounters)
    total_rxns = sum(len(o.reactions) for e in w.encounters for o in e.options)
    total_effs = sum(len(r.effects) for e in w.encounters for o in e.options for r in o.reactions)
    p1_vars = sum(1 for v in w.vars if v.layer == "p1")
    p2_vars = sum(1 for v in w.vars if v.layer == "p2")

    check1_pass = len(unattainable_encs) == 0
    check2_pass = len(unattainable_gated) == 0
    check3_well_scoped = len(synth["unscoped_reactions"]) == 0 and len(synth["const_multi_reactions"]) == 0
    check3_decision_pass = len(synth["irrelevant_options"]) == 0
    check3_pass = check3_well_scoped and check3_decision_pass
    check4_effects_bounds_pass = (
        len(overshoot_effects) == 0
        and len(dirac_violations) == 0
        and len(stagnant_reactions) == 0
    )
    check4_pass = check4_effects_bounds_pass and ((not require_acyclic) or dag["is_acyclic"])
    all_pass = first_pass_ok and check1_pass and check2_pass and check3_pass and check4_pass

    return {
        "storyworld_title": w.title,
        "source_path": w.source_path,
        "config": {
            "max_coord_num": max_coord_num,
            "max_coord_den": max_coord_den,
            "min_step_num": min_step_num,
            "min_step_den": min_step_den,
            "max_dirac_num": max_dirac_num,
            "max_dirac_den": max_dirac_den,
            "require_acyclic": require_acyclic,
        },
        "summary": {
            "all_pass": all_pass,
            "first_pass_zero_defect": first_pass_ok,
            "check1_encounters_attainable": check1_pass,
            "check2_gated_options_attainable": check2_pass,
            "check3_inclinations_relevant": check3_pass,
            "check3_well_scoped": check3_well_scoped,
            "check3_decision_relevant": check3_decision_pass,
            "check4_effects_bounds_pass": check4_effects_bounds_pass,
            "check4_effects_proportionate_dag": check4_pass,
            "dag_acyclic": dag["is_acyclic"],
            "dag_horizon": horizon,
            "encounters": n_enc,
            "encounters_attainable": n_enc - len(unattainable_encs),
            "gated_options": len(gated_reports),
            "gated_options_attainable": len(gated_reports) - len(unattainable_gated),
            "vacuous_gated_options": len(vacuous_gated),
            "multi_reaction_options": sum(1 for e in w.encounters for o in e.options if len(o.reactions) >= 2),
            "decision_relevant_options": len(synth["flip_witnesses"]),
            "reachable_flip_options": len(synth["reachable_flip_paths"]),
            "dead_reactions": len(synth["dead_reactions"]),
            "overshoot_effects": len(overshoot_effects),
            "dirac_violations": len(dirac_violations),
            "stagnant_reactions": len(stagnant_reactions),
            "max_horizon_scaled_delta": round(max_coord_ratio, 4),
            "max_horizon_scaled_dirac_ratio": round(max_dirac_ratio, 4),
            "variables": n_var,
            "p1_variables": p1_vars,
            "p2_variables": p2_vars,
            "avg_options_per_non_ending": round(total_opts / len(non_end), 3) if non_end else 0.0,
            "avg_reactions_per_option": round(total_rxns / total_opts, 3) if total_opts else 0.0,
            "avg_effects_per_reaction": round(total_effs / total_rxns, 3) if total_rxns else 0.0,
        },
        "dag": {
            "is_acyclic": dag["is_acyclic"],
            "ranks": dag["ranks"],
            "depths": depths_list,
            "horizon": horizon,
            "cycle_edges": dag["cycle_edges"][:25],
            "explicit_edges": dag["explicit_edge_count"],
            "wild_reactions": dag["wild_reaction_count"],
        },
        "standards": {
            "spools_valid": spools_valid,
            "consequences_valid": consequences_valid,
            "anti_softlock_failures": anti_softlock_failures,
            "has_fallback_ending": has_fallback_ending,
            "dangling_consequences": w.dangling_consequences[:25],
            "dangling_spool_refs": w.dangling_spool_refs[:25],
        },
        "check1": {
            "pass": check1_pass,
            "unattainable": unattainable_encs[:40],
            "proven_obstructed_indices": proven_obstructed_encs,
            "witnesses": synth["enc_witness"],
            "reports": enc_reports,
        },
        "check2": {
            "pass": check2_pass,
            "unattainable": unattainable_gated[:40],
            "proven_obstructed_pairs": proven_obstructed_gated,
            "vacuous_gated": vacuous_gated[:40],
            "witnesses": synth["gated_witness"],
            "reports": gated_reports,
        },
        "check3": {
            "pass": check3_pass,
            "well_scoped": check3_well_scoped,
            "decision_relevant": check3_decision_pass,
            "const_multi_reactions": synth["const_multi_reactions"][:40],
            "unscoped_reactions": synth["unscoped_reactions"][:40],
            "irrelevant_options": synth["irrelevant_options"][:40],
            "dead_reactions": synth["dead_reactions"][:40],
            "flip_witnesses": synth["flip_witnesses"],
            "reachable_flip_paths": synth["reachable_flip_paths"],
        },
        "check4": {
            "pass": check4_pass,
            "overshoot_effects": overshoot_effects[:40],
            "dirac_violations": dirac_violations[:40],
            "stagnant_reactions": stagnant_reactions[:40],
        },
        "enclosure": enclosure,
    }


# ============================================================================
# Lean 4 Emitter (Generates Compilable, Kernel-Checked Lean 4 Module)
# ============================================================================

def emit_num_expr(expr: Any) -> str:
    tag = expr[0]
    if tag == "const":
        return f"(.const {lean_int(expr[1])})"
    if tag == "var":
        return f"(.var {expr[1]} {lean_int(expr[2])})"
    if tag in ("add", "sub", "mul", "max", "min", "nudge"):
        return f"(.{tag} {emit_num_expr(expr[1])} {emit_num_expr(expr[2])})"
    if tag == "abs":
        return f"(.abs {emit_num_expr(expr[1])})"
    if tag == "divNat":
        return f"(.divNat {emit_num_expr(expr[1])} {expr[2]})"
    if tag == "blend":
        return f"(.blend {emit_num_expr(expr[1])} {emit_num_expr(expr[2])} {emit_num_expr(expr[3])})"
    if tag == "ite":
        return f"(.ite {emit_bool_expr(expr[1])} {emit_num_expr(expr[2])} {emit_num_expr(expr[3])})"
    return "(.const 0)"


def emit_bool_expr(expr: Any) -> str:
    tag = expr[0]
    if tag == "bconst":
        return f"(.bconst {'true' if expr[1] else 'false'})"
    if tag == "cmp":
        return f"(.cmp .{expr[1]} {emit_num_expr(expr[2])} {emit_num_expr(expr[3])})"
    if tag in ("and", "or"):
        return f"(.{tag} {emit_bool_expr(expr[1])} {emit_bool_expr(expr[2])})"
    if tag == "not":
        return f"(.not {emit_bool_expr(expr[1])})"
    return "(.bconst true)"


def emit_effect(eff: EffectIR) -> str:
    if eff.kind == "bnum":
        return f".setBNumber {eff.target} {emit_num_expr(eff.expr)}"
    return f".setSpool {eff.target} {'true' if eff.active else 'false'}"


def emit_nat_list(xs: Sequence[int]) -> str:
    return "[" + ", ".join(str(x) for x in xs) + "]"


def emit_int_list(xs: Sequence[int]) -> str:
    return "[" + ", ".join(lean_int(x) for x in xs) + "]"


def _emit_chunked_list_defs(
    lines: List[str], base_name: str, elem_type: str, items: List[str], chunk_size: int = 12
) -> str:
    """Emit small chunked Lean list definitions to prevent elaborator metavariable blowups."""
    if len(items) <= chunk_size:
        lines.append(f"def {base_name} : List ({elem_type}) := [")
        for i, it in enumerate(items):
            comma = "," if i + 1 < len(items) else ""
            lines.append(f"  {it}{comma}")
        lines.append("]")
        lines.append("")
        return base_name
    chunk_names: List[str] = []
    for ci in range(0, len(items), chunk_size):
        cname = f"{base_name}_c{ci // chunk_size}"
        chunk_names.append(cname)
        chunk = items[ci : ci + chunk_size]
        lines.append(f"def {cname} : List ({elem_type}) := [")
        for i, it in enumerate(chunk):
            comma = "," if i + 1 < len(chunk) else ""
            lines.append(f"  {it}{comma}")
        lines.append("]")
        lines.append("")
    lines.append(f"def {base_name} : List ({elem_type}) :=")
    lines.append("  " + " ++ ".join(chunk_names))
    lines.append("")
    return base_name


def recommend_mode(w: StoryworldIR) -> str:
    total_rxns = sum(len(o.reactions) for e in w.encounters for o in e.options)
    if len(w.encounters) <= 24 and total_rxns <= 200 and len(w.vars) <= 45:
        return "kernel"
    if len(w.encounters) <= 40 and total_rxns <= 400:
        return "compiled"
    return "native"


def _tok_safe(s: str) -> str:
    out = re.sub(r"[^A-Za-z0-9_.:-]", "_", s or "x")
    return out if out else "x"


def _emit_num_toks(expr: Any, toks: List[str]) -> None:
    tag = expr[0]
    if tag == "const":
        toks.extend(["C", str(expr[1])])
    elif tag == "var":
        toks.extend(["V", str(expr[1]), str(expr[2])])
    elif tag == "add":
        toks.append("A"); _emit_num_toks(expr[1], toks); _emit_num_toks(expr[2], toks)
    elif tag == "sub":
        toks.append("U"); _emit_num_toks(expr[1], toks); _emit_num_toks(expr[2], toks)
    elif tag == "mul":
        toks.append("M"); _emit_num_toks(expr[1], toks); _emit_num_toks(expr[2], toks)
    elif tag == "abs":
        toks.append("B"); _emit_num_toks(expr[1], toks)
    elif tag == "max":
        toks.append("X"); _emit_num_toks(expr[1], toks); _emit_num_toks(expr[2], toks)
    elif tag == "min":
        toks.append("N"); _emit_num_toks(expr[1], toks); _emit_num_toks(expr[2], toks)
    elif tag == "divNat":
        toks.append("D"); _emit_num_toks(expr[1], toks); toks.append(str(expr[2]))
    elif tag == "nudge":
        toks.append("G"); _emit_num_toks(expr[1], toks); _emit_num_toks(expr[2], toks)
    elif tag == "blend":
        toks.append("L"); _emit_num_toks(expr[1], toks); _emit_num_toks(expr[2], toks); _emit_num_toks(expr[3], toks)
    elif tag == "ite":
        toks.append("I"); _emit_bool_toks(expr[1], toks); _emit_num_toks(expr[2], toks); _emit_num_toks(expr[3], toks)
    else:
        toks.extend(["C", "0"])


def _emit_bool_toks(expr: Any, toks: List[str]) -> None:
    tag = expr[0]
    if tag == "bconst":
        toks.append("T" if expr[1] else "F")
    elif tag == "cmp":
        op_code = {"gte": "ge", "lte": "le", "gt": "gt", "lt": "lt", "eq": "eq", "neq": "ne"}.get(expr[1], "eq")
        toks.extend(["P", op_code]); _emit_num_toks(expr[2], toks); _emit_num_toks(expr[3], toks)
    elif tag == "and":
        toks.append("&"); _emit_bool_toks(expr[1], toks); _emit_bool_toks(expr[2], toks)
    elif tag == "or":
        toks.append("|"); _emit_bool_toks(expr[1], toks); _emit_bool_toks(expr[2], toks)
    elif tag == "not":
        toks.append("!"); _emit_bool_toks(expr[1], toks)
    else:
        toks.append("T")


def emit_swlean_bundle(w: StoryworldIR, audit: Dict[str, Any]) -> str:
    """Emit compact linear-time `.swlean` token bundle consumed by `StoryworldLean.Codec.parseBundle`."""
    toks: List[str] = ["SWLEAN1", _tok_safe(w.title[:48]), str(w.start_encounter)]
    toks.extend(["VARS", str(len(w.vars))])
    layer_num = {"actual": "0", "p1": "1", "p2": "2"}
    for v in w.vars:
        toks.extend([_tok_safe(v.id), _tok_safe(v.character), layer_num.get(v.layer, "0"), str(v.weight), str(v.init_val)])
    toks.extend(["SPOOLS", str(len(w.spools))])
    for sp in w.spools:
        toks.extend([_tok_safe(sp.id), "1" if sp.starts_active else "0", str(len(sp.encounters))])
        toks.extend(str(e) for e in sp.encounters)
    toks.extend(["ENCS", str(len(w.encounters))])
    for enc in w.encounters:
        toks.extend([
            _tok_safe(enc.id),
            "1" if enc.is_ending else "0",
            "1" if enc.is_secret else "0",
            str(enc.earliest_turn),
            str(enc.latest_turn),
            str(enc.word_count),
            str(len(enc.spools)),
        ])
        toks.extend(str(s) for s in enc.spools)
        _emit_bool_toks(enc.acceptability, toks)
        _emit_num_toks(enc.desirability, toks)
        toks.append(str(len(enc.options)))
        for opt in enc.options:
            toks.append(_tok_safe(opt.id))
            _emit_bool_toks(opt.visibility, toks)
            _emit_bool_toks(opt.performability, toks)
            toks.append(str(len(opt.reactions)))
            for rxn in opt.reactions:
                toks.extend([
                    _tok_safe(rxn.id),
                    "-1" if rxn.consequence is None else str(rxn.consequence),
                    str(rxn.word_count),
                ])
                _emit_num_toks(rxn.desirability, toks)
                toks.append(str(len(rxn.effects)))
                for eff in rxn.effects:
                    if eff.kind == "bnum":
                        toks.extend(["B", str(eff.target)])
                        _emit_num_toks(eff.expr, toks)
                    else:
                        toks.extend(["S", str(eff.target), "1" if eff.active else "0"])

    cfg = audit["config"]
    toks.extend([
        "CFG",
        str(cfg["max_coord_num"]), str(cfg["max_coord_den"]),
        str(cfg["min_step_num"]), str(cfg["min_step_den"]),
        str(cfg["max_dirac_num"]), str(cfg["max_dirac_den"]),
        "1" if cfg["require_acyclic"] else "0",
    ])
    dag = audit["dag"]
    toks.extend(["CERT", str(dag["horizon"]), str(len(dag["ranks"]))])
    toks.extend(str(x) for x in dag["ranks"])
    toks.append(str(len(dag["depths"])))
    toks.extend(str(x) for x in dag["depths"])
    enc_w = sorted(audit["check1"]["witnesses"].items())
    toks.append(str(len(enc_w)))
    for eid, path in enc_w:
        toks.extend([str(eid), str(len(path))])
        toks.extend(str(o) for o in path)
    gate_w = sorted(audit["check2"]["witnesses"].items())
    toks.append(str(len(gate_w)))
    for (eid, oid), path in gate_w:
        toks.extend([str(eid), str(oid), str(len(path))])
        toks.extend(str(o) for o in path)
    flips = sorted(audit["check3"]["flip_witnesses"].items())
    toks.append(str(len(flips)))
    for (eid, oid), (s1, s2, _) in flips:
        toks.extend([str(eid), str(oid), str(len(s1))])
        toks.extend(str(x) for x in s1)
        toks.append(str(len(s2)))
        toks.extend(str(x) for x in s2)
    s = audit["summary"]
    b01 = lambda v: "1" if v else "0"
    toks.extend([
        "EXP",
        b01(s["first_pass_zero_defect"]),
        b01(dag["is_acyclic"]),
        b01(s["check1_encounters_attainable"]),
        b01(s["check2_gated_options_attainable"]),
        b01(s["check3_well_scoped"]),
        b01(s["check3_decision_relevant"]),
        b01(s["check4_effects_bounds_pass"]),
        b01(s["all_pass"]),
    ])
    return " ".join(toks) + "\n"


def generate_lean_source(
    w: StoryworldIR,
    audit: Dict[str, Any],
    module_ns: str,
    mode: str = "auto",
) -> str:
    """
    Generate a standalone Lean 4 verification file importing `StoryworldLean`.
    Modes:
      - `kernel`: pure Lean kernel theorems proved via `by decide` (zero `native_decide`, zero `sorry`)
      - `compiled`: emits executable `main : IO UInt32` verifying exact 7-way parity inside Lean
      - `auto`: chooses `kernel` for compact/medium worlds and `compiled` for large epics
    """
    effective_mode = recommend_mode(w) if mode == "auto" else mode

    cfg = audit["config"]
    summ = audit["summary"]
    dag = audit["dag"]

    lines: List[str] = [
        "/-",
        f"  AUTO-GENERATED BY tools/lean_storyworld_generator.py",
        f"  Storyworld: {w.title}",
        f"  Verification Mode: {effective_mode}",
        f"  Summary: all_pass={summ['all_pass']}, encs={summ['encounters_attainable']}/{summ['encounters']}, "
        f"gated={summ['gated_options_attainable']}/{summ['gated_options']}, "
        f"incl_flips={summ['decision_relevant_options']}/{summ['multi_reaction_options']}, "
        f"effects_prop={summ['check4_effects_proportionate_dag']}, dag_horizon={summ['dag_horizon']}",
        "-/",
        "",
        "import StoryworldLean",
        "",
        "open StoryworldLean",
        "",
        "set_option maxRecDepth 65536",
        "set_option maxHeartbeats 4000000",
        "",
        f"namespace Generated.{module_ns}",
        "",
    ]

    # 1. Variables (chunked for fast elaboration)
    var_items = [
        f"{{ id := {lean_str(v.id)}, character := {lean_str(v.character)}, "
        f"keyring := [" + ", ".join(lean_str(k) for k in v.keyring) + f"], "
        f"layer := .{v.layer}, weight := {lean_int(v.weight)}, initVal := {lean_int(v.init_val)} }}"
        for v in w.vars
    ]
    _emit_chunked_list_defs(lines, "vars", "VarSpec", var_items, chunk_size=24)

    # 2. Spools
    spool_items = [
        f"{{ id := {lean_str(sp.id)}, startsActive := {'true' if sp.starts_active else 'false'}, "
        f"encounters := {emit_nat_list(sp.encounters)} }}"
        for sp in w.spools
    ]
    _emit_chunked_list_defs(lines, "spools", "Spool", spool_items, chunk_size=16)

    # 3. Per-encounter definitions (modular definitions keep Lean elaborator fast & clean!)
    for enc in w.encounters:
        lines.append(f"def enc_{enc.idx} : Encounter := {{")
        lines.append(f"  id := {lean_str(enc.id)},")
        lines.append(f"  title := {lean_str(enc.title[:80])},")
        lines.append(f"  isEnding := {'true' if enc.is_ending else 'false'},")
        lines.append(f"  isSecret := {'true' if enc.is_secret else 'false'},")
        lines.append(f"  earliestTurn := {enc.earliest_turn},")
        lines.append(f"  latestTurn := {enc.latest_turn},")
        lines.append(f"  spools := {emit_nat_list(enc.spools)},")
        lines.append(f"  acceptability := {emit_bool_expr(enc.acceptability)},")
        lines.append(f"  desirability := {emit_num_expr(enc.desirability)},")
        lines.append(f"  wordCount := {enc.word_count},")
        if not enc.options:
            lines.append("  options := []")
        else:
            lines.append("  options := [")
            for o_i, opt in enumerate(enc.options):
                o_comma = "," if o_i + 1 < len(enc.options) else ""
                lines.append("    {")
                lines.append(f"      id := {lean_str(opt.id)},")
                lines.append(f"      visibility := {emit_bool_expr(opt.visibility)},")
                lines.append(f"      performability := {emit_bool_expr(opt.performability)},")
                if not opt.reactions:
                    lines.append("      reactions := []")
                else:
                    lines.append("      reactions := [")
                    for r_i, rxn in enumerate(opt.reactions):
                        r_comma = "," if r_i + 1 < len(opt.reactions) else ""
                        cons_s = f"(some {rxn.consequence})" if rxn.consequence is not None else "none"
                        effs_s = "[" + ", ".join(emit_effect(ef) for ef in rxn.effects) + "]"
                        lines.append(
                            f"        {{ id := {lean_str(rxn.id)}, consequence := {cons_s}, "
                            f"desirability := {emit_num_expr(rxn.desirability)}, "
                            f"effects := {effs_s}, wordCount := {rxn.word_count} }}{r_comma}"
                        )
                    lines.append("      ]")
                lines.append(f"    }}{o_comma}")
            lines.append("  ]")
        lines.append("}")
        lines.append("")

    enc_items = [f"enc_{e.idx}" for e in w.encounters]
    _emit_chunked_list_defs(lines, "allEncounters", "Encounter", enc_items, chunk_size=32)

    lines.append("def world : Storyworld := {")
    lines.append(f"  title := {lean_str(w.title)},")
    lines.append("  vars := vars,")
    lines.append("  spools := spools,")
    lines.append("  encounters := allEncounters,")
    lines.append(f"  startEncounter := {w.start_encounter}")
    lines.append("}")
    lines.append("")

    # 4. Configuration & Chunked Witness Certificate
    lines.append("def cfg : ThoroughnessConfig := {")
    lines.append(f"  maxCoordNum := {lean_int(cfg['max_coord_num'])},")
    lines.append(f"  maxCoordDen := {lean_int(cfg['max_coord_den'])},")
    lines.append(f"  minStepNum := {lean_int(cfg['min_step_num'])},")
    lines.append(f"  minStepDen := {lean_int(cfg['min_step_den'])},")
    lines.append(f"  maxDiracNum := {lean_int(cfg['max_dirac_num'])},")
    lines.append(f"  maxDiracDen := {lean_int(cfg['max_dirac_den'])},")
    lines.append(f"  requireAcyclic := {'true' if cfg['require_acyclic'] else 'false'}")
    lines.append("}")
    lines.append("")

    enc_wit_entries = [
        f"({eid}, {emit_nat_list(path)})"
        for eid, path in sorted(audit["check1"]["witnesses"].items())
    ]
    gated_wit_entries = [
        f"({eid}, {oid}, {emit_nat_list(path)})"
        for (eid, oid), path in sorted(audit["check2"]["witnesses"].items())
    ]
    flip_wit_entries = [
        f"({eid}, {oid}, {emit_int_list(s1)}, {emit_int_list(s2)})"
        for (eid, oid), (s1, s2, _) in sorted(audit["check3"]["flip_witnesses"].items())
    ]

    _emit_chunked_list_defs(lines, "encWitnesses", "Nat × List Nat", enc_wit_entries, chunk_size=16)
    _emit_chunked_list_defs(lines, "gatedWitnesses", "Nat × Nat × List Nat", gated_wit_entries, chunk_size=16)
    _emit_chunked_list_defs(lines, "flipWitnesses", "Nat × Nat × State × State", flip_wit_entries, chunk_size=8)

    lines.append("def cert : ThoroughnessCertificate := {")
    lines.append(f"  horizon := {dag['horizon']},")
    lines.append(f"  dagRanks := {emit_nat_list(dag['ranks'])},")
    lines.append(f"  dagDepths := {emit_nat_list(dag['depths'])},")
    lines.append("  encounterWitnesses := encWitnesses,")
    lines.append("  gatedOptionWitnesses := gatedWitnesses,")
    lines.append("  inclinationFlips := flipWitnesses")
    lines.append("}")
    lines.append("")

    # Sound enclosure (needed when proving metric obstruction theorems!)
    need_enclosure = bool(audit["check1"]["proven_obstructed_indices"] or audit["check2"]["proven_obstructed_pairs"])
    if need_enclosure:
        box_items = [
            "[" + ", ".join(f"⟨{lean_int(lo)}, {lean_int(hi)}⟩" for lo, hi in box) + "]"
            for box in audit["enclosure"]
        ]
        _emit_chunked_list_defs(lines, "dagEnclosure", "StateBox", box_items, chunk_size=8)

    # 5. Formal Theorems (Kernel-Verified in `kernel` mode; Exact 7-way Parity Executable in `compiled` mode)
    if effective_mode == "kernel":
        if summ["first_pass_zero_defect"]:
            lines.append("theorem std_first_pass_zero_defect : checkFirstPassZeroDefect world = true := by decide")
        else:
            lines.append("theorem std_first_pass_zero_defect_fails : checkFirstPassZeroDefect world = false := by decide")
        lines.append("")

        if dag["is_acyclic"]:
            lines.append("theorem dag_is_acyclic : checkDagRanks world cert.dagRanks = true := by decide")
        else:
            lines.append("theorem dag_has_cycle : checkDagRanks world cert.dagRanks = false := by decide")
        lines.append("")

        # CHECK 1: Encounter Metric Attainability
        if summ["check1_encounters_attainable"]:
            lines.append("theorem check1_enc_bool : verifyAllEncountersAttainable world cert.encounterWitnesses = true := by decide")
            lines.append(
                "theorem check1_all_encounters_attainable :\n"
                "    ∀ eid, eid < world.encounters.length → EncounterMetricAttainable world eid :=\n"
                "  verifyAllEncountersAttainable_sound world cert.encounterWitnesses check1_enc_bool"
            )
        else:
            lines.append(
                "theorem check1_encounters_incomplete :\n"
                "    verifyAllEncountersAttainable world cert.encounterWitnesses = false := by decide"
            )
            if need_enclosure and audit["check1"]["proven_obstructed_indices"]:
                lines.append("")
                lines.append("theorem dagEnclosure_sound : checkSoundEnclosure world dagEnclosure = true := by decide")
                for eid in audit["check1"]["proven_obstructed_indices"][:10]:
                    lines.append("")
                    lines.append(
                        f"theorem check1_enc_{eid}_proven_unattainable :\n"
                        f"    ¬ EncounterMetricAttainable world {eid} :=\n"
                        f"  encounter_metric_obstruction world dagEnclosure {eid} enc_{eid} rfl dagEnclosure_sound (by decide)"
                    )
        lines.append("")

        # CHECK 2: Gated Option Attainability
        if summ["check2_gated_options_attainable"]:
            lines.append("theorem check2_gated_bool : verifyAllGatedOptionsAttainable world cert.gatedOptionWitnesses = true := by decide")
            lines.append(
                "theorem check2_all_gated_options_attainable :\n"
                "    ∀ (eid : Nat) (enc : Encounter) (oid : Nat) (opt : OptionSpec),\n"
                "      world.encounters[eid]? = some enc →\n"
                "      enc.options[oid]? = some opt →\n"
                "      isGatedOption opt = true →\n"
                "      GatedOptionAttainable world eid oid :=\n"
                "  verifyAllGatedOptionsAttainable_sound world cert.gatedOptionWitnesses check2_gated_bool"
            )
        else:
            lines.append(
                "theorem check2_gated_options_incomplete :\n"
                "    verifyAllGatedOptionsAttainable world cert.gatedOptionWitnesses = false := by decide"
            )
            if need_enclosure and audit["check2"]["proven_obstructed_pairs"]:
                if not audit["check1"]["proven_obstructed_indices"]:
                    lines.append("")
                    lines.append("theorem dagEnclosure_sound : checkSoundEnclosure world dagEnclosure = true := by decide")
                for eid, oid in audit["check2"]["proven_obstructed_pairs"][:10]:
                    opt_ref = (
                        f"(enc_{eid}.options.getD {oid} "
                        f"{{ id := \"\", visibility := .bconst true, performability := .bconst true, reactions := [] }})"
                    )
                    lines.append("")
                    lines.append(
                        f"theorem check2_enc_{eid}_opt_{oid}_proven_unattainable :\n"
                        f"    ¬ GatedOptionAttainable world {eid} {oid} :=\n"
                        f"  gatedOption_metric_obstruction world dagEnclosure {eid} {oid} enc_{eid} {opt_ref}\n"
                        f"    rfl rfl dagEnclosure_sound (by decide)"
                    )
        lines.append("")

        # CHECK 3: Inclination Formula Relevance
        if summ["check3_well_scoped"]:
            lines.append("theorem check3_inclinations_well_scoped : checkAllInclinationsWellScoped world = true := by decide")
        else:
            lines.append("theorem check3_inclinations_not_well_scoped : checkAllInclinationsWellScoped world = false := by decide")
        lines.append("")
        if summ["check3_decision_relevant"]:
            lines.append("theorem check3_flips_bool : verifyAllOptionsDecisionRelevant world cert.inclinationFlips = true := by decide")
            lines.append(
                "theorem check3_all_options_decision_relevant :\n"
                "    ∀ (eid : Nat) (enc : Encounter) (oid : Nat) (opt : OptionSpec),\n"
                "      world.encounters[eid]? = some enc →\n"
                "      enc.options[oid]? = some opt →\n"
                "      2 ≤ opt.reactions.length →\n"
                "      OptionDecisionRelevant opt :=\n"
                "  verifyAllOptionsDecisionRelevant_sound world cert.inclinationFlips check3_flips_bool"
            )
        else:
            lines.append(
                "theorem check3_some_option_decision_inert :\n"
                "    verifyAllOptionsDecisionRelevant world cert.inclinationFlips = false := by decide"
            )
        lines.append("")

        # CHECK 4: Effects Proportionate to Metric Distance Along the DAG
        if summ["check4_effects_bounds_pass"]:
            lines.append("theorem check4_effects_bool : checkAllEffectsProportionate world cfg cert.horizon cert.dagDepths = true := by decide")
            lines.append(
                "theorem check4_effects_proportionate_uniform :\n"
                "    ∀ (eid : Nat) (enc : Encounter), world.encounters[eid]? = some enc →\n"
                "      ∀ opt ∈ enc.options, ∀ rxn ∈ opt.reactions,\n"
                "        ∀ tv expr, Effect.setBNumber tv expr ∈ rxn.effects →\n"
                "          ∀ s, InBounds s → tv < s.length →\n"
                "            (cert.horizon : Int) * iabs (stateGet (stateSet s tv (evalNum s expr)) tv - stateGet s tv) * cfg.maxCoordDen ≤\n"
                "            cfg.maxCoordNum * (dagSpan cert.dagDepths eid rxn.consequence : Int) * SCALE :=\n"
                "  fun eid enc henc opt hopt rxn hrxn tv expr heff s hinb htv =>\n"
                "    effectsProportionate_uniform_bound world cfg (by decide) cert.horizon cert.dagDepths\n"
                "      check4_effects_bool eid enc henc opt hopt rxn hrxn tv expr heff s hinb htv"
            )
        else:
            lines.append(
                "theorem check4_effects_disproportionate :\n"
                "    checkAllEffectsProportionate world cfg cert.horizon cert.dagDepths = false := by decide"
            )
        lines.append("")

        # MASTER COMBINED THEOREM (zero-cost composition of already-verified booleans!)
        if summ["all_pass"]:
            dag_proof = "by simp [cfg, dag_is_acyclic]" if dag["is_acyclic"] else "by decide"
            lines.append(
                "theorem master_thoroughness_certified : verifyFullThoroughness world cfg cert = true :=\n"
                "  verifyFullThoroughness_of_parts world cfg cert\n"
                f"    std_first_pass_zero_defect ({dag_proof}) check1_enc_bool check2_gated_bool\n"
                "    check3_inclinations_well_scoped check3_flips_bool check4_effects_bool"
            )
            lines.append("")
    else:
        # Compiled executable verification checking EXACT 7-way parity with Python audit + soundness!
        b = lambda v: "true" if v else "false"
        lines.append("def runVerification : IO UInt32 := do")
        lines.append("  let c0 := checkFirstPassZeroDefect world")
        lines.append("  let cDag := checkDagRanks world cert.dagRanks")
        lines.append("  let c1 := verifyAllEncountersAttainable world cert.encounterWitnesses")
        lines.append("  let c2 := verifyAllGatedOptionsAttainable world cert.gatedOptionWitnesses")
        lines.append("  let c3a := checkAllInclinationsWellScoped world")
        lines.append("  let c3b := verifyAllOptionsDecisionRelevant world cert.inclinationFlips")
        lines.append("  let c4 := checkAllEffectsProportionate world cfg cert.horizon cert.dagDepths")
        lines.append("  let cAll := verifyFullThoroughness world cfg cert")
        if need_enclosure:
            lines.append("  let cEnc := checkSoundEnclosure world dagEnclosure")
            lines.append('  IO.println s!"LEAN_ENCLOSURE_SOUND={cEnc}"')
        else:
            lines.append("  let cEnc := true")
        lines.append('  IO.println s!"LEAN_CHECK_RESULT first_pass={c0} dag_acyclic={cDag} check1_encounters={c1} check2_gated={c2} check3_scoped={c3a} check3_flips={c3b} check4_effects={c4} all_pass={cAll}"')
        lines.append(
            f"  let parityOk := cEnc && (c0 == {b(summ['first_pass_zero_defect'])}) && "
            f"(cDag == {b(dag['is_acyclic'])}) && (c1 == {b(summ['check1_encounters_attainable'])}) && "
            f"(c2 == {b(summ['check2_gated_options_attainable'])}) && (c3a == {b(summ['check3_well_scoped'])}) && "
            f"(c3b == {b(summ['check3_decision_relevant'])}) && (c4 == {b(summ['check4_effects_bounds_pass'])}) && "
            f"(cAll == {b(summ['all_pass'])})"
        )
        lines.append("  if parityOk then return 0 else return 2")
        lines.append("")

    lines.append(f"end Generated.{module_ns}")
    if effective_mode != "kernel":
        lines.append("")
        lines.append(f"def main : IO UInt32 := Generated.{module_ns}.runVerification")
    lines.append("")
    return "\n".join(lines)


def find_lake_executable() -> Optional[str]:
    found = shutil.which("lake")
    if found:
        return found
    elan_bin = pathlib.Path.home() / ".elan" / "bin"
    for cand in ("lake.exe", "lake"):
        p = elan_bin / cand
        if p.exists():
            return str(p)
    return None


def verify_lean_file(
    lean_file: pathlib.Path,
    lean_project_dir: pathlib.Path,
    mode: str,
    bundle_file: Optional[pathlib.Path] = None,
) -> Dict[str, Any]:
    lake = find_lake_executable()
    if not lake:
        return {"verified": False, "error": "lake executable not found in PATH or ~/.elan/bin"}
    env = dict(os.environ)
    elan_bin = str(pathlib.Path.home() / ".elan" / "bin")
    env["PATH"] = elan_bin + os.pathsep + env.get("PATH", "")

    t0 = time.time()
    if mode == "kernel":
        cmd = [lake, "env", "lean", str(lean_file.resolve())]
    elif mode == "native":
        assert bundle_file is not None, "native mode requires bundle_file"
        exe_cand = lean_project_dir / ".lake" / "build" / "bin" / ("storyworld_check.exe" if os.name == "nt" else "storyworld_check")
        if exe_cand.exists():
            cmd = [str(exe_cand.resolve()), "--bundle", str(bundle_file.resolve())]
        else:
            cmd = [lake, "exe", "storyworld_check", "--bundle", str(bundle_file.resolve())]
    else:
        cmd = [lake, "env", "lean", "--run", str(lean_file.resolve())]

    proc = subprocess.run(
        cmd,
        cwd=str(lean_project_dir.resolve()),
        capture_output=True,
        text=True,
        env=env,
        timeout=300,
    )
    elapsed = round(time.time() - t0, 3)
    return {
        "verified": proc.returncode == 0,
        "returncode": proc.returncode,
        "elapsed_sec": elapsed,
        "mode": mode,
        "command": " ".join(cmd),
        "stdout": proc.stdout.strip(),
        "stderr": proc.stderr.strip(),
    }


def format_markdown_report(audit: Dict[str, Any], lean_path: pathlib.Path, lean_res: Optional[Dict[str, Any]]) -> str:
    s = audit["summary"]
    status_badge = lambda ok: "PASS" if ok else "FAIL"
    lines = [
        f"# Lean 4 Storyworld Thoroughness Report: {audit['storyworld_title']}",
        "",
        f"- **Source:** `{audit['source_path']}`",
        f"- **Generated Lean Module:** `{lean_path}`",
        f"- **Lean Verification:** `{'VERIFIED (' + str(lean_res['elapsed_sec']) + 's, ' + lean_res['mode'] + ')' if (lean_res and lean_res['verified']) else ('SKIPPED' if lean_res is None else 'FAILED')}`",
        f"- **Overall Thoroughness Verdict:** **{status_badge(s['all_pass'])}**",
        "",
        "## Thoroughness Matrix",
        "",
        "| Check | Status | Metric / Evidence |",
        "| :--- | :---: | :--- |",
        f"| First-Pass Zero-Defect Standard | **{status_badge(s['first_pass_zero_defect'])}** | spools={audit['standards']['spools_valid']}, fallback={audit['standards']['has_fallback_ending']}, softlocks={len(audit['standards']['anti_softlock_failures'])} |",
        f"| DAG Acyclicity & Horizon | **{status_badge(s['dag_acyclic'])}** | horizon `H={s['dag_horizon']}`, explicit_edges={audit['dag']['explicit_edges']}, wild_rxns={audit['dag']['wild_reactions']} |",
        f"| 1. Every Encounter Attainable (Metric) | **{status_badge(s['check1_encounters_attainable'])}** | `{s['encounters_attainable']}/{s['encounters']}` attained (obstructed={len(audit['check1']['proven_obstructed_indices'])}) |",
        f"| 2. Every Gated Option Attainable | **{status_badge(s['check2_gated_options_attainable'])}** | `{s['gated_options_attainable']}/{s['gated_options']}` attained (vacuous={s['vacuous_gated_options']}, obstructed={len(audit['check2']['proven_obstructed_pairs'])}) |",
        f"| 3. Every Inclination Formula Relevant | **{status_badge(s['check3_inclinations_relevant'])}** | flips=`{s['decision_relevant_options']}/{s['multi_reaction_options']}` (reachable={s['reachable_flip_options']}), const_multi={len(audit['check3']['const_multi_reactions'])}, unscoped={len(audit['check3']['unscoped_reactions'])}, dead_rxns={s['dead_reactions']} |",
        f"| 4. Effects Proportionate to DAG Metric | **{status_badge(s['check4_effects_proportionate_dag'])}** | max `H·|Δ|/span={s['max_horizon_scaled_delta']}`, max Dirac ratio=`{s['max_horizon_scaled_dirac_ratio']}`, overshoots={s['overshoot_effects']}, stagnant={s['stagnant_reactions']} |",
        "",
        "## Structural Density & Epistemic Layers",
        "",
        f"- Variables: `{s['variables']}` (`p1={s['p1_variables']}`, `p2={s['p2_variables']}`)",
        f"- Options / non-ending encounter: `{s['avg_options_per_non_ending']}`",
        f"- Reactions / option: `{s['avg_reactions_per_option']}`",
        f"- Effects / reaction: `{s['avg_effects_per_reaction']}`",
        "",
    ]
    if audit["check1"]["unattainable"]:
        lines.append("### Unattainable Encounters (Check 1)")
        for item in audit["check1"]["unattainable"][:15]:
            lines.append(f"- `{item['id']}`: `{item['status']}`")
        lines.append("")
    if audit["check2"]["unattainable"]:
        lines.append("### Unattainable Gated Options (Check 2)")
        for item in audit["check2"]["unattainable"][:15]:
            lines.append(f"- `{item['encounter']}/{item['option']}`: `{item['status']}`")
        lines.append("")
    if audit["check3"]["irrelevant_options"] or audit["check3"]["const_multi_reactions"] or audit["check3"]["unscoped_reactions"]:
        lines.append("### Inclination Relevance Defects (Check 3)")
        for item in audit["check3"]["const_multi_reactions"][:10]:
            lines.append(f"- Constant multi-reaction inclination: `{item['encounter']}/{item['option']}/{item['reaction']}`")
        for item in audit["check3"]["unscoped_reactions"][:10]:
            lines.append(f"- Unmutated/ghost variable ref: `{item['encounter']}/{item['option']}/{item['reaction']}` -> `{item['unmutated_or_invalid_vars']}`")
        for item in audit["check3"]["irrelevant_options"][:10]:
            lines.append(f"- Decision-inert option (no winner flip): `{item['encounter']}/{item['option']}` (winnable={item['winnable_reactions']})")
        lines.append("")
    if audit["check4"]["overshoot_effects"] or audit["check4"]["stagnant_reactions"] or audit["check4"]["dirac_violations"]:
        lines.append("### Effect Proportionality Defects (Check 4)")
        for item in audit["check4"]["overshoot_effects"][:10]:
            lines.append(
                f"- Overshoot effect: `{item['encounter']}/{item['option']}/{item['reaction']}` "
                f"`{item['var']}` max|Δ|={item['max_abs_delta']}, H·|Δ|/span={item['horizon_scaled_delta']} > {item['limit']}"
            )
        for item in audit["check4"]["stagnant_reactions"][:10]:
            lines.append(f"- Stagnant/zero effect reaction: `{item['encounter']}/{item['option']}/{item['reaction']}` (L1={item['max_l1_step']})")
        lines.append("")
    return "\n".join(lines)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Generate and Lean-4-verify thoroughness proofs for any SweepWeave storyworld JSON.")
    parser.add_argument("storyworld", type=pathlib.Path, help="Path to SweepWeave storyworld JSON")
    parser.add_argument("--out-lean", type=pathlib.Path, default=None, help="Output .lean file path")
    parser.add_argument("--out-json", type=pathlib.Path, default=None, help="Output JSON audit receipt path")
    parser.add_argument("--out-md", type=pathlib.Path, default=None, help="Output Markdown report path")
    parser.add_argument("--module-name", default="", help="Lean namespace/module name override")
    parser.add_argument("--lean-project", type=pathlib.Path, default=None, help="Path to lean/ Lake project root")
    parser.add_argument("--mode", choices=("auto", "kernel", "compiled", "native"), default="auto", help="Lean verification mode")
    parser.add_argument("--no-verify", action="store_true", help="Generate Lean file without invoking `lake env lean`")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero if any thoroughness check fails")
    parser.add_argument("--max-coord-num", type=int, default=6)
    parser.add_argument("--max-coord-den", type=int, default=1)
    parser.add_argument("--min-step-num", type=int, default=1)
    parser.add_argument("--min-step-den", type=int, default=20)
    parser.add_argument("--max-dirac-num", type=int, default=36)
    parser.add_argument("--max-dirac-den", type=int, default=1)
    parser.add_argument("--allow-cycles", action="store_true", help="Allow cyclic explicit graphs in Check 4")
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args(argv)

    repo_root = pathlib.Path(__file__).resolve().parents[1]
    lean_proj = args.lean_project or (repo_root / "lean")

    sw_path = args.storyworld.resolve()
    data = json.loads(sw_path.read_text(encoding="utf-8-sig"))
    try:
        rel_src = str(sw_path.relative_to(repo_root)).replace("\\", "/")
    except ValueError:
        rel_src = sw_path.name

    ir = parse_storyworld(data, source_path=rel_src)
    audit = audit_storyworld_full(
        ir,
        max_coord_num=args.max_coord_num,
        max_coord_den=args.max_coord_den,
        min_step_num=args.min_step_num,
        min_step_den=args.min_step_den,
        max_dirac_num=args.max_dirac_num,
        max_dirac_den=args.max_dirac_den,
        require_acyclic=(not args.allow_cycles),
        seed=args.seed,
    )

    mod_name = sanitize_ident(args.module_name or sw_path.stem)
    out_lean = args.out_lean or (lean_proj / "Generated" / f"{mod_name}.lean")
    out_lean.parent.mkdir(parents=True, exist_ok=True)

    effective_mode = recommend_mode(ir) if args.mode == "auto" else args.mode

    bundle_path: Optional[pathlib.Path] = None
    if effective_mode == "native":
        bundle_path = out_lean.with_suffix(".swlean")
        bundle_path.write_text(emit_swlean_bundle(ir, audit), encoding="utf-8", newline="\n")
        # Also emit a tiny Lean wrapper module referencing the verified native checker
        out_lean.write_text(
            f"/-\n  AUTO-GENERATED NATIVE-CHECK WRAPPER FOR LARGE STORYWORLD: {ir.title}\n"
            f"  Bundle: {bundle_path.name}\n"
            f"  Run: lake exe storyworld_check --bundle {bundle_path.name}\n-/\n"
            f"import StoryworldLean\n\n"
            f"def main : IO UInt32 := do\n"
            f"  IO.println {lean_str('Verify bundle with: lake exe storyworld_check --bundle ' + bundle_path.name)}\n"
            f"  return 0\n",
            encoding="utf-8",
            newline="\n",
        )
    else:
        lean_src = generate_lean_source(ir, audit, module_ns=mod_name, mode=effective_mode)
        out_lean.write_text(lean_src, encoding="utf-8", newline="\n")

    lean_res: Optional[Dict[str, Any]] = None
    if not args.no_verify:
        lean_res = verify_lean_file(out_lean, lean_proj, mode=effective_mode, bundle_file=bundle_path)

    # Strip large raw internal fields for compact JSON output
    json_payload = {
        "storyworld_title": audit["storyworld_title"],
        "source_path": audit["source_path"],
        "generated_lean": str(out_lean.relative_to(repo_root)).replace("\\", "/") if out_lean.resolve().is_relative_to(repo_root) else out_lean.name,
        "verification_mode": effective_mode,
        "lean_verification": lean_res,
        "config": audit["config"],
        "summary": audit["summary"],
        "dag": {k: v for k, v in audit["dag"].items() if k not in ("ranks", "depths")},
        "standards": audit["standards"],
        "check1_unattainable": audit["check1"]["unattainable"],
        "check1_proven_obstructed_count": len(audit["check1"]["proven_obstructed_indices"]),
        "check2_unattainable": audit["check2"]["unattainable"],
        "check2_vacuous_gated": audit["check2"]["vacuous_gated"],
        "check2_proven_obstructed_count": len(audit["check2"]["proven_obstructed_pairs"]),
        "check3_const_multi_reactions": audit["check3"]["const_multi_reactions"],
        "check3_unscoped_reactions": audit["check3"]["unscoped_reactions"],
        "check3_irrelevant_options": audit["check3"]["irrelevant_options"],
        "check3_dead_reactions_count": len(audit["check3"]["dead_reactions"]),
        "check4_overshoot_effects": audit["check4"]["overshoot_effects"],
        "check4_dirac_violations": audit["check4"]["dirac_violations"],
        "check4_stagnant_reactions": audit["check4"]["stagnant_reactions"],
    }

    if args.out_json:
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(json_payload, indent=2) + "\n", encoding="utf-8", newline="\n")

    if args.out_md:
        args.out_md.parent.mkdir(parents=True, exist_ok=True)
        md_txt = format_markdown_report(audit, out_lean, lean_res)
        args.out_md.write_text(md_txt, encoding="utf-8", newline="\n")

    print(json.dumps(json_payload["summary"] | {"lean_verified": (lean_res or {}).get("verified"), "lean_elapsed_sec": (lean_res or {}).get("elapsed_sec")}, indent=2))
    if lean_res is not None and not lean_res["verified"]:
        print("LEAN VERIFICATION ERROR:", lean_res.get("stderr") or lean_res.get("stdout") or lean_res.get("error"), file=sys.stderr)
        return 3
    if args.strict and not audit["summary"]["all_pass"]:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
