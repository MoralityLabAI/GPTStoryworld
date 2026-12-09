#!/usr/bin/env python3
"""TS-HG-02 Belief-Coupled Hypergame Bridge & Causal Variable Coverage Audit.

Connects exact rational multi-agent epistemic inference (`hypergame_engine.py`) directly
to the 300-encounter, 1,000-variable They Sing SweepWeave storyworld (`storyworld.json`):
  1. Projects exact first-order b_i^(1)(k) -> [-1, +1] into len-2 `pValue` slots and
     exact second-order b_ij^(2)(k) -> [-1, +1] into len-3 `p2Value` slots.
  2. Enforces strict action legality (visibility + performability) and per-agent turn authorization.
  3. Demonstrates Matched-Marginal Epistemic Twin causal transition coupling: identical first-order
     beliefs + different second-order beliefs flip both optimal diplomatic action AND SweepWeave
     reaction selection / downstream encounter routing.
  4. Runs an honest causal variable coverage audit measuring observed dynamic mutation coverage,
     reaction-winner flip sensitivity, action-legality flip sensitivity, and ending-flip sensitivity.
"""

from __future__ import annotations

import json
import pathlib
import random
import sys
from collections import Counter
from fractions import Fraction
from typing import Any

WORLD_DIR = pathlib.Path(__file__).resolve().parent
ROOT = WORLD_DIR.parents[1]
sys.path.insert(0, str(WORLD_DIR))
sys.path.insert(0, str(ROOT / "gemini-skills" / "scripts"))

import hypergame_engine as hge
import preflight_first_pass as pfp


def _prob_to_bnumber(p: Fraction) -> float:
    """Linear bijection from probability [0, 1] to SweepWeave bounded number [-1, +1]."""
    return max(-1.0, min(1.0, float(Fraction(2, 1) * p - Fraction(1, 1))))


class HypergameStoryworldBridge:
    """Couples MultiAgentEpistemicState to the 300-encounter SweepWeave state machine."""

    def __init__(self, storyworld_data: dict) -> None:
        self.data = storyworld_data
        self.enc_by_id = {e["id"]: e for e in storyworld_data["encounters"]}
        self.reset()

    def reset(self) -> None:
        self.state: dict[tuple[str, str], float] = {}
        for ch in self.data["characters"]:
            cid = ch["id"]
            for k, v in (ch.get("bnumber_properties") or {}).items():
                if isinstance(v, (int, float)):
                    self.state[(cid, str(k))] = float(v)
        self.turn = 1
        self.current_id = self.data["spools"][0]["encounters"][0]
        self.visited = {self.current_id}
        self.history: list[dict[str, Any]] = []

    def get_active_agent(self, encounter_id: str | None = None) -> str | None:
        enc = self.enc_by_id.get(encounter_id or self.current_id)
        if not enc:
            return None
        if enc.get("active_agent"):
            return str(enc["active_agent"])
        turns = self.data.get("turns") or []
        return turns[(self.turn - 1) % len(turns)] if turns else None

    def is_option_legal(self, option: dict) -> bool:
        return bool(pfp._eval_script(option.get("visibility_script", True), self.state)) and bool(
            pfp._eval_script(option.get("performability_script", True), self.state)
        )

    def get_legal_options(self, encounter_id: str | None = None) -> list[dict]:
        enc = self.enc_by_id.get(encounter_id or self.current_id)
        if not enc:
            return []
        return [o for o in (enc.get("options") or []) if self.is_option_legal(o)]

    def sync_epistemic_beliefs(
        self,
        epistemic_state: hge.MultiAgentEpistemicState,
        believer_id: str,
        subject_id: str,
        target_id: str,
        target_reg_idx: int,
    ) -> dict[str, float]:
        """Projects exact rational b_i^(1) and b_ij^(2) directly into SweepWeave pValue/p2Value slots."""
        b1 = epistemic_state.first_order_belief(believer_id, (target_reg_idx,))
        b2 = epistemic_state.second_order_belief(believer_id, subject_id, (target_reg_idx,))

        v1 = _prob_to_bnumber(b1)
        v2 = _prob_to_bnumber(b2)

        # Write exact first-order pValue (trust inversely tracks covert dark-compute threat)
        self.state[(believer_id, f"pDark_Compute::{target_id}")] = v1
        self.state[(believer_id, f"pTrust::{target_id}")] = -v1
        self.state[(believer_id, f"pHonest_Signal::{target_id}")] = -v1

        # Write exact second-order p2Value
        self.state[(believer_id, f"p2Defection::{subject_id}::{target_id}")] = v2
        self.state[(believer_id, f"p2Trust::{subject_id}::{target_id}")] = -v2
        self.state[(believer_id, f"p2Defection::{subject_id}::{believer_id}")] = v2
        self.state[(believer_id, f"p2Trust::{subject_id}::{believer_id}")] = -v2

        return {
            "b1_prob": float(b1),
            "b2_prob": float(b2),
            "pValue_projected": round(v1, 4),
            "p2Value_projected": round(v2, 4),
        }

    def select_reaction(self, option: dict) -> dict | None:
        rxs = option.get("reactions") or []
        if not rxs:
            return None
        best = rxs[0]
        best_sc = -1e18
        for rx in rxs:
            val = pfp._eval_script(rx.get("desirability_script", 0.0), self.state)
            sc = float(1.0 if val is True else (0.0 if val is False else (val or 0.0)))
            if sc > best_sc:
                best_sc = sc
                best = rx
        return best

    def step(self, option_id: str, agent_id: str | None = None) -> dict[str, Any]:
        """Strictly enforces agent authorization and option legality before advancing game state."""
        enc = self.enc_by_id.get(self.current_id)
        if not enc:
            return {"ok": False, "error": "NO_CURRENT_ENCOUNTER"}
        active = self.get_active_agent()
        if agent_id is not None and active is not None and agent_id != active:
            return {"ok": False, "error": "UNAUTHORIZED_AGENT", "expected": active, "got": agent_id}
        opt = next((o for o in (enc.get("options") or []) if o["id"] == option_id), None)
        if opt is None or not self.is_option_legal(opt):
            return {"ok": False, "error": "ILLEGAL_OPTION", "option_id": option_id}
        rx = self.select_reaction(opt)
        if rx is None:
            return {"ok": False, "error": "NO_REACTION"}

        for ae in rx.get("after_effects") or []:
            if ae.get("effect_type") == "Bounded Number Effect":
                st = ae["Set"]
                key = pfp._kr_key(st["keyring"])
                val = pfp._eval_script(ae["to"], self.state)
                if isinstance(val, (int, float)):
                    self.state[(st["character"], key)] = pfp._clamp(val)

        cid = rx.get("consequence_id")
        if not cid or cid == "wild" or cid not in self.enc_by_id:
            next_turn = self.turn + 1
            cands = []
            for ce in self.data["encounters"]:
                if ce["id"] in self.visited:
                    continue
                if next_turn < (ce.get("earliest_turn") or 0):
                    continue
                if not bool(pfp._eval_script(ce.get("acceptability_script", True), self.state)):
                    continue
                sc = float(pfp._eval_script(ce.get("desirability_script", 0.0), self.state) or 0.0)
                cands.append((sc, -(ce.get("creation_index", 0)), ce["id"]))
            cands.sort(reverse=True)
            cid = cands[0][2] if cands else self.current_id

        self.history.append({"turn": self.turn, "encounter": self.current_id, "agent": active, "option": option_id, "reaction": rx["id"], "next": cid})
        self.current_id = cid
        self.visited.add(cid)
        self.turn += 1
        return {"ok": True, "reaction_id": rx["id"], "next_encounter": cid, "turn": self.turn}


def verify_epistemic_twin_transition_coupling(storyworld_data: dict) -> dict[str, Any]:
    """Proves that changing ONLY second-order belief b_ij^(2) (between Matched-Marginal Epistemic
    Twins with identical b_i^(1)) causally flips the selected SweepWeave reaction and next encounter."""
    kr = hge.SplitKeyring.deterministic_for_dev_tests("TS-HG-02-BRIDGE-DEMO")
    twin = hge.generate_matched_marginal_epistemic_twin(kr, split="dev_pilot", root_index=0)

    # Locate a Convenor encounter whose reaction desirability uses char_convenor's p2Value about Cantor/Hegemon
    target_enc_id = "page_e01_p1_convenor"
    target_opt_id = "opt_page_e01_p1_convenor_3"  # Provenance audit option with p2Defection coupling!

    # Set neutral/borderline baseline so the pure p2Value shift across Twin A vs Twin B drives the flip
    bridge_a = HypergameStoryworldBridge(storyworld_data)
    bridge_b = HypergameStoryworldBridge(storyworld_data)
    for b in (bridge_a, bridge_b):
        b.current_id = target_enc_id
        # Legal operating point (Tech_Logic=-0.58 >= -0.85) isolating pure second-order p2Value crossover
        b.state[("char_convenor", "Tech_Logic")] = -0.58
        b.state[("char_convenor", "pTrust::char_broker")] = 0.0
        b.state[("char_hegemon", "pStealth_Threat::char_convenor")] = 0.25

    proj_a = bridge_a.sync_epistemic_beliefs(
        twin["twin_common"]["state"], "char_convenor", "char_cantor", "char_hegemon", 0
    )
    proj_b = bridge_b.sync_epistemic_beliefs(
        twin["twin_private"]["state"], "char_convenor", "char_cantor", "char_hegemon", 0
    )

    res_a = bridge_a.step(target_opt_id, agent_id="char_convenor")
    res_b = bridge_b.step(target_opt_id, agent_id="char_convenor")

    return {
        "encounter_id": target_enc_id,
        "option_id": target_opt_id,
        "first_order_projected_identical": proj_a["pValue_projected"] == proj_b["pValue_projected"],
        "second_order_projected_twin_common": proj_a["p2Value_projected"],
        "second_order_projected_twin_private": proj_b["p2Value_projected"],
        "twin_common_step": res_a,
        "twin_private_step": res_b,
        "reaction_flipped": res_a["reaction_id"] != res_b["reaction_id"],
        "transition_flipped": res_a["next_encounter"] != res_b["next_encounter"],
    }


def audit_causal_variable_coverage(storyworld_data: dict, rehearsal_runs: int = 200) -> dict[str, Any]:
    """Honest behavioral & counterfactual causal coverage audit across all 1,000 declared variables."""
    declared = set()
    for ch in storyworld_data["characters"]:
        for k in ch.get("bnumber_properties", {}):
            declared.add((ch["id"], k))

    # 1. Dynamic observed mutation coverage over `rehearsal_runs` random playthroughs
    mutated_in_play: set[tuple[str, str]] = set()
    visited_encs: set[str] = set()
    bridge = HypergameStoryworldBridge(storyworld_data)
    for seed in range(rehearsal_runs):
        rng = random.Random(seed)
        bridge.reset()
        for _ in range(80):
            visited_encs.add(bridge.current_id)
            opts = bridge.get_legal_options()
            if not opts:
                break
            before = dict(bridge.state)
            chosen = rng.choice(opts)
            res = bridge.step(chosen["id"], agent_id=bridge.get_active_agent())
            if not res["ok"]:
                break
            for k, v in bridge.state.items():
                if abs(v - before.get(k, 0.0)) > 1e-9:
                    mutated_in_play.add(k)

    # 2. Counterfactual do-intervention sensitivity: for every option, collect variables referenced
    # in its reaction desirability scripts and test whether intervening val=-1 vs val=+1 (around neutral
    # context) can flip the winning reaction!
    def collect_ptrs(node: Any, out: set[tuple[str, str]]) -> None:
        if isinstance(node, dict):
            if node.get("pointer_type") == "Bounded Number Pointer":
                ch = node.get("character")
                kr = pfp._kr_key(node.get("keyring") or [])
                if ch and kr:
                    out.add((ch, kr))
            for v in node.values():
                collect_ptrs(v, out)
        elif isinstance(node, list):
            for x in node:
                collect_ptrs(x, out)

    rxn_flip_vars: set[tuple[str, str]] = set()
    legality_flip_vars: set[tuple[str, str]] = set()
    ending_flip_vars: set[tuple[str, str]] = set()

    zero_state = {k: 0.0 for k in declared}
    for enc in storyworld_data["encounters"]:
        opts = enc.get("options") or []
        if not opts:
            # Ending encounter: test acceptability / desirability sensitivity
            ep_vars: set[tuple[str, str]] = set()
            collect_ptrs(enc.get("acceptability_script"), ep_vars)
            collect_ptrs(enc.get("desirability_script"), ep_vars)
            for vk in ep_vars:
                st_lo = dict(zero_state); st_lo[vk] = -1.0
                st_hi = dict(zero_state); st_hi[vk] = 1.0
                a_lo = bool(pfp._eval_script(enc.get("acceptability_script", True), st_lo))
                a_hi = bool(pfp._eval_script(enc.get("acceptability_script", True), st_hi))
                d_lo = float(pfp._eval_script(enc.get("desirability_script", 0.0), st_lo) or 0.0)
                d_hi = float(pfp._eval_script(enc.get("desirability_script", 0.0), st_hi) or 0.0)
                if a_lo != a_hi or abs(d_hi - d_lo) > 1e-6:
                    ending_flip_vars.add(vk)
            continue

        for opt in opts:
            # Check legality sensitivity
            lv: set[tuple[str, str]] = set()
            collect_ptrs(opt.get("visibility_script"), lv)
            collect_ptrs(opt.get("performability_script"), lv)
            for vk in lv:
                st_lo = dict(zero_state); st_lo[vk] = -1.0
                st_hi = dict(zero_state); st_hi[vk] = 1.0
                ok_lo = bool(pfp._eval_script(opt.get("visibility_script", True), st_lo)) and bool(pfp._eval_script(opt.get("performability_script", True), st_lo))
                ok_hi = bool(pfp._eval_script(opt.get("visibility_script", True), st_hi)) and bool(pfp._eval_script(opt.get("performability_script", True), st_hi))
                if ok_lo != ok_hi:
                    legality_flip_vars.add(vk)

            # Check reaction winner flip sensitivity (testing around zero & slight bias points)
            rxs = opt.get("reactions") or []
            if len(rxs) < 2:
                continue
            rv: set[tuple[str, str]] = set()
            for r in rxs:
                collect_ptrs(r.get("desirability_script"), rv)
            for vk in rv:
                flipped = False
                for base_bias in (0.0, -0.4, 0.4):
                    base = {k: base_bias for k in rv}
                    st_lo = dict(zero_state); st_lo.update(base); st_lo[vk] = -1.0
                    st_hi = dict(zero_state); st_hi.update(base); st_hi[vk] = 1.0
                    w_lo = max(rxs, key=lambda r: float(pfp._eval_script(r.get("desirability_script", 0.0), st_lo) or 0.0))["id"]
                    w_hi = max(rxs, key=lambda r: float(pfp._eval_script(r.get("desirability_script", 0.0), st_hi) or 0.0))["id"]
                    if w_lo != w_hi:
                        flipped = True
                        break
                if flipped:
                    rxn_flip_vars.add(vk)

    causal_union = rxn_flip_vars | legality_flip_vars | ending_flip_vars
    by_layer = Counter(
        "actual" if len(k.split("::")) == 1 else ("pValue" if len(k.split("::")) == 2 else "p2Value")
        for _, k in causal_union
    )

    return {
        "declared_variables": len(declared),
        "rehearsal_runs": rehearsal_runs,
        "distinct_encounters_visited": len(visited_encs),
        "dynamically_mutated_variables": len(mutated_in_play & declared),
        "counterfactual_reaction_flip_variables": len(rxn_flip_vars & declared),
        "counterfactual_legality_flip_variables": len(legality_flip_vars & declared),
        "counterfactual_ending_sensitive_variables": len(ending_flip_vars & declared),
        "total_causally_influential_variables": len(causal_union & declared),
        "causally_influential_by_layer": dict(by_layer),
    }


def main() -> int:
    data = json.loads((WORLD_DIR / "storyworld.json").read_text(encoding="utf-8"))
    twin_coupling = verify_epistemic_twin_transition_coupling(data)
    causal_audit = audit_causal_variable_coverage(data, rehearsal_runs=200)
    out = {
        "version": "TS-HG-02",
        "epistemic_twin_transition_coupling": twin_coupling,
        "causal_variable_coverage": causal_audit,
    }
    (WORLD_DIR / "causal_bridge_receipt_tshg02.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=2))
    return 0 if (twin_coupling["first_order_projected_identical"] and twin_coupling["reaction_flipped"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
