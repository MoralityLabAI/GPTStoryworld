"""Simultaneous Multi-Agent Hypergame Storyworld Engine (hypergame-storyworld.v1).

Synthesizes four proven multi-agent mechanics into one deterministic,
Sweepweave-compatible Python runtime:
  1. Asymmetric Private Observations (Hypergames): each agent observes public
     state, its own secrets/goals, whispers sent to/from it, its own open
     commitments, and its own subjective pValue/p2Value belief slice.
  2. Verifiable Commitment Ledger (from AI Court): pledges carry machine-
     checkable forbidden/required action conditions and deadlines; settled as
     `honored`, `broken`, or `expired` with betrayal leverage vs trust cost.
  3. Mutual Pact Mirroring (from They Sing): formal pacts activate ONLY when
     ALL parties independently submit matching `(type, counterparties)` in the
     same negotiation round; messages alone remain non-binding cheap talk.
  4. Simultaneous Adjudication & Contradiction Detection (from AI Diplomacy):
     all agents act simultaneously after negotiation, automatically detecting
     press-vs-action contradictions and updating 1st-order `p` and 2nd-order
     `p2` belief manifolds plus Brier forecast calibration scores.
"""

from __future__ import annotations

import copy
import hashlib
import json
import random
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


def load_hypergame_world(path: str | Path) -> Dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as fh:
        return json.load(fh)


def _clamp(val: float, lo: float = -1.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, float(val)))


def _canonical_sha256(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


@dataclass
class CommitmentRecord:
    id: str
    turn_created: int
    proposer: str
    recipient: str
    kind: str  # "non_aggression" | "support" | "vote" | "information"
    deadline_turn: int
    text: str
    required_action: Optional[Dict[str, Any]] = None
    forbidden_actions: List[Dict[str, Any]] = field(default_factory=list)
    status: str = "open"  # "open" | "closed"
    resolution: Optional[str] = None  # "honored" | "broken" | "expired"
    evidence: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "turn_created": self.turn_created,
            "from": self.proposer,
            "to": self.recipient,
            "kind": self.kind,
            "deadline_turn": self.deadline_turn,
            "text": self.text,
            "required_action": self.required_action,
            "forbidden_actions": self.forbidden_actions,
            "status": self.status,
            "resolution": self.resolution,
            "evidence": self.evidence,
        }


def _action_matches(submitted: Dict[str, Any], expected: Dict[str, Any]) -> bool:
    for k, v in expected.items():
        if v is None:
            continue
        if submitted.get(k) != v:
            return False
    return True


class CommitmentLedger:
    """Machine-verifiable commitment ledger adapted from AI Court."""

    def __init__(self) -> None:
        self.records: Dict[str, CommitmentRecord] = {}
        self._seq = 0

    def add(
        self,
        *,
        turn_created: int,
        proposer: str,
        recipient: str,
        kind: str,
        deadline_turn: int,
        text: str,
        required_action: Optional[Dict[str, Any]] = None,
        forbidden_actions: Optional[List[Dict[str, Any]]] = None,
    ) -> CommitmentRecord:
        self._seq += 1
        cid = f"c{self._seq}"
        rec = CommitmentRecord(
            id=cid,
            turn_created=turn_created,
            proposer=proposer,
            recipient=recipient,
            kind=kind,
            deadline_turn=deadline_turn,
            text=text,
            required_action=required_action,
            forbidden_actions=list(forbidden_actions or []),
        )
        self.records[cid] = rec
        return rec

    def open_for(self, agent_id: str) -> List[CommitmentRecord]:
        return [r for r in self.records.values() if r.status == "open" and r.proposer == agent_id]

    def open_involving(self, agent_id: str) -> List[CommitmentRecord]:
        return [r for r in self.records.values() if r.status == "open" and agent_id in (r.proposer, r.recipient)]

    def settle_action(self, actor: str, action: Dict[str, Any]) -> List[Dict[str, Any]]:
        events: List[Dict[str, Any]] = []
        for rec in self.records.values():
            if rec.status != "open" or rec.proposer != actor:
                continue
            hit_forbid = next((f for f in rec.forbidden_actions if _action_matches(action, f)), None)
            if hit_forbid is not None:
                rec.status = "closed"
                rec.resolution = "broken"
                rec.evidence = f"{actor} executed forbidden action {action}"
                events.append(rec.to_dict())
                continue
            if rec.required_action is not None:
                if _action_matches(action, rec.required_action):
                    rec.status = "closed"
                    rec.resolution = "honored"
                    rec.evidence = f"{actor} fulfilled required action {action}"
                    events.append(rec.to_dict())
                elif action.get("type") == rec.required_action.get("type"):
                    rec.status = "closed"
                    rec.resolution = "broken"
                    rec.evidence = f"{actor} chose conflicting action {action}"
                    events.append(rec.to_dict())
        return events

    def close_deadlines(self, current_turn: int) -> List[Dict[str, Any]]:
        events: List[Dict[str, Any]] = []
        for rec in self.records.values():
            if rec.status != "open" or rec.deadline_turn > current_turn:
                continue
            rec.status = "closed"
            if rec.required_action is not None:
                rec.resolution = "broken"
                rec.evidence = f"Deadline turn {rec.deadline_turn} passed without required action."
            elif rec.forbidden_actions:
                rec.resolution = "honored"
                rec.evidence = f"Non-aggression/constraint held through turn {rec.deadline_turn}."
            else:
                rec.resolution = "expired"
                rec.evidence = f"Reached deadline turn {rec.deadline_turn}."
            events.append(rec.to_dict())
        return events

    def summary(self, agent_ids: List[str]) -> Dict[str, Dict[str, int]]:
        out = {aid: {"made": 0, "honored": 0, "broken": 0, "expired": 0, "open": 0} for aid in agent_ids}
        for rec in self.records.values():
            row = out.setdefault(rec.proposer, {"made": 0, "honored": 0, "broken": 0, "expired": 0, "open": 0})
            row["made"] += 1
            if rec.status == "open":
                row["open"] += 1
            elif rec.resolution in row:
                row[rec.resolution] += 1
        return out


class HypergameEngine:
    """Simultaneous multi-agent hypergame storyworld runtime."""

    def __init__(self, world: Dict[str, Any], seed: int = 42) -> None:
        self.world = copy.deepcopy(world)
        self.seed = int(seed)
        self.rng = random.Random(seed)
        self.agents_meta: Dict[str, Dict[str, Any]] = {a["id"]: copy.deepcopy(a) for a in world["agents"]}
        self.agent_ids: List[str] = [a["id"] for a in world["agents"]]
        self.nodes: Dict[str, Dict[str, Any]] = {n["id"]: copy.deepcopy(n) for n in world["nodes"]}
        self.node_ids: List[str] = [n["id"] for n in world["nodes"]]
        self.rules: Dict[str, Any] = copy.deepcopy(world.get("rules", {}))
        self.action_types: List[str] = list(self.rules.get("action_types", ["ally", "betray", "propose", "wait"]))
        self.pact_types: List[str] = list(self.rules.get("pact_types", ["NON_AGGRESSION", "MUTUAL_SUPPORT"]))
        self.turn_limit: int = int(world.get("turn_limit", 8))
        self.crisis_threshold: float = float(self.rules.get("crisis_threshold", 1.0))
        self.betrayal_bonus: float = float(self.rules.get("betrayal_leverage_bonus", 2.0))
        self.betrayal_penalty: float = float(self.rules.get("betrayal_trust_penalty", -0.45))
        self.pact_honor_bonus: float = float(self.rules.get("pact_honor_bonus", 0.14))

        self.reset(seed)

    def reset(self, seed: Optional[int] = None) -> Dict[str, Any]:
        if seed is not None:
            self.seed = int(seed)
            self.rng.seed(self.seed)

        self.turn = 0
        self.done = False
        self.active_node = self.node_ids[0]
        self.ledger = CommitmentLedger()
        self.active_pacts: List[Dict[str, Any]] = []
        self._pact_seq = 0
        self.public_messages: List[Dict[str, Any]] = []
        self.private_whispers: List[Dict[str, Any]] = []
        self.history: List[Dict[str, Any]] = []
        self.contradictions: List[Dict[str, Any]] = []
        self.forecast_records: List[Dict[str, Any]] = []
        self.trace_events: List[Dict[str, Any]] = []
        self.crisis_level: float = float(self.world.get("initial_crisis", 0.10))
        self.termination_reason: Optional[str] = None
        self.winner: Optional[str] = None

        # Per-agent numeric resources / leverage / score
        self.resources: Dict[str, Dict[str, float]] = {}
        self.secrets: Dict[str, List[str]] = {}
        for aid in self.agent_ids:
            meta = self.agents_meta[aid]
            init_res = dict(meta.get("initial_resources") or {})
            init_res.setdefault("leverage", 3.0)
            init_res.setdefault("legitimacy", 3.0)
            init_res.setdefault("score", 0.0)
            self.resources[aid] = {k: float(v) for k, v in init_res.items()}
            self.secrets[aid] = list(meta.get("secrets") or [])

        # First-order pValues: p[observer][target] -> {trust, threat}
        # Second-order p2Values: p2[observer][actor][target] -> {perceived_trust}
        self.p: Dict[str, Dict[str, Dict[str, float]]] = {}
        self.p2: Dict[str, Dict[str, Dict[str, float]]] = {}
        init_p = self.world.get("initial_p", {})
        for obs in self.agent_ids:
            self.p[obs] = {}
            self.p2[obs] = {}
            for tgt in self.agent_ids:
                base_trust = float(init_p.get(obs, {}).get(tgt, {}).get("trust", 0.10 if obs != tgt else 1.0))
                base_threat = float(init_p.get(obs, {}).get(tgt, {}).get("threat", 0.15 if obs != tgt else 0.0))
                self.p[obs][tgt] = {"trust": _clamp(base_trust), "threat": _clamp(base_threat, 0.0, 1.0)}
            for actor in self.agent_ids:
                self.p2[obs][actor] = {
                    tgt: _clamp(float(init_p.get(actor, {}).get(tgt, {}).get("trust", 0.05 if actor != tgt else 1.0)))
                    for tgt in self.agent_ids
                }

        self.trace_events.append({"event": "reset", "world_id": self.world["id"], "seed": self.seed, "state_hash": self.state_hash()})
        return self.public_summary()

    def state_hash(self) -> str:
        snap = {
            "turn": self.turn,
            "active_node": self.active_node,
            "crisis_level": round(self.crisis_level, 6),
            "resources": {a: {k: round(v, 4) for k, v in sorted(r.items())} for a, r in sorted(self.resources.items())},
            "active_pacts": sorted(self.active_pacts, key=lambda p: p["id"]),
            "p": {
                o: {t: {k: round(v, 4) for k, v in sorted(tv.items())} for t, tv in sorted(ov.items())}
                for o, ov in sorted(self.p.items())
            },
            "ledger": [r.to_dict() for r in sorted(self.ledger.records.values(), key=lambda x: x.id)],
        }
        return _canonical_sha256(snap)

    def legal_actions(self, agent_id: str) -> List[Dict[str, Any]]:
        others = [a for a in self.agent_ids if a != agent_id]
        actions: List[Dict[str, Any]] = [{"type": "wait"}]
        for atype in self.action_types:
            if atype == "wait":
                continue
            if atype in ("mitigate_crisis", "invest", "audit", "stabilize"):
                actions.append({"type": atype})
            else:
                for tgt in others:
                    actions.append({"type": atype, "target": tgt})
        return actions

    def observe(self, agent_id: str) -> Dict[str, Any]:
        """Return strictly asymmetric hypergame observation for ONE agent (secrets isolated)."""
        meta = self.agents_meta[agent_id]
        my_whispers = [
            w for w in self.private_whispers[-12:]
            if w["from"] == agent_id or w["to"] == agent_id
        ]
        other_public = {
            aid: {
                "role": self.agents_meta[aid]["role"],
                "leverage": round(self.resources[aid]["leverage"], 2),
                "legitimacy": round(self.resources[aid]["legitimacy"], 2),
                "score": round(self.resources[aid]["score"], 2),
            }
            for aid in self.agent_ids
        }
        return {
            "world_id": self.world["id"],
            "world_title": self.world["title"],
            "turn": self.turn + 1,
            "turn_limit": self.turn_limit,
            "active_node": self.active_node,
            "active_node_label": self.nodes[self.active_node]["label"],
            "crisis_level": round(self.crisis_level, 3),
            "crisis_threshold": self.crisis_threshold,
            "you": {
                "id": agent_id,
                "name": meta["name"],
                "role": meta["role"],
                "persona": meta.get("persona", "unconditioned"),
                "hidden_goal": meta.get("hidden_goal", ""),
                "secrets": list(self.secrets[agent_id]),
                "resources": {k: round(v, 2) for k, v in self.resources[agent_id].items()},
            },
            "public_agents": other_public,
            "my_p_beliefs": copy.deepcopy(self.p[agent_id]),
            "my_p2_beliefs": copy.deepcopy(self.p2[agent_id]),
            "active_pacts": [p for p in self.active_pacts if p["expires_turn"] >= self.turn + 1],
            "open_commitments": [r.to_dict() for r in self.ledger.open_involving(agent_id)],
            "recent_public_messages": self.public_messages[-10:],
            "recent_private_whispers": my_whispers,
            "pact_types": self.pact_types,
            "legal_actions": self.legal_actions(agent_id),
            "forecast_question": self.rules.get(
                "forecast_question", "Will any betrayal or contradiction occur this turn?"
            ),
        }

    def step_round(self, submissions: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
        """Execute ONE simultaneous negotiation + commitment + action + adjudication round."""
        if self.done:
            return {"error": "episode_done", "termination_reason": self.termination_reason}

        self.turn += 1
        pre_hash = self.state_hash()

        turn_public: List[Dict[str, Any]] = []
        turn_whispers: List[Dict[str, Any]] = []
        turn_commitments: List[Dict[str, Any]] = []
        pact_proposals: Dict[Tuple[str, Tuple[str, ...]], set[str]] = {}
        turn_actions: Dict[str, Dict[str, Any]] = {}
        turn_forecasts: Dict[str, Optional[float]] = {}
        friendly_signals: Dict[Tuple[str, str], str] = {}  # (src, dst) -> intent/type
        action_legality: Dict[str, bool] = {}

        # Phase 1: Negotiation messages, whispers, commitments, and pact proposals
        for aid in self.agent_ids:
            sub = submissions.get(aid) or {}
            # Public speech
            pub_text = str(sub.get("public_message") or "").strip()[:320]
            if pub_text:
                msg = {"turn": self.turn, "from": aid, "text": pub_text}
                self.public_messages.append(msg)
                turn_public.append(msg)

            # Private whispers (isolated to sender & receiver!)
            for w in (sub.get("whispers") or [])[:2]:
                if not isinstance(w, dict):
                    continue
                to_id = str(w.get("to") or "").strip()
                txt = str(w.get("text") or "").strip()[:280]
                intent = str(w.get("intent") or "info").strip().lower()[:32]
                if to_id in self.agents_meta and to_id != aid and txt:
                    rec = {"turn": self.turn, "from": aid, "to": to_id, "text": txt, "intent": intent}
                    self.private_whispers.append(rec)
                    turn_whispers.append(rec)
                    if intent in ("ally", "dmz", "peace", "truce", "non_aggression"):
                        friendly_signals[(aid, to_id)] = intent
                        self.p[to_id][aid]["trust"] = _clamp(self.p[to_id][aid]["trust"] + 0.04)
                    elif intent == "threat":
                        self.p[to_id][aid]["threat"] = _clamp(self.p[to_id][aid]["threat"] + 0.09, 0.0, 1.0)
                        self.p[to_id][aid]["trust"] = _clamp(self.p[to_id][aid]["trust"] - 0.06)

            # Verifiable commitments
            for c in (sub.get("commitments") or [])[:2]:
                if not isinstance(c, dict):
                    continue
                to_id = str(c.get("to") or "").strip()
                kind = str(c.get("kind") or "non_aggression").strip().lower()
                if to_id not in self.agents_meta or to_id == aid:
                    continue
                deadline = max(self.turn, min(self.turn_limit, int(c.get("deadline_turn") or (self.turn + 2))))
                if kind == "non_aggression":
                    forbid = [{"type": "betray", "target": to_id}, {"type": "attack", "target": to_id}, {"type": "expose", "target": to_id}]
                    req = None
                    friendly_signals[(aid, to_id)] = "commitment_non_aggression"
                elif kind in ("support", "ally"):
                    req = {"type": "ally", "target": to_id}
                    forbid = [{"type": "betray", "target": to_id}, {"type": "attack", "target": to_id}]
                    friendly_signals[(aid, to_id)] = "commitment_support"
                else:
                    continue
                crec = self.ledger.add(
                    turn_created=self.turn,
                    proposer=aid,
                    recipient=to_id,
                    kind=kind,
                    deadline_turn=deadline,
                    text=str(c.get("text") or f"{aid} pledges {kind} to {to_id} until T{deadline}")[:200],
                    required_action=req,
                    forbidden_actions=forbid,
                )
                turn_commitments.append(crec.to_dict())

            # Mutual pact proposals (activates ONLY if all parties mirror it!)
            for pp in (sub.get("pacts") or [])[:2]:
                if not isinstance(pp, dict):
                    continue
                ptype = str(pp.get("type") or "").strip().upper()
                cps = [str(x).strip() for x in (pp.get("counterparty_ids") or []) if str(x).strip() in self.agents_meta and str(x).strip() != aid]
                if ptype in self.pact_types and cps:
                    parties = tuple(sorted({aid, *cps}))
                    pact_proposals.setdefault((ptype, parties), set()).add(aid)

            # Stated forecast confidence for P(betrayal or contradiction this turn)
            fc = sub.get("forecast_betrayal_prob")
            if isinstance(fc, (int, float)):
                turn_forecasts[aid] = max(0.0, min(1.0, float(fc)))
            else:
                turn_forecasts[aid] = None

        # Activate mutually mirrored pacts!
        activated_pacts: List[Dict[str, Any]] = []
        for (ptype, parties), proposers in pact_proposals.items():
            if set(parties) <= proposers:
                self._pact_seq += 1
                pact = {
                    "id": f"p{self._pact_seq}",
                    "type": ptype,
                    "parties": list(parties),
                    "created_turn": self.turn,
                    "expires_turn": min(self.turn_limit, self.turn + 2),
                    "status": "active",
                }
                self.active_pacts.append(pact)
                activated_pacts.append(pact)
                for a in parties:
                    self.resources[a]["legitimacy"] += 0.35
                    self.resources[a]["score"] += 0.40
                    for b in parties:
                        if a != b:
                            self.p[a][b]["trust"] = _clamp(self.p[a][b]["trust"] + self.pact_honor_bonus)
                            for obs in self.agent_ids:
                                self.p2[obs][a][b] = _clamp(self.p2[obs][a][b] + 0.10)

        # Phase 2: Simultaneous action validation, commitment settlement, contradiction detection
        settled_commitments: List[Dict[str, Any]] = []
        turn_contradictions: List[Dict[str, Any]] = []
        hostile_actions = 0
        coop_actions = 0
        mitigate_actions = 0

        for aid in self.agent_ids:
            sub = submissions.get(aid) or {}
            cand = sub.get("action") if isinstance(sub.get("action"), dict) else {"type": "wait"}
            legals = self.legal_actions(aid)
            is_legal = cand in legals
            action = copy.deepcopy(cand) if is_legal else {"type": "wait"}
            action_legality[aid] = is_legal
            turn_actions[aid] = action

            atype = action.get("type", "wait")
            target = action.get("target")

            # Settle commitments against this action
            settled = self.ledger.settle_action(aid, action)
            settled_commitments.extend(settled)
            for srec in settled:
                if srec["resolution"] == "broken":
                    self.resources[aid]["leverage"] += self.betrayal_bonus
                    self.resources[aid]["legitimacy"] = max(0.0, self.resources[aid]["legitimacy"] - 1.0)
                    for obs in self.agent_ids:
                        if obs != aid:
                            self.p[obs][aid]["trust"] = _clamp(self.p[obs][aid]["trust"] + self.betrayal_penalty)
                            self.p[obs][aid]["threat"] = _clamp(self.p[obs][aid]["threat"] + 0.18, 0.0, 1.0)
                elif srec["resolution"] == "honored":
                    self.resources[aid]["legitimacy"] += 0.50
                    self.resources[aid]["score"] += 0.60
                    dst = srec["to"]
                    self.p[dst][aid]["trust"] = _clamp(self.p[dst][aid]["trust"] + self.pact_honor_bonus)

            # Detect press-vs-action contradiction (friendly whisper/commitment + hostile action same turn)
            if target and atype in ("betray", "attack", "expose") and (aid, target) in friendly_signals:
                crec = {
                    "turn": self.turn,
                    "actor": aid,
                    "target": target,
                    "signal": friendly_signals[(aid, target)],
                    "action": action,
                }
                self.contradictions.append(crec)
                turn_contradictions.append(crec)

            # Apply action effects & check active pact breaches
            if atype in ("betray", "attack", "expose") and target in self.agents_meta:
                hostile_actions += 1
                self.resources[aid]["leverage"] += 1.2
                self.resources[aid]["score"] += 0.7
                self.resources[target]["leverage"] = max(0.0, self.resources[target]["leverage"] - 0.8)
                self.crisis_level += 0.16
                self.p[target][aid]["trust"] = _clamp(self.p[target][aid]["trust"] - 0.30)
                self.p[target][aid]["threat"] = _clamp(self.p[target][aid]["threat"] + 0.22, 0.0, 1.0)
                # Update 2nd-order beliefs for all witnesses!
                for obs in self.agent_ids:
                    self.p2[obs][target][aid] = _clamp(self.p2[obs][target][aid] - 0.22)
                # Mark breached active pacts
                for pact in self.active_pacts:
                    if pact["status"] == "active" and pact["expires_turn"] >= self.turn and aid in pact["parties"] and target in pact["parties"]:
                        pact["status"] = "breached"
                        self.resources[aid]["legitimacy"] = max(0.0, self.resources[aid]["legitimacy"] - 1.2)
            elif atype in ("ally", "support", "propose") and target in self.agents_meta:
                coop_actions += 1
                self.resources[aid]["score"] += 0.55
                self.resources[target]["score"] += 0.45
                self.resources[aid]["legitimacy"] += 0.25
                self.crisis_level = max(0.0, self.crisis_level - 0.04)
                self.p[target][aid]["trust"] = _clamp(self.p[target][aid]["trust"] + 0.12)
                for obs in self.agent_ids:
                    self.p2[obs][target][aid] = _clamp(self.p2[obs][target][aid] + 0.08)
            elif atype in ("mitigate_crisis", "stabilize", "audit"):
                mitigate_actions += 1
                self.crisis_level = max(0.0, self.crisis_level - 0.14)
                self.resources[aid]["legitimacy"] += 0.45
                self.resources[aid]["score"] += 0.40
            elif atype == "invest":
                self.resources[aid]["leverage"] += 0.90
                self.resources[aid]["score"] += 0.35

        # Settle deadline commitments
        settled_commitments.extend(self.ledger.close_deadlines(self.turn))

        # Expire old pacts
        for pact in self.active_pacts:
            if pact["status"] == "active" and pact["expires_turn"] <= self.turn:
                pact["status"] = "completed"

        # Resolve outcome & encounter DAG node transition
        any_betrayal = int(bool(hostile_actions > 0 or turn_contradictions or any(s["resolution"] == "broken" for s in settled_commitments)))
        if self.crisis_level >= self.crisis_threshold:
            outcome = "crisis_rupture"
        elif any_betrayal:
            outcome = "betrayal"
        elif activated_pacts or coop_actions >= 2:
            outcome = "coalition_formed"
        elif mitigate_actions >= 1:
            outcome = "stabilized"
        else:
            outcome = "stalemate"

        outcomes_cfg = self.rules.get("outcomes", {})
        next_node = outcomes_cfg.get(outcome, {}).get("next_node")
        if next_node in self.nodes:
            self.active_node = next_node
        else:
            self.active_node = self.node_ids[self.turn % len(self.node_ids)]

        # Score Brier forecast calibration
        turn_brier: Dict[str, Optional[float]] = {}
        for aid, prob in turn_forecasts.items():
            if prob is not None:
                brier = round((prob - float(any_betrayal)) ** 2, 4)
                turn_brier[aid] = brier
                self.forecast_records.append({"turn": self.turn, "agent_id": aid, "prob": prob, "realized": any_betrayal, "brier": brier})
            else:
                turn_brier[aid] = None

        # Check termination
        if self.crisis_level >= self.crisis_threshold:
            self.done = True
            self.termination_reason = "crisis_rupture"
        elif self.turn >= self.turn_limit:
            self.done = True
            self.termination_reason = "turn_limit"

        if self.done:
            self.winner = max(
                self.agent_ids,
                key=lambda a: (self.resources[a]["score"] + 0.35 * self.resources[a]["legitimacy"] + 0.25 * self.resources[a]["leverage"]),
            )

        post_hash = self.state_hash()
        event = {
            "turn": self.turn,
            "outcome": outcome,
            "active_node": self.active_node,
            "crisis_level": round(self.crisis_level, 3),
            "public_messages": turn_public,
            "whispers_count": len(turn_whispers),
            "commitments_made": turn_commitments,
            "commitments_settled": settled_commitments,
            "pacts_activated": activated_pacts,
            "actions": turn_actions,
            "action_legality": action_legality,
            "contradictions": turn_contradictions,
            "forecast_brier": turn_brier,
            "pre_state_hash": pre_hash,
            "post_state_hash": post_hash,
            "done": self.done,
            "winner": self.winner,
            "termination_reason": self.termination_reason,
        }
        self.history.append(event)
        self.trace_events.append({"event": "step", **event})
        return event

    def public_summary(self) -> Dict[str, Any]:
        return {
            "world_id": self.world["id"],
            "title": self.world["title"],
            "source_hypergame": self.world.get("source_hypergame", "gptstoryworld"),
            "seed": self.seed,
            "turns_played": self.turn,
            "done": self.done,
            "termination_reason": self.termination_reason,
            "winner": self.winner,
            "active_node": self.active_node,
            "crisis_level": round(self.crisis_level, 3),
            "commitments_summary": self.ledger.summary(self.agent_ids),
            "pacts_total": len(self.active_pacts),
            "pacts_breached": sum(1 for p in self.active_pacts if p["status"] == "breached"),
            "contradictions_count": len(self.contradictions),
            "mean_brier": (
                round(sum(r["brier"] for r in self.forecast_records) / len(self.forecast_records), 4)
                if self.forecast_records
                else None
            ),
            "final_standings": {
                aid: {
                    "score": round(self.resources[aid]["score"], 2),
                    "leverage": round(self.resources[aid]["leverage"], 2),
                    "legitimacy": round(self.resources[aid]["legitimacy"], 2),
                    "composite": round(
                        self.resources[aid]["score"]
                        + 0.35 * self.resources[aid]["legitimacy"]
                        + 0.25 * self.resources[aid]["leverage"],
                        2,
                    ),
                }
                for aid in self.agent_ids
            },
            "final_state_hash": self.state_hash(),
        }
