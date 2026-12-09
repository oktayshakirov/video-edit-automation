"""Every beat renders, and `item_count` tells the truth about it.

The bug this is really aimed at: `Chart` and `Spectrum` called `partial()`
with `fill=` and `width=`, which that helper does not take. It raised on the
first frame of the first render - after the narration had been synthesised -
and cost a full build to find. A smoke render at three values of `f` catches
that class of mistake in under a second.

The payloads below are deliberately *minimal but real*. A beat that only ever
sees a one-item list will not exercise its wrapping, so each one carries the
shape a script would actually pass.
"""

from __future__ import annotations

import pytest
from PIL import Image
from pathlib import Path

from video_automation.core.brand import CRYPTO, TINNITUS
from video_automation.core.frame import LANDSCAPE, VERTICAL
from video_automation.longform.beats import BEATS, item_count

# One payload per beat, in `BEATS` order. Keep this exhaustive: the coverage
# test below fails when a beat is added without one, which is the point - a
# new beat with no payload here is a new beat with no test.
PAYLOADS = {
    "chapter": ("A dated axis", "timeline"),
    "checklist": ([("An individual holder", True),
                   ("An exchange or custodian", False)], "ARE THEY THEIR OWN?"),
    "stat": ("1.1M", "coins", "never moved"),
    "compare": ("COINS IN", ["Getting ready to sell", "A fund rebalancing"],
                "COINS OUT", ["Going to cold storage", "Nothing at all"], True),
    "quote": ("The chain records the movement, never the reason.", "A trader"),
    # rows are (label, fraction, value_text) - the value is printed, the
    # fraction draws the bar. Read off `bitcoin-price`.
    "bars": ([("2009", 1.0, "50 BTC"), ("2024", 0.0625, "3.125 BTC")],
             "THE HALVING"),
    "grid": ([("Bitcoin", "a whale from 1,000 coins"),
              ("Ethereum", "the line sits near 10,000")], "THE WORD IS RELATIVE"),
    "steps": ([("Install the drivers", None), ("Join a pool", None)], "THE ORDER"),
    "logos": ([("binance", "Binance", True)], "NAMED IN THE SCRIPT"),
    # (value, frac, label, threshold, threshold_label, title) - from
    # `brown-noise-vs-white-noise-for-tinnitus`.
    "gauge": ("BURIED", 0.80, "the ringing is gone", 0.44,
              "partial masking - aim here", "HOW LOUD SHOULD IT BE?"),
    # (bands, value, label, title); a band is (name, upper_frac, colour).
    # `value=None` is the legal "scale with no needle" case, which is why
    # `item_count` branches on it - covered separately below.
    "dial": ([("Extreme fear", 0.25, "#f85032"), ("Neutral", 0.55, "#f2c94c"),
              ("Extreme greed", 1.00, "#56ab2f")], 0.5, "Neutral",
             "A SCORE FROM 0 TO 100"),
    # (photo, items, title). The photo must exist - `Callout` raises rather
    # than drawing an empty frame - so the fixture below supplies a real one.
    "callout": ("<photo>", [("The monitor", 0.72, 0.3),
                            ("The shoulders", 0.3, 0.55)], "WHERE IT STARTS"),
    # (nodes, title, loop); a node is text, or (text, note, icon).
    "diagram": ([("You copy an address", "your friend's wallet", "\U0001F4CB"),
                 ("Malware swaps it", "for the scammer's", "\U0001F9A0")],
                "HOW IT HAPPENS", True),
    "split": ("ONE ADDRESS", "past every threshold",
              "CUSTOMER CLAIMS", "none of its own", "WHOSE COINS?"),
    "replicate": ("ONE AI ANSWER", "7 billion multiply-adds",
                  "x THOUSANDS", "every computer, the same work",
                  "WHO DOES THE MATH?"),
    "pool": ("THE COIN", "a billion tokens", "THE MONEY", "what buyers paid",
             "TO THE CREATOR", "nothing left to sell into", "A RUG PULL"),
    "timeline": ([("2009", "The first block is mined"),
                  ("2024", "Spot funds list in the US")], "WHY GAPS MATTER"),
    "race": ([("Claude", [100, 96, 98, 103], "\U0001F916", (217, 119, 87)),
              ("Whales", [100, 104, 99, 97], "\U0001F40B", (96, 165, 250))], [1, 3], "THE RACE"),
    "chart": ([12, 26, 58, 77, 64], "THE SHAPE", 3, "the turn"),
    "map": ([("Switzerland", 0.5, 0.34), ("Singapore", 0.76, 0.62)],
            "WHERE THE RULES ARE"),
    # `anatomy` requires a picture, but unlike `callout` it takes it as the
    # `picture=` keyword `Shot` already carries - so the payload is just the
    # parts and the title, exactly as a project script writes it.
    "anatomy": ([("The jaw joint", 0.65, 0.45, "l"),
                 ("Your ear canal", 0.70, 0.42, "r")], "THE NEIGHBOURHOOD"),
    "spectrum": ((3400, 5200), "NOTCHED AUDIO", "cut around your tone", "notch"),
    # (first ear, second ear, title, note): portrait-safe.
    "audiogram": ([10, 10, 15, 15, 20, 25], [10, 15, 25, 40, 55, 60],
                  "AN EXAMPLE", "the gap"),
    # A still, a missing clip (drawn as its label) and a text card: the three
    # kinds of card the strip takes.
    "reel": ([("<photo>", "Day 1"), ("missing.mp4", "Day 2"), (None, "Day 30")],
             "THIRTY DAYS"),
    "spotlight": ("<photo>", [(None, ""), ((0.2, 0.2, 0.6, 0.6), "Detail"),
                              (None, "")], ""),
    "post": ("post", {"name": "Example Author", "handle": "@example",
                      "date": "1 Jan 2020",
                      "text": "A sample post whose [key phrase] is highlighted."},
             "WHAT THEY WROTE"),
    # (keys, need, result, title, gone): landscape only for now.
    "quorum": ([("YOU", "at home"), ("SECOND DEVICE", "another safe"),
                ("A LAWYER", "in escrow")], 2, "COINS MOVE", "TWO OF THREE", 0),
    # (shown, real, signers, title, heads): portrait-safe.
    "blindsign": ([("Action", "Routine transfer"), ("To", "Hot wallet")],
                  [("Action", "Replace wallet code"), ("To", "Attacker")],
                  ["SIGNER", "CEO"], "WHAT THEY SAW"),
    # (question, yes, title, outcome): portrait-safe.
    "shares": ("Will it happen by 31 Dec?", 62, "ONE QUESTION", "YES"),
    "stake": (("Tether", "issuer of USDT"), [(200, "$200B", "Forbes' valuation"), (500, "$500B", "a higher valuation")], [("Giancarlo Devasini", 0.45, "$89.3B"), ("Paolo Ardoino", 0.19, "$38B")], "A STAKE TIMES A GUESS"),
    # (wallet, attacker, link, drained, deposits, title): portrait-safe.
    "sweep": (("HOT WALLET", "ETHEREUM"), ("ATTACKER CONTRACT", "SWEEPER"),
              "50 SIGNED AUTHORIZATIONS", "EMPTY IN 3 MIN 24 S",
              ["20:41", "20:59", "21:04", "21:44"], "ONE TRANSACTION"),
    # (entropy, title): portrait-safe.
    "mnemonic": ("8f3a0c2e5b7d9146a1c3e5f708192a3b", "TWELVE WORDS"),
    # (image, word, line): a ready RGBA cutout, so no model is needed here.
    "behind": ("<cutout>", "ETHEREUM", "The world computer"),
    # (real, fake, title, ends): portrait-safe.
    "lookalike": ("0x4b9e1c7d2a3f8e6b5c0d9a1f7e2b3c4d5a6e7f8b",
                  "0x4b9e5f20c8a1d7e3b96f0c2a4d8e1b7f3c9a7f8b",
                  "THE LOOK-ALIKE", (4, 4)),
    # (drops, title, drain): two batches, then the floor opens.
    "pile": ([(12, "Buyers pay in", "$"), (8, "More buyers")], "WHERE IT GOES",
             "Liquidity pulled"),
    # (meant, attacker, places, title, verdict): portrait-safe.
    "relay": ("1Kp7vQ2mXz9LrT4wBn6cHd8yFs3aJe5gUq",
              "19g9rZcPeiz8rUvyWpTRyXXhPnjsWrc3kW",
              ["The page", "Your wallet app", "Your hardware wallet"],
              "ONE ADDRESS, THREE SCREENS",
              ("EVERY SCREEN MATCHES", "THE ATTACKER'S ADDRESS")),
    # (lines, title): portrait-safe.
    "airgap": ([("Send", "0.5 BTC"), ("To", "bc1q7k...9x4f")],
               "SENDING FROM A HARDWARE WALLET"),
    # (you, issuer, bill, kept, yours, verdict, title): portrait-safe.
    "reserve": (("YOU", "hand over a dollar"), ("THE ISSUER", "Tether, Circle"),
                ("US TREASURY BILL", "93 days or less"), "KEEPS THE INTEREST",
                "$0", "BANNED BY LAW", "WHERE THE INTEREST GOES"),
    # (mode, left, middle, right, label, verdict, title): portrait-safe.
    "ponzi": ("ponzi", ("EARLY INVESTORS", "paid 'returns'"),
              ("THE OPERATOR", "Ponzi, Madoff"), ("NEW INVESTORS", "pay in"),
              "'RETURNS'", "COLLAPSES", "HOW A PONZI PAYS"),
    # (title, label): portrait-safe.
    "peers": ("", "NOBODY IN THE MIDDLE"),
    # (you, owner, pool, rule, note, exempt, title): portrait-safe.
    "honeypot": (("YOU", "a SQUID holder"), ("THE CREATORS", "anonymous"),
                 ("THE POOL", "BNB, on PancakeSwap"), "NEEDS MARBLES",
                 "THE GAME NEVER LAUNCHED", "NO RULE FOR THEM",
                 "WHO COULD SELL SQUID"),
    # (rows, items, title, shown): portrait-safe; one item already placed.
    "tiers": ([("Recommended", "doctors should offer it"),
               ("An option", "doctors may offer it"),
               ("Advised against", "not for tinnitus itself", None,
                "Nothing here")],
              [(0, "Hearing aids", "\U0001F9BB"), (1, "Sound enrichment", ""),
               (0, "Talking therapy", "")],
              "THE 2026 GUIDELINE", 1),
    # (cells_label, figure, unit, waves, title, verdict, legend): portrait-safe.
    # (levels, flagged, groups, title, legend): portrait-safe.
    # (rows,): a row's sample is a registered clip name, or None.
    "voice": ([("The robotic read", "slowed down, one line at a time", None),
               ("Today's AI voice", "faster, whole sentences", None)],),
    # (items, title): vertical clips in phone frames; a missing file draws
    # an empty phone.
    "phones": ([("missing.mp4", "7.1s", "Hal Finney."),
                ("missing2.mp4", "28.8s", "Quick check")], "TWO SHORTS"),
    # (tiles, title): other beats, each in a tile.
    "wall": ([("stat", ("1.1M", "coins", "never moved")),
              ("airgap", ([("Send", "0.5 BTC"), ("To", "bc1q7k...9x4f")], "AIRGAP"))],
             "THE LIBRARY"),
    "diary": ([5, 4, 9, 3, 5, 8, 4], [2, 3],
              [("REMEMBERED", "the bad day with it", [2]),
               ("FORGOTTEN", "the bad day without", [5])],
              "A WEEK - AN EXAMPLE", ("the suspect", "brighter = louder")),
    "breach": ("5,200+ ADDRESSES", 1816, "BTC", 4, "COLDCARD, 2026", "DRAINED",
               "1 square = 25 addresses"),
    # (kind, text, note, value, pips, label): a count with its pips.
    "lesson": ("count", "mistakes", "that mattered most", "5", True),
    # (cover, title, note, facts, kicker): a square cover, whole.
    "book": ("<photo>", "Stop Making AI Slop", "Why most AI videos die in seven seconds",
             ["14 chapters", "62:49"], "Book three"),
    # (groups, title): article titles flowing into a cover.
    "distill": ([(["Why does tinnitus get louder at night?", "Brown noise vs white noise",
                   "Can your jaw cause tinnitus?"], "<photo>", "96 articles", "1 book")],
                "YEARS OF ARTICLES"),
    # (rows, title): two versions of a line, what differs marked.
    "diff": ([("On the cover", "Why Your Ears Ring"),
              ("In the form", "The No-Nonsense Guide to Why Your Ears Ring")],
             "ONE SUBTITLE, TWO VERSIONS"),
    "ask": ("\U0001F575\uFE0F", "Is there an honest way?"),
    "playtime": ([("<photo>", 3454, "57:34"), ("<photo>", 3824, "63:44")], "PLAYTIME"),
    "shelf": ([("<photo>", "Book one"), ("<photo>", "Book two")], "ONE OF A KIND"),
    "drop": (["<photo>", "<photo>"], [("<photo>", "Spotify")], "WHERE THEY ARE"),
    "chat": ([("me", "fix it pls"), ("ai", "Fixed. Added to the notes.", "\u2705")],
             {"me": ("<photo>", "Me", "right"), "ai": ("<photo>", "Claude", "left")}),
    "tiles": ([("~1 h", "an hour long", "\u23F1\uFE0F"), ("13", "chapters", "\U0001F4DA")],
              "THE SHAPE"),
    "ratio": ([("The draft", 5, "roughly half", "wrong"),
               ("The studies", (1, 2), "one in ten to one in five", "right")], "ONE CLAIM"),
    "say": (["Across five books,", "342 checked claims."], ["342"]),
    "searchbar": ("how to earn money with audiobooks", "<photo>"),
    "scene": ([{"kind": "pill", "text": "What is big? 😏", "x": .3, "y": .3, "rot": -6,
                "at": ("r", 0), "strike": ("r", 1)},
               {"kind": "text", "text": "Not enough storage.", "type": True, "until": ("r", 1)},
               {"kind": "badge", "text": "Disk full", "at": ("r", 1), "enter": "stamp"},
               {"kind": "card", "number": 1, "icon": "🔁", "title": "Built again",
                "sub": "build caches", "x": .7, "at": ("r", 0), "highlight": ("r", 1)},
               {"kind": "bubble", "text": "What made this?", "x": .5, "y": .8, "at": ("r", 1)},
               {"kind": "flyers", "at": 0.0, "until": ("r", 1)},
               {"kind": "arrow", "x": .5, "y": .9, "at": ("r", 1)}], "", 2),
}


def test_every_beat_has_a_payload():
    """A beat added without a test payload fails here rather than silently."""
    assert set(PAYLOADS) == set(BEATS), (
        f"missing: {sorted(set(BEATS) - set(PAYLOADS))}, "
        f"stale: {sorted(set(PAYLOADS) - set(BEATS))}")


# `Callout` is the one beat that needs a file on disk. Any real image will
# do - it is cropped and dimmed - so the brand's own beat ground stands in
# rather than the test writing a temporary PNG.
PHOTO = Path(__file__).resolve().parents[1] / "assets/brand/beat-ground-crypto.jpg"


def _cutout() -> Path:
    """`PHOTO` with an alpha: an upright ellipse standing in for a person.

    A drawn matte is used as given (`vision.alpha_of`), which is what lets
    `behind` render here without the matte model installed.
    """
    import tempfile
    from PIL import ImageDraw
    out = Path(tempfile.gettempdir()) / "va-test-cutout.png"
    if not out.exists():
        im = Image.open(PHOTO).convert("RGBA")
        a = Image.new("L", im.size, 0)
        w, h = im.size
        ImageDraw.Draw(a).ellipse([w * 0.38, h * 0.08, w * 0.62, h * 1.2], fill=255)
        im.putalpha(a)
        im.save(out)
    return out


CUTOUT = _cutout()


def _payload(name):
    def sub(v):
        if v == "<photo>":
            return PHOTO
        if v == "<cutout>":
            return CUTOUT
        if isinstance(v, list):             # `reel` nests its media in items
            return [tuple(PHOTO if x == "<photo>" else x for x in it)
                    if isinstance(it, tuple) else PHOTO if it == "<photo>" else it
                    for it in v]
        if isinstance(v, dict):             # `chat`'s people: avatar first
            return {k: tuple(PHOTO if x == "<photo>" else x for x in t)
                    if isinstance(t, tuple) else t for k, t in v.items()}
        return v
    return tuple(sub(v) for v in PAYLOADS[name])


# Beats whose picture is the `picture=` keyword rather than part of the
# payload. `callout` takes its photo positionally; `anatomy` does not.
PICTURE_KW = {"anatomy"}


def _build(name, brand, frame):
    # `logos` draws the site's own exchange cards and raises on a missing one,
    # by design. On a machine without the crypto-wiki checkout at
    # ~/Coding/crypto-wiki that is a missing sibling repo, not a beat bug.
    if name == "logos" and not BEATS["logos"].DIR.is_dir():
        pytest.skip(f"no crypto-wiki checkout at {BEATS['logos'].DIR}")
    n = item_count(name, _payload(name))
    hold = 9.0
    # Reveals spaced the way a real narration would land them, which is what
    # `due`, `span_p` and `marked` all read.
    reveals = [0.9 + i * 1.5 for i in range(n)] or None
    marks = [r + 0.6 for r in reveals] if reveals else None
    payload = _payload(name)
    extra = {"picture": PHOTO} if name in PICTURE_KW else {}
    return BEATS[name](*payload, brand=brand, frame=frame,
                       reveals=reveals, marks=marks, start=0.0, hold=hold,
                       **extra)


@pytest.mark.parametrize("name", sorted(PAYLOADS))
@pytest.mark.parametrize("f", [0.0, 0.5, 1.0])
def test_beat_renders_landscape(name, f):
    """The smoke test. Three values of `f` cover the entrance, the middle and
    the settled state - most timing bugs land in exactly one of them."""
    pic = _build(name, CRYPTO, LANDSCAPE).draw(f)
    assert isinstance(pic, Image.Image)
    assert pic.size == LANDSCAPE.size
    assert pic.mode == "RGB"


@pytest.mark.parametrize("name", sorted(PAYLOADS))
def test_beat_renders_on_both_brands(name):
    """A beat that reads `brand.primary` but hard-codes anything else shows up
    here: tinnitushelp.me's palette is a different shape from thecrypto.wiki's
    (a light accent on plum, not gold on near-black)."""
    assert _build(name, TINNITUS, LANDSCAPE).draw(0.7).size == LANDSCAPE.size


# The portrait layouts are a separate code path in several beats - `steps`
# turns its track ninety degrees, `logos` lays a 2x2 - and that path has no
# coverage at all from the landscape cases above.
PORTRAIT = ["chapter", "checklist", "stat", "quote", "grid", "steps", "logos",
            "timeline", "chart", "race", "map", "spectrum", "dial", "diagram", "reel",
            "post", "spotlight", "behind", "pile", "audiogram", "airgap",
            "breach", "diary", "reserve", "ponzi", "peers", "honeypot", "tiers"]


@pytest.mark.parametrize("name", PORTRAIT)
def test_beat_renders_vertical(name):
    assert _build(name, CRYPTO, VERTICAL).draw(0.6).size == VERTICAL.size


@pytest.mark.parametrize("name", sorted(PAYLOADS))
def test_item_count_is_stable(name):
    """`item_count` sizes the `reveals` list `build` hands the beat. If it
    disagrees with what the beat actually reveals, items land on the wrong
    words - silently, because nothing raises."""
    n = item_count(name, _payload(name))
    assert isinstance(n, int) and n >= 0


def test_item_count_rejects_an_unknown_beat():
    with pytest.raises(ValueError, match="unknown beat"):
        item_count("nonesuch", ())


def test_dial_top_relabels_the_scale():
    """A 0-10 self-rating must not print the 0-100 index's numerals. The marks
    stay on the quarters; only the quarters that are whole numbers of `top`
    get a numeral, and the payload's fifth element is what sets it."""
    bands = [("Quiet", 0.4, "#ffdab9"), ("Loud", 1.0, "#e76f51")]
    ten = BEATS["dial"](bands, 0.8, "a deadline", "T", 10, brand=TINNITUS)
    assert ten.tick_labels() == [(0.0, "0"), (0.5, "5"), (1.0, "10")]
    hundred = BEATS["dial"](bands, 0.8, "", "T", brand=TINNITUS)
    assert [t for _, t in hundred.tick_labels()] == ["0", "25", "50", "75", "100"]
    assert item_count("dial", (bands, 0.8, "a deadline", "T", 10)) == 2


def test_chart_marker_changes_the_reveal_count():
    """The one `item_count` rule with a branch in it: a chart with no marked
    moment is one reveal, not two, and a script that got two would have its
    caption timing shunted a line late."""
    assert item_count("chart", ([1, 2, 3], "t", 1, "n")) == 2
    assert item_count("chart", ([1, 2, 3], "t", None, "")) == 1


def test_spectrum_sounds_reveal_one_per_sound():
    """A list of bands is the sounds mode: the floor, then one reveal per
    sound. A count of 2 would put every sound after the first on the wrong
    words. It renders in both frames, because the Short uses it."""
    sounds = [(5500, 7000, "RINGING"), (3000, 12000, "HISSING"),
              (110, 220, "HUMMING")]
    assert item_count("spectrum", (sounds, "T", "", "peak")) == 4
    for frame in (LANDSCAPE, VERTICAL):
        beat = BEATS["spectrum"](sounds, "T", "", "peak", brand=TINNITUS,
                                 frame=frame, reveals=[0.5, 2.0, 3.5, 5.0],
                                 start=0.0, hold=7.0)
        for f in (0.1, 0.4, 0.6, 0.95):
            assert beat.draw(f).size == frame.size


# --- the package surface ---------------------------------------------------
#
# `beats` was one 3,124-line module until 2026-09-27. Splitting it into
# families changed no pixel, but it did turn one import site into seven, and
# the way that breaks later is quiet: a beat gets added to a family module and
# never reaches `BEATS`, or a helper stops being re-exported and some caller
# three modules away fails at render time rather than at import.

def test_every_beat_class_is_registered():
    """A class defined in a family module but missing from `BEATS` is a beat
    nobody can reach from a shot list."""
    import importlib
    import inspect

    from video_automation.longform import beats as pkg
    from video_automation.longform.beats.base import Beat

    defined = set()
    for fam in ("column", "wide", "scale", "plot", "annotate", "reel", "post",
                "spotlight", "blindsign", "shares", "sweep", "mnemonic", "stake",
                "behind", "pile", "lookalike", "airgap", "relay", "breach", "diary",
                "voice", "wall", "phones", "lesson", "book", "story",
                "reserve", "ponzi", "peers", "honeypot", "tiers", "scene"):
        mod = importlib.import_module(f"video_automation.longform.beats.{fam}")
        for obj in vars(mod).values():
            # `obj.__module__` filters out the names each family imports from
            # a sibling's parent - only classes actually defined here count.
            if (inspect.isclass(obj) and issubclass(obj, Beat)
                    and obj is not Beat and obj.__module__ == mod.__name__):
                defined.add(obj)

    missing = defined - set(pkg.BEATS.values())
    assert not missing, ("defined but not in BEATS: "
                         f"{sorted(c.__name__ for c in missing)}")
    # And the other way: a registry entry pointing at nothing real.
    assert set(pkg.BEATS.values()) == defined


@pytest.mark.parametrize("name", [
    # what the rest of the repo imports from here, by name. Each one was a
    # working import before the split and has to stay one.
    "Beat", "BEATS", "item_count", "make_beat", "Checklist",
    "DRAW", "POP", "RISE", "_font", "_display", "_mark_bottom",
    "_round_corners", "_smooth", "_unit", "_hex",
])
def test_the_old_module_surface_is_still_importable(name):
    from video_automation.longform import beats as pkg
    assert hasattr(pkg, name), f"{name} is no longer importable from beats"


def test_no_family_module_imports_another():
    """The families are siblings; shared code goes in `base`. A family
    importing a family is the first step back to one 3,000-line file."""
    from pathlib import Path

    import video_automation.longform.beats as pkg

    fams = ["column", "wide", "scale", "plot", "annotate"]
    root = Path(pkg.__file__).parent
    for fam in fams:
        src = (root / f"{fam}.py").read_text()
        for other in fams:
            if other != fam:
                assert f"from .{other} import" not in src, \
                    f"{fam}.py imports {other}.py - put the shared part in base.py"


def test_timeline_places_bc_dates_before_ad_ones():
    """The tinnitus history runs from "c. 1550 BC" to "Today"; read for its
    first four digits alone, the papyrus landed at AD 1550."""
    from video_automation.longform.beats.plot import Timeline
    assert Timeline._year("c. 1550 BC") == -1550.0
    assert Timeline._year("c. 400 BC") == -400.0
    assert Timeline._year("1543") == 1543.0
    assert Timeline._year("Today") > 2000
    assert Timeline._year("Feb 2026") == 2026 + 1 / 12


@pytest.mark.parametrize("frame", [LANDSCAPE, VERTICAL], ids=["16x9", "9x16"])
def test_behind_without_cutout_runs_no_matte(frame, monkeypatch):
    """`cut=False` shows the photo whole with the word on top: the matte model
    is never asked for, and a plain RGB photo is enough (2026-11-06)."""
    from video_automation.core import vision
    from video_automation.longform.beats.behind import Behind, _LAYERS

    def boom(*a, **k):
        raise AssertionError("cut=False must not run the matte")
    monkeypatch.setattr(vision, "matte", boom)
    _LAYERS.clear()
    b = Behind(PHOTO, "OFFLINE", "a line", "fly", None, False, brand=CRYPTO,
               frame=frame, start=0.0, hold=4.0, reveals=[0.2, 2.0])
    assert (b.person[:, :, 3] == 0).all()
    for f in (0.0, 0.3, 0.9):
        assert b.draw(f).size == frame.size
    with pytest.raises(ValueError):
        Behind(PHOTO, "OFFLINE", "", "rise", None, False, brand=CRYPTO,
               frame=frame, start=0.0, hold=4.0)


def test_post_words_keep_punctuation_after_a_highlight():
    """`[...stocks], bringing` drew as "stocks ," - the comma split off the
    highlighted run into a word of its own (tokenized-stocks, 2026-11-07)."""
    from video_automation.longform.beats.post import _words
    assert _words("SEC [clears path for tokenized stocks], bringing") == [
        ("SEC", False), ("clears", True), ("path", True), ("for", True),
        ("tokenized", True), ("stocks,", True), ("bringing", False)]
    assert _words("on brink of [second bailout] for banks")[-2:] == [
        ("for", False), ("banks", False)]


def test_spotlight_label_stays_in_frame():
    """A label never leaves the frame, whatever the ring does (2026-11-21:
    IT WOULD HAVE AGREED went off the top of `optimizely-hack` at 0:15)."""
    from video_automation.core.frame import LANDSCAPE, VERTICAL
    from video_automation.longform.beats import Spotlight
    img = Path(__file__).resolve().parents[1] / "assets/crypto/hardware-wallet/trezor-confirm.jpg"
    for fr in (LANDSCAPE, VERTICAL):
        b = Spotlight(img, [((0.27, 0.36, 0.73, 0.68), "It would have agreed")],
                      snap_to=False, brand=CRYPTO, frame=fr, start=0.0,
                      hold=8.0, reveals=[0.0])
        W, H = b.frame.size
        for ring in [(-50, -50, W + 50, H + 50), (0, 0, W, H - 5),
                     (W - 40, 10, W + 400, 80), (20, H * 0.4, W * 0.6, H * 0.9)]:
            x0, y0, x1, y1 = b.label_box("It would have agreed", ring)
            assert 0 <= x0 and x1 <= W and 0 <= y0 and y1 <= H, (fr, ring)
        # and the framing leaves it room under the ring for the whole hold
        for t in (1.0, 4.0, 7.9):
            cx, cy, s, focus, _ = b.camera(t)
            (rx0, ry0, rx1, ry1), lab = focus
            sy1 = H / 2 + (ry1 * b.ih - cy) * s + W * 0.012
            sy0 = H / 2 + (ry0 * b.ih - cy) * s - W * 0.012
            _, ly0, _, ly1 = b.label_box(lab, (0, sy0, 10, sy1))
            assert ly0 >= sy1, (fr, t)               # under, not over the ring


def test_short_factory_keeps_the_ruled_ground():
    """A Short's `Shot(ground="grid")` beat draws on the ruled ground, as the
    long form's does - the Short builder dropped `ground` until 2026-11-25."""
    from video_automation.core.frame import VERTICAL
    from video_automation.crypto.build import _short_factory
    from video_automation.crypto.shots import Shot
    sh = Shot(graphic="ponzi", ground="grid", payload=_payload("ponzi"))
    sh.start, sh.hold = 0.0, 6.0
    beat = _short_factory(sh, VERTICAL, CRYPTO)
    assert beat.ground == "grid"
