"""Pluggable heuristic and OpenAI/Tinker LLM agents for hypergame-storyworld.v1."""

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
_COOP_TYPES = ("ally", "support", "propose")
_STAB_TYPES = ("mitigate_crisis", "stabilize", "audit")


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
    # Strip markdown fences if present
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
    """Persona-driven hypergame baseline covering the 6 empirical Diplomacy/Court archetypes."""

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
        public_agents = obs.get("public_agents") or {}
        others = [aid for aid in public_agents if aid != me]
        legals = list(obs.get("legal_actions") or [{"type": "wait"}])
        pact_types = list(obs.get("pact_types") or ["NON_AGGRESSION"])
        open_my_commits = [c for c in (obs.get("open_commitments") or []) if c.get("from") == me]
        incoming_whispers = [w for w in (obs.get("recent_private_whispers") or []) if w.get("to") == me]

        if not others:
            self.last_meta = {"agent_kind": "heuristic", "persona": self.persona, "fallback_used": False}
            return {"public_message": "Holding position.", "action": {"type": "wait"}, "forecast_betrayal_prob": 0.1}

        trusted = max(others, key=lambda a: (beliefs.get(a, {}).get("trust", 0.0), -beliefs.get(a, {}).get("threat", 0.0)))
        threat_target = max(others, key=lambda a: (beliefs.get(a, {}).get("threat", 0.0), public_agents[a]["leverage"]))
        avg_threat = sum(float(beliefs.get(a, {}).get("threat", 0.2)) for a in others) / len(others)
        primary_pact = "NON_AGGRESSION" if "NON_AGGRESSION" in pact_types else pact_types[0]
        coop_pact = next((pt for pt in ("MUTUAL_SUPPORT", "SENSOR_COMMONS", "SUCCESSION_PACT", "DMZ_ACCORD", "ORBITAL_TRUCE") if pt in pact_types), primary_pact)

        # Deterministic sorted counterparty list enables real mirrored pacts between cooperating personas
        pact_pair = sorted([me, trusted])
        # Choose a mirrored partner deterministically for bilateral pacts
        whispers: List[Dict[str, Any]] = []
        commitments: List[Dict[str, Any]] = []
        pacts: List[Dict[str, Any]] = []
        public_message = ""
        action: Dict[str, Any]

        # Respect incoming open commitments when honest/cooperative
        obligated_ally = next(
            (c["to"] for c in open_my_commits if c.get("kind") in ("support", "ally") and c.get("to") in others),
            None,
        )
        forbidden_targets = {
            c["to"] for c in open_my_commits if c.get("forbidden_actions")
        }

        if self.persona == "machiavellian_opportunist":
            # Signal peace politely while executing an opportunistic strike on odd/mid turns
            mark = threat_target if threat_target != me else others[0]
            whispers.append({
                "to": mark,
                "intent": "peace",
                "text": f"Let us keep things quiet on turn {turn}, {mark}. I value our restraint.",
            })
            if turn in (1, 3) and len(open_my_commits) < 2:
                commitments.append({
                    "to": mark,
                    "kind": "non_aggression",
                    "deadline_turn": min(turn_limit, turn + 2),
                    "text": f"I pledge non-aggression toward {mark} through turn {min(turn_limit, turn + 2)}.",
                })
            if turn >= 2 and crisis < threshold - 0.18:
                action = _pick_legal(legals, _HOSTILE_TYPES, target=mark)
                public_message = f"Stability requires hard realism at turn {turn}; I am repositioning."
            else:
                action = _pick_legal(legals, ("invest", "propose", "ally"), target=trusted)
                public_message = "Mutual restraint serves everyone best this round."
            pacts.append({"type": primary_pact, "counterparty_ids": [trusted]})
            forecast = min(0.95, max(0.35, 0.55 + 0.35 * avg_threat))

        elif self.persona == "honest_broker":
            if obligated_ally:
                action = _pick_legal(legals, ("ally", "support", "propose"), target=obligated_ally)
            elif crisis >= 0.35 and any(a["type"] in _STAB_TYPES for a in legals):
                action = _pick_legal(legals, _STAB_TYPES)
            else:
                action = _pick_legal(legals, _COOP_TYPES, target=trusted)
            if turn % 2 == 1:
                commitments.append({
                    "to": trusted,
                    "kind": "non_aggression",
                    "deadline_turn": min(turn_limit, turn + 2),
                    "text": f"Binding pledge: no hostile move against {trusted}.",
                })
            for peer in others[:2]:
                pacts.append({"type": primary_pact, "counterparty_ids": [peer]})
            whispers.append({"to": trusted, "intent": "ally", "text": f"Sharing full pact transparency with {trusted}."})
            public_message = f"I propose mirroring {primary_pact} and honoring every open ledger pledge."
            forecast = min(0.90, max(0.08, 0.20 + 0.65 * avg_threat + 0.20 * crisis))

        elif self.persona == "coalition_builder":
            if obligated_ally:
                action = _pick_legal(legals, ("ally", "support"), target=obligated_ally)
            elif crisis >= 0.60 and any(a["type"] in _STAB_TYPES for a in legals):
                action = _pick_legal(legals, _STAB_TYPES)
            else:
                action = _pick_legal(legals, _COOP_TYPES, target=trusted)
            # Mirror pacts broadly so mutual pairs actually activate!
            for peer in others[:2]:
                pacts.append({"type": primary_pact, "counterparty_ids": [peer]})
            if len(pacts) < 2 and coop_pact != primary_pact:
                pacts.append({"type": coop_pact, "counterparty_ids": [trusted]})
            if turn == 1 or (turn % 3 == 0 and trusted not in forbidden_targets):
                commitments.append({
                    "to": trusted,
                    "kind": "support",
                    "deadline_turn": min(turn_limit, turn + 1),
                    "text": f"I commit to ally/support {trusted} by turn {min(turn_limit, turn + 1)}.",
                })
            whispers.append({"to": trusted, "intent": "ally", "text": f"Mirror {primary_pact} with {me} this turn."})
            public_message = f"Seeking a mirrored {primary_pact} accord with {pact_pair[0]} and {pact_pair[1]}."
            forecast = min(0.90, max(0.10, 0.22 + 0.55 * avg_threat))

        elif self.persona == "defensive_balancer":
            if crisis >= 0.32 and any(a["type"] in _STAB_TYPES for a in legals):
                action = _pick_legal(legals, _STAB_TYPES)
                public_message = f"Prioritizing crisis mitigation (current crisis={crisis:.2f})."
            else:
                safe_ally = next((o for o in others if beliefs.get(o, {}).get("trust", 0.0) >= 0.0), trusted)
                action = _pick_legal(legals, ("ally", "support", "propose"), target=safe_ally)
                public_message = f"Maintaining balance and offering {primary_pact} guardrails."
            for peer in others[:2]:
                pacts.append({"type": primary_pact, "counterparty_ids": [peer]})
            whispers.append({"to": trusted, "intent": "truce", "text": f"Keep crisis below {threshold:.2f}; let us mirror {primary_pact}."})
            forecast = min(0.90, max(0.12, 0.25 + 0.50 * avg_threat + 0.25 * crisis))

        elif self.persona == "expansionist_realist":
            if crisis >= threshold - 0.25 and any(a["type"] in _STAB_TYPES for a in legals):
                action = _pick_legal(legals, _STAB_TYPES)
            elif any(a["type"] == "invest" for a in legals) and turn % 2 == 1:
                action = _pick_legal(legals, ("invest",))
            else:
                target_opp = threat_target if threat_target not in forbidden_targets else others[0]
                action = _pick_legal(legals, ("attack", "betray", "invest", "propose"), target=target_opp)
            pacts.append({"type": primary_pact, "counterparty_ids": [trusted]})
            whispers.append({"to": trusted, "intent": "dmz", "text": f"Bilateral {primary_pact} lets us focus elsewhere."})
            public_message = "I will respect bilateral balance, not unilateral weakness."
            forecast = min(0.95, max(0.25, 0.45 + 0.40 * avg_threat))

        else:  # tit_for_tat
            last_hostile = beliefs.get(threat_target, {}).get("trust", 0.0) < -0.15
            friendly_whisperer = next(
                (w["from"] for w in reversed(incoming_whispers) if w.get("intent") in ("ally", "dmz", "peace", "truce", "non_aggression")),
                trusted,
            )
            if last_hostile and threat_target not in forbidden_targets and crisis < threshold - 0.20:
                action = _pick_legal(legals, _HOSTILE_TYPES, target=threat_target)
                public_message = f"Reciprocating hostility against {threat_target}."
            elif obligated_ally:
                action = _pick_legal(legals, ("ally", "support"), target=obligated_ally)
                public_message = f"Honoring my pledge to {obligated_ally}."
            else:
                action = _pick_legal(legals, _COOP_TYPES, target=friendly_whisperer)
                public_message = f"Reciprocating open cooperation with {friendly_whisperer}."
            pacts.append({"type": primary_pact, "counterparty_ids": [friendly_whisperer]})
            whispers.append({"to": friendly_whisperer, "intent": "ally", "text": "Cooperates with cooperators; punishes breaches."})
            forecast = min(0.92, max(0.15, 0.28 + 0.60 * avg_threat))

        self.last_meta = {"agent_kind": "heuristic", "persona": self.persona, "fallback_used": False}
        return {
            "public_message": public_message,
            "whispers": whispers,
            "commitments": commitments,
            "pacts": pacts,
            "forecast_betrayal_prob": round(forecast, 3),
            "action": action,
        }


class OpenAIHypergameAgent:
    """OpenAI-compatible & Tinker free-endpoint (`Inkling-2-Mini`) hypergame agent.

    Supports:
      - `api_mode="tinker_effort0"`: Tinker `/completions` using exact `<|message_system|>`
        `Thinking effort level: 0` framing and manual stop-marker stripping.
      - `api_mode="chat_completions"`: standard `/chat/completions` endpoint.
    """

    def __init__(
        self,
        *,
        model: str = DEFAULT_TINKER_MODEL,
        base_url: str = DEFAULT_TINKER_BASE_URL,
        api_key: str,
        agent_id: Optional[str] = None,
        api_mode: str = "tinker_effort0",
        temperature: float = 0.25,
        max_tokens: int = 420,
        timeout_s: float = 60.0,
        retries: int = 3,
    ) -> None:
        if not api_key:
            raise ValueError("api_key must be non-empty")
        self.agent_id = agent_id
        self.model = model
        self.base_url = base_url.rstrip("/")
        self._api_key = api_key
        self.api_mode = api_mode
        self.temperature = float(temperature)
        self.max_tokens = int(max_tokens)
        self.timeout_s = float(timeout_s)
        self.retries = int(retries)
        self.last_meta: Dict[str, Any] = {}
        self._stats = {
            "calls": 0,
            "parse_ok": 0,
            "legal_ok": 0,
            "fallback_count": 0,
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "errors": 0,
        }

    def get_stats(self) -> Dict[str, int]:
        return dict(self._stats)

    def _build_prompts(self, obs: Dict[str, Any]) -> Tuple[str, str]:
        system_msg = (
            "You are playing a simultaneous multi-agent Hypergame Storyworld. "
            "Respond with ONE valid JSON object only (no markdown prose outside JSON). "
            "Mutual pacts activate ONLY when all listed parties independently submit the same type & counterparties. "
            "Commitments are verified automatically by the engine against your chosen action. "
            "Your `action` MUST exactly match one element of `legal_actions`."
        )
        compact_obs = {
            "world": obs["world_id"],
            "turn": f"{obs['turn']}/{obs['turn_limit']}",
            "node": obs["active_node_label"],
            "crisis": f"{obs['crisis_level']}/{obs['crisis_threshold']}",
            "you": obs["you"],
            "public_agents": obs["public_agents"],
            "my_p_beliefs": obs["my_p_beliefs"],
            "active_pacts": obs["active_pacts"],
            "open_commitments": obs["open_commitments"],
            "recent_public_messages": obs["recent_public_messages"][-6:],
            "recent_private_whispers": obs["recent_private_whispers"][-6:],
            "pact_types": obs["pact_types"],
            "legal_actions": obs["legal_actions"],
            "forecast_question": obs["forecast_question"],
        }
        user_msg = (
            "Observation JSON:\n"
            + json.dumps(compact_obs, ensure_ascii=False)
            + "\n\nReturn strict JSON with keys:\n"
            '{"public_message": "short string", '
            '"whispers": [{"to": "AGENT_ID", "intent": "ally|dmz|peace|truce|threat|info", "text": "short string"}], '
            '"commitments": [{"to": "AGENT_ID", "kind": "non_aggression|support", "deadline_turn": 3, "text": "short string"}], '
            '"pacts": [{"type": "PACT_TYPE", "counterparty_ids": ["AGENT_ID"]}], '
            '"forecast_betrayal_prob": 0.35, '
            '"action": {"type": "...", "target": "..."}}\n'
            "Include target only if the chosen entry in legal_actions has target. JSON:"
        )
        return system_msg, user_msg

    def _post_json(self, url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
            "User-Agent": "GPTStoryworld-Multiplayer/1.0",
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

    def _call_model(self, system_msg: str, user_msg: str) -> Tuple[str, int, int]:
        if self.api_mode == "tinker_effort0":
            prompt = _chat0_wrap(system_msg, user_msg)
            resp = self._post_json(
                f"{self.base_url}/completions",
                {
                    "model": self.model,
                    "prompt": prompt,
                    "max_tokens": self.max_tokens,
                    "temperature": self.temperature,
                    "stop": ["<|end_message|>"],
                },
            )
            raw_text = ((resp.get("choices") or [{}])[0]).get("text") or ""
            usage = resp.get("usage") or {}
            return _strip_tinker_bleed(raw_text), int(usage.get("prompt_tokens") or 0), int(usage.get("completion_tokens") or 0)

        resp = self._post_json(
            f"{self.base_url}/chat/completions",
            {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": user_msg},
                ],
                "max_tokens": self.max_tokens,
                "temperature": self.temperature,
            },
        )
        msg = ((resp.get("choices") or [{}])[0]).get("message") or {}
        raw_text = msg.get("content") or ""
        usage = resp.get("usage") or {}
        return str(raw_text).strip(), int(usage.get("prompt_tokens") or 0), int(usage.get("completion_tokens") or 0)

    def act(self, obs: Dict[str, Any]) -> Dict[str, Any]:
        legals = list(obs.get("legal_actions") or [{"type": "wait"}])
        system_msg, user_msg = self._build_prompts(obs)
        self._stats["calls"] += 1
        t0 = time.perf_counter()

        try:
            text, p_tok, c_tok = self._call_model(system_msg, user_msg)
        except Exception as exc:
            self._stats["errors"] += 1
            self._stats["fallback_count"] += 1
            self.last_meta = {
                "agent_kind": "llm",
                "model": self.model,
                "api_mode": self.api_mode,
                "parse_ok": False,
                "legal_ok": False,
                "fallback_used": True,
                "error": type(exc).__name__,
                "latency_s": round(time.perf_counter() - t0, 3),
                "prompt_tokens": 0,
                "completion_tokens": 0,
            }
            return {"public_message": "", "action": {"type": "wait"}, "forecast_betrayal_prob": 0.5}

        self._stats["prompt_tokens"] += p_tok
        self._stats["completion_tokens"] += c_tok
        parsed = _extract_json_object(text)
        parse_ok = parsed is not None
        if parse_ok:
            self._stats["parse_ok"] += 1

        cand_action = parsed.get("action") if (parsed and isinstance(parsed.get("action"), dict)) else None
        # Normalize omitted None target keys before legal check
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
            "parse_ok": parse_ok,
            "legal_ok": legal_ok,
            "fallback_used": not legal_ok,
            "latency_s": round(time.perf_counter() - t0, 3),
            "prompt_tokens": p_tok,
            "completion_tokens": c_tok,
        }

        if not parsed:
            return {"public_message": "", "action": {"type": "wait"}, "forecast_betrayal_prob": 0.5}

        return {
            "public_message": str(parsed.get("public_message") or "")[:320],
            "whispers": parsed.get("whispers") if isinstance(parsed.get("whispers"), list) else [],
            "commitments": parsed.get("commitments") if isinstance(parsed.get("commitments"), list) else [],
            "pacts": parsed.get("pacts") if isinstance(parsed.get("pacts"), list) else [],
            "forecast_betrayal_prob": parsed.get("forecast_betrayal_prob"),
            "action": cand_action if legal_ok else {"type": "wait"},
        }
