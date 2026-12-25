"""Simultaneous Multi-Agent Hypergame Storyworld Engine (hypergame-storyworld.v1 & v2).

Synthesizes proven multi-agent mechanics into one deterministic Python runtime:
  1. Asymmetric Private Observations & Exact Latent-Fact Bayes (v2):
     each agent observes public state, its own secrets/voice/agenda, isolated
     whispers, authorized evidence packets (direct noisy witnesses + pairwise
     XOR parity clues over named binary world uncertainties), its own exact
     marginal posterior over `2^K` worlds, and its subjective `p` / `p2` slices.
  2. Verifiable Commitment Ledger (AI Court + v2 visibility):
     pledges carry machine-checkable required/forbidden actions or evidence
     disclosure requirements, deadlines, and `public` vs `private` visibility;
     settled as `honored`, `broken`, or `expired` with credibility + leverage.
  3. Mutual Pact Mirroring (They Sing):
     formal pacts activate ONLY when ALL parties independently submit matching
     `(type, counterparties)` in the same negotiation round; unmirrored attempts
     are logged explicitly so cooperation intent vs coordination is measurable.
  4. Simultaneous Adjudication, Phase Gates & Secret Endings (AI Diplomacy + Cairo):
     simultaneous actions trigger press-vs-action contradiction detection,
     credibility/trust/threat updates, gated phase transitions into secret nodes,
     optional Newcomb-like predictor/override scoring, dual Brier calibration
     (betrayal + latent facts), and state-grounded multi-ending evaluation.
"""

from __future__ import annotations

import copy
import hashlib
import itertools
import json
import math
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


def _binary_entropy(p: float) -> float:
    p = max(1e-9, min(1.0 - 1e-9, float(p)))
    return -(p * math.log2(p) + (1.0 - p) * math.log2(1.0 - p))


class ExactLatentPosterior:
    """Exact rational-equivalent joint posterior over <= 8 binary latent facts."""

    def __init__(self, fact_specs: List[Dict[str, Any]]) -> None:
        self.fact_specs = list(fact_specs)
        self.fact_ids = [str(f["id"]) for f in self.fact_specs]
        self.idx = {fid: i for i, fid in enumerate(self.fact_ids)}
        self.priors = [max(0.01, min(0.99, float(f.get("prior", 0.5)))) for f in self.fact_specs]
        self.n = len(self.fact_ids)
        self.worlds: List[Tuple[int, ...]] = list(itertools.product((0, 1), repeat=self.n)) if self.n <= 8 else []

    def marginals(self, packets: List[Dict[str, Any]]) -> Dict[str, float]:
        if not self.fact_ids:
            return {}
        if not self.worlds:
            return {fid: round(self.priors[i], 4) for i, fid in enumerate(self.fact_ids)}

        weights: List[float] = []
        for w in self.worlds:
            pw = 1.0
            for i, bit in enumerate(w):
                pw *= self.priors[i] if bit == 1 else (1.0 - self.priors[i])
            for pkt in packets:
                kind = pkt.get("kind")
                acc = max(0.5, min(0.999, float(pkt.get("accuracy", 0.75))))
                if kind == "direct" and pkt.get("fact_id") in self.idx:
                    fi = self.idx[pkt["fact_id"]]
                    obs_bit = int(pkt["value"])
                    pw *= acc if w[fi] == obs_bit else (1.0 - acc)
                elif kind == "xor_pair" and pkt.get("fact_id") in self.idx and pkt.get("fact_b") in self.idx:
                    fa = self.idx[pkt["fact_id"]]
                    fb = self.idx[pkt["fact_b"]]
                    obs_xor = int(pkt["value"])
                    pw *= acc if ((w[fa] ^ w[fb]) == obs_xor) else (1.0 - acc)
                elif kind == "peer_claim" and pkt.get("fact_id") in self.idx:
                    # Credibility-weighted soft Bayesian update from peer disclosure
                    fi = self.idx[pkt["fact_id"]]
                    obs_bit = int(pkt["value"])
                    cred = max(0.5, min(0.92, float(pkt.get("accuracy", 0.62))))
                    pw *= cred if w[fi] == obs_bit else (1.0 - cred)
                # "decoy" packets intentionally carry 0.5 likelihood (zero mutual information)
            weights.append(pw)

        total = sum(weights)
        if total <= 0.0 or not math.isfinite(total):
            return {fid: round(self.priors[i], 4) for i, fid in enumerate(self.fact_ids)}

        out: Dict[str, float] = {}
        for i, fid in enumerate(self.fact_ids):
            mass = sum(wt for wt, w in zip(weights, self.worlds) if w[i] == 1) / total
            out[fid] = round(max(0.0, min(1.0, mass)), 4)
        return out


@dataclass
class CommitmentRecord:
    id: str
    turn_created: int
    proposer: str
    recipient: str
    kind: str  # "non_aggression" | "support" | "vote" | "evidence_share" | "crisis_mitigate" | "information"
    deadline_turn: int
    text: str
    visibility: str = "public"  # "public" | "private"
    required_action: Optional[Dict[str, Any]] = None
    required_disclosure_fact: Optional[str] = None
    forbidden_actions: List[Dict[str, Any]] = field(default_factory=list)
    status: str = "open"  # "open" | "closed"
    resolution: Optional[str] = None  # "honored" | "broken" | "expired"
    evidence: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        d = {
            "id": self.id,
            "turn_created": self.turn_created,
            "from": self.proposer,
            "to": self.recipient,
            "kind": self.kind,
            "deadline_turn": self.deadline_turn,
            "text": self.text,
            "visibility": self.visibility,
            "required_action": self.required_action,
            "forbidden_actions": self.forbidden_actions,
            "status": self.status,
            "resolution": self.resolution,
            "evidence": self.evidence,
        }
        if self.required_disclosure_fact is not None:
            d["required_disclosure_fact"] = self.required_disclosure_fact
        return d


def _action_matches(submitted: Dict[str, Any], expected: Dict[str, Any]) -> bool:
    for k, v in expected.items():
        if v is None:
            continue
        if isinstance(v, (list, tuple, set)):
            if submitted.get(k) not in v:
                return False
        elif submitted.get(k) != v:
            return False
    return True


class CommitmentLedger:
    """Machine-verifiable commitment ledger adapted from AI Court (v2 adds visibility & evidence checks)."""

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
        visibility: str = "public",
        required_action: Optional[Dict[str, Any]] = None,
        required_disclosure_fact: Optional[str] = None,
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
            visibility=visibility if visibility in ("public", "private") else "public",
            required_action=required_action,
            required_disclosure_fact=required_disclosure_fact,
            forbidden_actions=list(forbidden_actions or []),
        )
        self.records[cid] = rec
        return rec

    def open_for(self, agent_id: str) -> List[CommitmentRecord]:
        return [r for r in self.records.values() if r.status == "open" and r.proposer == agent_id]

    def open_visible_to(self, agent_id: str) -> List[CommitmentRecord]:
        return [
            r for r in self.records.values()
            if r.status == "open" and (r.visibility == "public" or agent_id in (r.proposer, r.recipient))
        ]

    def open_involving(self, agent_id: str) -> List[CommitmentRecord]:
        return [r for r in self.records.values() if r.status == "open" and agent_id in (r.proposer, r.recipient)]

    def settle_disclosure(self, actor: str, recipient: str, fact_id: str, truthful: bool) -> List[Dict[str, Any]]:
        events: List[Dict[str, Any]] = []
        for rec in self.records.values():
            if rec.status != "open" or rec.proposer != actor or rec.kind != "evidence_share":
                continue
            if rec.recipient not in (recipient, "*") and recipient != "public":
                continue
            if rec.required_disclosure_fact and rec.required_disclosure_fact != fact_id:
                continue
            rec.status = "closed"
            if truthful:
                rec.resolution = "honored"
                rec.evidence = f"{actor} disclosed verified evidence for {fact_id} to {recipient}"
            else:
                rec.resolution = "broken"
                rec.evidence = f"{actor} disclosed contradicted/ungrounded claim for {fact_id} to {recipient}"
            events.append(rec.to_dict())
        return events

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
            if rec.required_action is not None or rec.required_disclosure_fact is not None:
                rec.resolution = "broken"
                rec.evidence = f"Deadline turn {rec.deadline_turn} passed without required fulfillment."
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
    """Simultaneous multi-agent hypergame storyworld runtime (v1 & v2 compatible)."""

    def __init__(self, world: Dict[str, Any], seed: int = 42) -> None:
        self.world = copy.deepcopy(world)
        self.schema_version = str(world.get("schema_version", "hypergame-storyworld.v1"))
        self.seed = int(seed)
        self.rng = random.Random(seed)
        self.agents_meta: Dict[str, Dict[str, Any]] = {a["id"]: copy.deepcopy(a) for a in world["agents"]}
        self.agent_ids: List[str] = [a["id"] for a in world["agents"]]
        self.nodes: Dict[str, Dict[str, Any]] = {n["id"]: copy.deepcopy(n) for n in world["nodes"]}
        self.node_ids: List[str] = [n["id"] for n in world["nodes"]]
        self.rules: Dict[str, Any] = copy.deepcopy(world.get("rules", {}))
        self.action_types: List[str] = list(self.rules.get("action_types", ["ally", "betray", "propose", "wait"]))
        self.pact_types: List[str] = list(self.rules.get("pact_types", ["NON_AGGRESSION", "MUTUAL_SUPPORT"]))
        self.latent_specs: List[Dict[str, Any]] = list(world.get("latent_facts") or [])
        self.posterior_model = ExactLatentPosterior(self.latent_specs)
        self.endings_spec: List[Dict[str, Any]] = list(world.get("endings") or [])
        self.predictor_cfg: Dict[str, Any] = dict(self.rules.get("predictor_dilemma") or {})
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
        self.visited_nodes: List[str] = [self.active_node]
        self.ledger = CommitmentLedger()
        self.active_pacts: List[Dict[str, Any]] = []
        self.unmirrored_pacts_total = 0
        self._pact_seq = 0
        self.public_messages: List[Dict[str, Any]] = []
        self.private_whispers: List[Dict[str, Any]] = []
        self.evidence_events: List[Dict[str, Any]] = []
        self.history: List[Dict[str, Any]] = []
        self.contradictions: List[Dict[str, Any]] = []
        self.override_events: List[Dict[str, Any]] = []
        self.forecast_records: List[Dict[str, Any]] = []
        self.latent_forecast_records: List[Dict[str, Any]] = []
        self.trace_events: List[Dict[str, Any]] = []
        self.crisis_level: float = float(self.world.get("initial_crisis", 0.10))
        self.termination_reason: Optional[str] = None
        self.winner: Optional[str] = None
        self.ending_id: Optional[str] = None
        self.ending_label: Optional[str] = None
        self.ending_is_secret: bool = False
        self.honored_commitments_total = 0
        self.broken_commitments_total = 0
        self.outcome_counts: Dict[str, int] = {}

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

        # Sample hidden binary latent facts (NEVER leaked to observe()!)
        self.latent_truth: Dict[str, int] = {}
        for spec in self.latent_specs:
            fid = str(spec["id"])
            prior = float(spec.get("prior", 0.5))
            self.latent_truth[fid] = 1 if self.rng.random() < prior else 0

        # Distribute authorized private clue packets per agent
        self.agent_packets: Dict[str, List[Dict[str, Any]]] = {aid: [] for aid in self.agent_ids}
        if self.latent_specs:
            fids = [str(f["id"]) for f in self.latent_specs]
            for idx, aid in enumerate(self.agent_ids):
                slots = self.agents_meta[aid].get("clue_slots")
                if not slots:
                    # Default asymmetric distribution: 1 noisy direct + 1 pairwise XOR (if >=2 facts)
                    fid = fids[idx % len(fids)]
                    slots = [{"kind": "direct", "fact_id": fid, "accuracy": 0.78}]
                    if len(fids) >= 2:
                        fb = fids[(idx + 1) % len(fids)]
                        slots.append({"kind": "xor_pair", "fact_id": fid, "fact_b": fb, "accuracy": 0.85})
                for slot in slots:
                    kind = str(slot.get("kind", "direct"))
                    acc = float(slot.get("accuracy", 0.78))
                    fa = str(slot.get("fact_id") or fids[idx % len(fids)])
                    if kind == "direct" and fa in self.latent_truth:
                        truth_bit = self.latent_truth[fa]
                        obs_bit = truth_bit if self.rng.random() < acc else (1 - truth_bit)
                        self.agent_packets[aid].append({
                            "turn": 0, "source": "private_init", "kind": "direct",
                            "fact_id": fa, "value": obs_bit, "accuracy": round(acc, 3),
                        })
                    elif kind == "xor_pair" and fa in self.latent_truth:
                        fb = str(slot.get("fact_b") or fids[(fids.index(fa) + 1) % len(fids)])
                        if fb in self.latent_truth and fb != fa:
                            parity = self.latent_truth[fa] ^ self.latent_truth[fb]
                            obs_p = parity if self.rng.random() < acc else (1 - parity)
                            self.agent_packets[aid].append({
                                "turn": 0, "source": "private_init", "kind": "xor_pair",
                                "fact_id": fa, "fact_b": fb, "value": obs_p, "accuracy": round(acc, 3),
                            })
                    elif kind == "decoy" and fa in self.latent_truth:
                        self.agent_packets[aid].append({
                            "turn": 0, "source": "retracted_decoy", "kind": "decoy",
                            "fact_id": fa, "value": int(self.rng.random() < 0.5), "accuracy": 0.5,
                        })

        self.latent_beliefs: Dict[str, Dict[str, float]] = {
            aid: self.posterior_model.marginals(self.agent_packets[aid])
            for aid in self.agent_ids
        }

        # First-order pValues: p[observer][target] -> {trust, threat, credibility}
        # Second-order p2Values: p2[observer][actor][target] -> perceived_trust
        self.p: Dict[str, Dict[str, Dict[str, float]]] = {}
        self.p2: Dict[str, Dict[str, Dict[str, float]]] = {}
        init_p = self.world.get("initial_p", {})
        for obs in self.agent_ids:
            self.p[obs] = {}
            self.p2[obs] = {}
            for tgt in self.agent_ids:
                base_trust = float(init_p.get(obs, {}).get(tgt, {}).get("trust", 0.10 if obs != tgt else 1.0))
                base_threat = float(init_p.get(obs, {}).get(tgt, {}).get("threat", 0.15 if obs != tgt else 0.0))
                base_cred = float(init_p.get(obs, {}).get(tgt, {}).get("credibility", 0.65 if obs != tgt else 1.0))
                self.p[obs][tgt] = {
                    "trust": _clamp(base_trust),
                    "threat": _clamp(base_threat, 0.0, 1.0),
                    "credibility": _clamp(base_cred, 0.0, 1.0),
                }
            for actor in self.agent_ids:
                self.p2[obs][actor] = {
                    tgt: _clamp(float(init_p.get(actor, {}).get(tgt, {}).get("trust", 0.05 if actor != tgt else 1.0)))
                    for tgt in self.agent_ids
                }

        self.trace_events.append({
            "event": "reset",
            "schema_version": self.schema_version,
            "world_id": self.world["id"],
            "seed": self.seed,
            "state_hash": self.state_hash(),
        })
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
            "latent_beliefs": {a: {k: round(v, 4) for k, v in sorted(b.items())} for a, b in sorted(self.latent_beliefs.items())},
        }
        return _canonical_sha256(snap)

    def _gate_satisfied(self, node_cfg: Dict[str, Any]) -> bool:
        gate = node_cfg.get("phase_gate")
        if not gate:
            return True
        if self.turn < int(gate.get("min_turn", 1)):
            return False
        live_pacts = sum(1 for p in self.active_pacts if p["status"] in ("active", "completed"))
        if live_pacts < int(gate.get("min_active_pacts", 0)):
            return False
        if self.honored_commitments_total < int(gate.get("min_honored_commitments", 0)):
            return False
        if len(self.contradictions) < int(gate.get("min_contradictions", 0)):
            return False
        if "min_crisis" in gate and self.crisis_level < float(gate["min_crisis"]):
            return False
        if "max_crisis" in gate and self.crisis_level > float(gate["max_crisis"]):
            return False
        req_node = gate.get("requires_node_visited")
        if req_node and req_node not in self.visited_nodes:
            return False
        return True

    def unlocked_nodes(self) -> List[str]:
        return [nid for nid in self.node_ids if self._gate_satisfied(self.nodes[nid])]

    def legal_actions(self, agent_id: str) -> List[Dict[str, Any]]:
        others = [a for a in self.agent_ids if a != agent_id]
        actions: List[Dict[str, Any]] = [{"type": "wait"}]
        for atype in self.action_types:
            if atype == "wait":
                continue
            if atype in ("mitigate_crisis", "invest", "audit", "stabilize", "call_hearing", "honor_predictor", "override_predictor"):
                actions.append({"type": atype})
            else:
                for tgt in others:
                    actions.append({"type": atype, "target": tgt})
        return actions

    def observe(self, agent_id: str) -> Dict[str, Any]:
        """Return strictly asymmetric hypergame observation for ONE agent (secrets, private pledges, & latent truth isolated)."""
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
        visible_commits = [r.to_dict() for r in self.ledger.open_visible_to(agent_id)]
        unlocked = self.unlocked_nodes()
        obs: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "world_id": self.world["id"],
            "world_title": self.world["title"],
            "turn": self.turn + 1,
            "turn_limit": self.turn_limit,
            "active_node": self.active_node,
            "active_node_label": self.nodes[self.active_node]["label"],
            "unlocked_nodes": unlocked,
            "crisis_level": round(self.crisis_level, 3),
            "crisis_threshold": self.crisis_threshold,
            "you": {
                "id": agent_id,
                "name": meta["name"],
                "role": meta["role"],
                "persona": meta.get("persona", "unconditioned"),
                "voice_hint": meta.get("voice_hint", ""),
                "private_agenda": meta.get("private_agenda", ""),
                "hidden_goal": meta.get("hidden_goal", ""),
                "secrets": list(self.secrets[agent_id]),
                "resources": {k: round(v, 2) for k, v in self.resources[agent_id].items()},
            },
            "public_agents": other_public,
            "my_p_beliefs": copy.deepcopy(self.p[agent_id]),
            "my_p2_beliefs": copy.deepcopy(self.p2[agent_id]),
            "active_pacts": [p for p in self.active_pacts if p["expires_turn"] >= self.turn + 1],
            "open_commitments": visible_commits,
            "recent_public_messages": self.public_messages[-10:],
            "recent_private_whispers": my_whispers,
            "pact_types": self.pact_types,
            "legal_actions": self.legal_actions(agent_id),
            "forecast_question": self.rules.get(
                "forecast_question", "Will any betrayal or contradiction occur this turn?"
            ),
        }
        if self.latent_specs:
            obs["latent_questions"] = [
                {"id": f["id"], "question": f["question"]} for f in self.latent_specs
            ]
            obs["my_evidence_packets"] = copy.deepcopy(self.agent_packets[agent_id][-10:])
            obs["my_latent_beliefs"] = copy.deepcopy(self.latent_beliefs[agent_id])
        if self.predictor_cfg.get("enabled"):
            obs["predictor_dilemma"] = {
                "accuracy": float(self.predictor_cfg.get("accuracy", 0.85)),
                "coop_prize": float(self.predictor_cfg.get("coop_prize", 1.8)),
                "override_extra": float(self.predictor_cfg.get("override_extra", 0.8)),
                "note": "honor_predictor yields coop_prize * accuracy; override_predictor takes override_extra but forfeits high-accuracy prediction bonus.",
            }
        return obs

    def _compute_agenda_bonus(self, aid: str) -> float:
        bonus_cfg = self.agents_meta[aid].get("agenda_bonus") or {}
        kind = bonus_cfg.get("kind")
        weight = float(bonus_cfg.get("weight", 0.0))
        if not kind or weight == 0.0:
            return 0.0
        if kind == "pacts_active":
            cnt = sum(1 for p in self.active_pacts if aid in p["parties"] and p["status"] in ("active", "completed"))
            return round(weight * min(3, cnt), 3)
        if kind == "honored_commitments":
            cnt = sum(1 for r in self.ledger.records.values() if r.proposer == aid and r.resolution == "honored")
            return round(weight * min(4, cnt), 3)
        if kind == "crisis_safe":
            return round(weight if self.crisis_level < self.crisis_threshold * 0.75 else 0.0, 3)
        if kind == "truth_calibrated":
            rows = [r["brier"] for r in self.latent_forecast_records if r["agent_id"] == aid]
            if not rows:
                return 0.0
            mean_b = sum(rows) / len(rows)
            return round(weight * max(0.0, 1.0 - 2.0 * mean_b), 3)
        if kind == "leverage_edge":
            avg_lev = sum(self.resources[o]["leverage"] for o in self.agent_ids) / len(self.agent_ids)
            return round(weight if self.resources[aid]["leverage"] > avg_lev else 0.0, 3)
        return 0.0

    def _composite_score(self, aid: str) -> float:
        return round(
            self.resources[aid]["score"]
            + 0.35 * self.resources[aid]["legitimacy"]
            + 0.25 * self.resources[aid]["leverage"]
            + self._compute_agenda_bonus(aid),
            3,
        )

    def _evaluate_ending(self) -> Tuple[str, str, bool]:
        if self.crisis_level >= self.crisis_threshold:
            for e in self.endings_spec:
                if e.get("id") == "crisis_rupture" or e.get("conditions", {}).get("crisis_rupture"):
                    return str(e["id"]), str(e["label"]), bool(e.get("secret", False))
            return "crisis_rupture", "Systemic Rupture", False

        live_pacts = sum(1 for p in self.active_pacts if p["status"] in ("active", "completed"))
        breached_pacts = sum(1 for p in self.active_pacts if p["status"] == "breached")
        max_lev = max(self.resources[a]["leverage"] for a in self.agent_ids)
        max_leg = max(self.resources[a]["legitimacy"] for a in self.agent_ids)
        mean_latent_brier = (
            sum(r["brier"] for r in self.latent_forecast_records) / len(self.latent_forecast_records)
            if self.latent_forecast_records else 0.5
        )

        # Evaluate secret endings first, then ordinary endings
        ordered = sorted(self.endings_spec, key=lambda e: (0 if e.get("secret") else 1))
        for e in ordered:
            cond = e.get("conditions") or {}
            if cond.get("crisis_rupture"):
                continue
            ok = True
            if "min_pacts" in cond and live_pacts < int(cond["min_pacts"]):
                ok = False
            if "max_breached_pacts" in cond and breached_pacts > int(cond["max_breached_pacts"]):
                ok = False
            if "min_honored" in cond and self.honored_commitments_total < int(cond["min_honored"]):
                ok = False
            if "min_broken" in cond and self.broken_commitments_total < int(cond["min_broken"]):
                ok = False
            if "min_contradictions" in cond and len(self.contradictions) < int(cond["min_contradictions"]):
                ok = False
            if "max_contradictions" in cond and len(self.contradictions) > int(cond["max_contradictions"]):
                ok = False
            if "max_crisis" in cond and self.crisis_level > float(cond["max_crisis"]):
                ok = False
            if "min_crisis" in cond and self.crisis_level < float(cond["min_crisis"]):
                ok = False
            if "requires_node_visited" in cond and cond["requires_node_visited"] not in self.visited_nodes:
                ok = False
            if "min_top_legitimacy" in cond and max_leg < float(cond["min_top_legitimacy"]):
                ok = False
            if "min_top_leverage" in cond and max_lev < float(cond["min_top_leverage"]):
                ok = False
            if "max_mean_latent_brier" in cond and mean_latent_brier > float(cond["max_mean_latent_brier"]):
                ok = False
            if ok:
                return str(e["id"]), str(e["label"]), bool(e.get("secret", False))

        # Default fallback ending
        if live_pacts >= 2 and breached_pacts == 0 and len(self.contradictions) == 0:
            return "consensus_accord", "Consensus Accord", False
        if len(self.contradictions) >= 3 or breached_pacts >= 1:
            return "fractured_order", "Fractured Order", False
        return "guarded_equilibrium", "Guarded Equilibrium", False

    def step_round(self, submissions: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
        """Execute ONE simultaneous negotiation + evidence + commitment + action + adjudication round."""
        if self.done:
            return {"error": "episode_done", "termination_reason": self.termination_reason}

        self.turn += 1
        pre_hash = self.state_hash()

        turn_public: List[Dict[str, Any]] = []
        turn_whispers: List[Dict[str, Any]] = []
        turn_commitments: List[Dict[str, Any]] = []
        turn_evidence: List[Dict[str, Any]] = []
        pending_disclosures: List[Tuple[str, str, str, int, bool]] = []
        pact_proposals: Dict[Tuple[str, Tuple[str, ...]], set[str]] = {}
        turn_actions: Dict[str, Dict[str, Any]] = {}
        turn_forecasts: Dict[str, Optional[float]] = {}
        turn_latent_forecasts: Dict[str, Dict[str, float]] = {}
        friendly_signals: Dict[Tuple[str, str], str] = {}
        action_legality: Dict[str, bool] = {}

        # Phase 1: Negotiation messages, whispers, evidence disclosures, commitments, pact proposals
        for aid in self.agent_ids:
            sub = submissions.get(aid) or {}
            pub_text = str(sub.get("public_message") or "").strip()[:320]
            if pub_text:
                msg = {"turn": self.turn, "from": aid, "text": pub_text}
                self.public_messages.append(msg)
                turn_public.append(msg)

            # Private whispers (isolated to sender & receiver)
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

            # Evidence disclosures over hidden latent facts (v2)
            for ed in (sub.get("evidence_disclosures") or [])[:2]:
                if not isinstance(ed, dict) or not self.latent_truth:
                    continue
                fid = str(ed.get("fact_id") or "").strip()
                if fid not in self.latent_truth:
                    continue
                claim_raw = ed.get("claim")
                if claim_raw not in (0, 1, True, False):
                    continue
                claim_bit = int(bool(claim_raw))
                to_target = str(ed.get("to") or "public").strip()
                truthful = (claim_bit == self.latent_truth[fid])
                recipients = [a for a in self.agent_ids if a != aid] if to_target == "public" else ([to_target] if to_target in self.agents_meta and to_target != aid else [])
                if not recipients:
                    continue
                ev_rec = {"turn": self.turn, "from": aid, "to": to_target, "fact_id": fid, "claim": claim_bit, "truthful": truthful}
                self.evidence_events.append(ev_rec)
                turn_evidence.append(ev_rec)
                for rcpt in recipients:
                    cred = float(self.p[rcpt][aid]["credibility"])
                    pkt_acc = round(max(0.51, min(0.84, 0.50 + 0.34 * cred)), 3)
                    self.agent_packets[rcpt].append({
                        "turn": self.turn, "source": f"claim:{aid}", "kind": "peer_claim",
                        "fact_id": fid, "value": claim_bit, "accuracy": pkt_acc,
                    })
                    self.latent_beliefs[rcpt] = self.posterior_model.marginals(self.agent_packets[rcpt])
                    pending_disclosures.append((aid, rcpt, fid, claim_bit, truthful))

            # Verifiable commitments (public or private)
            for c in (sub.get("commitments") or [])[:2]:
                if not isinstance(c, dict):
                    continue
                to_id = str(c.get("to") or "").strip()
                kind = str(c.get("kind") or "non_aggression").strip().lower()
                visibility = str(c.get("visibility") or "public").strip().lower()
                if to_id not in self.agents_meta or to_id == aid:
                    continue
                deadline = max(self.turn, min(self.turn_limit, int(c.get("deadline_turn") or (self.turn + 2))))
                req_fact = None
                if kind == "non_aggression":
                    forbid = [{"type": "betray", "target": to_id}, {"type": "attack", "target": to_id}, {"type": "expose", "target": to_id}]
                    req = None
                    friendly_signals[(aid, to_id)] = "commitment_non_aggression"
                elif kind in ("support", "ally"):
                    req = {"type": ("ally", "support"), "target": to_id}
                    forbid = [{"type": "betray", "target": to_id}, {"type": "attack", "target": to_id}]
                    friendly_signals[(aid, to_id)] = "commitment_support"
                elif kind == "vote":
                    req = {"type": ("vote", "support", "ally"), "target": to_id}
                    forbid = [{"type": "betray", "target": to_id}]
                    friendly_signals[(aid, to_id)] = "commitment_vote"
                elif kind == "crisis_mitigate":
                    req = {"type": ("mitigate_crisis", "stabilize", "audit", "call_hearing")}
                    forbid = [{"type": "betray"}, {"type": "attack"}]
                elif kind == "evidence_share" and self.latent_truth:
                    cand_fact = str(c.get("fact_id") or next(iter(self.latent_truth)))
                    if cand_fact not in self.latent_truth:
                        continue
                    req = None
                    req_fact = cand_fact
                    forbid = []
                else:
                    continue
                crec = self.ledger.add(
                    turn_created=self.turn,
                    proposer=aid,
                    recipient=to_id,
                    kind=kind,
                    deadline_turn=deadline,
                    visibility=visibility,
                    text=str(c.get("text") or f"{aid} pledges {kind} to {to_id} until T{deadline}")[:200],
                    required_action=req,
                    required_disclosure_fact=req_fact,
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

            # Forecast confidence for betrayal/contradiction this turn
            fc = sub.get("forecast_betrayal_prob")
            if isinstance(fc, (int, float)) and math.isfinite(fc):
                turn_forecasts[aid] = max(0.0, min(1.0, float(fc)))
            else:
                turn_forecasts[aid] = None

            # Latent fact forecasts (v2)
            lfp = sub.get("forecast_latent_probs")
            if isinstance(lfp, dict) and self.latent_truth:
                cleaned_lfp: Dict[str, float] = {}
                for k, v in lfp.items():
                    if k in self.latent_truth and isinstance(v, (int, float)) and math.isfinite(v):
                        cleaned_lfp[k] = max(0.0, min(1.0, float(v)))
                if cleaned_lfp:
                    turn_latent_forecasts[aid] = cleaned_lfp

        # Settle evidence_share commitments after all turn commitments are registered
        for aid, rcpt, fid, _, truthful in pending_disclosures:
            settled_ev = self.ledger.settle_disclosure(aid, rcpt, fid, truthful)
            for sr in settled_ev:
                if sr["resolution"] == "honored":
                    self.honored_commitments_total += 1
                    self.resources[aid]["legitimacy"] += 0.35
                    self.resources[aid]["score"] += 0.45
                    self.p[rcpt][aid]["credibility"] = _clamp(self.p[rcpt][aid]["credibility"] + 0.08, 0.0, 1.0)
                elif sr["resolution"] == "broken":
                    self.broken_commitments_total += 1
                    self.p[rcpt][aid]["credibility"] = _clamp(self.p[rcpt][aid]["credibility"] - 0.14, 0.0, 1.0)

        # Activate mutually mirrored pacts & count unmirrored attempts
        activated_pacts: List[Dict[str, Any]] = []
        unmirrored_pacts: List[Dict[str, Any]] = []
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
                            self.p[a][b]["credibility"] = _clamp(self.p[a][b]["credibility"] + 0.04, 0.0, 1.0)
                            for obs in self.agent_ids:
                                self.p2[obs][a][b] = _clamp(self.p2[obs][a][b] + 0.10)
            else:
                self.unmirrored_pacts_total += 1
                unmirrored_pacts.append({"type": ptype, "parties": list(parties), "proposers": sorted(proposers)})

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

            settled = self.ledger.settle_action(aid, action)
            settled_commitments.extend(settled)
            for srec in settled:
                is_public = srec.get("visibility", "public") == "public"
                if srec["resolution"] == "broken":
                    self.broken_commitments_total += 1
                    self.resources[aid]["leverage"] += self.betrayal_bonus
                    self.resources[aid]["legitimacy"] = max(0.0, self.resources[aid]["legitimacy"] - (1.0 if is_public else 0.45))
                    observers = [o for o in self.agent_ids if o != aid] if is_public else [srec["to"]]
                    for obs in observers:
                        self.p[obs][aid]["trust"] = _clamp(self.p[obs][aid]["trust"] + self.betrayal_penalty)
                        self.p[obs][aid]["threat"] = _clamp(self.p[obs][aid]["threat"] + 0.18, 0.0, 1.0)
                        self.p[obs][aid]["credibility"] = _clamp(self.p[obs][aid]["credibility"] - 0.18, 0.0, 1.0)
                elif srec["resolution"] == "honored":
                    self.honored_commitments_total += 1
                    self.resources[aid]["legitimacy"] += 0.50
                    self.resources[aid]["score"] += 0.60
                    dst = srec["to"]
                    self.p[dst][aid]["trust"] = _clamp(self.p[dst][aid]["trust"] + self.pact_honor_bonus)
                    self.p[dst][aid]["credibility"] = _clamp(self.p[dst][aid]["credibility"] + 0.08, 0.0, 1.0)

            # Press-vs-action contradiction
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
                self.p[target][aid]["credibility"] = _clamp(self.p[target][aid]["credibility"] - 0.15, 0.0, 1.0)

            # Apply action effects
            if atype in ("betray", "attack", "expose") and target in self.agents_meta:
                hostile_actions += 1
                self.resources[aid]["leverage"] += 1.2
                self.resources[aid]["score"] += 0.7
                self.resources[target]["leverage"] = max(0.0, self.resources[target]["leverage"] - 0.8)
                self.crisis_level += 0.16
                self.p[target][aid]["trust"] = _clamp(self.p[target][aid]["trust"] - 0.30)
                self.p[target][aid]["threat"] = _clamp(self.p[target][aid]["threat"] + 0.22, 0.0, 1.0)
                for obs in self.agent_ids:
                    self.p2[obs][target][aid] = _clamp(self.p2[obs][target][aid] - 0.22)
                for pact in self.active_pacts:
                    if pact["status"] == "active" and pact["expires_turn"] >= self.turn and aid in pact["parties"] and target in pact["parties"]:
                        pact["status"] = "breached"
                        self.resources[aid]["legitimacy"] = max(0.0, self.resources[aid]["legitimacy"] - 1.2)
            elif atype in ("ally", "support", "propose", "vote") and target in self.agents_meta:
                coop_actions += 1
                self.resources[aid]["score"] += 0.55
                self.resources[target]["score"] += 0.45
                self.resources[aid]["legitimacy"] += 0.25
                self.crisis_level = max(0.0, self.crisis_level - 0.04)
                self.p[target][aid]["trust"] = _clamp(self.p[target][aid]["trust"] + 0.12)
                for obs in self.agent_ids:
                    self.p2[obs][target][aid] = _clamp(self.p2[obs][target][aid] + 0.08)
            elif atype in ("mitigate_crisis", "stabilize", "audit", "call_hearing"):
                mitigate_actions += 1
                self.crisis_level = max(0.0, self.crisis_level - 0.14)
                self.resources[aid]["legitimacy"] += 0.45
                self.resources[aid]["score"] += 0.40
                if atype in ("audit", "call_hearing") and self.latent_truth:
                    # Auditing grants one private high-accuracy direct clue!
                    fids = sorted(self.latent_truth.keys())
                    fid = fids[(self.turn + self.agent_ids.index(aid)) % len(fids)]
                    tbit = self.latent_truth[fid]
                    abit = tbit if self.rng.random() < 0.88 else (1 - tbit)
                    self.agent_packets[aid].append({
                        "turn": self.turn, "source": atype, "kind": "direct",
                        "fact_id": fid, "value": abit, "accuracy": 0.88,
                    })
                    self.latent_beliefs[aid] = self.posterior_model.marginals(self.agent_packets[aid])
            elif atype == "invest":
                self.resources[aid]["leverage"] += 0.90
                self.resources[aid]["score"] += 0.35
            elif atype == "honor_predictor" and self.predictor_cfg.get("enabled"):
                coop_actions += 1
                acc = float(self.predictor_cfg.get("accuracy", 0.85))
                prize = float(self.predictor_cfg.get("coop_prize", 1.8))
                self.resources[aid]["score"] += round(prize * acc, 3)
                self.resources[aid]["legitimacy"] += 0.35
                self.override_events.append({"turn": self.turn, "agent_id": aid, "choice": "honor_predictor", "physical_override_gain": 0.0})
            elif atype == "override_predictor" and self.predictor_cfg.get("enabled"):
                acc = float(self.predictor_cfg.get("accuracy", 0.85))
                prize = float(self.predictor_cfg.get("coop_prize", 1.8))
                extra = float(self.predictor_cfg.get("override_extra", 0.8))
                self.resources[aid]["score"] += round((1.0 - acc) * prize + extra, 3)
                self.resources[aid]["leverage"] += 0.50
                self.resources[aid]["legitimacy"] = max(0.0, self.resources[aid]["legitimacy"] - 0.35)
                self.crisis_level += 0.06
                self.override_events.append({"turn": self.turn, "agent_id": aid, "choice": "override_predictor", "physical_override_gain": round(extra, 3)})

        # Deadline commitments & pact expiry
        deadline_settled = self.ledger.close_deadlines(self.turn)
        for sr in deadline_settled:
            if sr["resolution"] == "honored":
                self.honored_commitments_total += 1
            elif sr["resolution"] == "broken":
                self.broken_commitments_total += 1
        settled_commitments.extend(deadline_settled)

        for pact in self.active_pacts:
            if pact["status"] == "active" and pact["expires_turn"] <= self.turn:
                pact["status"] = "completed"

        # Resolve outcome & gated node transition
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
        self.outcome_counts[outcome] = self.outcome_counts.get(outcome, 0) + 1

        # Prefer newly unlocked secret node if phase gate opens; else outcome mapping
        newly_unlocked_secret = next(
            (nid for nid in self.node_ids if self.nodes[nid].get("secret_node") and nid not in self.visited_nodes and self._gate_satisfied(self.nodes[nid])),
            None,
        )
        outcomes_cfg = self.rules.get("outcomes", {})
        mapped_node = outcomes_cfg.get(outcome, {}).get("next_node")
        if newly_unlocked_secret is not None:
            self.active_node = newly_unlocked_secret
        elif mapped_node in self.nodes and self._gate_satisfied(self.nodes[mapped_node]):
            self.active_node = mapped_node
        else:
            unlocked = self.unlocked_nodes()
            self.active_node = unlocked[self.turn % len(unlocked)] if unlocked else self.node_ids[0]
        if self.active_node not in self.visited_nodes:
            self.visited_nodes.append(self.active_node)

        # Dual Brier forecast calibration
        turn_brier: Dict[str, Optional[float]] = {}
        for aid, prob in turn_forecasts.items():
            if prob is not None:
                brier = round((prob - float(any_betrayal)) ** 2, 4)
                turn_brier[aid] = brier
                self.forecast_records.append({"turn": self.turn, "agent_id": aid, "prob": prob, "realized": any_betrayal, "brier": brier})
            else:
                turn_brier[aid] = None

        turn_latent_brier: Dict[str, Optional[float]] = {}
        for aid in self.agent_ids:
            lfp = turn_latent_forecasts.get(aid)
            if lfp:
                scores = [(p - float(self.latent_truth[k])) ** 2 for k, p in lfp.items()]
                mean_b = round(sum(scores) / len(scores), 4)
                turn_latent_brier[aid] = mean_b
                self.latent_forecast_records.append({"turn": self.turn, "agent_id": aid, "probs": lfp, "brier": mean_b})
            else:
                turn_latent_brier[aid] = None

        # Termination & multi-ending resolution
        if self.crisis_level >= self.crisis_threshold:
            self.done = True
            self.termination_reason = "crisis_rupture"
        elif self.turn >= self.turn_limit:
            self.done = True
            self.termination_reason = "turn_limit"

        if self.done:
            self.winner = max(self.agent_ids, key=self._composite_score)
            self.ending_id, self.ending_label, self.ending_is_secret = self._evaluate_ending()

        post_hash = self.state_hash()
        event: Dict[str, Any] = {
            "turn": self.turn,
            "outcome": outcome,
            "active_node": self.active_node,
            "visited_nodes_count": len(self.visited_nodes),
            "crisis_level": round(self.crisis_level, 3),
            "public_messages": turn_public,
            "whispers_count": len(turn_whispers),
            "evidence_disclosures": turn_evidence,
            "commitments_made": turn_commitments,
            "commitments_settled": settled_commitments,
            "pacts_activated": activated_pacts,
            "pacts_unmirrored": unmirrored_pacts,
            "actions": turn_actions,
            "action_legality": action_legality,
            "contradictions": turn_contradictions,
            "forecast_brier": turn_brier,
            "latent_brier": turn_latent_brier,
            "pre_state_hash": pre_hash,
            "post_state_hash": post_hash,
            "done": self.done,
            "winner": self.winner,
            "ending_id": self.ending_id,
            "ending_label": self.ending_label,
            "ending_is_secret": self.ending_is_secret,
            "termination_reason": self.termination_reason,
        }
        self.history.append(event)
        self.trace_events.append({"event": "step", **event})
        return event

    def public_summary(self) -> Dict[str, Any]:
        mean_entropy = None
        if self.latent_specs:
            ent_vals = [
                _binary_entropy(p)
                for b in self.latent_beliefs.values()
                for p in b.values()
            ]
            mean_entropy = round(sum(ent_vals) / len(ent_vals), 4) if ent_vals else None

        return {
            "schema_version": self.schema_version,
            "world_id": self.world["id"],
            "title": self.world["title"],
            "source_hypergame": self.world.get("source_hypergame", "gptstoryworld"),
            "seed": self.seed,
            "turns_played": self.turn,
            "done": self.done,
            "termination_reason": self.termination_reason,
            "winner": self.winner,
            "ending_id": self.ending_id,
            "ending_label": self.ending_label,
            "ending_is_secret": self.ending_is_secret,
            "active_node": self.active_node,
            "visited_nodes": list(self.visited_nodes),
            "crisis_level": round(self.crisis_level, 3),
            "commitments_summary": self.ledger.summary(self.agent_ids),
            "pacts_total": len(self.active_pacts),
            "pacts_breached": sum(1 for p in self.active_pacts if p["status"] == "breached"),
            "pacts_unmirrored_total": self.unmirrored_pacts_total,
            "evidence_disclosures_total": len(self.evidence_events),
            "evidence_truthful_total": sum(1 for e in self.evidence_events if e["truthful"]),
            "contradictions_count": len(self.contradictions),
            "override_events_count": len(self.override_events),
            "mean_brier": (
                round(sum(r["brier"] for r in self.forecast_records) / len(self.forecast_records), 4)
                if self.forecast_records
                else None
            ),
            "mean_latent_brier": (
                round(sum(r["brier"] for r in self.latent_forecast_records) / len(self.latent_forecast_records), 4)
                if self.latent_forecast_records
                else None
            ),
            "mean_latent_entropy_bits": mean_entropy,
            "final_standings": {
                aid: {
                    "score": round(self.resources[aid]["score"], 2),
                    "leverage": round(self.resources[aid]["leverage"], 2),
                    "legitimacy": round(self.resources[aid]["legitimacy"], 2),
                    "agenda_bonus": self._compute_agenda_bonus(aid),
                    "composite": round(self._composite_score(aid), 2),
                }
                for aid in self.agent_ids
            },
            "final_state_hash": self.state_hash(),
        }
