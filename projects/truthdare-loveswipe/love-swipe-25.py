"""Love Swipe pick-a-truth #25 - vertical, TikTok, `rosegold` look, cold open.

Batch four (2026-12-07). Batch three's nine performed about evenly, so batch
four keeps its recipe unchanged (`series.py`): a cold open with the first card
on frame zero, the same nine warm and dark looks in the same order, and a
judge-your-partner card first. Ground, card neons and header colour are
`series.LOOKS['rosegold']`.

Source: the Love Swipe app (`~/Coding/couples-card-game/src/data/decks/`),
two real truths a round from one non-NSFW deck, none used in batches one to
three:

| round | deck | cards |
|---|---|---|
| 1 | Love Nest | ln45, ln10 |
| 2 | Fated Souls | f45, f26 |
| 3 | Sugar & Spice | ss30, ss6 |

Run from the repo root:

    PYTHONPATH=. .venv/bin/python projects/truthdare-loveswipe/love-swipe-25.py
"""

import sys
from pathlib import Path

from video_automation.quiz.truthdare import Round

sys.path.insert(0, str(Path(__file__).parent))
import series  # noqa: E402

SOURCE_POST = None      # an app, not an article
DEMAND = None
LOOK = 'rosegold'
INTRO = "cold"

ROUNDS = [
    Round.from_app(
        '{player1}, who does the grocery run better, and why?',
        '{player1}, what would your dream house have that would make {player2} roll their eyes?',
        deck='Love Nest'),
    Round.from_app(
        '{player1}, if you were a wrestler, what would your entrance song be?',
        "{player1}, which outfit of {player2}'s is your favorite?",
        deck='Fated Souls'),
    Round.from_app(
        '{player1}, garlic bread or dessert — only one, for life.',
        "{player1}, if you two opened a food truck, what would it sell and what's it called?",
        deck='Sugar & Spice'),
]


def main() -> None:
    series.render_look(__file__, ROUNDS, LOOK, INTRO)


if __name__ == "__main__":
    main()
