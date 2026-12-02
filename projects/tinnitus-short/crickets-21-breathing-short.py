"""Cricket Sounds, 2:1 breathing on the clock guide - vertical Short, the long form's companion.

The Short of `tinnitus-long/crickets-21-breathing-60min.py`: same bed
(*Crickets*, Earth's Lullaby), same pattern, same guide, same look
(`CricketBokeh`, this pair's own) at the long form's period. A masking bed
like its long form (see that file's docstring for the measurements), so it
carries the "just below your tinnitus" line.

* **Narrated, like its long form**, in two cards: the sound and the level,
  then the count.
* **`cycles=3` at 4-in/8-out**, a 36s breathing block, so the whole Short
  stays under a minute (four 12s cycles would run past it).
* **`look_period=60.0`**, the long form's loop, so the two move alike.
* **`bed_file_skip=40.0`**, well past the file's 5.5s fade-in; 600s of
  source, so no tiling.
* **The outro asks for a save, and nothing else** (`docs/video/projects/
  tinnitus.md`, "The Short's outro asks for a save").

    PYTHONPATH=. .venv/bin/python projects/tinnitus-short/crickets-21-breathing-short.py
"""

from pathlib import Path

from video_automation.core.brand import TINNITUS
from video_automation.longform.thumb import render_session_thumb_short
from video_automation.tinnitus.asmr import render_asmr_short
from video_automation.tinnitus.session_looks.cricket_bokeh_21 import CricketBokeh

SOURCE_POST = None  # off-site: a sound-therapy session, no article
DEMAND = ("'crickets sounds for tinnitus' 2026-12-02: Treble Health 'Tinnitus Relief? "
          "Try Listening to Cricket Sounds' 2.28M")
COVER_STYLE = "session"

DESKTOP = Path.home() / "Desktop"
OUT = DESKTOP / "Cricket Sounds for Tinnitus + 2-1 Breathing (Short).mp4"
SOURCE = DESKTOP / "Crickets.mp3"

INHALE, HOLD, EXHALE, REST, CYCLES = 4.0, 0.0, 8.0, 0.0, 3
LOOP = 5 * (INHALE + HOLD + EXHALE + REST)    # the long form's 60.0
LOOK = CricketBokeh
GUIDE = "clock"

INTRO = [
    ("Crickets at night.", "Keep them just below your tinnitus."),
    ("Breathe in for four,", "then slowly out for eight."),
]

OUTRO = [
    ("If this helped,",
     "save it for the next time you need it.",),
]


if __name__ == "__main__":
    out, total = render_asmr_short(
        INTRO, OUTRO, OUT, Path("/tmp/tinnitus-short-asmr-crickets-21"),
        bed_file=SOURCE, bed_file_skip=40.0,
        cycles=CYCLES, inhale=INHALE, hold=HOLD, exhale=EXHALE, rest=REST,
        look=LOOK, look_period=LOOP, guide=GUIDE, voice="luna", keep_work=True,
    )
    print(out, f"{total:.1f}s")
    print(render_session_thumb_short(
        OUT.with_suffix(".jpg"), TINNITUS, minutes=1,
        headline="Cricket Sounds", pattern="2:1 breathing", accent="yellow", look=LOOK))
