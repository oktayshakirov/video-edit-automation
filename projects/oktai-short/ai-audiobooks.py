"""How I make audiobooks with AI - the Short of the pair (~38 s).

**Rebuilt 2026-11-27, his review of the first cut:** "after this the Short is
losing me, it's very confusing and there is no clear point - either rearrange
it and make it better or don't make it at all." Its one point now, in order:
everyone sells a shortcut, the shortcut is a copy, mine came from what I
already knew, Claude turned it into books that are in real stores - so can
you make money? Maybe, but not by copying. The AI did the work, the topic was
mine. "Every fact gets checked" is out (a process detail that broke the line
of the story), and two lines come from the long form's read (`PINS`).

His other notes: the camera box only where it fits a 9:16 frame and gone
right after "copy" (no second box on "Each one is ..."); the job book joins
the articles flowing into books; a chat in place of the terminal for "Claude
turned each one into a book"; smaller store badges, landing on the books.

Sources and pictures are the long form's (`projects/oktai-long/
ai-audiobooks.py`); the Short never pitches.

Run: `PYTHONPATH=. .venv/bin/python projects/oktai-short/ai-audiobooks.py [--draft]`
"""

import importlib.util
import sys
from pathlib import Path

from video_automation.crypto.shots import Shot
from video_automation.oktai import build_short, screen

_spec = importlib.util.spec_from_file_location(
    "ai_audiobooks_long", Path(__file__).resolve().parents[1] / "oktai-long/ai-audiobooks.py")
LONG = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(LONG)

NAME = LONG.NAME
TITLE = "I made 5 audiobooks with AI. None of them are copies."   # [CHECK] his pick

# Role titles only, never an employer: from the job search's own shortlists
# (`~/Coding/job-search/shortlists`, the "Role @ Company" column).
JOB_TITLES = ["React Native Engineer", "Full Stack Developer", "Product Engineer",
              "Voice AI Product Engineer", "Frontend React Developer",
              "AI-Native Software Engineer", "Technical Support Engineer",
              "Full-Stack & AI Engineer", "Frontend Engineer"]
# The lessons behind Stop Making AI Slop, as headings in the video docs
# (`docs/video/*.md`, "## ..." lines).
LESSONS = ["The screen has to say what the voice is saying",
           "Every short opens by asking its own title question",
           "Silence is punctuation, and it has to be written",
           "Do not open two shots in a row on the same clip",
           "A statement card needs a line handing off to it",
           "Choose the beats before writing the script"]
# Four sources becoming four books, a 2x2 (2026-11-27: "add the book for jobs
# in AI with the same effect", then "add also the AI slop book").
SOURCES = ([LONG.ARTICLES[0][0], LONG.ARTICLES[0][1],
            (JOB_TITLES, str(LONG.COVER["jobs"]), "587 postings", "1 book"),
            (LESSONS, str(LONG.COVER["slop"]), "12,101 lines of notes", "1 book")], "")

CLAUDE_CHAT = ([("me", "turn my articles into an audiobook?"),
                ("ai", "On it. Thirteen chapters, every fact sourced.")],
               LONG.PEOPLE, "")


SENTENCES = [
    ("Everyone online says you can make money", "by publishing audiobooks made with AI."),
    ("Take a popular book,", "let AI rewrite it,", "and upload it."),
    ("But that's just a copy of someone else's work.",),
    ("I made five audiobooks with AI,", "and none of them is a copy."),
    ("Each one is something I already knew.",),
    ("Years of my tinnitus and crypto articles,", "my job search,",
     "and every mistake I made with AI videos."),
    ("Claude turned each one into an hour long book.",),
    ("A free voice on my laptop reads it,", "and it goes out to Spotify and Google Play."),
    # From the long form's read (`PINS`): the question, and its answer.
    ("So,", "can you make money with AI audiobooks?"),
    # The end (2026-11-27: "end the Short at copying someone else's book").
    ("Maybe.", "But not by copying someone else's book."),
]
GAPS = [0.4, 0.4, 0.5, 0.4, 0.5, 0.5, 0.5, 0.6, 0.4, 0.4]
SHOTS = [
    # The long form's search screen: the bar on top, the recording under it.
    Shot(graphic="searchbar", payload=LONG.SEARCHBAR),
    Shot(graphic="steps", ground="grid",
         payload=([s for i, s in enumerate(LONG.SHORTCUT[0]) if i != 2],
                  LONG.SHORTCUT[1], None, True)),
    Shot(graphic="behind", payload=(str(LONG.CRINGE), "COPIED", "", "fly", None, True,
                                    "warning")),
    # Sealed on line 4 (the camera box under them, clear of the cards),
    # turning over on line 5.
    # All five: the line says five (2026-11-27), in a 3+2.
    Shot(graphic="shelf", payload=LONG.SEALED),
    None,
    Shot(graphic="distill", payload=SOURCES),
    Shot(graphic="chat", payload=CLAUDE_CHAT),
    Shot(graphic="drop", payload=LONG.ON_SALE),
    Shot(graphic="say", payload=(["So,", "can you make money with AI audiobooks?"],
                                 ["money"])),
    Shot(graphic="steps", ground="grid",
         payload=([s for i, s in enumerate(LONG.SHORTCUT[0]) if i != 2],
                  LONG.SHORTCUT[1], None, True),
         together=True, verdict=("wrong", "Not the way"), verdict_at=0.4),
]

PICKUPS: list[str] = []

# The box once, on "I made five audiobooks ... a copy", gone with "copy";
# none at the end (2026-11-27: "remove the last part with facecam").
FACE_HOOK = False
FACE = [("I made five audiobooks with AI", 4.0)]

# Every line pinned to its read: the Short's own from 16:53 on, and two of the
# long form's close (15:22, 15:35). Times from the reports of 2026-11-26.
WINDOW = None
PINS: dict = {
    "Everyone online says you can make money by publishing audiobooks made with AI.":
        (1013.30, 1018.25),
    "Take a popular book, let AI rewrite it, and upload it.": (1019.25, 1023.40),
    "But that's just a copy of someone else's work.": (1025.60, 1028.45),
    "I made five audiobooks with AI, and none of them is a copy.": (1053.80, 1058.10),
    "Each one is something I already knew.": (1061.50, 1064.40),
    # From 17:47.42: past the mouth sound at 17:47.32, before the soft "Y" of
    # "Years" (17:47.62 clipped it - heard as "Here's").
    "Years of my tinnitus and crypto articles, my job search, and every mistake I made "
    "with AI videos.": (1067.42, 1073.15),
    # The clean second read (17:55.5-17:58.0): Whisper heard it as "Cloud
    # joint is" and the first cut lost "Claude turned".
    "Claude turned each one into an hour long book.": (1075.45, 1078.05),
    "A free voice on my laptop reads it, and it goes out to Spotify and Google Play.":
        (1087.75, 1092.80),
    "So, can you make money with AI audiobooks?": (922.20, 925.10),
    "Maybe. But not by copying someone else's book.": (934.85, 938.60),
}


def main() -> None:
    out, total = build_short(SENTENCES, SHOTS, NAME, face=FACE, last=None,
                             hook=3.0 if FACE_HOOK else None, gap=GAPS,
                             opener_holds=True, emblem="microphone", window=WINDOW,
                             pins=PINS, free=True, draft="--draft" in sys.argv)
    print(out, round(total, 1))


if __name__ == "__main__":
    main()
