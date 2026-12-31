"""Play one public game with an agent, record it and sum up the run."""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from gga.game import Game

from my_gaming_agent.agent import Agent


@dataclass
class RunSummary:
    turns: int = 0
    frames: list[int] = field(default_factory=list)          # episode frame of each screenshot
    refused: list[str | None] = field(default_factory=list)  # errors of the actions the game refused
    video: str | None = None

    def __str__(self) -> str:
        if not self.turns:
            return 'The game ended before the first turn'
        gaps = dict(Counter(later - earlier for earlier, later in zip(self.frames, self.frames[1:])))
        return (f'{self.turns} turns, frames between screenshots {gaps}, '
                f'{len(self.refused)} refused by the game {self.refused[:2]}')


def play(agent: Agent, game_id: str, seconds: float, video_dir: Path) -> RunSummary:
    """Run the game for this many game seconds, printing each decision."""
    video_dir.mkdir(parents=True, exist_ok=True)
    summary = RunSummary()
    game = Game(game_id, video_dir=str(video_dir))
    try:
        game.initialize({'minutes': seconds / 60})
        tools = game.tools()
        while not game.is_terminal():
            obs = game.get_observation()
            action = agent.step(obs, tools)
            result = game.handle_tool(action.tool, action.params)

            summary.turns += 1
            summary.frames.append(obs.frame)
            if not result['ok'] and not game.is_terminal():
                summary.refused.append(result.get('error'))
            print(f'Turn {summary.turns}, game time {obs.elapsed_s:.0f} s: '
                  f'{agent.last_action}', flush=True)
    finally:
        game.stop()
    summary.video = game.video
    return summary
