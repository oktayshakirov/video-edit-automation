"""Love Swipe pick-a-truth #27 - vertical, TikTok, `crimson` look, cold open.

Batch four (2026-12-07). Batch three's nine performed about evenly, so batch
four keeps its recipe unchanged (`series.py`): a cold open with the first card
on frame zero, the same nine warm and dark looks in the same order, and a
judge-your-partner card first. Ground, card neons and header colour are
`series.LOOKS['crimson']`.

Source: the Love Swipe app (`~/Coding/couples-card-game/src/data/decks/`),
two real truths a round from one non-NSFW deck, none used in batches one to
three:

| round | deck | cards |
|---|---|---|
| 1 | Twin Flames | tf31, tf17 |
| 2 | Honeymoon Fever | hm44, hm28 |
| 3 | Love Nest | ln43, ln15 |

Run from the repo root:

    PYTHONPATH=. .venv/bin/python projects/truthdare-loveswipe/love-swipe-27.py
"""

import sys
from pathlib import Path

from video_automation.quiz.truthdare import Round

sys.path.insert(0, str(Path(__file__).parent))
import series  # noqa: E402

SOURCE_POST = None      # an app, not an article
DEMAND = None
LOOK = 'crimson'
INTRO = "cold"

ROUNDS = [
    Round.from_app(
        '{player1}, what scares {player2} more: spiders, heights, or public speaking?',
        '{player1}, what would {player2} title their autobiography?',
        deck='Twin Flames'),
    Round.from_app(
        '{player1}, which travel-day version of you is worse: hungry you or tired you?',
        '{player1}, what three snacks are absolutely mandatory on your road trips?',
        deck='Honeymoon Fever'),
    Round.from_app(
        "{player1}, laundry: folded same day, or 'the chair'?",
        '{player1}, if your home had a name, what would it be?',
        deck='Love Nest'),
]


def main() -> None:
    series.render_look(__file__, ROUNDS, LOOK, INTRO)


if __name__ == "__main__":
    main()
