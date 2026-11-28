"""Vertical companion using the same master, look and breathing path."""
from pathlib import Path
from video_automation.core.brand import TINNITUS
from video_automation.longform.thumb import render_session_thumb_short
from video_automation.tinnitus.asmr import render_asmr_short
from video_automation.tinnitus.session_looks.moonlit_river_55 import MoonlitRiver

SOURCE_POST = None
DEMAND = "YouTube river sounds for tinnitus: Treble Health Water In A River 261K."
COVER_STYLE = "session"
ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "outputs/river-sounds-short.mp4"
INTRO = [
    ("River sounds", "and one slow breath at a time."),
    ("Keep the water low", "and follow the line."),
    ("Breathe in for five,", "out for five."),
]
OUTRO = [("If this helped,", "save it for the next time you need it.")]
if __name__ == "__main__":
    print(render_asmr_short(INTRO, OUTRO, OUT, ROOT / "work/render-short",
          bed_file=ROOT / "work/River.mp3", bed_file_skip=30, cycles=4,
          inhale=5, hold=0, exhale=5, rest=0, look=MoonlitRiver, look_period=60,
          guide="path", voice="luna", keep_work=True))
    render_session_thumb_short(OUT.with_suffix(".jpg"), TINNITUS, minutes=1,
          headline="River Sounds", pattern="5-5 breathing", accent="yellow", look=MoonlitRiver)
