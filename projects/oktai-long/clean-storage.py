"""I built an AI skill to clean my computer's storage - OktAI's third long form.

**The message**: a full disk is not the problem, not knowing what is safe
to delete is. A skill that scans first, sorts what it finds, shows a plan
and waits for my OK - then checks the free space really changed.

**Every claim, and where it comes from** (read 2026-12-01):

* The skill: `~/.claude/skills/clean-storage/SKILL.md` (136 lines) and its
  read-only `scripts/scan.sh`. The three groups, the checks before a delete
  (AVD references, lockfiles, running processes), Archives kept by default,
  the never-delete list, the sandbox trap and the `du` vs `df` gap, and the
  Gradle example ("a project's `android/` folder held 21 GB in `caches/`")
  are all its own words.
* The scan on screen is a real run of `scan.sh` on this Mac, 2026-12-01,
  unsandboxed, its output saved in the project folder (`scan.txt`) and read
  from there - nothing typed by hand.
* *Proof of Work*: the last cleanup with the skill took the disk from 99% to
  80% full (2026-11-24, the memory note `mac-disk-is-nearly-full.md`).
* The Claude Code chats are reconstructed from how the skill runs; their
  sizes come from `scan.txt`.

**The look** (2026-12-01, his brief): Sanji Nai-Chien's edits as the model -
a small round camera with a white ring (`facecam.ROUND_RING`, smaller than
our box so less of the room shows), a sound under every move
(`transitions.push_cues`, the camera's pop and swish), keyword cards on the
ground. The bed is new: soft pads (`oktai-bed-pads`, ACE-Step, ours).

**His review of the first cut (2026-12-02)**: 2:10 of lines cut (the video
editor and photographer asides, the permission and sandbox caveats, the
repeats - "there is no tutorial ... the point is to show something cool we
made with AI"); the ground is now the bending grid road his reference had
(`core/road.py`); the screens he described are `beats.scene` layers - the
macOS alerts on his error sound, the GIFs he sent, his memoji asking the
question; his own sounds (`sfx.FILE_SFX`, his pop the default).

**Memes** (`oktai.react.Overlay`): the reactions were not recorded, so the
GIFs and photo he sent - a laptop slammed, his photo growing and "Again?!"
after "the warning is back"; a let-down fan shaking harder under a horror
violin after "it grows back with every build"; "It's important, bruh" over
the protected-files screen. The yes/no is a drawn card.

Run: `PYTHONPATH=. .venv/bin/python projects/oktai-long/clean-storage.py`
"""

import re
import sys
from pathlib import Path

from video_automation.core import logos, music
from video_automation.core import screenplay as sp
from video_automation.core.recorded import Patch, Pause
from video_automation.core.stock import CACHE as STOCK
from video_automation.crypto.shots import Shot
from video_automation.longform import Meta, Section
from video_automation.oktai import build_long, folder, screen, still
from video_automation.oktai.react import Overlay

NAME = "clean-storage"
FORMAT = "explainer"
# The search phrase first, for Mac and Windows users alike (his pick of
# three, 2026-12-03: "free up disk space" on Windows pulls 2-4M views a
# video, the Mac phrases 150-650k; "clean mac with ai" has two videos, 231
# and 562 views), our angle after it.
TITLE = "How to Free Up Disk Space With AI (Mac & Windows)"

# --- the real scan ---------------------------------------------------------------

SCAN = folder(NAME) / "scan.txt"
SKILL = Path.home() / ".claude/skills/clean-storage/SKILL.md"


def _section(head: str, n: int = 12) -> str:
    """The lines of `scan.txt` under a `#### HEAD ####` banner."""
    text = SCAN.read_text() if SCAN.exists() else ""
    m = re.search(r"#+ " + re.escape(head) + r".*?#+\n(.*?)(?=\n#{6,}|\Z)", text, re.S)
    lines = [l.replace(str(Path.home()), "~") for l in (m.group(1) if m else "").splitlines()
             if l.strip()]
    return "\n".join(lines[:n])


def _skill(start: str, n: int) -> str:
    """`n` lines of SKILL.md from the first line starting `start`."""
    lines = SKILL.read_text().splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith(start))
    return "\n".join(lines[i:i + n])


SKILL_DIR = "~/.claude/skills/clean-storage $ "
HOME = "~ $ "


def term(steps, **kw):
    kw.setdefault("viewport", (1120, 630))
    kw.setdefault("lead", 0.3)
    kw.setdefault("tail", 10.0)
    return sp.Terminal(steps, **kw)


def _sub(head: str, n: int = 12) -> str:
    """The lines of `scan.txt` under a `--- head ...` sub-header."""
    lines = [l.replace(str(Path.home()), "~") for l in
             (SCAN.read_text() if SCAN.exists() else "").splitlines()]
    i = next((k for k, l in enumerate(lines) if l.startswith("--- " + head)), None)
    if i is None:
        return ""
    out = []
    for l in lines[i + 1:]:
        if l.startswith("---") or l.startswith("####") or not l.strip():
            break
        out.append(l)
    return "\n".join(out[:n])


def _wrap(text: str, width: int = 78) -> str:
    import textwrap
    return "\n".join(textwrap.fill(l, width) if l.strip() else l for l in text.splitlines())


_DF = [l for l in _section("FREE SPACE", 8).splitlines()
       if l.startswith("Filesystem") or "/System/Volumes/Data" in l and l.startswith("/dev")]
FREE = term([sp.cmd("df -h /System/Volumes/Data", prompt=HOME, cps=34),
             sp.out("\n".join(_DF), secs=0.4)], viewport=(960, 540))
SAFE = term([sp.cmd("bash scripts/scan.sh", prompt=SKILL_DIR, cps=40),
             sp.out("############ SAFE SET (delete freely) ############\n"
                    + _section("SAFE SET", 8), secs=1.4)], viewport=(960, 540))
ARCHIVES = term([sp.cmd("du -sh ~/Library/Developer/Xcode/Archives", prompt=HOME, cps=40),
                 sp.out(_sub("Xcode Archives", 2), secs=0.4)], viewport=(960, 540))
IMAGES = term([sp.cmd("bash scripts/scan.sh", prompt=SKILL_DIR, cps=40),
               sp.out("--- System images installed ---\n" + _sub("System images", 4)
                      .replace("~/Library/Android/sdk/system-images/", ""), secs=0.8)],
              viewport=(960, 540))
# Four of the seven emulators (two are named after other people's
# projects); the command names exactly those four.
_AVDS = ("Development", "MusclePal_Wear_OS_5", "Pixel_9_API_35", "Pixel_Tablet")
AVD = term([sp.cmd("grep image.sysdir.1 ~/.android/avd/{%s}.avd/config.ini" % ",".join(_AVDS),
                   prompt=HOME, cps=46),
            sp.out("\n".join(l for l in _sub("Images actually referenced", 8).splitlines()
                             if l.strip().split(".avd")[0] in _AVDS)
                   .replace("system-images/", "").replace("image.sysdir.1", "image"),
                   secs=1.0)], viewport=(1040, 585))
PROJECTS = term([sp.cmd("bash scripts/scan.sh", prompt=SKILL_DIR, cps=40),
                 sp.out("--- Per-project totals ---\n" + _sub("Per-project totals", 7),
                        secs=1.0)], viewport=(960, 540))
LOCKS = term([sp.cmd("bash scripts/scan.sh", prompt=SKILL_DIR, cps=40),
              sp.out("--- node_modules + lockfile ---\n" + _sub("node_modules", 6), secs=1.0)],
             viewport=(1040, 585))
README = term([sp.cmd("head -n 9 SKILL.md", prompt=SKILL_DIR, cps=40),
               sp.out(_wrap("\n".join(SKILL.read_text().splitlines()[:9])), secs=0.8)],
              viewport=(1040, 585))
NEVER = term([sp.cmd("grep -A2 'Never delete' SKILL.md", prompt=SKILL_DIR, cps=40),
              sp.out(_wrap(_skill("**Never delete:**", 3), 70), secs=0.6)],
             viewport=(960, 540))
GRADLE = term([sp.cmd("grep 'Real example' SKILL.md", prompt=SKILL_DIR, cps=40),
               sp.out(_wrap(_skill("Real example", 1), 70), secs=0.6)], viewport=(960, 540))
# The trap the skill warns about, played (a dramatization - its own words:
# "rm -rf returns exit code 0 ... du -sh reports 0B ... the real filesystem
# is untouched").
SANDBOX = term(viewport=(960, 540), steps=[
    sp.cmd("rm -rf ~/Library/Developer/Xcode/DerivedData/*", prompt="sandbox $ ", cps=40),
    sp.cmd("echo $?", prompt="sandbox $ ", cps=30),
    sp.out("0", secs=0.2),
    sp.cmd("du -sh ~/Library/Developer/Xcode/DerivedData", prompt="sandbox $ ", cps=40),
    sp.out("  0B    /Users/me/Library/Developer/Xcode/DerivedData", secs=0.3),
])

ME_CWD = "~"
CHAT_SCAN = term(sp.claude_chat(
    "my disk is almost full. clean my storage",
    "I'll start with a read-only scan. Nothing gets deleted until you approve a plan.",
    [("Bash(bash ~/.claude/skills/clean-storage/scripts/scan.sh)",
      "460 GB disk, 65 GB free, 85% used")],
    cwd=ME_CWD), viewport=(960, 540), lead=0.2)
# The sizes are the scan's (`scan.txt`, 2026-12-01).
CHAT_EXPLAIN = term(sp.claude_chat(
    "check my developer folders and explain the biggest ones, but don't change anything",
    "Read-only. The biggest ones:\n"
    "   5.8G  ~/.gradle/caches        Gradle's downloads, made again next build\n"
    "   4.6G  Xcode/Archives          apps you released - keep\n"
    "   3.8G  fitness-app/node_modules packages, the lockfile brings them back\n"
    "   2.4G  CoreSimulator/Devices   simulators, may hold test data",
    cwd=ME_CWD), viewport=(1040, 585), lead=0.2)
CHAT_WHAT = term(sp.claude_chat(
    "what made the gradle cache? is it in use? what happens if I delete it?",
    "Gradle saves every library your Android builds download there. Nothing is "
    "building right now. Delete it and you get 5.8 GB back, but the next Android "
    "build downloads it all again.",
    cwd=ME_CWD), viewport=(960, 540), lead=0.2)
CHAT_PLAN = term(sp.claude_chat(
    "ok, show me the plan",
    "The plan. Nothing is deleted yet:\n"
    "   DELETE  ~/.gradle/caches          5.8G  downloads again\n"
    "   CHECK   Android system images     8.5G  all 3 used by an emulator: keep\n"
    "   CHECK   fitness-app/node_modules  3.8G  lockfile ok, nothing running\n"
    "   KEEP    Xcode Archives            4.6G  released apps\n"
    "   You should get back about 5.8 GB. Say yes, or tell me what to change.",
    cwd=ME_CWD), viewport=(1040, 585), lead=0.2)

# --- pictures ---------------------------------------------------------------------

V = STOCK / "videos"
CODE = V / "laptop-screen-glow-dark-room-hands/13522186.mp4"
DISK = V / "old-hard-drive-data-storage-dark/19285752.mp4"
# His picks from Pexels (2026-12-02): the typing for the storage settings,
# and four new roadmap pictures.
TYPING = V / "person-typing-laptop/4088977.mp4"
CIRCUIT = V / "futuristic-circuit-board/34645150.mp4"
DELETE_KEY = V / "finger-delete-key/34770141.mp4"
WHITEBOARD = V / "man-writing-whiteboard/6803595.mp4"
HOME_WORK = V / "man-working-at-home/7685814.mp4"

# His GIFs, photo and the macOS alert (2026-12-02) - his to publish, kept
# out of this public repo in the project's folder.
ASSETS = folder(NAME) / "assets"
ALERT = ASSETS / "macos-alert.png"            # the white dialog, cut out
ANGER = ASSETS / "computer-anger.gif"         # he slams the laptop at frame 4
QUESTIONS_GIF = ASSETS / "questions.gif"
ANALYZE = ASSETS / "analyze.gif"
IMPORTANT = ASSETS / "important.gif"
LETDOWN = ASSETS / "dissapointment.gif"       # one still frame
FACE_PHOTO = ASSETS / "face-skeptical.webp"
XCODE_SHOT = ASSETS / "xcode_ios_app_development_software.png"
XCODE_ICON = ASSETS / "xcode-icon.png"        # from Xcode.app itself
MEMOJI = Path(__file__).resolve().parents[2] / "assets/brand/oktai/oktay-badge.png"


def L(slug: str, label: str) -> tuple:
    return (str(logos.path(slug)), label)


CHAPTERS = [(CODE, "1 · Why it fills up"), (CIRCUIT, "2 · The skill"),
            (DELETE_KEY, "3 · What can go"), (WHITEBOARD, "4 · The plan"),
            (DISK, "5 · Why it comes back"), (HOME_WORK, "6 · Make your own")]
ROADMAP = Shot(graphic="logos", payload=(
    [(str(still(NAME, m, 2.0)), n.split(" · ")[1]) for m, n in CHAPTERS],
    "WHAT'S IN THIS VIDEO", None, True), subtitle=False)


def chapter_window(i: int) -> Shot:
    return Shot(graphic="reel", payload=(CHAPTERS, "", True, False, [i], {"open": 0.78}))


def head(text, note=None, **kw):
    return Shot(graphic="chapter", payload=(text, None, "headline", None, note), **kw)


def steps(title, *items, sounds=None):
    sh = Shot(graphic="steps", ground="grid", payload=(list(items), title, None, True))
    sh.sounds = list(sounds or [])
    return sh


def check(title, *items, **kw):
    return Shot(graphic="checklist", payload=(list(items), title, False), **kw)


def learned(text, note="", label="WHAT I LEARNED", kind="learned", emblem="chart"):
    return Shot(graphic="lesson", payload=(kind, text, note, None, None, label), emblem=emblem)


def scene(layers, captions, title="", **kw):
    return Shot(graphic="scene", payload=(layers, title, captions), **kw)


def error_screen(captions: int, at: int, sub: str | None, badge: str,
                 text: str = "Not enough storage.", early: float = 0.0) -> Shot:
    """The full disk: the line typed, then - on the error sound - the
    macOS alerts stacking where it was, the red badge under them (his
    note, 2026-12-02, for the opener and "the warning is back")."""
    hit = ("r", at, -early)
    layers = [
        {"kind": "text", "text": text, "sub": sub, "type": True,
         "size": 110, "y": .44, "until": hit, "exit": "cut", "enter": "none",
         "v": {"size": 92, "y": .36}},
    ]
    # A third of a second apart (half, until 2026-12-03: the pause after the
    # line got shorter), the error sound on each (his second review,
    # 2026-12-02: "the first screen happens too quick ... use the sfx for
    # each of the 3 pop ups").
    for k, (x, y) in enumerate(((.47, .42), (.505, .455), (.54, .49))):
        layers.append({"kind": "image", "src": ALERT, "w": .27, "x": x, "y": y,
                       "radius": 0, "at": ("r", at, k * .3 - early), "sound": "windows_error",
                       "v": {"w": .62, "x": x, "y": y - .06}})
    layers.append({"kind": "badge", "text": badge, "size": 56, "x": .5, "y": .80,
                   "rot": -4, "enter": "stamp", "at": ("r", at, .85 - early),
                   "v": {"y": .63, "size": 52}})
    return scene(layers, captions)


# A touch before "not enough storage", so the badge is up half a second
# before the screen leaves (the pause after the line is short now).
OPENER = error_screen(4, 3, "Your disk is almost full.", "Disk full", early=0.2)
# "A few weeks later..." up first and held, a clock ticking under it, the
# alerts on "the warning is back", the badge saying what they say (his third
# review, 2026-12-03). Up 0.8 s before its line, in the pause after the
# quick fix, so the line is typed before the alerts come.
AGAIN = error_screen(2, 1, None, "Not enough storage", text="A few weeks later...")
AGAIN.payload[0].append({"kind": "sound", "at": -0.45, "sound": "clock_ticks"})
AGAIN.lead_in = 0.8

# "My laptop fills up with build files, old simulators and caches" - three
# piles dropping onto the laptop, not the circles again (his note).
PILES = []
LANDINGS = []
for col, (char, label, at, x) in enumerate((("📄", "Build files", ("r", 1), .24),
                                            ("📱", "Old simulators", ("r", 2), .5),
                                            ("📦", "Caches", ("r", 2, .70), .76))):
    PILES.append({"kind": "pill", "text": label, "size": 52, "x": x, "y": .19,
                  "rot": (-4, 3, -3)[col], "at": at, "sound": "pop_oktai",
                  "v": {"x": (.22, .5, .8)[col], "y": (.10, .15, .10)[col], "size": 40}})
    rng = __import__("random").Random(col)
    for k in range(6 if col == 0 else 5):
        dx = rng.uniform(-.035, .035)
        PILES.append({"kind": "emoji", "char": char, "size": 132, "animate": False,
                      "x": x + dx, "y": .62 - k * .07,
                      "v": {"x": (.22, .5, .8)[col] + dx, "y": .44 - k * .04},
                      "rot": rng.uniform(-18, 18), "enter": "drop",
                      "at": (at[0], at[1], (at[2] if len(at) > 2 else 0) + .1 + k * .11),
                      "sounds": [(.30, "count")]})
        LANDINGS.append((at[0], at[1], (at[2] if len(at) > 2 else 0) + .1 + k * .11 + .3))
# The laptop last, so the piles stack behind it; each landing knocks it and
# it goes red as it fills (his second review, 2026-12-02).
PILES.append({"kind": "emoji", "char": "💻", "size": 330, "x": .5, "y": .82, "at": ("r", 0),
              "v": {"y": .56},
              "sound": "pop_oktai", "animate": False, "jolts": LANDINGS,
              # Red from the middle of the simulators, not the first file
              # (2026-12-03: "starts getting red too early").
              "redden": (LANDINGS[8], LANDINGS[-1], .62)})

# "So the question is not: what is big?" - the questions GIF, the questions
# round it, tilted; the first one struck out (his note).
QUESTION_LAYERS = [
    {"kind": "gif", "src": QUESTIONS_GIF, "w": .30, "x": .5, "y": .48, "border": 5,
     "at": ("r", 0), "sound": "pop_oktai", "v": {"w": .62, "y": .41}},
    {"kind": "pill", "text": "What is big? 😏", "x": .20, "y": .26, "rot": -7,
     "at": ("r", 0, .9), "strike": ("r", 1), "sound": "pop",
     "v": {"x": .32, "y": .16, "size": 44}},
    {"kind": "pill", "text": "What is this?", "x": .79, "y": .27, "rot": 6,
     "at": ("r", 1, .1), "sound": "pop_oktai", "v": {"x": .68, "y": .235, "size": 44}},
    {"kind": "pill", "text": "Do I still need it?", "x": .21, "y": .62, "rot": 5,
     "at": ("r", 2), "sound": "pop_oktai", "v": {"x": .32, "y": .575, "size": 44}},
    {"kind": "pill", "text": "Can I make it again?", "x": .79, "y": .50, "rot": -5,
     "at": ("r", 3), "sound": "pop_oktai", "v": {"x": .68, "y": .625, "size": 44}},
]
QUESTION_SCENE = scene(QUESTION_LAYERS, 4)

# From "It checks how much space is free" to "What happens if I delete it?":
# the analyze GIF instead of the terminals, files flying round it, then his
# memoji asking the question in a bubble (his note).
TAGS = [("Build caches", .20, .30, -6), ("Simulators", .80, .60, 5),
        ("SDKs", .22, .64, 4), ("Project packages", .78, .40, -5)]
CLAUDE = logos.path("claude")
ANALYZE_SCENE = scene([
    {"kind": "gif", "src": ANALYZE, "w": .34, "x": .5, "y": .40, "border": 5,
     "at": ("r", 0), "until": ("r", 6), "exit": "pop", "sound": "pop_oktai"},
    {"kind": "badge", "text": "99% full", "size": 50, "x": .77, "y": .11, "rot": 5,
     "enter": "stamp", "at": ("r", 0, .7), "until": ("r", 6), "sound": "pop"},
    {"kind": "flyers", "at": ("r", 1), "until": ("r", 6), "every": .26},
    *[{"kind": "pill", "text": t, "x": x, "y": y, "rot": r, "at": ("r", 2 + k),
       "until": ("r", 6), "sound": "pop_oktai", "size": 48}
      for k, (t, x, y, r) in enumerate(TAGS)],
    # The talk, in the middle, the GIF gone (his second review): me on the
    # left, Claude on the right, each bubble over its speaker like a
    # cartoon's, its tail pointing down at them.
    {"kind": "image", "src": MEMOJI, "w": .13, "x": .36, "y": .76, "radius": 0,
     "shadow": True, "at": ("r", 6, .15), "sound": "pop_oktai", "bob": 6},
    # Each bubble placed by its tail's tip, just over its speaker (2026-12-03:
    # the tail "points in the space" when placed by the bubble's centre),
    # and sent with his message sound.
    {"kind": "bubble", "type": True, "tip": (.385, .63), "max_w": .30, "size": 40,
     "text": "Check my developer folders and explain the biggest ones, "
             "but don't change anything.",
     "at": ("r", 7), "until": ("r", 9), "sound": "message_sent"},
    {"kind": "image", "src": CLAUDE, "w": .10, "x": .66, "y": .76, "radius": 0,
     "shadow": True, "at": ("r", 9), "sound": "pop_oktai", "bob": 6},
    {"kind": "bubble", "bg": (255, 219, 112), "tip": (.645, .66), "size": 46,
     "tail": "right", "text": "I found a Gradle cache: 5.8 GB.",
     "at": ("r", 9, .3), "until": ("r", 10), "exit": "cut", "sound": "message_sent"},
    *[{"kind": "bubble", "text": q, "tip": (.385, .63), "size": 46,
       "at": ("r", 10 + k), **({"until": ("r", 11 + k)} if k < 2 else {}),
       "sound": "message_sent"} for k, q in enumerate(("What made this?", "Is it in use?",
                                                       "What happens if I delete it?"))],
], 13)

# The three groups, as three tall numbered cards (his note: "horizontal
# ones don't make sense").
def groups(lit: int, captions: int, arrive: bool) -> Shot:
    """The three groups, card `lit` lit. `arrive`: the cards land one by one
    (the first time); else they are there and the light moves to the next."""
    on = ("r", 1) if arrive else ("r", 0, .35)
    return scene([
        {"kind": "card", "number": n, "icon": icon, "title": title, "sub": sub,
         "x": x, "y": .55, "w": .22, "h": .60, "v": {"x": (.18, .5, .82)[k], "y": .40,
                                                       "w": .30, "h": .36},
         **({"at": ("r", 0, k * .3), "sound": "pop_oktai"} if arrive
            else {"at": 0.0, "enter": "none"}),
         **({"highlight": on, **({} if arrive else {"sounds": [(.45, "pop_oktai")]})}
            if k == lit else {"dim": on})}
        for k, (n, icon, title, sub, x) in enumerate((
            (1, "🔁", "Built again", "Derived Data, build caches", .25),
            (2, "🔎", "Needs a check", "system images, packages", .50),
            (3, "🔒", "Protected", "source, keys, settings", .75)))
    ], captions, "THREE GROUPS")


GROUPS = groups(0, 2, True)
GROUPS_SECOND = groups(1, 1, False)

# "It keeps Xcode archives, unless I say otherwise" - the icon, the rule,
# and that the rule is his to set (his note).
XCODE_KEEP = scene([
    {"kind": "image", "src": XCODE_ICON, "w": .24, "x": .29, "y": .52, "radius": 0,
     "at": ("r", 0), "sound": "pop_oktai"},
    {"kind": "pill", "text": "Keep by default ✅", "bg": (255, 255, 255), "size": 64,
     "x": .64, "y": .44, "rot": -3, "at": ("r", 0, .55), "sound": "pop_oktai"},
    {"kind": "text", "text": "*You decide what is important for your work.",
     "font": "heavy", "size": 42, "color": (190, 190, 200), "max_w": .44,
     "x": .64, "y": .60, "enter": "fade", "at": ("r", 1), "sound": "pop"},
], 2, "XCODE ARCHIVES")

# "An old Xcode archive can be an app I released" - Xcode itself.
XCODE_SCREEN = scene([
    {"kind": "image", "src": XCODE_SHOT, "w": .58, "x": .5, "y": .47, "at": ("r", 0),
     "sound": "pop_oktai", "radius": 14},
    {"kind": "pill", "text": "Archive = an app I released", "x": .74, "y": .80, "rot": -4,
     "at": ("r", 0, 1.0), "sound": "pop", "size": 46},
], 1)

PROMPT = scene([
    {"kind": "text", "text": "Free prompt in the description", "gold": ["prompt"],
     "size": 92, "max_w": .62, "y": .40, "at": ("r", 0), "enter": "rise"},
    {"kind": "arrow", "size": 120, "x": .5, "y": .72, "bob": 12, "at": ("r", 0, .6),
     "sound": "pop"},
], 2, subtitle=False)

QUICK_FIX = steps("THE QUICK FIX", ("Delete downloads", "📥"), ("Empty the trash", "🗑️"),
                  ("Enough room", "💻"), sounds=[None, "trash", "success"])
# The default pop on every step ("the fart sfx is not that good"), and the
# fix comes down from the top (`transitions` "drop").
GROWS_BACK = steps("IT GROWS BACK", ("Delete 21 GB", "🗑️"), ("Next build", "🔨"),
                   ("21 GB again", "📦"))
GROWS_BACK.transition = "drop"
# Set, or the planner cuts between two drawn beats (`plan.lay_out`) and the
# drop never plays - the first build showed the steps after the meme left.
GROWS_BACK.xfade = 0.40

MEMES = ASSETS.parent.parent / "memes"
PROOF = "70%"         # the after number on screen - his call (see the tiles)
MEME_DUR = 2.9        # the slam GIF once through (2.74 s), then the explosion
# The yes/no, drawn; the second note a beat after the first (his note:
# "add a short pause before showing the second note"), each marked as it
# lands.
BIGGEST = Shot(graphic="checklist", payload=([("Delete the biggest one", False),
                                              ("Ask what it is first", True)],
                                             "THE BIGGEST FOLDER", True))
BIGGEST.step = 1.5
CONFUSED = MEMES / "confused-math-lady.gif"
INSPECT = MEMES / "will-smith-inspecting.gif"
TYPING_CLOSE = V / "person-typing-laptop-close/4052814.mp4"

# "What is safe to delete?" - the confused GIF for the emoji, up a second
# before the line, in the break after the meme (his second review).
SAFE_Q = Shot(graphic="ask", payload=(str(CONFUSED), "What is safe to delete?"))
SAFE_Q.lead_in = 1.0

# The first talk with the skill, as a chat and a little funny (his note:
# "use the chat template instead of the terminal ... a talk between me and
# claude which is funny"). True to the scan: Archives 4.6 GB, 65 GB free.
ME = (str(MEMOJI), "Me", "right")
AI = (str(CLAUDE), "Claude", "left")
SCAN_CHAT = Shot(graphic="chat", payload=([
    ("me", "my disk is full. just delete everything big"),
    ("ai", "Everything big includes your Xcode Archives. Your released apps."),
    ("me", "...ok. scan first."),
    ("ai", "Read-only scan. Nothing gets deleted."),
], {"me": ME, "ai": AI}, ""))
SCAN_CHAT.sounds = ["message_sent"] * 4

# "Then, when your storage gets full again, you find a real problem. No
# more guessing what to delete." - its own screen, not another lesson card
# (his note: "we repeat this screen too much"). The alert again, the skill's
# real find, and the guessing struck out.
REAL_PROBLEM = scene([
    # The alert on "your storage", then the problems this video found, in
    # plain words, then the guessing struck out (his third review).
    {"kind": "image", "src": ALERT, "w": .22, "x": .25, "y": .42, "rot": -4, "radius": 0,
     "at": ("r", 0, .35), "sound": "windows_error", "v": {"w": .56, "x": .5, "y": .20}},
    *[{"kind": "text", "text": t, "font": "heavy", "size": 50, "x": x, "y": y, "rot": r,
       "enter": "pop", "at": ("r", 1, .1 + k * .2), "sound": "pop_oktai" if k % 2 else "pop",
       "v": {"x": vx, "y": vy, "size": 44}}
      for k, (t, x, y, r, vx, vy) in enumerate((
          ("Derived Data", .56, .22, -4, .30, .38), ("Gradle cache", .80, .30, 5, .70, .42),
          ("node_modules", .60, .42, 3, .30, .48), ("Old simulators", .84, .50, -3, .70, .52),
          ("System images", .55, .60, -5, .32, .58), ("Xcode Archives?", .80, .68, 4, .70, .62)))],
    {"kind": "pill", "text": "Guessing what to delete 🎲", "bg": (255, 255, 255),
     "size": 48, "x": .50, "y": .78, "rot": -2, "at": ("r", 2), "strike": ("r", 2, .9),
     "sound": "pop", "v": {"x": .5, "y": .70, "size": 42}},
], 3)

# "A skill won't stop your storage from filling up. New files and caches
# will keep coming." - his real storage window today, not a terminal (his
# third review: "the terminal screen is boring"): 428 of 494 GB used.
MY_STORAGE = scene([
    {"kind": "image", "src": ASSETS / "storage-settings-mine.png", "w": .36, "x": .36,
     "y": .50, "radius": 0, "enter": "from_top", "at": ("r", 0), "sound": "swish_soft",
     "v": {"w": .80, "x": .5, "y": .40}},
    {"kind": "badge", "text": "87% full again", "size": 54, "x": .72, "y": .36, "rot": 4,
     "v": {"x": .5, "y": .80},
     "enter": "stamp", "at": ("r", 1, .2), "sound": "pop_oktai"},
], 2)

SECTIONS = [
    Section(
        title="Your laptop is full",
        card=False,
        sentences=[
            ("You want to export a video", "or install an update.",
             "And your laptop says:", "not enough storage."),
            ("You open the storage settings.", "A huge part is full of files you don't know."),
            ("You delete a few downloads", "and empty the trash.", "Now you have enough room."),
            ("A few weeks later,", "the warning is back."),
            ("The worst part is not the full disk.", "It's not knowing what to save or delete."),
            ("I'm a developer.", "My laptop fills up with build files,",
             "old simulators and caches."),
            ("So I built an AI skill for it.",
             "It checks my storage and gives me a cleanup plan.",
             "I check the plan before anything is deleted."),
            ("I'll show it on my Mac.", "But the same idea works on Windows too."),
            ("I'll show you how it works,", "what it looks for,",
             "and how to make it fit your own work."),
            ("And I'll leave the prompt in the description,", "so you can build your own."),
        ],
        # A second after the opener (his second review: "add short 1 sec
        # break after the first sentence"). After the warning: the alerts
        # land and rest a second, the meme plays (`MEME_DUR`), the explosion
        # clears it, and the next screen holds a second before the next line.
        # 1.0 after the quick fix: the clock ticks into "a few weeks later".
        gaps=[Pause(0.6), 0.5, 1.0, Pause(0.5 + MEME_DUR + 1.0), 0.5, 0.45, 0.6, 0.45,
              0.1, Pause(0.5)],
        shots=[
            OPENER,
            Shot(clip=TYPING),
            QUICK_FIX,
            AGAIN,
            SAFE_Q,
            scene(PILES, 3),
            # Proof of Work: the last real cleanup with the skill.
            # 70%, not the measured 80%: his call, 2026-12-03, asked and
            # confirmed (the 11-24 cleanup measured 99% -> 80%).
            Shot(graphic="tiles", payload=([("99%", "full, before", "💾"),
                                            (PROOF, "after one cleanup", "✅")],
                                           "MY LAST CLEANUP")),
            Shot(graphic="logos", payload=([L("apple", "Mac"), L("windows", "Windows")],
                                           "SAME IDEA, BOTH")),
            ROADMAP,
            PROMPT,
        ],
    ),

    Section(
        title="Why storage disappears",
        lead=("First, why does this happen?",),
        lead_shot=chapter_window(0),
        lead_gap=2.2,
        sentences=[
            ("When I build an app,", "my tools save files to make the next build faster."),
            ("Xcode has Derived Data.", "Android has Gradle caches.",
             "And every project has its own build folders and downloads."),
            ("But over time, they add up.",),
            ("And the biggest folder is not always the one to delete.",),
            ("An old Xcode archive can be an app I released.",),
            ("So the question is not: what is big?",
             "It's: what is this,", "do I still need it,", "and can I make it again?"),
        ],
        # Tight into "But over time" and "So the question" (his third review).
        gaps=[0.2, 0.2, 0.6, 1.0, 0.15, Pause(0.6)],
        shots=[
            Shot(clip=CODE),
            screen(NAME, "safe", SAFE, zoom=1.0, idle=1.0),
            None,
            # The yes/no, drawn (the two-panel take was not recorded).
            BIGGEST,
            XCODE_SCREEN,
            QUESTION_SCENE,
        ],
    ),

    Section(
        title="Give the AI a repeatable job",
        lead=("That's where the skill comes in.",),
        lead_shot=chapter_window(1),
        lead_gap=2.2,
        sentences=[
            ("A skill is a set of instructions for an AI assistant.",
             "You write it once and use it again."),
            ("When I ask it to clean my storage,", "it starts with a scan.",
             "It only looks.", "It doesn't delete."),
            ("It checks how much space is free.",
             "Then it looks at my developer folders and my projects."),
            ("It finds build caches,", "simulators,", "SDKs", "and project packages."),
            ("I can ask it:", "check my developer folders and explain the biggest ones,",
             "but don't change anything."),
            ("If it finds a big cache, I can ask:", "what made this?", "Is it in use?",
             "What happens if I delete it?"),
        ],
        # Tighter around "It finds build caches" (his note at 1:34).
        gaps=[0.5, 0.5, 0.05, 0.2, 0.6, Pause(0.5)],
        shots=[
            screen(NAME, "readme", README, zoom=1.0, idle=1.0),
            SCAN_CHAT,
            ANALYZE_SCENE,
            None,
            None,
            None,
        ],
    ),

    Section(
        title="What can go and what needs a check",
        lead=("After the scan,", "the skill sorts everything into groups."),
        lead_shot=chapter_window(2),
        lead_gap=2.2,
        sentences=[
            ("The first group can be built again,", "like Xcode Derived Data or build caches."),
            ("Deleting them frees space.",
             "But the next build is slower,",
             "because the tools make or download them again."),
            ("The second group needs a closer look first.",),
            ("Before it deletes an Android system image,", "it checks if an emulator still uses it."),
            ("Before it deletes project packages,", "it checks for a lockfile,",
             "and if something is running from them."),
            ("It keeps Xcode archives,", "unless I say otherwise."),
            ("And it protects my source code,", "signing keys,", "environment files,",
             "and project settings."),
            ("If the AI doesn't know what something is,", "it should say so and leave it alone."),
        ],
        # Lines that belong together, close together (his third review:
        # "big gaps between sentences in this section"); still a beat to
        # read "slower next build" and the Archives rule.
        gaps=[0.25, 1.2, 0.2, 0.25, 0.25, Pause(0.7), 0.25, Pause(0.6)],
        shots=[
            GROUPS,
            Shot(clip=TYPING_CLOSE, verdict=("wrong", "Slower next build"), verdict_at=0.45),
            GROUPS_SECOND,
            screen(NAME, "avd", AVD, zoom=1.0, idle=1.0),
            screen(NAME, "locks", LOCKS, zoom=1.0, idle=1.0),
            XCODE_KEEP,
            screen(NAME, "never", NEVER, zoom=1.0, idle=1.0),
            Shot(graphic="ask", payload=("🤷", "Not sure? Leave it alone.")),
        ],
    ),

    Section(
        title="You approve the plan",
        lead=("Now the most important part.",
              "The skill shows me a plan before it deletes anything."),
        lead_shot=chapter_window(3),
        lead_gap=2.2,
        sentences=[
            ("The plan lists each folder,", "its size,", "what goes,", "what stays,",
             "and how much space I should get back."),
            ("I can ask questions,", "take things off the list,", "or stop everything."),
            ("Only when I approve the plan", "does the AI delete anything."),
            ("After the cleanup,", "it checks that the folders are really gone.",
             "And it compares the free space before and after."),
            ("That difference is the real result.",),
        ],
        gaps=[0.6, 0.6, 0.8, 0.6, Pause(0.6)],
        shots=[
            screen(NAME, "chat-plan", CHAT_PLAN, zoom=1.0, idle=1.0),
            steps("IT'S MY PLAN", ("Ask", "❓"), ("Take things off", "✂️"), ("Stop", "✋")),
            Shot(graphic="say", payload=(["Only when I approve the plan",
                                          "does the AI delete anything."], ["approve"]),
                 subtitle=False),
            Shot(graphic="tiles", payload=([("99%", "full, before", "💾"),
                                            (PROOF, "after", "✅")], "FREE SPACE, CHECKED")),
            learned("Free space is the real result.", "not the folder sizes"),
        ],
    ),

    Section(
        title="Stop the same problem coming back",
        lead=("Cleaning once helps.", "But I really want to know why the space was low."),
        lead_shot=chapter_window(4),
        lead_gap=2.2,
        sentences=[
            ("Here's one example from the skill.",),
            ("A Gradle cache was saved inside a project,", "not in its normal place."),
            ("Deleting it frees space for a while.", "But it grows back with every build."),
            ("Find the setting behind it,", "and you fix the cause,", "not just the symptom."),
            ("A skill won't stop your storage from filling up.",
             "New files and caches will keep coming."),
            ("But it gives you a clear way to check,", "and a better decision next time."),
        ],
        # 2.8 after "grows back": the let-down meme, shaking (`OVERLAYS`).
        gaps=[0.45, 0.5, Pause(1.8), 0.6, 0.5, Pause(0.6)],
        shots=[
            screen(NAME, "gradle", GRADLE, zoom=1.0, idle=1.0),
            None,
            GROWS_BACK,
            learned("Fix the setting, not the symptom.", "the cache's home pointed into the project",
                    label="THE FIX", kind="fix", emblem="gear"),
            MY_STORAGE,
            learned("A clear way to check.", "and a better decision next time",
                    emblem="magnifier"),
        ],
    ),

    Section(
        title="Make your own",
        lead=("You don't need to be a developer for this.",
              "But you need to tell the AI about your computer and how you use it."),
        lead_shot=chapter_window(5),
        lead_gap=2.2,
        sentences=[
            # "I'll leave a prompt in the description" went (his note,
            # 2026-12-02: the prompt was said twice) - the opening says it,
            # and the end card shows it.
            ("Then, when your storage gets full again,", "you find a real problem.",
             "No more guessing what to delete."),
            ("If this helped,", "please subscribe for more simple ways to build with AI.",
             "See you in the next one."),
        ],
        gaps=[Pause(0.7), 0.6],
        shots=[
            REAL_PROBLEM,
            head("Thanks for watching"),
        ],
    ),
]

# The camera, round and small (his brief), on the lines marked CAM - and
# through the first two lines (his note, 2026-12-02: "until 'huge files
# you don't know'").
CAM = {"round_": 260, "sound": True}
# The opener's camera runs to the end of its line (`hook=4.5`: the caption
# ending nearest 4.5 s is "not enough storage."), then comes back bottom
# left for the typing clip (his second review: "for the second screen move
# the facecam to the left just for this one").
FACE = [("You open the storage settings", 3.6, "bl"),
        ("The worst part is not the full disk", 5.0),
        # On the word "So": he looked into the lens before it (his note).
        ("So I built an AI skill for it", 9.0, None, 0.15),
        ("So the question is not", 7.0),
        ("Now the most important part", 5.0),
        ("Only when I approve the plan", 4.0),
        ("Cleaning once helps", 5.0),
        # Off before "New files and caches will keep coming" (his note).
        ("A skill won't stop your storage", 2.0)]

# The memes, drawn over the finished video (`oktai.react.Overlay`): he did
# not record the reactions, so his photo and his GIFs (2026-12-02).
RED_BUBBLE = {"kind": "bubble", "bg": (226, 52, 44), "fg": (255, 255, 255), "size": 50}
AGAIN_MEME = [
    {"kind": "gif", "src": ANGER, "w": .42, "x": .40, "y": .45, "border": 6, "at": 0.0,
     "loop": False, "sounds": [(0.28, "fail_reaction")], "v": {"w": .88, "x": .5, "y": .34}},
    # Zoomed out: the room and more of him (2026-12-02).
    {"kind": "face", "src": FACE_PHOTO, "focus": (.5, .5), "zoom": 1.0, "d": .22,
     "grow": (1.0, 1.62), "x": .84, "y": .71, "at": 0.12, "sound": "pop_oktai",
     "v": {"x": .66, "y": .70, "d": .30}},
    {"kind": "pill", "text": "Again?!", "bg": (255, 255, 255), "size": 66, "x": .72,
     "y": .40, "rot": -6, "at": 0.45, "sound": "pop", "v": {"x": .30, "y": .62}},
    # Red bubbles, white type (his note) - the explosion takes them away.
    {**RED_BUBBLE, "text": "really??", "x": .16, "y": .20, "rot": -5, "tail": "right",
     "at": 0.55, "sound": "pop_oktai", "v": {"x": .24, "y": .10}},
    {**RED_BUBBLE, "text": "bruh", "x": .70, "y": .17, "rot": 6, "at": 0.95, "sound": "pop",
     "v": {"x": .78, "y": .12}},
    {**RED_BUBBLE, "text": "help", "x": .14, "y": .70, "rot": 4, "tail": "right",
     "at": 1.3, "sound": "pop_oktai", "v": {"x": .26, "y": .80}},
]
EXPLOSION = ASSETS.parent.parent / "memes/explosion-greenscreen.mp4"
BOOM = [{"kind": "video", "src": EXPLOSION, "key": True, "w": 1.9, "x": .42, "y": .50,
         "at": 0.0, "enter": "none", "sound": "explosion", "v": {"w": 3.4, "y": .42},
         "sounds": [(0.0, "hell_violin")]}]
BOOM_DUR, BOOM_PEAK = 3.3, 1.35     # the cloud fills the frame 1.35 s in
LETDOWN_MEME = [
    {"kind": "image", "src": LETDOWN, "w": .40, "x": .5, "y": .47, "border": 6, "at": 0.0,
     "shake": (0, 14), "sound": "hell_violin", "v": {"w": .9, "y": .42},
     "until": ("end", -0.40), "exit": "down", "exit_dur": 0.40},
]
IMPORTANT_STICKER = [
    {"kind": "gif", "src": IMPORTANT, "w": .30, "x": .5, "y": .60, "border": 5, "at": 0.0,
     "loop": False, "sound": "pop_oktai"},
]
CAT = ASSETS.parent.parent / "memes/cat-what-is-that.gif"
CAT_STICKER = [
    {"kind": "gif", "src": CAT, "w": .17, "x": .71, "y": .62, "border": 5, "at": 0.0,
     "sound": "pop", "rot": -3},
]
# The meme ends a second before the next line - the next screen is up by
# then (`lead_in`) - and the explosion's cloud covers the cut out of it.
# His tutorial screenshot of the storage settings, slid in over the
# typing clip's empty corner and gone with the clip.
# A sticker on a screen that leaves by a push leaves with it, on the same
# travel (`transitions.XF["push"]`).
LEAVES = {"until": ("end", -0.34), "exit": "left", "exit_dur": 0.34}
SETTINGS_SLIDE = [
    {"kind": "image", "src": ASSETS / "storage-settings-light.webp", "w": .36, "x": .23,
     "y": .27, "radius": 14, "border": 4, "enter": "from_top", "at": 0.0,
     "sound": "swish_soft", **LEAVES},
]
CAT_AT = 0.62         # "derived", in "Xcode has Derived Data"
OVERLAYS = [
    Overlay("You open the storage settings.", SETTINGS_SLIDE, full=False, anchor="start",
            offset=0.25, until="You delete a few downloads"),
    # On until "downloads" ends (his note: "keep the what is that cat until I
    # finish the word downloads").
    Overlay("Xcode has Derived Data.", CAT_STICKER, full=False, anchor="start", offset=CAT_AT,
            until="But over time, they add up."),
    Overlay("the warning is back.", AGAIN_MEME, dur=MEME_DUR, before=1.12),
    Overlay("the warning is back.", BOOM, dur=BOOM_DUR, full=False,
            before=1.12 - (BOOM_DUR - BOOM_PEAK)),
    # Once through, ending as the screen does.
    Overlay("and project settings.", [{**IMPORTANT_STICKER[0], **LEAVES}], dur=2.6, full=False,
            before=0.0),
    # Will Smith inspecting the lockfiles (his note: moved off the groups).
    Overlay("it checks for a lockfile,", [{"kind": "gif", "src": INSPECT, "w": .21, "x": .68,
                                           "y": .60, "border": 5, "at": 0.0,
                                           "sound": "pop_oktai", **LEAVES}],
            full=False, anchor="start", until="It keeps Xcode archives,"),
    # On "every build", the violin with it, a smaller earthquake, the steps
    # blurred under it; it leaves down with the "drop" into the fix (his
    # third review: no flash of the steps after it).
    Overlay("But it grows back with every build.", LETDOWN_MEME, full=False, anchor="start",
            offset=1.0, until="Find the setting behind it,", blur=18),
]

META = Meta(
    title=TITLE,
    hook="A full disk is not the real problem. Not knowing what is safe to delete is. "
         "I built an AI skill that scans my Mac first, sorts what it finds, and shows me a "
         "plan before anything is deleted.\n\n"
         "Free prompt: build a safe cleanup skill for your own computer. Copy it, paste it "
         "into Claude or any AI chat, and describe your setup:\n"
         "https://oktayshakirov.com/prompts/storage-cleanup-skill/",
    url="https://oktayshakirov.com",
    summary="How my Claude Code storage skill works: a read-only scan, three groups (built "
            "again, needs a check, protected), a plan I approve, and a check that the free "
            "space really changed. Made for a Mac and developer tools; the same idea works "
            "on Windows too.",
    tags=["free up disk space", "free up storage", "mac storage full", "windows disk space",
          "clean up mac storage", "claude code", "ai skill", "xcode derived data",
          "gradle cache", "oktai"],
    cta="More of what I build: https://oktayshakirov.com",
)

LINKS: dict = {}
WINDOW = None
# The right read of line 53 (12:13): the last one said "then AI deletes
# everything" (the report, 2026-12-01).
PINS: dict = {
    "Only when I approve the plan does the AI delete anything.": (733.30, 737.15),
    # 1:36.85: the last read starts "But a few weeks", the "But" run into
    # "a" with no gap to cut at (the Short heard it, 2026-12-01).
    "A few weeks later, the warning is back.": (96.85, 99.15),
    # His note, 2026-12-02: the first "you" lost its start (the "y" begins
    # at 77.58, the cut was at 77.67), and the line ended on the deep
    # breath before "You open the storage settings" (81.70-82.14) - so it
    # starts on the word and stops after "storage".
    "You want to export a video or install an update. And your laptop says: "
    "not enough storage.": (77.54, 81.80),     # "storage" runs to 81.77
    # "I'm a developer" began on "m" (Whisper heard "am"): the "I" starts
    # at 164.28, the cut was at 164.35.
    "I'm a developer. My laptop fills up with build files, old simulators "
    "and caches.": (164.24, 169.13),
    # Two mouth clicks before "I'll" (188.29-188.54); the word starts at
    # 188.60 (his second review).
    "I'll show you how it works, what it looks for, and how to make it fit "
    "your own work.": (188.59, 193.59),
    # To the end of its new words (`PATCHES`).
    "Xcode has Derived Data. Android has Gradle caches. And every project has its own "
    "build folders and downloads.": (224.52, 232.88),
    # A deep breath before "So" (325.00-325.24); the "S" starts at 325.29.
    "So the question is not: what is big? It's: what is this, do I still need it, "
    "and can I make it again?": (325.27, 331.46),
}
# Cut out of the takes (his second review, 2026-12-02): the deep breath
# before "a huge part" (83.53-83.82, "a" starts at 83.86), and the long
# silences inside two lines read as one - "...for a while. But it grows
# back" (1.1 s) and "...for this. But you need to" (0.85 s).
DROPS: list = [(83.53, 83.82), (842.80, 843.70), (912.90, 913.58),
               # His third review: "After the scan, [0.3 s] the skill sorts",
               # "frees space. [0.5 s] But the next build", "really gone.
               # [1.3 s] And it compares" - one thought each, read with a gap.
               (475.66, 475.86), (498.30, 498.62), (756.52, 757.60)]
# "and downloads", said again (his recording, 2026-12-03): the first of its
# two reads, over the old words.
PATCHES = [Patch(at=231.69, file=folder(NAME) / "patches/and-downloads.mov", start=3.36, end=4.76,
                 speed=1.22, until=232.60)]
CODA = ("Free prompt: build your storage skill", "in the description")
PROMPT_ID = "storage-cleanup-skill"


def main() -> None:
    made = build_long(SECTIONS, NAME, face=FACE, hook=4.5, meta=META, emblem="chart",
                      window=WINDOW, pins=PINS, drops=DROPS, patches=PATCHES, last=None, coda=CODA,
                      cam=CAM, push_sound=True, music=str(music.track("oktai-bed-pads")),
                      draft="--draft" in sys.argv)
    from video_automation.oktai import react
    from video_automation.oktai.build import _find
    react.apply(Path(made["video"]), _find(NAME, "recording"), OVERLAYS)
    for k, v in made.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
