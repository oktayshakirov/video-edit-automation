# The tests

**They exist because two bugs in one afternoon were found by rendering a video
and looking at it.** `partial()` was called with keyword arguments it does not
take, and the map pin was anchored 34px from the point it marked. Both are the
kind of thing a machine notices instantly and a person notices on the third
viewing, if at all.

So the rule here is narrow: **test what can be checked without rendering a
video.** Nothing in this directory synthesises speech, renders a video or
reaches the network (`test_hdr` encodes a two-frame lavfi clip, which is the
one exception and takes milliseconds). A full build is minutes; the suite is
about half a minute, which is the only reason it will actually get run.

    .venv/bin/python -m pytest tests -q

**Off the Mac** (a Linux box, a remote session checking an engine change),
`conftest.py` installs `core.fontshim`, which answers the missing macOS fonts
with free ones; on the Mac it does nothing, and no test asserts a typeface.
What needs the Mac skips with the reason: the Kokoro weights, the stock
cache, the crypto-wiki checkout, a script that measures text in a macOS
font when it loads.

What they cover:

| file | what it protects |
| --- | --- |
| `test_beats.py` | every beat in `BEATS` renders, landscape and portrait, on both brands, and `item_count` agrees with it |
| `test_covers.py` | no project script writes its picked cover twice (`-thumb` and `-thumb-<style>`) |
| `test_breath.py` | the breathing ring's phases agree, long form and Short, on every pattern |
| `test_card_cues.py` | chapter cards and reels sound the same in every Short, the quiz too |
| `test_chrome.py` | the navigation overlays, and the cue collision rule |
| `test_dashes.py` | no em or en dash is ever drawn: Pillow draws and measures the single-hyphen text |
| `test_emoji_anim.py` | animated emoji off is the static glyph exactly; on plays the frame for the time, keeps one size, remembers a missing animation, and adds no credit line to a build |
| `test_filmfx.py` | the film surface's per-shot arrangement |
| `test_guard.py` | a render refuses a full disk and aborts on critical memory pressure |
| `test_hdr.py` | SDR-to-HLG keeps colour, and the SDR renderers refuse an HLG clip |
| `test_looks.py` | every session look is a loop that closes |
| `test_meta.py` | a disclaimer becomes the notice card; a routing line asks by kicker |
| `test_narration_cache.py` | the cache key, and the shadowing bug that poisoned it |
| `test_pad_pause.py` | a sentence gap lands in the real pause, never between a word's last consonants |
| `test_pile.py` | `pile`'s physics is identical every build, settles inside the container, empties on a drain, and drops nothing before its reveal |
| `test_lead.py` | a chapter named inside a sentence (`Section.lead`): the card waits for the word, or a `lead_shot` replaces it |
| `test_oktai_look.py` | the OktAI look: polished headlines, verdict sounds, count pips, a capped lone logo, the YouTube watch page, Claude Code chats, falling stars, yellow subtitles; numbered roadmap tiles, the voice note waiting for both voices, the REC dot, a shot naming its place-sound |
| `test_recorded.py` | a recorded voice keeps the last good take of each sentence, cuts false starts, reads "587" and "five hundred and eighty seven" as the same, stops on a sentence never said; a pickup read after the take wins out of script order, and its word edges map back by source order; a final stop keeps its release, a breath does not; pickups are shaped and levelled to the take; lines read in one breath split after the "s"; de-reverb shortens a tail; the read-aloud script prints what the build looks for |
| `test_readalong.py` | the read-along picks the scripted gaps, not the voice's own pauses |
| `test_reel.py` | the `reel` beat's dives into and out of a card, a chapter window opening on its own card, a stop's lead landing it on its word, its sounds following the path, labels as type on the footage, and `post`'s highlighter on every frame |
| `test_samples.py` | the tinnitus sound samples: synthesis, placement and the bed dip |
| `test_screencap.py` | a capture records where its element is and hides what it was told to; the camera lands on the element and rings it - on a local page taller than cv2's 32,767px limit |
| `test_script_check.py` | `tools/script_check.py` flags what the docs forbid and passes the honest sentence; every project script still imports and writes nothing on import; `ticker_card` never saves in stand-in fonts |
| `test_search_opener.py` | the Search opener types on the shared rhythm |
| `test_sfx_kits.py` | the per-site sound kits, and the cue set no kit may touch |
| `test_session_length.py` | a session file never holds more media than its length, so YouTube lists an hour as 1:00:00 |
| `test_special_cuts.py` | where the glitch and TV-static cuts are placed |
| `test_shaderfx.py` | bloom glows only what is bright, a leak never darkens, aberration spares the centre, a vignette keeps the middle; no effect never makes a GL context |
| `test_spotlight_ambience.py` | the spotlight's box fits the content; place-sound stays restrained |
| `test_transitions.py` | `push` stays byte-identical; every mode returns a frame |
| `test_opener_holds.py` | `opener_holds=True` moves an opener's exit so no bare frame sits before the captions: it stays to the next sentence, leaves early for one starting as it goes, and never cuts its own landing |
| `test_retention_check.py` | the retention check times an opening from the script and flags an early sentence 2, an opener without the hold, and a crypto Short over its length |
| `test_engaging.py` | the more visual edit: a painted backdrop has no rings, a verdict drains and marks a wrong picture, a round logo badge is shown whole, the bed stops under a music example, every video gets its own 3D emblem from its brand (arcs without Blender), and the visual plan check flags a run of text |
| `test_screenplay.py` | a scripted take's logged click lands on the frame where the page changes, a capture lasts exactly as long as the take, a take is re-played only when its steps change, `oktai.screen` gives a Short its own narrow terminal, and a Claude Code chat highlights its prompt, a page mark is its own step |
| `test_screenrec.py` | a screen recording's idle is sped up but not its edges, a click zooms in before it lands and out after, a scroll ends the zoom, a blinking caret draws no camera, the picture fills exactly the window's content, a raw clip is neither graded nor pushed in, and a small render runs end to end |
| `test_window.py` | a `window=` shot stays inside each frame's safe box, hides the inner picture's border, and the player's progress grows across the shot |
| `test_vision.py` | depth moves near more than far, `isolate` dims only the room, `pop` puts the head over the edge, `behind` keeps its word readable, shows it whole in front before tucking it behind, fits its tuck into a short beat, takes a light placement first, and with `entry="rise"` shows the word on the empty room before the subject comes up in front - on stub maps, no model needed |
| `test_docs.py` | the docs and skills point at files that exist, and this table lists every test |

**What they deliberately do not cover** is whether anything *looks* right.
A beat that renders a legible frame and a beat that renders a grey rectangle
both pass here. Looking at the render is still the job; these only make sure
the things that cannot be seen at a glance stay true.
