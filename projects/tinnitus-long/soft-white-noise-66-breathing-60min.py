"""Soft White Noise, 6-6 breathing on the ring, 60 minutes - long-form sound therapy.

**White noise leads because it is the channel's best sound**: the two
fastest sessions are both white noise (2:1 + White Noise, 41 YouTube views
a day at 13 days; High Frequency White Noise, 41 on its first day), against
0.6-5 for themed beds. E25 has its four, so this does not count toward it.
"Soft" is the search phrase ('soft white noise' tops at 26.9M) and what the
bed is: white noise with its top rolled off. **The exercise is 6-6**
(coherent breathing, five breaths a minute, no holds), shipped once on the
path (`soft-flames-66`), never on the ring; the last session was 2:1 on the
clock. Picked by taste after the E13 queue, as its verdict says.

The bed is *Silver Veil*, track 1 of Colors of Calm (tinnitushelp.me/zen/
noise-colors). The album is generated, so the bed is not fetched:
`silver_veil()` re-renders the track from its spec (seed 11, +-1.5 dB slow
drift, -18 LUFS) at 61 minutes, one take with no tiling seam. The album is
named in the description, not by `luna`. The picture is `SilverBirch`, this
pair's own look (`tinnitus/session_looks/silver_birch_66.py`): white
birches at night in a moving silver mist. Fully generated.

* **A masking bed - measured.** `band_energy` on the 61-minute render:
  **<200 Hz 1.7%, 200 Hz-1 kHz 6.6%, 1-4 kHz 24.9%, 4-8 kHz 32.2%,
  >8 kHz 34.5%**, -18.0 LUFS, true peak -8.1 dB - the album docstring's
  numbers to the decimal. Generated noise has no gaps (quietest 100ms -27.9 dB, median -26.0), and most of
  its energy sits from 1 kHz up, so it carries the partial-masking line. A
  bright hiss, so `luna` says to start it quiet.
* **Not looped.** 61 minutes rendered, `bed_file_skip=3.0` steps past the
  render's own fade in.
* **`inhale=exhale=6`**, a 12s cycle, **`loop=60.0`** (five cycles). **60
  minutes: 30s intro, 3540s body (59 loops), 30s outro.** No holds; 6-6 is
  described, never sold.

    PYTHONPATH=. .venv/bin/python projects/tinnitus-long/soft-white-noise-66-breathing-60min.py
"""

import subprocess
from pathlib import Path

from video_automation.core.brand import TINNITUS
from video_automation.longform.asmr import render_asmr_long
from video_automation.longform.thumb import render_session_thumb
from video_automation.tinnitus.session_looks.silver_birch_66 import SilverBirch, SilverBirchCover

SOURCE_POST = None  # off-site: a sound-therapy session, no article
DEMAND = ("'soft white noise for tinnitus' 2026-12-04: Let's Find Out '10 Hours of Soft "
          "White Noise' 26.9M, Treble Health 'Tinnitus SILK - High Range Noise Masking' "
          "2.1M, Cat Trumpet '1 Hour of Celestial White Noise' 2.1M; our own white-noise "
          "sessions 41 views a day vs themed 0.6-5; 'coherent breathing' 6-in 6-out "
          "timer 630K")
COVER_STYLE = "session"

DESKTOP = Path.home() / "Desktop"
OUT = DESKTOP / "Soft White Noise for Tinnitus + 6-6 Breathing (1 Hour).mp4"
SOURCE = DESKTOP / "colors-of-calm" / "session" / "01 Silver Veil (61 min).wav"
ZEN = Path.home() / "Coding" / "create-song-automation"
WORK = Path("/tmp/tinnitus-long-asmr-soft-white-66-60min")

MINUTES = 60.0
INHALE, HOLD, EXHALE, REST = 6.0, 0.0, 6.0, 0.0
LOOP = 5 * (INHALE + HOLD + EXHALE + REST)    # 60.0
LOOK = SilverBirch
GUIDE = "ring"

# What the sound is, how loud to keep it (partial masking, from below: a
# bright hiss) and the pattern. Not the Crickets or High Frequency lines.
INTRO = [
    ("An hour of soft white noise.",),
    ("Start it quiet,", "and raise it until it sits"),
    ("just under your tinnitus.",),
    ("Breathe in for six", "as the circle grows,"),
    ("and out for six", "as it gets smaller."),
]

# Never "then it will be quiet": for this listener it will not be.
OUTRO = [
    ("You can leave the circle now,", "and breathe at your own pace."),
    ("The noise will soften now,", "and slowly fade away."),
]


def silver_veil() -> Path:
    """The album track at 61 minutes, rendered from its spec if not on disk."""
    if not SOURCE.exists():
        SOURCE.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([str(ZEN / ".venv/bin/python"), "-c", f"""
from pathlib import Path
from zen.album import load_spec, master
from zen.noise import render
spec = load_spec(Path('zen/albums/colors_of_calm.py'))
t = next(t for t in spec.TRACKS if t.title == 'Silver Veil')
print(master(render(61 * 60, t.bed, t.seed), Path({str(SOURCE)!r}), mp3=False))
"""], cwd=ZEN, check=True)
    return SOURCE


def cover() -> Path:
    return render_session_thumb(
        OUT.with_suffix(".jpg"), TINNITUS, minutes=int(MINUTES),
        headline="Soft White Noise", pattern="6-6 breathing", accent="yellow", look=SilverBirchCover)


if __name__ == "__main__":
    print(render_asmr_long(
        out=OUT, workdir=WORK, brand=TINNITUS, minutes=MINUTES,
        bed_file=silver_veil(), bed_file_skip=3.0,
        intro=INTRO, outro=OUTRO, intro_len=30, outro_len=30, loop=LOOP,
        inhale=INHALE, hold=HOLD, exhale=EXHALE, rest=REST,
        look=LOOK, guide=GUIDE, voice="luna", keep_work=True))
    print(cover())
