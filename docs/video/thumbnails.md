# Thumbnails

One per video. A Short's is vertical and a long's is 16:9, and when both come
from one article they share a source image.

## The current format, in one place (settled 2026-10-26)

Thirteen covers were re-done across both channels in one pass and every
one the editor kept followed these. The dated sections further down say why;
read them when a cover fights back.

1. **The subject stays whole and is never faded.** No black ramp, no `shift`
   into black. Make room by, in order: a plain cover crop with the type on
   the picture's own empty space; zooming past cover and anchoring the crop
   to one side so the subject slides the other way (`z` 1.2-1.45); lifting
   or sliding the picture and continuing its own flat backdrop into the gap
   (`bleed_portrait` vertically, `_slide` sideways). A black ramp is only
   ever a seam into a ground that is already black.
2. **Big rows.** Forced rows (`\n`), three or four, each a phrase; the
   longest row sets the size, so shorten it before anything else. The plate
   goes on the last word or the one carrying the question, and holds its
   own question mark.
3. **Ink by ground.** White words on dark or mid grounds. Dark words
   (`text=(20, 20, 20)`) only on a flat light ground - studio white, a grey
   or teal wall. On a busy bright ground (a yellow board, a sweater) use
   white and shade only the empty area behind the type, never the subject.
   The plate colour must differ from the ground (red on yellow, not yellow).
   **On a busy light ground under dark type, blur the type's side**
   (2026-10-27, the spike cover): Gaussian ~22 with a 15% lift toward white
   over the type area, smoothstepped back to sharp before the subject. The
   first cover set black rows straight on a bookshelf and the editor found it
   hard to read; the blur keeps the room's colour and only takes its detail.
   On a Short whose rows sit on a `bleed_portrait` blur of a light room,
   dark ink was still hard to read: use white rows and shade the blur by
   half above the subject, easing off before the head (2026-10-27).
4. **Placement follows the subject.** Type beside or below it with a clear
   gap, centred (`align="center"`) when it sits under a centred subject.
   Never across a face; never across the object the video is about.
5. **Words.** Keep the old words when the note is only "too small". Otherwise
   ask the video's own question (often its first line), never give the
   answer, and when the pair's Short outperforms, carry the Short's fact.
6. **The Short cover is built by hand too** - `bleed_portrait` with
   `fill="edge"` on flat backdrops and `fill="blur"` on busy ones - and a
   Short writes one vertical file, never a second 1280x720.
7. **Every re-done long cover replaces the site poster** (`public/images/
   videos/<slug>.webp`, WebP q88) and the site title is brought in line with
   YouTube's; `docs/publish/site.md`.
8. **Each project file gets `thumbs()` and `--thumb`**, so a cover rebuilds
   without a render. Sweep 3-4 variants on a contact sheet, then look at the
   pick at full size and at ~320px before writing it in.

## `render_thumb`, and what it does not take

`render_thumb(headline=, subline=, image=, accent=)`. **No zoom, no focus, no
watermark** — the first two are searched and the third was removed.

## The landscape headline fills the empty half vertically — many big rows, not two small ones

**The editor's rule, from the Ruja pair, against a reference set (The Code
Report's "WHERE / DID THE / MONEY / COME / FROM?").** A headline sitting small
in one or two lines with dead space around it looks amateur; the type should
grow until it fills the empty half top to bottom, wrapping to four or five
short rows. `_headline` now does this: a **narrow column** (`W * 0.46`) plus a
high starting `size` forces a big font into short wrapped lines, then it shrinks
only as far as `max_lines` / `max_block` / the one-accent-line rule require.

Two things this needs from the caller:

- **The accent must be ONE word.** A two-word accent (`[never existed]`) cannot
  both stay on one line and be large in a column this narrow, so the size
  search collapses back to two small lines. Bracket the single word that
  carries the tension: `"The coin that never [existed]"`, not `"The coin that
  [never existed]"`.
- **A short headline still wants to be 3–5 words.** Very short ("KIMI fallout")
  is fine, but a two-word headline in a narrow column is one word per line and
  looks thin. Aim for a phrase that naturally breaks into four rows.

**`render_short_thumb` is unchanged** — its column is full-width, `band`-placed,
and two lines clear of the face is the right look there. Do not carry the
narrow-column change across; a 9:16 thumbnail that fills vertically runs its
type over the subject. The pair can use a one-word accent on the long and a
two-word accent on the short and still read as a set.

**When the user asks to make a thumbnail bigger or realign it, do not also
change the words.** Text is a separate decision. Bring back the previous
headline and change only the layout.

- **Brackets mark the accent phrase**, which gets a solid vibrant box:
  `"Nobody has [passed it]"`. Every reference thumbnail that works does this;
  the box is what the eye lands on first, and a headline with no focal word is
  a wall. `accent` is `red` / `yellow` / `orange` / `blue` / `cyan` —
  deliberately **not** the brand palette, which is low-contrast against the
  channel's own dark imagery and disappears in a grid.
- One box per *run* of accent words, not per word. Per-word boxing leaves a seam
  of background between them and reads as a rendering fault.
- **Each accent run must land whole on one line**, and the size search enforces
  it: it takes the largest size at which every run sits on a single line,
  falling back to merely fitting if no size does. An accent that wraps draws two
  plates on two lines and loses the single focal point the device exists for.
  Nothing to tune per thumbnail.
- **A second accent colour, `{...}` and `accent2`, for a headline that names
  two things and colours each to match** (2026-09-10). "White noise vs brown
  noise": `"{White noise} or [brown noise]?"` with `accent="brown"`,
  `accent2="paper"` - `{white noise}` sits on a pale cream plate, `[brown
  noise]` on a brown one, the plate itself carrying the meaning. The two runs
  may sit on different lines here (`WHITE NOISE` / `BROWN NOISE?`), which is
  why the whole-run test is per-tag rather than "all accent words on one
  line". Rare by design - the device is a single focal point, and two colours
  is the most that can be one. `paper` and `brown` in `ACCENTS` carry dark and
  cream ink respectively so the words stay readable against their own box.
- **The box is sized from the cap band**, not the line box, so uppercase sits
  optically centred in it. A font's line box carries ascender and descender room
  that caps never use, and padding that left the words riding high in the plate.
- **No subline.** A second smaller line under the headline was tried and cut:
  the headline is the whole hook, and a subtitle competes with the video title
  sitting directly beneath the thumbnail anyway.
- **Ask what the title does not.** The title carries the search phrase; the
  thumbnail spending its words on the same question wastes half the click
  decision. `Does Tinnitus Go Away?` as the title, `Which kind do you have?` on
  the image.
- **No watermark.** The channel name is already under the thumbnail everywhere
  it appears; a mark on the image is a tell of a template.
- **The scorer loses to the subject.** `render_long(thumb_side=)` overrides the
  searched side, and on Saylor it was used: the two sources that scored clean
  are him twenty years ago, and a thumbnail is a promise about who the video is
  about. The +0.91 on the shipped one is a studio backdrop's lettering, which
  the eye reads as a flat blue field. Look at the render before believing
  either the score or the override — but note that **all three thumbnails so
  far ship overridden**, which says as much about the scorer as the pictures.

### A row is a phrase - never split one idea across two rows

**The editor's standing note, and they flagged it as a repeat offence: "often
we make this mistake ... we are separating important parts of the text in new
rows".** `Headphones on. Ringing louder?` shipped as HEADPHONES / ON. RINGING
/ LOUDER? - three tidy, evenly-ragged rows with both sentences torn in half.
Minimum raggedness is doing exactly what it was asked to do; the problem is
that it only knows about slack, and a reader does not read slack, they read
phrases.

Two things now push against it, and the first usually suffices:

- **A line that ends where a phrase ends gets a discount** in
  `_wrap_balanced` - a 0.28x multiplier on that line's penalty when its last
  word ends in `. ? ! : ; ,`. **Multi-word lines only**: the first version
  discounted any line ending in punctuation and promptly stranded `ON.` on a
  row by itself, which is the same fault wearing a different hat. The bonus
  is for *finishing a phrase*, not for owning the full stop.
- **A newline in the headline is a break the layout may not move.** Write
  `"Headphones on.\nRinging [louder?]"` and those are the rows. Each segment
  wraps on its own so nothing can cross the break, and the size search keeps
  shrinking until each segment sits on one line - the same mechanism that
  already keeps an accent run whole.

**Reach for the newline whenever the rows are a decision rather than an
outcome**, which on a two-sentence headline is always.

**Reach for it for phrase integrity too, not only for two sentences**
(2026-09-20). The editor's standing complaint is that the fitter "tries to use
the whole row for the whole sentence" and tears phrases apart - their own
example: `NEW TINNITUS.` / `WHAT DO YOU` / `DO FIRST` is right and `NEW` /
`TINNITUS` / `WHAT DO YOU` / `DO FIRST` is wrong. The phrase-end discount in
`_wrap_balanced` only knows about slack and punctuation, so it cannot see that
"WHAT DO YOU" wants to stay together. **Write the rows.** Three short forced
rows also set *larger* than two auto-wrapped ones, because every row clears
the column early and the size search keeps climbing - which is the answer
whenever the note is "make the type bigger". Two knock-on effects:

- **A forced-row headline gets a wider column** (1.38x, capped at the type
  area). The narrow 0.46-of-frame column exists to force a free-flowing
  headline into many big short rows; when the rows are already chosen it only
  makes the type small - `HEADPHONES ON.` needs size 56 to fit 588px.
- **And it searches twice as far down** (60 steps, not 30). At an 8px step,
  30 steps from 300 bottoms out at 68 - larger than a two-word row needs - so
  the search gave up and fell back to the arrangement it was told to avoid.
  Auto-wrapped headlines keep the old 30 deliberately: letting them reach
  those sizes would quietly re-lay-out every thumbnail already shipped.

### Check three things on every thumbnail before shipping it

The editor's standing list, from reviewing the crypto-exchanges pair:

1. **The subject fits.** Half a face against the frame edge is not a promise
   about who the video is about. `_layout` now penalises a face the crop cuts —
   compared against the *clamped* box, because the cascade routinely returns a
   box running off the source and testing the raw one made every candidate
   equally clipped, so the penalty discriminated between nothing.
2. **The type is not over the face.** Landscape: the scorer already treats that
   as fatal. Vertical: it does not search at all, so pass `band="bottom"`
   whenever the subject's head is in the top half — which is most crops of a
   landscape source.
3. **The words are the video's own words.** "Your crypto", not "your coins", if
   that is what the script says.

**The scorer cannot always win, and hand-placing is not a failure.**
`futuristic-crypto-exchange.jpg` scores +0.90 at every zoom because the man's
detected box overlaps the type column wherever the type goes.
`crop_at=(0.0, 0.0)` with `side="right"` keeps his whole head and puts the words
on the dashboard's dark falloff. Record the reason in the script, as here.

### `shift` moves the subject when the crop cannot

A cover crop of a landscape source into 16:9 has **no horizontal slack** —
`nw == W` — so `crop_at`'s `ax` is inert and the only lever on where the subject
sits is zoom, which is what puts faces off the frame edge. `render_thumb(shift=)`
translates the picture toward the far edge as a fraction of the width and fades
what it uncovers to black over 260px.

That is not a compromise, it is a better thumbnail: the subject is entirely
clear on one side and the type gets a real black ground instead of a scrim laid
over detail. Sweep two or three values and look — on the crypto-exchanges
source, 0.10 still caught the first word on the hologram and 0.22 crowded the
subject against the edge, so 0.16 shipped.

### The layout is searched, and the search is the point

The question is **not** "where is the person" — it is **"where is the picture
empty enough to take type"**. Two attempts chased the subject and both failed
the same way: a face cascade finds a head, and no multiple of a head describes
the arms, hair and torso that actually collide with words. The second attempt
reported a clean layout while the type sat across a woman's chest, because the
box was honest about her face and wrong about her.

So `_layout` scores candidates on a blurred edge-energy map: **quiet under the
words, busy beside them** (`quiet - 0.6 * busy`), with a detected face under the
type treated as fatal. It searches zoom x pan x **side x vertical band** and
takes the best. A negative score means the composition works; positive prints a
warning.

**The band matters as much as the side.** Placing the block dead centre and only
choosing left or right ignores half the question — on a subject who fills the
lower frame the space is up in a corner, not beside them. Bands are top, middle
and bottom, scored over the region the type will actually occupy rather than the
whole column.

**Use the scorer to choose the source.** That is the real workflow now — run
`_layout` over a batch of candidates and read the scores, rather than eyeballing
one. The tinnitus thumbnail's source was picked that way: every image in the
site library scored "busy", so a batch of stock was fetched and scored and the
best one taken. Scoring is far more reliable than looking at a full-size file,
because the failure only shows at feed size.

**When the face keeps losing, drop the face.** The brown-vs-white pair
(2026-09-10) went three rounds: the auto-crop cut the opener's eyes, then
picked a different face than the video opens on, then clashed with the accent.
The fix was to stop placing a subject at all — a clean object shot (white
earbuds on dark fabric, whole thing, real black around it) has nothing for the
scorer to cut, and the two-colour headline (`{...}` / `accent2`) carries the
hook by itself. Reach for this on any topic where the words are the draw and no
single face is *the* face: an object or texture shot plus a coloured headline
beats a fought crop.

Brightness is normalised toward a target rather than dimmed by a fixed factor —
a flat 0.80 crushed the dark portraits this selects for into near-black.

## Thumbnail: three checks, every time

**`band` is decided by where the subject's head is, and it outranks a
preference for the top.** Asked for type "in the top part",
`new-tinnitus-what-to-do-first-week` still ships `band="bottom"`: its source
is a head-and-hands portrait whose head occupies the top half of the 9:16
crop, so a top band prints the headline across the face - check 1 below, the
one the scorer treats as fatal - and `render_short_thumb` then crushes the
band dark to keep the type readable, which buries the subject as well. The
subject's own black t-shirt fills the lower third and is the best type ground
in the frame. **State which way round it went and why**, because a bottom band
looks like the default being ignored.

1. **Text must not cover the face.** `render_short_thumb` defaults to
   `band="top"` because the Shorts player puts its chrome along the bottom, and
   that default is wrong the moment the subject's head is in the top half of the
   crop — which is most crops of a landscape source. Pass `band="bottom"` and
   look at the render. This has been caught on review twice.
2. **The subject fits.** No half faces at the frame edge.
3. **The words are the script's words.** "Your crypto", not "your coins".

**Match the Short's thumbnail to its long form's**, same source and same
headline, even where the two videos deliberately cover different ground — the
pairing and the angle are independent questions.

## Put the title's own question on the thumbnail

**This replaces "ask what the title does not", which went too far.** That rule
was written against a thumbnail that *answered* its own title ("Not the
earbuds. The volume."), leaving no reason to watch - and that part still
holds. But the silence pair shipped with "Silence is not neutral" to satisfy
it, and the editor's verdict was that it is "kinda boring", while "does silence
make tinnitus worse" makes the viewer curious.

They are right, and the distinction is clean: **asking the question is not
answering it.** A question on the thumbnail opens the loop the title opened
and closes nothing, so it costs no click. Use the video's own title, or a
tighter version of it, and put the accent plate on the word that carries the
tension - `"Does silence make tinnitus [worse?]"`. Keep the question mark
inside the brackets; outside the plate it hangs off the end looking detached.

What survives of the old rule: **never put the answer on the thumbnail.**

*Revised 2026-11-17 (the review, the editor's yes): the cover asks its own
question, not the title's.* See "The cover adds to the title" at the end of
this file. Asking stays; never answering stays; repeating the title word for
word is what changed.

## If the video has no person in it, the thumbnail has no person in it

**The editor's rejection of the `fear-greed-index` thumbnail, in their words:
"just some black guy which is also super irrelevant."** Both halves of that
are right and they are separate faults.

The relevance half is the one to fix first, because it is the one that costs
clicks. That thumbnail was a stock portrait chosen by scoring a batch for a
quiet patch of frame — which is what this file tells you to do, and it works
when the video *is* about a person. This video is about a 0-100 instrument.
A stranger's face on it promises a profile, a story, somebody's opinion; the
viewer who clicks gets a mechanism explainer and bounces, and the viewer who
wanted the mechanism explainer never clicks at all. **A face is not a neutral
default that makes any thumbnail more human — it is a promise about the
subject, and on a concept video it is the wrong promise.**

The replacement is the concept itself, drawn: the `dial` beat rendered as a
still, shifted right with `shift=`, headline on the black it uncovers. It
took no photograph at all. This is the same move as *"When the face keeps
losing, drop the face"* above, arriving from relevance rather than from a
fought crop — and between them the rule is now general: **reach for a
photograph of a person only when a person is the subject.** An object, a
drawn beat or a texture is the better ground for everything else.

**Choosing a different face means choosing it by eye, not by query**
(2026-09-20). Told the channel keeps returning the same casting, five
explicitly-worded searches were run - "blonde woman...", "caucasian man...",
"asian woman...", "older man...", "woman red hair..." - and most results came
back the same casting regardless, exactly as `footage.md` predicts. What
worked was rendering a contact sheet of the candidates and picking one. Budget
for that step rather than for a better search string.

The second half is casting, and it is a real mechanism rather than a
coincidence — `footage.md` records that screening on `MAX_LUMA` against dark
backdrops structurally selects the same casting whatever the search query
says, and that the durable fix is to stop casting in most slots rather than
to fight the filter. A thumbnail built from a drawn graphic never reaches that
question at all.

## A thumbnail may open the loop; it may not point at the wrong answer

**The off-message rule applies to the thumbnail, not just to the shots**, and
it outranks the scorer. `hacker.jpg` is the most arresting picture in the
crypto library - a hooded figure at a laptop, whole subject, real black beside
it for the type - and `_layout` scored it -0.15 against the shipped
`analysis.jpg`'s -0.07. It was still rejected: under the headline "Who controls
Bitcoin's price?" a hooded figure answers **hackers**, and that is a thing the
video explicitly denies.

That is a different failure from "never put the answer on the thumbnail". This
one puts *an* answer there and the answer is wrong, which is worse than
answering correctly - it sets the viewer up to click for a video that does not
exist and bounce.

Two more from the same sweep, both scored and both rejected on subject:

- `bitcoin-vs-fiat.jpg` is a man setting fire to a dollar bill. It promises a
  currency-collapse video.
- `gold.jpg` is the prettiest of the batch, scored best of all at -0.29, and
  says nothing about price at all.

So the order is: **score the batch, then read what each picture claims**, and
let the claim veto the score. The shipped choice promises what the video is -
a market being read.

## The landscape thumbnail shows the same whole face the vertical one does

**The editor's standing rule, and it is now a check on every pair.** The
silence cut's long thumbnail was called "zoomed in too much on the woman" -
and it was not a bad `ay`, it was arithmetic. Her head spans 1036px of the
scaled source against a **720px window**, so no crop of that source could
contain it: the whole family of cover crops was wrong, not the one that
shipped.

**`crop_zoom` below 1.0 now means "stop covering the frame".** The picture is
scaled to the size asked for and set on black at `crop_at`, with the same
260px falloff `shift` uses, so a tall source becomes a **panel beside the
type** instead of a crop through the subject. On the silence pair that is
`crop_at=(0.86, 0.0), crop_zoom=0.50`. It is a better thumbnail than the crop
was, not a fallback: the subject is whole, and the type sits on real black
rather than on a scrim laid over detail.

So: **render the vertical thumbnail first, then match the landscape one to
it.** If the face does not fit at cover scale, panel it.

## A short's thumbnail is vertical, one file

**Settled 2026-08-26, correcting this doc's own former rule.** A Short is a
vertical video, and its thumbnail is `render_short_thumb`'s 1080x1920 cover -
one file, matching the video's own shape.

A second 1280x720 render was generated alongside it for a while, on the
reasoning that YouTube Studio has no working way to set a 9:16 image as a
Short's cover. That reasoning was correct as a fact about YouTube, but wrong as
a reason to make it a **build** output: it is a platform quirk to solve at
publish time, in Studio, by hand or however `/publish-video` solves it - not a
second file this doc hands over unasked. Producing it by default meant every
short generated a thumbnail the editor had not asked for and did not want.

Check it the same way any thumbnail is checked: the subject fits, the type is
not over a face, and the words are the script's own words.

## The long and the Short from one post share a thumbnail

Same headline, same type treatment, different aspect and crop. They are
published as a pair and a viewer who sees both should recognise the second one.
`thumb._headline` draws the type for **both** `render_thumb` (1280x720) and
`render_short_thumb` (1080x1920), which is the mechanism that stops them
drifting — do not fork it.

The treatment, settled against reference thumbnails from large channels:

- **Arial Black**, not Futura. A light wide geometric goes weak at feed size.
  Impact is heavier still and reads as meme-coded.
- **A blurred drop shadow on its own layer, never a stroke.** A stroke traces
  every glyph at constant width and reads as an outline; that was the single
  thing called out as making these "look very unprofessional".
- **One accent run on a solid plate**, padded from the cap band. **The
  plate casts no shadow** (2026-10-26) - only the bare white words do.

**The two aspects need different source photographs, and that is not optional.**
A landscape picture of someone lying down cannot be cover-cropped to 9:16 — the
subject's long axis is the one being thrown away, and no zoom or pan recovers
it. Fetch the Short's picture with `orientation=portrait`.

## Fit the subject and fill the gap. Never zoom to make it fill the frame.

**The proof-of-stake thumbnail shipped with one graphics card zoomed into and
the second cut in half, and the editor's words were "too zoomed in and the
quality is terrible".** The source was 6750x4500, so nothing was upscaled - the
softness was the *crop*, not the resolution. A hard zoom into a wide subject
throws away the composition and leaves the eye nothing whole to land on, and at
feed size that reads as a low-quality image even when every pixel is sharp.

**A subject that cannot survive a cover crop must be fitted, with the leftover
space filled deliberately.** Two mechanisms, and both already existed:

- **`render_thumb(crop_zoom=<1.0)`** is the engine's own "stop covering the
  frame" mode: the picture is scaled to the size asked for and set on black
  with a 260px falloff, so the subject stays whole and the type gets real black
  instead of a scrim over detail. **Sweep it and look** - on the graphics cards
  0.55 left them small, 0.85 began clipping them at the bottom edge, and 0.78
  was the largest value that kept both cards entire. Pass `side` alongside
  `crop_at`, because a manual crop bypasses the scorer and there is no layout
  pass left to infer a side from.
- **`tools/make_slide.py`** for the 9:16 case, because
  `render_short_thumb` has **no** fit mode - its `zoom` multiplies the *cover*
  scale, so anything below 1.0 leaves the picture smaller than the frame rather
  than fitted. Compose the subject onto a 1080x1920 canvas once and let the
  thumbnail cover that exactly.
- **And this is not a hypothetical - it shipped.** The noise-canceling
  Short's cover was built with `zoom=0.78`, reasoning by analogy from
  `render_thumb`'s `crop_zoom` (where under-1.0 is a real fit mode): the
  result was black bars top and bottom, which the editor caught. `zoom=1.0` is
  the straight cover crop; go *above* 1.0 for more slack to place the
  subject with `ax`/`at`, never below.

The general rule, which is the same one the diagram slide arrived at from the
other direction: **when a renderer has a cover mode and a fit mode with a
threshold between them, do not tune an input to sit near the threshold.** Move
it clearly to one side - by fitting explicitly, or by making the source
frame-sized so cover and fit become the same operation.

**A fitted panel needs the canvas to match the picture's own edge.** The first
vertical slide used the brand background and shipped with a visible lighter
rectangle around the photograph: the card shot's own surround measures
`(11, 12, 14)` and `CRYPTO.bg` is `(23, 23, 23)`. Two flat darks twelve levels
apart read as one shape with a seam through it. `make_slide(..., bg="auto")`
samples the source's border and uses that, which makes the join invisible
without needing the picture to fill the frame. Use `bg="brand"` for a *graphic*
that should sit on the channel's ground - a diagram - and `bg="auto"` for a
photograph.

**Check it on the rendered file at feed size, not on the source.** A crop that
looks fine full-screen is judged as a 210px-wide card in a grid.

## Forcing `render_thumb(side=)` fights the auto-scorer, it does not steer it

`render_thumb` without `crop_at` runs its own layout pass — it does not just
slice the raw photograph in half and put type on the empty side. It
re-crops and repositions the subject as part of scoring where the type can
go. Passing `side="left"`/`"right"` on that same call does not tell it which
half the subject is on; it forces which half gets the type *inside whatever
crop the scorer already chose* — and if you guess wrong about which side that
crop left empty, the result is type printed straight across the face, not
type on the wrong-but-safe half.

This bit the myths thumbnail directly: a photo with the subject in the raw
image's left third rendered perfectly with no `side` argument at all (the
scorer put him on the left and the type on the right, correctly). Passing
`side="right"` on the same call — reasoning from the raw photo's geometry,
"he's on the left, so put type on the right" — produced type overlapping his
face, because the auto-scored crop was not a literal left-right split of the
source. **The fix is to not pass `side` unless a manual `crop_at` is also
given.** `side` is an escape hatch for when you are placing the picture by
hand (`crop_at` bypasses the scorer entirely, see the docstring), not a
shortcut for telling the automatic layout something it already knows.

## A thumbnail's `render_thumb` will happily upscale a 600x400 site image 5x

`tinnitus-myths-vs-reality`'s first thumbnail render used the article's own
hero, `tinnitus-myths-reality.jpg` — 600x400, like almost every image in this
site's library. `render_thumb` has no size floor: it scaled the source to
cover 1280x720 (a 3.2x upscale minimum, more once the scorer picked its crop)
and the auto-scorer chose a patch that was a stranger's laptop and a pencil —
blurry, off-subject, and nothing raised. The failure is silent in exactly the
way the "photograph must bleed off every edge" rule already named for
full-frame video shots; it had just never been checked for thumbnails.

**The fix was a stock photo, not a smaller crop.** `assets/stock/photos/`
already had one from an earlier fetch —
`woman-stressed-dark-background-copy-space/8011883.jpg`, 6475x4317, L15/S3 —
with the subject sitting in the right third and a wall of black to her left.
That composition needs no `crop_at` at all for the 16:9 long thumbnail, and
for the short's 9:16 one it only needed `ax=0.90` to keep her in frame: a
landscape source with real copy space on one side can serve *both* aspects
by cropping alone, which is a cheaper fix than fetching a second, portrait
orientation photo when one is already sitting in the cache. Check an
image's actual pixel size before handing it to either thumbnail renderer —
`Image.open(path).size` — the same way a clip's duration gets checked before
it goes in a shot list.

## `crop_at` — a manual crop for when the scorer picks the wrong region

`render_thumb(crop_at=(ax, ay), crop_zoom=)` bypasses `_layout`'s automatic
subject search entirely. Needed the moment the long and the Short started
sharing one source photo: `_layout` optimises for the quietest patch of frame
for the type, not for whether the subject is actually visible, and on a
portrait photo cover-cropped to landscape it chose a towel and a shoulder over
the band with her face and the phone's glow in it. Same failure the shorts
skill already named ("the scorer loses to the subject"), arriving at this
renderer once it started taking pictures that were not composed for it.
`(ax, ay)` are fractions of the leftover crop space after scaling to cover the
frame — sweep a few values and look, the same way a face is found by eye
everywhere else in this pipeline.

## The short's thumbnail clears the view count by 20px

`render_short_thumb`'s `band="bottom"` margin is `int(VH * 0.16) + 20`. At the
bare 0.16 the last line of type ran straight through the play count YouTube
draws across the bottom of a Short's grid tile, and the editor was opening the
artwork and lifting it by hand before every upload. **It is composed against a
platform overlay that is not in the file**, so a bottom-banded thumbnail that
looks marginally high in isolation is correct. `band="top"` is unchanged.

## The landscape thumbnail must resample with `INTER_AREA`, not `INTER_LANCZOS4`

**The caffeine pair shipped with a visibly grainy face on the 16:9 thumbnail
and a clean one on the 9:16 - from the same 7952px source photo.** The editor's
note: "the person in the short thumbnail is very good quality but in the long
is noisy". It is not the source, the crop or the JPEG quality (both save at
92).

`render_short_thumb` resamples through PIL (`Image.LANCZOS`), which **always
prefilters on reduce**. `_layout` and `render_thumb`'s `crop_at` path used
`cv2.resize(..., INTER_LANCZOS4)`, and **OpenCV's interpolation filters do not
prefilter when shrinking** - a fixed 8x8 kernel sampling a 6x downscale of a
slightly noisy night photo aliases high-frequency grain straight into the
output. `cv2.INTER_AREA` is the correct decimation filter (it area-averages).

`thumb._scale(src, nw, nh)` now picks `INTER_AREA` when the target is smaller
than the source and `INTER_LANCZOS4` otherwise, and both downscale sites call
it. This is brand-agnostic - it fixes the crypto thumbnails too. **Never
resample a shrink with `INTER_CUBIC`/`INTER_LINEAR`/`INTER_LANCZOS4` in this
repo; they all skip the prefilter.**

## The headline fitter had two bugs that hid each other (2026-09-16)

Found on `miners-ai`, where "WHY AI WANTS BITCOIN [MINERS]" ran BITCOIN off
the right edge of the landscape thumbnail and set the whole headline as one
tiny row on the vertical one.

- **`breaks_kept` held every segment to one line**, which is only right for a
  headline with forced `\n` rows. An ordinary headline is one segment that is
  *meant* to wrap, so no multi-row layout ever passed `runs_intact` - the
  vertical search shrank until everything fit on one line, and the landscape
  one fell through to `fallback`, the largest size that merely fit.
- **`fits` never measured row width.** A single word wider than the column
  cannot wrap, and `_wrap_balanced` lets it overflow by design, so that
  fallback size was one where BITCOIN was wider than the column.

Both are fixed in `_headline`. Re-rendering an older thumbnail will now lay it
out differently (bigger, wrapped) - that is the intended layout it was never
getting, not a regression. **Look at the thumbnail on every build**; neither
fault raised anything.

## An accent plate may not close the gap to the word in front of it (2026-09-25)

**Found on the whale pair, and it is a layout bug rather than a taste call.**
The plate is drawn from the run's ink outward by `pad_x` (18px), but the
inter-word `space` the size search settles on is routinely *smaller than two
pads* — so an accent run with a plain word in front of it drew its left edge
within a couple of pixels of that word's last glyph. `IS NOT A [PERSON]`
shipped with the `A` apparently welded to the yellow box, which is what the
editor saw.

`_headline` now clamps each side of a plate to whatever leaves a real run of
background (`min_gap = max(10, size * 0.09)`), and **only where there is a
neighbour to collide with** — a run at the start or end of a line keeps the
full padding. It clamps rather than shifting the run right, because the
line's width has already been measured and moving a word would break both the
centring and the fit the size search just proved.

**The cheaper fix is usually the wording**: get the accent onto a line of its
own and the collision cannot happen. Both are worth having — the clamp
catches the case nobody checked, the line break makes the plate look
deliberate.

## `render_short_thumb` wants short forced rows and a raised `size` (2026-09-25)

**The vertical twin of the landscape "forced rows set larger" finding, and it
had not been written down.** The whale Short's thumbnail shipped as two
full-width rows at the default `size=168` and read as small type in a big
frame. The reason is the same one the landscape section gives: **the size
search is capped by the longest row, not by the height.** Two rows across the
full width means two long rows, so the search bottoms out early and the
remaining vertical space is simply never used.

So when the note is "make it bigger" on a vertical thumbnail:

- **Write four short rows, not two long ones** — `"The biggest\nwhale\nis
  not a\n[person]"`. Each row clears the column early and the search keeps
  climbing.
- **Raise `size` as well**, to 240 rather than the 168 default; it is the
  starting point of a downward search, so a low start caps the result even
  when the rows would allow more.
- **Keep the rows phrase-shaped.** `IS NOT` / `A PERSON` tears the phrase and
  puts the plate against a stray `A`; `IS NOT A` / `PERSON` does neither.

Note the asymmetry with the landscape renderer, and it is real: there a
*forced-row* headline gets the wider column and a free-flowing one gets the
narrow column that forces big rows, so on the long form the answer to "make
it bigger" is usually to **remove** the newlines. On the vertical one the
column is full-width either way, so the answer is to **add** them. The whale
pair does both and the two thumbnails end up with the same four-row shape.

## A user-supplied image, headline on one row (2026-10-06)

When the user hands over the thumbnail image, use it as given and put the
headline where they say. `render_thumb`'s narrow column cannot set one row, so
`market-cap` calls the shared `_headline` directly (`max_lines=1`, `band=
"top"`) from a `thumbs()` helper in the project file - same type, plate and
shadow, rebuildable with `--thumb`. The 9:16 cover keeps the words but takes
two rows; one row across 1080px is unreadable at feed size. Record the image's
origin in that asset folder's `CREDITS.md`.

## A real subject's key art is the thumbnail, headline two rows on the left (2026-10-20)

On the GTA 6 pair the editor supplied the game's own key art (Rockstar's
Jason and Lucia) and it replaced the stock palm avenue on both covers - the
rule in `footage.md`, "When the subject is a real thing", applied to the
frame that sells the click. Two layout notes from it:

- **The long form's headline is two rows on the left, the channel's usual
  layout.** A one-row headline along the bottom, under both faces, was
  tried and rejected. When the art's subject is centred, crop the source to
  the subject (`0.15-0.84` of the width there), set it against the right
  edge, and blend its left edge into black over a 300px ramp; the headline
  goes in the black, `band="middle"`, forced rows. Two wide rows (560px
  column) crossed into the art; the editor's pick was **four short rows in a
  ~400px column** (`"Will\nGTA\u00a06\nhave\n[crypto?]"`), which leaves the
  art alone. The plate may cross an arm, never a face.
- **The Short uses the owner's portrait cut of the same art** when one
  exists (`extended-look`, 1080x1600 on Rockstar's site): faces in the top
  half, three rows on a bottom ramp, clear of the view count.

## A cute animal beats the object it stands for (2026-10-22)

The meme coins pair first shipped a physical Dogecoin on black - on-palette,
real, sharp, and the editor's verdict was "boring and not clickbaiting
enough". The coin is the *noun*; the Shiba Inu is what the viewer feels
about the noun. A grinning Shiba Inu, tongue out, on a dark background
(Pexels 16730750) replaced it on both covers. When the subject has a face
people already love - a mascot, an animal - that face is the thumbnail, not
the object it is printed on. In 9:16, scale a landscape source to the
width rather than cutting it to the frame's shape: the full-height cut put
the tongue behind the headline.

## Forced rows beat the auto-wrap on the Short too (2026-10-22)

The Vitalik re-do: `render_short_thumb` with two rows (`"He made it.\nHe
can't [stop it.]"`) capped near size 126 however high `size` was set, because
the longer row hits the frame width first. Splitting into three rows
(`...\nHe can't\n[stop it.]`) set at 180 and filled the band. On the landscape
side, `"He was 19.\nBitcoin wasn't\n[enough.]"` set *smaller* than four rows
(`He was 19.` / `Bitcoin` / `wasn't` / `[enough.]`) - the long middle row is
the ceiling. **When the note is "bigger" or "catchier", shorten the longest
row before touching anything else.**

## The band-card look is an opt-in A/B, not the default (2026-10-22)

`render_thumb` and `render_short_thumb` take `accent="band"` (the brand's
band colour and ink - the chapter card's plate), `kicker="Ethereum"` (the
chapter card's glowing white label, left-aligned above the headline) and
`grain=True` (the film surface's grain and a soft vignette); `render_long`
passes `thumb_kicker=` / `thumb_grain=`. **The default is unchanged on
purpose.** The plate headline already is the band card's ancestor, and its
Arial Black is tuned for a 160px grid tile where the band card's condensed
DIN would read smaller - so the video's look on the thumbnail is something to
test with video-audit's thumbnail swap, not to assume. Same layout,
same crop: only the styling differs between A and B.

## A person in the scene beats the object, on an abstract topic too (2026-10-24)

`crypto-when-you-die` first shipped its covers on a safe's dial and keypad -
dark, on-palette, and the literal noun. The editor replaced both with a man in
a trench coat standing at a grave (Pexels 10499499): the moment the topic is
about, not the thing that stores it. Same lesson as the Shiba Inu, from a
topic with no mascot: pick the picture of the situation the viewer pictures,
not the object. Layout as the meme coins pair: the figure against the right
edge, the dark foreground ramped into black under three forced rows; in 9:16
cut round him and scale to the width so his face is in the top half.

## Re-doing an older cover in the current format (2026-10-25)

Three pre-format covers (scams, Bitcoin price, RWA) were re-set by hand. Each
long and Short project file now has the `thumbs()` helper and `--thumb` flag the newer
pairs carry, so a cover can be rebuilt without re-rendering the video:
`PYTHONPATH=. .venv/bin/python projects/crypto-{long,short}/<name>.py --thumb`
writes `~/Desktop/<name>-{long,short}-thumb.jpg`. The Bitcoin Short no longer
writes a second 1280x720 file (a Short's cover is one vertical file).

- **"Same text, bigger" means more rows, with the plate on the last word.**
  `How to spot\na [crypto scam]` became `How to\nspot a\ncrypto\n[scam]`: four
  rows, about twice the cap height. Ending a row on "A" is fine (the whale
  rule, `IS NOT A` / `PERSON`); a two-word plate row (`[crypto scam]`) is
  the longest row and caps the size, so it set small.
- **Use the picture's own empty space before laying a black ramp over it**
  (the editor, same day). The first coin cover cropped the picture against the
  right edge and ramped its white backdrop into black, which hid half the
  coin and most of the phone. The fix: scale 1.2x anchored left so the coin
  moves right and stays whole, and set the headline on the white in dark
  ink - `_headline(..., text=(20, 20, 20))`, a new option; dark words get no
  drop shadow. The tower's night sky took the type the same way, by cropping
  so the tower sits left. **A ramp is only for hiding a seam into a ground
  that is already dark** (the keycaps frame), never for making room.
- **When the frame's own dark ground is too narrow, slide the picture away
  from the type** - the keycaps hand pasted at `-0.24` of the width, its far
  edge ramped into the near-black it already had. That is extending the
  background, not covering the subject.
- **The 9:16 cover continues the backdrop upward instead of fading it.**
  `_bleed_top` in the crypto Short files scales a landscape cut to the
  width, sits it on the bottom, and fills above with its own top edge,
  averaged across the width (a raw row stretch drags a thin antenna into a
  full-height streak) and feathered 90px into the picture. Sky and studio
  white both work; the type sits on the fill. A dark source (keycaps) gets
  the picture at the top and the type on the black below it instead.
- **Point at the picture when the noun is in it.** `Own $100\nof this
  [building?]` beats "of a building" because the tower is right there, and
  with a Bitcoin on the cover the headline need not spend a row on "Bitcoin"
  (`Who really\nsets the\n[price?]`).

### The second batch: market cap, whale, exchanges (2026-10-26)

- **A plain cover crop comes first.** All three user pictures took the
  headline on their own empty space with nothing slid or faded: the dark
  wall above the laptop, the city along the bottom under the whale, the
  white at the top right of the hands (dark ink). Sweep the corner, not a
  ramp.
- **`T.bleed_portrait`** is the shared 9:16 helper now (it began as a
  per-file `_bleed_top`). `fill="edge"` continues a flat backdrop (white,
  a plain sky or wall); **on a cloudy sky or a lit city it streaks** - every
  column keeps its own colour - so the whale Short uses `fill="blur"`, the
  picture itself cover-scaled, blurred and dimmed. Look before choosing.
- **An old headline that gives the answer is replaced by the hook's
  question.** "Your crypto is [not yours]" became `Who\nholds\nyour\n[coins?]`
  ("But who is actually holding it?"), and "Cheap coin. Easy [win?]" became
  `Is a $0.05\ncoin\n[cheap?]` - "easy win" read as a promise of gains.
- **The site poster is the same file.** When a cover is re-done here and the
  user uploads it by hand, write the long cover straight to the site's
  `public/images/videos/<slug>.webp` (WebP, quality 88, as
  `fetch_video_poster` does) and match the site's `title` to YouTube's -
  see `docs/publish/site.md`.

### The third batch: miners-ai, perpetual futures, quantum, proof of stake (2026-10-26)

- **Zoom toward the far edge to move a centred subject away from the type.**
  Scaling past cover (1.25-1.4x) and anchoring the crop to one side slides
  the subject the other way while it stays whole: the coin left of "NO
  EXPIRY DATE?", the sphere left of "IS BITCOIN QUANTUM SAFE?", the padlock
  right of "MINING OR STAKING?". Check the subject's far edge still fits.
- **Dark ink only on a flat light ground (studio white), never on a busy
  bright one.** Proof of stake first set dark rows on the yellow circuit
  board and the editor found them hard to read. The fix: white rows, with only
  the *empty* board behind them shaded (a horizontal mask, 70% black easing
  to 0 over 220px before the padlock), and on the Short the blur fill dimmed
  to `dim=0.45`. The subject is never darkened.
- **A plate colour has to differ from the ground.** Yellow on the yellow
  circuit board disappears; red holds.
- **A Short whose subject fills the full height takes a straight 9:16 cut**,
  no bleed (the quantum sphere); put the rows on whichever half the subject
  leaves free.
- **Text under a centred subject is centred, with a real gap above it**
  (`_headline(..., align="center")`, new). The miners-AI cover first set
  two left-aligned rows at the plain cover crop and they ran into the palms;
  the editor flagged it. Lifting the picture 120px and continuing its own
  smooth bottom edge underneath gave the rows clear ground. Lift only when
  the top has spare room - at 220px the card's frame hit the top edge.

### When the Short wins and the long does not, the long borrows the Short's fact (2026-10-26)

The halving long sat at 4 views in 15 days while its Short ("Why Was Half of
All Bitcoin Mined in Its First Four Years?") took 335 at 89% viewed - and
already linked to the long. The long's cover asked a jargon question
("Why does Bitcoin cut its pay in [half?]") and its title was a 66-character
generic. Both now carry the Short's fact: `Half of it\nmined in\n[4 years]`,
title "Bitcoin Halving Explained: Why Half Was Mined in 4 Years". Check the
pair's Short before rewriting a weak long - it is the cheapest evidence of
what the audience wants from the subject.

- **A Short whose subject starts high leaves the headline a sliver.** The
  straight 9:16 cut put the coin's rim 29% down and the rows set small. A
  wider 3:4 cut, scaled to the width on the bottom with `bleed_portrait(...,
  fill="blur")`, lowered the coin and doubled the rows.

### "Text too small" on an old cover: same words, our format (tinnitus AirPods, 2026-10-26)

- The words stay ("The warning [everyone ignores]") and only the layout
  changes, per the rule above: four forced rows, the plate on the last word.
- **The source had been pruned from the stock cache.** Re-fetch a Pexels
  photo by id: `stock._get("https://api.pexels.com/v1/photos/<id>", {})`,
  then `stock._download(p["src"]["original"], <the path the script names>)`.
- A bright, warm background (the yellow sweater) is too light for white
  type: shade only the empty side behind it, as on proof of stake.
- On the 9:16 cut the ear sat just below the middle, so the bottom band put
  the rows across the AirPod; the dark hair above took them instead.
- **Slide the picture and continue its flat backdrop sideways** (noise
  canceling, new tinnitus): when the subject fills the frame or sits dead
  centre, slide it toward one edge and fill the gap with one column of its
  own backdrop (teal, grey wall) feathered 200px in - `_slide` in those two
  project files. Same idea as `bleed_portrait`, horizontal. The old covers
  slid with `shift` and laid black; continuing the backdrop keeps the
  picture's colour and lets dark ink sit on it.
- Two more source photos had been pruned from the stock cache (Pexels
  3757028, 8638769) and were re-fetched by id.

### A photo instead of a drawn dial (stress, 2026-10-27)

The editor replaced the stress-meter dial cover with a photo of a stressed
woman at a laptop (Pexels 4226218) - the person-in-the-situation rule again.
Two notes: **sliding her right to widen the white wall pushed the laptop out
of frame**, so the plain cover crop with five short rows won; and **on the
Short her hair touches the photo's top edge**, so `bleed_portrait`'s edge fill
streaked brown - fill with the wall's flat colour sampled from an empty
corner instead, feathered into the hair.

## Forced rows widen their column by 1.38 - pass the edge over 1.38 (2026-10-27)

`_headline` widens `col_w` by 1.38 when the rows are forced, so passing the
card's left edge as the column put "NORTH KOREA" across the `blindsign`
card on the North Korea cover, and lowering `size` changed nothing. When the
type has to stop at an object, pass `(edge - x_text - gap) / 1.38`.
`thumb_image` must be a still: a clip failed in `cv2.imread` after the MP4
had rendered, and `render_long` now refuses one before synthesis.

### Draw a beat cover at a settled reveal, never mid-fade (2026-10-29)
A cover built from `Beat.draw(t)` freezes whatever the animation is doing at
`t`. The prediction-markets Short cover sat inside the `shares` 62c->62% morph
and the outcome fade, so "62%" and "RESOLVED YES" shipped half transparent and
unreadable. Pick `t` after the last reveal's settle time and look at the
frame at full size. When the long form's cover card already reads, reuse it
for the Short: scale it to the frame's width, stacked wordmark / card /
headline (`projects/crypto-short/prediction-markets.py`, `thumbs`).

### A drawn beat card is noise at 320px; the real logo is not (2026-10-30)
The Binance-hack long cover first carried the finished `sweep` card, as the
first North Korea pair carried `blindsign`. Beside the top three results for
"binance hack explained" at 320px (Meet Kevin, Hidden Economy, ABC) its
five boxes and small labels were unreadable, while the flag was the only
thing on the page saying "North Korea". Binance's own site card replaced
it: flag plus tile reads as who and whom before a word. A beat card makes a
cover only when it has one large element; a multi-box beat stays in the
video.


## A session's cover leads with whatever a viewer would click: a real sound, or else the exercise (settled 2026-11-03)

`render_session_thumb(headline=..., pattern=...)` has two slots, the big
`headline` and the small orange `pattern` chip. Which goes where depends
on the session's name:

- **The name is a real sound people know** ("Bird Chirps", "Rain Sounds",
  "Cat Purring", "Waterfall"): the name leads, the exercise goes in the
  chip ("5-in, 5-out breathing"). The sound is itself a reason to click.
- **The name is invented or abstract** ("Nebula Pulse", "Star Drift"): the
  exercise leads in big letters ("4-7-8 Breathing") and the name goes in
  the chip. An abstract name tells a viewer nothing about what they will
  hear.
- **No breathing exercise:** the sound leads alone.

The test for a name: would someone type it or picture it? "Bird chirps"
yes, "nebula pulse" no.

The editor's call after the Nebula Pulse Test & Compare (E10). Studio
called it inconclusive, but the exercise-first cover took 52.3% of watch
time against 47.7% for the name-first one. That is weak evidence, so this
is a convention, not a measured win, and no further session-thumbnail
test is planned.

## A list video's cover can be a stranger, so the click is the list (2026-11-04)

For "Richest Crypto Billionaires 2026" the editor replaced the CZ cover with
an AI image they supplied - a man fanning cash in a car, no real person -
because the click should be *to find out who is on the list*, which a named
face on the cover answers. Rows: "Who are / crypto's / [richest?]", the
same question on both covers. An editor-supplied AI image needs no credit;
it lives with the video's assets (`assets/crypto/billionaires/`).

## The subject in front of the headline: `subject_front` (2026-11-05)

Draw the headline as usual, then lay the picture's subject back over it:

```python
before = im.copy()
T._headline(im, "Who owns\n[Telegram?]", ...)
im = T.subject_front(im, before)
```

The type passes behind the head - the cover's version of the `behind` beat,
and it makes the person and the words one picture instead of a caption on a
photo. The matte is cached by content, so trying another headline is free.

**It can hide the word the click depends on.** On the Durov test cover the
person in the left chair covered "TEL" of TELEGRAM. Run the three checks
after it, and move the headline (`band=`, `margin=`) or pass `amount=0.6`
to let the type show through, before shipping a cover where a face sits on
the title's key word.

## The editor's own image, and the catchier question on both (2026-11-06)

For `random-tokens-in-wallet` the editor supplied the cover picture (an
AI-generated stranger holding out coins, no credit owed, kept in
`assets/crypto/random-tokens/`) and asked for the Short's words on the long
cover too - "Free crypto from a stranger?" over the long's own question,
because it is the catchier one. When the pair's Short question is the
stronger hook, both covers carry it; the long form's search phrase is the
title's job, not the cover's.

**`bleed_portrait` streaks a subject that touches the top edge.** The
stranger's head meets the source's top, so continuing that edge upward
painted a skin-coloured column up the Short cover. On a dark studio
portrait use the picture's own near-black as the ground and feather the cut
hairline into it over ~110px instead (the Short's `thumbs()`).


## An arrow and a ring on the named thing (2026-11-08)

The tokenized-stocks covers' first version (the site's hands on a tablet,
"TOKEN OR SHARE?") was turned down; the editor asked for "something new,
maybe using arrows white or red pointing on something", on a picture they
picked: a Tesla Supercharger's lit wordmark on black (Pexels 258083). The
cover that shipped is the real named thing on its own black, the video's
question in three rows in the empty space, a **ring round the word the
video is about** and a **curved arrow from the question to it**.

- `thumb.arrow_layer` / `thumb.ring_layer` draw them on RGBA layers, scaled
  per aspect (16:9 width 18, head 52; 9:16 width 26, head 74), the arrow
  with a soft shadow. `_arrow` is the older fixed-weight callout arrow.
- **Drawn at 4x and box-filtered down** (the editor, same day: "make it
  and also the arrow good quality, currently there are some issues in the
  details"). Pillow does not anti-alias `line`, `ellipse` or `polygon`:
  the first pass had stepped edges and notches where a thick curve's
  segments joined. The shaft is now overlapping discs and the ring a cut
  ellipse - check both cropped at 2x, not at feed size, where they hide.
- **Give the ring room**: ~70px clear of the word each side on 16:9, ~90 on
  9:16, ~55-70 above and below. ~30px read as crowding the letters. Leave a
  gap between the arrow's tip and the ring, too - touching reads as a slip.
- **White on a red subject.** A red arrow crossing a red object vanished on
  the draft sheet; pick the colour the subject is not.
- The arrow starts under the question and ends just outside the ring - the
  eye reads question, arrow, thing, in that order.
- The pair shares the picture and the question (`Do you own [this?]`), the
  Short with the charger full width at the bottom and the arrow coming down.

## Cover styles are a choice, and every video says which (2026-11-08)

The editor, after the arrow covers: "we dont need ab testing or force one
type of thumbnails, we should pick whichever fits better to the current
topic and image, just we need to be able to have different versions and
also when we run views audit to be able to say if video with arrow
thumbnail or just text has more or less views and clicks."

So **no style is the default.** Pick the one the topic and the picture
want: an arrow and a ring when there is one named thing in the picture to
point at (a wordmark, a coin, a line on a page); a picture and the
headline alone when the picture already says it; a drawn beat when the
subject has no photograph. Building a second version (`thumbs(marks=False)`,
`--thumb-plain` in `tokenized-stocks`) is fine when the choice is close -
show both and let the editor pick.

**Every crypto and tinnitus long form and Short sets `COVER_STYLE`** next
to `DEMAND`, to the style of the cover that shipped:

| `COVER_STYLE` | the cover |
| --- | --- |
| `"text"` | a picture and the headline, no marks |
| `"arrow"` | an arrow and/or a ring pointing at something in the picture |
| `"beat"` | a drawn graphic from the video as the cover |
| `"tiers"` | a drawn tier board, big icons in graded rows (a ranking; 2026-11-19) |

`script_check` flags a script without it, or with a name not in that list
(`COVER_STYLES` in `tools/script_check.py` - add a new style there and
here). Scripts built before 2026-11-08 have no tag; the review reads their
cover by eye, and almost all are `"text"`. If the editor swaps a cover
after publishing, change the tag in the same commit.

## The cover's picture stays on the cover (2026-11-11)

The editor, on the one-ear pair: "remove the thumbnail from the videos,
you can keep the image as thumbnail but it gets very repetitive and
boring." The first cut ran the cover's picture (the site's half-lit face)
three times inside the long form - an `isolate` in the hook, the `behind`
word, the disclaimer - and once in the Short. **The cover's picture is the
cover only**: the viewer has already seen it in the feed, and seeing it
again inside the video is a repeat, not a payoff. Pick other pictures for
the shots, including the disclaimer's `stillclip`.

**On tinnitushelp.me the cover's text says "tinnitus"** (same day): the
first one-ear cover read "Only in one ear?" and the editor asked for the
word. It is what the viewer typed; "Tinnitus in [one ear?]" carries it.

## A short headline takes two rows and highlights its noun (2026-11-12)

The editor on the `hardware-wallet` Short cover ("CAN A THIEF / TAKE /
[IT?]"): "weird formatting for the text, weird gaps... we dont need 3 rows
for so little words and such a big gap between words, also the highlighted
word is it which is bad, better thief". Three rules, all checked by
`script_check` as `cover-headline` except the last, which is in the code:

- ~~**Six words or fewer: two rows.**~~ *Replaced 2026-11-20 by "The
  headline is one stacked block" below: the holes beside short rows came
  from ALL CAPS Arial Black set flush left, and a centred Title Case stack
  has none.* The rule still binds a cover drawn with `_headline`.
- **The accent goes on the word that names the subject or the stake** -
  a noun or a strong verb. Never a pronoun, an article or an auxiliary
  ("it", "one", "this", "you", "is", "do").
- **Word spacing is 72% of the font's own** (`_headline(word_gap=0.72)`,
  the default from today). The display face's space is as wide as a
  letter, so a row with a one-letter word in it read as separate words.

## No cover style three videos running; three new directions (2026-11-13)

The editor on the `what-makes-tinnitus-worse` cover (a ring and an arrow on
a steaming mug): "the circle and arrow is being overused, its 3rd video with
such thumbnail in a row, we need more variations to see what works. Try
different approaches, view competitors and what works. You can use the
cutout effect and add text with depth or different formats of thumbnails
with text or vectors."

**The check:** `script_check`'s `cover-rotation` flags a `COVER_STYLE`
equal to both of the two previous videos' on the same channel and format.

**What the search's winners do** (pulled with `yt-dlp ytsearch12:` on four
related searches, 2026-11-13): Dr. Berg 2.2M (red sound waves into an ear,
STOP RINGING), Doctor Cliff 1.5M (a face, YOU'RE MAKING YOUR TINNITUS
WORSE!, red zigzags), Dr. Berg 1.1M (a woman holding her ear with a red
glow). One person in discomfort, a red "ringing" cue and one huge word. The
coffee-specific covers sit at 7-17k. We have no presenter, so the person is
a cut-out stock photo.

**Two new styles** (`COVER_STYLES`):

| `COVER_STYLE` | the cover |
| --- | --- |
| `"cutout"` | a cut-out subject (`core.vision.cutout`) in front of extruded type |
| `"vector"` | a drawn scene of cut-out objects and vectors (a police line-up) |

**The pieces** (`longform/thumb.py`):

- `extrude_text(size, text, xy, font_size, face, side, depth, direction)` -
  a word as a solid block with a shaded side face and a soft drop, drawn
  at 2x. Measure first with `text_box()`: Arial Black at 200px is ~930px
  wide for "WORSE?", and the first draft ran two words off the frame.
- `sound_rings(size, centre, colour, radii)` - concentric glowing rings
  from a point; behind a head they are the drawn "ringing".
- Crop a cutout to its alpha's bounding box before sizing it: the matte
  keeps the photo's full canvas, and a person placed by the canvas lands
  half off the frame.
- A frame from a stock clip makes a good cutout when the photo search has
  nothing standing (the line-up's wine glass is 7686970 at 22s, brightened
  2.2x before matting, the pour and the reflection cut off by rows).

`what-makes-tinnitus-worse` (`cover()` in the long script) draws three
directions for both formats - `cutout` (the woman, rings, WORSE?), `lineup`
(mug, "?" silhouette, wine glass on a height chart, WHO'S THE [CULPRIT?])
and `overturn` (the mug beside NOT THE / COFFEE?) - and `--thumb` writes
all three plus the recommended one as the plain `-thumb.jpg`.

### The verdict: cutout ships, the line-up is a format, the overturn is out

The editor, the same day: "The cutout (woman, worse) is the pick for this
video but the line up is very good too, keep for future videos as format.
The coffee one is not that impressive."

- **`cutout` shipped** on `what-makes-tinnitus-worse`, both formats.
- **The line-up is now `thumb.lineup_cover(suspects, headline, portrait=,
  rows=)`** - 2-4 suspects as `(cutout, height)` with `None` for the "?"
  silhouette, a height-chart wall, numbered plates, the headline over it.
  `COVER_STYLE = "vector"`. Reach for it on any "which one is it?" topic
  (triggers, scams, coins, habits) - and use it on a coming video rather
  than letting it sit, since it has not been tested in the feed yet.
- **An object beside big 3D words does not carry a cover.** The mug
  next to NOT THE / COFFEE? read as a product shot with a caption. A person
  in discomfort, or a staged scene with a mystery in it, did.

## A cover is written once (2026-11-17)

The editor, after `stablecoin-interest`: "we have duplicate thumbnails, this
happened last time too". `thumbs()` in that script and in
`what-makes-tinnitus-worse` saved the pick as `-thumb.jpg` and then every
direction, the pick included, as `-thumb-<style>.jpg` - so the pick sat on
the Desktop twice. Now `thumbs(out)` writes the pick at `out` and nothing
else; `--thumb-variants` writes the *other* directions beside it for
choosing. When the editor picks, delete the losing direction's code and
files in the same commit. `tests/test_covers.py` fails the old pattern.


## The cover adds to the title; it does not repeat it (2026-11-17)

From the 11-17 review (`videos-performance/history/2026-11-17.md`),
applied on the editor's yes. **Every tinnitus explainer cover since 09-20 is
a stock person holding their head plus the title as text** (New Tinnitus,
What makes worse, One ear), and the 11 tinnitus explainers with 500+
impressions all sit at 0.23-2.3% CTR, against 4.9% for the sessions on the
same channel. The one explainer above 5% with real impressions, GTA 6
(8.56% on 6,577), put a *different* question on the cover ("WILL GTA 6 HAVE
CRYPTO?") from its title ("What Is Dacity Coin?"). One video, so this is a
lead, written down because it costs nothing and the market works this way.

- **Title and cover split the job.** The title is the search phrase
  (`longform.md`); the cover is the second half of the promise - the
  stake, the surprise, or the Short's catchier question (the 11-06 rule
  above already did this for `random-tokens`). Still a question or a
  claim, still never the answer.
- **A list video puts its number on the cover**: "5 THINGS" / "RANKED", in
  the accent. The numbered list is what the standouts carry
  (`demand/tinnitus.md`, 11-17 branch).
- **No stock person holding their head on a tinnitus cover.** It is the
  look of every tinnitus video on the platform and of our own lowest-CTR
  covers. Use the thing itself (a coffee cup, a concert, an audiogram, a
  drawn ear-to-brain line), a named person, or a drawn number.
- **Do not compare cover styles until a cover passes 1,000 impressions.**
  At 70 median impressions (arrow, 11-17) no style can be judged. The only
  clean comparison at our reach is Studio's Test & Compare, set up by the
  editor in Studio on a video that already draws impressions.

## A ranking's cover is the board, with the top row asked (2026-11-19)

`tinnitus-treatments-ranked`: the search's treatment rankings (Doctor Cliff
303k, Treble "WORST / BEST" 68k, Treble "BEST EVER?" with a device ticked
and a supplement crossed) show the products themselves with marks. Two
directions were built: `tiers` - four graded rows (STRONG / YES / MAYBE /
NO), big icons only, the top row empty with a "?", TINNITUS [TOP TIER?] -
and `cutout` - a supplement bottle crossed and a hearing aid ticked,
TINNITUS [BEST & WORST]. The board carries no small text, so it survives
320px where a beat card does not ("A drawn beat card is noise at 320px").

**Translucent fills on an RGBA image replace its alpha, they do not
blend.** The first board drew `fill=col + (34,)` straight onto the ground
and every row came out solid, hiding the top row's yellow "?" in its own
yellow. Draw translucent shapes on their own layer and `alpha_composite`.

### The board carries the video's cards, not loose emoji (2026-11-20)

The editor picked the `tiers` cover and asked for "the cubes from the video
with the text" in place of the emoji ("you can blur some of them or leave
as it is"). Each row now holds two of the video's own cards (icon + label,
the beat's dark card and row-coloured edge) and, where the row has more, a
third blurred and clipped at the board's edge. **Every card shares one
label size** - the largest at which every sharp card sets in two lines -
because per-card fitting made "Supplements" visibly smaller than "CBT".
Size the card's icon and padding by its width too, not only its height, or
9:16's tall rows leave no room for the label. The cut-out direction was
deleted with its code (`cover()` in `projects/tinnitus-long/
tinnitus-treatments-ranked.py`).

## The headline is one stacked block (2026-11-20)

The editor, on the `tinnitus-treatments-ranked` tier cover: "the thumbnail
text is overlapping the tierlist, make it 3 rows and align it. Generally our
thumbnails have thinner text in less lines ... Find the best format for the
text ... Check the diary of a ceo, they have good example."

**What Diary of a CEO does** (their 16 latest covers, read 2026-11-20, 5-10M
views each): every headline is **three or four short rows**, **Title
Case**, **centred as one block** on its own axis, in a **heavy grotesque
with tight tracking and leading** (rows nearly touch), white with a soft
shadow, and **one word or short run on a red plate that hugs it** ("Is A
[Lie]", "They're / [Lying] / About AI"). The block takes about 40% of the
width and over half the height, between the two faces. At 320px it is the
one thing that reads. Ours was two wide rows of ALL CAPS Arial Black with a
padded plate, at a fixed size: thin-looking at feed size, and on this cover
the plate ran into the board.

**The renderer: `thumb.stack_headline(im, rows, box)`.**

- `rows` as written, Title Case, one `[run]` on the plate:
  `["Tinnitus:", "What's", "[Top Tier?]"]`.
- `box = (x, y, w, h)` is the empty side of the cover, **ending a gutter
  short of the subject or the board** - the block is sized to the largest
  that fits it, so it can never run into the picture.
- SF Pro Display (`SFNS.ttf`, weight 800, width 96, display optical size;
  Helvetica Neue Bold where it is missing), tracking -0.015 em, leading
  1.0, kerning kept. Centred by default (`align="left"` exists).
- `script_check`'s `cover-type` flags a long-form cover still set with
  `_headline` (from 2026-11-20).

**The plate is red or yellow - whichever sits better on the picture**
(2026-11-21, the editor: "we can switch between yellow and red boxes
depending on what matches better. No need to always be red").
`stack_headline(..., accent="yellow")` sets the plate yellow with black
ink (`STACK_PLATES`); a ring and an arrow on the same cover take the
plate's colour. Yellow is the crypto channel's own colour and reads on a
warm or grey photo; red fights a red subject. Render both and pick at
320px. First yellow stack: `hardware-wallet`'s replacement cover.

**Balance the rows: the widest row sets the size.** "What's / [Top Tier] /
For Tinnitus?" set at ~80px because "For Tinnitus?" was wide; "Tinnitus: /
What's / [Top Tier?]" set at ~115px in the same box. Write the rows so the
longest is short, and put the plate on its own row when the run is the
stake. Check the cover at 320px beside a DOAC cover and the search's top
three before handing it over.


## A losing direction can fit an older video (2026-11-21)

On `optimizely-hack` the editor picked the drawn cover (the relay's two
cards, EVERY SCREEN [AGREED]) over the real Ledger in a hand with a ring
and an arrow - and moved the arrow direction to the earlier
`hardware-wallet` long form, with that video's own words restacked: DO
YOU / [NEED] / ONE? on a yellow plate, the ring and arrow yellow too
(`projects/crypto-long/hardware-wallet.py`, `thumbs()`, swapped in on
YouTube after publishing). Its `COVER_STYLE` stays `"arrow"`. The arrow
leaves from under the type's bounds (`stack_headline` returns them), so
it never crosses a letter.

When a direction loses, ask whether it fits a published video whose cover
is weaker before deleting it. The Ledger in a hand also appears inside
`hardware-wallet` (the COLD `behind` shot) - an exception to "The cover's
picture stays on the cover" the editor chose; new videos keep the rule.


## A session named for an animal shows the animal (2026-11-24)

The cat purr session (`DQohsxR94NQ`, 09-28) shipped before session covers
carried a picture of their sound: an amber nebula with a small cat emoji.
The editor: "it doesn't really match the cat purr theme". Re-covered with a
tabby asleep under a knitted blanket (`session_looks/cat_purr_comfort.py`),
picked over a brighter calico because the blanket says comfort. Note
before crediting the cover with any change: the old one already had the
channel's best CTR (15% on 80 impressions in 30 days). Its reach was the
problem, not its clicks.

- **The face goes in the lower left, clear of the headline and the ring.**
  `render_session_thumb(block_y=56, scrim_to=0.5)` lifts the headline and
  keeps the left-side scrim off the face.
- **A two-word name on one row:** `max_rows=1, col_frac=0.56`.
- **Neutral type over a warm photo:** cyan fought the fur, so the plate and
  number are `accent="sand"` and the headline `head_ink=(244, 236, 222)`.
  The editor asked for "a better neutral colour" than white and cyan.

## A session cover can frame its look differently from the video (2026-12-04)

The session cover puts its ring at 0.73 of the width and a scrim under the
headline. A look composed round a centred guide loses its subject there: the
first Soft White Noise cover was white birches in the video and plain grey at
320px. `SilverBirchCover` (`session_looks/silver_birch_66.py`) is the same
look with the clearing moved under the number, the lit trunks between it and
the headline, and the colour and brightness lifted. Look at the cover at
320px first; if the subject is gone, subclass the look for the cover. A
three-word headline on the Short takes `size=150`, which stacks it in two rows.

## A Short's cover keeps everything inside the 3:4 band (2026-11-25)

TikTok's profile grid shows a 9:16 cover cut to 3:4: 240 px go off the top
and 240 px off the bottom of a 1080x1920 cover (the editor: "in tiktok the
thumbnails are shorter than youtube so we need to position them always in a
way that we dont crop the text and important graphics"). The OktAI Shorts'
first covers put "MISTAKE 1" at y 120 and lost it on the grid.

- **Every Short cover, every channel:** the headline, the card or subject and
  any badge sit between y 240 and y 1680. Only background, and the body below
  a face, may run into the outer bands. One cover serves YouTube and TikTok.
- **Check every cover with `tools/short_cover_check.py`** (all channels; it
  flags type and plates in the cut bands and writes the 3:4 view beside the
  cover), and in TikTok Studio's "Edit cover", whose "Preview in profile" is
  the crop. The lines are `longform.thumb.SAFE_TOP` / `SAFE_BOTTOM`.
- The shared renderers keep to them: `render_short_thumb` already did; the
  tinnitus session Short (`render_session_thumb_short`) set its headline at
  y 134 and now starts at the safe line, with the ring lowered to 0.60.
- **Get it right before scheduling:** TikTok refuses edits to a scheduled
  post ("Scheduled posts cannot be edited"), so a wrong cover means deleting
  the post and scheduling it again.

### A prop from the story (2026-11-29, lost-wallet)

When the recent covers already show devices beside stacked headlines, try an object from the opening scene. On lost-wallet the headline is printed on a railway lost-property tag attached to the device. Compare at 320 px alongside the channel’s recent covers.

**Keep the long cover's bottom right corner clear** (2026-12-09, claude-vs-whales):
YouTube's duration badge covers about the last 125 x 60 px of a 1280x720 cover
(from x ~1155, y ~610). A headline along the bottom edge ends before x ~1100.
