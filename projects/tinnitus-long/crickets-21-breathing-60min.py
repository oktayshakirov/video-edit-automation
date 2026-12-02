"""Cricket Sounds, 2:1 breathing on the clock guide, 60 minutes - long-form sound therapy.

**A named sound leads** (E25 has its four; a further session may still
lead with a named sound, but does not count toward the test). Crickets is
the biggest named-sound lane for tinnitus after the noise colours: the
search 'crickets sounds for tinnitus' on 2026-12-02 returned Treble Health
'Tinnitus Relief? Try Listening to Cricket Sounds' 2.28M, 'Are Cricket
Sounds The New Solution For Tinnitus?' 2.24M, '10 HOUR TINNITUS SOUND
THERAPY | Crickets Chirping in the Night' 705K (67x their median in the
demand map), and three other channels at 530-825K. **The exercise is 2:1**
(in for four, out for eight: five breaths a minute), shipped once with the
path (`tranquil-zenith-21`, the channel's fastest session), never with the
`clock` - a pair new to the channel, and not the last session's (4-6,
ring). Picked by taste after the E13 queue, as its verdict says.

The bed is *Crickets*, track 4 of Earth's Lullaby on DistroKid (the site's
Nature Inspired Sound Therapy, tinnitushelp.me/zen/nature-sounds), fetched
as `Crickets.mp3` (600.0s, 48 kHz stereo) to the Desktop. The editor
skipped Morning Ritual Ambiance (Morning Unfolding) for sessions on
2026-12-02, so this was the next pick. The album is named in the
description, not by `luna`. The picture is `CricketBokeh`, this pair's own
look (`tinnitus/session_looks/cricket_bokeh_21.py`): a cricket on a grass
stem at night, moonlit bokeh behind it. Fully generated.

* **A masking bed - measured.** `band_energy` on seven 30s windows across
  the file: **<200 Hz 1.9-3.3% (mean 2.3), 200 Hz-1 kHz 5.0%, 1-4 kHz
  62.2% (59.1-68.3), 4-8 kHz 1.1%, >8 kHz 29.4%**; spectral peak 3.3 kHz,
  centroid ~7.1 kHz. A dense chorus, always on: 0.18% of 100ms windows
  below -50 dB, every one of them in the file's own 5.5s fade-in; median
  -26.0 dB, 5th percentile -29.0 dB. Energy in the band where tinnitus
  often sits and no gaps, so it carries the partial-masking line ("just
  below your tinnitus"), `projects/tinnitus.md`, "Copy for a session".
  It does not claim to cover a high whistle: 4-8 kHz is nearly empty.
* **Tiled, measured.** No repeat in the file (self-correlation of a 10s
  window at 30-300s lags within +-0.01). `bed_file_skip=6.0` steps past the
  fade-in (no fade at the end); `bed_file_loop=True` crossfades the 594s
  that are left over 8s, six seams in the hour. `seam_drop` +1.22 dB at
  each (a bump, not a dip); median 50ms level through the overlap -25.1 dB
  against -25.7 / -25.6 dB 30s either side.
* **`inhale=4, exhale=8`**, no holds, a 12s cycle, **`loop=60.0`** (five
  cycles). **60 minutes: 30s intro, 3540s body (59 loops), 30s outro.**
  No holds, so no way-out line; 2:1 is described, never sold.

    PYTHONPATH=. .venv/bin/python projects/tinnitus-long/crickets-21-breathing-60min.py
"""

from pathlib import Path

from video_automation.core.brand import TINNITUS
from video_automation.longform.asmr import render_asmr_long
from video_automation.longform.thumb import render_session_thumb
from video_automation.tinnitus.session_looks.cricket_bokeh_21 import CricketBokeh

SOURCE_POST = None  # off-site: a sound-therapy session, no article
DEMAND = ("'crickets sounds for tinnitus' 2026-12-02: Treble Health 'Tinnitus Relief? "
          "Try Listening to Cricket Sounds' 2.28M, 'Are Cricket Sounds The New Solution "
          "For Tinnitus?' 2.24M, '10 HOUR ... Crickets Chirping in the Night' 705K; "
          "Sleep Music White Noise Tinnitus 'Tinnitus Blocker Just Crickets' 825K")
COVER_STYLE = "session"

DESKTOP = Path.home() / "Desktop"
OUT = DESKTOP / "Cricket Sounds for Tinnitus + 2-1 Breathing (1 Hour).mp4"
SOURCE = DESKTOP / "Crickets.mp3"
WORK = Path("/tmp/tinnitus-long-asmr-crickets-21-60min")

MINUTES = 60.0
INHALE, HOLD, EXHALE, REST = 4.0, 0.0, 8.0, 0.0
LOOP = 5 * (INHALE + HOLD + EXHALE + REST)    # 60.0
LOOK = CricketBokeh
GUIDE = "clock"

# What the sound is, how loud to keep it (partial masking: a masking bed)
# and the pattern. Not the Deep Brown or River lines.
INTRO = [
    ("An hour of crickets", "on a warm summer night."),
    ("Set them just below your tinnitus,", "so you can still faintly hear it."),
    ("Follow the hand round the dial.",),
    ("Breathe in for four,", "and slowly out for eight."),
]

OUTRO = [
    ("Let go of the count,", "and breathe however feels easy."),
    ("The crickets will fade out", "in a few moments."),
]


if __name__ == "__main__":
    print(render_asmr_long(
        out=OUT, workdir=WORK, brand=TINNITUS, minutes=MINUTES,
        bed_file=SOURCE, bed_file_skip=6.0, bed_file_loop=True, bed_file_xfade=8.0,
        intro=INTRO, outro=OUTRO, intro_len=30, outro_len=30, loop=LOOP,
        inhale=INHALE, hold=HOLD, exhale=EXHALE, rest=REST,
        look=LOOK, guide=GUIDE, voice="luna", keep_work=True))
    print(render_session_thumb(
        OUT.with_suffix(".jpg"), TINNITUS, minutes=60,
        headline="Cricket Sounds", pattern="2:1 breathing", accent="yellow", look=LOOK,
        block_y=56, scrim_to=0.5))   # lift the type off the cricket, lower left
