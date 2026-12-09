---
name: video-tinnitus
description: Build tinnitushelp.me videos - either an article explainer as a long-form 16:9 plus its vertical Short in one run, or a sound-therapy session with a generated noise bed and breathing ring. Use when the user runs /video-tinnitus, asks for a tinnitus video, Short or Reel, wants a post from tinnitushelp.me turned into a video, or wants a masking, notched-audio or zen sound-therapy piece - "zen video" or "new session" builds the next session with no questions, picking an unused album track itself. Builds only; publishing is /publish-video. For crypto use video-crypto, for drone footage use video-drone.
---

# Tinnitus videos

**Two products that share an engine.** Ask which one before anything else:

- **Article explainer** - a long-form 16:9 and its vertical Short, built as a
  pair from one tinnitushelp.me post. The default.
- **Sound-therapy session** - a generated noise bed, a seamless picture loop and
  a breathing ring. No article, its own copy rules, and it lands on `/zen`.

**Repo:** `~/Coding/video-edit-automation`. Run Python from there with
`PYTHONPATH=.`. **Source site:** `~/Coding/tinnitus-blog`.

**No long dashes, ever:** a single `-` in every title, description, tag and
caption you write. The picture is enforced in code - see
[design.md](../../../docs/video/design.md#only-a-hyphen-goes-on-screen).

## What this channel is

Read this before the steps, because it is what the steps are in service of.
**tinnitushelp.me's subject is invisible and its audience is distressed.**
There is no photograph of a phantom sound, of gain, of habituation or of a
spike, and a meaningful share of the people watching found the video at two in
the morning because they are frightened. The job is to be the calm, honest
thing they find.

That has four consequences, and they are what separate this channel from
thecrypto.wiki rather than any difference in the run:

- **The pictures are drawn, and the subject has to be drawn too.** Measured:
  `airpods-and-tinnitus` ran 37 clips against 1 site image, and footage drifts
  to mood - somebody tired, somebody holding their head - every time.
- **The register is warm and plain.** Certainty is the harm here, where on the
  crypto channel precision is the product.
- **The sound is soft after the first second.** The body kit has no slam and
  no glitch, at 0.72 of the crypto levels, because hyperacusis is common in
  this audience. **The opener is the exception and keeps its full kit** - a
  Short nobody stays for is a Short nobody hears the soft middle of. This is
  automatic; no script passes it.
- **No ear close-ups, in either format.** Standing rule.

## Read these, in this order

| Step | Read |
| --- | --- |
| **Before anything** | `docs/video/projects/tinnitus.md` - which product, the voice roster, and the medical limits |
| **The run, every step** | **`docs/video/workflow.md`** - read it first, every run |
| Before writing a word | `docs/video/narration.md` |
| How the synthesiser behaves | `docs/video/voice.md` |
| The long form | `docs/video/longform.md` - shape, chapters, transitions, chrome |
| The Short | `docs/video/shorts.md` |
| Drawn graphics | `docs/video/beats.md` |
| Tools shared with crypto and OktAI - pick per this channel's column (calm: no slams, no held tones) | `docs/video/toolbox.md` |
| Choosing and screening footage | `docs/video/footage.md` |
| Type and layout on screen | `docs/video/design.md` |
| Music and sound | `docs/video/audio.md` - the softer body kit is automatic; **the opener keeps its slam** |
| A session's bed and loop | `docs/video/projects/tinnitus.md` |
| Both thumbnails | `docs/video/thumbnails.md` |
| Something rendered wrong | `docs/video/troubleshooting.md` |

Do not work from memory of these rules. They are edited as the engine changes,
and a remembered version is a stale one.

## Zen session: one call (the editor's instruction, 2026-11-18)

**When the editor asks for a zen video or session, ask nothing - build the
next one.** The product question is answered, there is no topic to suggest,
and every choice below is yours to make from the docs. This is the run that
made `brown-noise-478-breathing`, and it is how every session is made now:

1. **The track.** The next unused row in
   `docs/video/projects/tinnitus-sounds.md`. Pick a track that can be titled
   as a named sound people search - a noise colour or a nature sound
   (`projects/tinnitus.md`, "Lead with a named masking noise", a rule since
   2026-12-09) - and prefer a sound the channel has no hour of yet; then by
   variety: not the album or sound family of the last session. Fetch it
   from DistroKid yourself by that doc's "Fetching the next track"; ask for a file only if DistroKid cannot be reached.
2. **Measure it** (`band_energy`, the near-silent share): masking or
   comfort decides the title and the copy. The measured noise names the
   title, not the album's blurb.
3. **The exercise and guide.** The "Next" row of the E13 queue in
   `projects/tinnitus.md` ("Guides"), with its `loop` and bookend lengths.
4. **A new look** in `video_automation/tinnitus/session_looks/`, never
   reused, matched to the sound.
5. **Both scripts** from the last session's pair as the template
   (`projects/tinnitus-long/*-60min.py`, `projects/tinnitus-short/*-short.py`):
   60 minutes, `luna` bookends, `SOURCE_POST = None`, `DEMAND` from the
   search you ran for the title, the session copy rules. Run
   `tools/script_check.py` on both; check disk before the hour render.
6. **Covers and the feed check**, then render both, look at the frames, and
   hand over once: the two files, the cover, the title and description, the
   measurement and the feed check - the same block `HANDOFF-PUBLISH.md`
   carries. This is the only stop.
7. **On approval:** commit the build on `main` with the track moved to
   "Used", the queue's "Shipped" line advanced, write `HANDOFF-PUBLISH.md`,
   push. When the editor then says "upload", that is `/publish-video`.

## The run

**`workflow.md` is the procedure and it is not repeated here** - including
preflight, which is its step 3. What follows is only what is this channel's
own; restating the shared steps is how the publish sequence drifted into four
copies that disagreed with each other.

1. **Ask which product** - explainer pair, or session (a "zen" request is a
   session: follow "Zen session: one call" above and ask nothing). A session has no article,
   skips topic suggestion, and takes the session copy rules in the project doc.
   **A session fetches its own bed (2026-11-18):** pick an unused track in
   `docs/video/projects/tinnitus-sounds.md`, then download it from DistroKid
   (`distrokid.com/mymusic/`, Claude in Chrome) by the steps and the
   release table in that doc's "Fetching the next track" - the list mixes
   in the editor's music releases, and most sound albums go by another name
   there. It lands on the Desktop; measure it, build, and move the track to
   "Used" in the build's commit. Ask the editor for a file only when
   DistroKid cannot be reached.
2. **Read what worked, then suggest - do not pick.** First
   `.claude/skills/videos-performance/videos.md`, "What works, and
   what does not". Then `python3 tools/topics.py tinnitus`, crossed with
   `docs/video/demand/tinnitus.md`; every candidate shows its demand
   evidence or says "no evidence". The bridge matters most on this
   channel: our articles explain mechanisms (gain, habituation, somatic
   tinnitus) and sufferers search outcomes (sleep, spikes, "will it go
   away"). Name the outcome as the subject; promise understanding, never
   relief. A format that sells a result is closed here, however well it
   does elsewhere. An article that already has a video can be re-angled.
   Once picked, a standout gets its teardown before the script.
3. **Script both together** from the chosen article, in `mia` (the `noah`
   test ended with pair 5; sessions keep `luna`). A verdict stamp judges a
   *claim*, never an outcome or anybody's prognosis. The Short's spoken
   title question runs 10-13 words so sentence 2 - a body-check when the
   article has one - starts near 4s; its last line runs back into the
   title question; it ends on a plain sentence. The long form runs
   2:30-3:00. Sessions are exempt from all of this - **but not from
   `tools/script_check.py`**, which reads a session's `INTRO`/`OUTRO` and
   catches a relief promise or a mangled initialism in what luna says.
   Run it on both session scripts before the first render.
4. **Write the picture first** - the step that matters most here, because
   the subject cannot be photographed at all. Follow `workflow.md`, "Write
   the picture first: the visual plan": one line per sentence saying what
   the listener sees and which tool draws it, before fetching footage.
   - **Draw the mechanism:** `diagram(loop=True)` for the night loop,
     `spectrum` for the notch our own audio cuts, `audiogram`, `gauge` for
     decibels against safe exposure, `dial` for a scale. **Build a new beat
     when the library cannot draw the subject.**
   - **Show the real thing** the script names (a product, a study's page
     with `screencap` in `window="browser"` - or, when the line is about *using* the page (a search, a quote, a test), a scripted take played and recorded by the build: `screenplay.shot(take, ...)` (`footage.md`, "Our own screen"), a named musician), credited.
   - **Frame what is left:** `callout` or `spotlight` on a photo, a clip in
     a `window=`. Never two full-frame pictures in a row; at least half the
     long form drawn or framed; signature beats rest for two videos.
   - **At least one cut-out screen** (2026-11-25, from the crypto review):
     `behind`, `isolate`, `pop` or `parallax` on a real photo of the
     subject - `script_check` flags a long form without one.
   - **Do not reach for `anatomy`** unless there is a real picture where
     the parts are visible (`tmj-and-tinnitus` is the bar).
   - Clips show an *act* (headphones going in, a hand on a volume control),
     never a portrait of suffering, never an ear close-up, never a social
     feed. The disclaimer sits on this video's own subject. No `title_at=`.
   - **Keep the first 20 seconds moving** (2026-11-13): no still photo held
     under two sentences, the opener entering a word or two before its
     verdict (`enter_word=`), placed beside the subject (`centre_x=`).
   - **Explaining beats go on the dark ruled ground** (`ground="grid"`):
     the loop, the chart, bars, steps, a check list. Not all of them.
   - **Labels on a photo name what it shows** ("how loud" on a journaling
     photo); a check or instruction ("clench your jaw, turn your head") is
     a list beat with an icon per action, not leaders to a face.
   - **A pause between two thoughts is a sentence gap,** never `chunk_pad`
     inside one sentence - the splice cut the voice (`voice.md`).
5. **Check, preflight, build** - `projects/tinnitus-long/<name>.py` and
   `projects/tinnitus-short/<name>.py`, each with `SOURCE_POST` (`None` for
   a session), `DEMAND` and `COVER_STYLE`. Run `tools/script_check.py`,
   `tools/opening_check.py` and `tools/retention_check.py` before fetching
   or rendering, fix every flag, and hand their output over.
   **Covers** (`thumbnails.md`): pull the search's top covers first
   (`yt-dlp --flat-playlist "ytsearch12:<query>"`, thumbnails onto one
   sheet) and say what the 1M+ ones share; then build **two or three
   different directions** for both formats and let the editor pick. On this
   channel a cut-out person in discomfort with red rings and one huge
   extruded word won (`cutout`); the police line-up (`thumb.lineup_cover`)
   is a kept format for "which one is it?" topics; an object beside big
   words did not carry; a ranking takes the `tiers` board with the
   video's own cards. Never the same `COVER_STYLE` three videos running
   (`cover-rotation`). **The headline is one stacked block**
   (`thumb.stack_headline`, 2026-11-20): three or four short Title Case
   rows, centred, one run on a red or yellow plate, in a box that ends a gutter
   short of the picture - Diary of a CEO's format. Balance the rows (the
   widest sets the size) and check it at 320px beside the search's top
   three before handing over.
6. **Hand over, re-cut, and only then commit and hand off** - `workflow.md`
   steps 4 and 5, which now include logging the pair with
   `tools/video_log.py`.
7. **Leave the skill better - every run.** `workflow.md`, "Every run leaves
   the skill better": each note the editor gave becomes a dated rule in
   the narrowest doc, a check when it can be checked, and an entry in
   `videos-performance/changes.md` when a listener could notice it.
   Replace old rules, do not stack them. **When a note shows this skill
   itself missed something** (a step it should have taken, a tool it
   should have named), edit this file in the same commit - and the crypto
   skill too when the lesson is not tinnitus-only. **Before every hand-over,
   look at frames at each spot the editor flagged on the last re-cut** -
   the same kind of fault returns. Tell the editor what was learned and
   where it went.

## What every build draws by default

On without asking, and listed once in `docs/video/workflow.md`, "What
every article build draws by default". Read it before writing: two of its
items are the script's job - a `Section(kicker=)` on every carded section,
and a real "But" or "Actually" where a sentence turns.

## The line that outranks everything else

**Nothing here diagnoses, and nothing here promises relief.** This is a health
audience, much of it distressed, and a confident sentence about a cure does
real harm. The full statement of that rule, and what it means for a hook, is in
`docs/video/projects/tinnitus.md` - read it before writing, not after a re-cut.

Also standing: **no ear close-ups, in either format** - and **the picture has
to say the noun the narration says**, which on a channel whose subject cannot
be photographed means drawing it rather than searching harder. See step 4.
