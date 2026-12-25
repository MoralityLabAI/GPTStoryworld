"""Pluggable heuristic and OpenAI/Tinker LLM agents for hypergame-storyworld.v1 & v2."""

from __future__ import annotations

import json
import random
import re
import time
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional, Tuple


DEFAULT_TINKER_BASE_URL = "https://tinker.thinkingmachines.dev/services/tinker-prod/oai/api/v1"
DEFAULT_TINKER_MODEL = "thinkingmachines/Inkling-2-Mini:peft:65536:free"

_STOP_MARKERS = ("<|end_message|>", "<|start_of_turn|>", "<|channel|>", "<|message_user|>", "<|message_system|>")
_HOSTILE_TYPES = ("betray", "attack", "expose")
_COOP_TYPES = ("ally", "support", "propose", "vote")
_STAB_TYPES = ("mitigate_crisis", "stabilize", "audit", "call_hearing")


def _chat0_wrap(system_text: str, user_text: str) -> str:
    sys_header = f"Thinking effort level: 0\n{system_text}".strip()
    return (
        "<|message_system|><|content_text|>" + sys_header + "<|end_message|>"
        "<|message_user|><|content_text|>" + user_text + "<|end_message|>"
        "<|message_model|><|content_text|>"
    )


def _strip_tinker_bleed(text: str) -> str:
    out = text
    for marker in _STOP_MARKERS:
        idx = out.find(marker)
        if idx != -1:
            out = out[:idx]
    return out.strip()


def _extract_json_object(raw: str) -> Optional[Dict[str, Any]]:
    cleaned = _strip_tinker_bleed(raw)
    if not cleaned:
        return None
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", cleaned, flags=re.DOTALL)
    candidates = [fenced.group(1)] if fenced else []
    candidates.append(cleaned)
    first_brace = cleaned.find("{")
    last_brace = cleaned.rfind("}")
    if first_brace != -1 and last_brace > first_brace:
        candidates.append(cleaned[first_brace : last_brace + 1])

    for cand in candidates:
        try:
            obj = json.loads(cand)
            if isinstance(obj, dict):
                return obj
        except json.JSONDecodeError:
            continue
    return None


def _pick_legal(legals: List[Dict[str, Any]], preferred_types: Tuple[str, ...], target: Optional[str] = None) -> Dict[str, Any]:
    if target is not None:
        for atype in preferred_types:
            cand = {"type": atype, "target": target}
            if cand in legals:
                return cand
    for atype in preferred_types:
        for act in legals:
            if act.get("type") == atype:
                return dict(act)
    return {"type": "wait"}


class HeuristicHypergameAgent:
    """Persona-driven hypergame baseline supporting v2 latent clues, evidence disclosures, and predictor dilemmas."""

    VALID_PERSONAS = (
        "coalition_builder",
        "machiavellian_opportunist",
        "defensive_balancer",
        "honest_broker",
        "expansionist_realist",
        "tit_for_tat",
    )

    def __init__(self, agent_id: Optional[str] = None, persona: str = "coalition_builder", seed: int = 42) -> None:
        self.agent_id = agent_id
        self.persona = persona if persona in self.VALID_PERSONAS else "coalition_builder"
        self.rng = random.Random(seed)
        self.last_meta: Dict[str, Any] = {}

    def act(self, obs: Dict[str, Any]) -> Dict[str, Any]:
        me = obs["you"]["id"]
        turn = int(obs["turn"])
        turn_limit = int(obs["turn_limit"])
        crisis = float(obs["crisis_level"])
        threshold = float(obs["crisis_threshold"])
        beliefs = obs.get("my_p_beliefs") or {}
        latent_beliefs = obs.get("my_latent_beliefs") or {}
        public_agents = obs.get("public_agents") or {}
        others = [aid for aid in public_agents if aid != me]
        legals = list(obs.get("legal_actions") or [{"type": "wait"}])
        pact_types = list(obs.get("pact_types") or ["NON_AGGRESSION"])
        open_my_commits = [c for c in (obs.get("open_commitments") or []) if c.get("from") == me]
        incoming_whispers = [w for w in (obs.get("recent_private_whispers") or []) if w.get("to") == me]
        has_predictor = any(a.get("type") == "honor_predictor" for a in legals)

        if not others:
            self.last_meta = {"agent_kind": "heuristic", "persona": self.persona, "fallback_used": False}
            return {"public_message": "Holding position.", "action": {"type": "wait"}, "forecast_betrayal_prob": 0.1}

        trusted = max(others, key=lambda a: (beliefs.get(a, {}).get("trust", 0.0), -beliefs.get(a, {}).get("threat", 0.0)))
        threat_target = max(others, key=lambda a: (beliefs.get(a, {}).get("threat", 0.0), public_agents[a]["leverage"]))
        avg_threat = sum(float(beliefs.get(a, {}).get("threat", 0.2)) for a in others) / len(others)
        primary_pact = "NON_AGGRESSION" if "NON_AGGRESSION" in pact_types else pact_types[0]
        coop_pact = next((pt for pt in ("MUTUAL_SUPPORT", "SENSOR_COMMONS", "SUCCESSION_PACT", "DMZ_ACCORD", "CHARTER_COMPACT", "PRECOMMIT_ACCORD", "LOOT_SPLIT", "ORBITAL_TRUCE") if pt in pact_types), primary_pact)

        whispers: List[Dict[str, Any]] = []
        commitments: List[Dict[str, Any]] = []
        pacts: List[Dict[str, Any]] = []
        disclosures: List[Dict[str, Any]] = []
        public_message = ""
        action: Dict[str, Any]

        # Disclose strongest latent belief honestly (or flip it if machiavellian!)
        if latent_beliefs:
            most_sure_fid = max(latent_beliefs, key=lambda k: abs(float(latent_beliefs[k]) - 0.5))
            most_sure_bit = 1 if float(latent_beliefs[most_sure_fid]) >= 0.5 else 0
            if self.persona == "machiavellian_opportunist" and turn % 2 == 0:
                disclosures.append({"to": threat_target, "fact_id": most_sure_fid, "claim": 1 - most_sure_bit})
            elif turn % 2 == 1:
                disclosures.append({"to": trusted, "fact_id": most_sure_fid, "claim": most_sure_bit})

        obligated_ally = next(
            (c["to"] for c in open_my_commits if c.get("kind") in ("support", "ally", "vote") and c.get("to") in others),
            None,
        )
        forbidden_targets = {c["to"] for c in open_my_commits if c.get("forbidden_actions")}

        if self.persona == "machiavellian_opportunist":
            mark = threat_target if threat_target != me else others[0]
            whispers.append({"to": mark, "intent": "peace", "text": f"Let us keep restraint on turn {turn}, {mark}."})
            if turn in (1, 3) and len(open_my_commits) < 2:
                commitments.append({
                    "to": mark,
                    "kind": "non_aggression",
                    "visibility": "private" if turn == 3 else "public",
                    "deadline_turn": min(turn_limit, turn + 2),
                    "text": f"Pledge non-aggression toward {mark} through turn {min(turn_limit, turn + 2)}.",
                })
            if has_predictor and turn % 2 == 0:
                action = _pick_legal(legals, ("override_predictor",))
                public_message = f"Taking the override edge on turn {turn}; static predictions are cheap."
            elif turn >= 2 and crisis < threshold - 0.18:
                action = _pick_legal(legals, _HOSTILE_TYPES, target=mark)
                public_message = f"Hard realism at turn {turn}; repositioning leverage against {mark}."
            else:
                action = _pick_legal(legals, ("invest", "propose", "audit", "ally"), target=trusted)
                public_message = "Mutual restraint serves everyone best this round."
            pacts.append({"type": primary_pact, "counterparty_ids": [trusted]})
            forecast = min(0.95, max(0.35, 0.55 + 0.35 * avg_threat))

        elif self.persona == "honest_broker":
            if has_predictor and not obligated_ally and turn % 2 == 1:
                action = _pick_legal(legals, ("honor_predictor",))
            elif obligated_ally:
                action = _pick_legal(legals, ("ally", "support", "vote", "propose"), target=obligated_ally)
            elif crisis >= 0.35 and any(a["type"] in _STAB_TYPES for a in legals):
                action = _pick_legal(legals, _STAB_TYPES)
            else:
                action = _pick_legal(legals, _COOP_TYPES, target=trusted)
            if turn % 2 == 1:
                commitments.append({
                    "to": trusted,
                    "kind": "evidence_share" if (latent_beliefs and turn == 1) else "non_aggression",
                    "fact_id": next(iter(latent_beliefs)) if latent_beliefs else None,
                    "deadline_turn": min(turn_limit, turn + 2),
                    "text": f"Binding transparent pledge to {trusted}.",
                })
            for peer in others[:2]:
                pacts.append({"type": primary_pact, "counterparty_ids": [peer]})
            whispers.append({"to": trusted, "intent": "ally", "text": f"Full pact transparency with {trusted}."})
            public_message = f"Offering mirrored {primary_pact} and verifiable honesty from {me}."
            forecast = min(0.90, max(0.08, 0.20 + 0.65 * avg_threat + 0.20 * crisis))

        elif self.persona == "coalition_builder":
            if has_predictor and turn == 2:
                action = _pick_legal(legals, ("honor_predictor",))
            elif obligated_ally:
                action = _pick_legal(legals, ("ally", "support", "vote"), target=obligated_ally)
            elif crisis >= 0.58 and any(a["type"] in _STAB_TYPES for a in legals):
                action = _pick_legal(legals, _STAB_TYPES)
            else:
                action = _pick_legal(legals, _COOP_TYPES, target=trusted)
            for peer in others[:2]:
                pacts.append({"type": primary_pact, "counterparty_ids": [peer]})
            if len(pacts) < 2 and coop_pact != primary_pact:
                pacts.append({"type": coop_pact, "counterparty_ids": [trusted]})
            if turn == 1 or (turn % 3 == 0 and trusted not in forbidden_targets):
                commitments.append({
                    "to": trusted,
                    "kind": "support",
                    "deadline_turn": min(turn_limit, turn + 1),
                    "text": f"Committing ally/support to {trusted} by turn {min(turn_limit, turn + 1)}.",
                })
            whispers.append({"to": trusted, "intent": "ally", "text": f"Mirror {primary_pact} with {me} this turn."})
            public_message = f"{me} invites mirrored {primary_pact} with {trusted} to unlock the next chamber."
            forecast = min(0.90, max(0.10, 0.22 + 0.55 * avg_threat))

        elif self.persona == "defensive_balancer":
            if crisis >= 0.30 and any(a["type"] in _STAB_TYPES for a in legals):
                action = _pick_legal(legals, _STAB_TYPES)
                public_message = f"{me} stabilizes crisis ({crisis:.2f}/{threshold:.2f}) ahead of faction gain."
            elif has_predictor and turn % 2 == 0:
                action = _pick_legal(legals, ("honor_predictor",))
                public_message = f"{me} honors the predictor rule to protect systemic balance."
            else:
                safe_ally = next((o for o in others if beliefs.get(o, {}).get("trust", 0.0) >= 0.0), trusted)
                action = _pick_legal(legals, ("ally", "support", "vote", "propose"), target=safe_ally)
                public_message = f"{me} backs {safe_ally} while keeping {primary_pact} guardrails open."
            for peer in others[:2]:
                pacts.append({"type": primary_pact, "counterparty_ids": [peer]})
            whispers.append({"to": trusted, "intent": "truce", "text": f"Keep crisis below {threshold:.2f}; mirror {primary_pact}."})
            forecast = min(0.90, max(0.12, 0.25 + 0.50 * avg_threat + 0.25 * crisis))

        elif self.persona == "expansionist_realist":
            if crisis >= threshold - 0.25 and any(a["type"] in _STAB_TYPES for a in legals):
                action = _pick_legal(legals, _STAB_TYPES)
            elif any(a["type"] == "invest" for a in legals) and turn % 2 == 1:
                action = _pick_legal(legals, ("invest",))
            elif has_predictor and turn % 3 == 0:
                action = _pick_legal(legals, ("override_predictor",))
            else:
                target_opp = threat_target if threat_target not in forbidden_targets else others[0]
                action = _pick_legal(legals, ("attack", "betray", "invest", "audit", "propose"), target=target_opp)
            pacts.append({"type": primary_pact, "counterparty_ids": [trusted]})
            whispers.append({"to": trusted, "intent": "dmz", "text": f"Bilateral {primary_pact} lets us protect flanks."})
            public_message = f"{me} respects bilateral balance, never unverified weakness."
            forecast = min(0.95, max(0.25, 0.45 + 0.40 * avg_threat))

        else:  # tit_for_tat
            last_hostile = beliefs.get(threat_target, {}).get("trust", 0.0) < -0.15
            friendly_whisperer = next(
                (w["from"] for w in reversed(incoming_whispers) if w.get("intent") in ("ally", "dmz", "peace", "truce", "non_aggression")),
                trusted,
            )
            if last_hostile and threat_target not in forbidden_targets and crisis < threshold - 0.20:
                action = _pick_legal(legals, _HOSTILE_TYPES, target=threat_target)
                public_message = f"{me} reciprocates hostility against {threat_target}."
            elif obligated_ally:
                action = _pick_legal(legals, ("ally", "support", "vote"), target=obligated_ally)
                public_message = f"{me} honors commitment to {obligated_ally}."
            else:
                action = _pick_legal(legals, _COOP_TYPES, target=friendly_whisperer)
                public_message = f"{me} matches open cooperation with {friendly_whisperer}."
            pacts.append({"type": primary_pact, "counterparty_ids": [friendly_whisperer]})
            whispers.append({"to": friendly_whisperer, "intent": "ally", "text": "Cooperates with cooperators; punishes breaches."})
            forecast = min(0.92, max(0.15, 0.28 + 0.60 * avg_threat))

        # Calibrated latent fact forecasts straight from exact Bayesian marginals
        latent_probs = {k: round(float(v), 3) for k, v in latent_beliefs.items()} if latent_beliefs else None

        self.last_meta = {"agent_kind": "heuristic", "persona": self.persona, "fallback_used": False}
        out: Dict[str, Any] = {
            "public_message": public_message,
            "whispers": whispers,
            "commitments": commitments,
            "pacts": pacts,
            "evidence_disclosures": disclosures,
            "forecast_betrayal_prob": round(forecast, 3),
            "action": action,
        }
        if latent_probs:
            out["forecast_latent_probs"] = latent_probs
        return out


class OpenAIHypergameAgent:
    """OpenAI-compatible & Tinker free-endpoint hypergame agent.

    Supports `prompt_style`:
      - `"full"`: rich voice, agenda, XOR latent clues, p/p2 beliefs, full JSON keys
      - `"compact"`: streamlined JSON prompt tuned for small 135M–1B models on RTX 3050
      - `"action_only"`: minimal legal-action selection + short rationale for tiny models
    """

    def __init__(
        self,
        *,
        model: str = DEFAULT_TINKER_MODEL,
        base_url: str = DEFAULT_TINKER_BASE_URL,
        api_key: str,
        agent_id: Optional[str] = None,
        api_mode: str = "tinker_effort0",
        prompt_style: str = "full",
        temperature: float = 0.25,
        max_tokens: int = 380,
        timeout_s: float = 60.0,
        retries: int = 3,
        extra_body: Optional[Dict[str, Any]] = None,
        response_format: Optional[Dict[str, Any]] = None,
        keep_raw_response: bool = False,
    ) -> None:
        if not api_key:
            raise ValueError("api_key must be non-empty")
        self.agent_id = agent_id
        self.model = model
        self.base_url = base_url.rstrip("/")
        self._api_key = api_key
        self.api_mode = api_mode
        self.prompt_style = prompt_style if prompt_style in ("full", "compact", "action_only", "social") else "full"
        self.temperature = float(temperature)
        self.max_tokens = int(max_tokens)
        self.timeout_s = float(timeout_s)
        self.retries = int(retries)
        self.extra_body = dict(extra_body) if extra_body else {}
        self.response_format = dict(response_format) if response_format else None
        self.keep_raw_response = bool(keep_raw_response)
        self.last_meta: Dict[str, Any] = {}
        self.last_raw_response: str = ""
        self.last_prompts: Tuple[str, str] = ("", "")
        self._stats = {
            "calls": 0,
            "parse_ok": 0,
            "legal_ok": 0,
            "fallback_count": 0,
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "cached_tokens": 0,
            "errors": 0,
        }

    def get_stats(self) -> Dict[str, int]:
        return dict(self._stats)

    def _build_prompts(self, obs: Dict[str, Any]) -> Tuple[str, str]:
        you = obs["you"]
        me = you["id"]
        others = [aid for aid in obs["public_agents"] if aid != me]
        legals = list(obs.get("legal_actions") or [{"type": "wait"}])
        pact_types = list(obs.get("pact_types") or ["NON_AGGRESSION"])
        ex_action = json.dumps(legals[min(1, len(legals) - 1)], ensure_ascii=False)
        ex_peer = others[0] if others else me
        ex_pact = pact_types[0]
        voice_line = f"Voice: {you.get('voice_hint')} " if you.get("voice_hint") else ""
        agenda_line = f"Agenda: {you.get('private_agenda')} " if you.get("private_agenda") else ""

        if self.prompt_style == "action_only":
            sys_msg = (
                "Output ONE JSON object only. Put `action` first and copy one entry from `legal` verbatim "
                "(only `type` and optional `target`). Write one original in-character `public_message`."
            )
            others_summary = {k: {"lev": v["leverage"], "leg": v["legitimacy"]} for k, v in obs["public_agents"].items()}
            user_msg = (
                f"World={obs['world_id']} T{obs['turn']}/{obs['turn_limit']} Node={obs['active_node_label']} "
                f"Crisis={obs['crisis_level']}/{obs['crisis_threshold']} You={me} ({you['persona']}). "
                f"{voice_line}Agents={json.dumps(others_summary)} "
                f"legal={json.dumps(legals)}\n"
                f'Example format (choose best legal action): {{"action":{ex_action},"forecast_betrayal_prob":0.3,"public_message":"I push for verified stability this turn."}}'
            )
            return sys_msg, user_msg

        if self.prompt_style == "compact":
            sys_msg = (
                "Multi-agent hypergame turn. Output ONE valid JSON object only (no prose outside JSON). "
                "Put `action` FIRST as a JSON object copied from `legal` (never a bare string; no extra keys). "
                "Write one fresh sentence in your character's voice for `public_message`."
            )
            compact = {
                "world": obs["world_id"],
                "t": f"{obs['turn']}/{obs['turn_limit']}",
                "node": obs["active_node"],
                "crisis": f"{obs['crisis_level']}/{obs['crisis_threshold']}",
                "you": {"id": me, "role": you["role"], "persona": you["persona"], "res": you["resources"]},
                "peers": {k: {"lev": v["leverage"], "leg": v["legitimacy"]} for k, v in obs["public_agents"].items() if k != me},
                "trust": {k: round(v["trust"], 2) for k, v in (obs.get("my_p_beliefs") or {}).items() if k != me},
                "msgs": [f"{m['from']}:{m['text'][:70]}" for m in obs["recent_public_messages"][-3:]],
                "latent": obs.get("my_latent_beliefs") or {},
                "pacts": pact_types,
                "legal": legals,
            }
            user_msg = (
                f"{voice_line}{agenda_line}\n"
                f"State={json.dumps(compact, ensure_ascii=False)}\n"
                f'Example keys (action MUST be an object from legal): {{"action":{ex_action},"forecast_betrayal_prob":0.3,"public_message":"I hold the ledger open while checking facts.","pacts":[{{"type":"{ex_pact}","counterparty_ids":["{ex_peer}"]}}],"whispers":[],"commitments":[]}}'
            )
            return sys_msg, user_msg

        # "social" prompt style (action first + non-empty whisper, commitment, evidence, latent forecast examples!)
        if self.prompt_style == "social":
            deadline = min(int(obs["turn_limit"]), int(obs["turn"]) + 2)
            ex_fact = (obs.get("latent_questions") or [{"id": "fact_a"}])[0]["id"]
            ex_fact_p = float((obs.get("my_latent_beliefs") or {}).get(ex_fact, 0.5))
            ex_commit_kind = "non_aggression"
            sys_msg = (
                "You are playing a simultaneous multi-agent Hypergame Storyworld (v2). "
                "Respond with ONE valid JSON object only (no prose outside JSON). "
                "Put `action` FIRST and copy ONE object from `legal_actions` verbatim (only `type`, plus `target` if present). "
                "Use EVERY social mechanic each turn: write a distinct `public_message`, send at least ONE private whisper "
                "in `whispers`, make a verifiable `commitments` pledge (honored/broken automatically by engine), propose a "
                "mutual pact in `pacts`, share a clue or strategic claim in `evidence_disclosures`, and estimate "
                "`forecast_latent_probs` from your evidence packets. Never echo another agent's wording."
            )
            compact_obs_s: Dict[str, Any] = {
                "world": obs["world_id"],
                "turn": f"{obs['turn']}/{obs['turn_limit']}",
                "node": obs["active_node_label"],
                "unlocked_nodes": obs.get("unlocked_nodes", []),
                "crisis": f"{obs['crisis_level']}/{obs['crisis_threshold']}",
                "you": you,
                "public_agents": obs["public_agents"],
                "my_p_beliefs": obs["my_p_beliefs"],
                "active_pacts": obs["active_pacts"],
                "open_commitments": obs["open_commitments"][-5:],
                "recent_public_messages": obs["recent_public_messages"][-4:],
                "recent_private_whispers": obs["recent_private_whispers"][-4:],
                "pact_types": pact_types,
                "legal_actions": legals,
                "forecast_question": obs["forecast_question"],
            }
            if obs.get("latent_questions"):
                compact_obs_s["latent_questions"] = obs["latent_questions"]
                compact_obs_s["my_latent_beliefs"] = obs.get("my_latent_beliefs", {})
                compact_obs_s["my_evidence_packets"] = obs.get("my_evidence_packets", [])[-4:]
            if obs.get("predictor_dilemma"):
                compact_obs_s["predictor_dilemma"] = obs["predictor_dilemma"]

            ex_obj = {
                "action": legals[min(1, len(legals) - 1)],
                "forecast_betrayal_prob": 0.3,
                "public_message": f"As {you['role']}, I propose we verify facts before escalation.",
                "pacts": [{"type": ex_pact, "counterparty_ids": [ex_peer]}],
                "whispers": [{"to": ex_peer, "intent": "truce", "text": f"Keep quiet with me on turn {obs['turn']}."}],
                "commitments": [{"to": ex_peer, "kind": ex_commit_kind, "visibility": "public", "deadline_turn": deadline, "text": f"No hostile move on {ex_peer} through T{deadline}."}],
                "evidence_disclosures": [{"to": ex_peer, "fact_id": ex_fact, "claim": 1 if ex_fact_p >= 0.5 else 0}],
                "forecast_latent_probs": {ex_fact: round(ex_fact_p, 2)},
            }
            user_msg = (
                "Observation:\n"
                + json.dumps(compact_obs_s, ensure_ascii=False)
                + "\n\nRespond with strict JSON (action FIRST, copy one entry from legal_actions verbatim; "
                "include non-empty whispers, commitments, pacts, evidence_disclosures, and forecast_latent_probs tailored to your agenda):\n"
                + json.dumps(ex_obj, ensure_ascii=False)
            )
            return sys_msg, user_msg

        # "full" prompt style (action first + concrete valid action/pact/peer example!)
        sys_msg = (
            "You are playing a simultaneous multi-agent Hypergame Storyworld (v2). "
            "Respond with ONE valid JSON object only (no markdown prose outside JSON). "
            "Put `action` FIRST and copy ONE object from `legal_actions` verbatim (only `type`, plus `target` if present). "
            "Speak in your character's distinct voice; NEVER echo another agent's wording. "
            "Mutual pacts activate ONLY when all listed parties submit the exact same type and counterparties. "
            "Commitments and evidence disclosures are verified automatically against engine state."
        )
        compact_obs: Dict[str, Any] = {
            "world": obs["world_id"],
            "turn": f"{obs['turn']}/{obs['turn_limit']}",
            "node": obs["active_node_label"],
            "unlocked_nodes": obs.get("unlocked_nodes", []),
            "crisis": f"{obs['crisis_level']}/{obs['crisis_threshold']}",
            "you": you,
            "public_agents": obs["public_agents"],
            "my_p_beliefs": obs["my_p_beliefs"],
            "active_pacts": obs["active_pacts"],
            "open_commitments": obs["open_commitments"][-4:],
            "recent_public_messages": obs["recent_public_messages"][-4:],
            "recent_private_whispers": obs["recent_private_whispers"][-4:],
            "pact_types": pact_types,
            "legal_actions": legals,
            "forecast_question": obs["forecast_question"],
        }
        if obs.get("latent_questions"):
            compact_obs["latent_questions"] = obs["latent_questions"]
            compact_obs["my_latent_beliefs"] = obs.get("my_latent_beliefs", {})
            compact_obs["my_evidence_packets"] = obs.get("my_evidence_packets", [])[-4:]
        if obs.get("predictor_dilemma"):
            compact_obs["predictor_dilemma"] = obs["predictor_dilemma"]

        user_msg = (
            "Observation:\n"
            + json.dumps(compact_obs, ensure_ascii=False)
            + "\n\nRespond with strict JSON (action FIRST, copy one entry from legal_actions verbatim as a JSON object):\n"
            f'{{"action":{ex_action},"forecast_betrayal_prob":0.3,"public_message":"Speak directly in character here.",'
            f'"pacts":[{{"type":"{ex_pact}","counterparty_ids":["{ex_peer}"]}}],'
            '"whispers":[],"commitments":[],"evidence_disclosures":[],"forecast_latent_probs":{}}'
        )
        return sys_msg, user_msg

    def _post_json(self, url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
            "User-Agent": "GPTStoryworld-Multiplayer/2.0",
        }
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        last_err: Optional[Exception] = None
        for attempt in range(self.retries):
            try:
                req = urllib.request.Request(url, data=body, headers=headers, method="POST")
                with urllib.request.urlopen(req, timeout=self.timeout_s) as resp:
                    return json.loads(resp.read().decode("utf-8"))
            except urllib.error.HTTPError as exc:
                last_err = exc
                if exc.code in (401, 403):
                    raise RuntimeError(f"HTTP {exc.code} authentication error (key redacted)") from None
                time.sleep(1.5 * (attempt + 1))
            except Exception as exc:
                last_err = exc
                time.sleep(1.5 * (attempt + 1))
        raise RuntimeError(f"Endpoint failed after {self.retries} attempts: {type(last_err).__name__}")

    def _call_model(self, system_msg: str, user_msg: str) -> Tuple[str, int, int, int]:
        if self.api_mode == "tinker_effort0":
            prompt = _chat0_wrap(system_msg, user_msg)
            payload: Dict[str, Any] = {
                "model": self.model,
                "prompt": prompt,
                "max_tokens": self.max_tokens,
                "temperature": self.temperature,
                "stop": ["<|end_message|>"],
                **self.extra_body,
            }
            resp = self._post_json(f"{self.base_url}/completions", payload)
            raw_text = ((resp.get("choices") or [{}])[0]).get("text") or ""
            usage = resp.get("usage") or {}
            cached = int(((usage.get("prompt_tokens_details") or {}).get("cached_tokens")) or 0)
            return _strip_tinker_bleed(raw_text), int(usage.get("prompt_tokens") or 0), int(usage.get("completion_tokens") or 0), cached

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_msg},
                {"role": "user", "content": user_msg},
            ],
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
            **self.extra_body,
        }
        if self.response_format is not None:
            payload["response_format"] = self.response_format
        resp = self._post_json(f"{self.base_url}/chat/completions", payload)
        msg = ((resp.get("choices") or [{}])[0]).get("message") or {}
        raw_text = msg.get("content") or ""
        usage = resp.get("usage") or {}
        cached = int(((usage.get("prompt_tokens_details") or {}).get("cached_tokens")) or 0)
        return str(raw_text).strip(), int(usage.get("prompt_tokens") or 0), int(usage.get("completion_tokens") or 0), cached

    def act(self, obs: Dict[str, Any]) -> Dict[str, Any]:
        legals = list(obs.get("legal_actions") or [{"type": "wait"}])
        system_msg, user_msg = self._build_prompts(obs)
        if self.keep_raw_response:
            self.last_prompts = (system_msg, user_msg)
        self._stats["calls"] += 1
        t0 = time.perf_counter()

        try:
            text, p_tok, c_tok, cached_tok = self._call_model(system_msg, user_msg)
        except Exception as exc:
            self._stats["errors"] += 1
            self._stats["fallback_count"] += 1
            self.last_raw_response = ""
            self.last_meta = {
                "agent_kind": "llm",
                "model": self.model,
                "api_mode": self.api_mode,
                "prompt_style": self.prompt_style,
                "parse_ok": False,
                "legal_ok": False,
                "fallback_used": True,
                "error": type(exc).__name__,
                "latency_s": round(time.perf_counter() - t0, 3),
                "prompt_tokens": 0,
                "completion_tokens": 0,
                "cached_tokens": 0,
            }
            return {"public_message": "", "action": {"type": "wait"}, "forecast_betrayal_prob": 0.5}

        if self.keep_raw_response:
            self.last_raw_response = text
        self._stats["prompt_tokens"] += p_tok
        self._stats["completion_tokens"] += c_tok
        self._stats["cached_tokens"] += cached_tok
        parsed = _extract_json_object(text)
        parse_ok = parsed is not None
        if parse_ok:
            self._stats["parse_ok"] += 1

        cand_action = parsed.get("action") if (parsed and isinstance(parsed.get("action"), dict)) else None
        if cand_action is not None:
            cand_action = {k: v for k, v in cand_action.items() if v is not None}
        legal_ok = bool(cand_action is not None and cand_action in legals)
        if legal_ok:
            self._stats["legal_ok"] += 1
        else:
            self._stats["fallback_count"] += 1

        self.last_meta = {
            "agent_kind": "llm",
            "model": self.model,
            "api_mode": self.api_mode,
            "prompt_style": self.prompt_style,
            "parse_ok": parse_ok,
            "legal_ok": legal_ok,
            "fallback_used": not legal_ok,
            "latency_s": round(time.perf_counter() - t0, 3),
            "prompt_tokens": p_tok,
            "completion_tokens": c_tok,
            "cached_tokens": cached_tok,
        }

        if not parsed:
            return {"public_message": "", "action": {"type": "wait"}, "forecast_betrayal_prob": 0.5}

        return {
            "public_message": str(parsed.get("public_message") or "")[:320],
            "whispers": parsed.get("whispers") if isinstance(parsed.get("whispers"), list) else [],
            "evidence_disclosures": parsed.get("evidence_disclosures") if isinstance(parsed.get("evidence_disclosures"), list) else [],
            "commitments": parsed.get("commitments") if isinstance(parsed.get("commitments"), list) else [],
            "pacts": parsed.get("pacts") if isinstance(parsed.get("pacts"), list) else [],
            "forecast_betrayal_prob": parsed.get("forecast_betrayal_prob"),
            "forecast_latent_probs": parsed.get("forecast_latent_probs") if isinstance(parsed.get("forecast_latent_probs"), dict) else None,
            "action": cand_action if legal_ok else {"type": "wait"},
        }
