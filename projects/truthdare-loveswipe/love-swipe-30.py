"""Love Swipe pick-a-truth #30 - vertical, TikTok, `noirgold` look, cold open.

Batch four (2026-12-07). Batch three's nine performed about evenly, so batch
four keeps its recipe unchanged (`series.py`): a cold open with the first card
on frame zero, the same nine warm and dark looks in the same order, and a
judge-your-partner card first. Ground, card neons and header colour are
`series.LOOKS['noirgold']`.

Source: the Love Swipe app (`~/Coding/couples-card-game/src/data/decks/`),
two real truths a round from one non-NSFW deck, none used in batches one to
three:

| round | deck | cards |
|---|---|---|
| 1 | Twin Flames | tf28, tf27 |
| 2 | Stolen Hearts | h46, h20 |
| 3 | Ever After | ea17, ea26 |

Run from the repo root:

    PYTHONPATH=. .venv/bin/python projects/truthdare-loveswipe/love-swipe-30.py
"""

import sys
from pathlib import Path

from video_automation.quiz.truthdare import Round

sys.path.insert(0, str(Path(__file__).parent))
import series  # noqa: E402

SOURCE_POST = None      # an app, not an article
DEMAND = None
LOOK = 'noirgold'
INTRO = "cold"

ROUNDS = [
    Round.from_app(
        "{player1}, what's {player2}'s hidden 'old person' habit?",
        '{player1}, what would {player2} name a pet you two adopted tomorrow?',
        deck='Twin Flames'),
    Round.from_app(
        '{player1}, do you believe in ghosts?',
        '{player1}, in your best safari guide impression, describe {player2} in their natural habitat.',
        deck='Stolen Hearts'),
    Round.from_app(
        '{player1}, what language will you two attempt (and butcher) in retirement?',
        "{player1}, kids, pets, plants, or peace — what's the future headcount?",
        deck='Ever After'),
]


def main() -> None:
    series.render_look(__file__, ROUNDS, LOOK, INTRO)


if __name__ == "__main__":
    main()
