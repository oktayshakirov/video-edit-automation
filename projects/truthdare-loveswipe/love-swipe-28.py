"""Love Swipe pick-a-truth #28 - vertical, TikTok, `velvet` look, cold open.

Batch four (2026-12-07). Batch three's nine performed about evenly, so batch
four keeps its recipe unchanged (`series.py`): a cold open with the first card
on frame zero, the same nine warm and dark looks in the same order, and a
judge-your-partner card first. Ground, card neons and header colour are
`series.LOOKS['velvet']`.

Source: the Love Swipe app (`~/Coding/couples-card-game/src/data/decks/`),
two real truths a round from one non-NSFW deck, none used in batches one to
three:

| round | deck | cards |
|---|---|---|
| 1 | Twin Flames | tf34, tf40 |
| 2 | Stolen Hearts | h14, h23 |
| 3 | Fated Souls | f48, f30 |

Run from the repo root:

    PYTHONPATH=. .venv/bin/python projects/truthdare-loveswipe/love-swipe-28.py
"""

import sys
from pathlib import Path

from video_automation.quiz.truthdare import Round

sys.path.insert(0, str(Path(__file__).parent))
import series  # noqa: E402

SOURCE_POST = None      # an app, not an article
DEMAND = None
LOOK = 'velvet'
INTRO = "cold"

ROUNDS = [
    Round.from_app(
        "{player1}, what was {player2} like in school — teacher's pet, class clown, or quiet observer?",
        "{player1}, what's {player2}'s hot take that nobody agrees with?",
        deck='Twin Flames'),
    Round.from_app(
        '{player1}, if you were a retired supervillain, what course would you teach?',
        '{player1}, what small thing can easily brighten your day?',
        deck='Stolen Hearts'),
    Round.from_app(
        '{player1}, if you were an influencer, what type of content would you create?',
        '{player1}, how quickly do you think {player2} could make you laugh without touching you?',
        deck='Fated Souls'),
]


def main() -> None:
    series.render_look(__file__, ROUNDS, LOOK, INTRO)


if __name__ == "__main__":
    main()
