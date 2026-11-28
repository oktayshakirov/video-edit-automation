"""River, track 2 of Earth's Lullaby, with a 5-5 breathing path.
Seven 30s samples: ~42% at 200 Hz-1 kHz, ~47% at 1-4 kHz,
~6% at 4-8 kHz. The 600s master has a short fade at the start
and no strong repeat lag. Trim five seconds and crossfade over eight.
"""
from pathlib import Path
from video_automation.core.brand import TINNITUS
from video_automation.longform.asmr import render_asmr_long
from video_automation.longform.thumb import render_session_thumb
from video_automation.tinnitus.session_looks.moonlit_river_55 import MoonlitRiver

SOURCE_POST = None
DEMAND = "YouTube river sounds for tinnitus, Nov 28: Doctor Cliff 3.9M, Treble Health Water In A River 261K and My Favorite Place 313K."
COVER_STYLE = "session"
ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "outputs/river-sounds-1-hour.mp4"
INTRO = [
    ("An hour beside a river.",),
    ("Keep the water quiet enough", "to hear your tinnitus faintly."),
    ("Follow the line as it rises and falls.",),
    ("Breathe in for five,", "then out for five."),
]
OUTRO = [
    ("That's the hour.",),
    ("Let your breath find its own rhythm again.",),
    ("The river will fade.", "Take a moment before you move on."),
]
if __name__ == "__main__":
    print(render_asmr_long(out=OUT, workdir=ROOT / "work/render-long", brand=TINNITUS,
          minutes=60, bed_file=ROOT / "work/River.mp3", bed_file_skip=5,
          bed_file_loop=True, bed_file_xfade=8, intro=INTRO, outro=OUTRO,
          intro_len=30, outro_len=30, loop=60, inhale=5, hold=0, exhale=5,
          rest=0, look=MoonlitRiver, guide="path", voice="luna", keep_work=True))
    render_session_thumb(OUT.with_suffix(".jpg"), TINNITUS, minutes=60,
          headline="River Sounds", pattern="5-5 breathing", accent="yellow", look=MoonlitRiver)
