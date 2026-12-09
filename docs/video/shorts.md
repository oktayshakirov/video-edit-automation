# Vertical engine (9:16)

Shorts, Reels and TikToks. One engine for every project - what changes per
project is the voice, the source material and the safety rules, not this.

## Shorts are SDR, unless a source is HDR

**Tinnitus, crypto, quiz and zen shorts render SDR, and stay SDR.** Decided
2026-10-20 after the Akra drone cut went HDR. HDR adds real range only when
the footage has it (an iPhone HLG clip); on SDR sources it adds brightness and
nothing else. On these it costs: white cards and captions glare at HDR
brightness, brand colours stop matching thumbnails and the site, and zen
sessions are watched at night where brighter is the opposite of the point.
Every HDR upload also risks a platform dropping the HLG tags and showing it
washed-out. `core/hdr.py` holds the machinery for the drone cuts that need it;
`finish_hdr` can convert a finished SDR short if the user ever asks to test
one. The SDR renderers refuse an HLG source rather than turn it grey.

## Seven beats transfer to 9:16 now, not two

`checklist`, `grid`, `steps`, `bars`, `logos`, `chapter` — and **`diagram`**,
added 2026-09-10. `gauge` and `callout` still raise: a horizontal scale wastes
a vertical frame and a bordered photo with margin labels has no room for the
margins. Everything else raises too, which is the honest answer — the
remaining landscape beats lay a content column beside a picture column at 1920
and have no portrait layout.

**`diagram` is the one to reach for when every recent Short has run
`grid` + `steps`** — which, on the tinnitus channel, is all of them. Its
portrait layout runs the causal chain down the frame; `loop=True` returns the
feedback arrow up an inset left channel, filleted corners and all, and the
connectors draw against the voice (`span_p`). It is the beat for a mechanism a
scroller has not seen drawn — the tinnitus night loop, a volume arms race —
and it is a different silhouette from anything else the format has.

**`logos` is the beat for named platforms.** The site owns 27 exchange brand
cards in `public/images/exchanges/`, and in portrait the beat lays them 2x2
rather than stacking four (a stacked tile is 240px tall and its wordmark stops
being readable at arm's length). A third element per item lands a tick or a
cross into the tile's corner after the names are read, so it keeps the
checklist's two-phase payoff while being a completely different silhouette.

**A judged lineup needs balanced sides.** The first cut of this short listed
Coinbase, Binance, Crypto.com and Uniswap and marked three crosses and one
tick, and the editor found it confusing — correctly: with a single tick at the
end there is nothing to say the tick means *decentralized* rather than "the
best one". Two and two, with the labels spelling out which is which, makes the
split the subject. **Check the site actually owns the logo first** — the
obvious fourth name was PancakeSwap and the site has no card for it, so the
beat raises rather than drawing a blank tile; `hyperliquid` is the site's own
second non-custodial exchange and carries real `quickFacts`.

**`chapter` is a full-screen statement, and it is the strongest way a short can
land its closing line.** It wraps to the frame and centres on both axes; in
9:16 it sets at 148px rather than the landscape 108, because 108 across 1080 is
body copy with two thirds of the frame empty around it. It burns no caption
over itself — `build` already suppresses captions on any shot with a `graphic`
— so pass the on-screen wording in the *caption* half of a `(caption, spoken)`
pair and the spoken wording in the other, and the card can be in capitals while
the voice reads a sentence.

## Stock is allowed now, and motion is the point

**This reverses "do not reach for a stock API", which this doc used to state
flatly.** The reversal was made on the mining rig short: it was built from eight
site photographs exactly as the rule required, and the editor's verdict was that
it looked boring and not engaging. Both halves of that were true and neither was
a scripting problem.

- **Eight Ken Burns pushes in a row is one move repeated eight times.** A slow
  push is a good way to make *a* still photograph feel alive and a bad way to
  build a whole piece, because the variety a viewer perceives is variety of
  *shot type*, not of subject. Two photographs of different things moving
  identically read as the same shot twice.
- **The library often has no picture of the subject.** thecrypto.wiki owns no
  photograph of a graphics card, a riser or a power connector — so a short about
  mining hardware was illustrated with a server room, a neon bitcoin and an
  abstract orb. Generic pictures are what "boring" actually meant.

So the long-form rule now applies here too: **stock supports; the site's images
and the drawn beat lead.** The failure the old rule protected against is real
and unchanged — wall-to-wall stock loops under an AI voice is the pattern both
platforms suppress — but that is an argument about *proportion*, not about
whether a clip may appear at all. Half the shots is comfortable. All of them is
the failure.

- **Open on motion. Frame one is a clip, not a still.** A Short is judged in its
  first second, so this matters more here than in long form, not less.
- **`Shot(clip=..., clip_at=...)` now works in a short.** `render_shots` has
  taken a `factory` since long form needed one and the shorts simply never
  passed one, so a clip in a short used to render as an empty checklist rather
  than raise. `crypto/build.py:_short_factory` wires it up.
- **A clip in a short carries no label.** Long form puts a big centred statement
  on a clip because it burns no captions; a short burns one on every line, so a
  label prints the same words twice. `_short_factory` forces `label=None` — the
  same rule, and the same reason, as a drawn beat carrying no captions.
- **A clip is full-bleed; a photograph is a framed card.** That contrast is
  doing real work — it is what makes the alternation read as rhythm rather than
  as inconsistency. Do not "fix" it by framing the clips.
- **Screen every candidate, and screen a clip across its length.**
  `stock.screen(path, at=)` takes a timestamp. `MAX_LUMA=48`, `MAX_SAT=50`.
  `crypto-mining-rig-hardware/854969.mp4` measures L27 on frame one and **L88 by
  second six**; a single-frame check ships it.
- **Hue is a separate judgement the numbers do not make.** `data-center.jpg`
  passes the box at L41 and is green-lit, which is the one colour that cuts
  hardest against gold.
- **A landscape clip is centre-cropped hard into 9:16** — you see roughly the
  middle third. Pick clips whose subject is centred; a wide establishing shot
  loses its subject entirely.
- Cached stock is gitignored and `assets/stock/manifest.json` is what makes a
  build reproducible. Anything pulled must land in it.

**`grid` and `steps` transfer, but only because they were given real portrait
layouts.** Scaling the landscape versions gives a 293px card and a 216px step
slot, which is why they were briefly recorded here as untransferable. What they
have instead:

- **`grid` drops to one column** up to four items, two beyond that, with larger
  type. Wide cards down the frame, which is the axis 9:16 has to spare.
- **`steps` turns its track ninety degrees.** Nodes down the left, labels to the
  right. A vertical sequence is if anything the more natural reading order, and
  a 9:16 frame has height to spare and no width at all.

**Use them to stop every list looking the same.** A short with two drawn beats
should not use `checklist` twice — the mining rig cut pairs the judged list with
a `steps` track for the fix, and they read as two different graphics rather than
as the same one repeated. `steps` is the right beat whenever the content has an
order, which a how-to usually does.

**Cut between a drawn beat and a clip; keep dissolving into a photograph.** A
clip is full-bleed and already moving, so a half-second dissolve slides the
beat's type across travelling footage and reads as a rendering fault. This is
automatic in `render_crypto_short` in both directions and only where a clip is
involved.

**Never put a site infographic in a shot.** A 9:16 crop takes its title off the
top and its last row off the bottom. `proof-of-work.jpg` is the most on-topic
file in the crypto library and is unusable for exactly this reason.

## A statement card needs a line handing off to it

A full-screen `chapter` card that arrives with nothing in front of it reads as a
title card dropped into the middle of the video. One sentence turns it into the
thing the piece has been building toward — "Always remember the golden rule."
before "Not your keys, not your coins." This is the same note the instruction
list got, and it generalises: **anything that changes the register of the video
needs a sentence saying why it is happening.**

## The picture

**Blurred-fill layout, because the site's images are small.** Most are 700-1200px
and all are landscape, so none can fill 1080x1920 without a 3x upscale. The image
is scaled to cover the frame, blurred hard and dimmed to 42% as a backdrop, with
the sharp copy laid over it. The frame is full of picture and nothing is upscaled
past `MAX_UPSCALE = 1.45`.

- **Crop toward a taller shape first** (`aspect`, default 1.15). At full width a
  landscape source occupies about a third of a 9:16 frame and the rest is blur;
  cropping in gives it half or better. How far it can crop is bounded by
  resolution, not taste — cropping narrows the source and raises the upscale, so
  `MAX_UPSCALE` wins and the aspect target yields.
- **To show a photograph whole, set `aspect` to the source's own ratio.**
  `crop_w = min(src.w, src.h * aspect)`, so when `aspect == src.w / src.h` the
  crop is a no-op and the picture is letterboxed into the blurred fill instead
  of cut into. The default 1.15 is a *crop* target, and on an already-tall
  portrait it takes the top of the head and the chest off — which is what the
  editor saw as "cropped" on the Ethereum short's opening face. **`bias` cannot
  fix this; it only slides the same-sized window.** Reach for the source ratio
  whenever the subject is a person and the shot is the one the viewer decides
  on: `FACE_ASPECT = 1670 / 2553` reads far better than a tighter crop, and the
  blur band above and below is what the layout is for.
- **Do not use a source under ~750px wide.** Below that, `MAX_UPSCALE` leaves the
  photo as a small rectangle floating in blur. `crypto-ogs/satoshi.png` (400px)
  was tried and swapped for `posts/hacker.jpg` (996px).
- **The gold hairline spans the photo, not the frame.** Drawn full width it read
  as a band the picture had failed to fill.
- Backdrop and sharp layer pan in opposite directions at different rates — that
  separation is what makes a still photograph read as a shot. Subpixel, as
  everywhere in this repo.
- **Dissolve between shots** (`XFADE = 0.45`), do not cut. The piece is one
  continuous argument; a hard cut every five seconds fights the voice.

**`ChecklistShot` is the beat that earns the format.** A list that fills in on
the voice and is then judged, ending on the one item that is ticked. It shows
the argument instead of illustrating it, which is the difference between this
and stock-footage-with-narration.

- **A drawn beat carries no captions at all.** `build.py` suppresses them for
  any shot with a `graphic`. The items *are* the type — larger, and in the
  middle of the frame — so a caption underneath restated the exact line being
  spoken at that moment: the same words twice, in two places, and neither one
  where the eye should be. The voice still speaks them and the caption times
  still drive `reveals`; only the burn goes. This is automatic, not something
  the script has to remember.
- **Two phases: options first, verdicts after.** The items appear unmarked as
  they are spoken, so for a few seconds the list is a real open question; then,
  in the pause after the last option, the marks land one at a time — cross,
  cross, cross, tick. Marking each item as it arrived answered the question
  before it had been asked and the beat had no payoff. The tick is held back to
  **1.7 steps** after the last cross: a payoff needs the beat before it to be
  longer than the beats between the things it settles.
- **`flow` is the third payload element, and it exists for narration that says
  the verdict itself.** `payload=(items, title, True)` marks each item 0.30s
  after the word that names it, instead of holding every verdict for the pause.
  Use it when the script reads "Not the graphics cards. Not the power supply."
  — there, a cross held back four seconds puts the picture behind the voice.
  Keep the two-phase default when the narration only *lists* and the marks are
  the answer. A `flow` beat needs a much shorter gap (1.2s, not 2.1s): the
  silence that used to buy room for the marks is now dead air.
- **The question goes in the sentence before the beat, never inside it.** A
  checklist times its reveals off the caption starts of its own sentence, so a
  lead-in line inside that span eats reveal zero and shunts every item one line
  late. Ask it at the end of the previous sentence and the list has something to
  be an answer to — which is also just clearer, and was a review note.
- **The pause is bought with a per-sentence `gap`.** `gap` accepts a list, one
  per sentence; a checklist sentence takes ~2.0s against the usual 0.34 and the
  verdicts land in that silence. Without it there is no room and `_mark_times`
  compresses to nothing.
- **Anchor mark times on the last option's caption `start`, never its `end`.** A
  sentence's final caption is deliberately stretched to where the next sentence
  begins, so its `end` *is* the end of the shot. The first build of this beat
  anchored there, scheduled every mark past the last frame, and drew no verdicts
  at all — a bug that is invisible unless you actually look at the frames.
- **Marks and strikes draw on over ~0.16s**, and the marks are partial polylines
  (`_partial`) rather than whole shapes appearing. At this size an instant
  strike-through reads as a rendering glitch.
- **Reveal on caption starts, not on even fractions of the shot.** `build.py`
  fills `reveals` from the sentence's own caption times. Even fractions look
  synced until you watch it, and then every item is a beat early or late. Write
  the sentence with **one caption per item** and it needs no tuning.
- **White ink for every item, struck or not**, with a 3px black stroke. Grey-on-
  dark was shipped once and was not readable on a phone — the strike-through
  already says "this does not count", so the ink does not have to say it again by
  being harder to read.
- **Draw it over a dimmed photograph, not flat black.** A flat panel in the middle
  of a photo-driven piece reads as the video having stopped. `0.30` brightness was
  tried and was indistinguishable from black; `0.5` is the working value.
- Marks are **drawn from line segments, not set as glyphs** — Futura has no ✓ or ✕
  and PIL renders both as tofu, which is invisible in review and obvious in the
  frame. The happy accident is that a path can be drawn *partially*, which is
  what makes the draw-on above possible at all.

## Every short opens by asking its own title question

**Exception, and it is about intonation rather than structure (2026-09-20).**
Kokoro reads a question mark with a rising contour, and on
`new-tinnitus-what-to-do-first-week` the editor's note was that the opener
"sounds like a question but would be better to sound as advice statement in
this case". A how-to Short whose whole proposition is *do this tonight* is
weakened by an opener that asks rather than tells. So the rule is really
**name the subject and frame the payoff in line one** - a question is the
usual way to do that and not the only one. `"Tinnitus just started. Tonight
is the part you can actually change."` names the subject in three words and
still leaves sentence two to answer. Keep the question for a Short whose
proposition is a claim being tested ("Does silence make tinnitus worse?");
reach for the statement when the piece is an instruction.

**The editor's standing instruction, from the silence pair.** A short that opens
on the first line of its argument reads as random and confusing, and the
reason is structural rather than stylistic: a Short arrives with **no title
card, no thumbnail on screen and no chapter list**. Long form gets a title
stamp around eight seconds in and a description under it; a Short viewer has
literally nothing but the first sentence.

So the first line is the question the video answers, said plainly - "Does
silence make tinnitus worse?" - over the opening face, not over a card. It
costs about two seconds and it turns the next forty into an answer somebody is
waiting for. Budget for it: the format's 40-50s window did not move.

**The closing line does not mirror this.** Open on the question; close on the
answer, never on another question - `narration.md`'s "A Short's ending loops;
it does not ask" has the retention split. Asking again at the end ("what do
you think?") is the long-form outro habit leaking into the wrong format.

## The opening hook: a redacted headline — `hook=`

**Added 2026-09-21. The first version (a static headline) was rejected the same
day as "just a headline with very ugly font and styling on a frame", which was
right.** This is the replacement. Every Short on both channels lost 13-27
points at ~5s, and the curves put the cliff before sentence 2 had finished —
so the fix has to work in the first second, work muted (most of Instagram, a
lot of TikTok), and give the viewer a reason to still be there at five.

```python
render_tinnitus_short(SENTENCES, SHOTS, out, work, ...,
                      hook="Quitting caffeine can make it [louder]")
```

The `[bracketed]` word is **hidden** — a bar of animated static in the brand's
colours, the width of the word — and **revealed on the frame the narration
says it**. **Never hide the answer to the title question** (2026-10-11): the
narration has to say the word at ~3.5-5s, so a hidden answer puts the verdict
in sentence 2. `[Hal Finney]`, `[explosion]` and `[30 seconds]` all cliffed;
`[two things]` and `[request]` held - but see "A hidden word must be worth
revealing" (2026-10-22) before hiding a placeholder like those.
`tools/opening_check.py` prints the
word next to sentence 2 (`workflow.md`, step 2). `hook_reveal_time()` finds the word in the caption timings; the
render prints a warning and falls back to `hook_until` (3.4s) if it is never
spoken. Timeline (`longform/overlay.py`, `HookOverlay`):

| time | picture | sound | the job |
|---|---|---|---|
| 0.00s | picture punches in 1.14→1.0; headline slams in with overshoot | `hook_slam` — an 808-style drop with a punch on top | pattern interrupt, in the window a swipe is decided |
| 0.3s → word | hidden word: animated static + a light sweep + a slow pulse; every ~0.8s the headline **tears** (slice glitch + RGB split, 3 frames) | `hook_glitch` blip on each tear; `hook_swell` (reverse cymbal) over the last second, cut dead on the reveal | curiosity gap — the bar's width is a clue, the answer is seconds away |
| word spoken | bar wipes off, word lands in the brand pill, small pop and shake | `hook_pop` — a glitch resolving into a two-note chime | the gap closes *at* the old 5s cliff |
| +0.9s | headline slides up and out | `hook_swish` | clears the frame for the video |

**Placement: centred.** Every line is centred and the block sits on the frame's
vertical axis, its centre at 34% of the height — clear of the watermark above,
of the platforms' right-hand button rail (from ~45% down) and of the caption
line. A soft full-width dark band behind it (not a panel, not a top gradient)
keeps it legible. (Revised the same day: the first placement was top-left and
read as a corner label.) `render_crypto_short(hook_centre_y=)` moves it
(added 2026-10-09; it was documented here and never passed through) - the
celebrities Short opens on a portrait still with both faces at 25-45% of the
height, which no crop can move, and sets 0.68.

The five sounds are their own kit in `core/sfx.py` (`hook_*`), synthesised
like everything else there and levelled so each sits within a few dB of the
voice — felt, not a sound-effects reel. Measured on the test cut: nothing
clips, the slam and pop peak around −3 to −4 dB against a −1 dB ceiling.

Type is the karaoke captions' own — Arial Black, upper case, the brand pill —
so it reads as part of the video, not a title bolted on. Nothing flashes on
frame zero: that is the frame a paused feed shows.

**Why this and not a bigger headline.** Three documented mechanisms, one per
phase: the swipe is decided in about a second and only something *happening*
stops it (pattern interrupt); an information gap the viewer can almost close is
what they will wait for (Loewenstein; the "redacted detail" hook is a named
short-form format); and a gap that closes on a sound and a pop is a small
reward exactly where the audience used to leave.

### Revised 2026-09-24: two modes, and the gap closes by three seconds

**The redaction is not the default any more, and the reason is the reveal
nobody was waiting for.** The editor's note on the neck-tension pair:
*"we are waiting just to reveal the word up"*, plus *"the karaoke captions
under it are distracting"* and *"too much happening in the beginning"*. Three
separate faults, and only one of them was the mechanism.

**1. Hide only what cannot be guessed.** Every hook this channel had shipped
redacted a *direction word* - `[up]`, `[louder]`, `[worse]` - which is the
most guessable class of word there is. Cover the bar on any of them and the
sentence fills itself in, so there was never a gap: the viewer knew the word
at half a second and then waited four more for the video to agree. The rule
now has a test, and it takes five seconds to run:

> **Cover the bar and read the line. If you can write the word in, it is not
> a hook.**

What passes: a **number**, a **count**, a **duration**, a **name**, a **body
part**, a **mechanism**. What fails: any word the sentence's own grammar
implies. `It takes [30 seconds] to find out` passes; `Your neck can turn the
ringing [up]` does not.

**2. Statement mode is the other half, and it is not a lesser hook.** A hook
written with **no brackets at all** keeps the punch-in, the slam, the band and
the type, and drops the bar, the static, the tear and the swell
(`HookOverlay.redacted` is set from the text). Use it whenever the surprise is
the *proposition* rather than a token inside it - which is most of the time on
both channels. The stake is still on frame zero and still readable muted; the
piece simply does not pretend to a gap it has not got. It clears at
`SLAM + statement_hold` (2.2s) instead of waiting for a word.

**Pick the mode before writing sentence 2**, because the two want different
second sentences: redacted mode needs the token *said*, statement mode is free
to go straight to the partial answer.

**3. The gap closes by ~3s, not at 5.** `hook_reveal_time`'s `latest` is
**4.2s** (was 7.0) and the fallback is **3.0s** (was 3.4). The old target was
"land the reveal on the 5s cliff"; what that produced was an opener whose
whole first act is a holding pattern. Three seconds is long enough to make a
promise and short enough that the video is still moving. **Put the token in
the first few words of sentence 2**, not at its end - on the neck-tension cut
it sat five words in and landed at 5.3s.

`[30 seconds]` matches a caption reading "thirty": `_NUMBER_WORDS` in
`crypto/build.py` maps the common figures both ways, because a silent match
failure reveals on the fallback and is invisible until you watch the render.

**4. The captions stand down while the hook is up.**
`render_crypto_short(..., hook_mutes_captions=True)`, the default. The hook
block and the karaoke line are independent layers and both ran from frame
zero, so a Short opened with two blocks of type saying the same sentence - one
at 34% of the height, one at 70% - over the watermark, the static bar and its
tears. **The long form's opener reads cleaner for exactly one reason: it burns
no captions, so the hook has the frame to itself.** The voice is already
saying the line the hook is showing.

**The mute ends on a sentence boundary, and that is the whole rule.** The
first version dropped sprites whose own `start` fell under the hook - and with
karaoke every *word* is a sprite, so a sentence that began under the hook came
back for its last second: the viewer read the tail of a line whose beginning
they never saw, which looks like a bug rather than a choice. Captions now
resume at **the first sentence that starts after the hook has gone**
(`sentence_spans`), so every burned line is seen whole. The outro takes the
same boundary: it attaches to the last *sentence*, not to its final caption
chunk, or a closing line long enough to split would burn its first half under
the card.

**5. One tear, not four.** The glitch fired every ~0.8s, so a late reveal drew
four of them with a blip on each. One tear reads as the bar being unstable;
four read as the render being broken. Statement mode draws none, and carries
two sound cues instead of five.

**How to judge it:** the two modes are separate cohorts in the E1 ledger. A
statement-mode win and a redacted-mode loss average into "no effect", which is
the one result that would teach us nothing.

### The outro is the opener's twin — `outro=`, added 2026-09-24

> **Retired for Shorts on 2026-11-06** - see "No outro card on a Short"
> below. `outro=` still works and is kept for the record; `script_check`
> flags it on a crypto or tinnitus Short.

**A Short used to close on a `chapter` card and open on the hook, and they
were drawn by two different videos.** `ChapterCard` is the long form's chapter
slate: a hairline rule over a flat brand panel, set in the body face, with no
motion and no sound. Against an opener built from Arial Black, a dark band, a
brand pill and a slam, the editor's verdict on the closing card was **"very old
and ugly"** — and the first and last thing a viewer sees are the two frames
that decide whether the piece reads as made or as generated.

```python
render_tinnitus_short(..., hook="It takes [30 seconds] to find out",
                      outro="Your neck is not the cause. It might be the [volume].")
```

It is the **same `HookOverlay`**, which is the point — one type system, one
band, one pill, one slam, top and tail:

- **It rides over footage, not a panel.** The last sentence keeps its clip, so
  the video ends on a moving picture with the statement over it. A flat card is
  a full stop; this is the piece still running as it says its last line.
- **`leave=False`: it never slides off.** The closing statement holds to the
  final frame. A Short that ends on an empty frame cannot loop into its own
  first frame, which is the whole retention argument behind the cold close
  (`narration.md`, "A Short's ending loops; it does not ask").
- **`[brackets]` put the pill on the payoff word**, and the reveal is timed to
  the frame the voice says it — searched inside the outro's own span, so an
  earlier mention of the same word cannot steal the cue. A fixed delay was
  tried first and drifts half a second either way.
- **The captions mute under it**, same rule as the hook: the card *is* the
  closing line, so burning it underneath is the duplication the opener
  already dropped.
- **No punch-in and no swish.** Both belong to an arrival; the outro is
  already there.

Written with no brackets it is a plain statement in the same type — the
outro's version of statement mode.

**The card still has its uses in long form**, where a chapter slate is a
chapter slate. This replaces it only as a Short's closing statement.

**How to write it** — the hook, sentence 1 and sentence 2 are one unit:

- **Sentence 1 (voice)** is the title question, unchanged.
- **The hook (screen)** is a 5-9 word *statement* of the surprising answer
  with its key word hidden. Not the title again.
- **Sentence 2 (voice)** is the partial answer from `narration.md`, and it
  **must say the hidden word**, ideally 3.5-5s in. That spoken word is the
  reveal cue — it is what makes the gap close on the beat.

| title question (voice) | hook (screen) | sentence 2 must contain |
|---|---|---|
| Does caffeine make tinnitus worse? | Quitting caffeine can make it `[louder]` | "...make the ringing *louder*..." |
| What's hidden in Bitcoin's first block? | Satoshi hid a `[newspaper headline]` inside Bitcoin | "A line from a *newspaper*..." |
| Do noise-canceling headphones help? | In a silent room they can make it `[worse]` | "...in total silence they make it *worse*." |

- **Hide one word or a two-word phrase** — the one that is the surprise. Hiding
  a filler word ("it", "the") makes the gap meaningless.
- **Guessable, not obvious.** If every viewer knows the word, there is no gap;
  if nobody could, there is no pull.
- **It must be true, and the video must pay it off.** A hidden word the video
  never earns is clickbait. **On tinnitus, never hide a promise** — no
  `[cure]`, `[relief]`, `[stop it]`.
- **Pick an opening clip whose subject is not at 30-40% of the height.** The
  headline is centred there, and a close-up's eyes usually are too — the
  caffeine test cut lost the woman's eyes behind it. Use a clip whose subject
  sits lower (hands, an object, a figure in a room), or shift the crop with
  `clip_ay`, or the hook with `centre_y`.

**This is an experiment (E1 in the `videos-performance` ledger).**
Judged on the ~5s drop and the half-gone second against the pre-hook cohort.
If hooked Shorts still lose 13+ points at 5s, the cliff is about something
else and this section should say so.

## Cast a Short from close and medium shots — a wide becomes background

**The rule above says to crop onto the subject; this one says some clips have
no crop that works.** A 9:16 cut keeps about **32% of a landscape source's
width**, so a wide shot whose subject occupies a third of the frame arrives as
a frame of wall. The neck-tension Short's first cut opened on three of them
and the editor's note was that the opening clips are irrelevant and "cropping
the main part and showing the empty part" — a silhouette in the bottom corner
with four seconds of lit wall beside it, and a top-down keyboard whose hands
sat outside the crop. Every one had been approved on a landscape contact sheet
with the crop band drawn on it, which shows *where* the band lands and not how
little is inside it.

**Preview the actual 9:16 crop before writing the shot**, not the landscape
frame with a rectangle on it: take the frame, crop `h*9/16` at the shot's
`clip_ax`, scale it to a phone-sized tile and look at that. Six of eight
candidates failed this check on the re-cut and none of the failures was
visible on the landscape sheet.

**So prefer a close or a medium shot** — hands filling the frame, a person
from the chest up, an object — and treat a wide as a long-form picture. The
one exception is a wide whose subject is *centred and lit*, like a figure
walking under a street lamp, where the middle third is the whole composition.

**Only the first shot has to clear the hook band.** The hook leaves by ~4s, so
shot one needs its subject away from 34% of the height and nothing after it
does. That is a much smaller constraint than it looks, and it is the reason
the opening slot should be the tightest shot in the cut rather than the most
atmospheric.

## Choosing the opener

**The editor's preference, 2026-10-24: `Search` over the redacted hook**
whenever the title is something people type - "it's cleaner and easier to
understand". The Beethoven Short shipped with the long form's `Search` in
place of its first cut's `[not silence]` hook. Reach for the redacted hook
only with a real punchline, and **preferably a single hidden word**: two
words read as confusing. When a run has to be two or more words, it is drawn
as **one box** - one static bar, then one pill (`HookOverlay`, fixed the same
day; before it, every word got its own box). The outro's `[...]` follows the
same rule. This overrides "default" in the table below.

**Five variants, one per shape of topic** (`longform/openers.py`), plus the
redacted hook (`hook=`) which stays the default and the control. They share
the hook's language - Arial Black upper case, the brand pill, the camera
punch-in, the `hook_*` kit - so the channel still reads as one thing while
the first two seconds differ. Added 2026-09-24, after the editor asked for
variety so every video does not open identically.

```python
from video_automation.longform.openers import Counter, Stamp, Split, Search, Flash

render_tinnitus_short(SENTENCES, SHOTS, out, work, ...,
                      opener=Stamp("Silence is the best thing for your ears",
                                   "MYTH", at_word="myth"))
```

| opener | pick it when | lands on |
| --- | --- | --- |
| `hook="... [word] ..."` | a real punchline in one word - `Search` first when the title is a search (2026-10-24) | the hidden word being spoken |
| `Counter(final, caption)` | the payoff **is** a number or a scale | the figure, spinning then slamming to a stop |
| `Stamp(quote, verdict)` | the topic is a **belief** to overturn or confirm | the verdict stamping across, below the quote |
| `Split(left, right, question)` | a **comparison** | nothing, unless `winner=` - the question stays open |
| `Search(query)` | the title already **is** what someone types | the last keystroke; no answer is shown |
| `Flash(image, line)` | the payoff is a striking **picture** later in the cut | the rewind, then the line |

**`at_word=` is how a beat lands on the voice**, exactly as the redacted hook
reveals on its own word: the renderer finds when that word is spoken and puts
the landing on that frame. Write sentence 2 so the word is said at ~3.5-5s.
Without it the beat falls back to 2.6s and the render prints a warning.

Rules that apply to all of them:

- **Rotate.** Read the last three scripts on that channel before choosing; the
  same opener three videos running is the template look this exists to avoid.
  The beat-silhouette rule, applied to the first two seconds.
- **The opener is not the title.** It states the stake, the number, the belief
  or the question - never the video's own title reworded.
- **It must be true and the video must pay it off.** A number that is not in
  the article, a verdict the cut never argues, a flash of a picture that never
  returns: all the same fault as a hidden word that is never revealed.
- **A `Search` query that asks ends on a question mark, automatically**
  (2026-10-27). The editor's note: the bar typed "did beethoven have
  tinnitus" and "how to manage a tinnitus spike" with no mark. A query
  opening on a question word (how, what, why, does, did, can, is...) gets
  `?` from `Search.as_question`, typed as the last keystroke. Write the
  query plainly; do not add the mark by hand and do not strip it.
- **`Search` shows the question only.** No autocomplete answer, no result - the
  editor's call, 2026-09-24, and it is the "complete answer in sentence 2"
  mistake in picture form: answer it on screen at 2s and the viewer has what
  they came for.
- **`Split` does not answer itself.** Leave `winner` unset unless the
  narration names a winner in the opening seconds; the comparison is the open
  loop.
- **On tinnitus, a `Stamp` verdict is about a claim, never an outcome.**
  "MYTH" over "silence is best" is a claim. "TRUE" over "it never goes away"
  is a prognosis, and this channel does not give those. Verdict colour is
  automatic from the word (`NEGATIVE` / `POSITIVE` in `openers.py`), with
  `tone=` to override.
- **`Flash` is the expensive one.** It spends a second of the first two on a
  picture the viewer cannot read yet, so use it only when that picture is
  striking on its own, and pass a real asset - a site image, a rendered beat,
  a frame from the footage.
  **And only when the payoff stays withheld.** Its chip says "LATER IN THIS
  VIDEO", so a narration that names the flashed thing in sentence two spoils
  the tease five seconds in - the editor's note on `celebrities-with-tinnitus`
  (2026-10-09), which flashed Kirk and Spock and then said "Kirk and Spock got
  theirs on the same day". If the picture *is* the subject being named up
  front, it is not a `Flash`; reach for `Search` or the hook.

Tag which opener a video used when it is published, so the fortnightly review
can compare them rather than lumping them together (`videos-performance`).

## A vertical cut must be cropped onto its subject

**`Shot(clip_ax=, clip_ay=)`**, fractions of the leftover cover-crop slack
exactly like `render_thumb`'s `crop_at`. 0.5 is centred and is what every clip
did before this existed, so nothing that does not set one changed.

It exists because a **16:9 source into a 9:16 frame keeps about 32% of the
width**, and `VideoShot._prepare` took that slice from the middle with a hard
`// 2`. The editor's note on the silence short was the whole problem in one
line: "if there is a person we dont see it, if there is object we dont see
it". Its closing shot was a man standing at 0.80 of the source frame, so the
video ended on a brick wall and a plant with his shoulder clipped at the edge.

**The workflow is one contact sheet.** Pull a frame from every clip in the
cut, draw the centred crop band on it (31.6% of the width at the default
zoom) and decile ticks along the bottom, and read the subject's position off
the ticks. Then `ax = (cx * 3617 - 572) / 2474` for a 1920-wide source at the
default 1.06 zoom, or just sweep two values and look. It is inert in 16:9,
where a landscape source throws away almost nothing - **this is a shorts
problem, and every short should be checked for it.**

## A long `Stamp` quote pushes its verdict off a 9:16 frame (2026-11-11)

The logan-paul Short's quote, "A really fun game that makes you money",
wrapped to four lines, and at `centre_y=0.80` the NEVER FINISHED stamp
under it fell below the frame's bottom edge - the opener's whole point
missing, with no warning from the build. The block is about
`78 * 1.22 * lines + 240` px tall around `centre_y`: **four lines need
`centre_y` at 0.68 or higher; 0.80 only fits one or two.** Check the frame
at the `at_word` time, not just the first frame.

## A still with a wide wordmark needs margin in 9:16 (2026-11-11)

CryptoZoo's square egg-and-wordmark still, at `aspect=1.0`, filled the
frame's width, and the 1.12 Ken Burns zoom pushed the tracked letters of
CRYPTOZOO off both edges. Padded onto a black square 1.3x its size
(`_hero_pad()` in `projects/crypto-short/logan-paul.py`) with
`zoom=1.05`, the word stays whole. Any still whose lettering runs edge to
edge gets the same margin.

## Do not open two shots in a row on the same clip

The silence short's opening question and the line after it were both on
`tired-woman-hands-on-face/4867379`, because the question was added in front
of an existing opener and the obvious thing to do with a new first shot is
give it the picture that was already there. Six seconds on one face, and the
second shot landed mid-yawn. A Short's first two shots are the two the viewer
actually decides on: **give the question the face and the line after it the
room.** The same clip may come back later at a different `clip_at`; it may not
run twice consecutively.

## Check the 9:16 crop of every clip, not just its brightness

Two shots in the myths short's first pass were cropped onto the wrong thing —
the closing portrait landed on the subject's hair because the clip's first
seconds have her head down, and the meditation clip showed an empty brick
wall because the man stands at ~0.8 of a landscape frame. Both are the rule
this doc already carries ("a vertical cut must be cropped onto its
subject"), and both were missed because the *clip* had been approved on a
landscape contact sheet.

**A landscape source loses about 68% of its width in 9:16, so approving a
clip is not approving a shot.** `clip_ax` places the crop and `clip_at`
picks the moment; both have to be set per slot, and the only way to check is
to pull frames from the rendered file.

Everything `longform.md` now records about clip casting is true in
9:16 and some of it is worse: **no clip more than twice, never twice inside a
minute, nothing held past about eight seconds, and adjacent Pexels ids are
the same shoot.** The myths short's first cut opened on the same over-used
studio clip the long form opened on and then used it again two shots later —
so the note the editor gave on the long form landed on both files at once.

**When the pair is built from one post, deliberately share the opening
face.** The myths short opens on the same low-key portrait the long form
opens on, which is the same argument the shared thumbnail already makes: a
viewer who sees both should recognise the second one.

## Per-word karaoke captions, on by default

**`karaoke=True` is the default on both `render_crypto_short` and
`render_tinnitus_short`.** The word being spoken is lit in `brand.primary` at a
slight scale while the rest of the phrase stays white - what every short-form
platform's own auto-captions do, and what the editor asked for ("a lot of tiktok
videos do this"). Asked for on the tinnitus channel first and shipped there as
the default; flipped on for crypto 2026-08-27 after the drone stack-vs-cuts A/B,
same instinct - give the viewer more to track on screen. Pass `karaoke=False` to
opt out on a specific short.

**The burned line wraps at `SHORT_CAPTION_MAX_W` (782px), 15% under the
920 it used to share with the long form** (2026-10-24, both channels, the
ASMR intros too). On TikTok the Beethoven Short's caption ran under the
right-hand button rail - "WHAT" behind the comment icon. Measured on that
line: the right edge moved from 989px to 909px, and the sentence took one
more row. `CAPTION_MAX_W` stays 920 for the long form's callouts.

`core.vertical.render_caption_karaoke` draws one frame per word and
`crypto/build._karaoke_sprites` emits one sprite per word.

**Five things are load-bearing, all found by building it:**

- **The layout is measured once at the base size and never re-flowed.** The
  active word is drawn larger *about its own centre, inside the advance the base
  font reserved for it*, so no other word moves. Re-measuring the line with one
  word enlarged makes the sentence twitch sideways on every syllable, which is
  much worse than no highlight at all.
- **`grow` is 1.08, not 1.14.** The enlarged word overhangs its box by half the
  difference each side, and at 1.14 - tried first - a long word visibly touched
  its neighbours, because the inter-word gap at caption size is a single space.
  The colour carries most of the "this word is live" signal; the scale only
  keeps the highlight from reading as flat.
- **1.08 is not always small enough, and repositioning cannot fix it.** "Do
  noise-canceling **headphones** actually help tinnitus?" shipped with
  `headphones` fused to both neighbours - measured, its `grow`'d width
  overhangs 13px a side against a 9px space at size 46, so even perfect
  centring already eats the whole gap, and the 4px stroke on every glyph
  closes what little was left. Sliding the oversized glyph run left or right
  only moves the overhang from one side to the other; it cannot remove it,
  because the glyph itself is not shrinking. The fix shrinks the *enlarged*
  font for that one word, one point at a time, until its stroked width fits
  inside `adv + (space - 2*stroke)` - so a long highlighted word still pops,
  just not at the full 1.08 - and a short one keeps the full growth
  untouched. Check any highlighted word over ~8 characters on a fresh script;
  this is cheapest to catch on the render, not by eye in the editor.
- **`CaptionSprite` needed per-sprite `fade_in`/`fade_out`.** Every sprite used
  to run the same 0.13s scale-and-fade entrance, which on a per-word caption
  re-fires every syllable and cross-dissolves the phrase against a
  near-identical copy of itself - a soft flicker that reads as a broken render.
  Only a caption's first word frame animates in and only its last animates out;
  the ones between hard-cut.
- **Word timings are apportioned, not aligned.** `_word_spans` splits a
  caption's span by `len(word) + 1`. The chunk boundaries either side are real
  DTW timestamps and a chunk is three to six words, so drift stays under a
  syllable. Aligning per word would mean synthesising every word of the script
  alone as a timing reference.
- **Use `Caption.speech_end`, never `Caption.end`, as the stop point.** This is
  the one that shipped broken - see below.

**It shipped with a real, visible lag on every word.** The first cut tried to
recover "where the voice stops" by scanning forward for the next caption's
`start` - but `.end` had already been stretched to exactly that value by the
hold-until-next rule, so the scan was circular and every word lit late, worst on
a short sentence with a long trailing gap. `speech_end` is set once in
`Caption.__post_init__`, before the stretch loop runs, and is the only way to
get the pre-stretch boundary back. **Read this before touching
`_karaoke_sprites` again.**

**Confirmed fixed on the tinnitus channel's fifth myths cut** - checked against
the actual audio with a `silencedetect` pass on the mixdown rather than by
eyeballing frames.

Captions carrying an emoji keep the single-PNG treatment, because
`add_caption_emoji` re-centres the whole line around the glyph, which the
per-word layout does not model.

**Which means an emoji silently switches karaoke off for that line, and a viewer
reads that as the effect breaking.** The editor caught it by timestamp on the
Ethereum short — the highlight ran for seven seconds, stopped dead on the one
caption carrying a 🏢, and came back afterwards. It is not a bug; it is the
trade, and it was never written down as one.

**Karaoke wins. Default to no emoji on a short that has it on** (settled 2026-09-06). Two glyphs are
decoration; a highlight that stops mid-video is a fault the viewer notices. If a
line genuinely needs the glyph, put it on the **last** caption of the piece,
where the break has nothing after it to be inconsistent with — and never on a
line in the first fifteen seconds.

## Box karaoke is the default: a coloured box instead of a coloured word

Trialled on the drone channel first (`berlin-column-believe-in-you`, 2026-09-16
— see `projects/drone-short.md`), then ported here the same day so both
channels can reach for it: `render_crypto_short(..., karaoke_box=True,
karaoke_upper=True)` (and `render_tinnitus_short`, which forwards both
straight through). **On by default since 2026-09-21** — the editor's call, for
every short with karaoke text on all three channels (crypto, tinnitus, drone).
Every script approved before that date pins `karaoke_box=False,
karaoke_upper=False` so a re-render of a locked cut does not change style.

**Both flags off is still a live style, not just a compatibility pin** — on the
drone quote shorts the user picks between them per cut, since the pill is loud
and a reflective quote often wants the tinted word and the serif italic instead.
`projects/drone-short.md` carries that call; the same toggles work here if a
crypto or tinnitus short ever wants the quieter look.

Instead of colouring the active word's ink, a rounded rectangle in `brand.primary`
is drawn behind it and the word itself stays white-on-black-stroke like every
other word — the auto-caption look several TikTok templates use. `karaoke_upper`
uppercases the whole line to match; the two are meant to travel together, not
as independent toggles. `karaoke_box` also switches the caption font from
`FONT_CAPTION` (Futura) to `FONT_KARAOKE_BOX` (Arial Black) for **every**
caption in the short — including the ones that fall through to the plain-PNG
path (a one-word caption, an emoji line) — because a short with Futura on one
caption and Arial Black on the rest reads as two different videos cut
together, not a deliberate choice.

See `core.vertical.render_caption_karaoke`'s `box=`/`upper=` for
the mechanics, including two things that are not obvious from a still-PNG
review: the box sits on a separate layer behind the text, so a neighbour's own
glyphs always draw on top of it and are never hidden outright — but a pill
wide enough to *reach* the neighbour still reads as overlapping it, which is
what shipped once on drone's "STAND" and is a padding problem, not a layering
one. `box_pad`'s x is clamped to the real blank gap between two words'
*stroked* ink (every word's own stroke halo already eats into the plain
`space`), and `box=True` skips `grow` entirely, since enlarging the hot word
on top of the pill only spent more of that same tight gap.

**This is unrelated to `single_line=True`**, the other flag that shipped
alongside it. That one forces the whole karaoke'd line onto one row by
shrinking the font instead of wrapping — built for the drone channel's
stacked layout, where a second line overflows the black band between the
tiles. Crypto and tinnitus captions burn over full-bleed footage with no such
band, so wrapping to two lines is still the right, already-approved behaviour
here; `single_line` defaults off and neither channel's build code sets it.

## A caption clears during the between-sentence pause

**A short caption goes up with its first word and comes down just after the
voice stops** — `voiceover.caption_window`, `CAPTION_GRACE = 0.15`. It is no
longer held across the scripted `gap` to the next sentence the way
`build_narration_aligned` stretches `Caption.end` for long form. On a phone a
held line sitting through a second of silence — worse, a karaoke word left lit
with nothing being said — reads as a stuck caption, not as a beat. This is what
every platform's own auto-captions do. Music laid over the render by hand fills
that silence, so the cleared frame is not dead air.

**The boundary itself is now pinned to the voice, not to the DTW estimate.**
`_pad_pause` returns where speech actually stops and resumes around each
internal sentence break; `build_narration_aligned` ends the last chunk there
and starts the next one there. Kokoro's own between-sentence pause is often
already longer than the scripted gap, and DTW smears that silence across the
boundary — which used to start the next caption (and its karaoke highlight)
half a second early, right after a break. This was the drone Berlin stack's
"karaoke doesn't match after the short break". The fix is in the shared
builder, so it covers the crypto and tinnitus shorts too. It also tightens
long form, where the next sentence's caption no longer appears during the
outgoing one's trailing silence — display stays continuous there because long
form does not use `caption_window`.

## A short's `Shot` list has no `None` holds — that is longform-only

The long-form `lay_out` treats `None` in the shots list as "keep the previous
shot running", which is how a section holds one picture across several
sentences. The short's own `plan_shots` (`crypto/shots.py`) has no such
branch — it zips shots against sentence spans one-to-one and a `None` raises
`AttributeError: 'NoneType' object has no attribute 'start'`. Copying a
longform section's shot list into a short and swapping in `None` for a hold
is the mistake this caught: **every sentence in a short needs its own `Shot`
instance**, even if it is the same clip file at a different `clip_at` — that
reads as a continuation on screen without being one in the code.

## A `backdrop=` on a vertical beat is dimmed to 0.5, and that is not enough

**`ChecklistShot` multiplies its backdrop by 0.5**, so a site photo at L172
(`young-tinnitus.jpg`, and most of this library) still arrives at **L86**
behind peach type — a pale, blurry wall filling a 9:16 frame, brighter than
anything else in the cut. It shipped into the myths short's first pass and
was obvious the moment the frames were looked at.

This is the long skill's "a blurred backdrop does not rescue a bright
picture, it spreads it" rule, in the one place that rule was not yet written
down. **On this site, default to no backdrop at all** — the drawn beats are
designed against `tinnitus-plum`, and a flat brand panel is what makes the
type pop. A backdrop is only worth it for a source already near L25, which on
this library means a stock clip's frame rather than a site photo.

Note the asymmetry with long form: there the same file goes in `picture=`,
the beat's own column, where it is a *downscale* at 660px and reads as a
deliberate inset. `backdrop=` and `picture=` are not interchangeable.

## `ImageOverlay` — a still over the footage, for the space 9:16 has spare

**Built for the proof-of-stake short.** The note was that the opening shot has
empty space above the footage and the site's own architecture diagram should
sit in it — "just overlay it". Nothing in this format could do that: a shot is
either a photograph *or* a clip *or* a drawn beat, and the only thing that had
ever composited over a finished frame was the subscribe sting.

`longform.overlay.ImageOverlay` is that sting's sibling, and
`render_crypto_short(..., overlays=[...])` now passes them through. Same
protocol — anything with `.draw(pic, t)`.

```python
from video_automation.core.frame import VERTICAL
w = int(VERTICAL.w * 0.86)
overlays = [ImageOverlay(DIAGRAM, 3.0, 7.8, frame=VERTICAL, scale=0.86,
                         at=((VERTICAL.w - w) // 2, 380))]
```

Three things it settled:

- **Opaque, not screen-blended**, which is the opposite of `ClipOverlay` and
  deliberately so. A screen blend leaves *pure black* transparent, which is
  perfect for a glowing button — but a diagram's ground is a dark **grey**, so
  screen-blending one lifts the footage under it everywhere and prints a
  washed rectangle. An opaque panel with the brand hairline reads as an inset.
- **Place it by hand in 9:16.** The class default sits a panel at 0.16 of frame
  height, which collides with the watermark at y=268. y=380 clears the mark,
  sits above the photo band, and leaves the caption line at ~0.80 alone.
- **The window is in absolute seconds**, so it is set before the narration is
  measured. Give it a generous span around the shot it belongs to and check the
  render, rather than trying to predict the boundary to a tenth.

This is the 9:16 answer to the long form's "an infographic is banned from a Ken
Burns shot, not from the video". Landscape shows the diagram as a fitted slide;
vertical lays it over moving footage and keeps both.

## `CaptionSprite` takes per-sprite `fade_in`/`fade_out`

**`CaptionSprite` now takes per-sprite `fade_in`/`fade_out`.** Defaults are
unchanged, so nothing shipped moves. It exists for per-word karaoke captions,
where the shared 0.13s entrance would re-fire on every syllable and
cross-dissolve the phrase against a near-identical copy of itself.

## A drawn beat in a short needs a hinge sentence in front of it, exactly like the long form

**The caffeine short listed its `grid` cards with no lead-in and the editor's
note was that it "starts listing the 4 bullet points without good transition
... Make sure we have good flow always before listing those things like we do
in the long."** The long form's "say the point, then show the graphic" rule
(`longform.md`) applies here in full - a short is not exempt because it is
short.

**The hinge cannot ride inside the beat's own sentence.** `crypto/build.py`
fills `reveals` from the *first N* caption starts of the beat sentence
(`n = len(payload[0])`), so a hinge chunk prepended to a 4-item `grid`
sentence takes reveal 0 and shunts every card one caption late - the same
"eats reveal zero" failure `checklist` has. So the hinge gets **its own
sentence and its own `Shot`**, sitting immediately before the beat:
"And caffeine is rarely the only thing pushing it. It stacks with everything
else." then the grid.

A trailing *reaction* chunk is still fine (it claims no reveal slot); only a
leading hinge is the problem. When the sentence before the beat already does
the setup work ("If you want to test it, do this." before a `steps`), no
extra sentence is needed - check whether the flow is there before adding one.

## `diagram` and `gauge` transfer to 9:16; `callout` is landscape-first

Added with the three new beats (see `beats.md`), and screened in portrait
rather than assumed:

- **`diagram` is the strongest of the three here.** The chain turns ninety
  degrees and runs down the frame, which is the axis 9:16 has to spare - the
  same argument `steps` makes for its own track. Boxes stay the size their
  content needs and the *gaps* stretch to fill the height, because at the
  landscape gap a three-node chain ended a third of the way up the frame with
  nothing under it, and a drawn beat burns no caption there to fill it.
  `loop=True` works in portrait: the boxes inset from the left and the return
  arrow runs down that channel, filleted corners and all. The connectors draw
  against the voice (`span_p`), same as landscape.
- **`gauge` works but is landscape-first.** A horizontal scale in a vertical
  frame is the wrong way round by nature and leaves the lower third empty; it
  is legible and on-brand, and the track thickens to 46px because 34 across
  1080 reads as a hairline. Use it in a short when the *limit* is the whole
  point of the section, not as a general-purpose figure.

  **This used to end "- `stat` is still the better vertical beat for a number
  that stands alone", and that was wrong about this engine** (caught on the
  `first-bitcoin-transaction` pair, 2026-10-02). `stat` has **no portrait
  layout at all**: `crypto/build.py` refuses it by name, along with `quote`
  and `compare`, because all three lay a content column beside a picture
  column at 1920. A Short that wants one number on screen uses **`chapter`** -
  a full-screen statement, which is the vertical treatment for a figure that
  stands alone ("TEN COINS. BLOCK 170."). The failure is loud rather than
  silent, so it costs a render and not a cut; it is written down here because
  it cost one anyway.
- **`dial` is the one that prefers portrait** (added 2026-09-13, see
  `beats.md`). A radial scale is as tall as it is wide, so where `gauge`
  wastes a 9:16 frame this one fills it, with the readout sitting under the
  hub and the burned caption clearing it below. It is also the beat to reach
  for when a Short's subject is an instrument or a graduated scale - which is
  a thing a Short otherwise has no way to show at all, since the alternative
  is a stock clip of somebody looking worried.
- **`callout` is landscape only in practice.** In 9:16 there is no width for
  side gutters, so the labels fall back to a column below the image and the
  beat loses the clean side rails that are the whole point of the rebuild.
  It renders, but the answer to "explain this picture" in a short is still
  `ImageOverlay` over moving footage - see that section. Reach for `callout`
  in the long form and let the short use the same photograph differently,
  exactly as the pair already shares its opening face.

The rule the vertical format already had applies unchanged: **two drawn beats
in one short must not share a silhouette.** With twelve shapes now there is no
excuse for a second `checklist`.

## `chart` transfers to 9:16, with a fixed plot box (2026-09-27)

**The first of the five full-width beats (`beats.md`, 2026-09-25) to be asked
for in a Short**, and it needed one change before it could be whitelisted in
`crypto/build.py`.

The landscape geometry fills the band the heading leaves: `y1 = h - 0.16h`,
`y0 = top + 40`. In 16:9 that is a plot box wider than it is tall, which is
the shape a trajectory wants. In 9:16 the same code gives roughly **1080 wide
by 1300 tall**, and the series stops reading as itself — the climb becomes a
near-vertical wall and the decay becomes a cliff. That is not a cosmetic
problem: `chart`'s whole contract is that it makes a claim about *behaviour*
rather than magnitude, and a box that steep changes the behaviour it shows.

So in portrait the box is pinned to **0.66 of its own width** and centred in
whatever the heading leaves. The shape is then the same shape the long form
draws, which is what lets a pair use the same series in both cuts and make one
claim rather than two. The slack goes above and below, where a drawn beat
burns no caption anyway.

**Landscape is untouched** — the branch is guarded on `fr.h > fr.w`, so every
shipped 16:9 render is byte-identical.

Two things that needed no work: `item_count` already returns 1 or 2 for a
`chart` depending on whether a `marker` was given, so the reveal sizing was
correct as soon as it was routed; and the marker's note already flips to the
left of the dot past `0.62` of the width, which is what stops it running off a
1080px frame.

**`timeline`, `map`, `anatomy` and `spectrum` are still landscape-only.** None
has been asked for in a Short. Do not whitelist one until it is, and until its
portrait layout has been looked at on a rendered frame — `chart` looked fine
in the abstract and was wrong by 1.5:1 on the frame.

## Captions never run under an opener (2026-10-02)

**The editor's standing rule, and it replaces the split decision recorded
below.** On `tinnitus-in-musicians` the Short ran a `Stamp` opener with
`hook_mutes_captions=False` - which is what the 2026-09-27 note told it to do
- and the verdict was that the karaoke captions must not be on screen while an
opener is up, on this Short or any other. **The burned line starts at the
first sentence after the opener has gone, always, whichever opener it is.**

So every Short passes `hook_mutes_captions=True` (the default), including the
ones with a `Counter`, `Stamp`, `Split`, `Search` or `Flash` opener, and the
outro card keeps its own mute as before.

The reasoning that argued the other way is still true as far as it goes and is
kept below, because it names a real cost: with a 3.3s opener the first burned
caption can arrive at 7s, which is most of a Short's decision window with no
type on the lower third. **That cost is accepted.** The opener is itself large
type carrying the stake, so the frame is not bare - what it is not carrying is
two blocks of type at once, which is the whole point of the rule.

### A segment that explains itself needs no captions (2026-10-02)

**The other half of the same instruction, and it generalises past the
opener.** The editor's note on `tinnitus-in-musicians`: list the musicians the
way the long form does, with the band on the card, and no karaoke captions
over that part - "we dont have to always show captions in the shorts, the
exception is when we have a special segment which is self explanatory".

A **drawn beat already does this** and has since the format was built
(`build.py` suppresses captions on any shot with a `graphic`), which is the
cheapest way to honour the rule: if a stretch of a Short would read better
without a burned line, the question to ask is usually *should this be a beat*
rather than *should I switch the captions off*. Three cards reading
"Pete Townshend / The Who" need no second copy of those words along the
bottom of the frame.

What is new is the permission. The default is still captions on - a Short is
watched muted and the burned line is how most of it is read - but **a segment
whose own type says the thing may run without them**, and the two already
built are the drawn beat and the opener. Do not reach for it to cover footage
that happens to be pretty; the test is whether the words on screen are
*already the sentence*.

### The older, narrower rule it replaces

**They were a single `hook_mutes_captions` flag until 2026-09-27, and the
`musk-effect` Short is where that bit.** Both mutes exist for the same stated
reason — one statement on screen at a time, never the same sentence burned
twice — but the reason only actually holds for one of them.

- **A redacted `hook=` is showing the spoken line**, so a caption under it is
  the duplication the flag was written against. Mute it.
- **An `opener=` usually is not.** `Search` shows a query, `Counter` a figure,
  `Stamp` a belief and a verdict, `Split` two options. The narration is not
  reading any of those aloud, so there is nothing to duplicate — and muting
  costs the opening seconds their captions, which is the worst place in a
  Short to have none. That cut ran a `Search` opener with the mute on and
  **captions did not appear until 7.0s**: captions resume at the first
  sentence starting after the opener clears, and with a 3.3s opener that was
  sentence 3. The entire decision window, silent, on a feed most people watch
  muted.
- **The outro card always is the closing line**, so its mute always applies.

Turning the flag off for the opener therefore turned it off for the outro too,
and the last four seconds burned "A POST IS NOT A PURCHASE" underneath a card
already saying it. `render_crypto_short` now takes **`outro_mutes_captions`**,
defaulting to `None`, which means "follow `hook_mutes_captions`" — so every
script written before this is unchanged, and a cut with a non-hook opener
passes `hook_mutes_captions=False, outro_mutes_captions=True`.

**The general shape, worth more than the flag:** two behaviours sharing one
switch because they shared a *rationale* is fine right up until the rationale
stops applying to one of them. The tell here was that the flag's own docstring
justified it entirely in terms of the hook, and openers were added later.

## `Split` collides with its own labels in 9:16 (2026-10-06)

The divider runs down the middle of the frame and the labels sit either side
of it, so a label that wraps ("A 5 CENT COIN" went to four rows) runs into the
line and the VS disc. The editor's note on `market-cap` was to drop it for the
long form's `Stamp`. Until the layout is fixed, keep `Split` labels to one
short word or figure a side, or pick `Stamp` when the topic is a belief.

**There is no divider any more, and the two sides sit level with the VS
disc (2026-10-13).** On `your-tinnitus-as-stressometer` the line first ran
straight through the question ("SAME EARS?"), which had happened on earlier
Splits too; shortening it left the disc hanging low on a line with both
labels floating above it. The editor's call: drop the line, the disc is the
divider. Each label's cap height now centres on the disc, a two-word label
centring its whole block, and the question sits under the disc. Nothing to
pass per video, in either aspect; labels can still collide with the disc if
they are long, as above.

## A longer `Search` query needs a longer gap after sentence 1 (2026-10-27)

`Search` clears when its last keystroke has landed, so the clear time grows
with the query: Beethoven's "did beethoven have tinnitus" cleared at 2.6s,
"what to do during a tinnitus spike" at 2.9s. With the same 1.00 gap the
spike Short's sentence 2 - the task the whole opening depends on - started
under the opener and ran with no captions at all (the render logs "captions
resume with the sentence at ..."; read that line). Size the first gap so
sentence 2 starts after the clear: 1.20 there.

## `enter_word` holds an opener back until the voice says it (2026-10-11)

Every opener slams in on frame one and runs until `at_word`. On the halving
Short that was a `Counter` spinning for six seconds under a title question
it had nothing to do with ("why was half of all bitcoin mined...") before
landing on 2140. The editor's note: wait until the voice mentions the last
bitcoin, then show the reveal. `Counter(..., at_word="2140",
enter_word="last")` now enters on "the last one" and spins for the two
seconds until "2140". The opener draws on its own clock from that point, so
it keeps the full punch-in and slam; the sentence spoken before it keeps its
captions, because nothing is on screen yet.

**Reach for it whenever sentence 1 is the title question and the opener's
payoff belongs to sentence 2.** A spin under an unrelated line reads as the
video waiting, which is the same fault the redacted hook's `latest` exists
to prevent. (`Flash` draws on its own clock and refuses it.)

## A Short that is only the twist is a sum, not a story (2026-10-13)

`bear-market-in-crypto`'s first Short did the long form's twist and nothing
else - a 40% jump after an 80% fall is still 72% down, and the climb back
gets steeper - which is what `workflow.md` asks for. The editor found it
confusing and hard to follow, and asked for the long form's opener instead:
the search, stocks against crypto, the history, whether we are in one, what
causes it. **Their rule: Shorts should be generally easier to follow.**

The single-move rule assumed the move needs no setup. Arithmetic does: heard
once, with no definition in front of it, it is a sum the viewer holds in
their head while the next number arrives. **Before choosing the move, ask
whether someone who has never heard of the subject can follow it from
sentence 1.** If the move is a calculation, or a reversal of a definition
the viewer does not have yet, build the Short as the plain answer in the
order a viewer would ask it - one drawn beat per question (`bars` how deep,
`diagram` why, `steps` how to tell) - and leave the twist to the long form.

## `replicate` is portrait-safe (2026-10-16)

Whitelisted in `crypto/build.py` with the other vertical beats. Its portrait
layout stacks the job card at y=470 over a 6x8 node grid that ends near
y=1480, the copies label under it - the lower ~400px stay empty, which is
where the platform's own title and description overlay sits anyway.

## A pair may share its opener (2026-10-20)

The GTA 6 Short first ran `Search` to rotate away from the long form's
`Stamp`; the editor asked for the long form's RUMOR stamp instead, so the
pair reads as one. When the opener is a belief both cuts overturn, give the
Short the same `Stamp` and land it in sentence 2 ("The Bitcoin was a
rumor..."), with sentence 1 still the title question. Rotation is across
videos on the channel, not between the two halves of a pair.

**A pair may share its whole intro, too** (2026-11-11). The one-ear Short
first opened on its own query ("is tinnitus in one ear serious") and a
hearing body-check; the editor found it "not that good" and asked for the
long form's intro on the long form's longer search ("why is my tinnitus
only in one ear?"). Its first three lines are the long form's, word for
word: one ear feels different, the scary search result, "Actually, it
usually has an ordinary cause." Sentence 2 still starts at ~4.2s and keeps
the answer back. Watch its curve against the body-check Shorts in the
review: it is the first article Short since 2026-11-10 to drop the
body-check that rule asks for, at the editor's call.

## A still whose lettering is the point is shown whole (2026-10-20)

The launch trailer's DacityCoin plane went in at `aspect=0.95` and the 9:16
crop cut "Dacity" off the left, leaving "...yCoin". Same fix as a face:
`aspect` = the source's own ratio (`1200 / 900`), letterboxed into the
blurred fill. Check any still that carries a word the narration says.

## A near-white still under the karaoke line goes in as an inset (2026-10-21)

The Ebers Papyrus plate (a facsimile, L203) as a framed 9:16 card put the
burned caption on a white page and the line could not be read. As
`inset=(plate, "top", 0.50)` over a dark clip it sits above the caption
block and the picture is still the noun. Check any bright still in a Short
against the caption band, not on its own.

## A hidden word must be worth revealing (2026-10-22)

The meme coins Short opened on `hook="A meme coin's price has [one
source]"`. It passed every rule above - not the answer, not guessable, said
early in sentence 2 - and the editor's verdict was that the reveal does not
work: **the words did not fit the idea**, and this has happened before. The
reveal is the hook's payoff - static wipes off, the pill lands, a chime -
and `ONE SOURCE` in the pill is a placeholder. The viewer waited three
seconds for a word that tells them nothing they could not have guessed was
coming.

The 2026-10-11 rule caused it. "Hide the *kind* of answer" was the safe way
to keep the verdict out of sentence 2, and the kind of answer is almost
always a placeholder: `[two things]`, `[one source]`, `[a request]`. Their
retention held because sentence 2 withheld the answer, not because the
reveal worked. So the redacted hook now has two tests, and both must pass:

1. **It is not the answer** (2026-10-11, unchanged).
2. **Read alone in the pill, it is a thing worth seeing** - a number, a
   name, an object, a plain reversal (`[not a person]`, `[30 seconds]`,
   `[newspaper headline]`). Not a count of unnamed things, not "source",
   "reason", "way", "part", "thing", "step". If a viewer who saw only the
   pill would shrug, it fails.

**When nothing passes both, do not redact.** Use the pair's long-form
opener when it fits the Short's sentence 2 (the default for a pair - this
Short took the long form's `Counter` on "$90B", entering on "joke"), a
`Counter` or `Stamp` of its own, or the hook in statement mode with no
brackets. `tools/opening_check.py` flags a redacted hook whose hidden words
are all placeholders.

**Every opener takes `centre_y=` now** (2026-10-22), a fraction of the frame
height - the `hook_centre_y` the redacted hook already had. The meme coins
long form's `Counter` sat at the 16:9 default 0.26, square over the opening
Shiba Inu's eyes; `centre_y=0.74` puts it on the chest. Check the opener
against the opening shot's subject, not only the shot's brightness.

## A screen of small bright text cannot sit under the caption (2026-10-27)

The North Korea Short put "Nobody cracked the encryption..." over a
terminal printing white log lines, and the burned caption dissolved into
the text behind it. The long form ran the same clip fine: it burns no
caption. Under a Short's caption line, a screen clip wants its screen to be
a glow (`footage.md`, "check what is *on* the prop's screen"); a
backlit keyboard replaced it. The same pair's stylus clip lost its tablet
to the 9:16 crop - two clips the long form kept, swapped in the Short.

## Close on the opening shot's clip, and keep the outro off a face (2026-10-28)

The prediction-markets Short first closed its `outro=` over a ballot clip
whose woman's face sat right where the statement lands, and the line read
across her chin. It now closes on the clip it opened on (the trading app,
later in the file), which keeps the statement on hands and a phone and
makes the last frame match the first - the image half of the loop
`narration.md` describes, for free. Check the closing clip's 9:16 crop
against the outro band, not only the opening one against the hook.

## No outro card on a Short (2026-11-06)

**The editor, on `random-tokens-in-wallet`: "lets remove the stamp outros
from the shorts (we really struggle to keep the viewers till the end and
they are slow), just add it to the script."** The closing statement card
(`outro=`, above) holds the last line in the opener's band and pill, mutes
the captions under it, and waits for the payoff word's slam - a second or
more of a frame that is already over, at the exact point the curve shows
viewers leaving. Shorts lose most of their audience before the end, so the
end has to be the fastest part, not a ceremony.

**The rule, both channels:** the last line is an ordinary sentence in
`SENTENCES`, on its clip, captioned like every other line. No `outro=`,
no closing card, no slam. Everything else from the old section still
holds: close on a fact or a rule that answers the opening (never a
question, `narration.md`), and on the clip the Short opened on, so the
last frame matches the first and the loop is free. `script_check` flags
`outro=` on a crypto or tinnitus Short committed after 2026-11-06 (rule
`short-outro`).

Whether the plain close keeps more viewers to the end is the review's
**E14** (`videos-performance/experiments.md`): last-frame % and
half-gone second, against the outro-card Shorts.

## A list Short walks every name, on reels (2026-11-04)

The billionaires Short first did one move (the two richest own the toll
booths) and a `bars`; the editor asked for every figure the long form
names, each with how they got rich, on the reel, plus the long form's
`stake` graphic. Built as two reels - the owners (4 cards), then the
holders and buyers (8) - with the stake between, one short phrase per card
(~2s; "Vitalik Buterin co-founded Ethereum."). That pushes a Short to ~60s;
keep each phrase under ten words to stay there.


### It happened again, on a story Short (logan-paul, 2026-11-11)

The rule above was written about arithmetic, and the next story Short broke
it anyway. The long form walked CryptoZoo in order and the editor found it
easy to follow; the Short opened on Logan Paul's own claim, "They sued me
and lost", stamped ROUND ONE, then said "he won round one, twenty-six of
those claims were allowed straight back in" - before it had said what
CryptoZoo was, that anyone bought anything, or that anyone sued. The
editor: **"too confusing to follow if you are not familiar with the
story"** and "complicated to get into". The re-cut was "much better".

**What was wrong:** the Short started at the end of the story (the court,
round two) and filled in the beginning afterwards. Every early sentence
leaned on a fact the viewer was only told later: "round one" of what,
"claims" by whom, "a game nobody could play" - what game?

**The fix, now the order for any Short about a person, a project or a
scandal:**

1. **Who and what, in one plain sentence, with the stake in it.** "Logan
   Paul sold his fans a crypto game that was never finished." A stranger
   knows who, what, and why to care. The hook is the stake, not an inside
   reference (his video title, a legal term, a round number).
2. **Name the thing and show it.** "He called CryptoZoo a really fun game
   that makes you money," over CryptoZoo's own wordmark.
3. **How it worked**, one beat (here the reel: buy an egg, hatch an
   animal, breed and sell).
4. **What happened**, in time order (sold out, never playable, sued, the
   refund's catch).
5. **The twist last**, once the viewer has everything it depends on
   (puffery, then "they sued me and lost" against the 26 claims back in).

**The test before writing SENTENCES:** read sentence 1 and 2 as someone
who has never heard the name. If either needs a fact from later in the
script, move it later. The opener quotes something the *viewer* can
judge from the first frame (his pitch, NEVER FINISHED), not something
only a follower would recognise (his video title, ROUND ONE).

**What it cost:** 41.5s, 1.5s over E17's 30-40s - the introduction is
worth more than the window; cut the middle, not the setup. Sentence 1 is
now a statement, not the title question "The first eight seconds" asks
for; it still carries the name and the stake in 12 words, so sentence 2
starts at about 4s. The review should look at this Short's curve for that.

## The first eight seconds (2026-11-10)

Most of a Short's views are gone before its curve starts, and the curve's
steepest step sits at 4.5-7s on 18 of 24 Shorts whatever the script says
there (`retention.md`). Two things in our own first seconds line up with
that step, both found on 2026-11-10, and every new article Short on both
channels now does both:

**1. Ask a full title question, so sentence 2 starts at about 4 seconds.**
Across 32 curves, sentence 2 starting at 4.0s or later held on 8 of 9
Shorts (median half-gone 19.8s); starting earlier, on 9 of 23 (10.1s). A
five-word question ("Will GTA 6 have crypto?") is read by 1.5s, so the
partial answer has landed by the time the viewer decides at ~5.5s, and a
landed answer is an exit. A 10-13 word question that carries the stake
("If you buy Tesla on a blockchain, do you own Tesla?") is still being
answered at that moment. **Lengthen the question with substance - the
number, the name, the stake - never the pause after it**; the one late
start that failed was a statement, not a question. The YouTube title can
stay short; this is the spoken first line.

**2. `opener_holds=True` on the render call - no bare frame.** Captions
never run under an opener and resume with the next whole sentence (below),
so an opener leaving at ~4.5s, mid-sentence, left the frame with **no type
at all for 2-4 seconds** - seen on the Bear market, When-you-die and Tesla
Shorts, and on 4 of 7 Shorts with a timed opener the steepest step was
within 0.6s of the opener's exit. With the flag the opener's exit moves:
it stays until a quarter second before the captions come back (at most 4s
longer), or leaves up to 0.6s early when a sentence starts just as it
would go. Nothing is captioned under it. The build prints the new time.

`tools/retention_check.py` prints both timings from the script and flags
either one missing (`workflow.md`, step 2). They are estimates at 3.25
words a second; the build's own "opener:" and "hook:" lines are exact.
**Settled 2026-12-09 (the editor's yes, review `history/2026-12-07.md`).**
E21 and E22 are no longer tests: the lab kept the split for four runs
running (11-17, 11-24, 12-07 and the 11-10 build) - sentence 2 at 4s+
held on **11 of 13** Shorts (half-gone 22.3s, 10.4s a view) against 9 of
20 (10.4s, 7.1s), and 4 of the 5 compliant Shorts built since held (One
ear, Coffee, Logan Paul, Squid Game; not Hardware wallet). Necessary, not
sufficient: Hardware wallet started sentence 2 at 4.5s and was half gone
at 10.5s. The ledger's count of 8 a channel could not be reached at
today's Shorts reach, so the lab is the evidence. `videos-performance`
keeps re-running the split; if it ever flips, this rule is retired.

## Running from 2026-11-10: length and the loop, one per channel

The goal is viewers who stay to the end (`retention.md`). Two tests run on
article Shorts, one per channel so each is the only change on its channel:

- **Crypto Shorts run 30-40 seconds** - about 85-110 spoken words.
  Keep the title question, sentence 2, the payoff beat and the close; cut
  the middle. Never shorten sentence 2 or the close to make the time.
  This stays as the editor's length; E17, the test of it, was retired on
  2026-12-09 without a verdict: 2 of 5 compliant curves in four weeks
  (Hardware wallet 8.9s a view, Squid Game 9.1s), and the three 32-39s
  Shorts since (Optimizely, Ponzi, Lost wallet) took 13-30 views, too few
  for a curve.
- **Tinnitus Shorts close on a line that hands back to the title (E16).**
  As the Short loops, the last line runs straight into the question on
  screen - "So next time it gets louder, ask yourself one thing." over a
  title that asks it. Still a plain sentence, no card, and not a question
  of its own (`narration.md`, the cold close).

Session Shorts are not part of either. The fail lines are in
`videos-performance/experiments.md`; tell the editor which one a
build carried in the handover.

## A Short cannot hold a shot with `None` (2026-11-12)

Long form holds the previous picture across a sentence with `None` in
`Section.shots`. `render_crypto_short` has no such slot - a `None` in
`SHOTS` raises `'NoneType' object has no attribute 'start'` after the
narration is built. Give the sentence its own small beat instead (a `stat`
under "nobody touched a single device"), or a third reveal on the beat before it (`breach`'s `after=`). `stat` has no portrait layout worth using.

## The redacted hook and a full title question do not fit together (2026-11-19)

`squid-game-token`'s Short hid `[MARBLES]` and said it in sentence 2, as
the hook rules ask. But "The first eight seconds" wants a 10-13 word title
question so sentence 2 starts at ~4s, and the hook reveals by 4.2s at the
latest - so the word, spoken at 6.8s, was revealed at 3.0s, before the
voice. Both rules were followed; together they cannot hold. **With a full
title question, land the opener with `at_word=`** (`Stamp`, `Counter`;
up to 7s), or hide a word from sentence 1. `retention_check` now flags a
hook whose hidden word is spoken past 4.2s.

`enter_word=` on that `Stamp` names a word in sentence 2 ("rules"), not
the first match in sentence 1 - "sell" was in the title question too and
would have held the quote on screen for six seconds.

## A window sits high in 9:16; the captions go under it (2026-11-20)

The editor, on the `tinnitus-treatments-ranked` Short at 0:37 (the therapy
photo in a `window=("player", ...)`): "make sure the captions dont overlap
the player component, there is enough space on the bottom, use it, also you
can push the player to the top if needed, the watermark can hover it." The
window started under the watermark and ended at ~1376px; a four-line caption
centred at 0.70 ran across its player strip.

`core/window.layout` now starts a 9:16 window at `safe_top + 10` (it ends at
~1198px), the watermark floats over its top-left corner, and the player's
own caption text starts right of the mark. `caption_line` keeps every
caption of a Short with a window at least 140px below the window's bottom
(`tests/test_window.py`). Long-form windows are unchanged.

### Reading clearance for a Search opener (2026-11-29, lost-wallet)

Preview the longest typed query over the opening image. When the subject fills the middle, move the search bar into the empty lower band with `centre_y=`. Check the last frame of the hold as well as the first typed word.
