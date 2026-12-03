"""The one Short for clean-storage: the long form's opening, then each step.

His brief (2026-12-01): "only one short with the highlights, build it in a
way where the structure makes sense". The first cut went from the full disk
straight to "the worst part" and lost what we were doing about it; his
second review (2026-12-02): "use the complete first 30 seconds of the
current structure ... after this add quick part of each step with the most
important and interesting points ... keep the short under 90 seconds".

So: the long form's whole opening (the warning, the quick fix, the warning
back, the real problem, why a developer's disk fills, the skill and its
proof), then one beat per chapter - the question to ask, the skill's first
scan, the three groups, the plan and the rule, the cache that grows back
and the fix - and one point said plainly at the end: no more guessing.

Every line is one he already read; the voice runs at the long form's speed
(`speed="long"`). The Mac / Windows line was left out to stay under 90 s.

Run: `PYTHONPATH=. .venv/bin/python projects/oktai-short/clean-storage.py`
"""

import importlib.util
from pathlib import Path

from video_automation.core import screenplay as sp
from video_automation.crypto.shots import Shot
from video_automation.oktai import build_short, from_long, screen
from video_automation.oktai.react import Overlay

_spec = importlib.util.spec_from_file_location(
    "clean_storage_long", Path(__file__).resolve().parents[1] / "oktai-long/clean-storage.py")
LONG = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(LONG)

NAME = LONG.NAME
# A different angle from the long form's search title: the proof number
# and the story (2026-12-02).
TITLE = "My Mac Was 99% Full. So I Built an AI Skill."

KEYS = [
    # The opening, as in the long form.
    "You want to export a video",
    "You open the storage settings",
    "You delete a few downloads",
    "A few weeks later",
    "The worst part is not the full disk",
    "I'm a developer",
    "So I built an AI skill for it",
    # One beat per chapter.
    "So the question is not",                       # why it fills up
    "When I ask it to clean my storage",            # the skill
    # The scan with the GIF and the flying files, for the plan's terminal
    # (his third review: "replace the part with the terminal with 1:35-1:55
    # from the long") - in the long form's order, before the groups.
    "It checks how much space is free",
    "It finds build caches",
    "After the scan",                               # what can go
    "Only when I approve the plan",                 # the plan
    "A Gradle cache was saved inside a project",    # why it comes back
    "Deleting it frees space for a while",
    "Find the setting behind it",
    "Then, when your storage gets full again",      # the point
]
SENTENCES, SHOTS, GAPS = from_long(LONG.SECTIONS, KEYS)


def at(key: str) -> int:
    return KEYS.index(key)


# Screens recorded for the tall frame, their lines short enough for it.
GRADLE_V = LONG.term([sp.cmd("grep 'Real example' SKILL.md", prompt="$ ", cps=40),
                      sp.out(LONG._wrap(LONG._skill("Real example", 1), 34), secs=0.6)],
                     viewport=(620, 700))
# The typing clip in a window, not cropped to the tall frame, the settings
# screenshot sliding in over it (his third review).
SHOTS[at("You open the storage settings")] = LONG.scene([
    {"kind": "video", "src": LONG.TYPING, "window": True, "w": .92, "x": .5, "y": .60,
     "dur": 7.0, "enter": "fade", "at": 0.0},
    {"kind": "image", "src": LONG.ASSETS / "storage-settings-light.webp", "w": .86, "x": .5,
     "y": .27, "radius": 14, "border": 4, "enter": "from_top", "at": ("r", 0, .25),
     "sound": "swish_soft"},
], 2)
# The scan: the long form's GIF, files and tags, without the talk that
# follows it there.
TAGS_V = [(.26, .60), (.74, .64), (.30, .70), (.70, .74)]
_scan = []
for L in LONG.ANALYZE_SCENE.payload[0]:
    at_ = L.get("at")
    if isinstance(at_, tuple) and at_[0] == "r" and at_[1] >= 6:
        continue
    L = {k: v for k, v in L.items() if k not in ("until", "exit")}
    if L["kind"] == "gif":
        L["v"] = {"w": .80, "x": .5, "y": .36}
    elif L["kind"] == "badge":
        L["v"] = {"x": .74, "y": .13}
    elif L["kind"] == "pill":
        k = at_[1] - 2
        L["v"] = {"x": TAGS_V[k][0], "y": TAGS_V[k][1], "size": 44}
    _scan.append(L)
SHOTS[at("It checks how much space is free")] = LONG.scene(_scan, 6)
SHOTS[at("A Gradle cache was saved inside a project")] = screen(
    NAME, "gradle-v", GRADLE_V, vertical=True, zoom=1.0, idle=1.0)
# The three groups, all lit - the line says "sorts everything into groups" -
# and in the middle of the frame (his third review: "bring the cards to the
# center").
GROUPS_V = LONG.scene([{**{k: v for k, v in L.items() if k not in ("highlight", "dim")},
                        "v": {**L["v"], "y": .50}}
                       for L in LONG.GROUPS.payload[0]], 2, "THREE GROUPS")
SHOTS[at("After the scan")] = GROUPS_V
# The chapter lead's long pause is the long form's way into a chapter.
GAPS[at("After the scan")] = 0.4
# A second more for the caches to land (his fourth review).
GAPS[at("I'm a developer")] = LONG.Pause(1.4)

# Drawn screens cut, as in the long form (`plan.lay_out`): the Short's engine
# fades them through each other, two layouts of type at once (2026-12-03).
for a_, b_ in zip(SHOTS, SHOTS[1:]):
    if a_ is not None and b_ is not None and a_.graphic and b_.graphic and a_.xfade is None:
        a_.xfade = 0.0

PINS = LONG.PINS
DROPS = LONG.DROPS

# Not on "You open the storage settings": in 9:16 the camera's place is the
# captions' place, and a clip shows its captions (2026-12-02, the first
# build put his face over them).
FACE = [("The worst part is not the full disk", 5.0),
        ("Only when I approve the plan", 4.0)]

# The memes as in the long form, laid out for the tall frame (`v`).
# The let-down meme under the three steps, not over them (his note: "just
# add the annoyed meme under the 3"), and "It's important, bruh" in the
# empty bottom of the Gradle terminal, above the captions.
LETDOWN_V = [{**LONG.LETDOWN_MEME[0], "v": {"w": .62, "x": .5, "y": .80}}]
IMPORTANT_V = [{**LONG.IMPORTANT_STICKER[0], "loop": True,
                "v": {"w": .56, "x": .5, "y": .53}}]
OVERLAYS = [
    Overlay("the warning is back.", LONG.AGAIN_MEME, dur=LONG.MEME_DUR, before=1.12),
    Overlay("the warning is back.", LONG.BOOM, dur=LONG.BOOM_DUR, full=False,
            before=1.12 - (LONG.BOOM_DUR - LONG.BOOM_PEAK)),
    Overlay("A Gradle cache was saved inside a project,", IMPORTANT_V, full=False,
            anchor="start", offset=0.4, until="Deleting it frees space for a while."),
    Overlay("But it grows back with every build.", LETDOWN_V, full=False, anchor="start",
            offset=1.0, until="Find the setting behind it,"),
]


def main() -> None:
    out, total = build_short(SENTENCES, SHOTS, NAME, face=FACE, hook=4.5, last=None,
                             gap=GAPS, opener_holds=True, emblem="chart", window=None,
                             pins=PINS, drops=DROPS, free=True, speed="long",
                             cam=LONG.CAM | {"round_": 300},
                             music=str(LONG.music.track("oktai-bed-pads")))
    from video_automation.oktai import react
    from video_automation.oktai.build import _find
    react.apply(out, _find(NAME, "recording"), OVERLAYS)
    out.with_suffix(".txt").write_text(
        TITLE + "\n\n" + "\n".join(" ".join(c if isinstance(c, str) else c[1] for c in s)
                                   for s in SENTENCES) + "\n")
    print("RENDERED", out, round(total, 2))


if __name__ == "__main__":
    main()
