"""Soft White Noise, 6-6 breathing on the ring - vertical Short, the long form's companion.

The Short of `tinnitus-long/soft-white-noise-66-breathing-60min.py`: same bed
(*Silver Veil*, Colors of Calm), same pattern, same guide, same look
(`SilverBirch`, this pair's own) at the long form's period. A masking bed
like its long form (see that file's docstring for the measurements), so it
carries the "just under your tinnitus" line.

* **`cycles=3` at 6-in/6-out**, a 36s breathing block, so the whole Short
  stays under a minute.
* **`look_period=60.0`**, the long form's loop, so the two move alike.
* **The bed is the long form's file**; run the long form first (or its
  `silver_veil()`) if it is missing. `bed_file_skip=40.0`.
* **The outro asks for a save, and nothing else** (`docs/video/projects/
  tinnitus.md`, "The Short's outro asks for a save").

    PYTHONPATH=. .venv/bin/python projects/tinnitus-short/soft-white-noise-66-breathing-short.py
"""

from pathlib import Path

from video_automation.core.brand import TINNITUS
from video_automation.longform.thumb import render_session_thumb_short
from video_automation.tinnitus.asmr import render_asmr_short
from video_automation.tinnitus.session_looks.silver_birch_66 import SilverBirch, SilverBirchCover

SOURCE_POST = None  # off-site: a sound-therapy session, no article
DEMAND = ("'soft white noise for tinnitus' 2026-12-04: Let's Find Out '10 Hours of Soft "
          "White Noise' 26.9M; our own white-noise sessions 41 views a day vs themed 0.6-5")
COVER_STYLE = "session"

DESKTOP = Path.home() / "Desktop"
OUT = DESKTOP / "Soft White Noise for Tinnitus + 6-6 Breathing (Short).mp4"
SOURCE = DESKTOP / "colors-of-calm" / "session" / "01 Silver Veil (61 min).wav"

INHALE, HOLD, EXHALE, REST, CYCLES = 6.0, 0.0, 6.0, 0.0, 3
LOOP = 5 * (INHALE + HOLD + EXHALE + REST)    # the long form's 60.0
LOOK = SilverBirch
GUIDE = "ring"

INTRO = [
    ("Soft white noise.", "Keep it just under your tinnitus."),
    ("Breathe in for six,", "and out for six."),
]

OUTRO = [
    ("If this helped,",
     "save it for the next time you need it.",),
]


def cover() -> Path:
    return render_session_thumb_short(
        OUT.with_suffix(".jpg"), TINNITUS, minutes=1,
        headline="Soft White Noise", pattern="6-6 breathing", accent="yellow", look=SilverBirchCover, size=150)


if __name__ == "__main__":
    out, total = render_asmr_short(
        INTRO, OUTRO, OUT, Path("/tmp/tinnitus-short-asmr-soft-white-66"),
        bed_file=SOURCE, bed_file_skip=40.0,
        cycles=CYCLES, inhale=INHALE, hold=HOLD, exhale=EXHALE, rest=REST,
        look=LOOK, look_period=LOOP, guide=GUIDE, voice="luna", keep_work=True,
    )
    print(out, f"{total:.1f}s")
    print(cover())
