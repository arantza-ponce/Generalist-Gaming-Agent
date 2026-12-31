"""The options the agent chooses from, and how each becomes a game action."""
from __future__ import annotations

from typing import Any

from gga.protocol import Action

KEYS = [['Space'], ['Enter'], ['ArrowLeft'], ['ArrowRight'], ['ArrowUp'], ['ArrowDown'], ['w'], ['a'], ['s'], ['d'],
        ['Shift'], ['Control'], ['Escape'], ['Tab'], ['Backspace'], *[[k] for k in 'bcefghijklmnopqrtuvxyz0123456789'],
        *[[v, h] for v in ['ArrowUp', 'ArrowDown'] for h in ['ArrowLeft', 'ArrowRight']],
        *[[v, h] for v in 'ws' for h in 'ad'], *[[k, 'Space'] for k in ['ArrowLeft', 'ArrowRight', 'a', 'd']]]
GRID = 15, 13         # columns and rows of clicks: 1 wait + 59 keys + 195 clicks = 255 options

CELLS = [((c + 0.5) / GRID[0], (r + 0.5) / GRID[1]) for r in range(GRID[1]) for c in range(GRID[0])]

# A target is None (wait), a list of keys to hold, or an (x, y) click as fractions of the screen.
Target = list[str] | tuple[float, float] | None
OPTIONS: dict[str, Target] = {
    'wait': None,
    **{'hold ' + ' and '.join(keys): keys for keys in KEYS},
    **{f'click {x:.0%} {y:.0%}': (x, y) for x, y in CELLS},
}


def to_action(target: Target, info: dict[str, Any]) -> Action:
    """Turn an option's target into an action for a screen of info's width and height."""
    if target is None:
        return Action('wait', {'duration_ms': 1, 'release_inputs': True})
    if isinstance(target, list):     # keys: let go of everything for a frame, then hold these until the next turn
        return Action('sequence', {'steps': [{'keys': [], 'duration_ms': 50}, {'keys': target, 'duration_ms': 0}]})
    x, y = target
    return Action('click', {'x': round(x * (info['width'] - 1)), 'y': round(y * (info['height'] - 1))})
