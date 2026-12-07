"""Ocean Waves, box breathing on the clock, 60 minutes - long-form sound therapy.

**A named sound leads, as E25 asks while it runs**: "ocean waves" is what
people type ('ocean waves for tinnitus': Sound Relief's 9-hour 102K, Nature
SFX 5.6M with tinnitus in the title, "Ocean Waves White Noise" 9.0M). The
last session was white noise on Colors of Calm, so this one changes album
and sound family: the first track off Water Sound Therapy. **The exercise is
box 4-4-4-4** (13 of 15 standouts on 'box breathing', 11-03), shipped twice
on the square guide and never on the clock; the last session was 6-6 on the
ring. Picked by taste after the E13 queue, as its verdict says.

The bed is *Harmonious Waves*, track 2 of Water Sound Therapy
(tinnitushelp.me/zen/water-sounds; DistroKid release *Aqua Rhapsody*, vault
id `d2cK4`, arrived as `3.mp3`). The album is named in the description, not
by `luna`. The picture is `MoonTide`, this pair's own look
(`tinnitus/session_looks/moon_tide_box.py`): a night sea under a low moon,
swells breaking and running up the sand. Fully generated.

* **A masking bed - measured.** 30:01 at 48 kHz stereo. `band_energy` per
  30s window every five minutes: **<200 Hz 0.0-1.9%, 200 Hz-1 kHz
  0.0-5.1%, 1-4 kHz 0.1-8.8%, 4-8 kHz 66-84%, >8 kHz 14-25%**; centroid
  ~7 kHz. A bright surf hiss, almost nothing low: the "ocean" is the swell
  of the hiss, not a rumble.
* **Always on.** 100ms windows: median -39.2 dB, 1st percentile -55.0; 6.6%
  sit more than 11 dB under the median (the troughs between swells), 0.07%
  below -70 (the file's own first and last seconds). 10s RMS swings -40 to
  -30 dB. So it carries the partial-masking line, and like Crickets it
  makes no claim on a high whistle.
* **Tiled, with the fades cut first.** The file fades in over its first 3s
  and out over its last 6s, so `harmonious_waves()` keeps 4.0s-1792.0s
  (1788s) and `bed_file_loop=True` crossfades it to the hour, 10s
  equal-power, two seams. Parts of the recording repeat at whole minutes
  (correlation 0.3-0.8 at 60/120/180s lags, not 1.0: a layered loop), so a
  seam was checked against the `cos^2 tail + sin^2 head` prediction, not
  `seam_drop` (which reads -5.5 dB off a swell trough): **within -0.15 to
  +0.28 dB in every 1s of both overlaps**.
* **`inhale=hold=exhale=rest=4`**, a 16s cycle, **`loop=64.0`** (four
  cycles; one wave lands every 8s). **60 minutes: 40s intro, 3520s body
  (55 loops), 40s outro**, the queue's box bookends.

    PYTHONPATH=. .venv/bin/python projects/tinnitus-long/ocean-waves-box-breathing-60min.py
"""

import subprocess
from pathlib import Path

from video_automation.core.brand import TINNITUS
from video_automation.longform.asmr import render_asmr_long
from video_automation.longform.thumb import render_session_thumb
from video_automation.tinnitus.session_looks.moon_tide_box import MoonTide, MoonTideCover

SOURCE_POST = None  # off-site: a sound-therapy session, no article
DEMAND = ("'ocean waves for tinnitus' 2026-12-07: Relaxing White Noise 'Ocean Waves White "
          "Noise for Sleeping 10 Hours' 9.0M, Nature SFX 'Ocean Waves ... Tinnitus' 5.6M, "
          "Doctor Cliff '10 Hours of Tinnitus Masking' 4.0M, Sound Relief 'Ocean Waves | "
          "Tinnitus Masking | 9 Hours' 102K; 'box breathing ocean waves': Pocket Breath "
          "Coach '4-4-4-4 Box Breathing' 443K")
COVER_STYLE = "session"

DESKTOP = Path.home() / "Desktop"
OUT = DESKTOP / "Ocean Waves for Tinnitus + Box Breathing (1 Hour).mp4"
MP3 = DESKTOP / "aqua-rhapsody" / "HarmoniousWaves.mp3"
SOURCE = DESKTOP / "aqua-rhapsody" / "HarmoniousWaves-trim.wav"
WORK = Path("/tmp/tinnitus-long-asmr-ocean-waves-box-60min")

MINUTES = 60.0
INHALE, HOLD, EXHALE, REST = 4.0, 4.0, 4.0, 4.0
LOOP = 4 * (INHALE + HOLD + EXHALE + REST)    # 64.0
LOOK = MoonTide
GUIDE = "clock"
# 4 dB under the default: the bright hiss peaked at -0.1 dBFS at the
# default level, and the editor asked for the bed lower (2026-12-07).
BED_LUFS = -24.0
BED_PEAK = -6.0     # loudnorm alone held the surf crests at -2 dBFS

# What the sound is, how loud to keep it (partial masking, brought up from
# below) and the pattern, with a way out of the holds. Fresh words, not the
# pink-noise box session's.
INTRO = [
    ("An hour of ocean waves", "on a calm shore at night."),
    ("Bring them up slowly,", "and stop just under your tinnitus,"),
    ("so you can still hear it faintly", "beneath the water."),
    ("Box breathing on the dial:", "in for four, hold for four,"),
    ("out for four, hold for four.",),
    ("If a hold feels like too much,", "let it go and just breathe."),
]

# Never "then it will be quiet": for this listener it will not be.
OUTRO = [
    ("You can let go of the count now,", "and breathe at your own pace."),
    ("The waves will draw back,", "and slowly fade away."),
    ("Come back to the shore", "whenever you need it."),
]


def harmonious_waves() -> Path:
    """The album track with its own fades cut off, ready to tile."""
    if not SOURCE.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "4", "-t", "1788", "-i", str(MP3),
                        "-ar", "48000", "-ac", "2", str(SOURCE)], check=True)
    return SOURCE


def cover() -> Path:
    return render_session_thumb(
        OUT.with_suffix(".jpg"), TINNITUS, minutes=int(MINUTES),
        headline="Ocean Waves", pattern="box breathing", accent="yellow", look=MoonTideCover)


if __name__ == "__main__":
    print(render_asmr_long(
        out=OUT, workdir=WORK, brand=TINNITUS, minutes=MINUTES,
        bed_file=harmonious_waves(), bed_file_skip=0.0, bed_file_loop=True, bed_file_xfade=10.0, bed_lufs=BED_LUFS, bed_peak=BED_PEAK,
        intro=INTRO, outro=OUTRO, intro_len=40, outro_len=40, loop=LOOP,
        inhale=INHALE, hold=HOLD, exhale=EXHALE, rest=REST,
        look=LOOK, guide=GUIDE, voice="luna", keep_work=True))
    print(cover())
