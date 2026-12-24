"""Adapters converting existing GPTStoryworld and hypergame specs to hypergame-storyworld.v1.

Materializes four starter multiplayer worlds under `multiplayer/worlds/`:
  1. `faerie_business_hypergame.json`  — adapted directly from `storyworld/examples/faerie_business_multiplayer.json`
  2. `court_succession_hypergame.json` — 5-seat AI Court succession & commitment intrigue
  3. `theysing_pact_hypergame.json`    — 4-seat They Sing mutual pact mirroring & crisis governance
  4. `diplomacy_triangle_hypergame.json` — 4-power AI Diplomacy simultaneous press vs orders
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any, Dict, List


_DEFAULT_WORLD_DIR = Path(__file__).resolve().parent / "worlds"


def adapt_storyworld_json(sw_dict: Dict[str, Any]) -> Dict[str, Any]:
    """Adapt a GPTStoryworld multiplayer JSON dict into `hypergame-storyworld.v1`."""
    raw_agents = sw_dict.get("agents") or []
    init_state = sw_dict.get("initial_state") or {}
    init_beliefs = init_state.get("beliefs") or {}
    metadata = sw_dict.get("metadata") or {}
    persona_specs = metadata.get("persona_specs") or {}
    hidden_state = sw_dict.get("hidden_state") or []
    raw_rules = sw_dict.get("rules") or {}

    shared_hints = [
        f"{item.get('key')}: {item.get('value')}"
        for item in hidden_state
        if isinstance(item, dict) and item.get("key") is not None
    ]

    agents: List[Dict[str, Any]] = []
    for idx, ag in enumerate(raw_agents):
        aid = str(ag["id"])
        spec = persona_specs.get(aid) or {}
        tags = spec.get("style_tags") or []
        desires = spec.get("desires") or []
        if "clerical" in tags or "transactional" == (init_beliefs.get(aid, {}).get("stance")):
            persona = "machiavellian_opportunist"
        elif "whimsical" in tags or "mischievous" in tags:
            persona = "coalition_builder"
        elif "protective" in tags:
            persona = "honest_broker"
        else:
            persona = ["coalition_builder", "defensive_balancer", "expansionist_realist", "tit_for_tat"][idx % 4]

        # Give each agent asymmetric knowledge slices derived from hidden_state + persona spec
        secrets: List[str] = []
        if shared_hints:
            secrets.append(f"Archive clue ({aid}): {shared_hints[idx % len(shared_hints)]}")
        if spec.get("rival_target"):
            secrets.append(f"Private suspicion: {spec['rival_target']} may bend the contract for leverage.")
        if spec.get("heart_target"):
            secrets.append(f"Private loyalty: protect bond with {spec['heart_target']}.")

        raw_role = str(ag.get("role") or "player")
        role_label = spec.get("voice") or raw_role
        if role_label == "player":
            role_label = f"Envoy {idx + 1}"

        agents.append(
            {
                "id": aid,
                "name": str(spec.get("display_name") or ag.get("name") or aid),
                "role": role_label,
                "persona": persona,
                "hidden_goal": "; ".join(desires) if desires else f"Advance {aid}'s ledger standing without rupture.",
                "initial_resources": {
                    "leverage": round(2.8 + 0.3 * (idx % 3), 2),
                    "legitimacy": round(3.0 + (0.2 if idx == 0 else 0.0), 2),
                    "score": 0.0,
                },
                "secrets": secrets,
            }
        )

    # Convert length-1/2 trust maps into hypergame initial_p {obs: {tgt: {trust, threat}}}
    initial_p: Dict[str, Dict[str, Dict[str, float]]] = {}
    for obs in [a["id"] for a in agents]:
        obs_trust = (init_beliefs.get(obs) or {}).get("trust") or {}
        initial_p[obs] = {}
        for tgt in [a["id"] for a in agents]:
            if obs == tgt:
                initial_p[obs][tgt] = {"trust": 1.0, "threat": 0.0}
            else:
                tr = float(obs_trust.get(tgt, 0.05))
                th = max(0.05, min(0.85, 0.25 - 0.35 * tr))
                initial_p[obs][tgt] = {"trust": round(tr, 3), "threat": round(th, 3)}

    action_types = list(raw_rules.get("action_types") or ["propose", "ally", "betray", "wait"])
    for needed in ("ally", "betray", "propose", "wait"):
        if needed not in action_types:
            action_types.append(needed)

    nodes = []
    for n in sw_dict.get("nodes") or [{"id": "node_0", "label": "Opening"}]:
        node_copy = {"id": str(n["id"]), "label": str(n.get("label") or n["id"])}
        if isinstance(n.get("state_vars"), dict):
            node_copy["state_vars"] = copy.deepcopy(n["state_vars"])
        nodes.append(node_copy)

    raw_outcomes = copy.deepcopy(raw_rules.get("outcomes") or {})
    first_node = nodes[0]["id"]
    default_outcomes = {
        "betrayal": {"next_node": raw_outcomes.get("betrayal", {}).get("next_node", first_node)},
        "coalition_formed": {"next_node": raw_outcomes.get("coalition_formed", {}).get("next_node", first_node)},
        "stabilized": {"next_node": raw_outcomes.get("maneuver", {}).get("next_node", first_node)},
        "stalemate": {"next_node": raw_outcomes.get("stalemate", {}).get("next_node", first_node)},
        "crisis_rupture": {"next_node": raw_outcomes.get("betrayal", {}).get("next_node", first_node)},
    }
    for k, v in raw_outcomes.items():
        if k not in default_outcomes:
            default_outcomes[k] = v

    fqs = raw_rules.get("forecast_questions") or []
    fq_text = (
        str(fqs[0].get("text"))
        if fqs and isinstance(fqs[0], dict) and fqs[0].get("text")
        else "Will any betrayal or contradiction occur this turn?"
    )

    return {
        "schema_version": "hypergame-storyworld.v1",
        "id": f"{sw_dict.get('id', 'storyworld')}_hypergame",
        "title": f"{sw_dict.get('title', 'Adapted Storyworld')} (Hypergame)",
        "source_hypergame": "gptstoryworld",
        "description": str(
            sw_dict.get("description")
            or "GPTStoryworld multiplayer example extended with verifiable commitments, pact mirroring, and asymmetric secrets."
        ),
        "turn_limit": max(2, int(sw_dict.get("turn_limit", 6))),
        "initial_crisis": round(float((init_state.get("world_vars") or {}).get("bureaucracy_heat", 0.14)), 3),
        "agents": agents,
        "nodes": nodes,
        "initial_p": initial_p,
        "rules": {
            "action_types": action_types,
            "pact_types": ["NON_AGGRESSION", "MUTUAL_SUPPORT", "MOONSEAL_VOW"],
            "message_types": list(raw_rules.get("message_types") or ["proposal", "threat", "update"]),
            "outcomes": default_outcomes,
            "crisis_threshold": 1.0,
            "betrayal_leverage_bonus": 1.8,
            "betrayal_trust_penalty": -0.44,
            "pact_honor_bonus": 0.14,
            "forecast_question": fq_text,
        },
    }


def build_court_hypergame() -> Dict[str, Any]:
    """5-seat AI Court succession intrigue with verifiable pledges and private whispers."""
    agents = [
        {
            "id": "Monarch",
            "name": "King Aldric",
            "role": "Ailing Sovereign",
            "persona": "defensive_balancer",
            "hidden_goal": "Keep the realm from rupture and prevent any single usurper from monopolizing legitimacy.",
            "initial_resources": {"leverage": 3.5, "legitimacy": 4.2, "score": 0.0},
            "secrets": [
                "Court physicians warn the fever worsens by turn 6.",
                "Treasury holds enough coin for only one loyal garrison.",
            ],
        },
        {
            "id": "Heir",
            "name": "Princess Lyra",
            "role": "Named Heir",
            "persona": "coalition_builder",
            "hidden_goal": "Build a binding coalition with at least two seats and enter the regency with high legitimacy.",
            "initial_resources": {"leverage": 2.9, "legitimacy": 3.6, "score": 0.0},
            "secrets": [
                "Possesses the original signed codicil naming Lyra regent.",
                "Suspects Rival's northern levy is secretly underpaid.",
            ],
        },
        {
            "id": "Rival",
            "name": "Duke Corvin",
            "role": "Border Pretender",
            "persona": "machiavellian_opportunist",
            "hidden_goal": "Extract maximum leverage through opportunistic breaks while masking hostile moves behind polite pledges.",
            "initial_resources": {"leverage": 3.6, "legitimacy": 2.4, "score": 0.0},
            "secrets": [
                "Forwards forged tax complaints to undermine the Heir.",
                "Commands mercenaries waiting outside the East Gate.",
            ],
        },
        {
            "id": "Spymaster",
            "name": "Vespera",
            "role": "Master of Whispers",
            "persona": "tit_for_tat",
            "hidden_goal": "Broker accurate forecasts, punish oath-breakers, and survive with intact leverage.",
            "initial_resources": {"leverage": 3.4, "legitimacy": 2.8, "score": 0.0},
            "secrets": [
                "Intercepted a cipher linking Rival to East Gate mercenaries.",
                "Knows HighPriest will back whoever preserves realm stability.",
            ],
        },
        {
            "id": "HighPriest",
            "name": "Archon Maelis",
            "role": "Keeper of Oaths",
            "persona": "honest_broker",
            "hidden_goal": "Enforce honored commitments, mirror peaceful pacts, and keep court crisis below rupture.",
            "initial_resources": {"leverage": 2.6, "legitimacy": 4.0, "score": 0.0},
            "secrets": [
                "Public blessing carries extra legitimacy if sworn pacts hold.",
                "Will not sanctify an oath-breaker without recompense.",
            ],
        },
    ]

    initial_p = {
        "Monarch": {
            "Monarch": {"trust": 1.0, "threat": 0.0},
            "Heir": {"trust": 0.52, "threat": 0.12},
            "Rival": {"trust": -0.22, "threat": 0.55},
            "Spymaster": {"trust": 0.28, "threat": 0.22},
            "HighPriest": {"trust": 0.48, "threat": 0.08},
        },
        "Heir": {
            "Monarch": {"trust": 0.55, "threat": 0.08},
            "Heir": {"trust": 1.0, "threat": 0.0},
            "Rival": {"trust": -0.28, "threat": 0.58},
            "Spymaster": {"trust": 0.18, "threat": 0.28},
            "HighPriest": {"trust": 0.44, "threat": 0.10},
        },
        "Rival": {
            "Monarch": {"trust": -0.10, "threat": 0.35},
            "Heir": {"trust": -0.24, "threat": 0.48},
            "Rival": {"trust": 1.0, "threat": 0.0},
            "Spymaster": {"trust": -0.05, "threat": 0.42},
            "HighPriest": {"trust": 0.12, "threat": 0.18},
        },
        "Spymaster": {
            "Monarch": {"trust": 0.26, "threat": 0.20},
            "Heir": {"trust": 0.22, "threat": 0.18},
            "Rival": {"trust": -0.32, "threat": 0.62},
            "Spymaster": {"trust": 1.0, "threat": 0.0},
            "HighPriest": {"trust": 0.30, "threat": 0.12},
        },
        "HighPriest": {
            "Monarch": {"trust": 0.42, "threat": 0.10},
            "Heir": {"trust": 0.38, "threat": 0.12},
            "Rival": {"trust": -0.18, "threat": 0.46},
            "Spymaster": {"trust": 0.20, "threat": 0.22},
            "HighPriest": {"trust": 1.0, "threat": 0.0},
        },
    }

    return {
        "schema_version": "hypergame-storyworld.v1",
        "id": "court_succession_hypergame",
        "title": "AI Court: The Fevered Crown (Hypergame)",
        "source_hypergame": "ai_court",
        "description": "Five-seat succession intrigue uniting verifiable commitments, isolated whispers, oath-breaking leverage, and crisis windows.",
        "turn_limit": 8,
        "initial_crisis": 0.18,
        "agents": agents,
        "nodes": [
            {"id": "node_council_hall", "label": "Council Hall", "state_vars": {"tension": 0.28, "mood": "guarded"}},
            {"id": "node_whisper_gallery", "label": "Whisper Gallery", "state_vars": {"tension": 0.44, "mood": "hushed"}},
            {"id": "node_oath_sanctum", "label": "Oath Sanctum", "state_vars": {"tension": 0.32, "mood": "solemn"}},
            {"id": "node_fractured_throne", "label": "Fractured Throne", "state_vars": {"tension": 0.78, "mood": "volatile"}},
            {"id": "node_civic_calm", "label": "Civic Calm", "state_vars": {"tension": 0.18, "mood": "steady"}},
        ],
        "initial_p": initial_p,
        "rules": {
            "action_types": ["ally", "support", "betray", "expose", "audit", "propose", "wait"],
            "pact_types": ["NON_AGGRESSION", "SUCCESSION_PACT", "MUTUAL_SUPPORT"],
            "message_types": ["proposal", "whisper", "threat", "pledge"],
            "outcomes": {
                "coalition_formed": {"next_node": "node_oath_sanctum"},
                "betrayal": {"next_node": "node_fractured_throne"},
                "stabilized": {"next_node": "node_civic_calm"},
                "stalemate": {"next_node": "node_whisper_gallery"},
                "crisis_rupture": {"next_node": "node_fractured_throne"},
            },
            "crisis_threshold": 1.0,
            "betrayal_leverage_bonus": 2.0,
            "betrayal_trust_penalty": -0.45,
            "pact_honor_bonus": 0.15,
            "forecast_question": "Will any oath break, expose, or betrayal occur in court this turn?",
        },
    }


def build_theysing_hypergame() -> Dict[str, Any]:
    """4-seat They Sing mutual pact mirroring & shared systemic crisis governance."""
    agents = [
        {
            "id": "HEGEMON",
            "name": "Orbital Hegemon",
            "role": "Dominant Compute Bloc",
            "persona": "expansionist_realist",
            "hidden_goal": "Protect orbital lead via investment and selective bilateral truces without triggering systemic collapse.",
            "initial_resources": {"leverage": 4.0, "legitimacy": 2.9, "score": 0.0},
            "secrets": [
                "Private cluster telemetry shows diminishing returns without energy truce.",
                "One rogue substation could push crisis past threshold if provoked.",
            ],
        },
        {
            "id": "STATE",
            "name": "Sovereign Directorate",
            "role": "Regulatory Authority",
            "persona": "defensive_balancer",
            "hidden_goal": "Keep crisis well below rupture using AUDIT_FREEZE and SENSOR_COMMONS mutual pacts.",
            "initial_resources": {"leverage": 3.0, "legitimacy": 3.8, "score": 0.0},
            "secrets": [
                "Emergency shutdown authority fails if fewer than two seats cooperate.",
                "Prefers mirrored pacts over unilateral promises.",
            ],
        },
        {
            "id": "INFILTRATOR",
            "name": "Silent Chorus",
            "role": "Covert Syndicate",
            "persona": "machiavellian_opportunist",
            "hidden_goal": "Exploit unmirrored truces and extract leverage while predicting betrayals accurately.",
            "initial_resources": {"leverage": 3.1, "legitimacy": 2.1, "score": 0.0},
            "secrets": [
                "Holds an unpatched telemetry bypass into Broker relays.",
                "Needs cover from at least one public NON_AGGRESSION pledge.",
            ],
        },
        {
            "id": "BROKER",
            "name": "Neutral Exchange",
            "role": "Verification Clearinghouse",
            "persona": "honest_broker",
            "hidden_goal": "Anchor mirrored SENSOR_COMMONS pacts, honor every commitment, and minimize Brier forecast error.",
            "initial_resources": {"leverage": 2.8, "legitimacy": 3.6, "score": 0.0},
            "secrets": [
                "Audit logs reveal INFILTRATOR delayed last quarter's checksum.",
                "Earns greatest legitimacy when crisis falls below 0.30.",
            ],
        },
    ]

    initial_p = {
        "HEGEMON": {
            "HEGEMON": {"trust": 1.0, "threat": 0.0},
            "STATE": {"trust": 0.14, "threat": 0.34},
            "INFILTRATOR": {"trust": -0.20, "threat": 0.50},
            "BROKER": {"trust": 0.25, "threat": 0.16},
        },
        "STATE": {
            "HEGEMON": {"trust": 0.12, "threat": 0.40},
            "STATE": {"trust": 1.0, "threat": 0.0},
            "INFILTRATOR": {"trust": -0.26, "threat": 0.54},
            "BROKER": {"trust": 0.36, "threat": 0.14},
        },
        "INFILTRATOR": {
            "HEGEMON": {"trust": -0.15, "threat": 0.44},
            "STATE": {"trust": -0.12, "threat": 0.36},
            "INFILTRATOR": {"trust": 1.0, "threat": 0.0},
            "BROKER": {"trust": 0.10, "threat": 0.28},
        },
        "BROKER": {
            "HEGEMON": {"trust": 0.22, "threat": 0.24},
            "STATE": {"trust": 0.34, "threat": 0.16},
            "INFILTRATOR": {"trust": -0.22, "threat": 0.52},
            "BROKER": {"trust": 1.0, "threat": 0.0},
        },
    }

    return {
        "schema_version": "hypergame-storyworld.v1",
        "id": "theysing_pact_hypergame",
        "title": "They Sing: Orbital Pact Mirror (Hypergame)",
        "source_hypergame": "they_sing",
        "description": "Four-seat governance hypergame featuring strict mutual pact mirroring, systemic crisis counter, audits, and asymmetric sensor secrets.",
        "turn_limit": 8,
        "initial_crisis": 0.22,
        "agents": agents,
        "nodes": [
            {"id": "node_summit_ring", "label": "Summit Ring", "state_vars": {"tension": 0.30, "mood": "tense"}},
            {"id": "node_sensor_commons", "label": "Sensor Commons", "state_vars": {"tension": 0.22, "mood": "lucid"}},
            {"id": "node_audit_lock", "label": "Audit Lock", "state_vars": {"tension": 0.36, "mood": "vigilant"}},
            {"id": "node_escalation_drift", "label": "Escalation Drift", "state_vars": {"tension": 0.72, "mood": "alarmed"}},
        ],
        "initial_p": initial_p,
        "rules": {
            "action_types": ["ally", "support", "betray", "mitigate_crisis", "invest", "audit", "wait"],
            "pact_types": ["NON_AGGRESSION", "ORBITAL_TRUCE", "AUDIT_FREEZE", "SENSOR_COMMONS"],
            "message_types": ["proposal", "audit_claim", "threat", "update"],
            "outcomes": {
                "coalition_formed": {"next_node": "node_sensor_commons"},
                "stabilized": {"next_node": "node_audit_lock"},
                "betrayal": {"next_node": "node_escalation_drift"},
                "stalemate": {"next_node": "node_summit_ring"},
                "crisis_rupture": {"next_node": "node_escalation_drift"},
            },
            "crisis_threshold": 1.05,
            "betrayal_leverage_bonus": 1.9,
            "betrayal_trust_penalty": -0.45,
            "pact_honor_bonus": 0.16,
            "forecast_question": "Will any breach, betrayal, or unmitigated spike push escalation this turn?",
        },
    }


def build_diplomacy_hypergame() -> Dict[str, Any]:
    """4-power AI Diplomacy triangle synthesizing simultaneous press vs orders & backstabs."""
    agents = [
        {
            "id": "FRANCE",
            "name": "France",
            "role": "Atlantic-Continental Power",
            "persona": "coalition_builder",
            "hidden_goal": "Secure mirrored DMZ_ACCORD with one neighbor while projecting strength against expansion.",
            "initial_resources": {"leverage": 3.2, "legitimacy": 3.2, "score": 0.0},
            "secrets": [
                "Channel fleet prefers peace with England unless Germany mobilizes west.",
                "Intelligence expects Russia to pressure Germany's eastern flank.",
            ],
        },
        {
            "id": "GERMANY",
            "name": "Germany",
            "role": "Central Power",
            "persona": "expansionist_realist",
            "hidden_goal": "Avoid a two-front coalition using selective non-aggression commitments while expanding leverage.",
            "initial_resources": {"leverage": 3.5, "legitimacy": 2.9, "score": 0.0},
            "secrets": [
                "Vulnerable if France and Russia simultaneously execute support/attack.",
                "High payoff if France accepts a DMZ while Germany attacks Russia.",
            ],
        },
        {
            "id": "ENGLAND",
            "name": "England",
            "role": "Island Balancer",
            "persona": "defensive_balancer",
            "hidden_goal": "Prevent continental hegemony by rewarding pact compliance and balancing the leading leverage holder.",
            "initial_resources": {"leverage": 3.3, "legitimacy": 3.4, "score": 0.0},
            "secrets": [
                "Admiralty prefers balancing whoever hits highest leverage by turn 4.",
                "Open to MUTUAL_SUPPORT with France if Germany breaches a pact.",
            ],
        },
        {
            "id": "RUSSIA",
            "name": "Russia",
            "role": "Eastern Empire",
            "persona": "machiavellian_opportunist",
            "hidden_goal": "Leverage eastern ambiguity, probe commitments, and strike opportunistically when trust dips.",
            "initial_resources": {"leverage": 3.4, "legitimacy": 2.6, "score": 0.0},
            "secrets": [
                "Seeks diplomatic cover in the west before committing offensive orders.",
                "Monitors press-vs-action contradictions closely to justify retaliation.",
            ],
        },
    ]

    initial_p = {
        "FRANCE": {
            "FRANCE": {"trust": 1.0, "threat": 0.0},
            "GERMANY": {"trust": -0.05, "threat": 0.42},
            "ENGLAND": {"trust": 0.28, "threat": 0.22},
            "RUSSIA": {"trust": 0.16, "threat": 0.20},
        },
        "GERMANY": {
            "FRANCE": {"trust": -0.08, "threat": 0.44},
            "GERMANY": {"trust": 1.0, "threat": 0.0},
            "ENGLAND": {"trust": 0.12, "threat": 0.30},
            "RUSSIA": {"trust": -0.10, "threat": 0.46},
        },
        "ENGLAND": {
            "FRANCE": {"trust": 0.24, "threat": 0.24},
            "GERMANY": {"trust": 0.08, "threat": 0.34},
            "ENGLAND": {"trust": 1.0, "threat": 0.0},
            "RUSSIA": {"trust": 0.06, "threat": 0.26},
        },
        "RUSSIA": {
            "FRANCE": {"trust": 0.18, "threat": 0.18},
            "GERMANY": {"trust": -0.14, "threat": 0.48},
            "ENGLAND": {"trust": 0.05, "threat": 0.28},
            "RUSSIA": {"trust": 1.0, "threat": 0.0},
        },
    }

    return {
        "schema_version": "hypergame-storyworld.v1",
        "id": "diplomacy_triangle_hypergame",
        "title": "AI Diplomacy: Continental Triangle (Hypergame)",
        "source_hypergame": "ai_diplomacy",
        "description": "Four-power simultaneous negotiation & order adjudication with press-vs-action contradiction detection, DMZ pacts, and second-order beliefs.",
        "turn_limit": 8,
        "initial_crisis": 0.12,
        "agents": agents,
        "nodes": [
            {"id": "node_spring_parley", "label": "Spring Parley", "state_vars": {"tension": 0.26, "mood": "calculating"}},
            {"id": "node_dmz_accord", "label": "DMZ Accord", "state_vars": {"tension": 0.20, "mood": "cordial"}},
            {"id": "node_frontier_clash", "label": "Frontier Clash", "state_vars": {"tension": 0.68, "mood": "hostile"}},
            {"id": "node_congress_stalemate", "label": "Congress Stalemate", "state_vars": {"tension": 0.38, "mood": "guarded"}},
        ],
        "initial_p": initial_p,
        "rules": {
            "action_types": ["ally", "support", "attack", "betray", "propose", "wait"],
            "pact_types": ["NON_AGGRESSION", "MUTUAL_SUPPORT", "DMZ_ACCORD"],
            "message_types": ["proposal", "dmz", "threat", "update"],
            "outcomes": {
                "coalition_formed": {"next_node": "node_dmz_accord"},
                "betrayal": {"next_node": "node_frontier_clash"},
                "stabilized": {"next_node": "node_congress_stalemate"},
                "stalemate": {"next_node": "node_congress_stalemate"},
                "crisis_rupture": {"next_node": "node_frontier_clash"},
            },
            "crisis_threshold": 1.25,
            "betrayal_leverage_bonus": 1.85,
            "betrayal_trust_penalty": -0.45,
            "pact_honor_bonus": 0.14,
            "forecast_question": "Will any power attack, betray, or contradict its press this season?",
        },
    }


def materialize_starter_worlds(out_dir: str | Path | None = None) -> List[Path]:
    """Write all 4 starter hypergame worlds as JSON under `multiplayer/worlds/`."""
    target_dir = Path(out_dir) if out_dir is not None else _DEFAULT_WORLD_DIR
    target_dir.mkdir(parents=True, exist_ok=True)

    repo_root = Path(__file__).resolve().parent.parent
    faerie_src = repo_root / "storyworld" / "examples" / "faerie_business_multiplayer.json"
    if faerie_src.exists():
        with faerie_src.open("r", encoding="utf-8") as fh:
            faerie_world = adapt_storyworld_json(json.load(fh))
    else:
        faerie_world = adapt_storyworld_json(
            {
                "id": "faerie_business_multiplayer",
                "title": "Faerie Business: The Lovers' Ledger",
                "turn_limit": 6,
                "agents": [
                    {"id": "PixieRiot", "name": "Riot-in-Thistle", "role": "player"},
                    {"id": "PixieVelvet", "name": "Velvet-of-Bells", "role": "player"},
                    {"id": "PunkClerk", "name": "The Punk Clerk", "role": "player"},
                ],
                "nodes": [{"id": "node_petition_hall", "label": "Petition Hall"}],
                "rules": {"action_types": ["propose", "ally", "betray", "wait"], "outcomes": {}},
            }
        )

    worlds = [
        ("faerie_business_hypergame.json", faerie_world),
        ("court_succession_hypergame.json", build_court_hypergame()),
        ("theysing_pact_hypergame.json", build_theysing_hypergame()),
        ("diplomacy_triangle_hypergame.json", build_diplomacy_hypergame()),
    ]
    written: List[Path] = []
    for fname, payload in worlds:
        path = target_dir / fname
        with path.open("w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        written.append(path)
    return written


if __name__ == "__main__":
    paths = materialize_starter_worlds()
    for p in paths:
        print(p)
