"""Drawn beats, in landscape.

The shorts have exactly one drawn beat — `ChecklistShot` — and it carries a
single moment in a ten-shot piece. Long form inverts that: the arithmetic in
`docs/long-form-strategy.md` says a three-minute video needs about thirty shots
against two to five available photographs, so **drawn beats have to carry the
largest single share of the runtime**. That is also the only version of this
format worth making, because a drawn beat shows the argument instead of
illustrating it.

**The split layout is the reason this works at 1920x1080.** Every beat here puts
its content in a column on the left and, optionally, a photograph in a column on
the right. A 900px source — the median on thecrypto.wiki — dropped into a 660px
column is a *downscale*. The upscale problem that dominates the full-frame photo
case (see `core/frame.py`) does not arise at all here, so the more of the piece
these beats carry, the sharper the whole video is. That is a happy alignment and
worth not breaking.

Every beat reuses the two things the shorts' checklist paid for:

* **Two phases.** Content arrives on `reveals`, taken from the caption times of
  the sentence being spoken, so a line appears exactly as it is said. Verdicts,
  where a beat has them, land afterwards on `marks` — in the pause the script
  bought with a longer `gap`. Marking each item as it arrived answered the
  question before it had been asked.
* **Things draw on, they do not appear.** At this size an instant strike reads
  as a rendering glitch; a line that travels reads as something being crossed
  out.

**This was one 3,124-line module until 2026-09-27.** Splitting it changed no
pixel - the 19 beats were verified frame by frame, on both brands, in both
frames, at four points through each - and it is only ergonomics: the file had
become the largest in the repo by a factor of two and the place every new beat
had to be threaded into by hand.

The families are by **silhouette**, which is the axis `beats.md` says actually
matters:

| module | the shape |
| --- | --- |
| `base` | `Beat` itself, the constants, the shared helpers |
| `column` | content column left, picture right - the original five |
| `wide` | full-frame layouts: a set, a lineup, a track, a division |
| `scale` | instruments: a magnitude against a scale |
| `plot` | a curve against an axis: time, trajectory, frequency |
| `annotate` | things pointed at: a photo, a chain, a plate, a drawing |

Everything the old module exported is re-exported here, so
`from .beats import Checklist, item_count, make_beat` still means what it
always did. **Add a new beat to the family whose silhouette it shares**, then
to `BEATS` and `_COUNT` below - and give it a payload in `tests/test_beats.py`,
which fails if you forget.
"""

from __future__ import annotations

from ...core.brand import Brand
from ...core.frame import Frame

# The private helpers come along too. They are not part of the surface
# `__all__` describes, but `longform/chrome.py` and `tools/make_wave.py` both
# do `from .beats import _font` and did so before the split - re-exporting
# them is what makes the split invisible to everything outside this package.
from .base import (DRAW, POP, RISE, Beat, _display, _font, _hex,  # noqa: F401
                   _mark_bottom, _round_corners, _smooth, _unit)
from .annotate import Anatomy, Callout, Diagram, Map, Quorum
from .behind import Behind
from .book import Book, Diff, Distill
from .story import Ask, Chat, Drop, Playtime, Ratio, Say, Searchbar, Shelf, Tiles
from .pile import Pile
from .blindsign import BlindSign
from .sweep import Sweep
from .lookalike import Lookalike
from .airgap import Airgap
from .relay import Relay
from .reserve import Reserve
from .ponzi import Ponzi
from .peers import Peers
from .honeypot import Honeypot
from .tiers import Tiers
from .breach import Breach
from .diary import Diary
from .voice import Voice
from .wall import Wall
from .phones import Phones
from .lesson import Lesson  # noqa: E402
from .mnemonic import Mnemonic
from .shares import Shares
from .stake import Stake
from .column import ChapterCard, Checklist, Compare, Quote, Stat
from .plot import Audiogram, Chart, Race, Spectrum, Timeline
from .scale import Bars, Dial, Gauge
from .post import Post
from .reel import Reel
from .spotlight import Spotlight
from .wide import Grid, Logos, Pool, Replicate, Split, Steps
from .scene import Scene, count as _scene_count

# Re-exported on purpose: `from .beats import Checklist, _font, item_count`
# meant this before the split and has to keep meaning it. `__all__` is what
# says the unused-looking names above are the package's surface, not leftovers.
__all__ = [
    "Beat", "BEATS", "item_count", "make_beat",
    "ChapterCard", "Checklist", "Stat", "Compare", "Quote",
    "Grid", "Logos", "Steps", "Split", "Replicate", "Pool",
    "Bars", "Gauge", "Dial",
    "Timeline", "Chart", "Race", "Spectrum", "Audiogram",
    "Callout", "Diagram", "Map", "Anatomy", "Quorum", "Reel", "Post",
    "Spotlight", "BlindSign", "Shares", "Sweep", "Mnemonic", "Stake",
    "Behind", "Pile", "Lookalike", "Airgap", "Relay", "Breach", "Reserve", "Ponzi", "Peers", "Honeypot",
    "Tiers", "Voice", "Wall", "Phones", "Book", "Distill", "Diff",
    "Scene", "Ask", "Playtime", "Shelf", "Drop", "Chat", "Tiles", "Ratio", "Say", "Searchbar",
    "DRAW", "POP", "RISE",
]

BEATS = {
    "chapter": ChapterCard,
    "checklist": Checklist,
    "stat": Stat,
    "compare": Compare,
    "quote": Quote,
    "bars": Bars,
    "grid": Grid,
    "steps": Steps,
    "logos": Logos,
    "gauge": Gauge,
    "dial": Dial,
    "callout": Callout,
    "diagram": Diagram,
    "split": Split,
    "replicate": Replicate,
    "pool": Pool,
    "timeline": Timeline,
    "chart": Chart,
    "race": Race,
    "map": Map,
    "anatomy": Anatomy,
    "spectrum": Spectrum,
    "audiogram": Audiogram,
    "reel": Reel,
    "post": Post,
    "spotlight": Spotlight,
    "quorum": Quorum,
    "blindsign": BlindSign,
    "sweep": Sweep,
    "shares": Shares,
    "mnemonic": Mnemonic,
    "stake": Stake,
    "behind": Behind,
    "pile": Pile,
    "lookalike": Lookalike,
    "airgap": Airgap,
    "relay": Relay,
    "reserve": Reserve,
    "ponzi": Ponzi,
    "peers": Peers,
    "honeypot": Honeypot,
    "tiers": Tiers,
    "breach": Breach,
    "diary": Diary,
    "voice": Voice,
    "wall": Wall,
    "phones": Phones,
    "lesson": Lesson,
    "book": Book,
    "distill": Distill,
    "diff": Diff,
    "ask": Ask,
    "playtime": Playtime,
    "shelf": Shelf,
    "drop": Drop,
    "chat": Chat,
    "tiles": Tiles,
    "ratio": Ratio,
    "say": Say,
    "searchbar": Searchbar,
    "scene": Scene,
}

# How many things a beat reveals, which is what its `reveals` list has to be as
# long as. A chapter card reveals nothing on a clock — it settles as one block.
_COUNT = {
    "chapter": lambda p: 0,
    "checklist": lambda p: len(p[0]),
    "stat": lambda p: 1,
    "compare": lambda p: len(p[1]) + len(p[3]) + (2 if len(p) > 4 and p[4] else 0),
    "quote": lambda p: 1,
    "bars": lambda p: len(p[0]),
    "grid": lambda p: len(p[0]),
    "steps": lambda p: len(p[0]),
    "logos": lambda p: len(p[0]),
    "gauge": lambda p: 2,
    # A scale with no needle is one reveal, not two — see `Dial`. A script
    # that describes the instrument rather than a reading on it gets a single
    # caption chunk, and asking for two would shunt its scale a line late.
    "dial": lambda p: 2 if len(p) > 1 and p[1] is not None else 1,
    "callout": lambda p: len(p[1]),
    "diagram": lambda p: len(p[0]),
    "split": lambda p: 2,
    # The job, then its copies.
    "replicate": lambda p: 2,
    "pool": lambda p: 3,
    "timeline": lambda p: len(p[0]),
    # A line and its marked moment: two reveals, or one if nothing is marked.
    "race": lambda p: len(p[1]),
    "chart": lambda p: _chart_count(p),
    "map": lambda p: len(p[0]),
    "anatomy": lambda p: len(p[0]),
    # The sweep, then the notch - or, given a list of sounds, the sweep and
    # then one reveal per sound.
    "spectrum": lambda p: (len(p[0]) + 1
                           if p[0] and isinstance(p[0][0], (tuple, list))
                           else 2),
    # The first ear's line, then the second's with the gap between them.
    "audiogram": lambda p: 2,
    # One card per caption: the camera arrives as each is named.
    "reel": lambda p: len(p[4]) if len(p) > 4 and p[4] else len(p[0]),
    "lesson": lambda p: 1,
    # The card arriving, then its marked line highlighted.
    "post": lambda p: 2,
    # One framing per spoken sentence (the first may be the whole picture).
    "spotlight": lambda p: len(p[1]),
    # Each key as it is named, then the lock opening.
    "quorum": lambda p: len(p[0]) + 1,
    # The card, the approvals, then what was really signed.
    "blindsign": lambda p: 3,
    # The wallet, the hand-over, the drain, the deposits.
    "sweep": lambda p: 4,
    # The coin, its split, the prices, the odds - and the outcome, if set.
    "shares": lambda p: 5 if len(p) > 3 and p[3] else 4,
    # The flips, the checksum, the numbers, the words.
    "mnemonic": lambda p: 4,
    # The company, each holder, then each further valuation.
    "stake": lambda p: len(p[2]) + len(p[1]),
    # The word arriving, then the band label if there is one.
    "behind": lambda p: 2 if len(p) > 2 and p[2] else 1,
    # One batch per reveal, then the floor opening if there is a drain.
    "pile": lambda p: len(p[0]) + (1 if len(p) > 2 and p[2] else 0),
    # The real address, the look-alike, the matching ends, the middle.
    "lookalike": lambda p: 4,
    # The request, the crossing, the approval, the signature coming back.
    "airgap": lambda p: 4,
    # The source and its swap, each further place, then the verdict.
    "relay": lambda p: len(p[2]) + 1,
    "reserve": lambda p: 4,
    # In, out, the collapse - or the trade and the middle card's two lines.
    "ponzi": lambda p: 3,
    # The field is there from the start; the label, if any, is the reveal.
    "peers": lambda p: 1,
    # The buy, your sell refused, the rule, the creators' sell.
    "honeypot": lambda p: 4,
    # One per item placed after the ones already on the board; with none
    # new, one reveal that lights the whole board.
    # The rows alone, one per grade, when no items are given.
    "tiers": lambda p: (len(p[0]) if not p[1] else
                        max(1, (int(p[4]) if len(p) > 4 and p[4] is not None
                                else len(p[1]))
                            - (int(p[3]) if len(p) > 3 else 0))),
    # The field of addresses, then the waves emptying it.
    "breach": lambda p: 3 if len(p) > 7 and p[7] else 2,
    # The month, then one reveal per ringed group.
    "diary": lambda p: 1 + len(p[2]) if len(p) > 2 else 1,
    "voice": lambda p: len(p[0]),
    "wall": lambda p: len(p[0]),
    "phones": lambda p: len(p[0]),
    # The cover and its words, then one reveal per fact chip.
    "book": lambda p: 1 + (len(p[3]) if len(p) > 3 else 0),
    # Every group's cards, then one reveal per group flowing into its cover.
    "distill": lambda p: 1 + len(p[0]),
    "diff": lambda p: len(p[0]),
    # The question, typed under its lens.
    "ask": lambda p: 1,
    # The track and its sweep.
    "playtime": lambda p: 1,
    # The sealed cards, then the turn (the flips spread across the shot).
    "shelf": lambda p: 2,
    # One per badge falling.
    "drop": lambda p: len(p[1]),
    "chat": lambda p: len(p[0]),
    "tiles": lambda p: len(p[0]),
    "ratio": lambda p: len(p[0]),
    # One phrase per caption.
    "say": lambda p: len(p[0]),
    "searchbar": lambda p: 1,
    # As many captions as the scene says it reads (`beats.scene`).
    "scene": _scene_count,
}


def _chart_count(p: tuple) -> int:
    """One reveal for the line, one for the marker - and as many as its `axis`
    asks for: a red band or the marker on a later caption (2026-12-09)."""
    n = 2 if len(p) > 2 and p[2] is not None else 1
    axis = (p[4] if len(p) > 4 else None) or {}
    if axis.get("marker_at") is not None:
        n = max(n, int(axis["marker_at"]) + 1)
    if axis.get("band"):
        n = max(n, int(axis["band"][3]) + 1)
    return n


def item_count(graphic: str, payload: tuple) -> int:
    """Reveal count for a beat, so `build` can size its `reveals` list."""
    try:
        return _COUNT[graphic](payload)
    except KeyError:
        raise ValueError(f"unknown beat {graphic!r} — "
                         f"known: {', '.join(sorted(BEATS))}") from None


def make_beat(shot, brand: Brand, frame: Frame):
    """Build the prepared object for a `Shot` that is not a still photograph.

    This is the factory `render_shots` takes, which is what lets the long-form
    vocabulary — the drawn beats and video clips — extend the shorts' engine
    without the shorts knowing either exists.
    """
    if shot.clip is not None:
        from ..clip import VideoShot
        return VideoShot(shot.clip, shot.hold, frame=frame, brand=brand,
                         zoom=(1.0 if getattr(shot, "raw", False) else
                               shot.zoom if shot.zoom > 1.0 else 1.06),
                         **({"dim": 1.0, "saturation": 1.0}
                            if getattr(shot, "raw", False) else {}),
                         label=shot.payload or None,
                         note=shot.note,
                         begin=shot.clip_at,
                         ax=shot.clip_ax, ay=shot.clip_ay)
    if shot.graphic is None:
        return None
    try:
        cls = BEATS[shot.graphic]
    except KeyError:
        raise ValueError(f"unknown beat {shot.graphic!r} — "
                         f"known: {', '.join(sorted(BEATS))}") from None
    return cls(*shot.payload, brand=brand, frame=frame,
               backdrop=shot.backdrop, picture=getattr(shot, "picture", None),
               reveals=shot.reveals, marks=shot.marks,
               start=shot.start, hold=shot.hold,
               **({"ground": shot.ground} if getattr(shot, "ground", None)
                  else {}),
               **({"emblem": shot.emblem} if getattr(shot, "emblem", None)
                  else {}))
