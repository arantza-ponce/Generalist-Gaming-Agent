"""Command line: play a public game locally with the agent."""
from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

from my_gaming_agent.agent import REPLY_SECONDS, Agent
from my_gaming_agent.play import play

GAMES = 'asteroid_capitalist', 'blarglike', 'cavebots', 'off_line'


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog='my-gaming-agent', description=__doc__)
    parser.add_argument('--game', choices=GAMES, default=GAMES[0])
    parser.add_argument('--seconds', type=float, default=30, help='game seconds to play (default: %(default)s)')
    parser.add_argument('--seed', type=int, help='repeat the same random choices')
    parser.add_argument('--reply-seconds', type=float, default=REPLY_SECONDS,
                        help='how long each choice is held (default: %(default)s)')
    parser.add_argument('--out', type=Path, default=Path('runs'), help='folder for recordings (default: %(default)s)')
    args = parser.parse_args()
    if args.seconds <= 0 or args.reply_seconds < 0:
        parser.error('--seconds must be positive and --reply-seconds must not be negative')
    return args


def main() -> None:
    args = parse_args()
    if sys.platform == 'darwin':
        os.environ.setdefault('GGA_HEADLESS', '1')   # the harness's own default on macOS
    agent = Agent(args.seed, args.reply_seconds)
    out = args.out / f'{time.strftime("%Y%m%d_%H%M%S")}_{args.game}'
    summary = play(agent, args.game, args.seconds, out)
    print(summary)
    print(f'Recording: {summary.video}')


if __name__ == '__main__':
    main()
