"""Love Swipe pick-a-truth #23 - vertical, TikTok, `wine` look, cold open.

Batch four (2026-12-07). Batch three's nine performed about evenly, so batch
four keeps its recipe unchanged (`series.py`): a cold open with the first card
on frame zero, the same nine warm and dark looks in the same order, and a
judge-your-partner card first. Ground, card neons and header colour are
`series.LOOKS['wine']`.

Source: the Love Swipe app (`~/Coding/couples-card-game/src/data/decks/`),
two real truths a round from one non-NSFW deck, none used in batches one to
three:

| round | deck | cards |
|---|---|---|
| 1 | Partners in Crime | pc31, pc22 |
| 2 | Timeless Love | t7, t52 |
| 3 | Honeymoon Fever | hm9, hm46 |

Run from the repo root:

    PYTHONPATH=. .venv/bin/python projects/truthdare-loveswipe/love-swipe-23.py
"""

import sys
from pathlib import Path

from video_automation.quiz.truthdare import Round

sys.path.insert(0, str(Path(__file__).parent))
import series  # noqa: E402

SOURCE_POST = None      # an app, not an article
DEMAND = None
LOOK = 'wine'
INTRO = "cold"

ROUNDS = [
    Round.from_app(
        "{player1}, who's more likely to accidentally set off an alarm — you or {player2}?",
        '{player1}, if you and {player2} robbed a bakery, what are you taking?',
        deck='Partners in Crime'),
    Round.from_app(
        "{player1}, what's the dumbest thing you've done to impress someone?",
        "{player1}, what's a habit of {player2}'s that you find adorable?",
        deck='Timeless Love'),
    Round.from_app(
        '{player1}, camping under the stars or a 5-star hotel?',
        '{player1}, if you and {player2} had a boat, what would you name it?',
        deck='Honeymoon Fever'),
]


def main() -> None:
    series.render_look(__file__, ROUNDS, LOOK, INTRO)


if __name__ == "__main__":
    main()
