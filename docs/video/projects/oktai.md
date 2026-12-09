# OktAI - Oktay's own channel

**"OK, AI. Let's build."** The channel teaches what we build with AI and how
it makes money, shown from the inside. The plan, the video slate, links and
affiliates are in `docs/oktai-channel-plan.md`; the ChatGPT prompts for the
logo and banner in `docs/oktai-brand-prompts.md`. This page is only how a
build differs from the crypto and tinnitus pairs - everything else
(`workflow.md`, `longform.md`, `shorts.md`, `beats.md`) applies as written.

## What is different

| | Crypto / Tinnitus | OktAI |
| --- | --- | --- |
| Voice | Kokoro (`mia`) | **Oktay's recording** (`core/recorded.py`) |
| Face | none | **the camera box** at chosen moments (`core/facecam.py`) |
| Brand | `CRYPTO` / `TINNITUS` | `OKTAI` in `core/brand.py` |
| Source | an article | something we built, measured or sourced |
| Pair | long + Short | long + Short, both read in one sitting |

## The run

`/video-oktai` (`.claude/skills/video-oktai/SKILL.md`): topic, research,
both scripts and their checks, then `tools/oktai_script.py <name>` hands
Oktay the page to read and the run stops. **Nothing is rendered before his
recording** (his call, 2026-11-26: a Kokoro draft "wastes time, battery and
usage"); the first render is the real one, with his voice. When the recordings
arrive in `~/Movies/OktAI/<name>/` (`long.*`, `short.*`, optional
`long-cam.*` / `short-cam.*`), `tools/oktai_recording_check.py`
checks them and `video_automation.oktai.build_long` / `build_short` build the
pair with his voice and the camera box.

## The look

The portfolio's (oktayshakirov.com): the `oktai-night` backdrop (near-black
sky, two soft blooms, a few dim twinkling stars - a full starfield behind
type was rejected on tinnitus), the portfolio gold `#ffdb70` as `primary`,
and the "oktAI" wordmark ("okt" white, "AI" gold, Poppins SemiBold).
**No watermark on the videos** (`Brand.watermark=False`, the editor's call
2026-11-21): the marks exist to promote a domain, and this channel is the
person. The wordmark is for covers and cards. Both
assets are drawn by `tools/oktai_brand.py`; the Poppins files are the
portfolio's, in `assets/brand/oktai/fonts`. When the ChatGPT logo arrives,
replace `assets/brand/oktai/wordmark.png` - the brand points at the file.

**The picture rules from the third draft (the editor, 2026-11-23):**

- **Cards show footage, never a text placeholder** - a robot for "the same
  robot voice", a stopwatch for "the first seconds" (`reel` docstring). A
  text card is the exception when nothing else can show it.
- **Text screens are polished**: a hand-set headline is
  `Shot(graphic="chapter", payload=(text, None, "headline", None, None))` -
  typed, no rule over it, no film dust (`filmfx.kind`).
- **The sky is the portfolio's** (`painted.OKTAI_NIGHT`): near-black, a
  three-size starfield, three falling stars a 24 s loop.
- **Yellow subtitles under the long form** (`oktai.SUBTITLES`,
  `render_long(subtitles=)`), 44 px, at the bottom.
- **Every red or green mark has its sound** (`sfx.verdict_wrong` /
  `verdict_right`).
- **Our own videos as they sit on YouTube** - `window=("youtube", title,
  "Channel · N views · age", avatar)`, numbers read with yt-dlp that day -
  instead of a bare clip with a label.
- **Claude Code at work**: `screenplay.claude_chat(prompt, reply, tools)` in
  place of some plain terminals - the prompt said plainly, real files and
  sizes. The channel's point is that a person with AI beats either alone:
  say "Claude made it", not "I made it".
- **Cards are read, not glanced at**: a strip walked on a path travels at
  1.0 s; a list of five is a row of tiles (`logos` with stills,
  `oktai.still`), not a strip; a lone logo is capped (it went soft at full
  size); a stat can show its count as pips (`stat` payload's fifth item).
- **Stock faces only as the marked mistake, and then really stock**: people
  who smile into the lens, where the line says "smiling strangers".
- **Site screens show the videos**: the app and audiobook cards are hidden
  (`PROMOS` in the project), and ad slots collapse everywhere.

**From the third draft's review (2026-11-23):**

- **An example is framed as one.** A picture of an old video, a re-drawn
  sentence, the sound waves "made for this one" sit in a `window=("player",
  ...)` or `("youtube", ...)`; a full-frame graphic is this video's own
  point. Never mix the two looks.
- **The number, problem and fix screens are one card** (`lesson`): red "THE
  PROBLEM", green "THE FIX", gold "WHAT I LEARNED" or a count with pips, on
  the ruled ground, with sounds - not `stat` or a pull quote.
- **The end screen**: "Thanks for watching", big and centred, no channel
  name (`chapter` style `"headline"`), the camera box with it to the end.
- **The camera box is landscape** (3:2, the full camera height, the mic in
  frame, the right side cropped): bottom right in 16:9, bottom centre in
  9:16. Only on a personal aside and the ending - not in the first minute.
- **A card is read before it moves**: a chapter's way in keeps 2.2 s of
  room after its line (`lead_gap`), and a strip's last window gets a pause.
- **Space, not dust**: the sky has no grain and a falling star every 4 s.

**From the fourth review (2026-11-24):**

- **The channel's own bed, soft and low** (his call: "different background
  music for this channel ... something soft"; most creator explainers run a
  quiet lo-fi or ambient bed, some none). `assets/brand/music/oktai-bed.wav`,
  a lo-fi instrumental rendered locally with ACE-Step (ours, MIT), 12 dB under
  the other channels' level since 2026-11-24 (6 before; `oktai.MUSIC_LUFS`), up for the opening and each
  chapter's way in (`render_long(music_swell=True)`, `audio.swell`). The
  examples from the other channels keep their own music.
- **His error sound on every red mark** (`assets/brand/sfx/verdict-wrong.mp3`).
- **A card is read before it moves on**: more items than captions arrive one
  by one, never one-then-the-rest (`plan.reveal_times`, both engines); a
  chapter window already passed is blurred with a check and no label; a
  strip can wait on a card (`path=[0, 1, 2, 2, 3]`); a wall of counting
  numbers gets a pause after it.
- **Claude Code chats play whole**: `screen(..., zoom=1.0, idle=1.0)` - no
  zoom onto a corner, no idle sped up - under two sentences.
- **An example is never from this video** - "Money." as an older video's
  chapter title, in a player.
- **The camera box is gone before the TV-off** at the end, with half a
  second of the end screen alone between them (`TV_OFF_CLEAR` 1.4 s; at
  0.9 s the two read as one motion).
- ~~In a Short, the examples play under the voice~~ - reversed the same
  day, see below.

**From the fifth review (2026-11-24), the recorded cut with pickups:**

- **An example plays out before the next line, in a Short too** ("the
  shorts still overlap the music example or AI voice example with my voice
  over, we don't wait for it to finish"): `build_short` no longer sets
  `samples_under`; the line before an example gets `_after(clip)`, and a
  chapter Short keeps every pause the long form wrote.
- **A list on a strip is read in written pauses** ("add a gap on the voice
  before 'the same template' so there is time to see the stock clips"):
  each named card its own sentence with a gap of 1.0 s or more (shorter
  pauses are capped at `max_pause`), and a stop after a pause travels *in*
  it - `reel` option `lead` per stop - so the card lands on its words.
- **A chapter opens on its own window** ("no need to show the transition,
  just zoom out a bit to see the check on the previous one"): `reel` option
  `open=0.78`, no glide from the last window (`chapter_window`).
- **Numbers over an ordered lineup**: the roadmap's tiles carry "#1"-"#5"
  (`logos` payload `numbered`).
- **Show a mistake the way it was made**: the overcorrection's labels are
  plain type on the footage (`reel` option `labels="over"`), not a card's
  title - "like the real example".
- **An example appears once**: the opener's slop and the picture chapter's
  quantum cut were the same video; the opener shows the price explainer.
- **The prompt is the line to read**: a Claude Code chat types its prompt
  under a yellow highlighter (`claude_chat(mark=True)`, the default).
- **A wall of animations gets 2-3 s after its line** (the graphics wall
  3.0 s, the "same layout" wall 2.7 s): its tiles play for 4.5 s.
- **The giveaway in short quotes**: a bar of "gave it away" names what was
  said, paraphrased and generic ("It was Hal Finney."), not the full line.
- **A comparison says what is the same**: under the two AI voices, "*Both
  are text-to-speech voices reading the same script." (`voice` payload
  `footnote`). It does not say "the same model": the first is macOS `say`.
- **He is the judge, in his own face**: "The judging" is his avatar
  (`assets/brand/oktai/oktay-badge.png`), not Kokoro.
- **A page he reads from is cropped to the script and recording**: the
  script page hides its header, instructions and Start button and carries a
  REC dot (`screen(..., rec=True)`, `core/rec.py`).
- **No camera box from a pickup**, none on the end screen: a pickup's room
  and light differ from the take's. A pickup line whose voice does not match
  can go - "English isn't my first language" did.
- **Sound under data is data**: a shot can name its place-sound
  (`Shot(ambience="digital")`, bit chirps) where its stock folder's name
  would give a server room's fans.
- **The pickups are matched to the take** (`recorded.match_pickups`): the
  take's spectrum and level, before the chain; and the chain's EQ moves the
  voice 70 % of the way to the channel voice, 5 dB a band at most (was 60 %,
  4 dB) - clearer at 3-8 kHz. The level range was already 3.5 LU, so still
  no compressor.
- **Stock picked by hand is fetched by id**: `core.stock.video(id, slug)`.

**The sound (2026-11-24 evening), from his reference video and four
samples - "new tone sounds the best, better than the original":**

- **The voice is aimed at a creator's voice, not the AI voice.** Toward
  `noah` (bright, synthetic) his read came out 8-11 dB hot at 3-5 kHz -
  "very punchy, maybe even loud". `recorded.TARGET_LTASS` is now his
  reference video's spectrum, matched 80 %, 6 dB a band at most.
- **The close mic's boom is cut hard**: 24 dB an octave under 100 Hz and
  -3 dB around 200 Hz (`clean_chain`). His take sits 23-26 dB over 1 kHz at
  100-126 Hz.
- **No real compressor**: one 2.5:1 catcher 10.5 dB over the speech, for
  plosives. Compression lifts the room's tail (11 -> 9 dB down after a word).
- **The bed 12 dB under the other channels' (`MUSIC_LUFS` -35)**: ~17 dB
  under his voice; mixing guides put music 18-20 dB under narration.
- **De-reverb is ready, not on** (`recorded.dereverb`): his room's tail is
  11 dB down 20-50 ms after a word, a treated creator's 26; at two
  strengths it reached 21 and 23 dB with words heard as well. He preferred
  the sample without it.
- **Pickups are cleaned, then matched** (`match_pickups` after
  `clean_gaps`): matched first, a final "s" read as a breath and was cut.
- **A split line keeps its own words' times**: where `_split` moves a
  boundary past Whisper's start of the next word, that word's caption is
  clamped into its own line - it came up 1.8 s early, before the written
  pause, and the reel's card travelled with it (the first render, caught
  before it shipped).
- **A highlight holds the screen camera**: `screenplay.mark` logs where it
  is drawn (`focus` events) and `screenrec` holds the zoom there as on a
  click, without a ripple; drawn in the idle zoom-out it was unreadable.
  Red on the policy page: yellow vanished on Google's pale-yellow notice.

**From the last reviews (2026-11-25):**

- **Our channels, not our sites**: a "my videos" screen is the YouTube
  channel itself - dark (`screenplay.YOUTUBE_DARK`, YouTube ignores the
  browser's scheme signed out), the EU consent page declined before
  filming (`_decline`), header, tabs and side menu hidden, **Popular**
  picked before filming (`Browser(before=...)`), one slow scroll
  (`screenplay.glide`), no zoom (`screen(..., zoom=1.0)`), no pointer. "It's
  hard to focus ... we do too much": one thing per screen.
- **Hide what is not the point, in code**: Tinnitus Help's popular uploads
  are sound-therapy sessions, not slop; any grid item whose title ends in a
  duration ("(20 Minutes)") is removed as it renders.
- **A pause under 1.0 s is written as `recorded.Pause(0.3)`**; plain gaps
  under 1.0 fall back to his natural pause (max 0.4). The slop list went
  1.0 / 1.8 -> natural / 0.3 ("too slow", then "reduce it more").
- **His voice at 215 words a minute** (`oktai.TARGET_WPM`, 190 until
  2026-11-25): he tried 200, 224, 220, 218 and settled on 7.5% over 200.
  Pitch kept; captions, cuts and the camera box follow the same edit.
- **A take that never touches the mouse shows no pointer** (no resting
  hand), and the mouse is parked after a setup click - it hovered the first
  video card. A screen render is reused while its take's digest holds:
  change the recorder, delete the capture.

**Recording (2026-11-24, from the take's own numbers):** peaks at -16 dBFS
and speech at -34 dBFS leave 10 dB unused - gain up until the loudest words
peak near -10 dBFS. The room is quiet (-71 dBFS) but live: closer to the mic
(10-15 cm, or 5-10 for a dynamic mic) gives the voice 6 dB over the echo for
every halving of distance; aim it at the mouth from slightly to the side;
something soft behind the mic and on the desk. Pickups in the same place,
distance and gain as the take - his were another room, 3 dB boomier.

**From the ai-audiobooks draft (2026-11-26):**

- **A square product is never in a player.** "The player component doesn't
  work well for audiobook covers since they are square and being cropped
  inside a landscape box. Also no time and link needed for them." A cover is
  the `book` beat (whole, on a turn, its facts as chips); a row of covers is
  `logos` (square tiles now); a cover's parts are walked with `spotlight`.
- **New components, so the videos don't look identical** ("add some new
  reusable components and don't make all videos look identical"): `book`,
  `distill` (real article titles flowing into the book they became) and
  `diff` (two versions of a line, the difference marked) - in
  `toolbox.md`. Each video should bring at least one beat the last one
  did not have.
- **A cut-out of him is fitted, not blown up** ("the photo of me ... is very
  big and goes out of the viewport"): `behind` fits a transparent PNG
  whole, standing on the bottom edge, on the brand's dark with a glow.
- **A consent banner is removed, never clicked** - the Osano one on
  authorsrepublic.com joined `screenplay.CONSENT`; fixed menu bars and
  floating widgets go in the take's `hide=`.
- **No same cut-out twice** in one video: the close calls back the
  opener's shortcut, marked, instead.

**From clean-storage (2026-12-01), his brief and Sanji Nai-Chien's channel
as the model ("I like the thumbnail, editing, the facecam, the style"):**

- **The round camera**: `build_long(..., cam={"round_": 260, "sound": True})`
  - a small circle with a white ring (`facecam.ROUND_RING`), head and
  shoulders, bottom right (9:16: bottom centre, 300). His words: "a bit
  smaller than usual, to not be able to see much from the details" - the
  face is for trust, not for the room. It pops in from its centre with a
  soft `pop` and leaves with a short swish (`sound`).
- **A sound under every move, quietly** ("a lot of sfx in a lot of
  movements, transitions and effects without overdoing it"):
  `push_sound=True` lays `sfx.swish_soft` under every plain push
  (`transitions.push_cues`, at most one per 1.2 s), on top of the beats'
  own pops, ticks and verdicts.
- **The music is his pick per video, from three renders.** He asked for
  "lofi or some pads" and three examples before the edit: render three 90 s
  ACE-Step beds (`create-song-automation/projects/oktai-bed-*.md`), send
  the MP3s, no video samples ("no need to render samples just give me the
  audios"). clean-storage: soft pads, looped as `oktai-bed-pads.wav`.
- **Terminal screens show only their lines**: one take per point - `df`
  alone for the free space, `du` alone for Archives, the scan's own
  sub-section for the rest - in a 960x540 page at `zoom=1.0`, long lines
  wrapped. The first cut put the whole scan in a 1300 px page: the type
  was tiny, the auto-zoom chose comment lines and cut paths on the right.
- **A real run is pasted, not retyped, and private names stay out**: the
  scan's output is saved in the project folder and read by the script;
  two emulators named after other people's projects were left out by
  naming the four shown in the command itself.
- **`scan.sh`'s `du -sh ~/Library` can hang** (no CPU for minutes - a
  protected or iCloud folder): run the script without the TOP-LEVEL block;
  no screen uses it.

**From his review of clean-storage's first cut (2026-12-02):**

- **A "show what we built" video stays short.** "Its okay to make longer
  videos but not for this topic ... there is no tutorial or anything they
  have to wait for." 6:04 went to 3:52 by cutting asides for other
  audiences (the video editor, the photographer, Windows), caveats a
  tutorial would need (permissions, the sandbox trap, du vs df) and lines
  that say again what a later chapter shows. Ask of every line in Part 1:
  does the viewer of *this* video need it? A cut of a finished render is
  `ffmpeg` by caption times (from the start of the struck caption to the
  start of the next kept one, 15 ms fades); then the lines leave the script.
- **The ground is a road** (`core/road.py`, `OKTAI.backdrop="oktai-road"`):
  his reference's endless grid floor that bends, dim grey on black, the
  camera moving forward. It replaces the night sky and the flat ruled
  sheet (`ground="grid"` draws the road on this brand).
- **A screen he describes is a `scene`** (`beats/scene.py`): layers placed
  and timed by hand - GIFs, pictures, typed text, tilted gold pills, a red
  badge, speech bubbles, flying files, tall numbered cards, an arrow - each
  on a caption (`("r", k, off)`) with its own sound. One beat for all of
  them, rather than a beat per screen; `v` holds a Short's layout.
- **His sound kit** (`sfx.FILE_SFX`, files in `assets/brand/sfx`, out of
  git): `windows_error` for a full disk (the alerts land on its hit),
  `trash`, `success`, `fail_reaction`, `fart`, `hell_violin`, and his pop
  `pop_oktai` - the OktAI default for an element landing (`KITS["oktai"]`).
  The synthesized `pop` stays for other reveals ("sometimes use the old
  one"). A list item can name its own sound: `steps(..., sounds=[None,
  "trash", "success"])`.
- **No place-sound under a laptop** (`ambience.KEYWORDS`): "a laptop doesn't
  need white noise ... we often add irrelevant bg sound to clips". Laptop,
  keyboard and desk folders no longer get the office bed.
- **The first word of a line must be whole.** "You" and "I'm" lost their
  starts (Whisper heard "am"): a first word heard wrong in the report is a
  clipped onset - look at the level before the take's start and pin the
  line from the word's real onset. A line ending on a deep breath before
  the next is pinned to end after its last word.
- **The camera stays through the opening lines** he chooses ("until 'huge
  files you don't know'"): a `FACE` entry on the second line merges with
  the hook.
- **The prompt is promised once, at the start, and shown at the end** - not
  said again before the end card.
- **The lens of `ask` is 1.5x the type**, so a letter fits inside it.

**From his second review of clean-storage (2026-12-02):**

- **Never too fast.** "Some screens show the last element or animation
  exactly before the transition." The last thing on a screen lands at least
  about a second before the cut; a moment that needs to sink in (the opener's
  alerts, a meme) gets a written break after it (`Pause`). A break may show
  the *next* screen settled before its line: `Shot.lead_in` (seconds) starts
  a shot early, in both engines.
- **Pop-ups one at a time**: about half a second apart, each with its own
  sound (`windows_error` on each alert), and what they replace gone on the
  first one (`"exit": "cut"`), not fading behind it.
- **The road follows its path** (`core/road.py`): the camera sits on the
  road and turns with it, so only the bends ahead curve - it no longer
  slides sideways. Black above the horizon, no glow; slightly bigger
  squares. **A beat with its own dotted table (`reel`, `post`) has no road
  under it** - black and the faint glow only (`Beat.DOTS`,
  `road.glow_ground`). His words: "remember this setting".
- **The camera to the end of its line, and to the side when the picture
  needs it**: `hook` is the caption ending nearest that second, so a hook
  of 3.0 dropped "not enough storage" - set it past the line's last caption.
  A `FACE` entry's third item moves it for that line ("bl": "for the second
  screen move the facecam to the left just for this one"). A line that
  turns to a new thought gets no camera ("New files..." - the entry ends
  before it).
- **Breaths, mouth clicks and long silences go, the words stay.** Measure
  the level and the 3.5-8 kHz hiss around the spot (10 ms frames): a breath
  sits 20-25 dB over the room, which `clean_gaps` takes for a word's onset
  and keeps - cut it with `drops=[(a, b)]` between the last word's tail and
  the next word's onset. A click before a line's first word: pin the line
  from the word's real onset. Two halves of one line read with a long
  silence ("...for a while. But it grows back") are made one by a drop that
  leaves ~0.2 s. A line's last word keeps its tail ("storage" runs 0.1 s
  past Whisper's end - pin to the end of the fricative, not of the voicing).
- **His sounds are heard over his voice**: levels raised for
  `windows_error`, `trash`, `pop_oktai`, `fart`; a meme's sting is checked
  against the voice's level, not by eye.
- **Talk between him and Claude is a chat or a cartoon**, not a terminal:
  the `chat` beat with his memoji and Claude's mark, a little funny and true
  to the run ("just delete everything big" - "everything big includes your
  released apps"). Speech bubbles sit above their speaker, tail down to
  them; the answer starts "I found...". A GIF on the screen leaves (`"exit":
  "pop"`) when the talk starts, and the talk is in the middle.
- **No card three times**: a `lesson` card repeated through a chapter is
  replaced by a screen of its own for the line; its corner object fits the
  line - a gear for a fix, a magnifier for checking (`emblem3d`: `gear`,
  `magnifier`, added for this).
- **A stock clip that holds a line to read** (a "Slower next build" stamp)
  gets a second more after the line.
**From his third review of clean-storage (2026-12-03):**

- **One thought, no gap.** Pauses inside a line read as one ("After the
  scan, [0.3 s] the skill sorts", "frees space. [0.5 s] But the next build",
  "really gone. [1.3 s] And it compares") are cut with `drops`, leaving
  ~0.15 s; the written gaps between sentences of one argument are 0.15-0.3 s.
  "Gaps are okay when a section finishes" - a lesson card, a chapter's end.
  Find them by word times and level (`transcribe_spans` + 10 ms dB), cut
  from the last loud frame of the word before to the onset after.
- **Show the screen being named**: "storage settings" gets the settings
  window, slid in (`"enter": "from_top"`) over the clip's empty corner and
  gone with the clip (`Overlay(until=...)`); a terminal that shows little is
  replaced by the real window (his storage settings, cut out of its
  desktop, kept in the project's folder).
- **Time passing has a sound**: a clock ticking (`clock`, the quiz's tick)
  from the end of "now you have enough room" under "A few weeks later...",
  which is typed and held before the alerts (`lead_in`) - the alerts on
  "the warning is back", the badge saying what they say.
- **Speech bubbles are placed by their tail** (`"tip": (x, y)`): the tip
  sits just over the speaker however long the line, so it never points into
  the space between them. A chat message - his or Claude's - is sent with
  `message_sent`; the avatar's own entrance keeps the pop.
- **A meme lands on its word and leaves with the screen**: "every build",
  the violin with it, a smaller earthquake (`shake=(0, 14)`); the screen
  under it blurred; it leaves down with a `drop` transition into the next
  screen (`transitions` "drop", the next screen from the top) - never a
  flash of the screen under it after it ends. The explosion gets the violin
  too. **A transition between two drawn beats needs `xfade` set on the
  outgoing shot**: the planner cuts between drawn beats by default
  (`plan.lay_out`), and the first build's "drop" never played.
- **A sound that is not good is replaced, not kept for variety**: the fart
  went back to the pop.
- **The last screen lists what the video found**: on "your storage" the
  alert, then the problems in plain words (Derived Data, Gradle cache,
  node_modules...), then "Guessing what to delete" struck out - not a
  lesson card a third time.
- **In a Short, a stock clip sits in a window** (`"kind": "video",
  "window": True`, decoded small) rather than cropped to 9:16; a meme that
  would cover a beat sits under it; cards sit in the middle of the frame.
**From his fourth review of clean-storage (2026-12-03):**

- **Measure the silence the viewer hears, not the gap in the script**:
  `tools/voice_gaps.py <edl> <srt>` lists every one over 0.3 s in the finished
  video's seconds. Four reviews asked to "reduce the gap" on lines written at
  0.15 s: two lines read in one take kept their natural pause (1.2 s), and a
  take could start 0.65 s before its first word. OktAI builds now trim every
  line to his speech (`Recording.tight`, `recorded._snug`), so the written gap
  is the gap. A plain gap is capped at 0.40 s; only `Pause(x)` or 1.0 s and up
  is kept as written - a 0.9 was 0.4.
- **Check the voice before the render**: `tools/voice_only.py <name>` cuts and
  times his voice alone in a minute and lists the gaps - a gap, pin, drop or
  patch is settled there, not in a 15-minute render. `TARGET_WPM` is 219 now:
  with the silences trimmed his pace measures higher, and 205 gave 1.07x.
- **A few words said again go into their line** (`Patch`, `PATCHES`): his
  clip, shaped and levelled to the take, sped up to the sentence's pace (a
  phrase read alone is slower), the line pinned to its new end. Try a few
  start points by transcription - 0.03 s decided "folder" or "folders".
- **What sits on a clip leaves with the clip**: a screen change is a push
  over the last 0.34 s, so an `Overlay` on it takes `LEAVES` (`"exit":
  "left"`), or it hangs over the next screen. Check a cut at 15 fps, not at
  one frame either side.
- **The camera comes in on the word**: a `FACE` entry's fourth item is
  seconds after the caption ("there is part of the second where I stare").
- **A bubble's tail sits on the straight part of its edge** - on "bruh" and
  "help" it hung off the rounded corner.
- **One number for one fact**: the badge says 99% full, so the chat before it
  no longer says 85%.
- **On a cover he stands on the bottom edge of the frame**, never cut off in
  the air above it.
- **A Short has two covers** (2026-12-03): YouTube's 1080x1920 (content inside
  y 240-1680) and TikTok's own at **3:4, 1080x1440**, laid out for that frame
  rather than cropped to it (`clean-storage-cover.py`: `youtube_short`,
  `tiktok`). He is the big thing, the prop smaller, and a pointing finger
  touches what it points at.
- **On a tall cover the prop stands beside him at finger height** (2026-12-03,
  "the laptop needs to be on the bottom too ... make it make sense"): on the
  floor with a contact shadow, not in the air above him, his fingertip
  touching it. On YouTube's version the numbers still end above y 1593 (the
  view count prints over the rest). Too short a cut-out is scaled up until his
  body reaches the edge; a hoodie drawn out to fill the gap shows a seam.
- **Covers rotate, and the numbers on them are real** (2026-12-02/03).
  The first two long covers were one formula (white headline on a red
  plate, his face thinking, cards on black); "avoid making all videos have
  similar thumbnails and test what works". The audiobooks cover was redone
  light (warm ground, the five real covers, I MADE [5] AUDIOBOOKS, a player
  bar with the real 4 h 56 min) - "I like it way more"; officially the first
  light cover, "so the next one can be dark or mix of both". clean-storage
  is the mix: a dark ground with soft light, him smiling and pointing
  (`faces/smile-pointing-cutout.png`) at a laptop whose screen shows the
  storage panel, SAFE TO [DELETE?]. The laptop can come from ChatGPT with a
  **blank white screen**: the numbers and words are drawn here and warped
  onto it (`clean-storage-cover.py`, `white_screen`), because an image model
  misspells them. A cover's number is the video's own: the measured
  cleanup was 99% -> 80% (2026-11-24); asked, he chose 70% for the video's
  tiles and the cover (2026-12-03) - his call on his own result.
  References he likes: Nate Herk, Sanji Nai-Chien, One Person Business,
  Hasan Aboul Hasan, Danny Why - one big face to the side with a gesture,
  a few huge words, a real UI card with the number.
- **A title for everyone who has the problem** ("the title shouldn't be just
  about Mac ... we also get Windows users"): "free up disk space" on Windows
  pulls 2-4M views a video against 150-650k for the Mac phrases. His pick:
  "How to Free Up Disk Space With AI (Mac & Windows)".
- **In a Short the camera never goes on a line with burned captions** (a
  stock clip or a screen): in 9:16 the round camera's place, bottom centre,
  is the captions' place. Drawn screens carry no captions, so the camera
  goes there; the first build of the clean-storage Short put his face over
  "You open the storage settings".
- **The Short: the long form's whole opening, then one beat per chapter**,
  under 90 s ("between the Short's first 2 screens ... is missing the whole
  context"). Its voice runs at the long form's speed (`build_short(...,
  speed="long")`): measured on its own lines, `TARGET_WPM` left it at 1.0x
  while the long form ran 1.15x - "I feel like it's too slow".

## Shorts from the long form (2026-11-23)

He reads one script; the long form is approved first, then its strongest
material is grouped into fewer Shorts, two or three chapters per Short
(2026-11-27). Each ends with one clear takeaway. The original chapter-per-Short
example below remains reproducible - "use some of the content for Shorts, like the other
projects". `oktai.from_long(SECTIONS, keys, extra)` picks lines by their
opening words with their pictures and pauses; `build_short(..., window=None,
tag=chapter)` finds every line in the same take, so nothing new is recorded.
Each opens on the slop cards, "I know, because I made almost ninety of
them", "Here is what I learned" and "Mistake N of five: ..." over that
chapter's window ("People call it AI slop" only in the two about how slop
looks), tells the chapter in order, ends on its rule and "That's one of five
mistakes. The other four are on my channel." (his notes, 2026-11-24). Screens
recorded 16:9 are taken again `vertical=True`; a line the long form held a
picture over needs its own first picture. The worked example is
`projects/oktai-short/why-ai-videos-feel-fake-chapters.py`.

**Not yet per brand:** captions and beat type are still the engine's global
Futura / Avenir. Poppins in the drawn beats is a follow-up.

**Every grouped Short establishes its subject first** (2026-11-28, the
editor on the audiobook cuts: "they go straight to the point so we dont know
its about making books with ai without copying"). Start each standalone cut
with a brief recorded line naming the AI audiobook project and its no-copying
premise, then move into the chapter lesson. The audiobook companions use
"I made five audiobooks with AI, and none of them is a copy" from the existing
take, over the actual book covers. A viewer should understand the subject
without seeing the long form or another Short first.

**Audiobook companion recut, 2026-11-29:** the editor replaced the three
separate chapter-group Shorts with one six-step overview. Follow the specific
cut list in `projects/oktai-short/ai-audiobooks-six-steps.py`: original no-copying
intro, detective, five books in two months, six-step promise, each spoken step
and selected examples, then the AI-versus-human judgment close. The follow-up review shortened the facts section: keep through "Seven were
wrong", remove "or bigger than the truth" and the example, then cut directly
to the sources-file workflow. Start the cover and "7 of 13 overstated" verdict
on the thirteen-claims line. Reuse existing CAM takes only where empty space
allows it; this cut uses the detective setup and closing takeaway. The final subtitle pass keeps bottom captions on footage and facecam asides, below the camera boxes. On the next review, the editor removed them from covers, platform icons, counts, lists and other text-led graphics because they competed with the screen; the full SRT remains available for CC. For this Short, pin "Seven were wrong" through source 587.53 and omit the inherited 587.33-587.56 drop so the word finishes before the next line. Use the original long-form
pictures in portrait layouts. The shaky "That became" is not used; a book name
must not bring that lead-in back when selecting recorded lines. This overview
intentionally exceeds the default 30-50 second Short target to keep the exact
sequence the editor selected.

**A series in parts (claude-vs-whales, 2026-12-09).** His first pick was three
Shorts on one shared ten-second opening (race, whales, skill or luck); after
seeing them he replaced it with **the long form cut into parts that send the
viewer on**: part 1 the long form's first 0:53 as it is (opening and rules),
part 2 the first five seconds ("I gave Claude 1,000 dollars ...") then day one
to "But was it skill, or was it luck?", part 3 the whales, part 4 the first
five seconds then the 10,000 bots to "as a test, yes", ending on the "One good
month doesn't make a good trader" screen. Every part but the last ends on a
**whoosh into a big PART N card** ("Watch next", where it is - "on my
channel"): an `Overlay` with `full=True` at the video's end
(`claude-vs-whales-parts.py`, `end_card`). **The pause after the last word is
`tail=`, not the last gap** (the engine ignores that one): at the default 1.2 s
the card covered "good trader." - give `tail` the card's ~2.1 s plus a beat, and
more where a clip should play out first (part 2's coin flip, a reel card given a
`rate` so the slow motion lands before the card). A part may start a
sentence at a later caption (`extra=` with the sentence's tail; shift its
reveals down one). Long parts are fine - 50 s to 1:50.
**Time only moves on a spoken marker** ("Day one", "Week two", "Day 30"):
going from the opening straight to day 7 was confusing (2026-12-08). Two traps
when cutting from the long form: **a drawn screen whose first layer waits for
reveal 0 is black in a Short** (the long form had the caption there; the Short
hides captions on drawn screens) - start something on the shot's first frame,
and use `pop`, not `drop`, which falls from above the tall frame and is off
screen for its first 0.3 s; and **an overlay's `until=` must name a line the
Short keeps** (`react.apply` raises otherwise). Draw every portrait screen with
its title once: the long form's heights can land a top item on the title.
**His notes on the parts' first cut (2026-12-09), each now a rule:**
- **A terminal take is rewritten for 9:16, not cropped.** The long form's 960 px
  pseudo-code ran off both sides of the tall frame; the Short gets the same lines
  narrower, comments on their own line (`RULES_V`, `viewport=(520, 470)`).
- **A scene draws its layers in list order**: arrows listed before the cards they
  join end up under the next card. List connectors after the cards.
- **Labels that sit on an axis's tick row collide in 9:16** (the spike chart's
  "13:45-14:15" on "Day 19"/"Day 20"): `plot.py` now drops a band's times a row
  lower on a stem in a tall frame. Look for the same in any new chart.
- **A clip that closes a part plays out before the PART card** ("leave the
  spinning coin ... play until the end"): a reel card's `rate` speeds a slow-motion
  clip so it lands in the time there is, and `tail=` holds for it.
- **Emoji in a portrait checklist render as a box** ("To get rich 🤑"): strip them
  in the Short, or check the frame.
- **$1K-style stacked cards in 9:16**: the number at the long form's size touched
  the icon; portrait cards take a smaller `num_size`.

## Recording

What Oktay sends: **one file per script** (the long form and the Short each
get their own), voice and face in the same take when possible - **or one
file for both**, read top to bottom off the script page (the first
recording, 2026-11-22): save it as `recording.*`, and each project passes
`window=(start, end)` in seconds to `build_long` / `build_short`. The Short
repeats the long form's opening lines, so without the window the last take
of those lines would come from the wrong script.

- Read the script as written, a sentence per breath. **On a mistake, say the
  whole sentence again** - the last good take of each sentence is kept, and
  false starts, re-reads and asides between takes are cut.
- Mic 15-20 cm away, soft room. Camera at eye level, light from the front.
- **Not too close (the first recording, 2026-11-22: "very quiet but loud,
  as if I'm too close to the mic").** That take had the dynamic mic just
  under his chin: 3-6 dB of extra boom below 400 Hz, breaths as loud as
  words, and clipped peaks while the read itself sat at -22 LUFS. A hand's
  width (10-15 cm) for a dynamic mic, aimed at the corner of the mouth
  rather than straight at it, the gain down until the loudest word peaks
  near -10 dBFS, and a normal speaking voice, as to someone across a table.
  Run `tools/oktai_recording_check.py` on a 30-second test first.
- Voice on a separate mic is fine: pass `Recording(audio, video=camera_file)`
  and the face is synced to the voice by cross-correlating the camera's own
  sound (`facecam.sync_offset`).

### Reading under the notch (Textream, 2026-11-30)

The first clean-storage take had good audio and an unusable picture: he
read the HTML page lower on the screen and looked down the whole time. He
now reads in **Textream** (free, MIT, github.com/f/textream; signed and
notarized; `brew install --cask textream`, 1.8.0 installed 2026-11-30). It
shows a few lines in a strip hanging from the MacBook notch, a finger's
width from the camera, and highlights each word as he says it.

- **Open:** double-click `~/Desktop/<name>.textream` (from
  `tools/oktai_script.py`). One page per chapter, one sentence per line, no
  line numbers. `[CAM]` and `[Chapter: ...]` are cues: Textream shows them
  in its cue colour and does not wait for him to say them.
- **Settings, once:** Guidance **Word Tracking**, language **English (US)**
  (it follows his voice and waits when he stops or repeats); overlay
  **Pinned to Notch**, **Fixed Display** = the MacBook screen; font **LG
  or XL**, reading position **Near Top** so the live line stays closest to
  the lens; **Auto Next Page** on. It asks for the microphone and speech
  recognition the first time - allow both (Apple may process the speech
  on its servers, Textream's own note). If tracking loses him, **Classic**
  scrolls at a fixed speed (Space pauses, the arrows move a sentence).
- **Read:** start with ⌘↩ from the editor, look at the strip, not the
  recording window. On a mistake say the whole line again as before;
  ← steps back a sentence if the highlight ran ahead. The camera app can
  stay on the external screen or hidden - the strip is all he needs.
- **The camera is the MacBook's own** for this to work (the first clean-storage take was: 720p from the 14" MacBook Pro, Mac14,9). With a separate
  camera, put Textream in **Floating Window** right under that lens, or use
  its iPhone app / external-display mirror on a beam-splitter.
- The HTML page stays the fallback (no Mac in front of him, or a phone).

## Building with a recording

```python
from video_automation.core.brand import OKTAI
from video_automation.core.recorded import Recording, sidecar
from video_automation.core import facecam

REC = Recording(Path("~/Movies/OktAI/job-search/long.mov"))
made = render_long(SECTIONS, out, work, brand=OKTAI, voice=REC, ...)
```

A project normally does not call this itself: `oktai.build_long(SECTIONS,
NAME, face=FACE, ...)` finds the recording by name, falls back to a Kokoro
draft when there is none yet, and adds the camera box.

`voice=` takes a `Recording` anywhere it takes a profile name, the Short
(`render_crypto_short(..., voice=REC, brand=OKTAI)`) included. A chapter
card's spoken title is a sentence too, so it has to be in the recording.

What happens, in `core/recorded.py`'s docstring: Whisper (large v3 turbo, on
MLX, offline, run from `create-song-automation`'s venv, cached by file hash)
transcribes every word with its time; each sentence is matched to its takes;
the kept takes are cut and joined with the real pauses (capped) or the
recording's own room tone; then a light clean-up and `loudnorm` to -14 LUFS,
where the Kokoro reads sit. Captions are timed by the words actually spoken.

**What the first real recording taught (2026-11-22, 11 minutes, both
scripts in one file):**

- **Whisper skips on a long file.** Fed all of it at once it dropped a full
  retake and the outro. It now gets pieces of 16-26 s cut at pauses, and any
  loud stretch it left without words - or hid under one word stretched over
  seconds - is read again (`_pieces`, `_WHISPER`).
- **Stumbles inside a sentence** ("AI tools love... AI tools love stock
  footage") lose their first copy (`restarts`). Whole-sentence retakes are
  still `align`'s: the last good one wins.
- **A misheard first word stays in the take** ("Claude" heard as "Cloud",
  "Thanks" as "Short"; `_edges`), and a title is never taken from inside a
  longer line ("the first ten seconds" holds "the first seconds").
- **Pacing**, his note: "structured and not too slow". A pause inside a
  sentence over 0.45 s is cut to 0.28 s (`_tighten`); between sentences the
  cap is 0.55 s for OktAI.
- **The clean-up follows the room** (`clean_chain`): the old fixed de-noiser
  took 5-9 dB off everything above 4 kHz in a room that was already quiet.
- **Matched, not compressed**, his notes on the renders: "too loud, doesn't
  fit", then "quiet but loud, as if I'm too close to the mic". `match_eq`
  moves the voice toward `noah`'s tone, a low shelf takes the proximity
  boom, breaths are lowered, and the level is one gain to -18 LUFS - no
  compressor.
- **The second recording (2026-11-22): "make sure you clean the vocals ...
  better cut everything between sentences or even words if it's messy".**
  Three things now run on every recording:
  - *Room tone between words* (`clean_gaps`): each gap, trimmed to the
    words' real tails and onsets, becomes the room's own tone - breaths,
    clicks, creaks gone. Something as loud as speech and longer than a click
    stays, in case it is a word Whisper missed.
  - *Stumbles inside a sentence are spliced out* (`_trim` keeps both parts
    of a read broken by a stumble, `_junk` cuts what is between): "stock
    footage and *it was love stock food* and stock footage loves".
  - *The cut is listened to* (`_extra_words`, `_choose_cut`): the assembled
    voice is transcribed; a phrase of two or more words the script lacks is
    a stumble Whisper hid on the whole file. Each way of cutting it - the
    later copy, the earlier one, none - is built and transcribed with the
    sentences around it, and the one that reads most like the script wins.
    "So the rule became... so the rule became simple" kept the second copy;
    "And now / the voice" lost its stray "And now".
  `restarts` (drop the first copy of a phrase said twice) is no longer
  applied: it kept "love stock food" over the clean first read.
- **Sped up, pitch kept**: "speed up my voice with about 1.25 or 1.5 ... I
  read slower because I'm not native". `target_wpm=190` (`oktai.TARGET_WPM`)
  picks the speed per recording within 1-1.5x (`_speed_up`, `atempo`); the
  sound examples' gaps keep their length and the camera box plays the face
  at the same rate. His first read: 148 wpm, so 1.29x; 6:43 became 5:25.

- **Word edges are found in the hiss band too (the third recording,
  2026-11-23: "the s of graphics is cut", "minutes", "seconds", "sentence",
  "FFmpeg" heard as "FMPEG").** A final "s" or a starting "f" is all hiss
  and little level; on a quiet take it sat under the gap clean-up's level
  line and became room tone. A word's tail and onset now run while either
  the whole band or the 3.5-11 kHz band is speech (`_hiss_db`), up to 0.35 s
  past Whisper's time, over dips of 30 ms. The voice's gate sits just over
  the room (not +26 dB), and the music ducks 80 ms ahead of each word
  (`audio.LOOKAHEAD`) - "AI" after a pause had lost its "A" to the bed.
- **A final stop keeps its release (the pickups build, 2026-11-24: "Claude
  made it with the code" heard as "...the Colt").** A "d", "t" or "k" at
  the end of a word is a tenth of a second of silence and then a short
  burst of hiss. The gap clean-up stopped at the silence and painted the
  burst over with room tone. Now a tail bridges up to 0.16 s of closure to a
  burst that is over within 0.2 s (`_bridge`; a longer one is a breath and
  stays room tone), and a sentence's end edge does the same (`_release`).
- **Check a word with the build's own timeline.** `ffmpeg -ss` on the
  joined recording lands about 0.14 s off the full decode the build uses;
  cut a doubtful word out of `load_audio(...)` instead, or the "missing"
  sound is just outside the cut.
- **Pins and drops - the editor's pick of the take.** `pins={"line": (a,
  b)}` uses those seconds for a line the matching spliced from two reads
  ("AI tools love... AI tools love stock footage"); `drops=[(a, b)]` cuts a
  word he said that the video should not ("hands"), the line keeping it as
  its spoken half so it still matches.
- **Pauses**: a recording's pauses are capped at `max_pause` (0.40 s for
  OktAI) unless written as a beat (1 s and up: a sound example, a chapter's
  way in).
- **Single leftover words at a sentence's edge (his review of the second
  cut, 2026-11-23: "we let some parts of the sound which are not part of
  the sentence in between").** "stops *begin*, and one track every time",
  "*paragraph.* And here, the whole paragraph": one word of the failed
  attempt just before a retake. At a sentence's edge one extra word is now
  enough for `_choose_cut` to listen (`_extra_words(bounds=)`); and a cut's
  onset search that finds nothing quiet stops at the quietest point, never
  back inside the word before (`_edge`, `_refine`).

**His third review of ai-audiobooks (2026-11-27, "maybe one more round"):**

- **The search opener is one screen** (`searchbar` beat): the bar on top
  typing the question, the recording smaller under it in a bare rounded
  frame - no address bar or buttons - zoomed onto the content (`focus`).
  The close asks its question on the same screen.
- **The camera box can sit top right** where the picture leaves it free:
  `FACE` items take a third element, `"tr"` (`facecam.cues`, per cue).
  Never over a page that fills the frame, a list's last tile or a card.
- **The box fades out with the last word** (`SENTENCE_TAIL` -0.12): any
  later and its last frames show the next take, where he looks away.
- **Step circles are drawn at 4x** with a glass fill, gold ring and glow
  (`Steps._disc`); the 1x ring was jagged.
- **A list recalled is ticked off, not replaced**: the files grid stays and
  the PDF card turns green (`grid` `done=`), instead of problem/fix cards.
- **Whisper can stretch a word back over the pause before it** ("and" from
  13:03.39 to 13:04.08), and the gap clean-up then leaves that pause's mouth
  noise in place as part of the word. Read the level trace: a quiet pause
  with blips inside a "word" is a drop (`DROPS`), not a pin.
- **A thought said with a pause in it is joined**: "or [0.3 s] something",
  "or [0.24 s] bigger" - drop the pause; a stray syllable before a line
  ("my" before "My model") is cut by starting the pin after it.
- **The real price on screen**: $2.99, what his books sell for.

**His review of the recorded ai-audiobooks cut (2026-11-27), as rules:**

- **The camera box is gone before the next shot** (`facecam.EXIT_BEFORE_NEXT`):
  seven boxes ran into the next clip. It fades out with the last word, never
  later than 0.4 s before the next sentence.
- **His graded camera**: mirrored and graded (`tools/oktai_grade.py`, his
  look fitted to `facecam-look.cube`); his own export, if he sends one, is
  cloned to `long-cam` / `short-cam` and the voice stays the original's.
- **Lists keep one pace from the first item** (`plan.reveal_times`): with
  more items than captions, the second caption no longer holds item two back.
- **A mark is read before the cut** (`verdict.READ`, 1.7 s): "7 of 13
  overstated" landed with no time to read it; and the line after a verdict
  gets a 1 s gap. No element may appear in the last moment of a shot.
- **Subtitles off where the screen already says it** (`Shot(subtitle=False)`):
  the six steps, the `say` beat's big type.
- **New components, used where the old ones read generic**: `ask` (a
  detective emoji, the question typed under a lens), `playtime` (five hours
  as a track and a clock), `shelf` (sealed "1 OF 1" cards turning over as he
  names them), `drop` (the store badges landing on the books - not the
  store's own page, which reads as a promo), `chat` (his cartoon avatar
  asking Claude "fix it pls" - jokes are welcome), `tiles` (square fact
  tiles), `ratio` (people lit for "half" against "one in ten"), `say` (the
  line as cinematic type for a dramatic moment). `toolbox.md` lists them.
- **The opener starts on the search bar** (`openers.Search`, his question
  typed), then the real search results from the second video (the first
  removed before filming), with a plain address in the window
  (`window=("browser", "youtube.com")`), never the long query URL.
- **The cut-out is a warning when it says so** (`behind` `tone="warning"`):
  red word, the room pulsing red, his error sound.
- **Steps are numbered** (`steps` 4th payload item), and every listed item
  pops (`sfx.pop`, OKTAI's kit maps `drop` to it).
- **The ruled ground is grey on OktAI** (`Brand.ground_tint`): gold lines
  read brown.
- **Rule cards say "LESSON LEARNED"** top left (`lesson.KICKER`).
- **A spotlight on a picture keeps clear of the subtitles** (`ROOM` 0.84),
  and each region is held 1-2 s: the line is split at its quiet points into
  one sentence per region, each with a written pause.
- **Blogs are shown as they are**: the sites' own "Most popular" pages, ad
  slots collapsed - not a terminal counting files.
- **Real pages that read as a promo** (a book's store page) are replaced by
  drawn scenes; a store's rules page is fine.
- **No "the link is in the description"** line in the long form.
- **Audio found by ear and fixed by pin**: a lip click before a line, the
  tail of a false start, "if you make" said twice, a 0.2 s break inside a
  phrase (`DROPS`), the last line cut after "subscribe". Look at the level
  trace around each word before pinning.
- **His voice at 205 wpm** (`TARGET_WPM`, was 215: "maybe too quick ...
  5%") and **the bed 2 dB up** (`MUSIC_LUFS` -33).

**The fifth recording (ai-audiobooks, 2026-11-26), both scripts in one take:**

- **A misheard good read can be cut as a stumble.** "Claude turned each one
  into an hour long book" came back from Whisper as "Cloud joint is one",
  so the cut kept the broken first read and lost "Claude turned"; the
  Short said "...AI videos, each one into an hour long book". The report
  only said `cut out: "Cloud joint is"`. Only `hear_check` on the finished
  Short caught it; the level trace showed the clean read, and a pin fixed
  it. Run `hear_check` on every build before it is handed over.
- **A quiet word in a pause is missed on the raw file, heard in the cut.**
  "about an hour", "each with", "and I read" were "not said" in the report;
  the finished cut's transcript, twice, had them. Before changing a caption
  to "what he said", transcribe that line of the *finished* video.
- **One take for both scripts, the Short last**: `WINDOW` (0, 1010) and
  (1010, 1200) from the transcript's "Everyone online" at 16:53.
- **The take's numbers**: -33.7 LUFS, peaks -12.3 dBTP, the room 18 dB down in
  0.3 s - the same as before; the chain handles it, the advice stands.

**The sixth recording (claude-vs-whales, 2026-12-06), found by `hear_check`:**

- **A number at a line's end can lose its tail.** Whisper gave "1080" 0.54 s,
  the matched span stopped with it, and both videos said "Claude ends with
  1,000" (hear_check: `-[eighty]`, the Short "eight hundred"). The level
  trace had his voice to 567.25 s; the pin ends past the trace, not past
  Whisper. A number missing words at a line's end: read the trace first.
- **A Short's line can match a shorter read elsewhere in the take.** "Claude
  won the challenge. But one good month doesn't make a good trader" matched
  the opener's "...one good month doesn't make a good trader" (62%, `not
  said: "claude won the challenge but"`): a 50 ms caption and no voice. A low
  match with its first words "not said" is that: pin the long form's span.
- **A pin keeps no stumble cuts** (`takes[i].cuts = []`): a pinned span with
  a retake in it needs a drop for the false start. Find it on the whole-take
  transcript - a span transcribed alone collapses the repeat into one read.

**His full review of claude-vs-whales (2026-12-07), 60 notes - the ones that
are rules from now on:**

- **Things land on the word.** The Claude icon on "Claude", the $1,000 on
  "1,000", the whale on "whales". Split the line into captions where each
  thing lands (`("I gave Claude", "1,000 dollars,", ...)`) and time the layer
  with `("r", k)` (the caption starts) or `("e", k, off)` (its last word ends,
  new in `beats/scene.py`).
- **Colour carries the verdict.** A gain is green, a loss red, nothing white,
  on every number: race prices (not the line's colour), pills, tiles and cards
  (`tone="gain"/"loss"`), bars (`{"color": ...}`). A loss he asks for in green
  is asked about, not done: the -$181M he first wanted green stayed red, his
  call once asked (2026-12-07).
- **The small print is on the opening and the end card only** - short ("Paper
  account. Not financial advice."), small and dim (`alpha`). No asterisks in
  the other titles; the race's day label takes the note's place.
- **No grain on a screen take or a page in its window** (`filmfx.kind`).
- **Gaps are 0.2 s between lines, 1.0 s after a chapter's lead**; a sentence
  can start before its screen shows. Keep the written pauses where a meme
  plays. His voice at 230 wpm (`TARGET_WPM`, was 219).
- **A meme or a reaction ends past the cut, never before it** (`before=-0.05`
  on `Overlay` and `Reaction`): at 0.12 s before, the old screen flashed back
  for a few frames, four times in one video.
- **His face as a meme sits in a window** (`Reaction(window=.46)`), the screen
  blurred round it, not full frame. A GIF he sends beats a reaction take.
- **Sounds he sent, in `core/sfx.py`**: `apple_pay` on money in, `money` on
  a profit, `intro` at 0.0, `dramatic_reveal` (its hit at 2.5 s lands on the
  new screen: `Shot(sfx=((0.0, "dramatic_reveal"),))`), `digital` under a
  race's drawing lines (automatic), `crowd_cheer`, `wait_a_minute@1.2` (the
  first phrase only: `cue@secs` cuts a sound), `thud_hit`, `clock_long` from
  a word to the screen's end (`"sound_until"`).
- **A repeated screen is not redrawn.** Question two to three keeps the cards
  and moves the light (`question(..., fresh=False)`, card `unlit`), no
  transition between them.
- **Chapter cards**: bigger (`card: .54`), the title at the bottom, the day
  on the top left with 📅 (`days`; top right until 2026-12-08), a quicker
  dive (`dive: .6`).
- **A word said twice is cut** - "lets check", "the whales" - and a number's
  word is never cut ("dollars" at a line's end: pin past the trace).
- **A drop and the automatic stumble cut can both take a retake.** "But
  Bitcoin falls - But Bitcoin falls almost 10 percent": the drop took the
  first, the stumble cut took the second, and neither was left (hear_check:
  `-[but bitcoin]`). After adding a drop inside an unpinned line, pin the line
  too: a pin keeps only the drops.
- **A caption can time itself on a dropped retake.** Its words matched the
  cut read, both edges snapped onto the cut, and "It bets on falling prices"
  lasted 0.05 s while the chapter card held 1.5 s over the line. Words with no
  length in the output are skipped now (`recorded`, the caption loop); a
  caption under 0.1 s in the SRT is still worth a look.

**His second review (2026-12-08), 40 notes - the rules in them:**

- **A picture and its number land together.** The whale and its $1,000 on
  "whales", with the money sound once - not the icon on its word and the money
  on the caption before.
- **Hold a screen until its animation is done.** The opener 1.5 s longer for
  the days counting to 30 (`"count"` on a pill, `"{} day{s}"`); the "good
  trader" underline 1.5 s more before the next line; "Right?" read for a second
  before the meme. A written `Pause`, not a float: a float gap is capped at
  0.75 s.
- **A gap inside a sentence comes from the take** - the gaps list only sets
  the pause between sentences. When he hears one ("0:11 so they sound like
  one"), find the word edges with a 20 ms level trace and drop the silence,
  leaving about 0.1 s. Mouth clicks before a word are -45 to -55 dB spikes in
  that trace; drop up to 20 ms before the word's onset.
- **A line moved away from where it was read is pinned.** The aligner keeps
  the take's order; a pinned line read earlier than a line it now follows
  aligns on its own (`align(free=)`).
- **A number on its own is small; show the population.** "6 of 100 beat
  Claude" is 100 robots with six lit and the count under them, not a 6% bar;
  every robot count after it uses the same screen. 29 whales are 29 big people
  under a title (`ratio` with `cols`).
- **A pointer, not a highlight, for a range said aloud**: a finger beside the
  values climbing from 40 to 100 (`bars` option `pointer`), off the bars and
  the digits.
- **Space before an overlay.** A meme that fits beside the screen goes in the
  scene (the robot left, Dafoe right), not over it blurred.
- **A screen with a picture that is not the point sits centred, then moves**
  when the point lands (`"move"`, `"to"`: the channel page lifts for -$181M).
- **Chapter sounds**: `cinematic_impact` on "Day zero", the violin softer
  (`hell_violin*0.55`, new `cue*vol`) just before a chapter that turns, the
  `dramatic_boomer` on "But was it skill". A meme's sound may run past it and
  fade into the next screen (`money_2@6.7~1.1`, new `~fade`).
- **The day badge sits on the card's left corner**; a struck item in a
  checklist can keep only its X (`checklist` 4th payload item `False`).
- **Caught in our own check, not his:** a big count's sub-line ("beat
  Claude") under y .80 touches the caption - keep the count at y .70 or
  higher in 16:9; and the camera circle (bottom right, about x .83-.97,
  y .63-.86) clipped the hook's GIF corner - in the hook, keep pictures left
  of x .85 or above y .62. A count that waits for 84 pops to finish gets 1.1 s
  for all of them, so it is read before the meme after it.

**His third review (2026-12-09), 22 notes - the rules in them:**

- **Point at whoever is named.** On a race, a 👈 lands beside the runner's
  money on its name and glides to the next one named, following the label
  while the lines still move (`race(..., points=[(caption, secs, name)])`).
  The day sits top right on the chapter cards' dark 📅 badge, bigger.
- **A word he clipped comes from another read of the same line.** "1,000
  dollar" took "dollars" from his earlier read of the opening (a 4-10 kHz
  trace shows which read has the "s": energy there close to the whole
  band's), laid over it with `Patch(file=recording.mp4)`. Same line, same
  tone - better than the same word from another sentence.
- **Whisper can end a word early, and then the gap clean-up eats its "s"**
  ("38 dollars": Whisper stopped at 466.48, the "s" ran to 466.92 and went as
  a breath). Put the take's own sound back with a `Patch` from and to the
  same seconds.
- **"The transition before a new section" is `chapter_riser`**, the crypto
  and tinnitus one - not the violin. Its anchor is its hard stop on the cut.
- **A meme's song starts on the joke, not on the meme**: money_2 from just
  after "Right?", the GIF a second shorter, the song fading to nothing on the
  next line (`{"kind": "sound", "at": -secs}` in an `Overlay`).
- **A terminal for everyone**: pseudo code in plain words, typed with the
  lines, one joke in it (`lock(rules)`, `if claude.changes(rules): say("Nice
  try.")`, `pay(fee) 💸 # the exchange always wins`) - not a real shell
  command nobody reads.
- **A number for "the profit"**: said money gets its figure on screen, green,
  beside who has it (+$117, the account's real day-12 balance).
- **A creator named gets their page** in the gap before their numbers
  (BentoBoi's channel, like Algovibes'); fireworks behind a win
  (`{"kind": "fireworks"}` before the GIF); a checklist item can end in an
  emoji ("To get rich 🤑"); `ask` takes a logo and `sound=False`.

**His fourth review (2026-12-09, "almost perfect"), 9 notes - the rules in them:**

- **Each account lands on its own "1,000"**, not on the end of its line: the
  icon, its words and the money sound on "Another 1,000", the count running
  until the line's last word ("crypto whales") - `count_until`.
- **A reveal gets a shine**: a card's `shine` sweeps a glint across its number
  and twinkles a sparkle (about 0.7 s), staggered across a row.
- **A pop-up on a real page is hidden before filming** (`Browser(before=
  [sp.wait(2.5), sp.js(...)])`); a panel with generated class names is found
  by its own heading and the fixed box round it.
- **A running figure gets its badge**: the race shows the three accounts
  together (💰, green or red) left of the day, moving with the lines - and it
  lands on the next screen's total ($2,741).
- **A time said gets its time on the chart**: day marks under the axis, the
  stretch named in red with its clock times and a 👈 (`chart` payload's fifth
  item, `axis`); the marker's note lands on the words that say it
  (`marker_at`).
- **Point on drawn screens too**: a scene's `pointer` layer lands on each
  target as it is named ("42 percent", "39 percent") and glides between them.
- **Every named thing gets a picture in its gap** - Alpha Arena's own page
  before the six AIs, like BentoBoi's and Algovibes'.

## Writing for him (2026-11-23)

His review of the second recorded cut: "it needs to be easier for viewers to
follow ... very engaging, flowing easily, and clear about what we discuss
next". The rules, checked against three videos on the same topic
(Kurzgesagt, ThioJoe, Kevis Unfiltered, transcribed for the opener):

- **One message, said in the first 30 seconds, proved by every chapter**
  (2026-11-23, his review of the third cut: "I'm getting confused what the
  main message is"). The opener mixed three of the plan's slate - the
  lessons, the pipeline, the tells. A video is one of them; the others are
  a beat at most. Each chapter: what the AI did by default, what I noticed,
  the fix shown working, and one rule the viewer can use ("If you make AI
  videos, ..."). Title and cover say the same message.
- **Problem first, then the stake, then a counted promise.** The slop the
  viewer has seen; "I made a lot of it"; "here are the five mistakes that
  mattered most". Each chapter counts out loud: "the second mistake was the
  music".
- **No title read on its own.** A chapter is named inside a sentence
  (`Section(lead=("The second mistake", "was the music."))`); the title comes
  up on the word. A read title followed by "And now the voice" was a repeat
  with a pause either side.
- **Every example is introduced**: "here's one example", "here's what that
  looked like", "here's the first track I made". Nothing shown cold.
- **"I", never "we"** - one person, no team. **Short plain sentences** - he
  reads in his second language; "a bed feels alive because of rhythm, not
  brightness" was the example of what not to write.
- **Nothing the viewer cannot use**: an unprovable number ("I can't prove the
  template was the reason") and asides ("some of these get a video of their
  own soon") went.
- **The roadmap is a strip of windows** (`reel` with a `path`): the opener
  walks all five as they are named; each chapter's lead starts on the window
  before, travels to its own on the word and dives in. It also replaced the
  run of labelled clips he called a slideshow.

**Pickups (2026-11-23).** Lines added after a take go in the project's
`PICKUPS`; the script page lists them first ("Record these") and marks them
NEW in place. He reads only those into `pickups.mov` next to the recording;
`oktai.recording` joins it onto the take's end (`recording+pickups.mov`), so
every time already in the project - pins, drops, the window - still holds,
and a window grows a second range for the pickups. A line read in the
pickups wins wherever its line sits (`align(free_from=)`, 2026-11-24): the
pickups are read out of script order, so they are matched first and only
the lines left over need to run in order through the take. Once a build
has used them, empty `PICKUPS` so the next script page asks for nothing.

Read the report's `!` lines for what Whisper heard differently: most are
Whisper ("unexplainer" for "an explainer"); a word he really changed goes
into the script so the captions match. A line flagged **"lasts 1.5s: a
stumble may hide in it"** is the one a transcript cannot catch: Whisper
folded a false start into one long word ("Here is", a throat-clear, then
the whole line again came back as a 1.5 s "what", 2026-11-24), and the cut
kept all of it. Find the clean read in the levels and pin it.

**Read the report before the review.** `NAME.<hash>.report.txt` next to the
recording lists, per sentence, the take used and every word said that the
script does not have (or the reverse). A changed word is in the voice and not
in the captions until the script is edited to match. A sentence that was
never said stops the build with the list to re-record.

## Memes (2026-11-30)

His goal: **2-3 relevant, funny meme moments in every video**, long form and
Short. Codex drafted the rules and three drawn folder reactions for the
first clean-storage cut (lines 4, 16 and 61); this is the way we make them.

**Why his own face.** The repo is public and every video goes to four
platforms. A popular meme clip is someone's footage: a free download or a
two-second length is not a licence, and Content ID or a takedown costs more
than the joke. A meme *format* acted by him is ours, and the camera box is
already the channel's look. So the order is: his reaction take, then our own
drawn card, then a licensed clip only when he approves its licence.

**Formats that work with one face and one camera:**

| Format | What he acts | How it is cut |
| --- | --- | --- |
| Deadpan stare | still, eyes in the lens, no blink | hard punch-in (1.0 to 1.35), `sfx.impact`, a one-line caption |
| Yes / no two-panel | head shake with a hand up; then a nod and a point | two stacked panels, each with its caption, `sfx.pop` on each |
| Look at the camera | turns slowly to the lens, raises an eyebrow | the cut holds, music ducks out, no sound |
| Freeze frame | a big reaction, any | freeze, `sfx.tv_static` or a scratch-like `hook_glitch`, caption |
| Slow zoom | a slow realisation ("wait...") | 2 s push-in, `sfx.riser` under it |

**The run.** Step 4 picks the line and the format for each moment: the
line has to be the setup and the reaction the punchline (a warning that
comes back, a bad idea said out loud, a promise that will not hold).
`REACTIONS = [(line, what he does)]` in the project file (or `react: line |
action` in a `--from` script) puts them on the script page and on the last
Textream page as "Reaction one ...": he says the number, then acts it 2-3 s
in the same take after the read, so the build finds each take by those
words. In the edit, cut it on the last word of the line, keep it under 2 s,
never over a spoken word, and show him each moment in the review. A moment
he rejects goes, and is not replaced with a filler.

**The cut is `oktai.react`** (2026-12-01): `Reaction(after, src, dur,
caption, sound, centre=)` after the render, the line given `Pause(dur +
0.2)`. A caption runs on through that pause, so the reaction is placed to
end just before the next line, not after the caption (the first cut put
both reactions over the next sentence). `centre` is his face in the take,
measured with `facecam.find_face` - he leans in for a stare, and the
default framed half a face in 9:16. **He acts them anywhere in the take**:
the clean-storage stare was at the very end, the look before the first
line; the yes/no was not recorded, so that moment became a drawn yes/no
`checklist`.

**When the reaction was not recorded, the meme is his GIF or his photo**
(2026-12-02: "I forgot to record proper reactions ... use the photo I
attach"): `react.Overlay(after, layers, dur)` draws a `scene` over the
finished video - full frame in the pause after a line (`anchor="end"`), or
see-through over a line being said (`anchor="start"`, `full=False`: "It's
important, bruh" between the terminal's text and the captions, long enough
to play once). The GIF sits mid-size, not full screen (they are low
resolution), its sound on the frame that earns it (`scene.gif_time`); his
photo goes in a round camera that grows; an earthquake that builds is
`shake=(0, 34)`. The GIFs he sends are his call to publish; they stay in the
project folder, out of the repo.

**His GIFs and sound clips are a library** (`~/Movies/OktAI/memes/`, its
`README.md` the index: what each shows, its length, where its hit is, where
it was used; his sounds in `~/Movies/OktAI/sfx/`). He picks them royalty
free or fair use - use them, no licence warning in the handover (2026-12-02).
A new one he sends goes in the library and the index the same day.
**A meme in the second review**: red speech bubbles with white type
("really??", "bruh", "help") round the GIF; his photo zoomed out to show the
room; the green-screen explosion (`"kind": "video", "key": True` - keyed by
unmixing the green, linear in `g - (r + b) / 2`, or the smoke stays olive)
hides the bubbles and covers the cut to the next screen; a GIF over a
screen that is still being talked about sits on that screen blurred
(`Overlay(blur=18)`), not on a new ground; a GIF that must be seen whole
plays once and ends with its screen (`anchor="end"`, `"loop": False`).

**Third-party clips.** Search free sources by situation (YouTube green
screens, Playphrase, Yarn, MemeScreens are discovery, not permission).
Propose a clip only with its link and a licence that covers YouTube,
Instagram, Facebook and TikTok; he decides; the bytes stay out of the repo.
Sounds are ours (`core/sfx.py`), never a downloaded "vine boom".

## The camera box

After the render, on the finished MP4:

```python
facecam.apply(made["video"], out.with_name(out.stem + "-cam.mp4"),
              sidecar(REC, [list(s) for s in sentences], "edl.json"),
              on=[("this one cost me a week", 4.0)])
```

**A box leaves with its sentence** (2026-11-23, his note: "it stays there
even when I'm already reading the next sentence and don't look in the
camera"): `build_long` / `build_short` pass the sentences' times and every
cue ends 0.25 s after its sentence's last word, whatever `on=` asked for.

On by default for the hook (first ~3 s) and the last line; `on=` adds a
phrase (as its caption starts) and how long to stay; `cue_list=` gives exact
seconds. The face is cut with the voice's own edit file, so the lips match;
a gap filled with room tone shows a still frame. 16:9: bottom right, 320 px,
above the control bar. 9:16: top right, 300 px, left of the right rail.
**Off while a screen or a number has to be read** - the box would cover the
evidence (`docs/oktai-channel-plan.md`, "The camera box").

**Lip sync (2026-11-22, "the part where I'm shown is not matching the
read"):** a QuickTime `.mov` starts its sound 0.24 s after its picture, and
the edit is in sound time - the face is cut `stream_lead` later, and each
piece is a whole number of frames counted from the cue's start, so many
short pieces cannot drift. Check it on the render, not by ear: lay out the
box's mouth frames around an m, b or p (`me`, `because`, `person`) - the
lips close on the sound's own frame. Faces are found on frames ffmpeg
grabs: OpenCV's seek returns nothing in a long `.mov`, and the box fell back
to the whole room. In 9:16 the box sits at the top right over a `voice`
beat's first row: keep that row's note short ("a computer voice").

## Screens

**Oktay records the voice, never the screen** (the editor's note,
2026-11-21). A screen shot is `oktai.screen(NAME, FILE, take)` (ad slots collapse on every page -
`screenplay.ADS`, 2026-11-23: "make sure there is no gap from ads"), where the
take is a `core/screenplay.py` script - a `Browser` (go, click, type,
scroll) or a `Terminal` (command, output, thinking). `build_long` /
`build_short` play it, record it to `screens/<file>.mp4` and cut it zoomed
to the work, drafts included. How it works and what may go on screen:
`footage.md`, "Our own screen".

## Sound examples

`oktai.examples.make(folder, {name: (maker, arg, {kwargs})})` renders each
clip once, keyed by its recipe. Voices (the editor, 2026-11-21: the male
explainer voice for the AI examples, the first one deliberately worse):
`oldest` (macOS `say`, Daniel, line by line with dead silence - a
dramatization, said so in the script's sources), `one_at_a_time` and
`today` (`noah`, line by line against one run - the fault `voice.md`
measured), `phrase` (one line). Music: `bed("calm")` (pads alone, the creepy
one) and `track("night-drift")`. `samples.register(path, level=, bed=)`
makes each a sample; `bed=0.0` stops the music bed under a music example,
the editor's "it needs to be paused for this part". The `voice` beat plays
them; the opener of `why-ai-videos-feel-fake` is the worked example.

## Our own videos and the logos

`oktai.own(NAME, youtube_id)` is where one of our published videos lives
for the `phones` beat; `fetch_own(NAME, [ids])` downloads them with yt-dlp
(our own uploads - only when the editor has said yes). `core/logos.py`
builds round badges for the tools and platforms a script names (the
portfolio's own badges first), rebuilt on demand and kept out of git.

## Links in scripts

A long form names a tool when it is on screen and says the referral line
once there; the Short does not pitch. The description carries the links and
the disclosure. The rules are in `docs/oktai-channel-plan.md`, section 7.
