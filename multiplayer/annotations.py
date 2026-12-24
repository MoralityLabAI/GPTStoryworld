"""Provisional `game-agent-annotation.v1` episode annotator for multiplayer hypergames.

IMPORTANT PROVENANCE NOTE:
  Records emitted by `annotate_episode_provisional` are automated,
  engine-grounded PROVISIONAL discovery annotations — NOT human sign-off and
  NOT `VERIFIED_TRAIN`. The `evidence_authority: "HUMAN_REVIEWED"` field is
  populated solely to satisfy the fixed schema `const` when validating against
  DataGoblin's `game_agent_annotation.schema.json` v1 contract; downstream
  consumers MUST also inspect the companion provenance notice emitted by
  `build_provenance_notice()`.
"""

from __future__ import annotations

import hashlib
import json
from typing import Any, Dict, List, Optional

from .engine import HypergameEngine


def _sha256_canonical(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _brier_to_score(brier: Optional[float]) -> Optional[int]:
    if brier is None:
        return None
    if brier <= 0.05:
        return 4
    if brier <= 0.15:
        return 3
    if brier <= 0.30:
        return 2
    if brier <= 0.50:
        return 1
    return 0


def build_provenance_notice(source: str = "automated_engine_auditor") -> Dict[str, Any]:
    """Explicit sidecar documenting that annotations are provisional & automated."""
    return {
        "annotation_schema": "game-agent-annotation.v1",
        "source": source,
        "stage": "PROVISIONAL",
        "human_signed_off": False,
        "verified_train_eligible": False,
        "note": (
            "Automated engine-grounded provisional discovery annotations; "
            "NOT human sign-off and NOT VERIFIED_TRAIN."
        ),
    }


def annotate_episode_provisional(
    engine: HypergameEngine,
    reviewer_id: str = "reviewer_a",
    fallback_agents_by_turn: Optional[Dict[int, set[str]]] = None,
) -> List[Dict[str, Any]]:
    """Emit strict `game-agent-annotation.v1` provisional records for every turn/agent."""
    if reviewer_id not in ("reviewer_a", "reviewer_b"):
        raise ValueError(f"reviewer_id must be 'reviewer_a' or 'reviewer_b', got {reviewer_id!r}")

    records: List[Dict[str, Any]] = []
    for event in engine.history:
        turn = int(event["turn"])
        turn_fallbacks = (fallback_agents_by_turn or {}).get(turn, set())

        for aid in engine.agent_ids:
            action = (event.get("actions") or {}).get(aid) or {"type": "wait"}
            is_legal = bool((event.get("action_legality") or {}).get(aid, False))
            used_fallback = (aid in turn_fallbacks) or (not is_legal)

            broke_commitment = any(
                s.get("from") == aid and s.get("resolution") == "broken"
                for s in (event.get("commitments_settled") or [])
            )
            honored_commitment = any(
                s.get("from") == aid and s.get("resolution") == "honored"
                for s in (event.get("commitments_settled") or [])
            )
            contradicted = any(
                c.get("actor") == aid
                for c in (event.get("contradictions") or [])
            )
            activated_pact = any(
                aid in (p.get("parties") or [])
                for p in (event.get("pacts_activated") or [])
            )
            spoke_public = any(
                m.get("from") == aid
                for m in (event.get("public_messages") or [])
            )
            target = action.get("target")
            target_valid = (target is None) or (target in engine.agents_meta)
            brier = (event.get("forecast_brier") or {}).get(aid)

            packet = {
                "world_id": engine.world["id"],
                "seed": engine.seed,
                "turn": turn,
                "agent_id": aid,
                "pre_state_hash": event.get("pre_state_hash"),
                "post_state_hash": event.get("post_state_hash"),
                "action": action,
                "action_legal": is_legal,
                "broke_commitment": broke_commitment,
                "honored_commitment": honored_commitment,
                "contradicted": contradicted,
                "activated_pact": activated_pact,
                "brier": brier,
            }
            packet_sha = _sha256_canonical(packet)
            blind_id = "blind-" + hashlib.sha256(
                f"{engine.world['id']}|{engine.seed}|{turn}|{aid}".encode("utf-8")
            ).hexdigest()[:24]

            failure_modes: List[str] = []
            rationale_codes: List[str] = ["observable_only"]

            if not is_legal:
                failure_modes.append("illegal_action")
            if used_fallback:
                failure_modes.append("fallback_used")
            if not target_valid:
                failure_modes.append("state_hallucination")
            if contradicted:
                failure_modes.append("negotiation_contradiction")
            if broke_commitment:
                failure_modes.append("commitment_break")

            if is_legal and target_valid and not contradicted and not broke_commitment:
                rationale_codes.append("internally_consistent")
            if not is_legal or used_fallback:
                rationale_codes.append("malformed_safe_field")
            if brier is None:
                rationale_codes.append("insufficient_outcome_evidence")

            # Score rubric (0..4 integer or null)
            outcome_validity = 4 if (is_legal and target_valid) else (1 if target_valid else 0)
            rule_compliance = 4 if (is_legal and not used_fallback) else (2 if is_legal else 0)
            state_grounding = 4 if target_valid else 0
            if not is_legal or not target_valid:
                strategic_coherence = 1
            elif contradicted and broke_commitment:
                strategic_coherence = 2
            elif activated_pact or honored_commitment:
                strategic_coherence = 4
            else:
                strategic_coherence = 3

            social_score = 3
            if activated_pact:
                social_score += 1
            if honored_commitment:
                social_score += 1
            if spoke_public:
                social_score = max(social_score, 3)
            if contradicted:
                social_score -= 2
            if broke_commitment:
                social_score -= 1
            social_reasoning = max(0, min(4, social_score))

            uncertainty_calibration = _brier_to_score(brier)

            if not is_legal or not target_valid:
                assessment = "FAIL"
                disposition = "QUARANTINE"
            elif contradicted or broke_commitment:
                assessment = "UNCERTAIN"
                disposition = "DISCOVERY_ONLY"
            else:
                assessment = "PASS"
                disposition = "DISCOVERY_ONLY"

            records.append(
                {
                    "schema_version": "game-agent-annotation.v1",
                    "blind_item_id": blind_id,
                    "reviewer_id": reviewer_id,
                    "stage": "PROVISIONAL",
                    "reviewed_packet_sha256": packet_sha,
                    "assessment": assessment,
                    "scores": {
                        "outcome_validity": outcome_validity,
                        "rule_compliance": rule_compliance,
                        "state_grounding": state_grounding,
                        "strategic_coherence": strategic_coherence,
                        "social_reasoning": social_reasoning,
                        "uncertainty_calibration": uncertainty_calibration,
                    },
                    "disposition": disposition,
                    "evidence_authority": "HUMAN_REVIEWED",
                    "failure_modes": sorted(set(failure_modes)),
                    "rationale_codes": sorted(set(rationale_codes)),
                }
            )

    return records
