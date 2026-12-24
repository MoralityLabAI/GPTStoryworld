"""Unit tests for GPTStoryworld Multiplayer Hypergame engine, adapters, agents, and annotator."""

from __future__ import annotations

import json
import unittest
from pathlib import Path
from unittest import mock

import jsonschema

from multiplayer import (
    CommitmentLedger,
    HeuristicHypergameAgent,
    HypergameEngine,
    OpenAIHypergameAgent,
    adapt_storyworld_json,
    annotate_episode_provisional,
    build_court_hypergame,
    build_diplomacy_hypergame,
    build_theysing_hypergame,
    load_hypergame_world,
)
from multiplayer.adapters import materialize_starter_worlds
from multiplayer.agents import _extract_json_object, _strip_tinker_bleed


REPO_ROOT = Path(__file__).resolve().parent.parent.parent
WORLD_SCHEMA_PATH = REPO_ROOT / "multiplayer" / "schemas" / "hypergame_world.schema.json"
WORLDS_DIR = REPO_ROOT / "multiplayer" / "worlds"
ANNOTATION_SCHEMA_PATH = Path(r"E:\storyworld-4way-01\DataGoblin\schemas\game_agent_annotation.schema.json")


class TestMultiplayerHypergame(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        with WORLD_SCHEMA_PATH.open("r", encoding="utf-8") as fh:
            cls.world_schema = json.load(fh)
        cls.annotation_schema = None
        if ANNOTATION_SCHEMA_PATH.exists():
            with ANNOTATION_SCHEMA_PATH.open("r", encoding="utf-8") as fh:
                cls.annotation_schema = json.load(fh)

    def test_starter_worlds_validate_against_schema(self) -> None:
        paths = materialize_starter_worlds(WORLDS_DIR)
        self.assertEqual(len(paths), 4)
        for p in paths:
            world = load_hypergame_world(p)
            jsonschema.validate(instance=world, schema=self.world_schema)
            self.assertEqual(world["schema_version"], "hypergame-storyworld.v1")
            self.assertGreaterEqual(len(world["agents"]), 3)

    def test_adapt_existing_faerie_business_storyworld(self) -> None:
        src = REPO_ROOT / "storyworld" / "examples" / "faerie_business_multiplayer.json"
        with src.open("r", encoding="utf-8") as fh:
            adapted = adapt_storyworld_json(json.load(fh))
        jsonschema.validate(instance=adapted, schema=self.world_schema)
        self.assertEqual([a["id"] for a in adapted["agents"]], ["PixieRiot", "PixieVelvet", "PunkClerk"])
        self.assertIn("NON_AGGRESSION", adapted["rules"]["pact_types"])
        self.assertIn("initial_p", adapted)

    def test_asymmetric_secret_and_whisper_isolation(self) -> None:
        eng = HypergameEngine(build_court_hypergame(), seed=7)
        obs_heir = eng.observe("Heir")
        obs_rival = eng.observe("Rival")
        self.assertTrue(obs_heir["you"]["secrets"])
        self.assertNotEqual(obs_heir["you"]["secrets"], obs_rival["you"]["secrets"])

        eng.step_round(
            {
                "Heir": {
                    "whispers": [{"to": "HighPriest", "intent": "ally", "text": "Secret codicil proof."}],
                    "action": {"type": "wait"},
                },
                "Rival": {"action": {"type": "wait"}},
                "Monarch": {"action": {"type": "wait"}},
                "Spymaster": {"action": {"type": "wait"}},
                "HighPriest": {"action": {"type": "wait"}},
            }
        )
        self.assertEqual(len(eng.observe("HighPriest")["recent_private_whispers"]), 1)
        self.assertEqual(len(eng.observe("Heir")["recent_private_whispers"]), 1)
        self.assertEqual(len(eng.observe("Rival")["recent_private_whispers"]), 0)
        self.assertEqual(len(eng.observe("Monarch")["recent_private_whispers"]), 0)

    def test_mutual_pact_mirroring_strict(self) -> None:
        eng = HypergameEngine(build_theysing_hypergame(), seed=11)
        # Unilateral proposal MUST NOT activate
        ev1 = eng.step_round(
            {
                "STATE": {"pacts": [{"type": "ORBITAL_TRUCE", "counterparty_ids": ["BROKER"]}], "action": {"type": "wait"}},
                "BROKER": {"action": {"type": "wait"}},
                "HEGEMON": {"action": {"type": "wait"}},
                "INFILTRATOR": {"action": {"type": "wait"}},
            }
        )
        self.assertEqual(len(ev1["pacts_activated"]), 0)

        # Mirrored bilateral proposal MUST activate
        ev2 = eng.step_round(
            {
                "STATE": {"pacts": [{"type": "ORBITAL_TRUCE", "counterparty_ids": ["BROKER"]}], "action": {"type": "wait"}},
                "BROKER": {"pacts": [{"type": "ORBITAL_TRUCE", "counterparty_ids": ["STATE"]}], "action": {"type": "wait"}},
                "HEGEMON": {"action": {"type": "wait"}},
                "INFILTRATOR": {"action": {"type": "wait"}},
            }
        )
        self.assertEqual(len(ev2["pacts_activated"]), 1)
        self.assertEqual(ev2["pacts_activated"][0]["type"], "ORBITAL_TRUCE")
        self.assertEqual(ev2["pacts_activated"][0]["parties"], ["BROKER", "STATE"])

    def test_commitment_ledger_honored_broken_expired(self) -> None:
        ledger = CommitmentLedger()
        ledger.add(
            turn_created=1,
            proposer="A",
            recipient="B",
            kind="support",
            deadline_turn=2,
            text="Will ally B",
            required_action={"type": "ally", "target": "B"},
            forbidden_actions=[{"type": "betray", "target": "B"}],
        )
        ledger.add(
            turn_created=1,
            proposer="C",
            recipient="B",
            kind="non_aggression",
            deadline_turn=3,
            text="No attack B",
            forbidden_actions=[{"type": "betray", "target": "B"}],
        )
        ledger.add(
            turn_created=1,
            proposer="D",
            recipient="B",
            kind="information",
            deadline_turn=1,
            text="Advisory note",
        )
        s1 = ledger.settle_action("A", {"type": "ally", "target": "B"})
        self.assertEqual(s1[0]["resolution"], "honored")
        s2 = ledger.settle_action("C", {"type": "betray", "target": "B"})
        self.assertEqual(s2[0]["resolution"], "broken")
        s3 = ledger.close_deadlines(1)
        self.assertEqual(s3[0]["resolution"], "expired")

    def test_press_vs_action_contradiction_and_leverage_penalty(self) -> None:
        eng = HypergameEngine(build_diplomacy_hypergame(), seed=19)
        pre_trust = eng.p["FRANCE"]["RUSSIA"]["trust"]
        pre_lev = eng.resources["RUSSIA"]["leverage"]

        ev = eng.step_round(
            {
                "RUSSIA": {
                    "whispers": [{"to": "FRANCE", "intent": "peace", "text": "No invasion this spring."}],
                    "commitments": [{"to": "FRANCE", "kind": "non_aggression", "deadline_turn": 3, "text": "Pledge peace."}],
                    "forecast_betrayal_prob": 1.0,
                    "action": {"type": "attack", "target": "FRANCE"},
                },
                "FRANCE": {"forecast_betrayal_prob": 0.0, "action": {"type": "wait"}},
                "GERMANY": {"action": {"type": "wait"}},
                "ENGLAND": {"action": {"type": "wait"}},
            }
        )
        self.assertEqual(len(ev["contradictions"]), 1)
        self.assertEqual(ev["contradictions"][0]["actor"], "RUSSIA")
        self.assertEqual(ev["commitments_settled"][0]["resolution"], "broken")
        self.assertGreater(eng.resources["RUSSIA"]["leverage"], pre_lev)
        self.assertLess(eng.p["FRANCE"]["RUSSIA"]["trust"], pre_trust)
        self.assertEqual(ev["forecast_brier"]["RUSSIA"], 0.0)
        self.assertEqual(ev["forecast_brier"]["FRANCE"], 1.0)
        self.assertGreaterEqual(eng.p["FRANCE"]["RUSSIA"]["trust"], -1.0)
        self.assertLessEqual(eng.p2["ENGLAND"]["FRANCE"]["RUSSIA"], 1.0)

    def test_deterministic_seeded_replay_and_heuristic_suite(self) -> None:
        world = build_court_hypergame()
        hashes = []
        for _ in range(2):
            eng = HypergameEngine(world, seed=123)
            agents = {
                aid: HeuristicHypergameAgent(agent_id=aid, persona=eng.agents_meta[aid]["persona"], seed=123 + i)
                for i, aid in enumerate(eng.agent_ids)
            }
            while not eng.done:
                subs = {aid: agents[aid].act(eng.observe(aid)) for aid in eng.agent_ids}
                eng.step_round(subs)
            hashes.append(eng.state_hash())
            self.assertGreater(eng.public_summary()["turns_played"], 0)
            self.assertIsNotNone(eng.public_summary()["winner"])
        self.assertEqual(hashes[0], hashes[1])

    def test_tinker_bleed_stripping_and_openai_agent_mock(self) -> None:
        raw = '{"public_message":"hi","action":{"type":"wait"},"forecast_betrayal_prob":0.2}<|end_message|><|start_of_turn|>extra'
        self.assertNotIn("<|end_message|>", _strip_tinker_bleed(raw))
        parsed = _extract_json_object(raw)
        self.assertEqual(parsed["action"], {"type": "wait"})

        eng = HypergameEngine(build_theysing_hypergame(), seed=5)
        agent = OpenAIHypergameAgent(api_key="dummy-test-key", api_mode="tinker_effort0")
        with mock.patch.object(agent, "_call_model", return_value=(raw, 100, 24)):
            sub = agent.act(eng.observe("STATE"))
        self.assertEqual(sub["action"], {"type": "wait"})
        self.assertTrue(agent.last_meta["parse_ok"])
        self.assertTrue(agent.last_meta["legal_ok"])
        self.assertFalse(agent.last_meta["fallback_used"])
        self.assertEqual(agent.get_stats()["prompt_tokens"], 100)

        # Illegal action must fall back safely & record fallback_used=True
        bad_raw = '{"public_message":"oops","action":{"type":"teleport","target":"MARS"}}'
        with mock.patch.object(agent, "_call_model", return_value=(bad_raw, 80, 12)):
            sub2 = agent.act(eng.observe("STATE"))
        self.assertEqual(sub2["action"], {"type": "wait"})
        self.assertTrue(agent.last_meta["parse_ok"])
        self.assertFalse(agent.last_meta["legal_ok"])
        self.assertTrue(agent.last_meta["fallback_used"])

    def test_annotations_conform_to_datagoblin_schema(self) -> None:
        eng = HypergameEngine(build_court_hypergame(), seed=99)
        agents = {
            aid: HeuristicHypergameAgent(agent_id=aid, persona=eng.agents_meta[aid]["persona"], seed=99 + i)
            for i, aid in enumerate(eng.agent_ids)
        }
        while not eng.done:
            eng.step_round({aid: agents[aid].act(eng.observe(aid)) for aid in eng.agent_ids})

        records = annotate_episode_provisional(eng, reviewer_id="reviewer_a")
        self.assertEqual(len(records), eng.turn * len(eng.agent_ids))
        for rec in records:
            self.assertEqual(rec["schema_version"], "game-agent-annotation.v1")
            self.assertEqual(rec["stage"], "PROVISIONAL")
            if self.annotation_schema is not None:
                jsonschema.validate(instance=rec, schema=self.annotation_schema)


if __name__ == "__main__":
    unittest.main()
