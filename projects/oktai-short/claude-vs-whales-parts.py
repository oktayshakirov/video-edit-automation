"""The four Shorts of claude-vs-whales, a series in parts (his notes, 2026-12-09).

The first set (three Shorts on one shared ten-second opening) was replaced by
his plan: the long form cut into four parts, each but the last ending on a
whoosh into a big PART N card that sends the viewer to the next one.

* `part1` - the rules: the long form's first 0:53 as it is (the opening, "Day
  zero. Here are the rules." and the five rules), then PART 2.
* `part2` - the race: "I gave Claude 1,000 dollars, and let it trade crypto
  for 30 days" (the first five seconds), then day one through "But was it
  skill, or was it luck?" (2:59 in the long form), then PART 3.
* `part3` - the whales: the opening's two lines, what whales are, the five,
  the idea and make it rain, 42% and -39%, Algovibes, "a great month told me
  almost nothing about the next one", then PART 4.
* `part4` - the bots: the first five seconds, then from "I ran the same 30
  days with 10,000 bots" (3:29; "Now Claude." left out) to "But as a test,
  yes." (4:44), ending on the "One good month doesn't make a good trader"
  screen, with its line.

Every line is one he read for the long form (`oktai.from_long`); the
Hyperliquid page is the long form's take, cut again for 9:16.

Run: `PYTHONPATH=. .venv/bin/python projects/oktai-short/claude-vs-whales-parts.py [part1 ...|all]`
"""

import copy
import dataclasses
import importlib.util
import sys
from pathlib import Path

from video_automation.oktai import build_short, from_long, screen
from video_automation.oktai.react import Overlay

HERE = Path(__file__).resolve().parent


def _load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


LONG = _load(HERE.parent / "oktai-long/claude-vs-whales.py", "claude_vs_whales_long")
NAME = LONG.NAME

# Working titles; the real ones are picked with him before the upload.
TITLES = {
    "part1": "I Gave Claude $1000 to Trade Crypto: The Rules (Part 1)",
    "part2": "Claude vs Crypto Whales vs Bitcoin: 30 Days (Part 2)",
    "part3": "I Copied 5 Crypto Whales for 30 Days (Part 3)",
    "part4": "Was Claude Skilled or Lucky? 10,000 Bots Test (Part 4)",
}

FIRST = "I gave Claude 1,000 dollars, and let"
I_RAN = "I ran the same 30 days"

STORIES = {
    "part1": [
        FIRST, "Another 1,000 copies five", "One of the three lost almost a third",
        "I'll show you Claude's best days",
        "Day zero. Here are the rules.", "There are three accounts", "Claude wrote the code",
        "Claude also doesn't know", "Every three days", "Say it bets 100 dollars",
    ],
    "part2": [
        FIRST,
        "Day one. The challenge starts.", "After the first day", "It mostly bet on falling",
        "Day three. The whales take", "Day five. Claude passes", "Day seven. Claude sees",
        "Week two. And it works.", "After day 11", "Then comes Claude's worst",
        "The next day, Claude takes", "Week three. Claude tries", "It bets on falling prices.",
        "And then prices come down", "In three days, Claude loses", "Week four. The whales",
        "And Claude loses a little", "Day 30. The last day", "Bitcoin falls 10 percent",
        "The three accounts started", "And the funny part", "So Claude won",
        "But was it skill",
    ],
    "part3": [
        FIRST, "Another 1,000 copies five",
        "Whales are traders with a lot of money", "I took the five with the best last month",
        "So the idea is simple", "Let's check the whales first",
        "Another YouTube channel, Algovibes", "So a great month",
        # After the lesson, the line that closes it (2026-12-09: "end short 3 with ...
        # because one good month doesn't make a good trader").
        "Because one good month",
    ],
    "part4": [
        FIRST, I_RAN, "Only 6 out of 100 beat Claude", "That looks like skill",
        "The new bots bet up or down", "Now 84 out of 100 beat Claude",
        "So Claude was bad at picking coins", "I also tried one simple bet",
        "It made 8.1 percent", "Maybe Claude was smart", "And if prices had gone up",
        "So is this challenge worth continuing", "Question one", "In a contest called Alpha Arena",
        "Question two", "Question three", "Another creator, BentoBoi", "The next test was crypto",
        "And remember my 10,000", "Any of them could make", "So is it worth doing",
        # The screen he asked to end on, with its line (2026-12-09).
        "Because one good month",
    ],
}

# The PART card at the end: a whoosh, the big part number, where to find it.
END = 2.5
COIN = 6        # part 2: the coin's card in the chapter reel
# The silence after the last word (`tail`; the last gap is not used): the PART card
# shows for its last ~2.1 s, so it starts after the voice, not on "trader." (part 3),
# and part 2's coin lands first (~3 s after "luck?").
TAIL = {"part2": 5.1, "part3": 2.8}
YELLOW, RED = (255, 214, 10), (235, 64, 52)
NEXT = {
    "part1": ("PART 2", "Day one - on my channel"),
    "part2": ("PART 3", "The whales - on my channel"),
    "part3": ("PART 4", "10,000 bots - on my channel"),
}


def end_card(part: str) -> Overlay:
    title, sub = NEXT[part]
    return Overlay(LAST_CAPTION[part], [
        {"kind": "badge", "text": "Watch next", "size": 72, "x": .5, "y": .27, "rot": -3,
         "enter": "stamp", "at": 0.25, "sound": "pop_oktai"},
        {"kind": "text", "text": title, "size": 250, "color": YELLOW, "y": .46, "at": 0.05,
         "enter": "stamp", "sound": "whoosh", "sub": sub, "sub_size": 60}],
        # A hair past the last caption's end: it runs to the video's last frame.
        dur=END, full=True, before=-0.4)


LAST_CAPTION = {
    "part1": "If the price goes up, it loses.",
    "part2": "or was it luck?",
    "part3": "doesn't make a good trader.",
}


# The rules' pseudo code for a tall screen: the long form's take is 960 wide and its
# lines ran off both sides of the 9:16 cut, so the same lines, narrower - the comments on
# their own line - in a screen sized for the Short.
_sp, (_K, _V, _C, _G, _R, _O) = LONG.sp, (LONG._K, LONG._V, LONG._C, LONG._G, LONG._R, LONG._O)
RULES_V = _sp.Terminal([
    _sp.cmd("claude write rules", prompt="~/challenge $ ", cps=32),
    _sp.out(f"{_K}start_money{_V} = {_G}$1,000{_V} each\n"
            f"{_K}winner{_V} = most money on day 30", secs=0.3),
    _sp.out(f"{_C}# before the first trade{_V}\n{_K}lock{_V}(rules) 🔒", secs=0.05),
    _sp.out(f"{_K}if{_V} {_O}claude{_V}.changes(rules):\n"
            f"    say({_R}\"Nice try.\"{_V}) ❌", secs=0.4),
    _sp.wait(0.45),
    _sp.out(f"{_K}for every{_V} trade:\n"
            f"    pay(fee) 💸\n{_C}# the exchange always wins{_V}", secs=0.3)],
    viewport=(520, 470), font=24, lead=0.2, tail=10.0)


def _cut_short(o):
    # The long form's Hyperliquid cover runs until "I checked 600 accounts", a line this Short
    # leaves out: here the screen gives way at "I took the five".
    if o.until == "I checked 600 accounts":
        return dataclasses.replace(o, until="I took the five")
    return o


def _keep(*after):
    return [o for o in LONG.OVERLAYS if o.after in after]


OVERLAYS = {
    "part1": [],
    "part2": _keep("And then prices come down again.", "And it works.",
                   "Prices jump, and it loses 38 dollars.", "and it could look great."),
    "part3": [_cut_short(o) for o in _keep("Hyperliquid", "and make the same money.")],
    "part4": _keep("Now 84 out of 100 beat Claude."),
}


def _i_ran():
    """"Now Claude. I ran the same 30 days with 10,000 bots. ..." without "Now Claude.": the
    sentence from its second caption, the robots from the shot's first frame (a `drop`
    falls from above the tall frame, off screen for 0.3 s), every later reveal one earlier."""
    sents, shots, gaps = from_long(LONG.SECTIONS, ["Now Claude."])
    sent, shot = sents[0][1:], copy.deepcopy(shots[0])
    layers, title, n = shot.payload
    k = 0
    for L in layers:
        if L.get("char") == "🤖" and L.get("enter") == "drop":
            L["at"], L["enter"] = 0.05 + k * 0.06, "pop"
            k += 1
        elif isinstance(L.get("at"), tuple) and L["at"][0] == "r":
            r = L["at"]
            L["at"] = ("r", max(0, r[1] - 1)) + tuple(r[2:])
    shot.payload = (layers, title, n - 1)
    return sent, shot, gaps[0]


def lines(story: str):
    keys = STORIES[story]
    sents, shots, gaps = from_long(LONG.SECTIONS, keys, extra={I_RAN: _i_ran()})
    for k, key in enumerate(keys):
        if key == "Whales are traders with a lot of money":
            # The long form's take, framed for 9:16.
            shots[k] = screen(NAME, "leaderboard", LONG.LEADERS, vertical=True, idle=1.0)
        if key == "Claude wrote the code":
            # The terminal take, cut for 9:16 - cropped, its lines ran off both sides.
            shots[k] = screen(NAME, "rules", RULES_V, vertical=True, idle=1.0)
        if key == "So is it worth doing":
            # The Short's checklist draws no emoji ("To get rich 🤑" came out with a box).
            items, *rest = shots[k].payload
            shots[k].payload = ([(t.replace(" 🤑", ""), ok) for t, ok in items], *rest)
        if key == "But was it skill" and story == "part2":
            # The coin plays out - spinning, then lying flat - before the PART card
            # (2026-12-09: "leave the spinning coin ... play until the end"). The slow
            # motion at 3.5x lands it ~2.5 s after "luck?".
            items, title, enter, emerge, path, opts = shots[k].payload
            items = list(items)
            items[COIN] = (items[COIN][0], items[COIN][1], 1.5)
            shots[k].payload = (items, title, enter, emerge, path,
                                {**opts, "rate": {COIN: 3.5}})
        if key == "Let's check the whales first" and shots[k] is not None:
            # No riser here: it would run under the money song fading out.
            shots[k].sfx = ()
    # (The silence after the last word is `TAIL`; the engine does not use the last gap.)
    gaps[-1] = END + 0.3 if story in NEXT else 1.4
    for a_, b_ in zip(shots, shots[1:]):
        if a_ is not None and b_ is not None and a_.graphic and b_.graphic and a_.xfade is None:
            a_.xfade = 0.0
    return sents, shots, gaps


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    which = list(STORIES) if not args or args[0] == "all" else args
    from video_automation.oktai import react
    from video_automation.oktai.build import _find
    for story in which:
        sents, shots, gaps = lines(story)
        out, total = build_short(sents, shots, NAME, face=[], hook=4.5, last=None, gap=gaps,
                                 opener_holds=True, emblem="chart", window=None,
                                 pins=LONG.PINS, drops=LONG.DROPS, patches=LONG.PATCHES,
                                 tag=story, free=True, speed="long",
                                 **({"tail": TAIL[story]} if story in TAIL else {}),
                                 cam=LONG.CAM | {"round_": 300},
                                 music=str(LONG.music.track("oktai-bed-pads")))
        out.with_suffix(".txt").write_text(
            TITLES[story] + "\n\n" + "\n".join(
                " ".join(c if isinstance(c, str) else c[1] for c in s) for s in sents) + "\n")
        overlays = OVERLAYS[story] + ([end_card(story)] if story in NEXT else [])
        react.apply(out, _find(NAME, "recording"), overlays)
        print("RENDERED", story, out, round(total, 2))


if __name__ == "__main__":
    main()
