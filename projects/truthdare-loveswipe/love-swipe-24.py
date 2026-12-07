"""Love Swipe pick-a-truth #24 - vertical, TikTok, `blush` look, cold open.

Batch four (2026-12-07). Batch three's nine performed about evenly, so batch
four keeps its recipe unchanged (`series.py`): a cold open with the first card
on frame zero, the same nine warm and dark looks in the same order, and a
judge-your-partner card first. Ground, card neons and header colour are
`series.LOOKS['blush']`.

Source: the Love Swipe app (`~/Coding/couples-card-game/src/data/decks/`),
two real truths a round from one non-NSFW deck, none used in batches one to
three:

| round | deck | cards |
|---|---|---|
| 1 | Love Nest | ln33, ln13 |
| 2 | Twin Flames | tf11, tf4 |
| 3 | Stolen Hearts | h36, h26 |

Run from the repo root:

    PYTHONPATH=. .venv/bin/python projects/truthdare-loveswipe/love-swipe-24.py
"""

import sys
from pathlib import Path

from video_automation.quiz.truthdare import Round

sys.path.insert(0, str(Path(__file__).parent))
import series  # noqa: E402

SOURCE_POST = None      # an app, not an article
DEMAND = None
LOOK = 'blush'
INTRO = "cold"

ROUNDS = [
    Round.from_app(
        '{player1}, which of you decorates for holidays harder?',
        "{player1}, dishes right after dinner, or 'soaking' until tomorrow?",
        deck='Love Nest'),
    Round.from_app(
        '{player1}, which fictional character is basically {player2}?',
        "{player1}, what's {player2}'s ultimate comfort food?",
        deck='Twin Flames'),
    Round.from_app(
        '{player1}, if you had to perform at a talent show in one hour, what would you do?',
        '{player1}, if you and {player2} could plan a day trip this weekend, where would you go?',
        deck='Stolen Hearts'),
]


def main() -> None:
    series.render_look(__file__, ROUNDS, LOOK, INTRO)


if __name__ == "__main__":
    main()
