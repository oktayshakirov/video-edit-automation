"""Love Swipe pick-a-truth #26 - vertical, TikTok, `noir` look, cold open.

Batch four (2026-12-07). Batch three's nine performed about evenly, so batch
four keeps its recipe unchanged (`series.py`): a cold open with the first card
on frame zero, the same nine warm and dark looks in the same order, and a
judge-your-partner card first. Ground, card neons and header colour are
`series.LOOKS['noir']`.

Source: the Love Swipe app (`~/Coding/couples-card-game/src/data/decks/`),
two real truths a round from one non-NSFW deck, none used in batches one to
three:

| round | deck | cards |
|---|---|---|
| 1 | Ever After | ea33, ea23 |
| 2 | Partners in Crime | pc27, pc50 |
| 3 | Timeless Love | t14, t47 |

Run from the repo root:

    PYTHONPATH=. .venv/bin/python projects/truthdare-loveswipe/love-swipe-26.py
"""

import sys
from pathlib import Path

from video_automation.quiz.truthdare import Round

sys.path.insert(0, str(Path(__file__).parent))
import series  # noqa: E402

SOURCE_POST = None      # an app, not an article
DEMAND = None
LOOK = 'noir'
INTRO = "cold"

ROUNDS = [
    Round.from_app(
        "{player1}, which of you will cry at the other's big achievements?",
        '{player1}, what song should play at your 50th-anniversary dance?',
        deck='Ever After'),
    Round.from_app(
        '{player1}, what would your mugshot face look like?',
        "{player1}, if you and {player2} got matching 'partners in crime' tattoos, what's the design?",
        deck='Partners in Crime'),
    Round.from_app(
        "{player1}, what's the silliest thing you're afraid of?",
        "{player1}, what's a small thing {player2} does that makes your day better?",
        deck='Timeless Love'),
]


def main() -> None:
    series.render_look(__file__, ROUNDS, LOOK, INTRO)


if __name__ == "__main__":
    main()
