# Project: tinnitushelp.me

Source site `~/Coding/tinnitus-blog`. Two products that share an engine: the
article explainer (long + Short pair) and the sound-therapy session.

## What differs from crypto

**The article-explainer voice and the sound-therapy voice are different
families, and mixing them up costs a rewrite, not just a re-render.** Measured
on one paragraph: the pitched-down family (`elias`) reads at 1.97 words/sec,
the explainer default (`mia`) at 3.06. A script written for one and read by
the other misses the runtime window by up to ninety seconds. **Re-run the
preflight after any voice change** — do not assume the shot list survives it.
Full roster and roles are in *Voice*, below.

**`ivy` (bf_emma) was tried here and deleted from the roster entirely.** The
British read was not wanted on this channel, and a rejected voice left in the
profile list is one somebody picks again by accident. If a voice is out, take
it out of `core/voices.py` rather than noting it here.

**A short and the long video from the same post use the same voice** — two
voices on one channel is two channels.

## Ask which one first

**This skill makes two different videos and they share almost nothing but the
brand.** Always establish which before doing anything else:

| | **article** | **sound therapy** |
|---|---|---|
| what it is | a post explained | a session to leave running |
| runtime | 2:30–4:00 | 10–60 minutes |
| voice | **`mia`** (female); **`noah`** (male) on test, see *Voice* | **`luna`**, intro only |
| module | `longform/build.py` | `longform/asmr.py` |
| example | `projects/tinnitus-long/does-tinnitus-go-away.py` | see below |

If the user has not said, ask. Do not guess from the topic — "brown noise vs
white noise" is a legitimate article *and* a legitimate session.

**"Zen video" (or "zen session", "a new session") is the answer, and the
rest is not asked (the editor's instruction, 2026-11-18).** The editor calls
the skill and expects the next session built start to finish with no
questions: the track, the exercise, the guide, the look and the copy are
all picked here, from the rules below, the way `brown-noise-478-breathing`
was. The order of that run is in the skill, "Zen session: one call". The one
stop is the hand-over of the finished renders for approval.

### The mix: sessions first (the editor's yes, 2026-11-17)

**The channel grows through sessions and nothing else.** Session long forms
rose six weeks running on YouTube (52 to 489 views a week, 09-14 to 11-09),
live on suggested, draw 4.9% CTR, and brought most of the new subscribers.
Explainer long forms have been flat at 50-110 a week for three months and
draw 1.25% CTR on impressions they do get (`videos-performance/
history/2026-11-17.md`).

- **About two sessions for every article pair.** When the user asks "what
  next" without saying which, suggest a session first.
- **An article pair takes an E26 format**: a numbered list or a ranking by
  evidence (below, "E26"), not a plain "Why / Can / Does" explainer.
- The article Shorts stay: they hold well and the session Shorts carry the
  reach, but both are cheap. The long form is the cost to justify.

---

# Mode 1 — article videos

**Read `docs/video/longform.md` first.** It is the same
engine and the same rules: the narrative arc, the three-phase opening, second
person, no burned captions, push transitions, unnumbered question cards, the
checklist's two timing modes, scene holds, screened stock, the thumbnail layout.
None of that is repeated here. **This file is only what differs.**

## The long-form YouTube title is a search query

The Short opens by asking its title question and can tease; the long-form's
`Meta` title is what a sufferer types into search, and that is essentially the
only distribution a new long-form gets. "How to Sleep With Tinnitus" is the one
long-form on this channel that has beaten its own Short (95 to 36) because it
matches a real evergreen search; the losing ones reworded the Short's hook.
Write the title as the phrase someone searches - "why is tinnitus worse at
night", "does tinnitus go away", "white noise vs brown noise for tinnitus" - on
a different angle from the Short. Same medical rule as everywhere: describe what
the video is, promise no relief, fix or cure. Full reasoning in the
`video-audit` skill.

### E26: a numbered list or a ranking by evidence (from 2026-11-17)

The standouts on this channel's subjects are numbered: Doctor Cliff "5
Things That are Making your Tinnitus LOUDER" 152x, Treble "STOP These 7
Mistakes" 18.8x, a small 2026 channel's "5 Things Making Tinnitus Worse"
19.9x. The adjacent proven ranking is "Surgeons Rank 11 Supplements (Most
Are Useless)" 97x. Our `what-makes-tinnitus-worse` took the subject and not
the number (3 views at 4 days, CTR 0.84%).

- **The title is the list as people search it**: "5 Things That Make
  Tinnitus Louder", "Tinnitus Supplements Ranked by the Evidence".
- **A ranking ranks the research, never the relief.** Tiers are "good
  evidence / weak / none / against", each with its study, never "works /
  doesn't". The medical rule above is unchanged.
- **Runs 5-8 minutes**, one chapter per item, the strongest item last
  (`longform.md`); the script sets `FORMAT = "list"` or `"ranking"` so
  `retention_check` holds it to that window.
- The cover carries the number (`thumbnails.md`, "The cover adds to the
  title"). Judged in `videos-performance/experiments.md` E26.

Built: `projects/tinnitus-long/does-tinnitus-go-away.py` and
`projects/tinnitus-long/gaming-and-tinnitus.py`. **The first E26 pair is
`tinnitus-treatments-ranked` (2026-11-19)**: the 2026 guideline's own
grades as the rows (`tiers` beat), worst first, the empty top row as the
twist. **Rank by a published body's grades, not ours** - we have no
clinician to rank anything, and the grades are checkable. Check every grade
against the primary source (the abstract, via the Europe PMC API) before
scripting: the site's article carried a "362 trials" figure no readable
primary page confirmed, so it was not said.

```bash
PYTHONPATH=. .venv/bin/python projects/tinnitus-long/does-tinnitus-go-away.py
PYTHONPATH=. .venv/bin/python projects/tinnitus-long/gaming-and-tinnitus.py
```

## Two formats, and they are not the same job

1. **ASMR / sound-therapy shorts** — **built**, in `video_automation/tinnitus/asmr.py`.
   The rest of this doc is about that one.
2. **Article shorts** — **built**, in `video_automation/tinnitus/article.py`.

The sound-therapy format is the one with a real reason to exist here: the audio
*is* the product, so it is not a talking head competing with a million others.
Tone-matching ("which frequency matches yours?") is the obvious next variant and
needs tone synthesis the repo still does not have.

## Article shorts

```bash
PYTHONPATH=. .venv/bin/python projects/tinnitus-short/gaming-and-tinnitus.py
```

`render_tinnitus_short` is `render_crypto_short` with two values passed in
rather than hard-coded — the `Brand` its beats and clips are drawn with, and
the watermark, which on this site is a lockup assembled at render time instead
of a file on disk. **Both default to crypto, so the shipped crypto shorts stay
byte-identical.** There is no second pipeline and there should not be one.

**The mark is `Brand.mark()` at `mark_scale`, which is 0.42** — 134px wide in a
9:16 frame, down from 186. It came down because a square lockup pushes a fitting
photograph down the frame and then shrinks it; that bites in landscape and not
here, since a 9:16 photograph sits ~490px down and never reaches the mark. The
ASMR shorts are on their own lockup path (`asmr.brand_lockup`, 100px face) and
are untouched by any of this.

**The voice matches the long form from the same post, always** — a short and a
long video on one channel reading in different voices is two channels. Full
roster and roles are in *Voice*, below; the pace-mismatch measurement is in
*What differs from crypto*, above. Nothing here is specific to the short.

**Drawn beats now sit on the brand background, not a drifting grid** — see the
long-form skill for `core/backdrop.py`. Nothing to pass per shot; `Brand`
carries it. It matters here because the shorts share `longform/beats/`, so
the vertical beats changed too, and the square 512px asset is what makes one
background serve both aspects.

**Length: 40-50s, not 30.** The first sleep cut came in at 32s and the note was
to extend it. There was room — the reframe alone does not fill a short, and the
counterintuitive turn (chasing quiet backfires) is what keeps a viewer past the
first line.

**Shorts get a thumbnail now, and it does not use the landscape treatment.**
`thumb.render_short_thumb`, 1080x1920. Two things were wrong with reusing
`render_thumb`'s type: Futura Medium is a light, wide geometric that goes weak
at feed size, and an 8px black stroke around every glyph is the clearest tell
of an amateur thumbnail — "the font is not good and looks very generic", "our
solid color borders make it look very unprofessional". So it sets **Arial
Black** (the closest face on this machine to the Anton/Montserrat-ExtraBold
weight big channels use; Impact is heavier and was rejected as meme-coded) with
a **blurred drop shadow on its own layer instead of a stroke**, and a tighter
accent plate.

**Superseded in part - see "Put the title's own question on the thumbnail"
below, which replaced the "point at the part of the answer they do not have"
half of this. What survives is the first sentence.**

**The thumbnail must not answer the video's own question.** "Not the earbuds.
The volume." shipped on the AirPods pair and the editor's note was that it
answers the title directly, so there is no point watching. The title carries
the search phrase and asks; **the thumbnail points at the part of the answer
the viewer does not have yet** — "The warning everyone ignores" — so reading it
creates the question instead of closing it. This is the sharper form of the
long skill's "ask what the title does not": not merely a different sentence, a
sentence that cannot be acted on without the video.

**Fetch the source with `orientation=portrait`.** A landscape photo cover-
cropped to 9:16 throws away the subject's long axis and no zoom or pan
recovers it — the long form's thumbnail once did exactly that.

**The long form now uses this same photo, and that is the rule going
forward: one source for both aspects, always.** `render_thumb` takes
`crop_at`/`crop_zoom` to place a manual landscape crop of a portrait source by
hand, since `_layout`'s automatic scorer optimises for empty space rather than
for the subject being visible and will happily crop the face out of frame. See
the long-form skill's `crop_at` section. Type sits in the upper half here,
because the Shorts player puts the title, channel and buttons across the
bottom and a button rail up the right.

**`band="bottom"` clears the view count, and the clearance is already in the
renderer — do not re-tune it.** The bottom margin was `int(VH * 0.16)` and the
last line of type ran straight through the play-count YouTube draws across the
bottom of a Short's grid tile, so the editor was opening the artwork and nudging
it up by hand before every upload. `render_short_thumb` now adds 20px to the
bottom band only. If a bottom-banded thumbnail ever looks slightly high in
isolation, that is correct: it is composed against a platform overlay that is
not in the file.

**Article shorts take a music bed, and it is the default now — pass nothing.**
Standing instruction from the editor. `render_tinnitus_short` forwards `music` /
`music_gain` to `render_crypto_short`, which now **defaults** `music` to
`music.track("night-drift")` and `music_gain` to `0.85` — a build that passes
neither still gets the bed. A long video and the Short from the same post sit on
the same track at the same relative level instead of being mixed twice by hand.
Pass `music=None` to opt one short out; see `audio.md`.

Gain slightly under the long form's: a short is watched on a phone speaker with
the voice carrying all of the information. **It matters more here than in long
form, not less** — a short opens with no lead-in silence and is judged in its
first second, and forty seconds of synthesised speech over nothing sounds like
a voice memo. It also covers the written pauses, which is why the sidechain is
the right shape rather than a static mix now that the pauses are deliberate and
long.

**Do not close on "save this".** Asking for a save is asking for the wrong
action when the video is about something to do tonight — the editor's call, and
they are right that saving a video is not the behaviour the piece is arguing
for. Close on the action itself: "Try it tonight." — and nothing after it: no
"let me know in the comments", no "subscribe". That is `narration.md`'s outro
rule; neither a how-to nor an argument appends a viewer-management line.

**"An argument closes on the question" is the line this paragraph used to end
on, and it is now known to be wrong for a Short.** Reading every shipped
Short's closing line against its retention (`narration.md`, "A Short's ending
loops; it does not ask", 2026-09-11) found the reverse: the argument Shorts
that close on an engagement question sit at 34-37% (AirPods, the night short);
the ones that close cold on a flat statement sit at 82-118% (Pulsatile,
Silence) or loop past 100%. **"Try it tonight" was already the right call for
the wrong stated reason** - it works because it is a cold close, not because
it names an action rather than an argument. Close every tinnitus Short cold,
argument or how-to alike; a question is now the exception, not the format for
one genre.

**`checklist` works here now, and it is the beat worth reaching for.** This file
used to say "do not use it": `ChecklistShot` was the last drawn object holding
thecrypto.wiki's gold as module constants, so the strongest and most
vertical-native beat in the format was ruled out on this site by a hard-coded
colour that would have rendered off-brand with nothing raising. It takes a
`Brand` now, like `grid`, `steps` and `bars` always did, and
`render_tinnitus_short` passes it. The portrait-safe set is **`checklist`,
`grid`, `steps`, `bars`, `logos`, `chapter` and — since 2026-09-10 —
`diagram`**; `gauge` and `callout` still raise. Anything else raises rather
than falling through. **Every recent tinnitus Short has run `grid` + `steps`
and nothing else** — when a Short needs a beat, `diagram` (a mechanism, or a
feedback loop) is the one that breaks that pattern.
It used to fall through to `ChecklistShot`, which is how `bars` first "shipped":
it happened to blow up unpacking a three-tuple as `(text, ok)`, and a
two-element payload would have drawn the wrong beat silently.

**The beat draws the brand background now, not the ruled grid.**
`ChecklistShot` was the last drawn object still painting
`int((f * 40) % 96)` lines, because `render_shots` builds it directly rather
than through `longform.beats` and it therefore never saw a `Brand.backdrop`.
The symptom that found it was one 44-second short whose `checklist` drew a navy
grid and whose `bars` ten seconds later drew the galaxy. Fixed; shipped crypto
shorts using `checklist` will look different if re-rendered, which was accepted.

**Watch the tick.** The brand's accent is `#ffdab9`, a pale peach, and against
white item text it carries much less contrast than gold does on the crypto
cut — the payoff mark reads weaker than the crosses that precede it. Look at
the frame before approving a checklist here. If it does not land, the fix is
the brand's `primary`, not a special case inside the beat.

**The photographs' hairline was gold too** - see *The brand mark, and what its height costs the picture* below.

**`bars` needs a frame-dependent fraction.** The value text travels with the end
of its own bar, so a long top bar pushes it off the right edge. The same data
took 0.90 at 1920 and 0.60 at 1080. Scale the whole set by one factor and the
proportions between rows — the only thing the beat claims — stay exact.

### Narration craft — read the long skill's section, it applies here

**`longform.md` carries the full rules** (pauses as punctuation,
chapter titles written as openers, hinge sentences into a beat, saying whole
product names, drawing a figure that is spoken). All of it applies to a short,
and two of them apply *harder* because forty seconds has no room to recover:

- **A beat's items must be written as one spoken sentence, not as a list read
  aloud.** The AirPods short's checklist chunks were "Not the earbuds." / "Not
  the noise cancelling." / "The volume." and the note back was that it does not
  flow. Written as speech it is *"It is not the earbuds. It is not the noise
  cancellation."* then, after a real pause, *"It is the volume."* Same three
  chunks, same three reveals, same sync - the difference is entirely in whether
  a person would say it that way.
- **The last two sentences of a short are the ones that get rushed.** The
  AirPods ending was called "totally messy": four short sentences with 0.4-0.55
  gaps stacked into eight seconds, so the instruction, the reassurance and the
  call to action all arrived on top of each other. Give a short **one** closing
  instruction, say it once, and put 0.70-0.90 in front of it.

### Inherited from the crypto short, and paid for there

- **Stock clips are allowed and the piece should open on one.** The crypto skill
  used to ban reaching for a stock API and that rule was reversed on review: a
  short built only from the site's photographs was judged boring, because eight
  Ken Burns pushes in a row is one move repeated eight times, and because a site
  library frequently owns no picture of the actual subject. **Stock supports;
  the site's images and the drawn beat lead.** Half the shots is comfortable,
  all of them is the failure both platforms suppress.
- **This bites harder here than on crypto.** tinnitushelp.me has 110 images
  across 69 posts — 2–3 per post against crypto's 3–5 — and its median source is
  **750px**, right on the floor the blurred-fill layout needs. The picture
  problem the reversal solves is strictly worse on this site.
- **Screen a clip across its length, not at one frame**, and remember hue is a
  separate judgement from the luma/saturation box.
- **No ear close-ups.** Rejected on sight in the AirPods pair — "a nasty close
  up of ear". `human-ear-close-up-dark` and `audiologist-hearing-test-ear` are
  in the cache and neither belongs in a cut. Show a person listening instead.
- **A folder name is the search query, not the contents.** Two clips filed
  under `hand-adjusting-phone-volume-dark` are a photo editor and a messaging
  keyboard, and either one under a line about a volume ceiling has the viewer
  reading the wrong screen. Look at the frame before trusting the path.
- **A clip in a short carries no label** — the burned caption already is the
  statement, and a label prints the same words twice.
- **`grid` and `steps` have portrait layouts now** — one column of wide cards,
  and a track that runs down rather than across. Use them so two drawn beats in
  one short do not read as the same graphic twice; `steps` is right whenever the
  content has an order.
- **Cut between a drawn beat and a clip**, keep dissolving into a photograph. A
  dissolve slides type across moving footage and reads as a fault.
- **`flow` marks each checklist item as it is spoken**, for narration that
  carries the verdict itself. It needs a much shorter gap than the two-phase
  default.
- **Put a beat's lead-in question in the sentence before it**, never inside the
  beat's own span, or it eats the first reveal.

**None of this applies to the sound-therapy format below**, and that is worth
being explicit about rather than assuming: `nebula_canvas` is procedural,
infinite, on-brand and licence-free, so the ASMR shorts never had the picture
problem the reversal exists to solve. **Do not add stock footage to an ASMR
short.** Its picture is deliberately calm and unchanging because the audio is
the product and a cutting picture track fights it.

## Building one

```python
from video_automation.tinnitus.asmr import render_asmr_short

out, total = render_asmr_short(
    INTRO, OUTRO,                  # sentence lists, same shape as the drone quotes
    low=Path("SpaceshipAmbience.mp3"),   # the deep bed
    high=Path("NebulaPulse.mp3"),        # the layer that does the masking
    out=Path("~/Desktop/tinnitus-breathe-60.mp4").expanduser(),
    workdir=work,
    cycles=3, inhale=4.0, hold=0.0, exhale=6.0,
)
```

Three layers, built in this order because each one's timing depends on the last:
narration (measured, via `build_narration_aligned`) → the breathing block dropped
into the gap between the two narration halves → the picture, generated to the
total.

**The two narration halves are synthesised separately, and must stay that way.**
One call with a very long `gap` looks equivalent and is not:
`build_narration_aligned` holds every caption until the next one starts, so the
last intro line would sit on screen across the whole breathing block, on top of
the ring.

**Always ffprobe the output.** The mux runs `-shortest`. `render_visual`
deliberately renders half a second of extra picture so an off-by-a-few-frames
video cannot silently clip the end of the audio.

## Voice

**Two roles.** Article explainers (long + Short pairs) use one roster;
sound-therapy sessions use another — they are different products with
different delivery needs, see *Two formats, and they are not the same job*.

```bash
.venv/bin/python -m video_automation voices list
.venv/bin/python -m video_automation voices show luna
```

**Explainer default: `mia`.** Female, `af_heart` 1.10. Every shipped tinnitus
long+short pair uses it except `airpods-and-tinnitus` and `tinnitus-and-sleep`,
which were rendered on now-retired profiles and were repointed at `mia` on
2026-08-28 so they stay re-runnable — a re-cut of either would no longer
reproduce the exact original audio.

**Male explainer option: `noah`** (2026-10-23). `am_michael` on mia's exact
recipe — 1.10, `ENERGETIC` — picked by the editor by ear from eight male
candidates read on a real Short script. `mia` stays the default.

### Voice test: `noah` on the next 5 tinnitus pairs (from 2026-10-23)

**Closed 2026-11-12: `mia` is the voice for every article pair.** Both
channels finished their five `noah` pairs; the result was inconclusive
(`videos-performance/history/retired-experiments.md`, E7). What
follows is the record of the test, not an instruction.

**The next 5 tinnitus article pairs read in `noah`, not `mia`** — long form
and its Short together. Crypto runs the same test on its next 5 pairs; the 10
together are compared against `mia` on retention in the views audit, which the
editor handles. Sound-therapy sessions are not part of it and keep `luna`. Pass
`voice="noah"` to both builders and add the pair here when it is built. After
the fifth row, go back to `mia` until the user decides.

| # | pair | built |
| --- | --- | --- |
| 1 | `did-beethoven-have-tinnitus` | 2026-10-24 |
| 2 | `how-to-manage-a-tinnitus-spike` | 2026-10-27 |
| 3 | `what-does-tinnitus-sound-like` | 2026-10-28 |
| 4 | `is-tinnitus-in-the-ear-or-the-brain` | 2026-11-02 |
| 5 | `tinnitus-in-one-ear` | 2026-11-10 |

**Pace, measured 2026-11-02, and `noah` now runs at 1.21.** Speech rate
from the narration cache (syllables a second inside each caption's speech,
pauses excluded): at 1.16 `noah` read 4.35-4.52 on both channels alike -
crypto seed-phrase 4.46 / 4.35, tinnitus ear-or-brain 4.52 / 4.44 - against
`mia`'s ~4.55-4.75 on recent cuts, still ~4% slower, and the editor heard
the seed-phrase pair as very slow. **The voice was never slower on one
channel than the other**: one profile, one speed, and the silence share is
~19% on both. Raised to 1.21 for both (1.10 -> 1.16 bought ~5%, so 1.21
should land on `mia`); re-measure on the first 1.21 cut. Pairs rendered
before 2026-11-02 keep the old pace.

**At 1.10, `noah` read ~6% slower than `mia`** (43.3s against 40.7s on the same
Short script) — about 2.9 words/sec where `mia` reads 3.06 — so **re-run the
preflight**; a script cut to `mia`'s pace runs long. One script's worth of
measurement; correct it from the first shipped cut.

**`otis` is not to be offered as a male explainer voice** (2026-09-20). It read the `new-tinnitus-what-to-do-first-week` pair and
the editor's verdict was that it "reads the script very wrong — always starts
with high tone and sounds excited but ends low", and that the female voice
reads better. That is a prosody fault, not a mixing one: Kokoro has no
prosody control (`voice.md`), so a voice whose sentence contour is wrong for
exposition cannot be corrected by the chain, and every explainer sentence on
this channel is exposition. `noah` (above) is the male reader that replaced
it.

`otis` stays registered in `core/voices.py` because the quiz format defaults
to it — **the editor's explicit call on 2026-09-20, when the explainer roster
was cleared: leave the quiz on `otis`.** It is not an oversight and it is not
to be "tidied" away; the complaint was about exposition, and a quiz is short
questions and option cards, where the high-open/low-close contour costs far
less. It is also the voice two shipped pairs were rendered on — see *Voices that are off
the explainer roster but still registered*, below. Do not select it for an
explainer.

### Voices that are off the explainer roster but still registered

`otis` is off the roster for explainers (above) but is still the quiz
format's reader and the voice two shipped pairs were rendered on, so the
profile stays. `pulsatile-tinnitus` and `vitalik-ethereum` were repointed at
`mia` on 2026-09-20 so a re-cut reproduces something the channel would
actually ship — the same move `airpods-and-tinnitus` and `tinnitus-and-sleep`
got, and with the same caveat: **a re-render of either no longer reproduces
the original audio.**

**`max` is not an article voice.** It was briefly listed as the male
alternate here and that was wrong: it is a 60/40 `am_michael`/`af_nicole`
blend on the drone `SOFT` chain, and the breathy-female component makes it
read androgynous on a real explainer script. It stays a drone runner-up only.

**Sound-therapy primary: `luna`.** Female, `af_nicole` 0.90, soft chain — the
bare voice off the punchy `ENERGETIC` chain and onto `SOFT`, which exists for
exactly this: no pitch shift, presence pulled down, air added, -16 LUFS.
Renamed from `luna-calm` on 2026-08-28, once an earlier profile of the same
name (the bare voice unprocessed at 1.10) had been retired and the name was
free. `elias` is the alternate — the bare voice pitched 12% down toward a
male register, real time restored.

**Kokoro has no male breathy voice** — measured, not assumed. All twelve male
voices ran 11.7–16.2s where the bare `af_nicole` voice ran 23.3s on the same
script. Cross-gender style blends were tried and lose the character: they came
in *shorter* at a slower speed setting. Pitching the bare voice down keeps
100% of the breath by construction, which is why `elias` exists and why it is
a pitched female voice rather than a true male one. Kokoro has released no
fine-tuning code, so blending and DSP are the whole ceiling.

**Open risk:** a pitch-shifted female voice can read as "a processed woman"
rather than "a man". No measurement settles that; only the editor's ear does.

**None of them is approved.** All are `candidate` until the user says
otherwise.

**Check phonemes before rendering, not after** — same espeak traps as the drone
skill. `tinnitus` is fine (`tˈɪnɪɾəs`). Abbreviations are not.

## Copy

Captions use the drone skill's stroked template — Futura Medium 44px, stroke 4,
centred at `y_frac=0.50`. Pass `max_w=CAPTION_MAX_W`; `render_text_png` defaults
to the silent quote card's narrower 780px and will wrap a line that would
otherwise have set on one.

**Emoji go through `add_caption_emoji`**, a second pass over the finished PNG —
`render_text_png` is shared with the drone shorts and is not to be redesigned.
The text layer shifts left by half the emoji block so the pair stays centred as
one unit. Apple Color Emoji is a bitmap font that only loads at the sizes it has
strikes for (32/64/96/160 work; 44 and 137 raise "invalid pixel size"), so it is
rendered at 160 and scaled down. Single-line captions only.

**The angle is partial masking**, straight out of
`content/posts/brown-noise-vs-white-noise-for-tinnitus.mdx`: set the sound just
below your tinnitus so you can still faintly hear it. It is useful,
counterintuitive, and it is the reason to watch rather than scroll. Burying the
sound completely is what most people do and what the post argues against.

**Open on the hook with no lead-in silence.** A silent opening frame is a
scroll-past; `lead_in` defaults to 0.

**No end-card promo.** The editor's call: a curious viewer will find the page, and
the link goes in the description. The persistent lockup is the only on-screen
plug.

## The picture

Procedural, in `nebula_canvas` — no stock, no licence, regenerable at any length,
and on-brand by construction because the brand's own album is *Quiet Universe*
and its artwork is space. The palette is lifted straight from the app's
`constants/Colors`: `#5B3964` background, `#ffdab9` highlight, `#ffd2a6` ring.

- **The drift must be subpixel.** It moves tens of pixels per second, so an
  integer crop jumps a whole pixel every few frames and holds still in between.
  The editor's word for the first cut was "laggy". `cv2.warpAffine` at
  `INTER_LINEAR` costs a few ms a frame and fixes it completely — verify with a
  frame-difference check that no two consecutive frames are identical.
- **The ring's rim glows; its fill does not.** Blurring a filled disc put a haze
  over the whole circle and the nebula behind it went to mud. The disc has to
  stay a window onto the background.
- **Stars need a linear distribution, not a cube law.** The first pass cubed the
  faint population and they vanished entirely once the video was scaled to a
  phone.
- Frames are piped to ffmpeg as rawvideo. A minute at 1080x1920 is 1800 PNGs and
  none of them are wanted afterwards.

**The watermark is an upper-left lockup, inset below the chrome band** — the
mascot with `TinnitusHelp.me` under it, `brand_at=(58, 292)`, 100px face, 27px
wordmark, **full opacity**. Two placements were rejected getting here: flush to
the corner, which is where TikTok's LIVE button and Instagram's camera sit; and
dead centre, which reads as part of the piece rather than as a mark. Inset to one
side is a watermark and is still safe.

**Do not dim it.** A watermark nobody can read is not a watermark, and the point
of carrying the domain is that it is actionable.

**It levitates** — `brand_float=9px` on a `brand_period=5.5s` sine. A static mark
in a corner is dead weight the eye skips in about two seconds. The period shares
no factor with the 10s breathing cycle, so it never syncs up into a second thing
to follow. **The bob has to be subpixel too**: it peaks near 10px/s, so rounding
to whole pixels stutters the logo against a background that no longer does.
Verified at 11.07px peak-to-peak travel with zero identical consecutive frames.

**Safe area, all three platforms, at 1080x1920:** `SAFE_TOP=230`,
`SAFE_BOTTOM=1440`, and keep clear of roughly `x>860`. `render_visual` raises if
the lockup's *float-adjusted* top crosses `SAFE_TOP`, rather than letting it ship
covered.

**The watermark can roam, and it is built.** Pass `roam=True` to
`render_asmr_short` or `render_tinnitus_short` (and `render_crypto_short`); it
holds the mark upper-left, cuts to lower-right, cuts back, the way TikTok's own
download watermark moves. Off by default, so every shipped cut is unchanged.
Two reasons to turn it on: a mark that moves is much harder to crop out of a
reposted video, and a mark that changes position resists the eye's habit of
learning where to ignore.

- **`logo_hold` defaults to 13s**, inside the 10-15s range and sharing no factor
  with the 10s breathing cycle or the 5.5s levitation period, so the jump never
  lands on the same phase twice.
- **It cuts between positions, it does not slide.** A lockup travelling across
  frame would be a second moving object competing with the ring, which is the
  one thing the viewer is supposed to follow.
- **The levitation keeps running at each anchor** — it is what stops the mark
  reading as a sticker.
- `crypto.shots.roam_anchors` places the lower-right one. It is the tight
  corner: the right rail runs to `safe_right=860` and the caption block starts
  at `SAFE_BOTTOM=1440`, so it is set against those with 40px of air rather
  than against the frame's real corner, which is under the share button on all
  three platforms. **Every anchor is validated, not just the first** —
  `Frame.check_mark` checks all four edges where `check_top` checked one.
- Verified anchors: crypto logo `(58,268)`/`(520,1353)`, the tinnitus article
  lockup `(58,268)`/`(686,1262)`, the ASMR lockup `(58,292)`/`(622,1242)`.

**Still worth a look on the first real cut:** the lower-right anchor is only as
far right as `safe_right` allows, which for the 300px crypto mark is x=520 —
nearer the middle of the frame than a corner. It reads fine in a still. If it
reads as floating in motion, the lever is a narrower mark, not a wider safe box.

The domain carries the plug, not the face alone: the site prompts for the app
install on arrival, so one legible URL does the job the end card was doing. The
mascot is cropped live from `tinnitus-app/assets/images/splash-icon.png` — take
the top 82% of the asset, because `getbbox` alone includes the faint wordmark
underneath the face.

## The stock shelf for anything medical is lit bright, and the dark ones are worse

Screened for the myths cut: every `doctor-consultation`, `hearing-clinic`,
`therapy-session` and `stethoscope` result came back **L82 to L195** against
a ceiling of 48. Medical stock is shot on white. There is no grading fix —
`VideoShot`'s dim only reaches so far, and a dimmed white clinic is a grey
clinic.

**The one dark result was worse than the bright ones.**
`doctor-night-shift-dark-hospital-corridor` screened at L36-40, comfortably
inside the box, and is **a bald child in a hospital gown being pushed in a
wheelchair** — it reads as a children's cancer ward, under a script about
ringing ears. `man-talking-to-camera-dark-room-interview/7230790` screened at
L27-30 and has a handgun on the table. Both would have shipped on the
numbers.

So for the "see a professional" beat, stop looking for a clinic. What works
is **the act rather than the place**: a hand on a phone, somebody at a window,
a person sitting with it — with the red flags carried as a `payload`
statement card over the shot, which is also how the medical rule's "put the
red flags on screen" gets satisfied without spending a sixth beat shape.

## No ear close-ups, in either format

**Two were shipped in the AirPods cut and both were rejected on sight**, in the
editor's words as "a nasty close up of ear which dont look good". A macro of an
ear canal at full frame is unpleasant to look at, and it is not even
informative — the viewer knows what an ear is. `human-ear-close-up-dark` and
`audiologist-hearing-test-ear` are both in the stock cache and neither should
go in a cut; the clinic one is a backlit red ear against grass at L140-156, so
it fails the brightness box as well.

**A video about hearing does not have to show an ear.** The subject is a person
listening — a commuter with headphones, someone putting an earbud in, a hand on
a volume control. Those read faster and are pleasant to watch, which is the
whole job of a shot nobody is reading.

## This channel's subject is invisible, so it has to be drawn

**The two sections above each found half of this rule, and the crypto side
found the other half from scratch on `fear-greed-index` — where a cut was
rejected outright for stock that had nothing to do with the script.** The
general version is written up in `footage.md`; it lands harder here than
anywhere else on either channel, so it is worth stating in this file too.

**Tinnitus is a phantom sound. There is no photograph of it.** Neither is
there one of gain, of habituation, of a spike, of masking, or of what a
quiet room does to a tone nobody else can hear. When the noun cannot be
photographed, a shot list built from stock will always drift to *mood* —
somebody looking tired, somebody holding their head — because mood is the
only thing a stock library has for an abstraction. That is why the two
findings above exist: "the act rather than the place" and "the subject is a
person listening" are both the same instinct, applied one topic at a time.

**And it is measured, not a feeling.** `beats.md` counted the shipped
scripts: `airpods-and-tinnitus` is **37 clips against 1 site image**,
`why-does-tinnitus-spike` **24 against 1**. Drawn beats are four to nine
shots out of thirty to forty-five across the whole library. Three quarters
of every video on this channel is stock, under a subject stock cannot show.

**The lever is the graphic share, not the search.** The crypto re-cut went to
eight drawn graphics and composed stills in twenty-six shots and the
difference was not subtle. This channel has the beats for it already:

- **`diagram(loop=True)` is the tinnitus night loop**, and this file's own
  articles describe it constantly — quieter room, more gain, louder tone,
  more noticing. A list makes that *harder* to follow, because a list ends
  and the mechanism does not.
- **`gauge` was built for decibels against safe exposure**, which is the
  commonest claim this site makes.
- **`dial` (2026-09-13) is new and fits this channel directly**: a graduated
  scale with named regions, which is what a severity ladder, a loudness
  scale or a risk band actually is. It reads better in 9:16 than in 16:9,
  so the Shorts can use it too. See `beats.md`.
- **`callout` explains a photograph** rather than replacing one, which is
  the beat for the three quarters of the runtime that is a still or a clip.

**Budget a new beat when the library cannot draw the subject.** It is
cheaper than a second stock fetch and it is reusable forever after — `dial`
took one build and now serves both channels.

**The casting corollary, which the editor raised directly.** Shooting an
abstract subject through hands, screens, objects and crowds rather than
portraits also takes the casting question out of most slots — and that
matters here because `footage.md` records that screening on `MAX_LUMA`
against dark backdrops selects the same casting structurally, whatever the
search query says, and that steering it with search terms was tried and
does not work. Reach for a face when the sentence is genuinely about a
person; otherwise reach for the hands, the headphones, the volume control.

## The rule that outranks every production consideration

**No medical claims. Ever.** This is YMYL health content and the site's own copy
is careful; the video must be at least as careful.

- Describe what the article says and no more. `does-tinnitus-go-away` says
  temporary tinnitus often resolves, chronic tinnitus tied to hearing loss is
  *unlikely to disappear on its own*, and there is **no treatment that reliably
  removes it for everyone**. The script says exactly that.
- Never promise relief, improvement, or a cure — not even softly, not even as
  "this can help". Say what a thing *is* ("sound therapy makes it less
  noticeable"), never what it will do for the viewer.
- **Route to a professional**, and put the red flags on screen: lasting more
  than a few weeks, getting louder, one ear only, pulsing with the heartbeat,
  with dizziness or hearing loss. Those come from the article; do not invent
  additions.
- Put the disclaimer in `Meta.credits` so it lands in the description.

**Phonemes to avoid outright**: `ENT`, `CBT`, `TMJ`, `presbycusis`, `Meniere's`.
Every one is an initialism espeak mangles or a word it guesses at. Say "an ear
specialist", "talking therapy", "jaw problems", "certain inner-ear conditions" —
which is what they mean to this audience anyway. `tinnitus` itself is safe.

---

# Mode 2 — sound-therapy sessions

`video_automation/longform/asmr.py`.

**Which album tracks are used is in [`tinnitus-sounds.md`](tinnitus-sounds.md),**
and so is how to fetch the next one from DistroKid ("Fetching the next
track") - a session no longer waits for a dropped file. Add the row in the
build's commit.

```python
from video_automation.core import soundbed
from video_automation.core.brand import TINNITUS
from video_automation.longform.asmr import render_asmr_long

made = render_asmr_long(out, work, brand=TINNITUS, minutes=20,
                        bed=soundbed.Bed("pink", breathe=0.10, breathe_period=10.0),
                        intro=INTRO)          # spoken by luna
```

## The bed is generated, not recorded

`core/soundbed.py` synthesizes white, pink, brown and green noise, with an
optional notch. **The album tracks the short was built on are gone from disk**
(like the Plovdiv footage), so this was going to be rebuilt regardless — but
generating it is better on the merits:

- **It removes the limitation the short skill records as unfixable.** Those two
  tracks put ~87% of their energy below 200 Hz and 0.1% above 4 kHz, so a high
  whistling tinnitus was never well covered — "a property of the tracks, not the
  method". Measured on the generated beds: pink runs 41/20/17/9/13% across
  <200 / 200–1k / 1k–4k / 4k–8k / >8k. White puts 67% above 8 kHz. The ceiling
  is gone.
- **Notched therapy is now possible** — the variant the short skill wanted and
  could not build. `Bed(notch_hz=6000)` cuts 35 dB at 6 kHz while leaving
  2 kHz untouched, measured. That is a real notch, not a dip; it is cascaded
  twice because one biquad is only ~20 dB deep.
- Any length, no loop seam, ours to license on every platform.

**Run `soundbed.band_energy()` on anything new before writing copy about what it
masks.** That is how the original limitation was found, and it is the only thing
standing between a description and an overclaim.

**A third option, `bed_file`, plays a single already-mixed real recording**
instead of `bed` (generated) or `bed_files` (the old two-track album layering)
— `render_asmr_short` and `render_asmr_long` both take it, plus `bed_file_skip`
to trim past a source's own lead-in. Built for `waterfall-478-breathing`, whose
bed is one waterfall-plus-pads field recording rather than a noise colour. It
gets the same `loudnorm`/fade treatment the other two paths get, so the
sidechain duck against the voice behaves identically either way. **The honest
limit still applies and is unmeasured by construction** — a fixed recording's
frequency spread is whatever it is, not a spec, so run `band_energy()` on it
before claiming any masking coverage, same as a generated bed.

## The picture is a seamless loop — and everything must divide it

A 40-minute video is 72,000 frames of Python compositing. Instead one loop is
rendered and ffmpeg repeats it, so **render cost is fixed at the loop length**:
a 2-minute test and a 40-minute session both cost about 70 seconds.

That only works because the loop is genuinely seamless, which constrains every
moving element:

- The nebula drifts around a **closed circle**, period equal to the loop. A
  linear drift cannot return.
- **The breathing cycle must divide the loop** — 60s at a 10s breath is six
  whole cycles. `render_loop` raises rather than shipping the jump.
- **So must the watermark float**, so its period is derived from the loop, not
  inherited from the short's 5.5s.

Verified on a real render: mean frame difference **across the splice 1.038**
versus **1.348 for a normal mid-loop step** — the seam is less of a change than
an ordinary frame. Re-measure if any of the three periods change.

**The audio is never looped.** Noise is generated to the exact length, so the
one thing a listener would notice repeating never does. Loop what nobody watches
closely; generate what they are listening to.

### Looks: every session gets its own, used once

Every session up to `waterfall-478-breathing` was the nebula in a different
colour, so the channel's sessions read as one video re-tinted. **`look=` on
`render_asmr_long`, `render_asmr_short` and both session thumbnails** swaps the
whole picture for a `core.looks.Look`.

**A look is used by exactly one video, then retired** — the editor's call,
2026-10-15. What carries from session to session is the *format*, not the
picture: each new session (rain, fireplace, jungle, ...) gets a look built
fresh in its own style. So:

- **The format lives in `core/looks.py`**: the `Look` contract and the pieces
  looks are made from (`Mist`, `Fireflies`, `orbit`, `vignette`, `cover`,
  `fbm`, `ease`). Start a new look there.
- **The shelf (`looks.SHELF`) holds looks built and approved but not yet
  used** — `cascade-still`, left over from the 2026-10-15 test round. A
  video may take it instead of building fresh. (`canopy-fog` went to
  `forest-chorus-box-breathing`, `fern-breath` to `wild-echoes-478-breathing`.)
- **A used look moves off the shelf into that video's own module** under
  `tinnitus/session_looks/` (`jungle_waterfall_478.py` holds `NightFronds`,
  `forest_chorus_box.py` holds `CanopyFog`),
  and the project files import the class. The shelf then never offers it
  again, and the video that used it still re-renders. Never import another
  video's look.

**A look's subject sits clear of the guide, in both orientations
(2026-12-02).** The clock's dial is 370px in radius right of centre in
landscape, and 430px in the Short, where its rim comes down to about 0.80
of the frame height. `CricketBokeh`'s first Short put the cricket's head
under the dial; it now sits below 0.82 h. Look at a guide frame of the
Short, not only the look's still, before the hour render.

**A shore look is mostly water (2026-12-07).** `MoonTide` first put the
break at 0.74 of the height, a quarter of the frame in sand, and the
editor's note was "the waves should go almost to the bottom, the sand half
of what it is now, even 30%". It ships with the break at 0.91 (landscape)
and 0.92 (Short), the sand a thin strip, and the run-up about half of
that strip. A first reading, halving only the run-up, missed the point:
the dead band of ground was the fault, not the motion.

**A bright bed goes in lower too**: the same
hour's surf hiss peaked at -0.1 dBFS at the default bed level and was
asked down; `bed_lufs=` on both renderers, -24 / -27 for that pair,
and on the long form `bed_peak=-6.0` too, since `loudnorm` alone left the
crests at -2 dBFS. Check
the peak (`ebur128=peak=true`) on any bed centred above 4 kHz.

**A look that reads the breath must also build with `pattern=None`.** The
session thumbnails call `looks.make(look, W, H, 60.0)` with no pattern, so a
look that raises on a non-dividing period (`StarPulse` at 4-7-8 did) breaks
the thumbnail after a finished render. Validate only when a pattern is given
and hold the breath-driven part still otherwise.

The nebula's rules apply, and `tests/test_looks.py` holds every look to them,
shelf and used alike: a look is built at `period=loop` and closes on it
exactly, it accepts negative `t` because the bookends run the clock below
zero, and the Short takes the same look at the long form's `loop` so the pair
match. The photo and footage looks read the Pexels cache, which is not in git;
the ids are in the module docstring.

**Measure a join with the ring masked out.** The full-frame step at a loop
join on `jungle-waterfall-478` was 0.81 against a 0.43 in-loop maximum, which
looks like a seam and is not: the ring's label changes at every cycle boundary
and the encoder restarts on a keyframe there. With the centre masked the join
was 0.34 against an in-loop maximum of 0.37.

### Vary the pattern and the instructions, not just the sound

Sessions up to `jungle-waterfall-478` were all 4-in/6-out or 4-7-8 with the
same "set it just below your tinnitus, then follow the circle" intro, so a
returning viewer heard the same video over a new bed. The editor asked for
variation (2026-10-15), and `forest-chorus-box-breathing` is the first:

- **Box breathing (4-4-4-4) needs a hold after the exhale**, so both
  renderers take **`rest=`**: the ring sits at `r_min` and reads "hold", like
  the first hold. It counts toward the cycle, so `loop` must divide
  `inhale + hold + exhale + rest`. Default 0, every shipped session unchanged
  (`tests/test_breath.py`).
- **The level instruction can come from the other direction** - start low and
  bring it up until the tinnitus starts to blend in - and still be partial
  masking. Same angle, fresh words.
- **A pattern with holds gets a way out of them** ("if a hold feels like too
  much, let it go and just breathe"). Holding the breath is the part an
  anxious listener is most likely to fight, and an instruction they cannot
  follow is a reason to leave.

Patterns used so far: 4-in/6-out (masking-breathing, rain, cat purr), 4-7-8
(white noise, both waterfalls, Nebula Pulse - the editor asked for it by name), box
(forest chorus), 5-in/5-out with no holds (bird chirps), 6-6-6-6 (soft
orbit), 2:1 (tranquil zenith), coherent 6-6 (soft flames), triangle 4-4-4
(fan noise), box again (pink noise), physiological sigh 3-1-6 (high
frequency white noise), 4-6 on the clock (green noise), 4-6 on the ring
(deep brown), 2:1 on the clock (crickets), 6-6 on the ring (soft white noise), box on
the clock (ocean waves), 4-7-8 on the path (grey noise). Pick one off this
list's tail, or a new one, rather than the last session's.

## The intro

Thirty seconds of `luna` at the front, then nothing. A forty-minute noise
file with no voice is indistinguishable from every other one on the platform;
the intro is where the video says what the sound is, who it is from, and **how
to set the level**. The bed sidechains under it and returns to full afterwards.

### Every session speaks its instructions (the editor, 2026-11-21)

**No session goes out without `luna`'s intro: what the sound is, how loud
to keep it, the pattern.** The visual-only first cut of
`pink-noise-box-breathing` (no voice, no cards, the level line only in the
description) drew "why the long video starts without instructions? ...
lets not create videos without instructions". A guide that labels its
sides explains the breathing; nothing on screen explains the volume, and
on a masking bed the level is the point. A description is not
instructions - most viewers never open it. `script_check`'s
`session-intro` rule flags a session script with no `INTRO`, long or
Short.

`luna` and not `mia`: SOFT chain, unhurried, no pitch shift. An explainer
wants the reader who explains; this wants the one the listener settles under.

**The outro never promises quiet or silence (2026-12-04).** When the bed
fades, the listener's tinnitus is what is left, so "and then it will be
quiet" is false for them and hard to hear last. Say the sound fades.

### Lead with a named masking noise (E25, from 2026-11-17)

**Two of the top three sessions are white noise**: 2:1 + White Noise (1
hour, 47 YouTube views a day, the fastest video on the channel) and 4-7-8 +
White Noise (7.6 a day). Jungle, space, birds, cat and fire beds run at
0.6-4 a day; Nebula Pulse (19.8) is the one themed exception. The masking
noises people already name - white, pink, brown, rain - are what they look
for; a theme is a nice second layer, not the reason to click.

- **The next four sessions lead with a named noise**: the title starts
  with it ("White Noise + ...", "Brown Noise for Tinnitus ...", "Rain Sounds
  ..."), and so does the cover. A themed album track may sit under it as
  the second layer, named second.
- Measure the bed first (`tinnitus-sounds.md`): a track sold as white noise
  can measure as a comfort bed. A comfort bed is not titled as masking.
- **A rule since 2026-12-09** (the editor's yes, review
  `history/2026-12-07.md`); E25 was retired without a clean verdict. Views
  a day at 14 days against its line of 6.6: High Frequency White Noise
  14.3, Brown 9.7, Pink 5.9, Fan 4.9 (a comfort hum) - 2 of 4, where 3
  would have held. The themed Fireplace control took 5.2 and the themed
  River 11.1 at 9 days, so the whole session line rose, not only the
  named ones. What the read does show: the fastest sessions are named the
  way people search - Green Noise 20.6 a day at 12 days with the most
  impressions on the channel (1,796 at 8.63%), HF white 14.3, the 2:1
  White Noise hour before them. **A nature sound named as searched
  ("River Sounds", "Cricket Sounds") counts as a named sound**; a made-up
  theme or an album track name does not lead.
- **Watch, not yet a rule (two videos):** a second hour of a noise the
  channel already has drew a third of the clicks - Deep Brown Noise 2.38%
  (after Brown, 11-18) and Soft White Noise 2.33% (after two white-noise
  hours), against 7-12% for sounds new to the channel. Prefer a sound the
  channel has not had yet until the 14-day read (ocean waves shipped
  2026-12-07, grey noise 2026-12-10; Velvet Night is the last new colour).

**One 8-hour sleep bed, as a probe.** The niche's biggest lane is the 9-10
hour bed (2-5M views a video, 94-16,000x, `demand/tinnitus.md` 11-17
branch). One white-noise sleep bed at 8 hours, dark picture, no intro after
the first minute, titled as the search ("White Noise for Tinnitus and
Sleep - 8 Hours, Dark Screen"). **Check disk first** (`df -h /System/Volumes/Data`;
the Mac runs near full): render at 720p and a low
bitrate, the picture is a still or a slow loop.

### Length: one session at an hour (E12 from 2026-11-03; read 2026-11-17)

Every session so far is 20 minutes. The 11-03 demand branch ("tinnitus at
night") shows the standouts for this subject are hours long on three
channels (Doctor Cliff 10 hours 442x, Treble 10-hour crickets 67x, Sound
Relief 10 hours 7.6x), and all seven of our older sessions now grow on
suggested. **Sessions render at `minutes=60`** (a new look, the usual
bed rules, the same thumbnail layout with "60 MINUTES" or "1 HOUR" in the
circle), each with the guide and exercise from the queue under "Guides"
below. Render cost stays flat
because the picture loops; the file is the cost, so check disk before the
render. The Short is unchanged. *Read 2026-11-17: length did not decide it.* The four 1-hour sessions
took 25, 36, 49 and 282 YouTube views; the 282 is the white-noise one.
Facebook's 18.7K on Wild Echoes was a one-off (the next two took 19 and
34). Sessions stay at an hour - it costs nothing and holds the
watch time - and the sound is the lever (E25 above).

**An hour is listed as exactly 1:00:00 (the editor, 2026-12-04).** YouTube
rounds a length up, so 20 ms over showed as 1:00:01 on eight of the first
fourteen hours. `longform.asmr.mux` ends the audio 0.1s inside the piece and
fails the build if any stream runs over. Judge a length with
`media_length()`, not ffprobe's `duration`, which hides the overrun.

### Guides: a path, a box or a clock instead of the ring (E13, from 2026-11-03)

`guide=` on `render_asmr_long` and `render_asmr_short` (`tinnitus/guides.py`)
draws the breath one of four ways. Pass the same value to both cuts.

| `guide` | what it draws | patterns |
| --- | --- | --- |
| `"ring"` | the original: grows on the inhale, shrinks on the exhale | any; the default, so old scripts are unchanged |
| `"path"` | a line scrolling under a fixed dot: rise, flat top, fall, flat bottom, widths in proportion to the seconds, each side labelled "INHALE 4" | any |
| `"box"` | a square, one labelled side per phase, the dot going round it | four phases only (box, 6-6-6-6); raises otherwise |
| `"clock"` | a dial in sectors sized by the seconds, a hand that sweeps it once a breath, the active sector lit | any |

**Why:** the breathing channels that stand out draw the breath as a shape
the eye can read ahead of time. A ring only shows the current moment. On
11-03, "box breathing" returned 13 standouts of 15 (a plain "Square
Breathing Visual" at 1.4M), and "6-6-6-6 breathing" returned 7, across
four channels. The guide is the experiment; the exercise is demand.

**The queue: each next session is 60 minutes (E12) with one guide and one
exercise.** It is ordered so that each new guide first runs on an exercise
we have already shipped with the ring, so the guide is the only thing that
changed from the earlier session.

| # | exercise | guide | already shipped with the ring | `loop` | `intro_len` + `outro_len` |
| --- | --- | --- | --- | --- | --- |
| 1 | 4-7-8 | `path` | 4-7-8 + White Noise, Waterfall, Jungle, Nebula | 57 | 66 (e.g. 36 + 30) |
| 2 | box 4-4-4-4 | `box` | Forest Chorus | 64 | 80 (40 + 40) |
| 3 | 6-6-6-6 | `clock` | - | 72 | 72 (38 + 34) |
| 4 | 2:1 (4-8) | `path` | - | 60 | 60 (30 + 30) |
| 5 | coherent 6-6 (5 breaths a minute) | `path` | - | 60 | 60 (30 + 30) |
| 6 | 4-7-8 or 4-4-4-4 | `clock` | the row 1 or 2 session | as above | as above |
| 7 | triangle 4-4-4 (inhale, hold, exhale) | `path` | - | 60 | 60 (30 + 30) |
| 8 | box 4-4-4-4 (was "visual only", dropped 2026-11-21) | `box` | the row 2 session | 64 | 80 (40 + 40) |
| 9 | physiological sigh (two inhales, a long exhale) | `path` | - | set at build | set at build |

**Shipped (update this line in each session's build commit):** row 1
`wild-echoes-478-breathing`, row 2 `low-gravity-box-breathing`, row 3
`soft-orbit-6666-breathing`, row 4 `tranquil-zenith-21-breathing`, row 5
`soft-flames-66-breathing`, row 6 `brown-noise-478-breathing` (4-7-8,
clock), row 7 `fan-noise-444-breathing` (triangle 4-4-4, path), row 8
`pink-noise-box-breathing` (box, with `luna`), row 9
`white-noise-sigh-breathing` (physiological sigh 3-1-6, path). **The
queue is done.** Picked by taste since: `green-noise-46-breathing`
(4-6, clock, 2026-11-25). Then `deep-brown-46-breathing` (4-6, ring, 2026-11-30), then
`crickets-21-breathing` (2:1, clock, 2026-12-02), then
`soft-white-noise-66-breathing` (6-6, ring, 2026-12-04), then
`ocean-waves-box-breathing` (box 4-4-4-4, clock, 2026-12-07), then
`grey-noise-478-breathing` (4-7-8, path, 2026-12-10). Use the published session cover as the layout reference for both formats. Go round again picking the exercise and guide by taste
(E13's verdict, `experiments.md`), never the same pair as the last
session.

Rows 7-9 were added on 2026-11-03 from the reviewer's suggestions, at the
user's request to test all of them:

- **Row 8 was planned visual only** (`intro=None, outro=None`, on the
  model of "Square Breathing Visual", 1.4M). **Dropped 2026-11-21:** the
  first cut of `pink-noise-box-breathing` went to the editor that way and
  came back with "lets not create videos without instructions". It
  shipped with `luna`'s intro and outro instead. See "Every session
  speaks its instructions" above.
- **Row 9, physiological sigh: `top=` (built 2026-11-22).** A full
  inhale, a short second inhale on top, a long exhale. Every renderer
  takes `top=` (seconds of the second inhale, 0 by default so nothing
  shipped changes): the ring grows to `guides.TOP_FROM` (0.6) of the way
  on the first inhale and the rest on the top-up, the path draws it as a
  step on the rise labelled "AGAIN 1", and the word reads "inhale
  again". `box` refuses it. `white-noise-sigh-breathing` runs 3-1-6, a
  10s cycle, `loop=40`, bookends 42 + 38. Keep the copy plain: a
  breathing pattern people use to settle, never "the fastest way to calm
  down".

`render_asmr_long` raises unless the body (`minutes * 60` minus the two
bookends) is a whole number of loops. The last two columns are lengths
that pass at 60 minutes.

**Time the intro before the hour render (2026-11-20).** The words must end
6s before `intro_len` is up (3s in, 3s for the guide's entrance), so a 30s
intro holds 24s of `luna`: about 40 words in five cards. The first fan-noise
intro ran 54 words in six cards, read 30.9s, and the render refused it.
`build_narration_aligned(..., gap=0.55, **profile_args("luna"))` on
`INTRO` gives the number in a few seconds from the cache. A 36s intro holds 30s:
`grey-noise-478-breathing`'s first intro, 50 words in five cards (4-7-8
spelled out and the hold line), read 30.0s and was refused; cutting four
words passed it. **Time it before starting the hour, not by the hour's
failure** - the Short's success says nothing about the long intro.

**Copy:**
- **The title leads with the exercise as people type it:** "6-6-6-6 Box
  Breathing + Rain for Tinnitus (1 Hour)".
- **The thumbnail follows the session-cover rule in `thumbnails.md`.**
- **"2:1 breathing" is described, never sold.** "Lower your heart rate",
  which leads that format elsewhere, is a health claim and is closed to us.
- **Patterns with holds of 6 seconds or more say once in the intro to
  breathe normally if a hold is uncomfortable.**

## Copy for a session

**The angle is partial masking**, straight out of
`brown-noise-vs-white-noise-for-tinnitus.mdx`: set the sound *just below* your
tinnitus so you can still faintly hear it. It is useful, counterintuitive, and
it is the reason to pick this video over any other noise video. Burying the
sound completely is what most people do and what the post argues against.

Same medical rule as mode 1, and it bites harder here because a session looks
like a treatment. It is a sound to listen to. Say that.

### The album is named in the description, not in the narration (2026-11-03)

**When the user names the album a recording comes from** ("the sound is from
zen/jungle-stillness"), **that is for the description's link** - the album's
page on tinnitushelp.me - and not a line for `luna` to read. The intro and
outro name the sound ("an hour of jungle sounds") and say nothing about the
album or where to find it. The user's note after `wild-echoes-478-breathing`,
which still says "from our album, Jungle Stillness" and "the whole album is
on our website" and shipped that way. Earlier sessions (Feathered Tunes) did
the same; do not copy their lines.

### The Short's outro asks for a save

**A session Short ends on "If this helped, save it for the next time you need
it." — not on "there's a full twenty-minute version on the channel".** The
long version only goes to YouTube; on TikTok and Instagram that line points at
nothing. The editor's call, 2026-10-15. Shipped Shorts before
`jungle-waterfall-478` kept the old line and their scripts are left as built.

This is not the article-Short rule ("Do not close on 'save this'", above)
reversed. An article Short argues for something to do tonight, so a save is
the wrong action; a session is something to come back to, so a save is
exactly the right one. Keep it to that one line, with "if this helped" rather
than a claim that it will, and nothing after it.

### A comfort session is not a masking session

**`band_energy` decides which of the two a bed can be, and the answer is not
always "masking".** The cat-purr recording measured 85.3% below 200 Hz, 0.67%
in 1–4 kHz and 0.03% in 4–8 kHz — a 27 Hz fundamental with 27 Hz amplitude
modulation, which is a purr exactly where the literature puts one, and *less*
reach than the old album tracks had. Partial masking is the channel's angle
and it is meaningless for a bed like that: "set it just below your tinnitus"
describes an adjustment that does nothing when there is no energy in the band.

So that piece is a **comfort session** instead, and the class is worth reusing
for rain, fire or a fan:

- **It makes no masking claim, and it does not make a denial either.** The
  first cut opened its third card with "it will not cover your tinnitus" —
  accurate, and a negative in the first fifteen seconds of a piece whose whole
  job is to settle someone. **Not claiming masking and denying masking are
  different things, and only the first is required.** State the good case
  positively instead (deep, resonant, rhythmic, a sound of comfort and
  contentment: the album description's own ground, all of it true of the
  recording) and leave the claim unmade. The honesty requirement is met by
  omission.
- **The breathing block stays.** Lowering arousal is the thing such a video can
  honestly claim, so it keeps a pattern — but an unnamed one (4-in/6-out), not
  a named technique like 4-7-8. A comfort piece invites breathing; it does not
  teach.
- **The site can be wrong and the measurement still wins.** `zen/cat-purr-sounds`
  describes purrs as having a "natural masking effect". This recording does not
  support that. Take the page's *positive* material — the comfort, the rhythm,
  the sense of safety — and leave its masking sentence behind. Run
  `band_energy` on the file, not on the page.
- **Energy in the band is not enough: the sound also has to be there.** The
  Feathered Tunes bird-chirps track put 80% of its energy in 1–4 kHz and 19%
  in 4–8 kHz — exactly where tinnitus sits — and is still a comfort bed,
  because it comes in calls: 30% of 100ms windows sit below -70 dB, with
  gaps up to 6s. Partial masking needs a sound that is always on. For any
  recording made of events (birds, drips, chimes), measure the share of
  near-silent windows alongside `band_energy`.

### `bed_file_loop`, and when a recording may be tiled

`bed_file` refuses a source shorter than the finished piece, and that default
is right: a trimmed recording has no seam. But it also lets the length of a
source file decide the length of the product, which is wrong when the recording
is the *subject* rather than the coverage — a ten-minute purr cannot be
synthesised the way a noise colour can.

**`bed_file_loop=True` crossfades the recording onto itself** via
`soundbed.tile`, equal-power rather than linear because two decorrelated
signals at 0.5 gain sum to about -3 dB and a linear fade audibly ducks in the
middle. Measured on the shipped 20-minute purr mix with `soundbed.seam_drop`:
**-0.13 dB on the bare bed, -0.24 dB after `loudnorm`** — inaudible, and the
number is the point. Run `seam_drop` on a new source rather than asserting the
seam is fine, the same way the picture loop's splice is measured.

**`seam_drop` compares against a quarter-second 32 seconds earlier, so on a
bed whose level wanders it can cry wolf.** The waterfall-and-birdsong
recording (`jungle-waterfall-478`) read -2.8 dB at every seam, past the
-1.5 dB line, and the crossfade was fine: through the overlap the tiled bed sat
within 0.2 dB of what the two pieces predict (`cos² · tail + sin² · head`
power, 1s windows). The recording simply has a quiet patch four seconds in,
which is where the first seam's midpoint lands. When `seam_drop` fails on a
recording whose 10s RMS swings by a few dB, check against that prediction
before lengthening `xfade`. Also trim the source's own fade-in and fade-out
before tiling, or each seam inherits them.

**On a bed made of a floor plus short events, read the floor, not
`seam_drop`.** Tranquil Zenith (`tranquil-zenith-21-breathing`) carries
~53 pings a minute, 12-22 dB over its hiss, and `seam_drop` read -3.17 dB
at every seam because its two quarter-second windows land on or off a
ping by chance. The median of 50ms window levels over 2s, which a ping
cannot move, sat at -32.2 to -32.7 dB through both seams against -32.3 to
-32.7 dB elsewhere: no dip.

**Check whether the album track is already a loop before tiling it.** The
Feathered Tunes bird-chirps file is ten minutes long and holds 52 seconds of
recording: `x[t] == x[t + 52s]` across 99% of it, with the album's own seams
at every multiple of 52s. Correlate the file against itself at a few lags
first. If it is periodic, repeat one period (`bird-chirps-55-breathing`'s
`period_source`) instead of crossfading — that adds no seam the album does not
already ship, and an equal-power crossfade of the track onto a shifted copy of
itself would be summing correlated signals, which is what the -3 dB maths
assumes it is not.

**Tiling changes the length and nothing else.** `band_energy` governs the copy
exactly as it does for a trimmed `bed_file`; making a bed longer never makes it
cover more.

---

## The audio bed — layer both files

Measured on a 30s sample, and this is why both are needed:

| track | centroid | <200 Hz | >4 kHz |
|---|---|---|---|
| SpaceshipAmbience | 128 Hz | 86.8% | 0.1% |
| NebulaPulse | 807 Hz | 63.1% | 6.5% |

**Re-measured 2026-10-22 on the full ten-minute NebulaPulse.mp3 the editor
supplied: 99.7-99.8% below 200 Hz in every window, nothing above 1 kHz** - two
tones near 87.6 and 175 Hz beating at ~4.3 Hz. The 63.1% row above is not
what that file holds; trust a fresh `band_energy` over this table. On its own
it is a comfort bed, not a masking one (`nebula-pulse-478-breathing`).

SpaceshipAmbience is a beautiful floor that masks nothing in the band tinnitus
actually occupies. NebulaPulse carries the mid and upper content. `render_bed`
layers them.

**Honest limit, and do not write copy that contradicts it:** even mixed, there
is very little energy above 4 kHz, so a high whistling tinnitus will not be well
covered by these two files. That is a property of the tracks, not the method.

**Ducking is measured, not eyeballed.** The bed at -20 LUFS left only 3 dB over
the narration, which is not intelligible; the bed is now `loudnorm=I=-23` with a
`sidechaincompress` at `threshold=0.03:ratio=8`. Sidechain rather than a static
mix because the bed should be at full strength through the breathing block,
which is most of the piece, and step back only where there are words.

## Audio strategy

Unlike the drone shorts, **do not export silent for a trending sound.** The bed
and the voice are the content; a trending sound would replace the thing the
viewer came for.

## The brand mark, and what its height costs the picture

**The picture library is thin and small.** 105 images, only 27 reach 900px, and
none exceed 1000px. At `max_upscale=1.90` a 900px source cannot fill 1920 — so
**prefer beats with `picture=` over full-frame photos**, where the same source in
the 660px column is a downscale. Fill the rest with screened stock; the article
video uses six clips and eleven site images.

**The watermark is a different shape and it moves the kickers.** thecrypto.wiki's
mark is a wide 33px wordmark; this one is a mascot with the domain under it,
159px tall at the same scale. Beat kickers derive their y from the mark's actual
bottom (`_mark_bottom`) — at the old fixed y=214 the heading printed straight
through the wordmark. `Brand.mark_scale` is 0.62 here for the same reason: a
tall lockup at a wide wordmark's width dominates the frame.

### The mark's height is charged to the picture, twice

**`mark_scale` is 0.42, down from 0.62, and `PhotoShot.LOGO_CLEAR` is 10, down
from 16.** The gaming cut shipped at the old numbers and the editor's note was
that the watermark was so big it pushed the photographs down and left an empty
band across the top — which is exactly what the arithmetic does. A photo that
*fits* the frame must clear the whole lockup, so at 159px tall the top hairline
landed at y=272 in a 1080 frame, and then the picture was **scaled down** to fit
the band that was left. Both costs come out of the same number. At 113x110 the
same shot starts at y=220 and renders larger.

Do not read this as "the mark can always shrink". It is legible at 0.42 and the
domain has to stay readable — that is the whole reason the lockup carries it. If
it needs to come down again, **set the mascot beside the domain instead of above
it**: a wide mark costs the picture nothing, which is why thecrypto.wiki has
never had this problem.

`LOGO_CLEAR` is shared, so crypto long form gains 6px too. It cannot move the
shipped vertical shorts — measured, their photographs sit ~550px down a 9:16
frame and the dodge never fires.

**That hairline is this brand's peach now, not thecrypto.wiki's gold.**
`PhotoShot` took its colour from a module constant, so every photograph in every
tinnitus video — long and short — carried a gold edge, and nothing raised. It
takes the `Brand` now, like the drawn beats always did. Anything rendered before
this is off-brand at the photo edges.

The same height difference drives the **photo-border dodge** described in
`longform.md`: a picture that fits the frame is pushed down (or slightly
scaled) so its hairline never crosses the mark, while a full-frame picture
is left alone. It reads the mark's real box rather than a constant, so this
159px lockup pushes a photograph roughly four times as far as the wordmark
does — which is exactly why it could not be a number in the source.

## Do not

**Either format:**

- **Make medical claims.** The one rule above all others - describe partial
  masking and paced breathing as things people do, never as treatment, and never
  imply a cure.
- Write copy that oversells what a bed masks without running `band_energy`.
- Promote a candidate voice to approved. `mia` and `luna` are both
  candidates.
- Mass-produce. Same cap as crypto: see `docs/long-form-strategy.md`.

**Long form only:**

- Present the app's zen albums as available - the audio files are not on disk.

**The Short only:**

- Add stock footage, a roaming watermark or any other cutting element to an
  **ASMR** short's picture. `roam` is available there and is the one exception
  worth considering, because it is a crop-resistance measure rather than a
  visual one - but the picture is deliberately calm and every extra moving
  thing fights the audio, which is the product.
- Default to driving traffic to the blog. **App install is the far better
  conversion from short-form**, and the only path here with a plausible route to
  revenue.
