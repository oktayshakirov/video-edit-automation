"""Love Swipe pick-a-truth #29 - vertical, TikTok, `copper` look, cold open.

Batch four (2026-12-07). Batch three's nine performed about evenly, so batch
four keeps its recipe unchanged (`series.py`): a cold open with the first card
on frame zero, the same nine warm and dark looks in the same order, and a
judge-your-partner card first. Ground, card neons and header colour are
`series.LOOKS['copper']`.

Source: the Love Swipe app (`~/Coding/couples-card-game/src/data/decks/`),
two real truths a round from one non-NSFW deck, none used in batches one to
three:

| round | deck | cards |
|---|---|---|
| 1 | Sugar & Spice | ss8, ss37 |
| 2 | Timeless Love | t11, t43 |
| 3 | Partners in Crime | pc14, pc34 |

Run from the repo root:

    PYTHONPATH=. .venv/bin/python projects/truthdare-loveswipe/love-swipe-29.py
"""

import sys
from pathlib import Path

from video_automation.quiz.truthdare import Round

sys.path.insert(0, str(Path(__file__).parent))
import series  # noqa: E402

SOURCE_POST = None      # an app, not an article
DEMAND = None
LOOK = 'copper'
INTRO = "cold"

ROUNDS = [
    Round.from_app(
        '{player1}, sweet, salty, sour, or spicy — which one is {player2}?',
        '{player1}, what would you eat for your last meal on earth?',
        deck='Sugar & Spice'),
    Round.from_app(
        '{player1}, have you ever been caught talking to yourself? What were you saying?',
        "{player1}, what's a compliment you received that you still think about?",
        deck='Timeless Love'),
    Round.from_app(
        "{player1}, have you ever 'borrowed' something and never returned it?",
        "{player1}, if you two had to go off-grid for a month, where's the safe house?",
        deck='Partners in Crime'),
]


def main() -> None:
    series.render_look(__file__, ROUNDS, LOOK, INTRO)


if __name__ == "__main__":
    main()
