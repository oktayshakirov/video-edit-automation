"""Ocean Waves, box breathing on the clock - vertical Short, the long form's companion.

The Short of `tinnitus-long/ocean-waves-box-breathing-60min.py`: same bed
(*Harmonious Waves*, Water Sound Therapy), same pattern, same guide, same
look (`MoonTide`, this pair's own) at the long form's period. A masking bed
like its long form (see that file's docstring for the measurements), so it
carries the "just under your tinnitus" line.

* **`cycles=2` at 4-4-4-4**, a 32s breathing block, so the whole Short
  stays under a minute (the pink-noise box Short's count).
* **`look_period=64.0`**, the long form's loop, so the two move alike.
* **The bed is the album MP3**, `bed_file_skip=40.0`, well past its 3s fade
  in; 30 minutes of file, so no tiling.
* **The outro asks for a save, and nothing else** (`docs/video/projects/
  tinnitus.md`, "The Short's outro asks for a save").

    PYTHONPATH=. .venv/bin/python projects/tinnitus-short/ocean-waves-box-breathing-short.py
"""

from pathlib import Path

from video_automation.core.brand import TINNITUS
from video_automation.longform.thumb import render_session_thumb_short
from video_automation.tinnitus.asmr import render_asmr_short
from video_automation.tinnitus.session_looks.moon_tide_box import MoonTide, MoonTideCover

SOURCE_POST = None  # off-site: a sound-therapy session, no article
DEMAND = ("'ocean waves for tinnitus' 2026-12-07: Nature SFX 'Ocean Waves ... Tinnitus' "
          "5.6M, Sound Relief 'Ocean Waves | Tinnitus Masking' 102K; Pocket Breath Coach "
          "'4-4-4-4 Box Breathing' 443K")
COVER_STYLE = "session"

DESKTOP = Path.home() / "Desktop"
OUT = DESKTOP / "Ocean Waves for Tinnitus + Box Breathing (Short).mp4"
SOURCE = DESKTOP / "aqua-rhapsody" / "HarmoniousWaves.mp3"

INHALE, HOLD, EXHALE, REST, CYCLES = 4.0, 4.0, 4.0, 4.0, 2
LOOP = 4 * (INHALE + HOLD + EXHALE + REST)    # the long form's 64.0
LOOK = MoonTide
GUIDE = "clock"
# 4 dB under the default: the bright hiss peaked at -0.1 dBFS at the
# default level, and the editor asked for the bed lower (2026-12-07).
BED_LUFS = -27.0

INTRO = [
    ("Ocean waves,", "with box breathing."),
    ("Keep them just under your tinnitus,", "and follow the hand."),
    ("In for four, hold for four,", "out for four, hold for four."),
]

OUTRO = [
    ("If this helped,",
     "save it for the next time you need it.",),
]


def cover() -> Path:
    return render_session_thumb_short(
        OUT.with_suffix(".jpg"), TINNITUS, minutes=1,
        headline="Ocean Waves", pattern="box breathing", accent="yellow", look=MoonTideCover, size=150)


if __name__ == "__main__":
    out, total = render_asmr_short(
        INTRO, OUTRO, OUT, Path("/tmp/tinnitus-short-asmr-ocean-waves-box"),
        bed_file=SOURCE, bed_file_skip=40.0, bed_lufs=BED_LUFS,
        cycles=CYCLES, inhale=INHALE, hold=HOLD, exhale=EXHALE, rest=REST,
        look=LOOK, look_period=LOOP, guide=GUIDE, voice="luna", keep_work=True,
    )
    print(out, f"{total:.1f}s")
    print(cover())
