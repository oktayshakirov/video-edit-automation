"""Love Swipe pick-a-truth #22 - vertical, TikTok, `ember` look, cold open.

Batch four (2026-12-07). Batch three's nine performed about evenly, so batch
four keeps its recipe unchanged (`series.py`): a cold open with the first card
on frame zero, the same nine warm and dark looks in the same order, and a
judge-your-partner card first. Ground, card neons and header colour are
`series.LOOKS['ember']`.

Source: the Love Swipe app (`~/Coding/couples-card-game/src/data/decks/`),
two real truths a round from one non-NSFW deck, none used in batches one to
three:

| round | deck | cards |
|---|---|---|
| 1 | Partners in Crime | pc39, pc8 |
| 2 | Twin Flames | tf37, tf10 |
| 3 | Sugar & Spice | ss4, ss24 |

Run from the repo root:

    PYTHONPATH=. .venv/bin/python projects/truthdare-loveswipe/love-swipe-22.py
"""

import sys
from pathlib import Path

from video_automation.quiz.truthdare import Round

sys.path.insert(0, str(Path(__file__).parent))
import series  # noqa: E402

SOURCE_POST = None      # an app, not an article
DEMAND = None
LOOK = 'ember'
INTRO = "cold"

ROUNDS = [
    Round.from_app(
        '{player1}, who would win a game of hide and seek right now — you or {player2}?',
        '{player1}, what secret talent of yours would be useful in a heist?',
        deck='Partners in Crime'),
    Round.from_app(
        '{player1}, what would {player2} do first if you two switched bodies for a day?',
        "{player1}, what's {player2}'s exact drink order at a café?",
        deck='Twin Flames'),
    Round.from_app(
        "{player1}, what's your most unpopular food opinion?",
        '{player1}, if you named a signature dish after {player2}, what would it be called?',
        deck='Sugar & Spice'),
]


def main() -> None:
    series.render_look(__file__, ROUNDS, LOOK, INTRO)


if __name__ == "__main__":
    main()
