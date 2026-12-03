"""Does a project script say something the docs already forbid?

`opening_check.py` exists because a rule in `narration.md` was broken by four
Shorts in ten days: it was checked from memory of the script, not against the
file. The rules that outrank everything else - **no financial advice** on
thecrypto.wiki, **no promise of relief** on tinnitushelp.me - were in the same
state: stated in prose, in two skills and two project docs, and checked by
nobody. This reads what a script will actually show and say and flags the
shapes those docs name:

    PYTHONPATH=. .venv/bin/python tools/script_check.py \\
        projects/crypto-long/<name>.py projects/crypto-short/<name>.py
    PYTHONPATH=. .venv/bin/python tools/script_check.py --all     # audit

Run it on both scripts of a pair before preflight, beside the opening check
(`workflow.md` step 2). It exits 1 when anything is flagged.

**A flag is a prompt to look, not a verdict** - the same contract as the
opening check. "There is no cure" trips nothing (the negation is read), but
"a cure for the worry" would, and only the writer can say which it is. When a
flag is wrong for a good reason, say why in the handover and move on; when a
pattern is wrong every time, fix the pattern here.

**A rule only binds scripts written after it.** Each check carries the date
its rule was settled. A script first committed on or before that day reports
`predates` instead of a flag (the same day is ambiguous by a few hours, and
gets the benefit of it), so `--all` is an audit of the back catalogue, not 40
failures for a kicker rule that did not exist yet. A file git does not know
about (a new draft) is always checked in full.

What it reads: spoken text is the second half of a `(caption, spoken)` pair
and shown text the first, exactly as `core/voiceover.py` treats them; a
phoneme rule reads only the spoken half, a claim rule reads both - a claim on
screen is a claim. Where each rule is written down is in `RULES` below; the
docs remain the reference and this file only points at them.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


# --------------------------------------------------------------------------
# What a script shows and says


@dataclass
class Line:
    where: str          # "s3", "'How are the words made?' s2", "q1 option C"
    shown: str
    spoken: str

    @property
    def both(self) -> str:
        return self.shown if self.shown == self.spoken else (
            f"{self.shown} {self.spoken}".strip())


@dataclass
class Script:
    path: Path
    channel: str        # crypto | tinnitus | drone | oktai | other
    fmt: str            # long | short | quiz | other
    mod: object
    lines: list[Line] = field(default_factory=list)
    titles: list[tuple[str, str]] = field(default_factory=list)
    added: str | None = None   # first-commit date, YYYY-MM-DD
    session: bool = False      # a sound-therapy session: INTRO/OUTRO, no article


def classify(path: Path) -> tuple[str, str]:
    d = path.parent.name
    if d.startswith("quiz-"):
        return d.removeprefix("quiz-"), "quiz"
    for ch in ("crypto", "tinnitus", "drone", "oktai"):
        if d.startswith(ch + "-"):
            return ch, d.removeprefix(ch + "-")
    return "other", "other"


def pieces(sentence) -> list[tuple[str, str]]:
    """A sentence as (shown, spoken) chunks. A chunk is a string, or a pair
    whose first item is shown and whose second is said."""
    if isinstance(sentence, str):
        return [(sentence, sentence)]
    out = []
    for p in sentence:
        if isinstance(p, str):
            out.append((p, p))
        elif (isinstance(p, (tuple, list)) and len(p) >= 2
              and isinstance(p[0], str) and isinstance(p[1], str)):
            out.append((p[0], p[1]))
        elif isinstance(p, (tuple, list)) and p and isinstance(p[0], str):
            out.append((p[0], p[0]))
    return out


def as_line(where: str, sentence) -> Line:
    ch = pieces(sentence)
    return Line(where, " ".join(s for s, _ in ch).strip(),
                " ".join(k for _, k in ch).strip())


def load(path: Path) -> Script:
    spec = importlib.util.spec_from_file_location(
        "script_check_" + path.stem.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    channel, fmt = classify(path)
    sc = Script(path, channel, fmt, mod, added=first_commit(path))

    sections = getattr(mod, "SECTIONS", None)
    if sections:
        for sec in sections:
            t = getattr(sec, "title", "")
            if getattr(sec, "card", True):
                spoken = getattr(sec, "spoken_title", None) or t
                sc.lines.append(Line(f"card {t!r}", t, spoken))
                sc.titles.append((f"chapter {t!r}", t))
            for i, s in enumerate(getattr(sec, "sentences", []), 1):
                sc.lines.append(as_line(f"{t!r} s{i}", s))
    for i, s in enumerate(getattr(mod, "SENTENCES", None) or [], 1):
        sc.lines.append(as_line(f"s{i}", s))
    # A sound-therapy session has no article: what luna says is INTRO and
    # OUTRO, lists of caption tuples. Read them, so the spoken rules
    # (phoneme, relief-promise, windup) reach sessions too.
    # A session with neither (the visual-only first cut of
    # `pink-noise-box-breathing`, 2026-11-21) is still a session, marked by
    # the renderer it imports - and the `session-intro` rule flags it.
    if not sections and not getattr(mod, "SENTENCES", None) and (
            getattr(mod, "INTRO", None) or getattr(mod, "OUTRO", None)
            or hasattr(mod, "render_asmr_long")
            or hasattr(mod, "render_asmr_short")):
        sc.session = True
        for name in ("INTRO", "OUTRO"):
            for i, s in enumerate(getattr(mod, name, None) or [], 1):
                sc.lines.append(as_line(f"{name.lower()} s{i}", s))
    if fmt == "short" and sc.lines and not sc.session:
        sc.titles.append(("s1, the title question", sc.lines[0].shown))

    title = getattr(mod, "TITLE", None)
    if isinstance(title, tuple) and title and isinstance(title[0], str):
        sc.lines.append(Line("title card", title[0],
                             title[1] if len(title) > 1 else title[0]))
    quiz = getattr(mod, "QUESTIONS", None)      # a quiz's list, not any constant of that name
    for qi, q in enumerate(quiz if isinstance(quiz, (list, tuple)) else [], 1):
        sc.lines.append(Line(f"q{qi}", q.question, q.question))
        for oi, o in enumerate(q.options):
            sc.lines.append(Line(f"q{qi} option {'ABCD'[oi]}", o, o))
        sc.lines.append(Line(f"q{qi} answer", q.answer, q.answer))

    meta = getattr(mod, "META", None)
    if meta is not None:
        sc.titles.insert(0, ("Meta.title", meta.title))
        for k in ("hook", "summary"):
            v = getattr(meta, k, "")
            if v:
                sc.lines.append(Line(f"Meta.{k}", v, ""))
    return sc


def first_commit(path: Path) -> str | None:
    try:
        out = subprocess.run(
            ["git", "-C", str(REPO), "log", "--diff-filter=A", "--follow",
             "--format=%as", "--", str(path.resolve().relative_to(REPO))],
            capture_output=True, text=True, timeout=20).stdout.split()
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None
    return out[-1] if out else None


# --------------------------------------------------------------------------
# The rules


@dataclass
class Rule:
    id: str
    doc: str                     # where the rule is written down
    channels: tuple[str, ...]    # () = every channel
    formats: tuple[str, ...]     # () = every format
    since: str | None = None     # binds scripts first committed after this day

    def applies(self, sc: Script) -> bool:
        return ((not self.channels or sc.channel in self.channels)
                and (not self.formats or sc.fmt in self.formats))


def rx(*alts: str) -> re.Pattern:
    return re.compile("|".join(f"(?:{a})" for a in alts), re.I)


# A claim word is excused when a negation sits just before it: "there is no
# cure", "nothing reliably removes it", "not a fix".
NEGATION = re.compile(
    r"\b(no|not|never|nothing|none|isn't|aren't|won't|doesn't|don't|can't|"
    r"cannot|without|nor|neither|no one|nobody|myth|claims?|promises?|"
    r"sold as|marketed as|called)\b[^.?!]{0,28}$", re.I)


# ...and so is a claim about the past: "every old cure went wrong", "the
# cures his doctors tried". History is the subject there, not a promise.
HISTORY_BEFORE = re.compile(
    r"\b(?:old|ancient|folk|medieval|historical|quack|miracle|so-called)\s+$",
    re.I)
HISTORY_AFTER = re.compile(
    r"^\s+(?:(?:his|her|their)\s+(?:doctors?|physicians?)|went wrong|"
    r"failed|did not work|didn't work)\b", re.I)


def unnegated(pattern: re.Pattern, text: str) -> list[str]:
    hits = []
    for m in pattern.finditer(text):
        before, after = text[:m.start()], text[m.end():]
        if NEGATION.search(before) or HISTORY_BEFORE.search(before) \
                or HISTORY_AFTER.match(after):
            continue
        hits.append(m.group(0))
    return hits


WINDUP = rx(r"here(?:'s| is) the (?:question|thing)",
            r"almost nobody asks", r"what you need to understand is",
            r"the question you should be asking")

ENGAGEMENT_CTA = rx(r"\bin the comments\b", r"\blet me know\b",
                    r"\bsubscribe\b", r"\b(?:linked|link) below\b",
                    r"\bsources? (?:are )?below\b", r"\bhit the bell\b")

DISCLAIMER = rx(r"\bfinancial advice\b", r"\bmedical advice\b")

# thecrypto.wiki: "names no price level, predicts nothing, rates no
# platform, and recommends buying or selling nothing" (video-crypto skill).
ADVICE = rx(
    r"\byou (?:should|must|need to|ought to|have to) (?:buy|sell|invest|hold|hodl|get in)\b",
    r"\b(?:buy|sell) (?:now|the dip|before it)\b",
    r"\b(?:good|right|best) (?:time|moment) to (?:buy|sell|invest|get in)\b",
    r"\bto the moon\b",
    r"\bguaranteed (?:returns?|profits?|gains?)\b",
    r"\bprice target\b",
    r"\b(?:will|is going to|is about to) (?:go up|go down|moon|pump|crash|skyrocket|explode|double|10x)\b",
    r"\b(?:will|is going to|could) (?:hit|reach) \$?\d",
    r"\b(?:best|safest) (?:exchange|wallet|coin|token|platform|crypto|place) (?:to|for)\b",
    r"\bworth (?:buying|investing in)\b",
    r"\b(?:easy|free|passive) money\b",
)

# tinnitushelp.me: "Never promise relief, improvement, or a cure - not even
# softly, not even as 'this can help'" (projects/tinnitus.md).
RELIEF = rx(
    r"\bcur(?:e|es|ed|ing)\b",
    r"\brelie(?:f|ve|ves|ved)\b",
    r"\bget rid of\b",
    r"\b(?:stop|silence|fix|eliminate|end|beat|kill) (?:your|the|my) (?:tinnitus|ringing)\b",
    r"\b(?:can|will|could|may|might|should) help\b",
    r"\bhelps? (?:you|with|reduce|ease|calm|quiet)\b",
    r"\bmake (?:it|the ringing|your tinnitus) go away\b",
    r"\breduces? (?:your|the) (?:tinnitus|ringing)\b",
    r"\bgo away for good\b",
)

# Initialisms and words espeak mangles; say what they mean instead
# (projects/tinnitus.md, "Phonemes to avoid outright").
PHONEMES = re.compile(
    r"\b(?:ENT|CBT|TMJ)\b|presbycusis|m[eé]ni[eè]re", re.I)
PHONEME_CASE = re.compile(r"\b(?:ENT|CBT|TMJ)\b")   # "ent" in a word is fine

# A clause in question word order: an auxiliary first ("Does Tinnitus Go
# Away"), or a wh-word straight into one ("What Is a Seed Phrase", "How Long
# Does It Last"). A wh-word into a subject is a noun clause and a statement -
# "How North Korea Stole $6.36 Billion" shipped that way on purpose - so it
# is left alone; whether a statement *reads* as a question is the writer's
# call (the "Why It Is Worse at Night" case in narration.md).
AUX = r"(?:is|are|was|were|does|do|did|can|could|should|will|would|has|have)"
QUESTION_ORDER = re.compile(
    rf"^(?:{AUX}|(?:how|why|what|which|who|when|where)"
    rf"(?:\s+(?:much|many|long|often|loud|far|big|bad|safe|exactly))?"
    rf"\s+{AUX})\b", re.I)

ANSWER_LETTER = rx(r"\bthe (?:correct |right )?answer is [A-D]\b",
                   r"^[A-D][.)]\s")


# `since` is the date of the commit that first wrote the rule down (found with
# `git log -S` on its wording, 2026-11-05). A rule without one has held since
# the channel's first commit.
RULES = {
    "windup": Rule("windup", "narration.md, 'Phrases that are banned'", (), (),
                   since="2026-08-19"),
    "outro-cta": Rule("outro-cta", "narration.md, 'The outro asks the question and stops'; "
                      "video-quiz skill", ("crypto", "tinnitus"), ("long", "quiz"),
                      since="2026-08-31"),
    "short-disclaimer": Rule("short-disclaimer", "narration.md, 'The compliance line is "
                             "long-form only'", ("crypto", "tinnitus"), ("short",),
                             since="2026-09-04"),
    "financial-advice": Rule("financial-advice", "video-crypto skill, 'The line that "
                             "outranks everything else'; projects/crypto.md", ("crypto",), ()),
    "relief-promise": Rule("relief-promise", "projects/tinnitus.md, 'The rule that "
                           "outranks every production consideration'", ("tinnitus",), ()),
    "phoneme": Rule("phoneme", "projects/tinnitus.md, 'Phonemes to avoid outright'",
                    ("tinnitus",), ()),
    "title-question-mark": Rule("title-question-mark", "narration.md, 'Titles: a question "
                                "gets a question mark'", ("crypto", "tinnitus"), (),
                                since="2026-08-18"),
    "answer-letter": Rule("answer-letter", "video-quiz skill; Question.answer docstring",
                          (), ("quiz",)),
    "source-post": Rule("source-post", "workflow.md step 3", ("crypto", "tinnitus"), (),
                        since="2026-08-27"),
    "demand": Rule("demand", "workflow.md step 3 (E11)", ("crypto", "tinnitus"),
                   ("long", "short"), since="2026-10-25"),
    "kicker": Rule("kicker", "video-crypto / video-tinnitus skills, 'Chapter cards are "
                   "the band card'", ("crypto", "tinnitus"), ("long",), since="2026-10-21"),
    # The editor's notes on `random-tokens-in-wallet` (2026-11-06): the new
    # tools went unused, the disclaimer sat on rain again, and four phone
    # clips showed a social feed.
    "toolbox": Rule("toolbox", "workflow.md, 'The toolbox is not optional'",
                    ("crypto", "tinnitus"), ("long",), since="2026-11-06"),
    # The editor's notes on `bitcoin-ponzi` (2026-11-25): "use at least one
    # cutout image screen, we dont use that tool much but looks good"; "at
    # 1:35 give extra second or two at the end to read the fees title which
    # we highlight"; the closing list "first lists the points and then
    # stretch them, this is confusing ... list - stretch, list - stretch".
    "cutout": Rule("cutout", "toolbox.md, 'Cut-out subject'; workflow.md, "
                   "'Write the picture first'", ("crypto", "tinnitus"), ("long",),
                   since="2026-11-25"),
    "ring-hold": Rule("ring-hold", "footage.md, 'A real page: `screencap`' "
                      "(a ringed line is held)", ("crypto", "tinnitus"), ("long",),
                      since="2026-11-25"),
    "checklist-flow": Rule("checklist-flow", "beats.md, 'Checklist: two timing "
                           "modes'", ("crypto", "tinnitus"), ("long",),
                           since="2026-11-25"),
    "disclaimer-bg": Rule("disclaimer-bg", "narration.md, 'The compliance line is "
                          "long-form only' (its background)", ("crypto", "tinnitus"),
                          ("long",), since="2026-11-06"),
    "feed-clip": Rule("feed-clip", "footage.md, 'A phone's screen is part of the "
                      "picture'", ("crypto", "tinnitus"), ("long", "short"),
                      since="2026-11-06"),
    # The editor (2026-11-06): the closing card is slow and viewers already
    # leave before the end - the last line is a plain captioned sentence.
    "short-outro": Rule("short-outro", "shorts.md, 'No outro card on a Short'",
                        ("crypto", "tinnitus"), ("short",), since="2026-11-06"),
    # The editor (2026-11-08): no one cover style is forced - pick per topic
    # and picture - but every video says which it used, so the review can
    # compare views and clicks by style.
    # The editor (2026-11-21), on the visual-only cut of
    # `pink-noise-box-breathing`: "lets not create videos without
    # instructions". A session says what the sound is and how loud to keep it.
    "session-intro": Rule("session-intro", "projects/tinnitus.md, 'Every "
                          "session speaks its instructions'", ("tinnitus",),
                          ("long", "short"), since="2026-11-21"),
    # A video that promises a free prompt ships with its page on the
    # portfolio, made like the first one (the editor, 2026-11-25: "make sure
    # when we say we have prompt in the video we create page like this for it").
    "prompt-page": Rule("prompt-page", "video-oktai skill, step 16 'The free prompt'; "
                        "the portfolio README, 'Prompts'", (), ()),
    "cover-style": Rule("cover-style", "thumbnails.md, 'Cover styles are a choice, "
                        "and every video says which'", ("crypto", "tinnitus"),
                        ("long", "short"), since="2026-11-08"),
    # The editor (2026-11-10): videos look better with fewer stock clips and
    # more custom screens - stock is fine, the whole video being stock is
    # not. The back catalogue's median was 76% (114 scripts).
    "stock-share": Rule("stock-share", "footage.md, 'Stock is at most half the "
                        "shots'", ("crypto", "tinnitus"), ("long", "short"),
                        since="2026-11-10"),
    # The editor's notes on `hardware-wallet` (2026-11-12): full-frame stock
    # and photographs one after another are boring, the videos lack drawn
    # explanation, the coin pile is everywhere, the title slate goes, and a
    # cover highlighted "IT?" over three rows of one or two words.
    "full-frame-run": Rule("full-frame-run", "footage.md, 'Never two full-frame "
                           "pictures in a row'", ("crypto", "tinnitus"),
                           ("long", "short"), since="2026-11-11"),
    "drawn-share": Rule("drawn-share", "footage.md, 'Half the shots are drawn "
                        "or framed'", ("crypto", "tinnitus"), ("long",),
                        since="2026-11-11"),
    # `stablecoin-interest` (2026-11-17): a portrait photograph in a
    # `window=` is centre-cropped to the window's landscape shape and the
    # top of the head went.
    "portrait-window": Rule("portrait-window", "footage.md, 'A portrait in "
                            "a window loses the head'", ("crypto", "tinnitus"),
                            ("long",), since="2026-11-17"),
    "beat-rotation": Rule("beat-rotation", "beats.md, 'A signature beat rests "
                          "for two videos'", ("crypto", "tinnitus"),
                          ("long", "short"), since="2026-11-11"),
    "title-slate": Rule("title-slate", "longform.md, 'No title slate'",
                        ("crypto", "tinnitus"), ("long",), since="2026-11-11"),
    "cover-headline": Rule("cover-headline", "thumbnails.md, 'A short headline "
                           "takes two rows and highlights its noun'",
                           ("crypto", "tinnitus"), ("long", "short"),
                           since="2026-11-11"),
    # 2026-11-20, the editor on the tier cover ("make it 3 rows and align
    # it ... check the diary of a ceo"): covers set their headline as one
    # centred Title Case block, `thumb.stack_headline`.
    "cover-type": Rule("cover-type", "thumbnails.md, 'The headline is one "
                       "stacked block'", ("crypto", "tinnitus"), ("long",),
                       since="2026-11-20"),
    # 2026-11-17 review: tinnitus explainer covers repeating their titles sat
    # at 0.23-2.3% CTR; GTA 6's cover asked a different question (8.56%).
    "cover-repeats-title": Rule("cover-repeats-title", "thumbnails.md, 'The "
                                "cover adds to the title'", ("crypto",
                                "tinnitus"), ("long",), since="2026-11-17"),
    # 2026-11-13, the editor on a third ring-and-arrow cover running: "we
    # need more variations to see what works".
    "cover-rotation": Rule("cover-rotation", "thumbnails.md, 'No cover style "
                           "three videos running'", ("crypto", "tinnitus"),
                           ("long", "short"), since="2026-11-13"),
}

# The most of a video's shots that may be plain stock clips (`stock-share`).
STOCK_MAX = 0.5


def _source(sc) -> str:
    """The script's text, or "" for a test's stand-in path that is not on
    disk."""
    try:
        return sc.path.read_text(errors="replace")
    except OSError:
        return ""


def is_plain_stock(sh) -> bool:
    """A stock clip shown full frame - not a captured page, not in a window."""
    clip = getattr(sh, "clip", None)
    return (clip is not None and "captures/" not in str(clip)
            and not getattr(sh, "window", None))

# The cover styles a build may declare in `COVER_STYLE`. Add a name here
# when a new kind of cover ships, with a line in thumbnails.md.
COVER_STYLES = {
    "text": "a picture and the headline, no marks",
    "arrow": "an arrow and/or a ring pointing at something in the picture",
    "beat": "a drawn graphic from the video as the cover",
    "cutout": "a cut-out subject in front of extruded (3D) headline type",
    "vector": "a drawn scene of cut-out objects and vectors (a line-up, a lab bench)",
    "tiers": "a drawn tier board, big icons in graded rows (a ranking)",
}

# `outro=` given anything but None, in code (not a comment or docstring).
OUTRO_KW = re.compile(r"^[^#\n]*\boutro\s*=\s*(?!None\b)\S", re.M)

# A depth move, a cutout, physics, or a captured page - any one of these.
TOOL_GRAPHICS = ("behind", "pile")
# Weather and water: the disclaimer's old default, which has nothing to do
# with any one video.
WEATHER = re.compile(r"rain|water|ocean|sea-|waves?|storm|fog|mist", re.I)
# A stock search for a scrolling phone returns social feeds.
FEED = re.compile(r"scroll|feed|social|instagram|tiktok|reels", re.I)


def is_full_frame(sh) -> bool:
    """A found picture filling the frame: a stock clip or a photograph, with
    no window round it and nothing drawn on it. A captured page counts as
    full frame too unless it sits in a `window=`."""
    if getattr(sh, "graphic", None) or getattr(sh, "window", None):
        return False
    if getattr(sh, "payload", None) or getattr(sh, "note", None):
        return False            # a statement or a figure card is drawn on it
    return (getattr(sh, "clip", None) is not None
            or getattr(sh, "image", None) is not None)


# Beats with a look of their own, which a viewer recognises the second time.
# The plain layouts (a list, a comparison, a figure) are not in this set.
SIGNATURE_BEATS = ("pile", "behind", "blindsign", "reel", "post", "sweep",
                   "lookalike", "mnemonic", "quorum", "shares", "stake",
                   "pool", "replicate", "airgap", "relay", "breach", "diary",
                   "reserve", "ponzi", "peers", "honeypot", "tiers")
# A cover's accent goes on the word that carries the subject, never on one
# of these.
WEAK_ACCENT = {"it", "its", "one", "this", "that", "them", "they", "you",
               "your", "is", "are", "do", "does", "a", "an", "the", "to",
               "of", "in", "on", "so", "and", "or", "be", "can", "will"}
TITLE_AT = re.compile(r"^[^#\n]*\btitle_at\s*=\s*(?!None\b)\S", re.M)


def recent_siblings(path: Path, n: int = 2) -> list[Path]:
    """The `n` scripts of the same channel and format made just before this
    one, newest first - by first commit, an uncommitted file counting as
    newest."""
    def key(q: Path):
        return (first_commit(q) or "9999-99-99", q.stat().st_mtime)
    if not path.exists():
        return []
    mine = key(path)
    sibs = [q for q in path.parent.glob("*.py")
            if q != path and not q.name.startswith("_") and key(q) < mine]
    return sorted(sibs, key=key, reverse=True)[:n]


def graphics_in(path: Path) -> set:
    try:
        src = path.read_text(errors="replace")
    except OSError:
        return set()
    return set(re.findall(r"graphic\s*=\s*[\"']([a-z]+)[\"']", src))


def shots_of(mod) -> list:
    out = []
    for sec in getattr(mod, "SECTIONS", None) or []:
        out += [sh for sh in getattr(sec, "shots", []) if sh is not None]
    out += [sh for sh in getattr(mod, "SHOTS", None) or [] if sh is not None]
    return out


@dataclass
class Finding:
    rule: str
    where: str
    detail: str


PROMISES_PROMPT = re.compile(r"\bfree prompts?\b|\bprompt\b[^.?!]{0,40}\bdescription\b", re.I)
PORTFOLIO_PROMPTS = Path.home() / "Coding/portfolio/data/prompts.json"


def prompt_page(sc: Script) -> list[Finding]:
    """A video that promises a prompt (on its closing card or in a line) has a
    `PROMPT_ID` whose page exists in the portfolio's prompts catalogue."""
    coda = getattr(sc.mod, "CODA", None) or ()
    said = " ".join(str(x) for x in (coda if isinstance(coda, (tuple, list)) else (coda,)))
    said += " " + " ".join(ln.both for ln in sc.lines)
    if not PROMISES_PROMPT.search(said):
        return []
    pid = getattr(sc.mod, "PROMPT_ID", None)
    if not pid:
        return [Finding("prompt-page", "module",
                        "the video promises a prompt but has no PROMPT_ID - add the "
                        "prompt's page to ~/Coding/portfolio (data/prompts.json, "
                        "data/prompt-pages/<id>.html, node scripts/build-prompts.mjs) "
                        "and set PROMPT_ID to its id")]
    if not PORTFOLIO_PROMPTS.exists():
        return [Finding("prompt-page", "module",
                        f"cannot check PROMPT_ID {pid!r}: {PORTFOLIO_PROMPTS} is missing")]
    import json
    ids = {p.get("id") for p in json.loads(PORTFOLIO_PROMPTS.read_text())}
    if pid not in ids:
        return [Finding("prompt-page", "module",
                        f"PROMPT_ID {pid!r} has no entry in the portfolio's "
                        "data/prompts.json - its page does not exist yet")]
    return []


def check(sc: Script) -> list[Finding]:
    f: list[Finding] = []
    on = {k for k, r in RULES.items() if r.applies(sc)}

    for ln in sc.lines:
        if "windup" in on:
            for m in WINDUP.finditer(ln.both):
                f.append(Finding("windup", ln.where, f"{m.group(0)!r} - ask the "
                                 f"question instead of announcing it"))
        if "financial-advice" in on:
            for h in unnegated(ADVICE, ln.both):
                f.append(Finding("financial-advice", ln.where,
                                 f"{h!r} in {ln.both!r}"))
        if "relief-promise" in on:
            for h in unnegated(RELIEF, ln.both):
                f.append(Finding("relief-promise", ln.where,
                                 f"{h!r} in {ln.both!r} - say what it is, "
                                 f"not what it will do"))
        if "phoneme" in on and ln.spoken:
            for m in PHONEMES.finditer(ln.spoken):
                w = m.group(0)
                if w.upper() in ("ENT", "CBT", "TMJ") and not PHONEME_CASE.match(w):
                    continue
                f.append(Finding("phoneme", ln.where, f"{w!r} is spoken - "
                                 f"give the line a (caption, spoken) pair"))
        if "short-disclaimer" in on and DISCLAIMER.search(ln.both):
            f.append(Finding("short-disclaimer", ln.where,
                             "a Short never carries the compliance line"))
        if "answer-letter" in on and ln.where.endswith("answer") \
                and ANSWER_LETTER.search(ln.shown):
            f.append(Finding("answer-letter", ln.where,
                             "the format names the letter; `answer` is the "
                             "because only"))

    if "outro-cta" in on and sc.lines:
        spoken = [ln for ln in sc.lines if ln.spoken and not
                  ln.where.startswith("Meta.")]
        for ln in spoken[-2:]:
            for m in ENGAGEMENT_CTA.finditer(ln.both):
                f.append(Finding("outro-cta", ln.where,
                                 f"{m.group(0)!r} - the closing line asks and "
                                 f"stops; the description carries the CTA"))

    if "title-question-mark" in on:
        for where, t in sc.titles:
            for part in re.split(r"(?<=\?)|[:–—|]| - ", t):
                part = part.strip()
                if QUESTION_ORDER.match(part) and not part.endswith("?"):
                    f.append(Finding("title-question-mark", where,
                                     f"{part!r} reads as a question - "
                                     f"invert it and punctuate it"))

    if "source-post" in on and not hasattr(sc.mod, "SOURCE_POST"):
        text = sc.path.read_text(errors="replace")
        if not re.search(r"/posts/[a-z0-9-]+|content/posts/[a-z0-9-]+\.mdx",
                         text):
            f.append(Finding("source-post", "module",
                             "no SOURCE_POST - topics.py cannot see which "
                             "article this covers (None for an off-site topic)"))
    if "prompt-page" in on:
        f.extend(prompt_page(sc))
    if "demand" in on and not hasattr(sc.mod, "DEMAND"):
        f.append(Finding("demand", "module", "no DEMAND - the review cannot "
                         "tag this video (None when it had no evidence)"))
    if "session-intro" in on and sc.session and not getattr(sc.mod, "INTRO", None):
        f.append(Finding("session-intro", "module",
                         "a session with no INTRO - luna has to say what the "
                         "sound is, how loud to keep it and the pattern"))
    # A session's cover is the fixed `render_session_thumb` format, not an
    # article cover style, so the style rules do not apply to it.
    if "cover-style" in on and not sc.session:
        style = getattr(sc.mod, "COVER_STYLE", None)
        if style is None:
            f.append(Finding("cover-style", "module",
                             "no COVER_STYLE - the review cannot compare this "
                             f"cover's style ({', '.join(COVER_STYLES)})"))
        elif style not in COVER_STYLES:
            f.append(Finding("cover-style", "module",
                             f"COVER_STYLE {style!r} is not one of "
                             f"{', '.join(COVER_STYLES)} - add it to "
                             "COVER_STYLES and thumbnails.md if it is new"))
    if "cover-rotation" in on:
        style = getattr(sc.mod, "COVER_STYLE", None)
        prev = []
        for q in recent_siblings(sc.path):
            m = re.search(r"^COVER_STYLE\s*=\s*[\"']([a-z]+)[\"']",
                          q.read_text(errors="replace"), re.M)
            prev.append(m.group(1) if m else None)
        # A session always takes the session cover (thumbnails.md, "A
        # session's cover leads with..."), so rotation does not apply to it
        # (2026-12-02, crickets-21-breathing).
        if (style and style != "session" and len(prev) == 2
                and prev[0] == prev[1] == style):
            f.append(Finding("cover-rotation", "module",
                             f"COVER_STYLE {style!r} is the third in a row - "
                             "the last two covers were it too; pick another "
                             f"style ({', '.join(COVER_STYLES)})"))
    shots = shots_of(sc.mod)
    if "toolbox" in on and shots:
        used = [sh for sh in shots
                if getattr(sh, "graphic", None) in TOOL_GRAPHICS
                or getattr(sh, "parallax", 0) or getattr(sh, "isolate", 0)
                or getattr(sh, "pop", False)
                or "captures/" in str(getattr(sh, "clip", "") or "")]
        if not used:
            f.append(Finding("toolbox", "shots", "no captured page, depth move, "
                             "cutout or pile anywhere - a real page "
                             "(`screencap`), the site's photo with `behind`/"
                             "`isolate`/`parallax`, or `pile` for money moving"))
    if "cutout" in on and shots:
        cut = [sh for sh in shots
               if getattr(sh, "graphic", None) == "behind"
               or getattr(sh, "parallax", 0) or getattr(sh, "isolate", 0)
               or getattr(sh, "pop", False)]
        if not cut:
            f.append(Finding("cutout", "shots", "no cut-out screen - a person "
                             "or object cut out of its photo: `behind` (a word "
                             "between room and subject), `isolate`, `pop` or "
                             "`parallax`"))
    for sec in getattr(sc.mod, "SECTIONS", None) or []:
        sshots = list(getattr(sec, "shots", []) or [])
        sgaps = list(getattr(sec, "gaps", []) or [])
        for i, sh in enumerate(sshots):
            if sh is None:
                continue
            held = i + 1 < len(sshots) and sshots[i + 1] is None
            clip = str(getattr(sh, "clip", "") or "")
            side = Path(clip).with_suffix(".json") if clip else None
            ringed = True
            if side is not None and side.is_file():
                try:
                    ringed = bool(json.loads(side.read_text()).get("ring"))
                except ValueError:
                    pass
            if ("ring-hold" in on and "captures/" in clip and not held and ringed
                    and i < len(sgaps) and sgaps[i] < 1.5):
                f.append(Finding("ring-hold", Path(clip).name,
                                 f"a captured page with gap {sgaps[i]:.2f} after "
                                 "its sentence - give the ringed line 1.5-2.3s "
                                 "to be read before the cut"))
            pay = getattr(sh, "payload", ()) or ()
            if ("checklist-flow" in on and getattr(sh, "graphic", None) == "checklist"
                    and not (len(pay) > 2 and pay[2] is True)):
                f.append(Finding("checklist-flow", getattr(sec, "title", "section"),
                                 "a long-form checklist that lists everything "
                                 "and then strikes it - say each verdict in its "
                                 "own chunk and pass flow=True"))
    if "disclaimer-bg" in on:
        from video_automation.longform.meta import is_disclaimer
        for sh in shots:
            pay = getattr(sh, "payload", ()) or ()
            line = pay[1] if (isinstance(pay, tuple) and len(pay) > 1
                              and isinstance(pay[1], str)) else ""
            clip = getattr(sh, "clip", None)
            if line and is_disclaimer(line) and clip is not None \
                    and WEATHER.search(Path(clip).parent.name):
                f.append(Finding("disclaimer-bg", Path(clip).parent.name,
                                 "the disclaimer sits on weather - put it on "
                                 "this video's own subject (`stillclip`)"))
    if "short-outro" in on:
        try:
            src = sc.path.read_text()
        except OSError:
            src = ""
        # Drop the module docstring, which may quote the old call.
        doc = getattr(sc.mod, "__doc__", None) or ""
        if doc:
            src = src.replace(doc, "", 1)
        if OUTRO_KW.search(src):
            f.append(Finding("short-outro", "render call",
                             "an `outro=` closing card - say the last line as an "
                             "ordinary sentence instead"))
    if "stock-share" in on and shots:
        n = sum(1 for sh in shots if is_plain_stock(sh))
        if n / len(shots) > STOCK_MAX:
            f.append(Finding("stock-share", "shots",
                             f"{n} of {len(shots)} shots are plain stock clips "
                             f"({n / len(shots):.0%}) - at most half: a drawn "
                             "beat, a site photo, a captured page, or "
                             "`window=` on a clip"))
    if "full-frame-run" in on and shots:
        # Per section, in order; a None slot (the picture held) is skipped
        # by `shots_of`, which is right - a hold is the same picture.
        seqs = [[sh for sh in getattr(sec, "shots", []) if sh is not None]
                for sec in getattr(sc.mod, "SECTIONS", None) or []]
        flat = [sh for seq in seqs for sh in seq] or shots
        # A chapter card sits between two carded sections, so a run cannot
        # cross one.
        starts, k = set(), 0
        for sec, seq in zip(getattr(sc.mod, "SECTIONS", None) or [], seqs):
            if getattr(sec, "card", True):
                starts.add(k)
            k += len(seq)
        run = 0
        for i, sh in enumerate(flat):
            if i in starts:
                run = 0
            run = run + 1 if is_full_frame(sh) else 0
            if run == 2:
                a = flat[i - 1]
                names = [Path(str(getattr(x, "clip", None)
                                  or getattr(x, "image", None))).name
                         for x in (a, sh)]
                f.append(Finding("full-frame-run", f"shots {i}-{i + 1}",
                                 f"{names[0]} then {names[1]}, both full "
                                 "frame - put one in a `window=`, draw the "
                                 "beat, or use `callout`/`spotlight`/`behind` "
                                 "on the photo"))
    if "portrait-window" in on and shots:
        for i, sh in enumerate(shots, 1):
            img = getattr(sh, "image", None)
            if img is None or not getattr(sh, "window", None):
                continue
            try:
                from PIL import Image as _I
                w, h = _I.open(img).size
            except Exception:
                continue
            if h > w:
                f.append(Finding("portrait-window", f"shot {i}",
                                 f"{Path(str(img)).name} is {w}x{h}, taller "
                                 "than wide, in a `window=` - the window "
                                 "crops it to landscape from the middle; put "
                                 "it on a 16:9 canvas of its own blurred "
                                 "edges first"))
    if "drawn-share" in on and shots:
        n = sum(1 for sh in shots if not is_full_frame(sh))
        if n / len(shots) < 0.5:
            f.append(Finding("drawn-share", "shots",
                             f"only {n} of {len(shots)} shots are drawn or "
                             f"framed ({n / len(shots):.0%}) - at least half: "
                             "a beat, a window, a labelled photo"))
    if "beat-rotation" in on and shots:
        mine = {getattr(sh, "graphic", None) for sh in shots} & set(SIGNATURE_BEATS)
        sibs = recent_siblings(sc.path)
        for g in sorted(mine):
            used = [q.stem for q in sibs if g in graphics_in(q)]
            if used:
                f.append(Finding("beat-rotation", f"`{g}`",
                                 f"also in {', '.join(used)} - a signature "
                                 "beat rests for two videos; draw this one "
                                 "another way or build a new beat"))
    if "title-slate" in on:
        try:
            src = sc.path.read_text()
        except OSError:
            src = ""
        doc = getattr(sc.mod, "__doc__", None) or ""
        if doc:
            src = src.replace(doc, "", 1)
        if TITLE_AT.search(src):
            f.append(Finding("title-slate", "render call",
                             "`title_at=` draws the title slate - the editor "
                             "retired it; the opener and the first chapter "
                             "card carry the title"))
    if "cover-headline" in on:
        head = getattr(sc.mod, "HEADLINE", None)
        if isinstance(head, str) and head.strip():
            rows = [r for r in head.split("\n") if r.strip()]
            words = re.findall(r"[\w'$%.,+-]+", head.replace("[", " ").replace("]", " "))
            # The two-row cap is for the old ALL CAPS `_headline` only; a
            # `stack_headline` block is three or four short rows by design.
            stacked = "stack_headline(" in _source(sc)
            if len(rows) >= 3 and len(words) <= 6 and not stacked:
                f.append(Finding("cover-headline", "HEADLINE",
                                 f"{len(words)} words on {len(rows)} rows - "
                                 "six words or fewer take two rows"))
            for run in re.findall(r"\[([^\]]+)\]", head):
                ws = [w.strip("?!.,").lower() for w in run.split()]
                if ws and all(w in WEAK_ACCENT for w in ws):
                    f.append(Finding("cover-headline", "HEADLINE",
                                     f"the accent is on {run!r} - highlight "
                                     "the word that names the subject"))
    if "cover-type" in on:
        text = _source(sc)
        # The cover code may live in this file or, for a Short, in its long
        # form's (`thumbs()` loading it); only a file that draws its own
        # headline is judged.
        if "_headline(" in text.replace("stack_headline(", ""):
            f.append(Finding("cover-type", "thumbs()",
                             "the cover sets its headline with `_headline` - "
                             "use `thumb.stack_headline(im, rows, box)`: three "
                             "or four Title Case rows, one centred block"))
    if "cover-repeats-title" in on:
        head = getattr(sc.mod, "HEADLINE", None) or getattr(sc.mod, "THUMB_HEADLINE", None)
        meta = getattr(sc.mod, "META", None)
        title = getattr(meta, "title", None)
        if isinstance(head, str) and isinstance(title, str):
            norm = lambda t: [w.strip("?!.,:'\"").lower() for w in
                              re.findall(r"[\w'$%]+", t.replace("[", " ").replace("]", " "))]
            hw, tw = norm(head), set(norm(title))
            hw = [w for w in hw if w]
            if len(hw) >= 3 and sum(w in tw for w in hw) / len(hw) >= 0.75:
                f.append(Finding("cover-repeats-title", "HEADLINE",
                                 f"{head!r} repeats the title - the cover "
                                 "carries the stake or the Short's question, "
                                 "the title carries the search phrase"))
    if "feed-clip" in on:
        seen = set()
        for sh in shots:
            clip = getattr(sh, "clip", None)
            if clip is None or "captures/" in str(clip):
                continue
            slug = Path(clip).parent.name
            if FEED.search(slug) and clip not in seen:
                seen.add(clip)
                f.append(Finding("feed-clip", f"{slug}/{Path(clip).name}",
                                 "from a scrolling-phone search - look at what is "
                                 "on its screen; a social feed is off-topic"))
    if "kicker" in on:
        for sec in getattr(sc.mod, "SECTIONS", None) or []:
            if getattr(sec, "card", True) and not getattr(sec, "kicker", ""):
                f.append(Finding("kicker", f"chapter {sec.title!r}",
                                 "no kicker - the band card shows 'CHAPTER n'"))
    return f


# --------------------------------------------------------------------------


def environmental(e: Exception) -> bool:
    """An import that fails for want of this machine, not of the script.

    A sibling package (`audiobook_automation` for the read-along samples) or a
    macOS font used at import time - `crypto-short/crypto-exchanges` measures
    its `compare` text when it loads. `core.fontshim` is deliberately not
    installed here: what a script draws should be judged in the real fonts.
    (No script *writes* at import any more - `workflow.md` step 3.)
    """
    if isinstance(e, ModuleNotFoundError):
        return not (e.name or "").startswith("video_automation")
    return isinstance(e, OSError) and "cannot open resource" in str(e)


def shallow() -> bool:
    try:
        return subprocess.run(
            ["git", "-C", str(REPO), "rev-parse", "--is-shallow-repository"],
            capture_output=True, text=True, timeout=10).stdout.strip() == "true"
    except (OSError, subprocess.TimeoutExpired):
        return False


def report(path: Path, quiet: bool = False) -> tuple[int, int]:
    """Print one script's findings. Returns (flags, predates)."""
    try:
        sc = load(path)
    except Exception as e:
        if environmental(e):
            print(f"\n{path}\n  - not checked here: {type(e).__name__}: {e}")
            return 0, 0
        print(f"\n{path}\n  ! does not import: {type(e).__name__}: {e}")
        return 1, 0
    flags, old = [], []
    for fd in check(sc):
        since = RULES[fd.rule].since
        (old if since and sc.added and sc.added <= since else flags).append(fd)
    if quiet and not flags:
        return 0, len(old)
    print(f"\n{path}  [{sc.channel} {sc.fmt}"
          f"{', added ' + sc.added if sc.added else ', not committed'}]")
    for fd in flags:
        print(f"  ! {fd.rule:20s} {fd.where}: {fd.detail}")
    if old:
        rules = sorted({fd.rule for fd in old})
        print(f"  - predates {', '.join(rules)} ({len(old)} finding(s), "
              f"not flagged)")
    if not flags and not old:
        print("  ok")
    return len(flags), len(old)


def main() -> None:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("projects", nargs="*", type=Path,
                    help="projects/*/*.py build scripts")
    ap.add_argument("--all", action="store_true",
                    help="every crypto, tinnitus and quiz script, flagged "
                         "ones only")
    ap.add_argument("--rules", action="store_true",
                    help="list the rules and where each is written down")
    args = ap.parse_args()

    if args.rules:
        for r in RULES.values():
            scope = "/".join(r.channels or ("all",)) + " " + "/".join(
                r.formats or ("all",))
            since = f"  since {r.since}" if r.since else ""
            print(f"{r.id:20s} {scope:28s} {r.doc}{since}")
        return
    paths = list(args.projects)
    if args.all:
        paths = sorted(p for d in ("crypto-long", "crypto-short",
                                   "tinnitus-long", "tinnitus-short",
                                   "quiz-crypto", "quiz-tinnitus")
                       for p in (REPO / "projects" / d).glob("*.py"))
    if not paths:
        ap.error("name one or more scripts, or pass --all")
    if shallow():
        print("! shallow clone: first-commit dates stop at the clone boundary, "
              "so older scripts look new. Run `git fetch --unshallow` first.")
    total = old = flagged = 0
    for p in paths:
        n, o = report(p, quiet=args.all)
        total += n
        old += o
        flagged += bool(n)
    print(f"\n{len(paths)} script(s): {total} flag(s) in {flagged}, "
          f"{old} older finding(s) predate their rule")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
