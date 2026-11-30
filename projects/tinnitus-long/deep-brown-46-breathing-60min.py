"""Deep Brown from Colors of Calm, with a four-in, six-out breathing ring."""
import os
from pathlib import Path

from video_automation.core.brand import TINNITUS
from video_automation.longform.asmr import render_asmr_long
from video_automation.longform.thumb import render_session_thumb
from video_automation.tinnitus.session_looks.cloudscape_478 import AmberDusk
from video_automation.tinnitus.session_looks.umber_dunes import UmberDunes

SOURCE_POST = None
DEMAND = "YouTube, 2026-11-29, deep brown noise for tinnitus: top three results 3.4M, 10.5M and 25.4M views."
COVER_STYLE = "session"
ROOT = Path(os.environ["ZEN_SESSION_ROOT"]) if "ZEN_SESSION_ROOT" in os.environ else Path.cwd()
OUT = ROOT / "outputs/deep-brown-noise-1-hour.mp4"
INTRO = [
    ("An hour of deep brown noise.",),
    ("Set the rumble low,", "at a volume that feels comfortable."),
    ("As the ring grows,", "breathe in for four."),
    ("As it gets smaller,", "breathe out for six."),
    ("You can also just listen.",),
]
OUTRO = [
    ("Let the ring go.", "Breathe at your own pace again."),
    ("The sound will fade", "over the last few seconds."),
]
if __name__ == "__main__":
    render_asmr_long(out=OUT, workdir=ROOT / "work/long", brand=TINNITUS,
                     minutes=60, bed_file=ROOT / "work/deep-brown.wav", bed_file_skip=3,
                     intro=INTRO, outro=OUTRO, intro_len=30, outro_len=30, loop=60,
                     inhale=4, hold=0, exhale=6, rest=0, look=UmberDunes,
                     guide="ring", voice="luna", keep_work=True)
    render_session_thumb(OUT.with_suffix(".jpg"), TINNITUS, minutes=60, headline="Brown Noise",
                         pattern="4-6 breathing", accent="blue", look=UmberDunes,
                         palette=(None, None, None, AmberDusk.ring))
