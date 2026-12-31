"""The competition's interface: Agent.step(obs, tools) returns one Action.

This agent does not look at the game: every turn it picks one of the options at random.
Imports are absolute because the harness loads this file by its path.
"""
from __future__ import annotations

import random
import time

from gga.protocol import Action, Observation, ToolSpec

from my_gaming_agent.actions import OPTIONS, to_action

REPLY_SECONDS = 1.25  # how long each choice is held before the next one (0: reply as soon as possible)


class Agent:
    def __init__(self, seed: int | None = None, reply_seconds: float = REPLY_SECONDS) -> None:
        self.random = random.Random(seed)
        self.reply_seconds = reply_seconds
        self.last_action = 'none'

    def step(self, obs: Observation, tools: list[ToolSpec]) -> Action:
        self.last_action, target = self.random.choice(list(OPTIONS.items()))
        time.sleep(self.reply_seconds)
        return to_action(target, obs.info)
