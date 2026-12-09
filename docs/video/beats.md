# The drawn beats

The drawn-graphic library both formats share - `bars`, `grid`, `steps`, `split`,
`checklist`, `compare`, `logos`, `chapter`. Rendering quirks that cost a re-cut
live in `troubleshooting.md`.

## The drawn beats carry the video

The arithmetic is in the strategy doc and it is the whole design: ~30 shots
against the 3–5 photographs a post actually has. Beats are not decoration here,
they are the majority of the runtime.

`chapter` · `checklist` · `stat` · `compare` · `quote` · `bars` · `grid` ·
`steps` · `timeline` · `chart` · `map` · `anatomy` · `spectrum` — in
`longform/beats/`. The first six share a content column left and
a picture column right; `grid` and `steps` span the full width. Video clips
(`Shot(clip=...)`) and the end-screen sting are the two things that are not
beats; see `longform/clip.py` and `longform/overlay.py`.

- **Vary the layout across the channel, not just within a video.** The editor's
  note on the mining rig cut was that every list in every video looks the same,
  and they were right: `checklist` and `compare` both set type in a left column
  with a ragged right edge, so a four-item list and a three-a-side comparison
  read as one graphic at a glance. Across fifteen videos that is the templated
  sameness the strategy doc says gets a channel suppressed. **The fix is
  silhouette, not decoration** — a different typeface or accent changes nothing;
  a layout with no left column and no ragged edge changes everything. Before
  building, list the beats you have chosen and check you are not using the same
  two shapes four times. Vary the item counts too.
- **`grid` is for a *set*; `checklist` is for a set with verdicts.** Cards across
  the full width, three to a row from five items up, two below that. Nothing is
  ticked or struck — if items need verdicts, that is a checklist. Each card takes
  an optional second line, which is where the wide layout pays for itself: "8 GB
  of memory" is far more useful with "enough for any mining OS" under it, and a
  list row has no room for that.
- **`steps` is for a procedure, and order is what it shows.** A numbered track,
  four or five nodes. This is the `timeline` the strategy doc listed and never
  built. "Install the drivers, install the miner, join a pool" as a checklist is
  three unrelated facts; on a track it is a sequence, and a how-to video is
  mostly sequences. **Numbers are right here and banned on a chapter card**, and
  the two are not in tension: a numbered agenda tells the viewer they are being
  lectured, a numbered sequence *is* the content.

  **`steps` takes a flat list of strings, and it is the one beat in this
  family that does not take `(label, note)` pairs.** `grid` does, `diagram`
  does, `timeline` does, `callout` does - so writing a `steps` payload as
  pairs is the obvious mistake, and it was made twice in one run
  (`first-bitcoin-transaction`, 2026-10-02). A two-tuple there is read as
  `(text, emoji)` and the second element goes straight to `emoji_image`,
  which raises `emoji 'real computing time, spent' rendered empty - not in
  the font`. The message names the *payload* rather than the beat, which is
  what makes it slow to read. **A step has no second line at all**, so each
  node has to say the whole thing itself - and if the content genuinely
  needs a sub-line, the beat wanted was `grid`.

- **`logos` is the beat for named brands, and it is not optional when the
  script names them.** thecrypto.wiki owns 27 exchange cards in
  `public/images/exchanges/` — full-bleed brand tiles, not transparent icons —
  and a script that reads "Coinbase. Binance. Crypto.com." over a stock photo of
  a trading desk is asking the viewer to hold three names in their head for no
  reason. One caption per tile times the reveals. A third element per item adds
  a tick or a cross into the tile's corner on a black disc, so the beat can be
  two-phase exactly like a checklist — which is what keeps a lineup an open
  question rather than a table. **It raises on a missing logo** rather than
  drawing an empty tile: PancakeSwap is not in the library and the first build
  drew a blank card and said nothing.
- **`compare` takes `name_columns=True` and usually should.** With it, each
  heading becomes its own revealed item, so the order on screen is the order in
  the mouth: "Centralized", three items, "Decentralized", three items. Without
  it both headings are painted at f=0 and the viewer has to work out which
  column the voice is on — the editor's note was that a comparison must never ask
  them to interpret, and they are right. Write the heading as its own caption
  chunk. It is opt-in only because the shipped mining-rig cut is written
  against the old reveal count.
- **Three `grid` cards go in one column, not a 2x2 with a hole in it.** Handled
  automatically now; four still take the 2x2, which is a complete rectangle.
- **The split layout is why this is sharp.** A 900px source — the site median —
  in a 660px picture column is a *downscale*. Full-frame photos are the only
  place the upscale ceiling bites. **Do not "fix" a beat by giving its picture
  the full frame.**
- **`compare` is the beat to reach for first** when the article has an "A vs B"
  in it. 16:9 is a bad shape for a list and a very good one for a comparison.
  **It reveals the whole left column, then the whole right one** — the first
  version alternated sides and that can never match the voice, because a script
  covers one column and then the other. Interleaved, the second column started
  filling while the narration was still on the first, which reads as the graphic
  being out of sync. Write **one caption chunk per item, in column order, with
  no lead-in sentence inside the beat's span** — a spare sentence in front eats
  reveal 0 and shunts every item one line late. Three per column beats two: two
  looks like a stub.
- **`stat` is the best value per second in the format.** A figure spoken and not
  shown is a figure not remembered. Use it for the one number that matters, not
  every number in the paragraph.
- **One caption per item — and this is every beat, not just `compare`.** The
  beat's own sentence *is* the list: one caption chunk per reveal, in reveal
  order, nothing else in the span. `reveals` come from the caption starts of
  that sentence, so a line appears exactly as it is spoken. The quantum cut
  broke this on `steps` (a 5-node track under a three-chunk narrative sentence)
  and the beat filled in visibly out of sync with the voice — the editor's "the
  visuals don't match the script" note, three times in one video. A
  `name_columns` `compare` counts its two headings as reveals too, so its
  sentence is 8 chunks for 3+3 items. Write the beat sentence as the enumeration
  first, then the setup and payoff sentences around it.
- **A `checklist` needs a ~2.4s `gap` on its own sentence**, or the verdicts have
  nowhere to land and `mark_times` compresses to nothing.
- A checklist with every item ticked is a legitimate use — a procedure that ticks
  through. `satoshi-proof.py` uses it for the four verification steps.

## `compare` has no picture column, and now refuses one

**It raises on `picture=` as of the noise-canceling cut, where it shipped a
right-hand column printed straight through a photograph** — the editor's note
was that the second column "is generated over the image and is super messy",
and it was exactly that. Every other split-layout beat keeps its content in
the left half and the photo in `pic_box` on the right; a comparison uses
*both* halves by definition, so the two occupy the same pixels. Nothing
warned, because `make_beat` passes `picture=` to every beat and this one
simply drew both on top of each other.

The fix is a `ValueError` in `Compare.__init__` rather than a silent drop: a
photograph that was meant to be seen should fail loudly and get its own shot
beside the beat, not disappear. This is the same shape as `callout` taking
`photo=` instead of `picture=` — a beat that owns the whole frame cannot also
take the split layout's column.

## A struck item has to explain itself

**The editor's note on the quantum cut: a lone ✗ in a list is confusing —
"sometimes when we do this it is confusing. We need proper check for those
lists."** A cross draws the eye and then makes the viewer work out what it
*means*, and under a bare title ("WHAT A QUANTUM-SAFE SWITCH NEEDS") a struck
item read as "not needed" rather than "cannot be done". Two ways to fix it, pick
one:

- **Title the beat as the yes/no question the marks answer**, and with
  `flow=True` have the narration say each verdict out loud. `"CAN IT BE
  MIGRATED?"` with the voice reading "Doable. Doable. Doable. Never." makes
  ✓✓✓✗ exactly what was just said — the mark confirms the word, it does not
  carry the meaning alone.
- **Or make them all the same mark** — an all-✓ procedure, or an all-✗ list of
  faults — when the split is not actually the point.

The failure is a mixed list whose title is a noun phrase, so the marks are the
only thing saying which items are good and which are bad. Never ship that.

**An all-✗ list still needs a question for a title, and a noun phrase over one
is a double negative.** The Ethereum short shipped `WHAT THE FOUNDER CONTROLS`
over four items that were then all struck, which asks the viewer to read "what
he controls" and then subtract every line of it — the editor's note was that the
whole list was confusing. `CAN HE DO IT ALONE?` over the same four items fixes
it with no other change: the title poses the question, the crosses are the
answer, and no item has to be interpreted against its heading. So the rule
above is not only for mixed lists — **title every marked beat as the question
its marks answer**, and keep the items as plain noun phrases with the verdict
nowhere but the mark.

## The long-form checklist is a note card, typed in (2026-11-06)

The editor's note on the random-tokens cut: the list "is visually not
appealing - use bigger font, center them on the screen, make it look like
notes or use the typing effect, update it for future using too". The left
column of 52px items on an empty frame read as a slide. So a landscape
`checklist` with no `picture=` is now a **note card centred on the frame**:
a dark sheet with faint ruled lines and a margin rule in the brand colour,
each item **typed in at 96px behind a caret** on the chapter card's key
clicks (`typewriter`), its cross or tick landing in the margin and the
strike drawing through it. Default for every long form; nothing to pass.

- The typing starts on the item's caption and takes at most 75% of the time
  to the next one (`note_type_times`, shared with the key-click cues), so a
  short sentence types fast rather than running over the next item.
- Items still say their verdict in the narration (`flow=True`) or wait for
  it (`flow=False`), as below.
- About 32 characters is the longest item that keeps the card inside the
  frame at 96px (the first render, at 76px, still read small - 2026-11-06);
  past that the card widens to the frame's margin and the
  text is cut. Write the items as notes, not sentences.
- A checklist given `picture=` keeps the old column layout; a Short keeps
  its own vertical checklist.

## Checklist: two timing modes

**Long form: list, strike, list, strike (2026-11-25).** The editor on
`bitcoin-ponzi`'s closing checklist: it "first lists the points and then
stretch[es] them, this is confusing while they are being listed. Instead
list - stretch, list - stretch, one by one." So a long-form `checklist`
says each verdict in its own chunk ("A promised return? No.") and passes
`flow=True`; `script_check`'s `checklist-flow` flags one that does not.
The two-phase mode below stays for a Short that asks a real open question.

`flow=False` (default) is the shorts' original — every item appears unmarked, so
the list is a genuine open question, then the verdicts land together. It has a
payoff and needs a written pause.

`flow=True` marks each item as it is spoken, and exists for when the **script
carries the verdict itself**: "Not a court ruling." "Not a writing style." When
the narration is already saying no, holding the cross back four seconds puts the
picture behind the voice. Use flow when the narration tells, two-phase when it
asks. Third element of the payload tuple.

## `checklist`'s `flow` is a presentation choice — both modes are live on this channel

**Neither mode is the default to reach for. Ask one question first: does the
narration itself say the verdict on each item as it is spoken, or does it
only reveal the verdict afterward, as one reaction?**

- **The narration says it item by item → `flow=True`.** The silence short's
  checklist narrates "So earplugs make it stand out more. A soundproofed room
  does the same..." — each line *is* the verdict, spoken as its own claim, so
  marking it false the instant it is said matches what the voice just told
  you. Holding the cross back four seconds would put the picture behind
  words already spoken.
- **The narration states the claims flat, then reacts once → `flow=False`
  (the default, `flow` simply omitted).** The myths short's checklist reads
  three claims with no verdict attached to any one of them ("Only loud noise
  causes it. It always goes away on its own..."), so `flow=True` there marked
  each false before the narration had said anything was wrong — the crosses
  answered the question before the voice asked it. Two-phase leaves every
  item unmarked while all three are read, then lands the verdicts together in
  the pause after the last one, which is where a single reaction line
  ("Turns out, none of that is true") gets written in — see below.

**Decide this per section, not per channel.** Both shipped on this channel
correctly; the fault was never in the beat, it was in applying `flow=True`
as a habit rather than checking which shape that section's script actually
has.

**A reaction line can be written into the same sentence, timed for free.**
"Turns out, none of that is true" was added as a fourth caption chunk on the
same three-claim sentence, after the three real items. `item_count` reads
`len(items)` from the payload (3), so the fourth chunk claims no reveal slot
— it is just more words the voice says inside the shot's own hold, landing
in the pause where two-phase mode already draws its crosses. No new shot,
no marks= override, no timing math: the existing two-phase mechanism and an
extra chunk did the whole thing.

**A hinge into a plain-narration list belongs in the same sentence as the
list, not a separate one.** "So here are some real reasons" was prepended as
the first chunk of the sentence that names the causes, rather than shipped as
its own sentence with its own gap — cheaper, and it reads as one breath
rather than a title card announcing a list. This is the long-form hinge rule
("the beat's own first chunk also has to sound spoken") applied to a beat-free
line: any list a script hands the viewer cold benefits from the same fix.

## `bars` — the beat for a proportion

`payload: ([(label, fraction, value_text), ...], title)`. `stat` shows one
number and `compare` shows two lists; neither can show a **proportion**, and a
proportion is the one thing a spoken number cannot convey. "One point one
million coins" means nothing without the supply; drawn against 21 million it is
instantly legible and needs no second sentence.

## A number needs its own meaning on screen

`stat` shows one figure large. That works when the figure *is* the point ("0
times passed", "1.1M coins") and fails when it is a count of things the viewer
cannot see — a bare "5 / SIGNS TO ACT ON" tells nobody what the five are, and it
sits in one corner with the rest of the frame empty. If the narration at that
moment is naming items, use a `checklist` of those exact items instead. The rule
is the general one: **show what is being said, not a summary of it.**

## Fill the right column, always

A `stat` or a `quote` with no `picture=` is a short block on the left and 40% of
a 16:9 frame showing nothing. `Beat.EMBLEM` draws counter-rotating concentric
arcs there instead — deliberately abstract and low contrast, there to balance
the composition and give the eye something moving, not to mean anything. On by
default for `stat` and `quote`; a `checklist` or `compare` already spans the
frame and does not need it.

## A year never counts up — and `count=False` stops any figure whose partials read as facts

`Stat` animates numeric values, but suppresses it for a bare four-digit year in
1900–2100. "2009" racing from zero spends most of the beat showing 1200, 1780,
2001 — all plausible years, all wrong, and a viewer reads the wrong one as an
error rather than as an animation. Counting is for magnitudes, where the
intermediate values are obviously partial.

**A magnitude with a scale suffix has the same problem, and the renderer cannot
tell.** `$4B+` counting up shows `$1B+`, `$2B+`, `$3B+` — each a real,
plausible, wrong figure, not a partial. `$5M` reward shows `$1M`–`$4M`;
`1 minute` shows `0 minute`. Pass **`count=False`** on any such `Stat` — it is
the fourth positional in the payload: `payload=("$4B+", "LABEL", "note",
False)`. The rule of thumb: if a mid-animation frame paused on screen would read
as a claim rather than as "still loading", turn counting off. `1.1M coins`
(supply) is the case where counting *is* right — nobody reads `0.7M` as a real
supply figure.

## `compare` with two columns: `name_columns=True`, always, and name the column before its items

**Reinforced by the Ruja pair — the editor's note was that the bullets were read
without it being clear which side they belonged to.** Without `name_columns`
both headings are painted at `f=0`, so as the voice lists the left column the
right heading is already sitting there and the viewer is working out which one
the voice is on. With it, each heading is its own revealed item: the narration
says "On the slides," the heading appears, then its three items; then "And here
is what was real," the second heading appears, then its three. On screen the
order is the order in the mouth.

Write the beat sentence as **8 caption chunks** for a 3+3 compare — two heading
chunks plus six item chunks — and put `True` as the fifth positional in the
payload: `payload=(left_title, [l1,l2,l3], right_title, [r1,r2,r3], True)`. The
`name_columns=False` default only exists for the one shipped mining-rig cut
written against the old reveal count; every new `compare` uses `True`.

## Give a beat time to be read

A drawn beat whose sentence is short gets a shot that is gone in under two
seconds. If a beat carries the line the video is built toward, buy it a pause
with the sentence's `gap` — the outro's "Did they sign?" takes 2.40.

## `logos` groups, when the split is the point

`payload=(items, title, groups)` where `groups` is `[(heading, count), ...]`.
It puts a centred heading over each run and forces a single column, and the
heading arrives with its own first tile rather than at f=0 — same reasoning as
`compare(name_columns=True)`. Two crosses and two ticks in a 2x2 still leave the
viewer inferring what the sides mean; `CENTRALIZED` over the first pair and
`DECENTRALIZED` over the second says it. **Drop the per-tile labels when you
group** — with a heading standing over the pair, "they hold" under each card is
the same fact twice, and the column has less room than the grid did.

**Marks only exist for beats `build` knows carry verdicts.** `logos` was added
with tick/cross badges and they rendered perfectly in an isolated draw and never
once in a built short, because the mark times were computed for `checklist`
alone and `marks` stayed None. If a new beat takes verdicts, wire it into both
`crypto/build.py` and `longform/build.py`, and read the verdict as the item's
**last** element — a checklist row is `(text, ok)` and a logo tile is
`(slug, label, ok)`, so the cue builder's fixed unpack raises on one of them.

## The vertical `checklist` draws the brand background now

`ChecklistShot` was the last drawn object still painting the ruled drifting
grid — `int((f * 40) % 96)`, the whole-pixel step everything else in this repo
was fixed for. It was missed when `core/backdrop.py` replaced the grid
everywhere else, because `render_shots` builds it directly rather than through
`longform.beats`, so it never saw a `Brand.backdrop`.

The symptom that found it: a tinnitus short whose `checklist` drew a navy grid
and whose `bars` ten seconds later drew the brand's own loop, in one 44-second
video. **Shipped crypto shorts that use `checklist` will look different if
re-rendered** — that was accepted deliberately, since the grid was already
documented as removed from both channels.

## A `compare` heading has about 18 characters, and nothing warns you

"A room with quiet sound in it" clipped mid-word at the right edge of the
frame in the silence cut's first render, visible at 2:22 and invisible
everywhere else - the beat draws, the preflight passes, and the only way to
find it is to look at the frame. A heading is set at display weight inside
half the frame's width, so **roughly 18 characters is the ceiling**; the left
column can carry more only because it has the same budget and shorter words.
Shorten the label and leave the spoken hinge alone - "A room with sound" on
screen while the voice still says "a room with a low sound in it" is exactly
what the `(caption, spoken)` split exists for.

## Icons on `grid` and `steps`, and the emoji is the icon

**Built, and it closes the skill's own oldest open request.** A `grid` card
takes an emoji as a third element - `("Sound therapy", "makes it less
noticeable", "🌊")` - and a `steps` item takes one as a pair -
`("Hearing aids", "🦻")`. The editor's note on the myths cut was to put "small
image boxes or icons, vectors" under the listed items; an emoji is the only
icon set on this machine that is already licensed, already colour, and
already solved for the Apple Color Emoji bitmap-strike problem.

- **`core.vertical.emoji_image(char, height)`** is the shared helper, and it
  **caches by `(char, height)`** — a beat draws the same five glyphs on every
  one of its ~480 frames, so rendering a 160px glyph and LANCZOS-scaling it
  per frame is pure waste. Never mutate what it returns; fade a copy.
- **`out` is RGB, so an emoji goes on with `paste(im, xy, im)`, not
  `alpha_composite`.** The background pass returns RGB and
  `alpha_composite` raises on it. The drawn beats' `ImageDraw.Draw(out,
  "RGBA")` is an RGBA *draw context* over an RGB image, which is easy to
  misread as the image being RGBA.
- **On `steps` the icon replaces the numeral inside the node**, rather than
  sitting beside the label. A number and an icon competing in one layout is
  two systems, and the track itself already carries the order — which is what
  it was always for.
- **On `grid` the icon eats into the wrap width before anything is
  measured.** Laying the glyph in afterwards puts it over the last word of a
  label that wrapped to the full card.

**Two glyphs to avoid on this brand.** 🦠 is bright green, which the file
already records as the one hue that cuts hardest against both palettes; 🩺
renders near-black and disappears against a dark card. 🌡️ and 🫀 were the
replacements.

## Grid icons are 64px in landscape, not 46

A two-column `grid` card at 1920 is about 880px wide, and a 46px glyph in the
corner of it read as a smudge. The whole point of the icon is to be legible
*before* the label is. Portrait stays at 54, where the card is narrower and
the glyph is already proportionally larger.

## A five-item `grid` is better with no icons at all

**The rug-pull long form's `grid` shipped once with five glyphs — one per
pattern — and on a rendered frame every one read as a smudge.** With five cards
the landscape layout goes three-up then two, so each card is *narrower* than
the two-column case the 64px rule was measured on, and five different glyphs
means at least one lands grey or off-hue however carefully they are chosen.
The label plus the note line already carries the card; the icon is decoration
it does not need. **Reach for icons on a three- or four-item `grid`, drop them
on a five.** `diagram` and `steps` still take them — those nodes are wider and
there are fewer of them — but screen each on a frame, not in the editor.

## Screen an emoji against the card, not against your editor

**Three more glyphs failed the same way on the tinnitus plum, 2026-09-20.**
📢 (U+1F4E2) renders **silver-grey** and all but vanished inside a `diagram`
node - it was replaced with 🔆 (U+1F506), which is orange and reads instantly.
📵 and ⏰ both came back as muddy discs at `steps` icon size, and became 🚫
(bright red) and 🌅 (bright orange). The pattern is now unmistakable: Apple's
"object" glyphs are mostly grey plastic and its "symbol" glyphs are mostly
saturated, so **prefer a symbol over an object whenever the idea allows it** -
🚫 over 📵, 🔆 over 📢 - and check any new glyph on a rendered frame.

**The plug glyph (U+1F50C) shipped into the proof-of-stake short and all but
vanished.** It renders as a dark grey object, and on a near-black card at the
size a `grid` icon gets, there was nothing to see. This is the same failure the
tinnitus skill already records for the stethoscope (🩺, near-black) and the
microbe (🦠, bright green) — it just arrived on a different glyph, because the
check being made was "is this the right *idea*" rather than "is this legible on
this ground".

So the rule for both channels' dark palettes: **an icon must be bright and
saturated, or it is not an icon.** Yellows, golds and oranges sit with the
brand and read instantly; greys, browns and dark blues disappear. On the
proof-of-stake pair the survivors were 🔒 🎲 📦 🗳️ 💰 on the `steps` track —
two of them gold, all five legible before their labels — and the fix in the
short was 🔌 → 😴, which is brighter *and* says "offline" more directly.

Check it on a rendered frame, never on the character in a code editor, where
everything sits on white.

## A diagram goes on a pre-composed slide, not into a `Shot`

**Refinement of the rule above, found by shipping it wrong once.** Removing the
Ken Burns move is necessary and *not sufficient*. `Shot(image=DIAGRAM,
zoom=1.0, pan=(0,0), aspect=<source ratio>)` still rendered with the diagram's
title clipped off the top.

The cause is the cover/fit boundary. `PhotoShot` scales to **cover** the frame
and only falls back to a fitted panel when the source cannot reach that size
under `max_upscale`. The site diagram is 1000x667: covering 1920 needs 1.92x
against a 1.90 ceiling — close enough that it filled the width and then cropped
~90px off the top and bottom to make the height fit. A slightly smaller source
would have rendered fitted; a slightly larger one would have covered cleanly.
This one landed exactly in the gap, which is the worst place to be.

**So do not try to land in the gap. Take the frame out of the equation:**

```bash
.venv/bin/python tools/make_slide.py <diagram> assets/brand/slides/<name>.jpg --brand crypto
```

`tools/make_slide.py` centres the diagram on a 1920x1080 brand-coloured canvas
with a 6% margin and the brand hairline. The asset then bleeds off all four
edges *by construction*, so no crop is possible at any `max_upscale`, and the
diagram gets room to breathe rather than being read at the frame edge.

The general lesson, worth more than the diagram: **when a renderer has two
behaviours and a threshold between them, do not tune an input to sit near the
threshold.** Move the input clearly to one side — here by making the source
frame-sized, so "cover" and "fit" are the same operation.

In 9:16 none of this applies: use `ImageOverlay` and keep the footage moving
underneath. See the short's skill.

## The background behind a drawn beat is an asset, not a drawing

`assets/brand/backgrounds/`, named by `Brand.backdrop`, loaded by
`core/backdrop.py`. **tinnitushelp.me is `tinnitus-galaxy`** — a nebula
starfield the editor supplied, ping-ponged — and thecrypto.wiki is
`crypto-blackwater`.

### `Shot(backdrop=)` overrides the brand default per beat — use it to keep the water for the chapter cards only

**The rug-pull long form's note was that `crypto-blackwater` was the ground
under *every* graphic — six chapter cards and five drawn beats — so the water
stopped reading as a brand moment and started reading as "this channel has one
background".** `Beat.__init__` already takes a per-shot `backdrop` (it is what
`callout` and the split-layout beats pass a photo through), and
`crypto/build.py` and `longform/build.py` both forward `Shot.backdrop`. So:
pass the beats a still and leave the chapter cards alone — they have no
`backdrop=` and fall through to `Brand.backdrop`.

`assets/brand/beat-ground-crypto.jpg` is that still: a warm near-black bloom on
the gold ramp, generated. **The supplied-backdrop path covers, blurs 30 and
multiplies by 0.42**, so the source is generated bright (~L45) to land ~L19
behind type — measure the post-dim value, not the file. The water stays on the
cards; the beats get a ground that is on-palette but visibly *not* the water,
and the two together read as a system rather than a rerun.

**`tinnitus-galaxy` is gone too, and the brand is now `tinnitus-plum`.** The
galaxy shipped on the silence cut and the editor's note was simply that they
were not happy with it; what they asked for instead is "a high quality dark
purple background which makes the text pop and looks clean". `tinnitus-plum`
is generated - a near-black plum base, three very wide very soft blooms, the
standard vignette - at **L29.8 / S30.4**, and it is the one that got approved
after all four candidates were judged the only valid way, by drawing a real
chapter card and a real `compare` on each.

**The starfield failed the rule this doc already carried, and the file had
talked itself out of it.** "Soft, low-frequency only" was the rule; the galaxy
section argued the stars got away with breaking it because at 512px upscaled
3.75x their detail "turns to mush attractively". That was a defence of the
asset, not a test it passed - high-frequency detail behind type competes with
the type, and three rejections on this brand now all point the same way.
**Do not put content behind the words.** The other half of it is that
**clean is not flat**: `tinnitus-violet` was rejected for flatness, so the
blooms in `PLUM` are what stop it being a dark rectangle - they are simply too
wide and too dim to read as shapes.

**Three purples have now been rejected here** (`aurora` generated and the
wrong shade, `violet` a bright supplied gradient, `galaxy` a supplied
starfield) and all three assets are **deleted from the folder**, not merely
unreferenced - leaving one there is how a rejected background gets pointed at
by name a second time. `crypto-blackwater` is untouched; this change is
tinnitus-only.

**`tinnitus-aurora` is gone and must not come back.** It was a *generated*
purple mesh gradient, and it shipped on the AirPods cut after the editor had
already ruled that particular purple out in an earlier review. The asset is
**deleted from the folder**, not merely unreferenced — leaving it there is how
a rejected background gets pointed at by name a second time. Its spec survives
in `backdrop.py` as `_RETIRED_TINNITUS_AURORA`, renamed so it reads as an
example of `generate()`'s argument shape rather than as a live preset.

**Two supplied backgrounds have now been through here and the second one is
the lesson.** `tinnitus-violet` was a bright mesh gradient (**L89 / S201**)
that needed dimming to 0.55 before peach type held, and it still read as a flat
magenta wall — it lasted exactly one review. `tinnitus-galaxy` arrives at
**L27 / S242**, already inside the range the water (L23) and the old aurora
(L19) occupy, and ships at `pingpong(..., dim=0.92, saturation=0.80)`.

**So the useful test on a supplied clip is its luma before you touch it.** A
source that needs heavy dimming to take type is usually the wrong image rather
than an image needing grading — dimming a bright flat gradient gives you a
darker flat gradient, and the flatness was the actual problem. A source already
near L25 needs almost nothing and keeps its own depth.

The galaxy is also the first background here that is on brand **by subject**
and not only by palette: the app's own album is *Quiet Universe* and its
artwork is space, the same argument `longform/asmr.py` makes for its procedural
nebula.

**It breaks the "soft, low-frequency only" rule and gets away with it**, which
is worth knowing before somebody cites that rule to reject the next one. Stars
are high-frequency detail, and at 512px upscaled 3.75x they arrive as soft
points that read as texture. The test it passes is that its detail turns to
mush attractively — not that detail is allowed. A background with *legible*
content is still wrong.

This replaced a ruled grid that drifted behind every beat on both channels -
why it went, and the judder that gave it away, is in `troubleshooting.md`.

Three things about the asset design, all of which will bite if ignored:

- **Backgrounds are square and small (512x512).** One file serves a 1920x1080
  beat and a 1080x1920 one, scaled to fill and centre-cropped. Only viable
  because they are deliberately soft and low-frequency. **Anything with legible
  content in it does not belong here** — the type is the subject.
- **Sampled by timeline seconds, not by the beat's `f`.** Sampling by beat
  progress runs the whole loop inside every beat, so the background visibly
  changes speed at every cut. `Backdrop.at(t, w, h)` wraps absolute time, so
  motion is one constant rate across the video and carries through a cut.
- **Match the luma range**: the violet runs a mean of ~48, the water ~23. Much
  brighter and peach type stops holding against it, which is not hypothetical —
  it is what the violet source did at L89 before it was dimmed.
- **Judge a new background by drawing a real beat on it.** The mean tells you
  almost nothing about whether type reads. And **`backdrop.get()` caches by
  name**, so rendering three candidate variants under one filename silently
  compares the first against itself three times — give each variant its own
  name or the comparison is worthless.

Generated backgrounds loop because every element travels a **closed circular
path** whose period divides the loop. Footage cannot, so `pingpong()` does it
the other way — forward then reversed — which is only invisible on subjects
with no arrow of time. Water, smoke, cloth. Measured on the water: the seam is
2.91 against a median ordinary step of 4.41, so the join is *less* change than
a normal frame.

## Three new beats, and the measurement that asked for them

**`gauge`, `callout` and `diagram` were added 2026-09-07** after the editor's
note that the explainers on both channels look repetitive and generic. Before
writing any of them the shipped scripts were counted, because "repetitive"
should be checkable rather than a feeling, and it turned out to be worse than
this file thought:

```
checklist 32 · stat 27 · steps 23 · quote 20 · grid 20 · compare 19 · bars 9 · chapter 7 · logos 3
```

Across nineteen long-form scripts on the two channels that resolves to **one
recipe run over and over** - `quote`, `stat`, `compare`, `checklist`, `grid`,
`steps`, roughly once each, in almost every file. Six videos in a row open a
`quote`, land a `stat` and resolve on a `steps`.

**That is this file's own silhouette rule producing the thing it was written to
prevent.** "Do not use the same two shapes four times *inside* a video" was
followed exactly, and the way to follow it with nine beats available is to use
the whole set once - so every video became the same video. The rule was
scoped to the wrong unit. It is restated below.

Two more numbers, which matter more than the beat mix:

- **Beats are four to nine shots out of thirty to forty-five.** This file
  opens by claiming they "carry the largest single share of the runtime".
  They do not, and never have: three quarters of every video is a stock clip
  or a Ken Burns still.
- **Tinnitus long form is nearly pure stock** - `airpods-and-tinnitus` is 37
  clips against 1 site image, `why-does-tinnitus-spike` 24 against 1. That is
  where "generic" actually comes from, and no new beat *shape* touches it.

And the structural finding: **all nine existing beats are the same event.**
Type arrives on a background in the order it is spoken. Nothing draws a
relationship, nothing shows change against a limit, nothing moves between two
states. For channels whose whole subject is mechanism, that was the largest
gap in the format.

### `diagram` - a mechanism, with arrows

`payload: (nodes, title, loop)`, nodes `[(label, note, emoji), ...]`. Three or
four boxes with an arrowhead drawing between each pair. **It is not `steps`
with boxes**: `steps` is a numbered *procedure* where the numerals are the
content, this is a causal chain where the arrow says *therefore* rather than
*next*. One reveal per node, one caption chunk per node, exactly like every
other beat here.

**`loop=True` is why it earns its place.** A feedback cycle - the last node
feeding back into the first - is not a sequence, and nothing else in the
library can draw one. It is also the mechanism the tinnitus articles keep
describing (quieter room, more gain, louder tone, more noticing) and the one a
list makes actively harder to follow, because a list ends and the thing being
described does not.

Boxes are all as tall as the tallest one's content needs. The first version
fixed the height at 230 and a two-line label over a two-line note printed
straight through the bottom edge - a `rounded_rectangle` is drawn before its
type and simply has type sitting outside it afterwards, so nothing clips and
nothing raises.

#### The connectors draw against the voice, not in a pop (2026-09-10)

**The editor's note on the first cut: the arrows should draw live, while we
speak, matching the script - and everything should animate smooth and synced,
not snap.** The first version drew every connector in a fixed 0.28s the moment
its node's caption began, so the whole diagram was a burst of motion at the
top of each phrase and then a static hold. Now `Beat.span_p(i, f)` gives the
progress of an element that draws *across* item `i`'s phrase: it starts a
breath after the box lands and travels the whole gap to the next box's
caption, capped so a long pause does not leave it crawling, smoothstepped so a
1.5s draw neither jumps nor stalls. The line grows while the narrator speaks
the causal link and arrives as the next box appears. `gauge` uses the same
clock now (track draws across the limit sentence, marker travels across the
value sentence), and it is the clock any future line-drawing beat should use.

#### The feedback arrow is its own gesture

`loop=True`'s return arrow was a thin line ~90px under the row with square
corners, and it read as a stray underline. Now: it stands `LOOP_DROP` (150px)
clear of the row, is drawn at `LOOP_W` (7px) against the forward connectors'
5px, has its corners filleted by `_round_corners`, and draws slowly across the
closing sentence rather than snapping after the last box. In portrait the
return runs down the left and the boxes inset from that edge (`loop_inset`) so
the line is not hugging them.

### `callout` - a photo, with margin labels that connect to its border

`payload: (photo, items, title)`, items `[(label, x, y), ...]` where **x and y
are fractions of the photo, not the frame** - the photo is fitted, so where it
sits depends on its aspect ratio.

**Rebuilt three times, 2026-09-10.** v1 drew the labels *on* the photo - the
words fought the picture. v2 moved them to side columns but planted a disc on
the chosen pixel - a disc on a face or a random patch looks arbitrary however
carefully placed. v3 reached in with an arrow to the detail - still "pointing
at the exact word". v4, which ships: **the leader stops at the frame.** The
label sits in a margin column; its leader runs to a small dot **on the image
border**, roughly level with the thing it names. Nothing crosses the edge.

- **The dot marks a place on the frame, not a point in the picture.** `x`
  picks the side, `y` places the dot along that edge; a little off reads as
  "over here", not as a mistake. Getting the region wrong is still a script
  note.
- **Dots nudge apart, labels stay evenly spaced.** Within a side the contact
  dots are placed by `y` and pushed apart so a cluster does not overlap, but
  the label column is always evenly spaced so the text block is tidy whatever
  the dots do. The leader is an L - out from the label, along a rail, a short
  stub to the dot.
- **Keep labels to two or three words.** The column is ~340px; longer wraps
  ragged.
- **The leader draws against the voice** (`span_p`) - it travels from label to
  frame while the phrase is spoken, the dot pulses and the label settles as it
  lands. Same clock as the diagram's connectors.
- **The argument is `photo`, not `picture`** - `make_beat` passes `picture=`
  to every beat for the split layout and the two collide.
- **Landscape only in practice.** Portrait drops to a plain vertical list
  under the image with leaders up to border dots - unambiguous but plain; in
  9:16 the real answer is `ImageOverlay` over moving footage, see `shorts.md`.
- **The *photo* must be landscape too, not just the frame.** A portrait source
  in a 16:9 `callout` is fitted to the frame's height, so it lands as a narrow
  vertical stamp in the middle with the labels squeezed either side of it -
  shipped once on `new-tinnitus-what-to-do-first-week` and obvious on the
  frame. It was reasoned into on the theory that a tall photo leaves *more*
  margin for the labels, which is true and is the wrong trade: the beat's
  argument is the photograph, and shrinking it to buy gutter width guts the
  thing being explained. Give it a landscape photo that fills the column.

### `gauge` - one value against a threshold

`payload: (value, frac, label, threshold, threshold_label, title)`. Two
reveals: **the limit first, the value second**, so write two caption chunks in
that order. Written the other way round the marker lands before there is a
line for it to sit past, which is "say the point, then show the graphic"
inside a single beat.

`stat` shows a bare figure and `bars` shows proportions of a whole; neither can
show a *limit*, and on these two sites that is one of the commonest claims
there is - decibels against safe exposure, a dose against a threshold. It
replaces the weak `stat` uses rather than adding to them.

- **One row, never two.** The moment a second track appears it is a bar chart
  and the silhouette is gone.
- **The fill changes colour where it crosses the line** - primary up to the
  threshold, `brand.negative` past it. The first version drew one fill
  straight over the shaded danger zone, which hid the shading and left the
  whole claim resting on a thin upright; on a rendered frame it read as
  "quite full", not as "past the limit".
- **`frac` and `threshold` are positions, not data.** A logarithmic quantity
  does not go on a linear track by dividing one number by another. Place the
  ticks where the scale actually falls and put the real values in the labels.

### `dial` — a graduated scale with named regions (2026-09-13)

`payload: (bands, value, label, title)`, bands `[(name, upto, "#rrggbb"), ...]`
where `upto` is each band's far edge as a fraction of the scale, ascending,
ending at 1.0. `value` is 0..1 for a needle, or **`None` for a scale with no
needle at all** — one reveal instead of two.

**It is not `gauge` with more colours.** `gauge` draws one value against one
*threshold* and its silhouette is a straight track with a flag on it; the
question it answers is "which side of the line". This draws a scale with
*named regions* and answers "which band is it in". Put five colours on a
linear track and it stops reading as an instrument and starts reading as a
stacked bar chart — which is what the first attempt at this looked like.

**It was built because a video could not draw its own subject.** The Crypto
Fear & Greed Index *is* a dial: the site publishes the scale, the five band
names and their colours, and the first cut of that video had no way to show
any of it, so it filmed people looking worried instead. That is the failure
`footage.md` now writes up at length — an abstract topic has to be drawn, not
searched for. Reusable well beyond it: a severity ladder, a risk register, a
loudness scale.

- **Radial is the point.** Every other beat here lays type in rows, so this is
  the only round object in the set and can never be mistaken for a list. It is
  also the one beat that reads *better* in portrait than landscape — a dial is
  as tall as it is wide, where `gauge`'s horizontal track wastes a 9:16 frame.
- **Two reveals, scale first and needle second**, so write two caption chunks
  in that order — the same "say the point, then show the graphic" rule the
  other beats run inside a single beat. A `value=None` dial takes one chunk.
- **The readout sits below the hub, and that is geometry rather than taste.**
  The first version put the figure inside the arc where a real instrument puts
  it, and the needle drew straight through the numeral on every reading near
  the middle of the scale — which is most of them. A semicircular needle
  sweeps 180°–360°, so everything under the hub is permanently clear.
- **Ticks go on the round quarters, not on the band edges.** This index's own
  bands break at 25 / 50 / 55 / 75, and a tick at both 50 and 55 is two marks
  four pixels apart that reads as a printing error. Graduate the scale evenly
  and let the colour say where the regions are.
- **The vector layer is supersampled; the type is not.** PIL antialiases
  neither arcs nor polygons, and a 46px band with a stair-stepped edge at 1920
  reads as a rendering fault — the same objection this repo makes to
  whole-pixel motion. The arc, ticks and needle are drawn at 2x into an RGBA
  layer and brought down with LANCZOS; the numerals go on afterwards at full
  resolution through `shadow_text`.
- **The needle is ink, never the band's colour.** `gauge` records this from
  the other direction: the one element whose whole job is to say *where* was
  the least visible thing on the frame until it stopped being the colour of
  what it sits on.
- **`top` is the payload's fifth element, and a self-rating needs it**
  (2026-10-12). The dial was built for a 0-100 index and printed 25 / 50 / 75
  round the arc and "80" under the hub whatever the scale meant. A 0-10
  rating passes `10`: the marks stay on the quarters and only whole numbers
  get a numeral, so it reads 0 / 5 / 10 and "8".
- **Two collisions the first tinnitus dial found, both fixed in the beat.**
  The readout's label was placed off the numeral's *height* rather than its
  ink, and the display face's top offset put the label inside the bottom of
  a 150px figure. And in portrait a kicker longer than a few words runs past
  the centre line into the "5" over the arc, so a titled portrait dial now
  drops until that numeral clears the heading. Re-rendering the fear-greed
  pair moves both.
- **In a YMYL niche, `value=None` is a safety feature, not a fallback.** A
  needle parked at a reading is a claim about that reading. A script that
  describes the instrument rather than a number on it should draw no needle,
  and a thumbnail should park it at the midpoint — a dial pinned into the red
  on a thumbnail reads as "the market is fearful right now", which is exactly
  the claim these channels never make.

- **`top=0` is a scale with no unit** (2026-10-27). "How loud should a
  background sound be" is read against the viewer's own tinnitus, and the
  first cut printed 0 / 25 / 50 / 75 / 100 round the arc and "45" under the
  hub - a precision the article never gave. With `top=0` the arc carries no
  numerals, no figure is drawn, and the label rises into the figure's place.
  Reach for it whenever the regions have names and the scale has no number.

### Vary the beats across the channel, not only within one video

**Restating the silhouette rule at the unit it should always have used.**
Before choosing beats, read the last three scripts on that channel, not just
the one being written. Five shapes per video out of twelve, rotating, so no
two consecutive videos share an outline set. Using the whole library once per
video is a recipe, and a recipe is exactly as templated as repeating one
shape - it just takes three videos instead of one to notice.

`bars` at 9 uses and `logos` at 3 are under-used, not obscure; reach for them
before reaching for a fourth `checklist`.

### An animation clock that tracks the voice - `Beat.span_p`

**Every drawn element that travels - a line, an arrow, a marker, a bar, a
track - should draw across the phrase that introduces it, not pop in a fixed
fraction of a second.** Two clocks:

- **`span_p(i, f)`** - progress of an element tied to *item `i`'s* phrase:
  start a short `lead` after that caption begins, finish as item `i+1`'s
  begins (or the shot ends), `cap` seconds maximum, smoothstepped. For
  `diagram` connectors, `callout` leaders, `gauge`'s marker, and (2026-09-10)
  **`bars`** - each bar now grows across its own row's phrase instead of a
  fixed 0.85s, so the value at its tip tracks the voice.
- **`open_p(f, dur)`** - progress of a beat's *opening scaffolding*, anchored
  at the shot start: `compare`'s dividing rule and `steps`' track (2026-09-10,
  both were a fast `ease_out`). It draws the stage before the items populate
  it, and now glides at the same rate they do rather than snapping while they
  ease.

`checklist` / `grid` / `logos` / `quote` / `stat` reveals are discrete items
that *appear* - they keep the fast `POP`, which is right for a thing that does
not travel. The rule of thumb: does the element have extent that fills in
(draw it against the voice), or does it just switch on (pop it)?

### Three notes that generalise beyond these beats

- **Type overlapping type raises nothing.** The gauge's label printed through
  its own figure on the first rendered frame because both were positioned off
  constants 18px apart while the figure was 132px tall. Place type off a
  measured `textbbox`, and look at the frame.
- **A marker filled with the colour of the bar it sits on is invisible.** The
  one element whose job is to say *where* was the least visible thing on the
  frame until it was filled with ink and ringed in the fill's colour.
- **Portrait is not landscape scaled down**, in the gap between elements as
  much as in the margin. A three-node chain at the landscape gap ended a third
  of the way up a 9:16 frame with nothing below it - and a drawn beat burns no
  caption there, so nothing else was ever going to fill it. Boxes stay the size
  their content needs and the *gaps* take up the slack.

### `split` - one whole divided into many equal claims (2026-09-18)

`payload: (whole, whole_note, part, part_note, title)`. Two reveals: **the
whole first, the split second**, so two caption chunks in that order - "One
building, worth twelve million dollars," / "cut into a hundred and twenty
thousand tokens, a hundred dollars each."

Built for `rwa-tokenization`, whose central noun is a *division* and which
nothing else here could draw: `bars` shows parts of a whole but never the
whole being cut, `grid` is a set of different things. The block's outline
draws round against the voice, grid lines sweep across on the second phrase,
then a coin lights in every cell in a diagonal wave, the whole's name lifts
above the block and the part's label sets under it. Reusable for any
fractional claim: fund shares, a supply split among holders, royalty stakes.

- **The cell count is a picture, not the figure** - 160 cells (landscape
  20x8, portrait 11x11) stand in for 120,000. The real numbers live in the
  labels.
- **`whole` and `part` are about 15 characters, and the beat now raises
  past that** (2026-09-25). Both are set in the display face at 80px
  portrait / 72px landscape and drawn *centred with no wrap and no fit*,
  so an over-long one runs off both edges of the frame - unclipped,
  unraised, and invisible until the render is looked at. "MILLIONS OF
  CUSTOMERS" measures 1176px against a 1080px portrait frame and shipped
  into a cut that way. The shipped payloads that work are 14-15
  characters (`120,000 TOKENS`, `~20,000 REWARDS`, `CUSTOMER CLAIMS`).
  The check runs in `__init__` rather than at draw time, so the script
  fails in a second instead of twelve minutes into a render - same guard
  `bars` already carries for an over-wide value.
- Portrait-safe, and whitelisted in `crypto/build.py`'s vertical set.
- Vector layer supersampled like `dial`; the coins are small circles.


## Five full-width shapes, added 2026-09-25

The same measurement that asked for `gauge`, `callout` and `diagram` asked for
these, and it asked louder: the tally above is three beats carrying eighty-two
of the shipped slots, and **all three set type in a left column with a ragged
right edge**. A different typeface or accent changes nothing about that. Only
the silhouette does.

So none of these five has a left column. Each is full width, and each shows
one thing the fourteen before them cannot:

| beat | the shape | what nothing else could show |
|---|---|---|
| `timeline` | a dated axis | *when*, and the distance between whens |
| `chart` | a line drawing itself | a trajectory, and where it turned |
| `map` | pins dropping on a plate | where, and how clustered |
| `anatomy` | callouts onto a centred picture | which *part* of a thing is meant |
| `spectrum` | a live frequency plot | a sound |

- **`timeline` is not `steps` with dates on it, and the difference is the
  spacing.** `steps` puts its nodes at even intervals because a procedure has
  no duration between its steps; a history does. Nodes here are placed from
  the year parsed out of each date, so 2009→2010 sits tight and 2010→2017 is a
  long gap, and a cluster looks like a cluster. Labels alternate above and
  below the axis, because two dates in the same decade would otherwise set
  their labels on top of each other. The date string is **printed verbatim**
  and only parsed for placement, so "March 2020" and "1st century" both work.
- **`chart` has no y-axis numbers, deliberately.** A chart with numbers up the
  side is a claim about magnitude that dates the video the day it is uploaded;
  a chart with a shape is a claim about behaviour, which does not. If the
  script needs the figure, that is a `stat`. The `marker` is the beat's actual
  payload — the line is context, and the marked moment on its own second
  reveal is the point the sentence is making. Its x axis may carry time
  (2026-12-09, OktAI): an optional fifth item `{"ticks": [(index, label)],
  "band": (i0, i1, label, reveal), "marker_at": reveal}` puts labels under the
  axis and a stretch of time in red, with its clock times and a 👈, on the
  reveal that names it.
- **`map` is a schematic and must stay one.** No coastlines, no borders, no
  projection: an accurate world map at 1920 is either unreadable or a
  licensing question. Positions are fractions of the plate, placed by eye.
  **The pin's point is its anchor** — the first build drew the teardrop
  downward from the position, so every tip landed 34px below the thing it
  marked and sat outside its own ring. The apex is at `py`, the body stacks
  above it, the ring is concentric with the apex.
  `map` is also the thinnest of the five: four pins on an empty plate is not
  much more than a list with coordinates. Use it when *clustering* is the
  point, not merely when places are named.
- **`anatomy` requires a picture and has no fallback.** It drew a schematic
  ear when given none; that drawing went through four versions and was cut on
  the verdict that it was still hard to read and not accurate enough to earn
  its place. The general form of that verdict is the rule: **a beat whose
  whole job is that the viewer knows which part is meant cannot be built on a
  diagram they have to decode first.** It raises now rather than drawing
  something nobody asked for.

  The bar for using it at all is a picture where the parts are genuinely
  visible - `tinnitus-long/tmj-and-tinnitus` is the shipped case, a head in
  profile with the jaw joint, the ear canal, the masseter and the temporalis
  called out. Without a picture like that, say it in the narration and put a
  `clip` or a `diagram` under it. An RGBA cut-out is composited at full
  strength with no frame; an opaque photograph is dimmed to 0.62 and framed,
  which is what that treatment was measured for.
- **Labels on one side are spread apart, and the leader dog-legs to reach
  them.** The parts of an ear are stacked within a few percent of each other —
  the eardrum sits 4% of the box below the canal it closes — so two labels set
  at their own parts' heights overlap at 38px type. `_label_rows` pushes any
  pair closer than 62px around their midpoint, in screen order, and the leader
  steps to the label's row on the way out. This is the map pin's bug one level
  up: a thing drawn at the coordinate it refers to without asking what is
  already there.
- **`picture=` did not actually work until 2026-09-26, and nothing raised.**
  `Beat.draw` paints `picture=` into the split layout's *right* column
  (`PIC_X`), while `Anatomy.content` anchored its callouts to a box in the
  middle of the frame. A caller who supplied an illustration got the
  photograph over on the right and four leader lines pointing into empty
  space — no error, and invisible until the frame is looked at. `Anatomy`
  now takes the keyword before the base sees it and lays the panel out
  itself, exactly as `callout` does for the same collision: fitted rather
  than cover-cropped, dimmed to 0.62, with a brand hairline. **The payload's
  x/y are fractions of the photograph**, not of the frame, so they can be
  read off a decile grid on the source file and used as measured.
- **A dark head in profile is a legitimate "drawing" for this beat.** The TMJ
  pair supplies a near-black profile photograph rather than an illustration:
  every part a tinnitus script names — the joint in front of the ear canal,
  the masseter, the temporalis — is placeable on it, while Pexels' anatomical
  skull models are bright classroom props that cut against both brands, and
  its dentures tray is worse. Screen the candidate as a *photograph* (the
  stock box), then check the coordinates on a rendered frame: two percent out
  puts the dot on the cheekbone instead of the joint.
- **`spectrum` is the one beat that shows what this repo generates.**
  `core/soundbed.py` already cuts a notch in real noise; a tinnitus video that
  says "the notch is cut around your own tone" over a stock photograph is
  describing its own audio track without showing it. The curve is synthesized
  rather than analysed — analysing the bed would tie a render to an audio file
  and gain nothing a viewer can see — and it **moves on every frame**, because
  the one thing everybody knows about a frequency plot is that it dances.
  Unlike `chart`, its x axis *is* labelled: 4 kHz is 4 kHz forever, and it is
  the number the viewer came for.

  **The sounds mode (2026-10-28, `what-does-tinnitus-sound-like`).** Pass a
  list of `(low_hz, high_hz, label)` as the band and the beat becomes a set
  of sounds named one at a time: reveal 0 draws a quiet flat floor, and each
  later reveal glides one peak (in log space) to the next sound's band, the
  old name fading out before the new one fades in - a crossfade on one spot
  reads as neither word. Its reveal count is `len(sounds) + 1`, so the beat
  sentence is a hinge chunk ("Put four of them on one picture, from low to
  high.") plus one chunk per sound. **The axis reads LOW / PITCH / HIGH, not
  Hz**: where a ringing or a hum sits is a description the sources give in
  words, and a kHz scale would claim a measurement nobody made. Portrait pins
  the plot box to 0.66 of its width, as `chart` does, which is what put
  `spectrum` on the Short whitelist.

  **Any beat can play a sample per reveal** - `Shot(samples=(None,
  "ringing", ...))`, one name per reveal, `None` for silence. Each sample
  ends just before the next caption, so the script buys its room: in long
  form give each sound its own sentence (shots held with `None`) and a
  2.3s gap; in a Short, where it is one shot per sentence, `chunk_pad`
  after each naming chunk. `docs/video/audio.md`, "Sound samples".


## Where a beat lives (2026-09-27)

`beats.py` was one 3,124-line module and is now a package. **The split changed
no pixel** - all 19 beats were rendered on both brands, in both frames, at four
points through each, and all 304 frames hash identically to the monolith's. It
is ergonomics only: the file was the largest in the repo by a factor of two,
and every new beat had to be threaded into the middle of it by hand.

The families are by **silhouette**, which is the axis this file already says
is the one that matters:

| module | the shape | beats |
| --- | --- | --- |
| `base.py` | `Beat` itself, the constants, the shared helpers | - |
| `column.py` | content column left, picture right | `chapter` `checklist` `stat` `compare` `quote` |
| `wide.py` | full-frame layouts | `grid` `logos` `steps` `split` |
| `scale.py` | a magnitude against a scale | `bars` `gauge` `dial` |
| `plot.py` | a curve against an axis | `timeline` `chart` `spectrum` |
| `annotate.py` | things pointed at | `callout` `diagram` `map` `anatomy` |

Everything the old module exported is re-exported from the package, so
`from .beats import Checklist, item_count, make_beat` still means exactly what
it did.

**Adding a beat.** Put the class in the family whose silhouette it shares,
register it in `BEATS` and `_COUNT` in `__init__.py`, and give it a payload in
`tests/test_beats.py`. The tests fail if you miss any of the three: one checks
every payload has a beat and every beat a payload, one checks every class
defined in a family is registered, and one checks no family imports another -
shared code goes in `base.py`, because a family importing a family is the
first step back to one 3,000-line file.

## A `chart` note drops below a marker on a plateau (2026-10-10)

The note always sat 34px above its marker, which is right for a peak (the
musk post) or a step with clear air above it (the market-cap unlock). The
halving Short marks a supply curve where it has already flattened, so the
rest of the line runs level with the marker and printed straight through
"19 of every 20 already mined". `Chart` now tests the note's box against
the line (densified, so it cannot slip between vertices) and moves it under
the marker only when they meet. Both shipped charts measured clear and draw
exactly as before.

## `replicate` - one job, done again by every computer (2026-10-16)

`payload: (job, job_note, copies, copies_note, title)`, two reveals: **the
job first, the copies second**, so two caption chunks in that order - "Send
it one job," / "and every computer on the network does the same math,
again." A card draws round its edge and its bar fills once; a stem drops, a
grid of node tiles lights outward from under it, and then **every tile's bar
fills on one clock**.

Built for `decentralized-ai`, whose central noun - every node repeating
every step - nothing here could draw: `split` is the opposite claim (one
whole cut into parts), `grid` is different things, and a server room says
"data centre". **The lockstep is the argument.** Bars filling on their own
clocks would read as a network sharing the work out, which is exactly what a
blockchain does not do. Reach for it on consensus, mining, "every node
checks every transaction".

- 48 tiles stand in for thousands (12x4 landscape, 6x8 portrait); the real
  count lives in `copies`, like `split`'s cells.
- `job` and `copies` are display-face and unwrapped, and `__init__` raises
  past the card / frame width, the same guard `split` carries.
- Portrait-safe and whitelisted in `crypto/build.py`; cues as `reveal`.
- A finished still makes a concept thumbnail (`reveals=[0, 0.2]`, `f=1.0`).

## `timeline` places a named month inside its year (2026-10-20)

`Timeline._year` read only the four-digit year, so "Feb 2026", "Aug 2026"
and "Oct 2026" all landed on one point - the GTA 6 history is three months
of 2026 after four quiet years. A month name now adds `(month - 1) / 12`.
No shipped timeline names a month, so none moves. Two dates a few months
apart still sit close at a five-year span: keep it to four events, and let
the alternating labels do the rest.

**An upper label now stands on its stem.** It started a fixed 96px above
the stem's end, so a two-line label hung over the stem and the line ran up
through the text - the editor caught it on the GTA 6 cut. The block is
measured and placed above the stem. Older timelines with one-line labels
shift up a few pixels on a re-render.

## `timeline` reads BC dates and "Today" (2026-10-21)

`Timeline._year` took the first four-digit run, so "c. 1550 BC" landed at
AD 1550 and "c. 400 BC" (no four digits) at year zero - the tinnitus history
would have drawn the papyrus *after* Vesalius. A `BC`/`BCE` date now counts
back from zero, a one-to-three-digit `AD`/`CE` year parses, and "Today" or
"now" is the current year. Every shipped timeline has four-digit AD dates, so
none moves. On a span this long the clustering is the argument: 3,500 years
of guesses and the science in the last sliver of the axis.

## `pool` - a trading pool, and its money side pulled (2026-10-22)

`payload: (coin, coin_note, money, money_note, pulled, pulled_note, title)`,
three reveals and three caption chunks in this order: the coin side ("On one
side of the pool sit the coins."), the money side ("On the other, the real
money that buyers paid in."), the pull ("Pull the money side out, and every
coin left has nothing to sell into."). Coin discs stack up the left tank,
a liquid with a moving surface fills the right; on the third reveal a pipe
opens under the money side, the level drains down it to `pulled`, the coins
go grey and `pulled_note` sets under them in `brand.negative`.

Built for `what-are-memecoins`, because a rug pull's noun is a liquidity
pool and nothing here could draw one: `split` cuts a whole, `bars` compares
sizes, and neither shows one side of a pair emptying while the other stays
full. Reach for it on any DEX swap, liquidity pool or bank run.

- **Two materials on purpose** - discs for the token, a liquid for the
  money - so the two sides read as different things without a legend.
- `__init__` raises on a name or note wider than its tank. **In 9:16 a tank
  is 440px**, so `pulled` is about 11 display characters: "TO THE CREATOR"
  raised, "THE CREATOR" fits.
- Portrait-safe and whitelisted in `crypto/build.py`; cues as `reveal`.
- Give its sentence a `gap` of ~1.4-2.1s: the drain runs 1.7s after the
  third chunk starts and the verdict lands at the end of it.

## `reel` - a strip of cards the camera travels along (2026-10-22)

From a reference the editor liked: the "extended screen", where the frame is a
window onto a wider surface and the camera follows a row of cards, each with
a label, gliding to the next as the voice names it. `longform/beats/reel.py`,
both formats.

```python
Shot(graphic="reel", payload=([(clip_or_image, "2009"),
                               (clip_or_image, "2013"),
                               (None, "Today")],          # a text card
                              "HOW IT GOT HERE"))         # optional kicker
```

- **One card per caption.** `item_count` is the number of cards; card `i`
  comes to centre on reveal `i`. Write the script as one sentence per card
  and hold the shot across them with `None` - see `projects/demo/reel.py`.
- **Media** is an image, a video (played from its start, looping) or None
  for a text card showing the label large. A missing file draws as a text
  card rather than failing.
- **What makes it a camera, not a carousel:** a dot grid on the backdrop
  moves with the camera; the camera pulls back ~10% mid-travel and settles;
  horizontal motion blur scales with its speed, labels included; cards dim
  away from centre; a slight barrel curve and vignette over the frame.
- **Labels are the band card's pill** (`Brand.band`, DIN Condensed), popping
  in when the card is named, on a `reveal` tick; each move between cards is
  a quiet `pan` whoosh.
- **Use it for a sequence the viewer should feel move**: days, versions,
  dates, steps, a set of examples. Four to six cards; past that it is a
  slideshow. Dark stock on the dark backdrop separates by border and shadow
  only - prefer a brighter picture where there is a choice.
- ~0.25s a frame to draw (video decode, blur, curve), so a 10s reel adds
  about a minute to a render.

### Entering and leaving a reel through a card (2026-10-22)

`payload=(items, title, enter, emerge)`.

- **`enter=True`** - the camera dives into the **last** card until it fills
  the frame, then the reel cuts. Make the next shot the **same clip** as that
  card and `link_reels` starts it at the card's own media time, so the dive
  lands on the frame the footage continues from - an invisible cut. Into a
  chapter card it reads as going through the card; a text card last works
  for that.
- **`emerge=True`** - the reverse: the reel opens full-frame on its first
  card and pulls back to the strip. Make the **previous** shot the same clip
  as the first card and the card picks up where that shot stopped.
- Everything that is not the card - grid, other cards, labels, shadow, the
  barrel curve - fades with the dive, and cards take `clip.VideoShot`'s grade
  (0.86 dim, 0.82 saturation), so the last frame of an enter *is* the next
  shot's first. Cards are drawn from the full-resolution source, cropped to
  what is on screen, so a card at 4x its resting size stays sharp.
- `link_reels` runs in both builders once holds are final; it makes the
  joining cut hard either way, and skips the continuation (not the dive) if
  the clip is too short to carry on.
- Item: `(media, label[, offset])` - `offset` starts a video card partway in.

### In a Short

- **Cards are 4:5 in 9:16**, not 16:9 - a wide card left two thirds of the
  phone screen as backdrop. Footage is centre-cropped to it.
- A Short has one shot per sentence, so **a reel is one sentence with one
  phrase per card**: the camera moves on each phrase's caption. Give each
  phrase about two seconds ("Twenty thirteen, the Ethereum paper.") - four
  cards in three seconds never let the camera settle. Burned captions are
  suppressed over the reel, as over every drawn beat; the labels carry it.
- `projects/demo/reel.py short` is the reference.

## `post` - a pulled-out post, headline or transaction (2026-10-22)

The thing someone actually wrote, lifted onto its own card with the line
that matters highlighted as the voice reads it. `longform/beats/post.py`,
both formats.

```python
Shot(graphic="post", payload=("headline",
     {"source": "The Times", "date": "3 January 2009",
      "headline": "Chancellor on brink of [second bailout] for banks"},
     "In the first block"))
Shot(graphic="post", payload=("post",
     {"name": "Hal Finney", "handle": "@halfin", "date": "10 Jan 2009",
      "text": "[Running bitcoin]", "avatar": optional_image}, ""))
Shot(graphic="post", payload=("tx",
     {"label": "Bitcoin transaction · block 57,043",
      "rows": [("Date", "22 May 2010"), ("*Value", "10,000 BTC")]}, "The pizza"))
```

- **Two reveals**: the card arrives on the sentence's first caption, the
  highlighter sweeps on the second - so write the sentence as two phrases,
  the lead-in and then the quoted words ("...left a line from that morning's
  paper." / "Chancellor on brink of second bailout for banks."). The
  `[bracketed]` run, or the tx row whose key starts with `*`, is what is
  highlighted, in `Brand.band`, its words turning `band_ink`.
- **Our card, not a screenshot.** Drawn in the channel's type, never a copy
  of a platform's interface, and **always the real wording, sourced** like
  any quote in the script. The demo uses only documented lines.
- The card floats in tilted a little in depth and settles; the camera pushes
  in ~16% toward the highlight, clamped so the card never leaves the frame
  (it slid off 9:16 before the clamp). Vertical cards get larger type.
- Sounds: a `pan` on arrival, a `reveal` tick on the highlight.
- **Punctuation after `]` stays on its word** (2026-11-07): CNBC's
  "[...tokenized stocks], bringing" drew as "stocks ," until `_words`
  glued it back. Write the source's wording as it is.
- **In a Short, keep the lead-in to a few words** (2026-11-07). "When
  Robinhood sold tokens of OpenAI in 2025, OpenAI answered:" held the card
  ~10s; the case went onto its own clip and the card's lead-in became
  "OpenAI's answer:".

**`"letter"` is the fourth kind (2026-10-24)**, for a line someone wrote by
hand: paper, the writer and recipient over a hairline (`name`, `to`, an
optional `avatar`), the line in Georgia - New York italic was
hard to read on a phone - the place and date under it
(`date`). Built for Beethoven's 1801 letter to Wegeler, which as a `post`
read as a social feed and as a `headline` as a newspaper clipping - the
wrong century either way. Keep the 16:9 `title` empty: the push-in carries
the card over the heading in landscape.

**Build each format from fresh `Shot` objects.** The builders write
`start`, `hold` and `reveals` onto the shots they are given; a shot shared
by a long build and a Short in one process carries the long form's reveals
into the Short (the card arrived late and never highlighted, the first time).

### The reel draws ~3x faster (2026-10-22)

76ms a frame, from 244. It was not the decode: grading every card's full
source frame (now only the on-screen crop, same formula, so the dive seams
still match), a full-frame shadow blur (now at quarter size) and a float
vignette (now fixed-point maps). Profile before optimising - the guess was
wrong.

## `spotlight` - zoom into part of a photograph (2026-10-23)

The camera starts on the whole picture, glides into the part the voice is
naming, dims the rest under a soft spotlight and rings the detail in the
brand colour with a band-style label; then the next detail, and optionally
back out. `longform/beats/spotlight.py`, both formats.

```python
Shot(graphic="spotlight", payload=(POSTER, [
    (None, ""),                                        # open on the whole
    ((0.17, 0.02, 0.94, 0.27), "Ten Most Wanted"),
    ((0.01, 0.42, 0.63, 0.475), "The charges"),
    (None, ""),                                        # pull back out
], ""))
```

- **The label stays in the frame** (2026-11-21): the framing leaves room
  for it under the ring for the whole hold, push included, and
  `label_box` clamps it inside the safe margin (`design.md`, "What is
  shown stays in the frame").
- **One region per sentence** - hold the shot across them with `None`
  shots. Regions are fractions of the image and can be rough.
- **The ring is snapped to the content** (`snap`). The first demo's charges
  box was typed by hand and cut through a line that ran past it; the editor's
  note was that this must not happen. On a plain ground (a document, a
  poster, a screenshot) the box is fitted to the ink the region touches,
  letters joined into lines and a paragraph's lines into a block, widening
  until nothing is cut. **So it frames whole text blocks - it cannot ring
  one word inside a line.** On a photograph with no plain ground the region
  is used as given.
- Zoom stops at 2.6x the source, so pick sources with the detail at real
  resolution; a soft `pan` per move. Best on documents, posters, filings,
  screenshots, a crowd photo with one face that matters.
- The label sits under the ring (above it when there is no room); on a
  dense document it can land over dimmed text - that is expected.

## `quorum` - a lock that needs m of n keys (2026-10-24)

`payload: (keys, need, result, title, gone)`, keys `[(holder, note), ...]`.
**`len(keys) + 1` reveals**: one caption chunk per key, then one for the
opening - "One key stays with you, at home." / "One sits on a second
device." / "And one is held by a lawyer." / "Any two can move the coins..."
A padlock reading "2 OF 3" draws first; each key card draws round as its
holder is named; on the last chunk the `gone` card greys and is struck, a
line travels from each remaining signer up into the lock across that phrase,
the pips fill, the shackle lifts, the lock turns brand-coloured and `result`
sets beside it.

Built for `crypto-when-you-die`, because a multisig wallet is the mechanism
and nothing here draws a threshold: `diagram` is a chain, `grid` a set.
Reuse it for any m-of-n signer set - an exchange's cold wallet, a hacked
multisig, a DAO's signers.

- **Landscape only** (raises in portrait) until a Short asks for it.
- Card labels are checked in `__init__`: the holder is set at 40px in the
  display face and a card holds ~400px, so "SECOND DEVICE" fits and "A
  SECOND DEVICE" raises.
- Give its sentence a `gap` of ~2.0s: the lines travel up to 1.6s after the
  last chunk starts and the lock opens at the end of that.

**The editor's verdict: "very nice", and build more custom visuals like it
when possible.** What made it work: line art in the brand colour, one object
per spoken phrase, then a single state change (the lock opening) that is the
sentence's point. Use that as the template for the next topic-specific beat.

## `blindsign` - the screen they approved, and what they signed (2026-10-27)

`payload: (shown, real, signers, title, heads)`, rows `[(key, value), ...]`.
**Three reveals, three caption chunks**: the card ("The screen asked for a
routine transfer..."), the approvals ("Three signers approved it..."), the
truth ("But what they signed handed it to the attackers."). The card draws
round and its rows set; each signer's disc fills with a tick 0.42s apart;
then a scanline sweeps down, tearing the rows it crosses, and above it is
the real transaction - header and every changed value in `brand.negative`.
The ticks stay: they signed it.

Built for `how-does-north-korea-steal-crypto`, because Bybit, Drift and
Bitget all turned on one gap - people approving what their screen showed -
and nothing here draws a display disagreeing with its payload. `quorum` is
a threshold, `post` a quoted line. Reach for it on any blind-signing story:
a wallet drainer, an unlimited approval, a spoofed withdrawal. It follows
`quorum`'s template: line art in the brand colour, one object per phrase,
one state change.

- **Portrait-safe** and whitelisted in `crypto/build.py`. In 9:16 each row
  stacks its key over its value: side by side, a 940px card left a value
  ~630px and "Replace wallet code" did not fit at a phone-readable size.
  The card centres on the frame - a beat in a Short burns no caption.
- `__init__` raises on a value or header wider than its row.
- Cues: a `pan` on the card, a `tick` per approval, `glitch_cut` as the
  sweep starts and `cross` as it lands - timed from the beat's own
  `sign_times` / `sweep_span`, so sound and picture share one clock.
- Give its sentence a `gap` of ~1.8-2.0s: the sweep runs 1.1s from 0.1s
  after the third chunk starts.
- A finished still makes the concept thumbnail (`reveals=[0, 3, 6]`,
  `f` near 1.0) - both covers of the North Korea pair are it.

## `shares` - a dollar split into YES and NO, read as odds (2026-10-28)

`payload: (question, yes, title, outcome)`. **Four reveals, or five with an
outcome**, one caption chunk each: the question card and a "$1" coin ("Each
share in it is worth one dollar, or nothing."); the coin coming apart into
YES and NO ("It comes as a pair..."); the price bar filling to the split
while each price counts up ("If yes trades at sixty-two cents..."); the YES
price turning into a percentage, THE CROWD'S ODDS under the bar ("So the
crowd puts the odds at..."); and, with `outcome="YES"`/`"NO"`, the winner
filling to $1 while the loser greys to $0 and is struck.

Built for `what-are-prediction-markets`, because nothing here drew a price
becoming a probability - `split` is equal claims, `bars` sizes, `gauge` one
reading. Reuse it for any binary market, an options payoff, any "the price
is the odds" claim. `quorum`'s template again: line art in the brand colour,
one object per phrase, one state change.

- **Portrait-safe**, whitelisted in `crypto/build.py`. The question card
  raises on a line wider than itself: break a portrait question with `\n`
  ("Will it happen\nby 31 December?").
- Cues: `pan` on the card, `reveal` on the split, `tick` on the prices,
  `emph` on the odds, `tick` on the outcome (`settle_time`).
- Give its sentence a `gap` of ~1.4-1.8s so the outcome lands before the cut.
- **Text on the RGB frame ignores its fill alpha** - PIL blends a shape's
  alpha there but inks type at full strength, so every text fade snapped
  (and a "faded out" caption overlapped its replacement). Draw a beat whose
  type fades onto an RGBA layer and paste it, as this beat and `blindsign` do.

## `sweep` - a wallet handed to someone else's code, then left open (2026-10-30)

`payload: (wallet, attacker, link, drained, deposits, title)`, `wallet` and
`attacker` as `(name, sub)`, `deposits` three to eight short strings.
**Four reveals, four caption chunks**: the wallet ("one transaction reached
Binance's hot wallet"), the hand-over ("fifty signed authorizations..."),
the drain ("...the wallet was empty"), the deposits ("every new deposit was
swept straight out"). The wallet draws round with a full balance; the
attacker's card arrives, a line draws into it with `link` on a red label and
the wallet turns `brand.negative`; the balance runs out along the line and
reads `drained`; then each deposit lights its time in the log, drops into
the wallet and leaves along the line, 0.48s apart.

Built for the Binance hack, because TRM's account of it - one transaction,
fifty pre-signed authorizations, a hot wallet delegated to a sweeper that
kept emptying deposits for hours - is a mechanism with a *duration*, and
nothing here drew "it kept happening". `blindsign` is a screen disagreeing
with its payload; this is a wallet whose own code now works for someone
else. Reuse it for any drainer or hijacked delegation. `quorum`'s template
again: line art, one object per phrase, one state change per phrase.

- **Portrait-safe** and whitelisted in `crypto/build.py`: the log, the
  wallet and the attacker run down the frame. Landscape keeps the log over
  the wallet and the attacker on the right - three cards in one row left
  the link label ~190px and it sat on both cards.
- `__init__` raises on a card name wider than its card and on a label wider
  than the line it rides.
- Cues: `pan` on the wallet, `glitch_cut` on the hand-over, `cross` as the
  balance empties, a `tick` per deposit - from `hand_time`, `drain_span`,
  `deposit_times`, one clock for sound and picture.
- Give its sentence a gap of ~1.9-2.0s: six deposits take ~3s from the
  fourth chunk's start.
- A cover: draw it at `f` near 1.0 with every deposit landed, and crop from
  the log's corner to the attacker's.


## `mnemonic` - 128 coin flips becoming twelve words (2026-11-02)

`payload: (entropy, title)`, entropy 32 hex characters. **Four reveals,
four caption chunks**: the flips ("Each flip is one bit, a one or a
zero."), the checksum ("It adds four more bits as a checksum, and cuts the
line into twelve groups of eleven."), the numbers ("Each group is a number,
from zero to two thousand and forty-seven."), the words ("And each number
picks one word..."). A 12x11 table: the 128 cells flicker as coins in the
air and settle row by row into the real bits; the last four set in white as
the checksum; each row reads out its number; each number lights its word.

Built for `what-is-a-seed-phrase`, because the standout's most replayed
stretch is this step and its top comment is "confusing as hell" - nothing
here drew a number becoming a word. **The phrase is computed, never typed**:
the beat reads the official BIP39 list (`assets/crypto/seed-phrase/`,
hash in its CREDITS.md), so every bit, index and word on screen agrees. Use
a fixed demo entropy and say on air that a phrase seen on a screen is not
secret. `quorum`'s template again: one object per phrase, one state change.

- **Portrait-safe**, whitelisted in `crypto/build.py`; the portrait table
  ends at x=940, clear of the platforms' button rail.
- Cues from `settle_span` and `row_times`: a `count` click every 0.15s while
  the flips settle, `tick` on the checksum, `reveal` on the numbers, `pan`
  on the words and `emph` as the last word lands.
- Give its sentence a gap of ~1.6-1.7s: the twelve words cascade over ~1.2s
  from the fourth chunk's start.
- `__init__` raises on a word wider than its column.

## `stake` - a fortune as a slice of a company, then the company re-valued (2026-11-04)

`payload: (company, valuations, holders, title)`, `company` as `(name,
sub)`, `valuations` as `[(value_in_billions, "$200B", "Forbes' valuation"),
...]`, `holders` as `[(name, stake 0..1, "$89.3B"), ...]` (one to three).
**Reveals: one for the company, one per holder, one per further
valuation**, one caption chunk each: "Forbes valued Tether at around two
hundred billion dollars." / "Devasini owns an estimated forty-five
percent, so eighty-nine billion." / "Ardoino owns about nineteen, so
thirty-eight." / "Value Tether at five hundred billion instead, and both
fortunes more than double overnight." The block is sized by the valuation;
each slice fills on its holder's chunk with a leader to their name and
fortune; on a re-valuation the block grows, the slices with it, the
valuation crossfades and every fortune becomes stake x value.

Built for `which-billionaires-own-crypto`, because the largest crypto
fortunes are stakes in private companies and nothing here drew a share
staying the same while what it is a share *of* changes. Reuse it for any
founder's paper wealth, a token treasury, a "worth X at the last round"
claim. `quorum`'s template: line art, one object per phrase, one state
change.

- **The first fortune is the source's own figure**, not stake x value
  (Forbes' $89.3B is not 45% of $200B exactly); later ones are computed.
- **The valuation has its own row above the company's name.** The first
  render put it at the block's top-right, and on a block 40% wide it
  overprinted "TETHER". The note ("FORBES' VALUATION") rides beside it,
  not under the block, where the leaders run.
- **Labels sit side by side when they fit** (both frames with two
  holders); a column is the fallback, and its leaders share one line.
- Fortunes pop in, never count (`count=False`'s reason: `$40B` on the way
  to `$89B` reads as a figure). Portrait-safe, whitelisted in
  `crypto/build.py`. Cues: `pan` on the block, `reveal` per slice, `emph`
  as a re-valuation settles (`grow_span`). Give its sentence ~1.8s.

## A reel card needs a phrase of six or more words (2026-11-11)

The logan-paul Short's reel had one phrase per card - "Buy an egg," /
"hatch an animal," / "breed them, and sell." - two to four words, under a
second each. With the 0.62s travel between cards, each card sat still for
a fraction of a second; the editor: **"moves too fast, it's hard to see any
of the cards"**. The camera is voice-led (card `i` centres on reveal `i`),
so **a card holds exactly as long as its phrase**. The fix was in the
script, not the beat: "You bought an egg with its own coin, ZOO." / "The
egg hatched into an animal." / "Breed two animals, and sell the babies." -
six to nine words, about 2s a card.

**Rule: every reel phrase is a full clause of six or more words (~1.8s
spoken)**, and it says something about the card that the label does not
already say. A three-word phrase that only repeats the label gives the
viewer nothing to read the card by and no time to read it.

## A reel text card wraps and shrinks its label (2026-11-04)

A `(None, label)` card used to set the label on one line at the big size
whatever its length; "GIANCARLO DEVASINI · TETHER" ran off both edges of a
4:5 portrait card and nothing raised. `Reel._text_card` now breaks at
spaces (" · " keeps its next word), steps the font down until the widest
line fits 84% of the card, and centres the block. A person with no free
photograph is a text card, which is also the honest picture of a name
"most users have never heard".

## A reel's camera sway is bounded (2026-11-04)

The reel camera crept right at a constant 10px/s "to keep it alive", so on
a long reel every card landed further left than the last - the
billionaires Short's 8-card, ~20s reel ended ~200px off centre, which the
editor caught. It is now a ±14px sine sway: alive, and every card lands
centred however many there are.

## `behind` - one word between the room and the subject (2026-11-05)

`Shot(graphic="behind", payload=(image, word, line, entry, room))`. The subject is cut out
(`vision.matte`, or the alpha of an RGBA PNG used as given), the hole is
filled, and the word is set *between* the two layers, in the brand colour:
the head crosses the word. A slow push moves the subject faster than the
word and the word faster than the room. `line`, if given, is a second reveal
- a band label low in the frame, in front of everything. Portrait-safe.

**For the line that names what the person *is* to the story** - the thing
they made ("ETHEREUM" behind Buterin), the stake ("BILLIONS" behind Saylor),
the one word a chapter turns on. A face with room around it, not a crowd,
and a word of about ten letters or fewer. The word starts at 34% of the
frame's height (17% in 9:16) and shrinks only if it is wider than 92% of the
frame, so a long word comes out small.

**The word is read whole first, then it goes behind** (2026-11-05). The
first version only ever showed the word behind the head: on the Mac,
ETHEREUM sat across Buterin's face from eyes to chin and read "ETH..EUM"
from first frame to last. DIN Condensed is narrow, so a 16:9 word sets at
48-64% of the width, and the same head hides more of it. The editor's call:
there must be a phase where the whole word is seen. Now, on its reveal:

1. **Arrive** (0.45s) - the word flies in from the camera *in front of* the
   subject, from 1.35x to its reading size, fading in.
2. **Read** (0.8s) - it holds in front, every letter on screen. Its scale
   here is capped (`front`) so the widest word still fits the frame.
3. **Tuck** (0.5s) - it shrinks back to 1.0x while the subject steps
   forward 3%. The depth order flips in the middle of that move, over about
   0.15s. Flipped over the whole tuck, the letters sat half-through the face
   like a double exposure.

On a short beat the read shortens so the tuck ends 0.3s before the cut; the
arrival is never cut. Write the word's sentence so the read lands on it:
the word arrives on its chunk and goes behind about 1.25s later.

**Two entries, both in use** (`entry`, the payload's fourth item):

- **`"fly"`** (the default) - the three phases above: the word comes in
  front of the subject, is read, and tucks behind.
- **`"rise"`** - the word is there first: it lands on the empty room (a
  small upward drift and fade, 0.45s) and is read whole (0.8s), with nobody
  in the picture. Then the subject comes up from below the frame (0.7s,
  easing out) and settles in front of it. For a line where the person
  *arrives* at the thing: "and then Saylor bought billions", the founder
  walking into what they built. Pick `"fly"` when the word is the news and
  `"rise"` when the person is.

**Rule: `"rise"` always gets a different background - `room=`, the
payload's fifth item** (the editor, 2026-11-05). The subject is never
removed perfectly: the filled hole keeps traces, and because the rise shows
the room empty for over a second, the blurred silhouette reads at the start
(Buterin's outline on the TechCrunch wall, even after the fill was reworked
row by row and feathered). Give it another picture of a fitting place - the
same kind of stage, office or city, never the subject's own photo:

```python
Shot(graphic="behind", payload=(SAYLOR, "BILLIONS", "Bought with borrowed money",
                                "rise", STAGE_DARK))
```

It is covered to the subject layer's size, softened and dimmed like the
filled room, and has no hole at all. A rise without `room=` still renders
but prints a warning. `"fly"` does not need it - the subject stands in
front of the hole the whole time the room shows.

**The word's height is searched, never typed.** It takes, in order:

- the highest position where the subject hides 4-20% of the word's ink
  (`LIGHT_COVER`) - the word then reads almost whole even once behind;
- else the highest where it hides 4-38% - across the top of the head. 38%
  is measured: the prototype frame that read well hid 37%, and a 30% cap
  drove the word down across Buterin's mouth;
- else the least-covered height anywhere. Look at that frame, and use a
  wider picture if the word stops reading behind the head.

`Behind(...).cover` says which one it got. On the demo pictures: ETHEREUM
behind Buterin 0.381, BILLIONS behind Saylor (9:16) 0.306, both read whole
in the read phase.

The first frame costs ~1s once the matte is cached (the room fill is
memoised per picture), then ~120ms a frame.

### `cut=False` - the photo whole, the word on top (2026-11-06)

The editor on the random-tokens Ledger, in both cuts: "Use the original
image without the cutout effect and the same big yellow font saying offline
on top of it ... the hands dont work that well." The matte frays round
fingers holding a small object, and the depth trick only works if its edge
is clean. `payload=(image, word, line, "fly", None, False)` skips the
cutout: no model runs, the photo is shown whole (dimmed to 0.88), and the
word flies in and settles on top without tucking. **Use it for hands, hair
against a busy room, or any subject the matte frays on** - look at the
cutout's edge on a frame before keeping the default.

## `pile` - coins pour in and settle; the floor can open (2026-11-05)

`Shot(graphic="pile", payload=(drops, title, drain))` where `drops` is
`[(count, label) | (count, label, glyph), ...]`, one batch per reveal, and
`drain` (optional) labels a last reveal on which the floor's two trapdoors
swing down and the pile pours out. Portrait-safe.

**For an amount the viewer should feel rather than read**: money flowing
into a pool, deposits stacking up, a supply growing - and with `drain`, the
moment it leaves (a rug pull, a hack, a liquidation). Two or three batches
is the shape; the pile visibly doubling is the point, so label each batch
with what it *is* ("BUYERS PAY IN"), never with a figure the coins do not
stand for. A coin is not a unit of anything - say the number in the
narration or put it on a `bars` beat.

**The physics is real and runs once** (`pymunk`, MIT): coins collide, bounce
and stack, recorded at 120Hz with a fixed seed at build time, so a re-render
is identical and the frame rate cannot change the motion. Coins drop in
lanes and never two in the same lane in a row: the first test, with every
coin due at once, overlapped them and the solver flung one off the frame.
The trapdoors are kinematic for the same kind of reason - a floor that
simply vanished emptied the pile in half a second, too fast to see.

Coins shrink to fit the count (about 60 reads well; past ~120 they turn to
gravel). `glyph` is drawn on the coin face in `band_ink` - one character.

**The heading is drawn last, over the coins, with a dark edge.** Coins spawn
above the frame, and in 9:16 they fall straight through the kicker's row. In
the first Mac demo a coin covered "EY" of WHERE THE MONEY GOES (2026-11-05).
Drawing the heading last was not enough on its own: gold type on a gold coin
face vanished, so `pile` adds a dark 3px stroke. The shared `heading` is
unchanged. The batch label was always drawn over the coins.

## `lookalike` - two addresses that match where people look (2026-11-05)

`payload: (real, fake, title, ends, labels)`, `ends=(head, tail)` - how
many characters after `0x` match at the front and at the back (default
4, 4). **Four reveals, four caption chunks**: the real address ("Your real
address."), the look-alike under it ("Their look-alike."), the ends
lighting up in `Brand.band` on both rows ("The same start, and the same
end."), and the look-alike's middle turning `brand.negative` wherever it
differs, a bracket and DIFFERENT under it, while the real middle dims
("And a different middle, where nobody looks."). Each address types in
behind a caret on its own reveal.

Built for `random-tokens-in-wallet`, because address poisoning is the
whole climax of that pair and nothing here set two strings against each
other character by character - `blindsign` is a screen disagreeing with
its payload, `post` a quoted line. Reuse it for any look-alike: a
clipboard swap, a spoofed domain, a vanity address. `quorum`'s template:
line art, one object per phrase, one state change.

- `__init__` raises if the two strings are not the same length, do not
  actually match on their ends, or have identical middles - so a typo in
  a made-up address fails at import, not on the frame.
- **Portrait-safe** and whitelisted in `crypto/build.py`: each address
  breaks into two rows of 21 at 60px mono (SF Mono). Landscape is one row
  of 42 at 54px.
- Cues: a `pan` on each address, a `reveal` on the ends, a `cross` on the
  middle.
- Give its sentence a gap of ~1.3-1.5s so the bracket lands before the cut.
- The addresses are made up for the picture; say so in the description.

## Animated emoji icons (2026-11-05)

Any `grid`, `steps` or `diagram` icon that has a Google Noto animation
plays it, looping on the beat's clock - the fire flickers, the lock clicks
shut (`core/emoji_anim.py`). **On by default since 2026-11-06**: the editor
asked, of the random-tokens diagram, why the new animated icons were not
used, and an opt-in nobody remembers to pass is a tool nobody uses.
`animated_emoji=False` on `render_long` / `render_crypto_short` gives the
static glyph exactly. **So pick icons that animate**: run the check below
on every icon set before writing it into a script.

**Only some emoji animate**: 🔥 and 🔒 do; 💰, 📋 and 🔑 do not (measured
2026-11-05). The rest stay Apple's static glyph, which is a different
drawing style next to Noto's. Check first and prefer a set that all moves:

```bash
.venv/bin/python -m video_automation emoji check 🔥 🔒 🔑
```

One moving icon among still ones draws the eye to it - use that on purpose
(the item the line is about), not by accident.

**An animation can have near-empty frames: look at the icon mid-shot.**
Noto's ⚡ animates through frames where only a spark is left, and on
`tinnitus-treatments-ranked` the "Bimodal devices" card showed no icon for
most of its time on screen (2026-11-19). `emoji check` says *whether* an
icon animates, not whether every frame reads; check a frame at full size.

**No licence line goes into the video for them** - not a long form's
credits, not a Short's description. The first version added one
automatically; the editor removed it (2026-11-05).

Files are fetched once into `~/.local/share/video-automation/emoji/`
(~200KB each); a missing animation is remembered as `<code>.none` and never
asked for again.

## `audiogram` - a hearing test, one ear at a time (2026-11-10)

`Shot(graphic="audiogram", payload=(first, second, title, note[, names]))`.
The chart a hearing test produces: pitch left to right, quieter sounds at
the top, one ear in O marks and the other in X, each line travelling across
the phrase that names it, then the gap between them shading in with `note`
beside its widest point. Two reveals; portrait-safe.

Built for `tinnitus-in-one-ear`, whose argument lands on "the two sides
compared" - the one picture a clinic actually hands you, which `chart`
could not draw (it normalises one series and hides its axis). The labels
are words, not Hz and dB HL: the beat claims a shape, two ears that do not
match, not a reading. **Always title it as an example** ("AN EXAMPLE") -
a drawn audiogram without that word reads as somebody's result, and on
this channel that is a diagnosis on screen.

### PUFFERY hid behind Logan Paul's head in both formats (2026-11-11)

A seven-letter word behind a face that fills the middle of the frame (the
Commons ballpark portrait, 16:9 and 9:16) tucked to "PU..RY" and never
read again after its 0.8s read phase. When the head sits dead centre and
fills a third of the width, use `cut=False` (the word on top) - the depth
trick needs room to either side of the head, not only above it.

## A signature beat rests for two videos (2026-11-12)

The editor: "we are using the animation with the physic coins too often,
we need to create different ones". `pile` was in three of the last four
crypto long forms and both Shorts of the last two pairs. A beat with a
look of its own (`pile`, `behind`, `blindsign`, `reel`, `post`, `sweep`,
`lookalike`, `mnemonic`, `quorum`, `shares`, `stake`, `pool`, `replicate`,
`airgap`, `breach`, `reserve`, `honeypot`, `tiers`, `relay`) may not appear in a video if either of the two videos
before it on the same channel and format used it. Draw the idea another
way, or build a new beat. The plain layouts (`grid`, `compare`, `stat`,
`steps`, `checklist`, `bars`, `diagram`) are exempt, but still vary them
inside a video. `script_check`: `beat-rotation`.

## `airgap` - a request goes in, only a signature comes out (2026-11-12)

Two cards and a cable: the computer (ONLINE) and the signing device
(OFFLINE) with the key drawn inside it. Four reveals, four caption chunks:
the transaction typing onto the computer, a TRANSACTION chip crossing the
cable and the device's screen lighting with the same rows, the button
pressed and APPROVED, a SIGNATURE chip crossing back while the key gets its
ring and NEVER LEAVES. Built because a signing flow drawn as `steps` is
four boxes of words; this shows where things are. Portrait stacks the
cards. For any signer kept off the network: a hardware wallet, a multisig
co-signer, a QR wallet, a passkey.

    Shot(graphic="airgap", payload=([("Send", "0.5 BTC"), ("To", "bc1q7k...9x4f")],
                                    "SENDING FROM A HARDWARE WALLET"))

A sentence after it can hold it (`None`): the last state, with NEVER LEAVES
on the key, is the picture for "the key never leaves the chip".

## `relay` - one address handed from screen to screen, wrong from the first (2026-11-20)

Built for `optimizely-hack`: the hijacked script rewrote the address *on
the page*, so the copy, the wallet app and the hardware wallet's own screen
all agreed - on the attacker's address. Nothing drew a check that passes on
the wrong thing (`lookalike` sets two addresses apart, `blindsign` is a
screen disagreeing with what it signs). Reuse it for any source poisoned
upstream: a swapped QR code, a hijacked deposit page, an invoice edited in
transit.

    Shot(graphic="relay", payload=(MEANT, ATTACKER,
         ["The page", "Your wallet app", "Your hardware wallet"],
         "ONE ADDRESS, THREE SCREENS",
         ("EVERY SCREEN MATCHES", "THE ATTACKER'S ADDRESS")))

`len(places) + 1` reveals, one caption chunk each: the source card with the
meant address typing in and then scrambling into the attacker's (red
SWAPPED pill on its bottom edge), one card per further place with an arrow
and a green MATCHES pill, then the verdict under the row. Landscape is a row
of cards (the address in three rows), portrait a column (two rows). Cues: a
pan per card, `glitch_cut` on the swap, a cross on the verdict. Give its
sentence a gap of ~1.3-1.6s so the verdict is read. The meant address is
made up - say so in the description; the attacker's can be the real
published indicator. Two places and no verdict (`("", "")`) make a cover.

## `breach` - a field of addresses, emptied wave by wave (2026-11-12)

The replacement for `pile` when the money was in *many* places. A 16 x 13
grid of squares, each the same number of addresses (the legend says how
many - pick a figure that divides: 5,200 / 208 = 25). Two reveals: the
field arriving, then each wave spreading from its own point and turning
its squares hollow red while the figure counts up with them and WAVE k OF
n tracks it; the verdict lands when the last square has gone. Works in
both frames. Hold it (`None`) under the next line - or, in a Short, which
cannot hold, pass an eighth element (`after`, "0 devices touched"): a
third reveal, set under the verdict, for the sentence that follows.

    Shot(graphic="breach", payload=("5,200+ ADDRESSES", 1816, "BTC", 4,
                                    "COLDCARD, 2026", "DRAINED",
                                    "1 square = 25 addresses"))

## `diary` - a month of days, and the days memory keeps (2026-11-13)

`Shot(graphic="diary", payload=(levels, flagged, groups, title, legend))`.
Built for `what-makes-tinnitus-worse`, because the library could not draw
recall bias: "you remember the bad night after the wine, not the four bad
nights without it, or the wine before a fine night" is a claim about
*which days of a month you look at*, and a list of the three traps says
the words without showing any of it. Both formats; portrait-safe.

- **The month is reveal 0**: 28 squares (7 across, Monday first) arrive in
  a diagonal sweep, brighter on louder days, with a dot on the days the
  suspect was there. Write its chunk as the hinge ("Here is a month of it,
  one square a day.").
- **Each group is one more reveal**: its days ringed in the group's colour
  (red, cool blue, white by default; a fourth tuple element overrides),
  its line set beside the month (under it in 9:16), and every day outside
  the rings stepping back toward the background so the eye goes where the
  voice is. `groups` is `[(head, line, [day, ...]), ...]`.
- **Title it as an example** ("ONE MONTH - AN EXAMPLE"). A drawn month with
  no such word reads as somebody's real diary.
- Reusable for any "track it before you blame it" subject: spikes, sleep,
  trades made on a feeling. A signature beat: it rests for two videos
  (`script_check`'s `beat-rotation`).

## `reserve` - a dollar lent on, and who keeps the interest (2026-11-16)

`Shot(graphic="reserve", payload=(you, issuer, bill, kept, yours, verdict,
title))`, `you`/`issuer`/`bill` as `(name, sub)`. Three cards - you, the
issuer, the bill - and four reveals, four caption chunks: the deposit (a
`$1` chip to the issuer, a token chip back), the loan (the `$1` on to the
bill, which lights), the interest (coins stream from the bill to the
issuer for the rest of the shot, `kept` sets on its card), and yours (a
dashed line from the issuer back toward you stops at a barrier with a
cross; your figure turns to `yours` in red, `verdict` under it).

Built for `stablecoin-interest`, because the pair's one fact - a
stablecoin dollar is lent to the US government and the holder gets none
of the interest - is a payment going one way while the line back is
blocked, and `pile`, `sweep` and `diagram` each draw something else.
Reusable for any "your money earns, someone else is paid": a bank deposit,
an exchange balance, a fund's fee. Both formats; portrait stacks the cards
with you on top. Labels shrink to fit their card and raise below 70%.
Cues: `pan` on the deposit and the loan, `reveal` on the interest, `cross`
on the barrier (`flow_times`). Give its sentence a gap of ~1.4s so the
cross lands before the cut. A signature beat: it rests for two videos.

### `spotlight` on a dark photograph: `snap=False`, and a wide region (2026-11-13)

`what-makes-tinnitus-worse` put two spotlights on dark Pexels photos and
both rings grew to the whole picture: `snap()` reads a black ground as the
plain ground of a page and every lit part as ink. The payload's fourth
element, `False`, uses the region as given. Then give the region a wider
shape than the frame: the camera fits it to 80% of the frame, so a
frame-shaped region ends near the bottom edge and its label jumps above the
ring, up against the watermark. A region about three times as wide as tall
keeps the label under it.

## The ruled ground, and the grid chapter card (2026-11-13)

The editor: "a lot of channels use plain dark background with
vertical/horizontal lines, we can create our own for some segments with
visuals or explanations" and "lets try different overlay for the title
sections, the current one doesnt fit that well".

- `Shot(ground="grid")` draws a beat on `base.grid_ground`: near-black with
  the brand's hue, a hairline every 60px and a brighter one every fourth,
  a soft bloom in the middle, a vignette, drifting at 9 px/s by `subpixel`.
  The old graph paper was dropped for juddering a whole pixel at a time and
  for being behind every beat; this one moves smoothly and a script asks
  for it per shot. Use it for the explaining beats (a loop, a chart, bars,
  steps), not all of them - the brand gradient stays for the rest.
- **In a Short too, from 2026-11-25.** `crypto/build._short_factory`
  dropped `ground` (and `emblem`) until then, so every Short asking for the
  ruled ground since 11-13 drew its beat on the water instead - seen on
  `bitcoin-ponzi`'s first render. `test_short_factory_keeps_the_ruled_ground`.
- `render_long(chapter_style="grid")` sets every chapter card on that
  ground: "02  /  KICKER" small and tracked in the brand colour with a
  hairline drawing out under it, the title in the display face typed on
  the usual clicks, and four corner brackets closing in on it. First used
  on `what-makes-tinnitus-worse`, approved there, and the long-form default
  since (`chapter_style="band"` for the old card).
- `diary` takes a sixth payload element, an emoji drawn on the flagged
  days and in the legend in place of the dot ("at the calendar where we
  mark wine use wine emoji glass").
- `spotlight` takes a fifth, `open_tight=True`: start already on the first
  region, so a second spotlight on the same picture continues the first.

### Labels on a photo name parts of the photo, not instructions

The `callout` on a profile with "The jaw" and "The neck" was turned down
("we point at the image but mention very specific words"): the narration
was a check to do ("if the sound changes when you clench your jaw, or when
you turn your head"), and a leader to a jaw says nothing the word does not.
Actions go in a list beat (`grid` with an icon each); `callout` is for
labelling things the picture shows (the journaling photo's "how loud",
"how bothered" worked, and stays).

## `ponzi` - who pays whom, with someone in the middle and without (2026-11-25)

`Shot(graphic="ponzi", payload=(mode, left, middle, right, label, verdict,
title[, coin]))`, the three cards as `(name, sub)`, left to right: who is
paid, the middle, who pays in. Built for `bitcoin-ponzi`, because the
pair's argument is one picture drawn twice - money running *through*
someone in the middle, then the same cards with the middle empty - and
`reserve`, `pile`, `pool` and `diagram` each draw something else.

- **`mode="ponzi"`, three reveals, three caption chunks**: in (coins stream
  from the right card into the middle, for good), out (coins stream on to
  the left card, `label` over the lane - "'RETURNS'"), stop (the inflow is
  crossed out and dries up, the outflow dries up 0.8s after it, the middle
  card turns red with `$0` and `verdict`).
- **`mode="market"`**: the middle card is dashed and grey from the start;
  `$` coins run from the right card straight through it to the left, `coin`
  chips run back. The three reveals are the trade, then `label` and
  `verdict` set under the middle card (inside it in 9:16).
- Reuse it for any "is it a Ponzi?" claim: a yield product, a referral
  scheme, an exchange paying "interest" out of deposits.
- Both formats; portrait stacks the cards (who is paid on top). Names
  shrink to their card and raise below 66%; the market lines are checked
  against the room under the card.
- Cues from `flow_times(rv, mode)`: `pan` on the first two reveals, `cross`
  on the collapse or `reveal` on the market lines. Give its sentence a gap
  of ~1.6s so the collapse lands before the cut.
- A signature beat: it rests for two videos (`beat-rotation`).

## `peers` - bitcoins moving wallet to wallet, with no centre (2026-11-25)

`Shot(graphic="peers", ground="grid", payload=(title, label))`. A loose
field of wallets, each linked to its three nearest, and coins carrying a
drawn bitcoin sign travelling the links for the whole shot; a wallet glints
as a coin lands. Nothing sits in the middle. One reveal, the optional
`label` band. Fixed seed, so a re-render is identical. Portrait-safe.

Built for `bitcoin-ponzi` on the editor's note: "replace one of the later
[stock clips] with custom screen of moving bitcoins". A `pile` was tried
first and is the wrong picture here - coins pouring into one bin is the
Ponzi's pot. Reach for `peers` under any line about a network nobody runs,
or a closing question about Bitcoin itself, in place of a clip of cash.

- **The display face has no U+20BF.** `peers.coin_sign` draws the sign: a
  bold B with two short bars through its top and bottom. Use it wherever a
  beat needs a bitcoin on a coin; `pile`'s one-character `glyph` cannot
  draw it.
- Coins are 34px in 16:9 and 40px in 9:16 (radius) - the first test at
  21px read as dust at full frame.

## `honeypot` - a token anyone can buy and only its creators can sell (2026-11-19)

`Shot(graphic="honeypot", payload=(you, owner, pool, rule, note, exempt,
title[, pay, token]))`, `you`/`owner`/`pool` as `(name, sub)`. Built for
`squid-game-token`, because SQUID's whole story is one door that lets one
direction through: `pool` drains a pool, `sweep` empties a wallet,
`blindsign` is a screen against a signature, and none of them shows the
same contract passing a buy, refusing your sell and waving the creators'
sell through. Reuse it for any honeypot token, a transfer blacklist, a
"trading not enabled" flag or an exchange freezing withdrawals.

You and the creators on one side, the contract as a gate across three
lanes, the pool on the other. **Four reveals, four caption chunks, in one
sentence**: the buy (`pay` through, `token` back, a tick), your sell (the
chip stops dead at the gate, shudders, slides home; a cross and `rule` in
the negative colour), the rule (`note` under it), the creators (their
card lights, their chip runs straight through, a tick, `exempt`).

- Both formats; portrait puts you and the creators side by side above a
  horizontal gate, the labels centred under it.
- `__init__` raises on a card name or line wider than its card and on a
  label wider than the room between gate and pool (~390px in 16:9: "THE
  GAME NEVER LAUNCHED" fits at the note's size).
- Cues from `gate_times`: `reveal` on the buy, `cross` as your chip hits
  the gate, `pan` on the creators' sell. Give its sentence a gap of
  ~1.6-1.8s so the last tick lands before the cut.
- A signature beat: it rests for two videos (`beat-rotation`).

## `tiers` - graded rows, each item dropping into its row (2026-11-19)

`Shot(graphic="tiers", payload=(rows, items, title, shown, until))`, rows
`(label, sub[, colour[, empty line]])` top to bottom, items `(row, label,
emoji)` in the order they are named. Built for `tinnitus-treatments-ranked`,
the channel's first E26 ranking: the 2026 guideline grades every treatment,
and a ranking's whole claim is *which row a thing sits in*. `grid` is a flat
set, `checklist` a verdict per item with no tier, `compare` two columns.

- **The board comes back.** Pass every item the video will ever place in
  every appearance; `shown` is how many are already on it when the beat
  opens, `until` how many when it ends. Layout never moves between
  appearances, and the rows the voice is on stay lit while the rest step
  back. `tiers_board(shown, until)` in the script keeps it one line.
- **Three modes**, one caption chunk per reveal: items `shown..until`, one
  each; nothing new (`shown == until == len(items)`), one reveal that rings
  the whole board; no items at all, one reveal per row - the grades
  explained before anything is on them.
- **A row's fourth element is the line it shows while empty** ("No
  treatment got this grade"). Leave it off until the video says it, or the
  twist is on screen from the first board.
- Colours run top to bottom gold / `positive` / `primary` / `negative`;
  the third element of a row overrides. Card text wraps by measured width
  to two lines and raises past that; a row label wider than its block
  raises (Arial Black 36 in 16:9: "ADVISED AGAINST" fits a 420px block,
  "STRONGLY RECOMMENDED" does not).
- 9:16: each row is a band with its cards two to a line under it. Nine
  items in four rows runs past the caption line - a Short takes three rows
  (the top row said, or drawn once at the twist).
- Cues: a `tick` as each card lands. A signature beat: it rests for two
  videos (`beat-rotation`). Reuse for any ranking by evidence or by rule.


## `voice` - voices compared by ear, each playing as its waveform does (2026-11-21)

Built for the OktAI opener: the robotic read, today's AI read, then Oktay
himself. `Shot(graphic="voice", payload=([(label, note, sample), ...],),
samples=(sample, ...))` - one row per sentence, revealed as its sentence
starts. A row's `sample` is an audio file made a sample with
`samples.register(path)`; it plays in the pause after the row's sentence,
**at the voice's own loudness** (it is there to be compared, not heard
carefully), and its bars fill gold under a playhead while it plays. A row
with no sample is the narration: its strip breathes while that sentence is
spoken.

The pause has to be written: give each naming sentence a gap of the clip's
length plus about half a second (`Section.gaps`). At 1.0s or more a gap is
real silence even inside one recorded take (`recorded.LONG_GAP`); below
that, a person's own short pause would be kept and the clip would sit on
the next line.

## `wall` - a grid of our own beats, each playing in its tile (2026-11-21)

`Shot(graphic="wall", payload=([(graphic, payload), ...], "TITLE"))`, up to
six tiles. Each tile is a real beat from `BEATS` drawn at full size with its
own payload and scaled into the grid, so a viewer sees exactly what a video
of ours shows; tile `i` arrives on caption chunk `i` and plays for
`wall.PLAY` seconds, then holds (which also keeps a six-tile wall from
costing six beats a frame - about half a second a frame while they play).
Built for the OktAI opener's graphics chapter ("we need to be more visual,
more examples"); also a teaser of what a video will show, and a "same
layout every time" demonstration with four `stat` tiles.

## `phones` - vertical videos playing side by side in phone frames (2026-11-21)

`Shot(graphic="phones", payload=([(clip, label, note[, offset]), ...], "TITLE"))`,
up to three. A 9:16 Short in a 16:9 card loses the top and bottom - its hook
and its captions - and a phone keeps them. The label is the number that
matters, in the brand colour ("Half gone at 7.1s"), the note the line under
it. A missing clip draws an empty phone, so a draft shows the layout before
the files exist (`oktai.own` / `fetch_own` for our own published videos).

## `lesson` - the problem, the fix, or a count, on one card (2026-11-23)

`Shot(graphic="lesson", payload=(kind, text, note, value, pips, label))`,
`kind` one of `problem` (red label), `fix` (green), `learned` or `count`
(the brand gold). One dark glass card on the ruled ground, as tall as what
it holds, the video's 3D emblem breaking out over its top-right corner; the
words arrive one by one, a `count` counts its `value` up with a pip per unit
(`pips=True` or an emoji). The OktAI editor's note on the plain `stat` - "too
plain, try a different layout and some sfx, use the dark background with the
lines" - and on a pull quote with a tick for "Keep the answer for later":
"a lesson screen, reused where it makes sense; the same screen in another
version shows the problem, so it fits together". Sounds: the card set down
(`sfx.card_drop`), a soft mark on a problem or fix label, a rising pip a unit.

## The 3D emblem, in place of the arcs (2026-11-21)

`stat` and `quote` fill an empty picture column with an emblem. It was four
gold arcs in every video of every channel, and the editor's note was that it
is "boring and repetitive ... maybe something 3D, a different one for each
video". It is now a lit 3D object rendered in Blender (`core/emblem3d.py`):
the shot's own (`Shot(emblem="microphone")`), else the video's, picked from
the brand's set by the video's name (`emblem3d.SETS`) so every video gets
its own with no script change; `emblem="arcs"` keeps the old drawing, and
without Blender on the machine the arcs are drawn. Objects: microphone,
headphones, coin, padlock, clapper, note, play, chart, wave, bulb.

## A verdict on any shot: `verdict=` (2026-11-21)

`Shot(..., verdict=("wrong", "Says nothing"), verdict_at=0.55)`: the picture
plays clean, then drains of colour and takes a red cross with a stamped
label - or a green tick for `"right"`. For showing the mistake rather than
describing it: a generic stock clip under a specific line, the overcorrected
slideshow, the "obvious fix" quote. `core/verdict.py`.


## OktAI audiobook beats (2026-11-27)

Reusable graphics added with the AI audiobook pair. `book`, `distill` and
`diff` live in `beats/book.py`; the other entries live in `beats/story.py`.
Pass each constructor's positional arguments as the shot's `payload`.

| Beat | Payload | What it shows |
| --- | --- | --- |
| `book` | `(cover, title, note, facts, kicker)` | A square cover kept whole, with facts on chips. |
| `distill` | `(groups, title)` | Groups of article titles flowing into their book cover; each group is `(titles, cover, before, after)`. |
| `diff` | `(rows, title, kinds)` | Labelled versions of a line with their differences marked; rows are `(label, text)`. |
| `ask` | `(emoji, question, note)` | An animated emoji and a question. |
| `playtime` | `(items, title, total)` | A playhead across segments of actual length; items are `(cover, seconds, label)`. |
| `shelf` | `(covers, title)` | Individual covers flipping over from sealed cards; entries are `(cover, label)`. |
| `drop` | `(covers, badges, title)` | Store badges dropping onto products; badges are `(image, label)`. |
| `chat` | `(messages, people, title)` | Messages and typing dots with avatars; people map a name to `(avatar, label, side)`. |
| `tiles` | `(items, title)` | Square fact tiles; items are `(value, label, emoji)`. |
| `ratio` | `(rows, title, n)` | People lit to illustrate shares or ranges; rows are `(label, share, note, kind)`. |
| `say` | `(phrases, gold)` | Cinematic type with selected words in gold; use `subtitle=False` to avoid duplicate text. |
| `searchbar` | `(query, clip, focus)` | A typed query above its results recording, without browser chrome. |
| `scene` | `(layers, title, captions)` | A screen placed by hand (2026-12-02): GIFs, pictures, typed text, tilted pills, a badge, speech bubbles, flying files, tall numbered cards, an arrow - each layer timed on a caption with its own sound, and its own 9:16 place in `v`. For a screen the editor describes that no beat draws (`beats/scene.py`). |

The same beats accept the current brand and frame; their caption-aligned
reveal times come from the shot, as for the existing drawn graphics.

## `race` - balances racing over the same days (2026-12-04)

`payload: (runners, stops, title, since, lead, note)` (`note`: small print
under the title), runners `[(name, values,
icon, colour)]` with one value per day. Built for OktAI's `claude-vs-whales`:
each caption moves the lines on to the next day in `stops`, so one race is told
over several shots (`since` is the day the shot opens on), with each runner's
icon, name and money at the head of its line. The view is as tall as the money
on screen, so an early gap reads and the last day's fall has room. `lead` keeps
one runner bright. `chart` stays the beat for one line and no scale. Works in
9:16.
