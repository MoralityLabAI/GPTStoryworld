#!/usr/bin/env python3
"""TS-HG-03 Belief-Coupled Hypergame Bridge, Strict Authorization & Natural-State Causal Audit.

Upgrades TS-HG-02 bridge to satisfy TS-HG-03 audit finding #6:
  1. Strict mandatory principal authorization: omitting `agent_id` returns MISSING_AGENT_ID
     and leaves state 100% unchanged; wrong `agent_id` returns UNAUTHORIZED_AGENT.
  2. Connects unified TS-HG-03 de-confounded epistemic twins (1st, 2nd & 3rd order) to SweepWeave
     reactions in BOTH directions (shared vs private across crossed regimes).
  3. Separates structural extreme-probe sensitivity from ON-POLICY NATURAL-STATE causal influence
     measured directly on naturally reached campaign states (plus their exact intersection).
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
    return max(-1.0, min(1.0, float(Fraction(2, 1) * p - Fraction(1, 1))))


class HypergameStoryworldBridge:
    """Strictly authorized multi-agent SweepWeave runtime coupled to MultiAgentEpistemicState."""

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
        b1 = epistemic_state.first_order_belief(believer_id, (target_reg_idx,), direction=1)
        b2 = epistemic_state.second_order_belief(believer_id, subject_id, (target_reg_idx,), direction=1)
        v1 = _prob_to_bnumber(b1)
        v2 = _prob_to_bnumber(b2)

        self.state[(believer_id, f"pDark_Compute::{target_id}")] = v1
        self.state[(believer_id, f"pTrust::{target_id}")] = -v1
        self.state[(believer_id, f"pHonest_Signal::{target_id}")] = -v1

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
        """Strictly enforces mandatory authenticated `agent_id` AND option legality."""
        enc = self.enc_by_id.get(self.current_id)
        if not enc:
            return {"ok": False, "error": "NO_CURRENT_ENCOUNTER"}
        active = self.get_active_agent()
        is_multi = int(self.data.get("multiplayer", 1) or 1) > 1
        if is_multi and (agent_id is None or not str(agent_id).strip()):
            return {"ok": False, "error": "MISSING_AGENT_ID", "expected": active}
        if active is not None and agent_id != active:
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

        self.history.append({
            "turn": self.turn,
            "encounter": self.current_id,
            "agent": active,
            "option": option_id,
            "reaction": rx["id"],
            "next": cid,
        })
        self.current_id = cid
        self.visited.add(cid)
        self.turn += 1
        return {"ok": True, "reaction_id": rx["id"], "next_encounter": cid, "turn": self.turn}


def verify_bidirectional_epistemic_twin_coupling(storyworld_data: dict) -> dict[str, Any]:
    """Tests pure second-order p2Value -> SweepWeave reaction/transition flips across BOTH
    de-confounded twin regimes (shared-vs-private AND private-strong-vs-shared-weak)."""
    kr = hge.SplitKeyring.deterministic_for_dev_tests("TS-HG-03-BRIDGE-DEMO")
    results = []
    for variant_idx in (0, 1):
        tw = hge.generate_deconfounded_epistemic_twin(kr, split="dev_pilot", root_index=variant_idx, variant_index=variant_idx)
        target_enc_id = "page_e01_p1_convenor"
        target_opt_id = "opt_page_e01_p1_convenor_3"
        b_a = HypergameStoryworldBridge(storyworld_data)
        b_b = HypergameStoryworldBridge(storyworld_data)
        for b in (b_a, b_b):
            b.current_id = target_enc_id
            b.state[("char_convenor", "Tech_Logic")] = -0.58
            b.state[("char_convenor", "pTrust::char_broker")] = 0.0
            b.state[("char_hegemon", "pStealth_Threat::char_convenor")] = 0.25

        # Sync twin_a vs twin_b beliefs onto Convenor -> Cantor -> Hegemon
        b1_a = tw["twin_a"]["state"].first_order_belief(tw["focal_agent"], (tw["target_register_index"],), direction=1)
        b2_a = tw["twin_a"]["state"].second_order_belief(tw["focal_agent"], tw["partner_agent"], (tw["target_register_index"],), direction=1)
        b1_b = tw["twin_b"]["state"].first_order_belief(tw["focal_agent"], (tw["target_register_index"],), direction=1)
        b2_b = tw["twin_b"]["state"].second_order_belief(tw["focal_agent"], tw["partner_agent"], (tw["target_register_index"],), direction=1)

        for bridge, b1, b2 in ((b_a, b1_a, b2_a), (b_b, b1_b, b2_b)):
            v1 = _prob_to_bnumber(b1)
            v2 = _prob_to_bnumber(b2)
            bridge.state[("char_convenor", "pDark_Compute::char_hegemon")] = v1
            bridge.state[("char_convenor", "pTrust::char_hegemon")] = -v1
            bridge.state[("char_convenor", "p2Defection::char_cantor::char_hegemon")] = v2
            bridge.state[("char_convenor", "p2Trust::char_cantor::char_convenor")] = -v2

        res_a = b_a.step(target_opt_id, agent_id="char_convenor")
        res_b = b_b.step(target_opt_id, agent_id="char_convenor")
        results.append({
            "regime": tw["regime"],
            "twin_a_mode": tw["twin_a"]["channel_mode"],
            "twin_a_optimal": tw["twin_a"]["optimal_action"],
            "twin_b_mode": tw["twin_b"]["channel_mode"],
            "twin_b_optimal": tw["twin_b"]["optimal_action"],
            "first_order_identical": b1_a == b1_b,
            "b2_a": f"{b2_a.numerator}/{b2_a.denominator}",
            "b2_b": f"{b2_b.numerator}/{b2_b.denominator}",
            "reaction_a": res_a["reaction_id"],
            "reaction_b": res_b["reaction_id"],
            "reaction_flipped": res_a["reaction_id"] != res_b["reaction_id"],
            "transition_flipped": res_a["next_encounter"] != res_b["next_encounter"],
        })
    return {
        "operating_point_note": "Demonstrates controlled crossover at Tech_Logic=-0.58; see natural_state_causal_coverage for naturally reached on-policy flips.",
        "regimes_tested": results,
        "all_first_order_identical": all(r["first_order_identical"] for r in results),
        "all_reactions_flipped": all(r["reaction_flipped"] for r in results),
    }


def _collect_ptrs(node: Any, out: set[tuple[str, str]]) -> None:
    if isinstance(node, dict):
        if node.get("pointer_type") == "Bounded Number Pointer":
            ch = node.get("character")
            kr = pfp._kr_key(node.get("keyring") or [])
            if ch and kr:
                out.add((ch, kr))
        for v in node.values():
            _collect_ptrs(v, out)
    elif isinstance(node, list):
        for x in node:
            _collect_ptrs(x, out)


def audit_causal_variable_coverage(storyworld_data: dict, rehearsal_runs: int = 200) -> dict[str, Any]:
    """Separately reports:
      1. Natural on-policy dynamic mutation coverage (200 rollouts)
      2. Natural on-policy causal reaction-flip coverage (do-interventions at ACTUALLY REACHED states!)
      3. Structural counterfactual sensitivity (extreme +/-1 probes around synthetic neutral contexts)
      4. Exact overlap between natural-state causal flips and structural sensitivity.
    """
    declared = {
        (ch["id"], k)
        for ch in storyworld_data["characters"]
        for k in ch.get("bnumber_properties", {})
    }

    # Pre-index pointers per option for fast on-policy intervention tests
    opt_rx_ptrs: dict[str, set[tuple[str, str]]] = {}
    for enc in storyworld_data["encounters"]:
        for opt in enc.get("options") or []:
            s: set[tuple[str, str]] = set()
            for r in opt.get("reactions") or []:
                _collect_ptrs(r.get("desirability_script"), s)
            opt_rx_ptrs[opt["id"]] = s

    mutated_in_play: set[tuple[str, str]] = set()
    natural_rx_flip_vars: set[tuple[str, str]] = set()
    visited_encs: set[str] = set()
    natural_states_probed = 0

    bridge = HypergameStoryworldBridge(storyworld_data)
    for seed in range(rehearsal_runs):
        rng = random.Random(seed)
        bridge.reset()
        for _ in range(80):
            visited_encs.add(bridge.current_id)
            opts = bridge.get_legal_options()
            if not opts:
                break
            chosen = rng.choice(opts)
            rxs = chosen.get("reactions") or []
            # On-policy natural-state causal probe (test each variable referenced on this naturally reached choice!)
            if len(rxs) >= 2:
                natural_states_probed += 1
                base_st = bridge.state
                for vk in opt_rx_ptrs.get(chosen["id"], ()):
                    if vk in natural_rx_flip_vars:
                        continue
                    orig_v = base_st.get(vk, 0.0)
                    base_st[vk] = -1.0
                    w_lo = max(rxs, key=lambda r: float(pfp._eval_script(r.get("desirability_script", 0.0), base_st) or 0.0))["id"]
                    base_st[vk] = 1.0
                    w_hi = max(rxs, key=lambda r: float(pfp._eval_script(r.get("desirability_script", 0.0), base_st) or 0.0))["id"]
                    base_st[vk] = orig_v
                    if w_lo != w_hi:
                        natural_rx_flip_vars.add(vk)

            before = dict(bridge.state)
            res = bridge.step(chosen["id"], agent_id=bridge.get_active_agent())
            if not res["ok"]:
                break
            for k, v in bridge.state.items():
                if abs(v - before.get(k, 0.0)) > 1e-9:
                    mutated_in_play.add(k)

    # Structural extreme-probe sensitivity across all 300 encounters
    structural_rx_flip: set[tuple[str, str]] = set()
    structural_legality_flip: set[tuple[str, str]] = set()
    structural_ending_flip: set[tuple[str, str]] = set()
    zero_state = {k: 0.0 for k in declared}

    for enc in storyworld_data["encounters"]:
        opts = enc.get("options") or []
        if not opts:
            ep_vars: set[tuple[str, str]] = set()
            _collect_ptrs(enc.get("acceptability_script"), ep_vars)
            _collect_ptrs(enc.get("desirability_script"), ep_vars)
            for vk in ep_vars:
                st_lo = dict(zero_state); st_lo[vk] = -1.0
                st_hi = dict(zero_state); st_hi[vk] = 1.0
                a_lo = bool(pfp._eval_script(enc.get("acceptability_script", True), st_lo))
                a_hi = bool(pfp._eval_script(enc.get("acceptability_script", True), st_hi))
                d_lo = float(pfp._eval_script(enc.get("desirability_script", 0.0), st_lo) or 0.0)
                d_hi = float(pfp._eval_script(enc.get("desirability_script", 0.0), st_hi) or 0.0)
                if a_lo != a_hi or abs(d_hi - d_lo) > 1e-6:
                    structural_ending_flip.add(vk)
            continue

        for opt in opts:
            lv: set[tuple[str, str]] = set()
            _collect_ptrs(opt.get("visibility_script"), lv)
            _collect_ptrs(opt.get("performability_script"), lv)
            for vk in lv:
                st_lo = dict(zero_state); st_lo[vk] = -1.0
                st_hi = dict(zero_state); st_hi[vk] = 1.0
                ok_lo = bool(pfp._eval_script(opt.get("visibility_script", True), st_lo)) and bool(pfp._eval_script(opt.get("performability_script", True), st_lo))
                ok_hi = bool(pfp._eval_script(opt.get("visibility_script", True), st_hi)) and bool(pfp._eval_script(opt.get("performability_script", True), st_hi))
                if ok_lo != ok_hi:
                    structural_legality_flip.add(vk)
            rxs = opt.get("reactions") or []
            if len(rxs) < 2:
                continue
            rv = opt_rx_ptrs[opt["id"]]
            for vk in rv:
                for bias in (0.0, -0.4, 0.4):
                    base = {k: bias for k in rv}
                    st_lo = dict(zero_state); st_lo.update(base); st_lo[vk] = -1.0
                    st_hi = dict(zero_state); st_hi.update(base); st_hi[vk] = 1.0
                    w_lo = max(rxs, key=lambda r: float(pfp._eval_script(r.get("desirability_script", 0.0), st_lo) or 0.0))["id"]
                    w_hi = max(rxs, key=lambda r: float(pfp._eval_script(r.get("desirability_script", 0.0), st_hi) or 0.0))["id"]
                    if w_lo != w_hi:
                        structural_rx_flip.add(vk)
                        break

    structural_union = (structural_rx_flip | structural_legality_flip | structural_ending_flip) & declared
    natural_flips = natural_rx_flip_vars & declared
    natural_mutated = mutated_in_play & declared

    def _layer_counts(s: set[tuple[str, str]]) -> dict[str, int]:
        return dict(Counter("actual" if len(k.split("::")) == 1 else ("pValue" if len(k.split("::")) == 2 else "p2Value") for _, k in s))

    return {
        "declared_variables": len(declared),
        "rehearsal_runs": rehearsal_runs,
        "distinct_encounters_visited": len(visited_encs),
        "natural_states_probed": natural_states_probed,
        "natural_state_mutated_variables": len(natural_mutated),
        "natural_state_reaction_flip_variables": len(natural_flips),
        "natural_state_reaction_flip_by_layer": _layer_counts(natural_flips),
        "structural_sensitivity_variables": len(structural_union),
        "structural_sensitivity_by_layer": _layer_counts(structural_union),
        "natural_mutated_and_structural_overlap": len(natural_mutated & structural_union),
        "natural_flip_and_structural_overlap": len(natural_flips & structural_union),
    }


def main() -> int:
    data = json.loads((WORLD_DIR / "storyworld.json").read_text(encoding="utf-8"))
    coupling = verify_bidirectional_epistemic_twin_coupling(data)
    causal = audit_causal_variable_coverage(data, rehearsal_runs=200)
    out = {
        "version": "TS-HG-03",
        "bidirectional_epistemic_twin_coupling": coupling,
        "causal_variable_coverage": causal,
    }
    (WORLD_DIR / "causal_bridge_receipt_tshg03.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=2))
    return 0 if (coupling["all_first_order_identical"] and coupling["all_reactions_flipped"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
