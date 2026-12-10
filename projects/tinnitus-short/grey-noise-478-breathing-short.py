"""Grey Noise, 4-7-8 breathing on the path - vertical Short, the long form's companion.

The Short of `tinnitus-long/grey-noise-478-breathing-60min.py`: same bed
(*Grey Balance*, Colors of Calm), same pattern, same guide, same look
(`GreyCairn`, this pair's own) at the long form's period. A masking bed
like its long form (see that file's docstring for the measurements), so it
carries the "just under your tinnitus" line.

* **`cycles=2` at 4-7-8**, a 38s breathing block, so the whole Short stays
  under a minute.
* **`look_period=57.0`**, the long form's loop, so the two move alike.
* **The bed is the long form's file**; run the long form first (or its
  `grey_balance()`) if it is missing. `bed_file_skip=40.0`.
* **The outro asks for a save, and nothing else** (`docs/video/projects/
  tinnitus.md`, "The Short's outro asks for a save").

    PYTHONPATH=. .venv/bin/python projects/tinnitus-short/grey-noise-478-breathing-short.py
"""

from pathlib import Path

from video_automation.core.brand import TINNITUS
from video_automation.longform.thumb import render_session_thumb_short
from video_automation.tinnitus.asmr import render_asmr_short
from video_automation.tinnitus.session_looks.grey_cairn_478 import GreyCairn, GreyCairnCover

SOURCE_POST = None  # off-site: a sound-therapy session, no article
DEMAND = ("'grey noise' 2026-12-10: Dalesnale 'Grey Noise Ambient Sound for Ten Hours' "
          "2.1M; 'grey noise for tinnitus': Treble Health 'Slate Grey Noise' 28K; "
          "no grey-noise session on the channel yet")
COVER_STYLE = "session"

DESKTOP = Path.home() / "Desktop"
OUT = DESKTOP / "Grey Noise for Tinnitus + 4-7-8 Breathing (Short).mp4"
SOURCE = DESKTOP / "colors-of-calm" / "session" / "03 Grey Balance (61 min).wav"

INHALE, HOLD, EXHALE, REST, CYCLES = 4.0, 7.0, 8.0, 0.0, 2
LOOP = 3 * (INHALE + HOLD + EXHALE + REST)    # the long form's 57.0
LOOK = GreyCairn
GUIDE = "path"

INTRO = [
    ("Grey noise.", "Keep it just under your tinnitus."),
    ("Follow the dot:",
     ("in for 4, hold for 7, out for 8.", "in for four, hold for seven, out for eight.")),
]

OUTRO = [
    ("If this helped,",
     "save it for the next time you need it.",),
]


def cover() -> Path:
    return render_session_thumb_short(
        OUT.with_suffix(".jpg"), TINNITUS, minutes=1,
        headline="Grey Noise", pattern="4-7-8 breathing", accent="yellow", look=GreyCairnCover, size=150)


if __name__ == "__main__":
    out, total = render_asmr_short(
        INTRO, OUTRO, OUT, Path("/tmp/tinnitus-short-asmr-grey-noise-478"),
        bed_file=SOURCE, bed_file_skip=40.0,
        cycles=CYCLES, inhale=INHALE, hold=HOLD, exhale=EXHALE, rest=REST,
        look=LOOK, look_period=LOOP, guide=GUIDE, voice="luna", keep_work=True,
    )
    print(out, f"{total:.1f}s")
    print(cover())
