"""Four breaths over the same deep brown noise and twilight dunes."""
import os
from pathlib import Path

from video_automation.core.brand import TINNITUS
from video_automation.longform.thumb import render_session_thumb_short
from video_automation.tinnitus.asmr import render_asmr_short
from video_automation.tinnitus.session_looks.cloudscape_478 import AmberDusk
from video_automation.tinnitus.session_looks.umber_dunes import UmberDunes

SOURCE_POST = None
DEMAND = "YouTube, 2026-11-29, deep brown noise for tinnitus: Super Deep Smoothed Brown Noise 25.4M views."
COVER_STYLE = "session"
ROOT = Path(os.environ["ZEN_SESSION_ROOT"]) if "ZEN_SESSION_ROOT" in os.environ else Path.cwd()
OUT = ROOT / "outputs/deep-brown-noise-short.mp4"
INTRO = [
    ("Deep brown noise.", "Keep the rumble quiet."),
    ("Breathe in for four as the ring grows,", "then out for six as it shrinks."),
]
OUTRO = [("If this helped,", "save it for the next time you need it.")]
if __name__ == "__main__":
    render_asmr_short(INTRO, OUTRO, OUT, ROOT / "work/short",
                      bed_file=ROOT / "work/deep-brown.wav", bed_file_skip=33, cycles=4,
                      inhale=4, hold=0, exhale=6, rest=0, look=UmberDunes,
                      look_period=60, guide="ring", voice="luna", keep_work=True)
    render_session_thumb_short(OUT.with_suffix(".jpg"), TINNITUS, minutes=1, headline="Brown Noise",
                               pattern="4-6 breathing", accent="blue", look=UmberDunes,
                         palette=(None, None, None, AmberDusk.ring))
