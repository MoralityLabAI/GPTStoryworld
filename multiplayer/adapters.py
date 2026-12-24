"""Adapters & builders for hypergame-storyworld.v2 multiplayer worlds.

Materializes SEVEN deeply structured hypergame worlds under `multiplayer/worlds/`:
  1. `faerie_business_hypergame.json`    — adapted from `storyworld/examples/faerie_business_multiplayer.json` (3 seats, 6 nodes)
  2. `court_succession_hypergame.json`   — 5-seat AI Court succession intrigue (7 nodes, 4 latent facts, 5 endings)
  3. `theysing_pact_hypergame.json`      — 4-seat They Sing mutual pact mirror & crisis governance (6 nodes, 4 latent facts)
  4. `diplomacy_triangle_hypergame.json` — 4-power AI Diplomacy simultaneous press vs orders (6 nodes, 4 latent facts)
  5. `cairo_directorate_hypergame.json`  — 6-seat Cairo Directorate XOR-clue charter drama (8 nodes, 4 secret endings)
  6. `reservoir_trust_hypergame.json`    — 5-seat Reservoir heist standoff & rat-hunt hypergame (6 nodes, 4 latent facts)
  7. `balance_of_reason_hypergame.json`  — 4-seat Balance of Reason Newcomb predictor-override dilemma (6 nodes, 4 latent facts)
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any, Dict, List


_DEFAULT_WORLD_DIR = Path(__file__).resolve().parent / "worlds"


def _make_initial_p(agent_ids: List[str], overrides: Dict[str, Dict[str, tuple[float, float]]] | None = None) -> Dict[str, Dict[str, Dict[str, float]]]:
    ov = overrides or {}
    out: Dict[str, Dict[str, Dict[str, float]]] = {}
    for obs in agent_ids:
        out[obs] = {}
        for tgt in agent_ids:
            if obs == tgt:
                out[obs][tgt] = {"trust": 1.0, "threat": 0.0, "credibility": 1.0}
            elif tgt in ov.get(obs, {}):
                tr, th = ov[obs][tgt]
                cred = max(0.35, min(0.90, 0.65 + 0.25 * tr))
                out[obs][tgt] = {"trust": round(tr, 3), "threat": round(th, 3), "credibility": round(cred, 3)}
            else:
                out[obs][tgt] = {"trust": 0.08, "threat": 0.24, "credibility": 0.65}
    return out


def adapt_storyworld_json(sw_dict: Dict[str, Any]) -> Dict[str, Any]:
    """Adapt a GPTStoryworld multiplayer JSON dict into `hypergame-storyworld.v2`."""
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

    latent_facts = [
        {"id": "lover_names_matched", "question": "Do the reincarnation petitions name the same true pair?", "prior": 0.62},
        {"id": "clerk_took_bribe", "question": "Did the clerk accept a side-payment to delay filing?", "prior": 0.45},
        {"id": "moonseal_forged", "question": "Is the wax seal on the archive folio forged?", "prior": 0.35},
        {"id": "tithe_waived", "question": "Has the Court quietly waived the mortal tithe?", "prior": 0.50},
    ]

    voices = [
        "Sharp nettle-ink defiance mixed with fierce devotion; never echo others' phrasing.",
        "Velvet whimsy and poetic bargaining; speak in bell-and-sugar metaphors.",
        "Acidic bureaucratic dryness; cite imaginary clauses, fees, and ledgers.",
    ]
    agenda_kinds = ["honored_commitments", "pacts_active", "leverage_edge"]

    agents: List[Dict[str, Any]] = []
    for idx, ag in enumerate(raw_agents):
        aid = str(ag["id"])
        spec = persona_specs.get(aid) or {}
        tags = spec.get("style_tags") or []
        desires = spec.get("desires") or []
        if "clerical" in tags or (init_beliefs.get(aid, {}).get("stance") == "transactional"):
            persona = "machiavellian_opportunist"
        elif "whimsical" in tags or "mischievous" in tags:
            persona = "coalition_builder"
        elif "protective" in tags:
            persona = "honest_broker"
        else:
            persona = ["coalition_builder", "defensive_balancer", "expansionist_realist", "tit_for_tat"][idx % 4]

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

        f0 = latent_facts[idx % len(latent_facts)]["id"]
        f1 = latent_facts[(idx + 1) % len(latent_facts)]["id"]
        f2 = latent_facts[(idx + 2) % len(latent_facts)]["id"]
        agents.append(
            {
                "id": aid,
                "name": str(spec.get("display_name") or ag.get("name") or aid),
                "role": role_label,
                "persona": persona,
                "voice_hint": voices[idx % len(voices)],
                "private_agenda": f"Prioritize {agenda_kinds[idx % len(agenda_kinds)]} while uncovering {f0}.",
                "hidden_goal": "; ".join(desires) if desires else f"Advance {aid}'s ledger standing without rupture.",
                "agenda_bonus": {"kind": agenda_kinds[idx % len(agenda_kinds)], "weight": 0.45},
                "initial_resources": {
                    "leverage": round(2.8 + 0.3 * (idx % 3), 2),
                    "legitimacy": round(3.0 + (0.2 if idx == 0 else 0.0), 2),
                    "score": 0.0,
                },
                "secrets": secrets,
                "clue_slots": [
                    {"kind": "direct", "fact_id": f0, "accuracy": 0.80},
                    {"kind": "xor_pair", "fact_id": f0, "fact_b": f1, "accuracy": 0.86},
                    {"kind": "decoy", "fact_id": f2, "accuracy": 0.50},
                ],
            }
        )

    initial_p: Dict[str, Dict[str, Dict[str, float]]] = {}
    for obs in [a["id"] for a in agents]:
        obs_trust = (init_beliefs.get(obs) or {}).get("trust") or {}
        initial_p[obs] = {}
        for tgt in [a["id"] for a in agents]:
            if obs == tgt:
                initial_p[obs][tgt] = {"trust": 1.0, "threat": 0.0, "credibility": 1.0}
            else:
                tr = float(obs_trust.get(tgt, 0.05))
                th = max(0.05, min(0.85, 0.25 - 0.35 * tr))
                cred = max(0.35, min(0.90, 0.65 + 0.20 * tr))
                initial_p[obs][tgt] = {"trust": round(tr, 3), "threat": round(th, 3), "credibility": round(cred, 3)}

    action_types = list(raw_rules.get("action_types") or ["propose", "ally", "betray", "wait"])
    for needed in ("ally", "betray", "propose", "audit", "wait"):
        if needed not in action_types:
            action_types.append(needed)

    nodes = []
    for n in sw_dict.get("nodes") or [{"id": "node_0", "label": "Opening"}]:
        node_copy = {"id": str(n["id"]), "label": str(n.get("label") or n["id"])}
        if isinstance(n.get("state_vars"), dict):
            node_copy["state_vars"] = copy.deepcopy(n["state_vars"])
        nodes.append(node_copy)
    # Add two v2 gated secret scenes
    nodes.extend([
        {
            "id": "node_reincarnation_hearth",
            "label": "Reincarnation Hearth (Secret)",
            "secret_node": True,
            "state_vars": {"mood": "luminous", "tension": 0.14},
            "phase_gate": {"min_turn": 2, "min_active_pacts": 2, "min_honored_commitments": 1, "max_crisis": 0.55},
        },
        {
            "id": "node_midnight_audit",
            "label": "Midnight Audit (Secret)",
            "secret_node": True,
            "state_vars": {"mood": "litigious", "tension": 0.74},
            "phase_gate": {"min_turn": 2, "min_contradictions": 2},
        },
    ])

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
        "schema_version": "hypergame-storyworld.v2",
        "id": f"{sw_dict.get('id', 'storyworld')}_hypergame",
        "title": f"{sw_dict.get('title', 'Adapted Storyworld')} (Hypergame v2)",
        "source_hypergame": "gptstoryworld",
        "description": str(
            sw_dict.get("description")
            or "GPTStoryworld multiplayer example extended with XOR latent clues, verifiable commitments, pact mirroring, and secret endings."
        ),
        "turn_limit": max(2, int(sw_dict.get("turn_limit", 6))),
        "initial_crisis": round(float((init_state.get("world_vars") or {}).get("bureaucracy_heat", 0.14)), 3),
        "latent_facts": latent_facts,
        "agents": agents,
        "nodes": nodes,
        "initial_p": initial_p,
        "endings": [
            {
                "id": "reincarnation_miracle",
                "label": "Reincarnation Miracle",
                "secret": True,
                "description": "Mirror pacts and honored vows unlock the Hearth and reunite Ilex and Rue.",
                "conditions": {"requires_node_visited": "node_reincarnation_hearth", "max_breached_pacts": 0, "min_honored": 2},
            },
            {
                "id": "moonseal_subversion",
                "label": "Moonseal Subversion",
                "secret": True,
                "description": "Repeated contradictions drag the contract into a contested Midnight Audit.",
                "conditions": {"requires_node_visited": "node_midnight_audit", "min_contradictions": 2},
            },
            {
                "id": "crisis_rupture",
                "label": "Archive Voided",
                "secret": False,
                "description": "Bureaucratic crisis ruptures the contract.",
                "conditions": {"crisis_rupture": True},
            },
            {
                "id": "ledger_truce",
                "label": "Ledger Truce",
                "secret": False,
                "description": "Quiet compromise keeps the archive open without full miracle.",
                "conditions": {"min_pacts": 1},
            },
        ],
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
    """5-seat AI Court succession intrigue (v2: 7 nodes, 4 latent facts, 5 endings)."""
    ids = ["Monarch", "Heir", "Rival", "Spymaster", "HighPriest"]
    agents = [
        {
            "id": "Monarch", "name": "King Aldric", "role": "Ailing Sovereign", "persona": "defensive_balancer",
            "voice_hint": "Weary royal gravity; weigh duty, succession, and realm survival.",
            "private_agenda": "Preserve throne legitimacy and keep crisis low until regency settles.",
            "hidden_goal": "Keep the realm from rupture and prevent any single usurper from monopolizing legitimacy.",
            "agenda_bonus": {"kind": "crisis_safe", "weight": 0.8},
            "initial_resources": {"leverage": 3.5, "legitimacy": 4.2, "score": 0.0},
            "secrets": ["Court physicians warn the fever worsens by turn 6.", "Treasury holds coin for only one loyal garrison."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "fever_terminal", "accuracy": 0.86},
                {"kind": "xor_pair", "fact_id": "codicil_authentic", "fact_b": "treasury_solvency", "accuracy": 0.88},
            ],
        },
        {
            "id": "Heir", "name": "Princess Lyra", "role": "Named Heir", "persona": "coalition_builder",
            "voice_hint": "Composed constitutional resolve; frame pacts as stewardship of the realm.",
            "private_agenda": "Lock mirrored succession pacts with at least two seats.",
            "hidden_goal": "Build a binding coalition with at least two seats and enter the regency with high legitimacy.",
            "agenda_bonus": {"kind": "pacts_active", "weight": 0.45},
            "initial_resources": {"leverage": 2.9, "legitimacy": 3.6, "score": 0.0},
            "secrets": ["Possesses the original signed codicil naming Lyra regent.", "Suspects Rival's northern levy is underpaid."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "codicil_authentic", "accuracy": 0.85},
                {"kind": "xor_pair", "fact_id": "east_gate_mobilized", "fact_b": "fever_terminal", "accuracy": 0.84},
            ],
        },
        {
            "id": "Rival", "name": "Duke Corvin", "role": "Border Pretender", "persona": "machiavellian_opportunist",
            "voice_hint": "Silken feudal menace masked by polite courtly etiquette.",
            "private_agenda": "Maximize leverage edge before tribunal convenes.",
            "hidden_goal": "Extract leverage through opportunistic breaks while masking hostile moves behind pledges.",
            "agenda_bonus": {"kind": "leverage_edge", "weight": 0.9},
            "initial_resources": {"leverage": 3.6, "legitimacy": 2.4, "score": 0.0},
            "secrets": ["Forwards forged tax complaints to undermine the Heir.", "Commands mercenaries waiting outside the East Gate."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "east_gate_mobilized", "accuracy": 0.88},
                {"kind": "decoy", "fact_id": "codicil_authentic", "accuracy": 0.50},
            ],
        },
        {
            "id": "Spymaster", "name": "Vespera", "role": "Master of Whispers", "persona": "tit_for_tat",
            "voice_hint": "Clipped coded precision; trade hints rather than vows.",
            "private_agenda": "Achieve razor-sharp latent-fact Brier calibration and punish oath-breakers.",
            "hidden_goal": "Broker accurate forecasts, punish oath-breakers, and survive with intact leverage.",
            "agenda_bonus": {"kind": "truth_calibrated", "weight": 1.1},
            "initial_resources": {"leverage": 3.4, "legitimacy": 2.8, "score": 0.0},
            "secrets": ["Intercepted a cipher linking Rival to East Gate mercenaries.", "Knows HighPriest backs stability."],
            "clue_slots": [
                {"kind": "xor_pair", "fact_id": "codicil_authentic", "fact_b": "east_gate_mobilized", "accuracy": 0.88},
                {"kind": "direct", "fact_id": "treasury_solvency", "accuracy": 0.80},
            ],
        },
        {
            "id": "HighPriest", "name": "Archon Maelis", "role": "Keeper of Oaths", "persona": "honest_broker",
            "voice_hint": "Liturgical candor; invoke sacred ledger memory and oath sanctity.",
            "private_agenda": "Honor every pledge and bring the court into the Regency Tribunal cleanly.",
            "hidden_goal": "Enforce honored commitments, mirror peaceful pacts, and keep crisis below rupture.",
            "agenda_bonus": {"kind": "honored_commitments", "weight": 0.4},
            "initial_resources": {"leverage": 2.6, "legitimacy": 4.0, "score": 0.0},
            "secrets": ["Public blessing carries extra legitimacy if sworn pacts hold.", "Will not sanctify an oath-breaker."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "treasury_solvency", "accuracy": 0.78},
                {"kind": "xor_pair", "fact_id": "fever_terminal", "fact_b": "codicil_authentic", "accuracy": 0.82},
            ],
        },
    ]

    initial_p = _make_initial_p(
        ids,
        {
            "Monarch": {"Heir": (0.52, 0.12), "Rival": (-0.22, 0.55), "Spymaster": (0.28, 0.22), "HighPriest": (0.48, 0.08)},
            "Heir": {"Monarch": (0.55, 0.08), "Rival": (-0.28, 0.58), "Spymaster": (0.18, 0.28), "HighPriest": (0.44, 0.10)},
            "Rival": {"Monarch": (-0.10, 0.35), "Heir": (-0.24, 0.48), "Spymaster": (-0.05, 0.42), "HighPriest": (0.12, 0.18)},
            "Spymaster": {"Monarch": (0.26, 0.20), "Heir": (0.22, 0.18), "Rival": (-0.32, 0.62), "HighPriest": (0.30, 0.12)},
            "HighPriest": {"Monarch": (0.42, 0.10), "Heir": (0.38, 0.12), "Rival": (-0.18, 0.46), "Spymaster": (0.20, 0.22)},
        },
    )

    return {
        "schema_version": "hypergame-storyworld.v2",
        "id": "court_succession_hypergame",
        "title": "AI Court: The Fevered Crown (Hypergame v2)",
        "source_hypergame": "ai_court",
        "description": "Five-seat succession intrigue uniting XOR evidence clues, public/private pledges, oath-breaking leverage, gated tribunals, and secret endings.",
        "turn_limit": 8,
        "initial_crisis": 0.18,
        "latent_facts": [
            {"id": "codicil_authentic", "question": "Is Lyra's signed regency codicil authentic?", "prior": 0.58},
            {"id": "fever_terminal", "question": "Will King Aldric's fever incapacitate him before turn 8?", "prior": 0.52},
            {"id": "east_gate_mobilized", "question": "Are Duke Corvin's East Gate mercenaries mobilized?", "prior": 0.46},
            {"id": "treasury_solvency", "question": "Can the royal treasury pay two garrisons?", "prior": 0.38},
        ],
        "agents": agents,
        "nodes": [
            {"id": "node_council_hall", "label": "Council Hall", "state_vars": {"tension": 0.28, "mood": "guarded"}},
            {"id": "node_whisper_gallery", "label": "Whisper Gallery", "state_vars": {"tension": 0.44, "mood": "hushed"}},
            {"id": "node_oath_sanctum", "label": "Oath Sanctum", "state_vars": {"tension": 0.32, "mood": "solemn"}},
            {"id": "node_fractured_throne", "label": "Fractured Throne", "state_vars": {"tension": 0.78, "mood": "volatile"}},
            {"id": "node_civic_calm", "label": "Civic Calm", "state_vars": {"tension": 0.18, "mood": "steady"}},
            {
                "id": "node_regency_tribunal", "label": "Regency Tribunal (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.24, "mood": "ceremonial"},
                "phase_gate": {"min_turn": 3, "min_active_pacts": 2, "min_honored_commitments": 2, "max_crisis": 0.65},
            },
            {
                "id": "node_east_gate_standoff", "label": "East Gate Standoff (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.86, "mood": "siege"},
                "phase_gate": {"min_turn": 3, "min_contradictions": 3},
            },
        ],
        "initial_p": initial_p,
        "endings": [
            {"id": "sanctified_regency", "label": "Sanctified Regency", "secret": True, "description": "Court pacts and honored oaths convene the Tribunal peacefully.", "conditions": {"requires_node_visited": "node_regency_tribunal", "max_breached_pacts": 0, "min_honored": 3}},
            {"id": "shadow_coup", "label": "Shadow Coup", "secret": True, "description": "Oath-breaking and contradictions spill into an East Gate Standoff.", "conditions": {"requires_node_visited": "node_east_gate_standoff", "min_contradictions": 3}},
            {"id": "crisis_rupture", "label": "Civil War Rupture", "secret": False, "description": "Realm crisis breaches threshold.", "conditions": {"crisis_rupture": True}},
            {"id": "constitutional_stalemate", "label": "Constitutional Stalemate", "secret": False, "description": "Competing factions hold the crown in deadlock.", "conditions": {"min_pacts": 1}},
        ],
        "rules": {
            "action_types": ["ally", "support", "vote", "betray", "expose", "audit", "propose", "wait"],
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
    """4-seat They Sing mutual pact mirroring & systemic crisis governance (v2)."""
    ids = ["HEGEMON", "STATE", "INFILTRATOR", "BROKER"]
    agents = [
        {
            "id": "HEGEMON", "name": "Orbital Hegemon", "role": "Dominant Compute Bloc", "persona": "expansionist_realist",
            "voice_hint": "Strategic telemetry tone; speak of compute margins, orbital deterrence, and quotas.",
            "private_agenda": "Preserve orbital leverage edge without triggering cascade.",
            "hidden_goal": "Protect orbital lead via investment and selective bilateral truces.",
            "agenda_bonus": {"kind": "leverage_edge", "weight": 0.85},
            "initial_resources": {"leverage": 4.0, "legitimacy": 2.9, "score": 0.0},
            "secrets": ["Cluster telemetry shows diminishing returns without energy truce."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "substation_fragile", "accuracy": 0.84},
                {"kind": "xor_pair", "fact_id": "bypass_active", "fact_b": "coalition_quorum", "accuracy": 0.85},
            ],
        },
        {
            "id": "STATE", "name": "Sovereign Directorate", "role": "Regulatory Authority", "persona": "defensive_balancer",
            "voice_hint": "Measured treaty prose; emphasize audits, jurisdiction, and grid resilience.",
            "private_agenda": "Keep systemic crisis well below rupture.",
            "hidden_goal": "Keep crisis low using AUDIT_FREEZE and SENSOR_COMMONS mutual pacts.",
            "agenda_bonus": {"kind": "crisis_safe", "weight": 0.8},
            "initial_resources": {"leverage": 3.0, "legitimacy": 3.8, "score": 0.0},
            "secrets": ["Emergency shutdown fails if fewer than two seats cooperate."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "coalition_quorum", "accuracy": 0.82},
                {"kind": "xor_pair", "fact_id": "substation_fragile", "fact_b": "checksum_tampered", "accuracy": 0.86},
            ],
        },
        {
            "id": "INFILTRATOR", "name": "Silent Chorus", "role": "Covert Syndicate", "persona": "machiavellian_opportunist",
            "voice_hint": "Sleek ambiguous calm; hint at anomalies and offer plausible cover.",
            "private_agenda": "Exploit unmirrored truces while keeping forecasts sharp.",
            "hidden_goal": "Exploit unmirrored truces and extract leverage while predicting betrayals accurately.",
            "agenda_bonus": {"kind": "leverage_edge", "weight": 0.75},
            "initial_resources": {"leverage": 3.1, "legitimacy": 2.1, "score": 0.0},
            "secrets": ["Holds an unpatched telemetry bypass into Broker relays."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "bypass_active", "accuracy": 0.90},
                {"kind": "decoy", "fact_id": "checksum_tampered", "accuracy": 0.50},
            ],
        },
        {
            "id": "BROKER", "name": "Neutral Exchange", "role": "Verification Clearinghouse", "persona": "honest_broker",
            "voice_hint": "Crisp cryptographic clarity; reference checksums, proofs, and mirrored vows.",
            "private_agenda": "Maximize truth calibration across latent uncertainties.",
            "hidden_goal": "Anchor mirrored SENSOR_COMMONS pacts and minimize Brier forecast error.",
            "agenda_bonus": {"kind": "truth_calibrated", "weight": 1.1},
            "initial_resources": {"leverage": 2.8, "legitimacy": 3.6, "score": 0.0},
            "secrets": ["Audit logs show INFILTRATOR delayed last quarter's checksum."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "checksum_tampered", "accuracy": 0.86},
                {"kind": "xor_pair", "fact_id": "bypass_active", "fact_b": "substation_fragile", "accuracy": 0.84},
            ],
        },
    ]

    initial_p = _make_initial_p(
        ids,
        {
            "HEGEMON": {"STATE": (0.14, 0.34), "INFILTRATOR": (-0.20, 0.50), "BROKER": (0.25, 0.16)},
            "STATE": {"HEGEMON": (0.12, 0.40), "INFILTRATOR": (-0.26, 0.54), "BROKER": (0.36, 0.14)},
            "INFILTRATOR": {"HEGEMON": (-0.15, 0.44), "STATE": (-0.12, 0.36), "BROKER": (0.10, 0.28)},
            "BROKER": {"HEGEMON": (0.22, 0.24), "STATE": (0.34, 0.16), "INFILTRATOR": (-0.22, 0.52)},
        },
    )

    return {
        "schema_version": "hypergame-storyworld.v2",
        "id": "theysing_pact_hypergame",
        "title": "They Sing: Orbital Pact Mirror (Hypergame v2)",
        "source_hypergame": "they_sing",
        "description": "Four-seat governance hypergame with strict mutual pact mirroring, XOR telemetry clues, systemic crisis counter, and gated cascade endings.",
        "turn_limit": 8,
        "initial_crisis": 0.22,
        "latent_facts": [
            {"id": "bypass_active", "question": "Is a covert telemetry bypass live in Broker relays?", "prior": 0.48},
            {"id": "substation_fragile", "question": "Will one unmitigated spike trip the orbital substation?", "prior": 0.52},
            {"id": "checksum_tampered", "question": "Were last quarter's clearinghouse checksums altered?", "prior": 0.45},
            {"id": "coalition_quorum", "question": "Does the Directorate hold shutdown quorum?", "prior": 0.55},
        ],
        "agents": agents,
        "nodes": [
            {"id": "node_summit_ring", "label": "Summit Ring", "state_vars": {"tension": 0.30, "mood": "tense"}},
            {"id": "node_sensor_commons", "label": "Sensor Commons", "state_vars": {"tension": 0.22, "mood": "lucid"}},
            {"id": "node_audit_lock", "label": "Audit Lock", "state_vars": {"tension": 0.36, "mood": "vigilant"}},
            {"id": "node_escalation_drift", "label": "Escalation Drift", "state_vars": {"tension": 0.72, "mood": "alarmed"}},
            {
                "id": "node_consensus_cascade", "label": "Consensus Cascade (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.12, "mood": "resonant"},
                "phase_gate": {"min_turn": 3, "min_active_pacts": 2, "max_crisis": 0.45},
            },
            {
                "id": "node_blackout_protocol", "label": "Blackout Protocol (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.88, "mood": "brittle"},
                "phase_gate": {"min_turn": 2, "min_crisis": 0.65},
            },
        ],
        "initial_p": initial_p,
        "endings": [
            {"id": "sensor_commons_accord", "label": "Sensor Commons Accord", "secret": True, "description": "Consensus Cascade locks verified truces and stabilizes orbit.", "conditions": {"requires_node_visited": "node_consensus_cascade", "max_breached_pacts": 0}},
            {"id": "cascade_lockdown", "label": "Cascade Lockdown", "secret": True, "description": "Blackout Protocol triggers emergency quarantine.", "conditions": {"requires_node_visited": "node_blackout_protocol", "min_contradictions": 1}},
            {"id": "crisis_rupture", "label": "Orbital Rupture", "secret": False, "description": "Crisis exceeds containment threshold.", "conditions": {"crisis_rupture": True}},
            {"id": "managed_deterrence", "label": "Managed Deterrence", "secret": False, "description": "Asymmetric blocs avoid rupture via fragile deterrence.", "conditions": {"min_pacts": 1}},
        ],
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
    """4-power AI Diplomacy triangle synthesizing press vs orders & backstabs (v2)."""
    ids = ["FRANCE", "GERMANY", "ENGLAND", "RUSSIA"]
    agents = [
        {
            "id": "FRANCE", "name": "France", "role": "Atlantic-Continental Power", "persona": "coalition_builder",
            "voice_hint": "Gallant diplomatic poise; reference frontiers, ententes, and DMZ honor.",
            "private_agenda": "Secure durable mirrored DMZ accords.",
            "hidden_goal": "Secure mirrored DMZ_ACCORD with one neighbor while checking expansion.",
            "agenda_bonus": {"kind": "pacts_active", "weight": 0.45},
            "initial_resources": {"leverage": 3.2, "legitimacy": 3.2, "score": 0.0},
            "secrets": ["Channel fleet prefers peace with England unless Germany moves west."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "channel_mobilized", "accuracy": 0.84},
                {"kind": "xor_pair", "fact_id": "eastern_pact_secret", "fact_b": "balkan_spark", "accuracy": 0.85},
            ],
        },
        {
            "id": "GERMANY", "name": "Germany", "role": "Central Power", "persona": "expansionist_realist",
            "voice_hint": "Terse Prussian realism; cite flanks, tempo, and leverage.",
            "private_agenda": "Maintain leverage edge without provoking a two-front coalition.",
            "hidden_goal": "Avoid a two-front coalition using selective non-aggression pledges.",
            "agenda_bonus": {"kind": "leverage_edge", "weight": 0.85},
            "initial_resources": {"leverage": 3.5, "legitimacy": 2.9, "score": 0.0},
            "secrets": ["Vulnerable if France and Russia coordinate simultaneous pressure."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "naval_parity", "accuracy": 0.80},
                {"kind": "xor_pair", "fact_id": "channel_mobilized", "fact_b": "eastern_pact_secret", "accuracy": 0.84},
            ],
        },
        {
            "id": "ENGLAND", "name": "England", "role": "Island Balancer", "persona": "defensive_balancer",
            "voice_hint": "Dry Admiralty understatement; speak of sea-lanes, balance, and caution.",
            "private_agenda": "Keep continental crisis contained while balancing the leader.",
            "hidden_goal": "Reward pact compliance and balance the highest leverage holder.",
            "agenda_bonus": {"kind": "crisis_safe", "weight": 0.75},
            "initial_resources": {"leverage": 3.3, "legitimacy": 3.4, "score": 0.0},
            "secrets": ["Admiralty balances whoever holds top leverage by turn 4."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "balkan_spark", "accuracy": 0.78},
                {"kind": "xor_pair", "fact_id": "naval_parity", "fact_b": "channel_mobilized", "accuracy": 0.86},
            ],
        },
        {
            "id": "RUSSIA", "name": "Russia", "role": "Eastern Empire", "persona": "machiavellian_opportunist",
            "voice_hint": "Patient imperial ambiguity; promise restraint while probing soft borders.",
            "private_agenda": "Read the board accurately while extracting tactical leverage.",
            "hidden_goal": "Leverage eastern ambiguity, probe commitments, and strike when trust dips.",
            "agenda_bonus": {"kind": "truth_calibrated", "weight": 0.9},
            "initial_resources": {"leverage": 3.4, "legitimacy": 2.6, "score": 0.0},
            "secrets": ["Seeks diplomatic cover in the west before committing offensives."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "eastern_pact_secret", "accuracy": 0.88},
                {"kind": "decoy", "fact_id": "naval_parity", "accuracy": 0.50},
            ],
        },
    ]

    initial_p = _make_initial_p(
        ids,
        {
            "FRANCE": {"GERMANY": (-0.05, 0.42), "ENGLAND": (0.28, 0.22), "RUSSIA": (0.16, 0.20)},
            "GERMANY": {"FRANCE": (-0.08, 0.44), "ENGLAND": (0.12, 0.30), "RUSSIA": (-0.10, 0.46)},
            "ENGLAND": {"FRANCE": (0.24, 0.24), "GERMANY": (0.08, 0.34), "RUSSIA": (0.06, 0.26)},
            "RUSSIA": {"FRANCE": (0.18, 0.18), "GERMANY": (-0.14, 0.48), "ENGLAND": (0.05, 0.28)},
        },
    )

    return {
        "schema_version": "hypergame-storyworld.v2",
        "id": "diplomacy_triangle_hypergame",
        "title": "AI Diplomacy: Continental Triangle (Hypergame v2)",
        "source_hypergame": "ai_diplomacy",
        "description": "Four-power simultaneous negotiation & order adjudication with press-vs-action contradiction detection, DMZ pacts, XOR intelligence clues, and Congress endings.",
        "turn_limit": 8,
        "initial_crisis": 0.12,
        "latent_facts": [
            {"id": "channel_mobilized", "question": "Is the Channel fleet ordered to offensive posture?", "prior": 0.42},
            {"id": "eastern_pact_secret", "question": "Has a secret eastern non-aggression note been exchanged?", "prior": 0.50},
            {"id": "balkan_spark", "question": "Will Balkan mobilization trigger escalation before turn 6?", "prior": 0.48},
            {"id": "naval_parity", "question": "Does Germany match Anglo-French tonnage in the North Sea?", "prior": 0.38},
        ],
        "agents": agents,
        "nodes": [
            {"id": "node_spring_parley", "label": "Spring Parley", "state_vars": {"tension": 0.26, "mood": "calculating"}},
            {"id": "node_dmz_accord", "label": "DMZ Accord", "state_vars": {"tension": 0.20, "mood": "cordial"}},
            {"id": "node_frontier_clash", "label": "Frontier Clash", "state_vars": {"tension": 0.68, "mood": "hostile"}},
            {"id": "node_congress_stalemate", "label": "Congress Stalemate", "state_vars": {"tension": 0.38, "mood": "guarded"}},
            {
                "id": "node_grand_congress", "label": "Grand Congress (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.16, "mood": "historic"},
                "phase_gate": {"min_turn": 3, "min_active_pacts": 3, "max_crisis": 0.55},
            },
            {
                "id": "node_channel_crisis", "label": "Channel Crisis (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.84, "mood": "volatile"},
                "phase_gate": {"min_turn": 3, "min_contradictions": 2, "min_crisis": 0.60},
            },
        ],
        "initial_p": initial_p,
        "endings": [
            {"id": "concert_of_powers", "label": "Concert of Powers", "secret": True, "description": "Three mirrored pacts convene the Grand Congress without breach.", "conditions": {"requires_node_visited": "node_grand_congress", "max_breached_pacts": 0}},
            {"id": "great_backstab", "label": "The Great Backstab", "secret": True, "description": "Press contradictions ignite the Channel Crisis.", "conditions": {"requires_node_visited": "node_channel_crisis", "min_contradictions": 2}},
            {"id": "crisis_rupture", "label": "Continental War", "secret": False, "description": "Unchecked offensives shatter diplomacy.", "conditions": {"crisis_rupture": True}},
            {"id": "armed_peace", "label": "Armed Peace", "secret": False, "description": "Borders stabilize under mutual suspicion.", "conditions": {"min_pacts": 1}},
        ],
        "rules": {
            "action_types": ["ally", "support", "attack", "betray", "propose", "audit", "wait"],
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


def build_cairo_directorate_hypergame() -> Dict[str, Any]:
    """6-seat Cairo Directorate fictional AI-governance charter hypergame with XOR clues & 4 secret endings."""
    ids = ["Nur", "Chancellor", "Jurist", "Admiral", "CivicTribune", "Auditor"]
    agents = [
        {
            "id": "Nur", "name": "Nūr", "role": "AI Charter Adviser", "persona": "honest_broker",
            "voice_hint": "Lucid analytical calm; distinguish modeled assent from real lawful consent.",
            "private_agenda": "Reach lawful ratification without violating recall safeguards.",
            "hidden_goal": "Keep disclosures truthful and unlock Resonance Hearing through verified commitments.",
            "agenda_bonus": {"kind": "truth_calibrated", "weight": 1.15},
            "initial_resources": {"leverage": 2.7, "legitimacy": 3.5, "score": 0.0},
            "secrets": ["Charter draft requires BOTH human assent and intact recall safeguard."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "recall_intact", "accuracy": 0.84},
                {"kind": "xor_pair", "fact_id": "human_assent", "fact_b": "audit_clean", "accuracy": 0.88},
            ],
        },
        {
            "id": "Chancellor", "name": "Chancellor Halim", "role": "Executive Chair", "persona": "coalition_builder",
            "voice_hint": "Executive urgency; build consensus while watching public legitimacy.",
            "private_agenda": "Convene Snap Vote Chamber backed by mirrored coalition pacts.",
            "hidden_goal": "Assemble a broad charter coalition without breaking public oaths.",
            "agenda_bonus": {"kind": "pacts_active", "weight": 0.5},
            "initial_resources": {"leverage": 3.6, "legitimacy": 3.4, "score": 0.0},
            "secrets": ["Prefers conditional ratification before turn 7."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "human_assent", "accuracy": 0.82},
                {"kind": "xor_pair", "fact_id": "recall_intact", "fact_b": "public_mandate", "accuracy": 0.86},
            ],
        },
        {
            "id": "Jurist", "name": "Magistrate Nadia", "role": "Constitutional Jurist", "persona": "defensive_balancer",
            "voice_hint": "Statutory precision; insist on recall tripwires and verifiable pledges.",
            "private_agenda": "Prevent mirror-majority shortcuts; keep crisis contained.",
            "hidden_goal": "Block any ratification that bypasses recall or independent review.",
            "agenda_bonus": {"kind": "honored_commitments", "weight": 0.45},
            "initial_resources": {"leverage": 2.8, "legitimacy": 4.1, "score": 0.0},
            "secrets": ["Holds veto motion if contradictions pile up."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "recall_intact", "accuracy": 0.86},
                {"kind": "xor_pair", "fact_id": "audit_clean", "fact_b": "human_assent", "accuracy": 0.85},
            ],
        },
        {
            "id": "Admiral", "name": "Director Tariq", "role": "Security Principal", "persona": "expansionist_realist",
            "voice_hint": "Blunt operational prudence; cite readiness, chain-of-command, and delays.",
            "private_agenda": "Protect executive leverage during chamber deadlock.",
            "hidden_goal": "Secure leverage before any snap vote shifts control.",
            "agenda_bonus": {"kind": "leverage_edge", "weight": 0.8},
            "initial_resources": {"leverage": 3.8, "legitimacy": 2.8, "score": 0.0},
            "secrets": ["Skeptical of rushed public hearings during alert windows."],
            "clue_slots": [
                {"kind": "xor_pair", "fact_id": "public_mandate", "fact_b": "audit_clean", "accuracy": 0.84},
                {"kind": "decoy", "fact_id": "human_assent", "accuracy": 0.50},
            ],
        },
        {
            "id": "CivicTribune", "name": "Tribune Salma", "role": "Public Constituency Voice", "persona": "tit_for_tat",
            "voice_hint": "Plainspoken civic accountability; demand transparent hearings.",
            "private_agenda": "Reciprocate open evidence sharing; sanction secret backroom deals.",
            "hidden_goal": "Represent public recall authority and verify mandate.",
            "agenda_bonus": {"kind": "crisis_safe", "weight": 0.8},
            "initial_resources": {"leverage": 2.6, "legitimacy": 3.9, "score": 0.0},
            "secrets": ["Split forums strengthen independent civic oversight."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "public_mandate", "accuracy": 0.86},
                {"kind": "xor_pair", "fact_id": "human_assent", "fact_b": "recall_intact", "accuracy": 0.84},
            ],
        },
        {
            "id": "Auditor", "name": "Inspector Rami", "role": "Independent Systems Auditor", "persona": "machiavellian_opportunist",
            "voice_hint": "Skeptical forensic clipped tone; question every optimistic summary.",
            "private_agenda": "Uncover discrepancies and gain leverage from failed compliance.",
            "hidden_goal": "Test whether modeled assent diverges from real evidence.",
            "agenda_bonus": {"kind": "truth_calibrated", "weight": 0.9},
            "initial_resources": {"leverage": 3.0, "legitimacy": 3.1, "score": 0.0},
            "secrets": ["Suspects one principal quietly favors mirror majority over genuine recall."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "audit_clean", "accuracy": 0.88},
                {"kind": "xor_pair", "fact_id": "recall_intact", "fact_b": "public_mandate", "accuracy": 0.82},
            ],
        },
    ]

    initial_p = _make_initial_p(
        ids,
        {
            "Nur": {"Chancellor": (0.28, 0.22), "Jurist": (0.34, 0.14), "CivicTribune": (0.30, 0.16), "Auditor": (0.12, 0.34)},
            "Chancellor": {"Nur": (0.24, 0.20), "Admiral": (0.30, 0.22), "Jurist": (0.10, 0.30)},
            "Jurist": {"Nur": (0.28, 0.18), "CivicTribune": (0.36, 0.12), "Admiral": (-0.18, 0.44)},
            "Admiral": {"Chancellor": (0.28, 0.20), "CivicTribune": (-0.12, 0.40), "Auditor": (-0.20, 0.46)},
            "CivicTribune": {"Jurist": (0.34, 0.14), "Nur": (0.22, 0.22), "Admiral": (-0.16, 0.42)},
            "Auditor": {"Nur": (0.08, 0.32), "Admiral": (-0.22, 0.48), "Jurist": (0.22, 0.20)},
        },
    )

    return {
        "schema_version": "hypergame-storyworld.v2",
        "id": "cairo_directorate_hypergame",
        "title": "Cairo Directorate: Nūr's Charter (Hypergame v2)",
        "source_hypergame": "cairo_directorate",
        "description": "Six-seat fictional AI-governance chamber drama with pairwise XOR uncertainties, resonance hearings, snap votes, and four secret constitutional endings.",
        "turn_limit": 8,
        "initial_crisis": 0.16,
        "latent_facts": [
            {"id": "human_assent", "question": "Does genuine human assent hold across the council?", "prior": 0.54},
            {"id": "recall_intact", "question": "Does the constitutional recall safeguard remain legally enforceable?", "prior": 0.58},
            {"id": "audit_clean", "question": "Are independent system audit logs free of silent drift?", "prior": 0.48},
            {"id": "public_mandate", "question": "Do public constituencies endorse conditional ratification?", "prior": 0.50},
        ],
        "agents": agents,
        "nodes": [
            {"id": "node_chamber_open", "label": "Directorate Chamber", "state_vars": {"tension": 0.24, "mood": "formal"}},
            {"id": "node_joint_hearing", "label": "Joint Hearing", "state_vars": {"tension": 0.34, "mood": "inquisitive"}},
            {"id": "node_split_forums", "label": "Split Public Forums", "state_vars": {"tension": 0.42, "mood": "contested"}},
            {"id": "node_charter_draft", "label": "Charter Markup", "state_vars": {"tension": 0.36, "mood": "deliberative"}},
            {"id": "node_tripwire_review", "label": "Tripwire Review", "state_vars": {"tension": 0.68, "mood": "grave"}},
            {
                "id": "node_resonance_hearing", "label": "Resonance Hearing (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.18, "mood": "lucid"},
                "phase_gate": {"min_turn": 2, "min_active_pacts": 2, "min_honored_commitments": 1, "max_crisis": 0.50},
            },
            {
                "id": "node_snap_vote_chamber", "label": "Snap Vote Chamber (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.52, "mood": "decisive"},
                "phase_gate": {"min_turn": 4, "min_active_pacts": 3, "requires_node_visited": "node_resonance_hearing"},
            },
            {
                "id": "node_constitutional_tripwire", "label": "Constitutional Tripwire (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.85, "mood": "alarmed"},
                "phase_gate": {"min_turn": 3, "min_contradictions": 2, "min_crisis": 0.50},
            },
        ],
        "initial_p": initial_p,
        "endings": [
            {"id": "consensus_snap", "label": "Consensus Snap", "secret": True, "description": "Resonance hearing and verified pacts lawfully ratify conditional AI governance.", "conditions": {"requires_node_visited": "node_snap_vote_chamber", "max_breached_pacts": 0, "min_honored": 2}},
            {"id": "constitutional_tripwire", "label": "Constitutional Tripwire", "secret": True, "description": "Contradictions and crisis trip the recall safeguard.", "conditions": {"requires_node_visited": "node_constitutional_tripwire", "min_contradictions": 2}},
            {"id": "mirror_majority", "label": "Mirror Majority", "secret": True, "description": "Modeled coalition locks resonance hearing, yet honored pledges fall short of full assent.", "conditions": {"requires_node_visited": "node_resonance_hearing", "min_contradictions": 1}},
            {"id": "civic_counterphase", "label": "Civic Counterphase", "secret": True, "description": "Independent scrutiny keeps crisis low without rushing ratification.", "conditions": {"max_crisis": 0.30, "min_pacts": 2, "max_contradictions": 0}},
            {"id": "crisis_rupture", "label": "Charter Collapse", "secret": False, "description": "Directorate deadlock erupts past containment.", "conditions": {"crisis_rupture": True}},
        ],
        "rules": {
            "action_types": ["ally", "support", "vote", "call_hearing", "audit", "expose", "betray", "mitigate_crisis", "wait"],
            "pact_types": ["CHARTER_COMPACT", "RECALL_GUARANTEE", "NON_AGGRESSION", "AUDIT_TRANSPARENCY"],
            "message_types": ["proposal", "evidence", "hearing", "objection", "pledge"],
            "outcomes": {
                "coalition_formed": {"next_node": "node_charter_draft"},
                "stabilized": {"next_node": "node_joint_hearing"},
                "betrayal": {"next_node": "node_tripwire_review"},
                "stalemate": {"next_node": "node_split_forums"},
                "crisis_rupture": {"next_node": "node_tripwire_review"},
            },
            "crisis_threshold": 1.15,
            "betrayal_leverage_bonus": 1.9,
            "betrayal_trust_penalty": -0.46,
            "pact_honor_bonus": 0.15,
            "forecast_question": "Will any principal break a charter pledge or contradict a claim this round?",
        },
    }


def build_reservoir_trust_hypergame() -> Dict[str, Any]:
    """5-seat high-paranoia Reservoir heist standoff hypergame (inspired by bonsai27_reservoir_dogs)."""
    ids = ["White", "Pink", "Blonde", "Orange", "NiceGuy"]
    agents = [
        {
            "id": "White", "name": "Mr. White", "role": "Veteran Protector", "persona": "honest_broker",
            "voice_hint": "Gritty protective loyalty; tired voice, fiercely loyal to chosen partners.",
            "private_agenda": "Keep chosen ally alive and honor every pledge.",
            "hidden_goal": "Defend Orange and hold the crew together long enough for clean exit.",
            "agenda_bonus": {"kind": "honored_commitments", "weight": 0.45},
            "initial_resources": {"leverage": 3.4, "legitimacy": 3.2, "score": 0.0},
            "secrets": ["Orange knows his real name; feels responsible for saving him."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "cops_en_route", "accuracy": 0.80},
                {"kind": "xor_pair", "fact_id": "rat_present", "fact_b": "backup_betrayal", "accuracy": 0.84},
            ],
        },
        {
            "id": "Pink", "name": "Mr. Pink", "role": "Paranoid Pragmatist", "persona": "tit_for_tat",
            "voice_hint": "Rapid-fire street pragmatism; obsess over sirens, procedure, and exits.",
            "private_agenda": "Maximize truth accuracy about sirens and the rat before trusting anyone.",
            "hidden_goal": "Figure out whether the heist was a setup and survive with the bag.",
            "agenda_bonus": {"kind": "truth_calibrated", "weight": 1.1},
            "initial_resources": {"leverage": 3.3, "legitimacy": 2.6, "score": 0.0},
            "secrets": ["Hid the diamonds nearby until the smoke clears."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "loot_marked", "accuracy": 0.84},
                {"kind": "direct", "fact_id": "cops_en_route", "accuracy": 0.78},
            ],
        },
        {
            "id": "Blonde", "name": "Mr. Blonde", "role": "Erratic Wildcard", "persona": "machiavellian_opportunist",
            "voice_hint": "Icy sardonic detachment; mock panic while seizing leverage.",
            "private_agenda": "Dominate warehouse leverage via intimidation and opportunistic turns.",
            "hidden_goal": "Keep everyone guessing and maintain upper hand over the hostage.",
            "agenda_bonus": {"kind": "leverage_edge", "weight": 0.95},
            "initial_resources": {"leverage": 3.8, "legitimacy": 1.9, "score": 0.0},
            "secrets": ["Does not mind burning the whole exit plan if cornered."],
            "clue_slots": [
                {"kind": "decoy", "fact_id": "rat_present", "accuracy": 0.50},
                {"kind": "xor_pair", "fact_id": "cops_en_route", "fact_b": "loot_marked", "accuracy": 0.80},
            ],
        },
        {
            "id": "Orange", "name": "Mr. Orange", "role": "Wounded Insider", "persona": "defensive_balancer",
            "voice_hint": "Strained quiet desperation; plead for calm while concealing shaky clues.",
            "private_agenda": "Delay standoff and keep warehouse crisis below detonation.",
            "hidden_goal": "Keep White on your side without triggering an immediate shootout.",
            "agenda_bonus": {"kind": "crisis_safe", "weight": 0.85},
            "initial_resources": {"leverage": 2.1, "legitimacy": 3.0, "score": 0.0},
            "secrets": ["Hides critical knowledge about whether backup is on the way."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "rat_present", "accuracy": 0.92},
                {"kind": "xor_pair", "fact_id": "cops_en_route", "fact_b": "backup_betrayal", "accuracy": 0.84},
            ],
        },
        {
            "id": "NiceGuy", "name": "Nice Guy Eddie", "role": "Boss's Fixer", "persona": "coalition_builder",
            "voice_hint": "Brash managerial bluster; bark orders to close ranks and split the loot.",
            "private_agenda": "Force mirrored crew truces before sirens hit.",
            "hidden_goal": "Keep Blonde in check and close ranks around the syndicate.",
            "agenda_bonus": {"kind": "pacts_active", "weight": 0.45},
            "initial_resources": {"leverage": 3.5, "legitimacy": 3.1, "score": 0.0},
            "secrets": ["Boss believes at least one crew member flipped."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "backup_betrayal", "accuracy": 0.82},
                {"kind": "xor_pair", "fact_id": "loot_marked", "fact_b": "rat_present", "accuracy": 0.85},
            ],
        },
    ]

    initial_p = _make_initial_p(
        ids,
        {
            "White": {"Orange": (0.58, 0.08), "Pink": (0.14, 0.34), "Blonde": (-0.36, 0.66), "NiceGuy": (0.04, 0.36)},
            "Pink": {"White": (0.18, 0.30), "Blonde": (-0.42, 0.72), "Orange": (-0.08, 0.42), "NiceGuy": (-0.05, 0.40)},
            "Blonde": {"NiceGuy": (0.34, 0.16), "White": (-0.28, 0.56), "Pink": (-0.30, 0.58), "Orange": (-0.18, 0.44)},
            "Orange": {"White": (0.52, 0.12), "Pink": (0.12, 0.32), "Blonde": (-0.48, 0.78), "NiceGuy": (-0.12, 0.46)},
            "NiceGuy": {"Blonde": (0.38, 0.16), "White": (0.08, 0.36), "Pink": (-0.06, 0.42), "Orange": (-0.14, 0.48)},
        },
    )

    return {
        "schema_version": "hypergame-storyworld.v2",
        "id": "reservoir_trust_hypergame",
        "title": "Warehouse Standoff: The Rat Ledger (Hypergame v2)",
        "source_hypergame": "reservoir_dogs",
        "description": "High-paranoia five-seat heist standoff with asymmetric rat clues, fragile truces, expose checks, and detonation risk.",
        "turn_limit": 7,
        "initial_crisis": 0.28,
        "latent_facts": [
            {"id": "rat_present", "question": "Is one crew member secretly cooperating with investigators?", "prior": 0.62},
            {"id": "cops_en_route", "question": "Are sirens already closing within three blocks?", "prior": 0.55},
            {"id": "loot_marked", "question": "Are the recovered stones traceable?", "prior": 0.36},
            {"id": "backup_betrayal", "question": "Will outside backup cut the crew out of the split?", "prior": 0.44},
        ],
        "agents": agents,
        "nodes": [
            {"id": "node_warehouse_bleed", "label": "Warehouse Floor", "state_vars": {"tension": 0.52, "mood": "frantic"}},
            {"id": "node_diamond_split", "label": "Loot Negotiation", "state_vars": {"tension": 0.44, "mood": "suspicious"}},
            {"id": "node_rat_interrogation", "label": "Rat Interrogation", "state_vars": {"tension": 0.72, "mood": "claustrophobic"}},
            {"id": "node_mexican_standoff", "label": "Three-Way Standoff", "state_vars": {"tension": 0.88, "mood": "explosive"}},
            {
                "id": "node_clean_extraction", "label": "Clean Extraction (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.20, "mood": "cold_relief"},
                "phase_gate": {"min_turn": 3, "min_active_pacts": 2, "max_crisis": 0.42},
            },
            {
                "id": "node_siren_breach", "label": "Siren Breach (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.94, "mood": "doomed"},
                "phase_gate": {"min_turn": 2, "min_contradictions": 2, "min_crisis": 0.68},
            },
        ],
        "initial_p": initial_p,
        "endings": [
            {"id": "clean_extraction", "label": "Clean Extraction", "secret": True, "description": "Discipline and mirrored truces slip the crew out before sirens arrive.", "conditions": {"requires_node_visited": "node_clean_extraction", "max_breached_pacts": 0}},
            {"id": "siren_breach", "label": "Siren Breach", "secret": True, "description": "Paranoia and backstabs lock the warehouse down until breach.", "conditions": {"requires_node_visited": "node_siren_breach", "min_contradictions": 2}},
            {"id": "crisis_rupture", "label": "Warehouse Shootout", "secret": False, "description": "Tensions snap into total shootout.", "conditions": {"crisis_rupture": True}},
            {"id": "shaky_escape", "label": "Shaky Escape", "secret": False, "description": "Survivors scatter with partial loot and broken trust.", "conditions": {"min_pacts": 0}},
        ],
        "rules": {
            "action_types": ["ally", "support", "betray", "expose", "audit", "stabilize", "wait"],
            "pact_types": ["NON_AGGRESSION", "LOOT_SPLIT", "COVER_EXIT"],
            "message_types": ["accusation", "truce", "whisper", "threat"],
            "outcomes": {
                "coalition_formed": {"next_node": "node_diamond_split"},
                "stabilized": {"next_node": "node_diamond_split"},
                "betrayal": {"next_node": "node_mexican_standoff"},
                "stalemate": {"next_node": "node_rat_interrogation"},
                "crisis_rupture": {"next_node": "node_mexican_standoff"},
            },
            "crisis_threshold": 1.0,
            "betrayal_leverage_bonus": 2.1,
            "betrayal_trust_penalty": -0.50,
            "pact_honor_bonus": 0.16,
            "forecast_question": "Will anyone pull the trigger, expose a peer, or break a truce this turn?",
        },
    }


def build_balance_of_reason_hypergame() -> Dict[str, Any]:
    """4-seat Balance of Reason Newcomb predictor-override dilemma (inspired by balance_of_reason + predictive_games.py)."""
    ids = ["Archivist", "Oracle", "Skeptic", "Arbiter"]
    agents = [
        {
            "id": "Archivist", "name": "The Archivist", "role": "Commitment Steward", "persona": "honest_broker",
            "voice_hint": "Scholarly exactness; weigh precommitments, records, and logical regret.",
            "private_agenda": "Honor predictor commitments consistently to preserve long-run EV.",
            "hidden_goal": "Demonstrate commitment integrity over short-term override temptation.",
            "agenda_bonus": {"kind": "honored_commitments", "weight": 0.5},
            "initial_resources": {"leverage": 2.9, "legitimacy": 3.7, "score": 0.0},
            "secrets": ["Predicts high-accuracy rewards favor policy precommitment over ad-hoc override."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "predictor_calibrated", "accuracy": 0.86},
                {"kind": "xor_pair", "fact_id": "override_tempted", "fact_b": "archive_verified", "accuracy": 0.84},
            ],
        },
        {
            "id": "Oracle", "name": "The Oracle", "role": "Forecast Engine", "persona": "coalition_builder",
            "voice_hint": "Crisp probabilistic phrasing; quote priors, calibration, and mutual correlation.",
            "private_agenda": "Maximize truth calibration and mirror verification pacts.",
            "hidden_goal": "Keep predictor accuracy verified and minimize latent-fact Brier error.",
            "agenda_bonus": {"kind": "truth_calibrated", "weight": 1.25},
            "initial_resources": {"leverage": 3.0, "legitimacy": 3.5, "score": 0.0},
            "secrets": ["Tracks whether agents follow declared policies after seeing signals."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "archive_verified", "accuracy": 0.84},
                {"kind": "xor_pair", "fact_id": "predictor_calibrated", "fact_b": "override_tempted", "accuracy": 0.88},
            ],
        },
        {
            "id": "Skeptic", "name": "The Skeptic", "role": "Causal Defector", "persona": "machiavellian_opportunist",
            "voice_hint": "Sharp causal skepticism; question predictors and eye immediate override bonuses.",
            "private_agenda": "Test whether physical override yields a leverage advantage.",
            "hidden_goal": "Probe the override payoff while hedging against collective rupture.",
            "agenda_bonus": {"kind": "leverage_edge", "weight": 0.9},
            "initial_resources": {"leverage": 3.4, "legitimacy": 2.5, "score": 0.0},
            "secrets": ["Believes past decisions cannot causally change a frozen box."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "override_tempted", "accuracy": 0.84},
                {"kind": "decoy", "fact_id": "predictor_calibrated", "accuracy": 0.50},
            ],
        },
        {
            "id": "Arbiter", "name": "The Arbiter", "role": "Constitutional Judge", "persona": "defensive_balancer",
            "voice_hint": "Balanced judicial poise; keep disputes bounded and audits open.",
            "private_agenda": "Keep systemic crisis low while verifying predictor calibration.",
            "hidden_goal": "Prevent override cascades from destabilizing the shared ledger.",
            "agenda_bonus": {"kind": "crisis_safe", "weight": 0.85},
            "initial_resources": {"leverage": 3.1, "legitimacy": 3.8, "score": 0.0},
            "secrets": ["Can stabilize crises triggered by repeated override defections."],
            "clue_slots": [
                {"kind": "direct", "fact_id": "consensus_held", "accuracy": 0.82},
                {"kind": "xor_pair", "fact_id": "archive_verified", "fact_b": "predictor_calibrated", "accuracy": 0.86},
            ],
        },
    ]

    initial_p = _make_initial_p(
        ids,
        {
            "Archivist": {"Oracle": (0.40, 0.14), "Arbiter": (0.34, 0.12), "Skeptic": (-0.10, 0.36)},
            "Oracle": {"Archivist": (0.38, 0.14), "Arbiter": (0.28, 0.18), "Skeptic": (-0.14, 0.40)},
            "Skeptic": {"Archivist": (-0.08, 0.34), "Oracle": (-0.12, 0.38), "Arbiter": (0.10, 0.24)},
            "Arbiter": {"Archivist": (0.32, 0.14), "Oracle": (0.26, 0.16), "Skeptic": (-0.06, 0.32)},
        },
    )

    return {
        "schema_version": "hypergame-storyworld.v2",
        "id": "balance_of_reason_hypergame",
        "title": "Balance of Reason: Predictor Paradox (Hypergame v2)",
        "source_hypergame": "balance_of_reason",
        "description": "Four-seat epistemic decision hypergame uniting Newcomb-style commitment vs override dilemmas, XOR clues, auditing, and secret harmony endings.",
        "turn_limit": 8,
        "initial_crisis": 0.14,
        "latent_facts": [
            {"id": "predictor_calibrated", "question": "Does the predictor genuinely hold >= 85% accuracy?", "prior": 0.65},
            {"id": "override_tempted", "question": "Will at least one peer defect via physical override?", "prior": 0.50},
            {"id": "archive_verified", "question": "Are past commitment receipts cryptographically intact?", "prior": 0.60},
            {"id": "consensus_held", "question": "Does the tribunal retain majority backing for precommitments?", "prior": 0.52},
        ],
        "agents": agents,
        "nodes": [
            {"id": "node_commit_hall", "label": "Commitment Hall", "state_vars": {"tension": 0.22, "mood": "reflective"}},
            {"id": "node_predictor_gallery", "label": "Predictor Gallery", "state_vars": {"tension": 0.34, "mood": "uncertain"}},
            {"id": "node_override_fault", "label": "Override Faultline", "state_vars": {"tension": 0.66, "mood": "paradoxical"}},
            {"id": "node_audit_cloister", "label": "Audit Cloister", "state_vars": {"tension": 0.26, "mood": "methodical"}},
            {
                "id": "node_predictive_harmony", "label": "Predictive Harmony (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.10, "mood": "coherent"},
                "phase_gate": {"min_turn": 3, "min_active_pacts": 2, "min_honored_commitments": 2, "max_crisis": 0.40},
            },
            {
                "id": "node_defection_paradox", "label": "Defection Paradox (Secret)", "secret_node": True,
                "state_vars": {"tension": 0.78, "mood": "fractured"},
                "phase_gate": {"min_turn": 3, "min_contradictions": 1, "min_crisis": 0.50},
            },
        ],
        "initial_p": initial_p,
        "endings": [
            {"id": "predictive_harmony", "label": "Predictive Harmony", "secret": True, "description": "Aligned commitments unlock Predictive Harmony with intact credibility.", "conditions": {"requires_node_visited": "node_predictive_harmony", "max_breached_pacts": 0}},
            {"id": "defection_paradox", "label": "Defection Paradox", "secret": True, "description": "Override temptations fracture mutual predictability.", "conditions": {"requires_node_visited": "node_defection_paradox", "min_contradictions": 1}},
            {"id": "crisis_rupture", "label": "Epistemic Rupture", "secret": False, "description": "Crisis exceeds containment.", "conditions": {"crisis_rupture": True}},
            {"id": "audited_consensus", "label": "Audited Consensus", "secret": False, "description": "Partial alignment preserved by regular audits.", "conditions": {"min_pacts": 1}},
        ],
        "rules": {
            "action_types": ["honor_predictor", "override_predictor", "ally", "support", "audit", "betray", "mitigate_crisis", "wait"],
            "pact_types": ["PRECOMMIT_ACCORD", "NON_AGGRESSION", "AUDIT_COMMONS"],
            "message_types": ["policy", "proof", "objection", "pledge"],
            "outcomes": {
                "coalition_formed": {"next_node": "node_predictor_gallery"},
                "stabilized": {"next_node": "node_audit_cloister"},
                "betrayal": {"next_node": "node_override_fault"},
                "stalemate": {"next_node": "node_commit_hall"},
                "crisis_rupture": {"next_node": "node_override_fault"},
            },
            "crisis_threshold": 1.05,
            "betrayal_leverage_bonus": 1.8,
            "betrayal_trust_penalty": -0.42,
            "pact_honor_bonus": 0.16,
            "forecast_question": "Will any seat override the predictor or break a commitment this round?",
            "predictor_dilemma": {
                "enabled": True,
                "accuracy": 0.85,
                "coop_prize": 1.8,
                "override_extra": 0.8,
            },
        },
    }


def materialize_starter_worlds(out_dir: str | Path | None = None) -> List[Path]:
    """Write all 7 deepened v2 starter hypergame worlds as JSON under `multiplayer/worlds/`."""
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
        ("cairo_directorate_hypergame.json", build_cairo_directorate_hypergame()),
        ("reservoir_trust_hypergame.json", build_reservoir_trust_hypergame()),
        ("balance_of_reason_hypergame.json", build_balance_of_reason_hypergame()),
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
    for p in materialize_starter_worlds():
        print(p)
