"""Grey Noise, 4-7-8 breathing on the path, 60 minutes - long-form sound therapy.

**Grey noise leads because the channel has never had it** (the watch item
in `projects/tinnitus.md`: a second hour of a noise we already have drew a
third of the clicks of a new one, "prefer grey noise, ocean waves"). It is
a noise colour people search by name: 'grey noise' tops at 2.1M
(Dalesnale, ten hours), and Treble Health has a grey-noise hour for
tinnitus. **The exercise is 4-7-8** - the channel's most asked-for pattern,
last on the clock (`brown-noise-478`, 11-18) and on the path only once
(`wild-echoes-478`, 11-0x); the last session was box on the clock, so
both the exercise and the guide change. Picked by taste after the E13
queue, as its verdict says.

The bed is *Grey Balance*, track 3 of Colors of Calm (tinnitushelp.me/zen/
noise-colors). The album is generated, so the bed is not fetched:
`grey_balance()` re-renders the track from its spec (seed 37, +-1.5 dB slow
drift, mastered) at 61 minutes, one take with no tiling seam. Grey noise
is white noise shaped by inverse A-weighting so every band sounds about
equally loud (`zen/noise.py`, `_grey`). The album is named in the
description, not by `luna`. The picture is `GreyCairn`, this pair's own
look (`tinnitus/session_looks/grey_cairn_478.py`): a still lake in fog,
grey hills, a cairn of balanced stones on a shore rock. Fully generated.

* **A masking bed - measured.** `band_energy` on the 61-minute render:
  **<200 Hz 15.7%, 200 Hz-1 kHz 6.9%, 1-4 kHz 7.8%, 4-8 kHz 13.3%,
  >8 kHz 56.3%**, -18.7 LUFS, true peak -8.0 dB - the album docstring's
  numbers to the decimal. Per 30s window (every ten minutes) 17.7-18.5 /
  7.6-7.9 / 8.6-8.7 / 14.8-15.0 / 50.4-50.9; centroid ~8.2 kHz. Always on:
  quietest 100ms -28.9 dB outside the fades, median -27.1. Bright, so
  `luna` says to start it quiet and bring it up to just under.
* **Not looped.** 61 minutes rendered, `bed_file_skip=3.0` steps past the
  render's own fade in.
* **4-7-8**, a 19s cycle, **`loop=57.0`** (three cycles). **60 minutes:
  36s intro, 3534s body (62 loops), 30s outro** (queue row 1's lengths).
  The 7s hold gets the "if a hold feels like too much" line.

    PYTHONPATH=. .venv/bin/python projects/tinnitus-long/grey-noise-478-breathing-60min.py
"""

import subprocess
from pathlib import Path

from video_automation.core.brand import TINNITUS
from video_automation.longform.asmr import render_asmr_long
from video_automation.longform.thumb import render_session_thumb
from video_automation.tinnitus.session_looks.grey_cairn_478 import GreyCairn, GreyCairnCover

SOURCE_POST = None  # off-site: a sound-therapy session, no article
DEMAND = ("'grey noise' 2026-12-10: Dalesnale 'Grey Noise Ambient Sound for Ten Hours' "
          "2.1M, crysknife007 'Super Deep Grey Noise' 288K, DJ Grossman 'Gray Noise, Black "
          "Screen' 217K; 'grey noise for tinnitus': Treble Health '10 Hours Slate Grey Noise "
          "for Tinnitus Relief' 28K; the channel has no grey-noise session (new sounds drew "
          "7-12% CTR vs 2.3-2.4% for repeats); '1 Hour of 4-7-8 Breathing' on page one")
COVER_STYLE = "session"

DESKTOP = Path.home() / "Desktop"
OUT = DESKTOP / "Grey Noise for Tinnitus + 4-7-8 Breathing (1 Hour).mp4"
SOURCE = DESKTOP / "colors-of-calm" / "session" / "03 Grey Balance (61 min).wav"
ZEN = Path.home() / "Coding" / "create-song-automation"
WORK = Path("/tmp/tinnitus-long-asmr-grey-noise-478-60min")

MINUTES = 60.0
INHALE, HOLD, EXHALE, REST = 4.0, 7.0, 8.0, 0.0
LOOP = 3 * (INHALE + HOLD + EXHALE + REST)    # 57.0
LOOK = GreyCairn
GUIDE = "path"

# What the sound is, how loud to keep it (partial masking, from below: a
# bright noise) and the pattern, with a way out of the 7s hold.
INTRO = [
    ("An hour of grey noise,", "even across every pitch."),
    ("Start it quiet,", "and raise it until it sits"),
    ("just under your tinnitus.",),
    ("Follow the dot:",
     ("in for 4, hold for 7, out for 8.", "in for four, hold for seven, out for eight.")),
    ("If a hold feels like too much,", "let it go and just breathe."),
]

# Never "then it will be quiet": for this listener it will not be.
OUTRO = [
    ("You can let the count go now,", "and breathe the way you like."),
    ("The grey noise will soften now,", "and slowly fade away."),
]


def grey_balance() -> Path:
    """The album track at 61 minutes, rendered from its spec if not on disk."""
    if not SOURCE.exists():
        SOURCE.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([str(ZEN / ".venv/bin/python"), "-c", f"""
from pathlib import Path
from zen.album import load_spec, master
from zen.noise import render
spec = load_spec(Path('zen/albums/colors_of_calm.py'))
t = next(t for t in spec.TRACKS if t.title == 'Grey Balance')
print(master(render(61 * 60, t.bed, t.seed), Path({str(SOURCE)!r}), mp3=False))
"""], cwd=ZEN, check=True)
    return SOURCE


def cover() -> Path:
    return render_session_thumb(
        OUT.with_suffix(".jpg"), TINNITUS, minutes=int(MINUTES),
        headline="Grey Noise", pattern="4-7-8 breathing", accent="yellow", look=GreyCairnCover)


if __name__ == "__main__":
    print(render_asmr_long(
        out=OUT, workdir=WORK, brand=TINNITUS, minutes=MINUTES,
        bed_file=grey_balance(), bed_file_skip=3.0,
        intro=INTRO, outro=OUTRO, intro_len=36, outro_len=30, loop=LOOP,
        inhale=INHALE, hold=HOLD, exhale=EXHALE, rest=REST,
        look=LOOK, guide=GUIDE, voice="luna", keep_work=True))
    print(cover())
