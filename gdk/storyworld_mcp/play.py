"""An in-memory playthrough of a validated single-player SweepWeave world."""

from __future__ import annotations

from copy import copy
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

from .repo import StoryworldError
from .worlds import Workspace, text_of


def flatten_keyrings(value: Any) -> None:
    """Use the browser reader's keyring keys with the rehearsal script evaluator."""
    if isinstance(value, dict):
        if value.get("pointer_type") == "Bounded Number Pointer" and value.get("keyring"):
            value["keyring"] = ["::".join(map(str, value["keyring"]))]
        for field in value.values():
            flatten_keyrings(field)
    elif isinstance(value, list):
        for item in value:
            flatten_keyrings(item)


class Player:
    """The active playthrough belongs to this MCP connection."""

    def __init__(self, workspace: Workspace):
        self.workspace = workspace
        self.session: Playthrough | None = None

    def start(self, world: str | None = None, source: str | None = None) -> dict[str, Any]:
        if (world is None) == (source is None):
            raise StoryworldError("bad_argument", "provide exactly one of world or source")
        data = self.workspace.load(world) if world is not None else self.workspace.load_source(source)[1]
        if data.get("multiplayer", 1) != 1:
            raise StoryworldError("unsupported_world", "play supports single-player worlds")
        if (data.get("hyperworld") or {}).get("narrative_shell_only"):
            raise StoryworldError("unsupported_world", "this narrative shell needs its canonical runtime (see hyperworld_view)")
        with TemporaryDirectory(prefix="storyworld-play-") as scratch:
            errors = self.workspace.errors_for(data, Path(scratch) / "storyworld.json")
        if errors:
            raise StoryworldError("invalid_world", f"repair the world before playing: {errors[:5]}")
        flatten_keyrings(data)
        session = Playthrough(data, self.workspace.repo.module("monte_carlo_rehearsal"))
        view = session.view()
        self.session = session
        return view

    def choose(self, turn: int, option_id: str) -> dict[str, Any]:
        if self.session is None:
            raise StoryworldError("no_playthrough", "call play_start first")
        session = copy(self.session)
        session.state = self.session.state.copy()
        session.active_spools = self.session.active_spools.copy()
        session.visited = self.session.visited.copy()
        view = session.choose(turn, option_id)
        self.session = session
        return view


class Playthrough:
    def __init__(self, data: dict[str, Any], scripts: Any):
        self.scripts = scripts
        self.title = data.get("storyworld_title") or data.get("title") or "Storyworld"
        self.spools = sorted(data["spools"], key=lambda spool: spool.get("creation_index") or 0)
        self.active_spools = {spool["id"] for spool in self.spools if spool.get("starts_active")}
        self.encounters = {enc["id"]: enc for enc in data["encounters"]}
        start = next(spool["encounters"][0] for spool in self.spools if spool["id"] in self.active_spools)
        self.current = self.encounters[start]
        self.visited = {start}
        defaults = {prop.get("property_name") or prop["id"]: prop.get("default_value", 0) or 0
                    for prop in data["authored_properties"]}
        self.state = {(char["id"], prop): value for char in data["characters"]
                      for prop, value in (defaults | (char.get("bnumber_properties") or {})).items()}
        self.turn = 0
        self.blocked: str | None = None

    def options(self) -> list[dict[str, Any]]:
        return [option for option in self.current.get("options") or []
                if self.scripts.eval_script(option.get("visibility_script", True), self.state)
                and self.scripts.eval_script(option.get("performability_script", True), self.state)]

    def view(self) -> dict[str, Any]:
        options = self.options() if not self.blocked else []
        ending = not self.current.get("options")
        return {
            "title": self.title, "turn": self.turn, "encounter_id": self.current["id"],
            "scene": self.current.get("title", ""), "text": text_of(self.current.get("text_script")),
            "status": "ending" if ending else "playing" if options else "dead_end",
            "detail": self.blocked or ("No available choices in this scene." if not options and not ending else None),
            "options": [{"id": option["id"], "text": text_of(option.get("text_script"))} for option in options],
        }

    def wild(self) -> str | None:
        candidates = {}
        for spool in self.spools:
            if spool["id"] not in self.active_spools:
                continue
            for encounter_id in spool["encounters"]:
                encounter = self.encounters[encounter_id]
                # Seed worlds use zero for an open-ended turn window.
                latest = encounter.get("latest_turn") or float("inf")
                if (encounter_id not in self.visited and (encounter.get("earliest_turn") or 0) <= self.turn <= latest
                        and self.scripts.eval_script(encounter.get("acceptability_script", True), self.state)):
                    candidates[encounter_id] = encounter
        return max(candidates, default=None, key=lambda eid: (
            self.scripts.eval_script(candidates[eid].get("desirability_script", 0), self.state) or 0,
            -(candidates[eid].get("creation_index") or 0),
        ))

    def choose(self, turn: int, option_id: str) -> dict[str, Any]:
        if type(turn) is not int or turn != self.turn:
            raise StoryworldError("stale_turn", f"expected turn {self.turn}, got {turn!r}")
        if self.blocked:
            raise StoryworldError("play_finished", self.blocked)
        option = next((option for option in self.options() if option["id"] == option_id), None)
        if option is None:
            raise StoryworldError("unavailable_option", f"{option_id!r} is not an available choice")
        reaction = max(option.get("reactions") or [], default=None,
                       key=lambda item: self.scripts.eval_script(item.get("desirability_script", 0), self.state) or 0)
        if reaction is None:
            raise StoryworldError("unavailable_option", f"{option_id!r} has no reactions")
        self.scripts.apply_effects(reaction, self.state)
        self.active_spools.difference_update(reaction.get("deactivate_spools") or [])
        self.active_spools.update(reaction.get("activate_spools") or [])
        self.turn += 1
        target = (reaction.get("consequence_id") or "").strip()
        if not target or target == "wild":
            target = self.wild()
        if target is None:
            self.blocked = "No eligible next scene in the active spools."
        else:
            self.current = self.encounters[target]
            self.visited.add(target)
        return {**self.view(), "reaction": text_of(reaction.get("text_script"))}
