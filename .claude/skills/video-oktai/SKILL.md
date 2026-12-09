---
name: video-oktai
description: Build an OktAI pair - Oktay's own channel about building with AI and making money with it - a long-form 16:9 and its vertical Short, read aloud by Oktay himself. Suggest topics, research, write both scripts and the read-aloud page for him, then, once he sends the recordings, check them, build both videos with his voice and the camera box, and hand them over. Use when the user runs /video-oktai, asks for an OktAI video, Short or script, or sends recordings for one. Builds only; publishing is /publish-video. For crypto use video-crypto, for tinnitus video-tinnitus.
---

# OktAI videos

**"OK, AI. Let's build."** Oktay's own channel: what we build with AI and
how it makes money, shown from the inside. **A long form and its Short, as a
pair**, like crypto and tinnitus - with one difference that shapes the whole
run: **Oktay reads the scripts himself.** So the run stops in the middle and
waits for him.

**Repo:** `~/Coding/video-edit-automation`, Python from there with
`PYTHONPATH=.`. **Recordings:** `~/Movies/OktAI/<name>/`.

**No long dashes, ever:** a single `-` in every line, title, description
and caption. The picture is enforced in code (`design.md`).

## What this channel is

Read `docs/oktai-channel-plan.md` before the first run of a session - the
name, the formats, the topic slate, the look, and section 7 (links). Then
`docs/video/projects/oktai.md` for how a build differs from the other two.

- **Every claim is something we did, measured or sourced.** The proof is our
  own: the ledgers, the logs, the repos, the books' `SOURCES.md`. A number we
  cannot point at does not go in. The *Proof of Work* beat - one real number,
  on screen, early - is in every video.
- **It is a person talking.** First person, "I" and "we", the way Oktay
  would say it. Warm, direct, a little dry. Never a pitch.
- **Show the real thing.** Screen recordings and real pages first, drawn
  beats second, stock only where nothing real exists, never a stock face.
- **No watermark, no CTA tail** in the video. Links live in the description.

## Memes: 2-3 per video (2026-11-30)

Every OktAI long form and every Short gets **2-3 meme moments**, each on a
specific line where it makes the joke land - never a quota filler. The way
we make them (full rules in `projects/oktai.md`, "Memes"):

1. **His own reaction takes first.** The meme is a known *format* played by
   his own face, not someone else's clip: the deadpan stare with a
   punch-in, the yes/no two-panel (head shake / nod), the slow look at the
   lens with a raised eyebrow, the freeze-frame with a caption. His footage
   is ours to publish and to keep in this public repo. In step 4 pick the
   line and the format; list each as `REACTIONS = [(line, what he does)]`
   in the project file (or `react: line | action` in a `--from` script);
   `tools/oktai_script.py` prints them as the last Textream page, "Reaction
   one ...", which he acts after the read in the same take.
2. **Our own drawn reaction cards** where a face does not fit (Codex's
   clean-storage folder characters, `Shot(image=...)` from PIL) and our
   synthesized sounds (`core/sfx.py`: `impact`, `hook_slam`, `pop`,
   `tv_static`, `whoosh`) - no downloaded meme sounds.
3. **A third-party clip only with a clear licence** for YouTube, Instagram,
   Facebook and TikTok, found by searching free sources (YouTube green
   screens, Playphrase, Yarn and MemeScreens are discovery, not permission).
   Propose it with its link and licence; he decides; its bytes never go in
   the repo. Unclear rights = use 1 or 2 instead, and say so.
4. **The GIFs and clips he sends are cleared** - he picks them royalty free
   or fair use (2026-12-02): use them, no licence warning. They go in the
   meme library, `~/Movies/OktAI/memes/` (its `README.md`: what each shows,
   its hit, where it was used), his sounds in `~/Movies/OktAI/sfx/`. **Look
   there first** when a line needs a meme - reuse beats asking again.

Time each one to the delivery (the cut on the word, the sound under it,
the speech still clear) and show him the moments in the review - one he
rejects is dropped, not replaced with filler. Beyond the memes, still
invent topic-specific visual ideas per video (step 4), not a generic list.

## Read these

| Step | Read |
| --- | --- |
| The run's shared steps | `docs/video/workflow.md` |
| Before writing a line | `docs/video/narration.md`, `docs/video/projects/oktai.md` |
| The long form / the Short | `docs/video/longform.md`, `docs/video/shorts.md` |
| Drawn graphics | `docs/video/beats.md` |
| Tools shared with crypto and tinnitus (cut-outs of his photo, animated emoji, ...) | `docs/video/toolbox.md` |
| Real pages and footage | `docs/video/footage.md` (`screencap`, `window=`) |
| Covers | `docs/video/thumbnails.md` |

## The run

### Part 1 - topic, research, script (then stop)

1. **Suggest, do not pick.** Three to five candidates from the plan's slate
   (`docs/oktai-channel-plan.md`, sections 5 and "Behind the scenes") and
   from anything new we built since. For each: the demand evidence (pull
   the search's top results with `yt-dlp --flat-playlist
   "ytsearch12:<query>"` and give their views, or say "no evidence"), the
   *Proof of Work* number we own, and which referral fits (section 7).
   Read `.claude/skills/videos-performance/videos.md` first once OktAI rows
   exist. **Waiting on a result:** "I Built an AI Bot That Copies Crypto
   Whales" is made only if `claude-vs-whales` does well on this channel (his
   condition, 2026-12-04; he set no number, so ask him). It needs a 30-day
   paper run first, not started: `~/Coding/wallet-scout/VIDEO-PLAN.md`.
2. **Research.** Our own material first: the repo and its docs, git log,
   the video ledger, `~/Coding/audio-book-automation/projects/*/book/`
   (each book's `SOURCES.md` is already cited), the job-search shortlists,
   the app and site repos. Then outside sources for anything general, each
   cited in the project file's docstring with its date. **Anything about
   Oktay's own life, money or numbers that the files do not prove is marked
   `[CHECK]` in the script** and asked about before he reads it.
3. **Write both scripts together** - `projects/oktai-long/<name>.py` and
   `projects/oktai-short/<name>.py`, the same shapes as crypto's
   (`SECTIONS` of `Section`s; `SENTENCES` + `SHOTS`). Plus, in each:
   - `TITLE`, `FACE` - the phrases where the camera box comes in (the hook
     and the last line are automatic): a personal aside, the twist. Never on
     a line where the viewer reads a screen.
   - **Screens are takes, never recordings he makes** (the editor's note,
     2026-11-21: he records the voice only). A shot is
     `oktai.screen(NAME, "file", take)` with a `core/screenplay.py`
     `Browser(url, steps)` or `Terminal(steps)`: the build plays it in
     headless Chromium, records it and cuts it (`footage.md`, "Our own
     screen"). A terminal's output is the real output of a run you did -
     run it, paste it, never invent it. Write the take to the length of
     the lines over it (the render's report gives `seconds_out`).
   - `LINKS` - the tools named on screen that have a referral.
   **Written to be read aloud by a person:** one thought per sentence, a
   breath's length; numbers as he would say them ("five hundred and
   eighty seven" or "587" both match); no tongue-twisters or stacked
   consonants; contractions are fine. Long form 6-10 minutes; the Short
   30-50 s, telling the story in order, ending on a plain sentence. In the
   long form the referral line is said once, when the tool is on screen;
   the Short never pitches.
4. **Write the picture first** (`workflow.md`, "Write the picture
   first"), then run **`tools/visual_check.py`** on both files and answer
   every flag before the handover: one line per sentence, what the viewer sees.
   Plan the 2-3 meme moments (line + format, as `REACTIONS`, see "Memes")
   and the topic's own visual ideas for each deliverable here, then cut,
   time and review them in Part 2. Every
   chapter shows something real - a scripted screen, a played sound,
   a logo, our own graphics or Shorts - and a mistake is shown and marked
   (`Shot(verdict=)`), not just named. For this channel:
   the real screen (his recording, `screencap` of a public page), then a
   beat, then stock. A new beat when the library cannot draw the subject is
   part of the run. **The picture rules** (`projects/oktai.md`, "The
   picture rules from the third draft"): cards show footage, never a text
   placeholder; our own videos sit in a `("youtube", ...)` window with
   their real views; some screens are Claude Code chats
   (`screenplay.claude_chat`); text screens are `"headline"` cards; a list
   of five is a row of tiles, not a fast strip. **The script** (`"Writing
   for him"`): problem, stake, a counted promise; chapters named inside a
   sentence (`Section.lead`); every example introduced; "I", plain short
   sentences; "Claude made it" where Claude did.
5. **Check, no render.** `tools/script_check.py`, `tools/opening_check.py`
   and `tools/retention_check.py` on both files; fix or explain every flag.
   **No draft render before the recording** (his call, 2026-11-26: "we
   waste time, battery and usage ... start rendering after we have my
   recordings each time"). Part 1 renders nothing - no Kokoro draft, no
   screen takes, no frame sheets. The first render is Part 2's, with his
   voice; the picture is checked there. `draft=True` stays in the code for
   when he asks for one.
6. **Hand him the script.** `tools/oktai_script.py <name>` writes, always
   to the Desktop (his call, 2026-11-21), **`<name>.textream`** - the file
   he reads from - plus `<name>-script.html` (dark, numbered, CAM marks, a
   browser teleprompter; the fallback) and `<name>-script.txt`. A script
   with no project file yet goes through `--from <file>.txt` (format in
   `from_text`; `projects/oktai-long/clean-storage.txt` is one). He reads
   in **Textream** (`brew install --cask textream`, installed 2026-11-30):
   the text sits under the MacBook notch, right next to the camera, so his
   eyes stay on the lens - reading the HTML page made him look down and
   cost the first clean-storage take its picture (2026-11-30). How he uses
   it is in `projects/oktai.md`, "Reading under the notch"; give him those
   few lines with the files. Send the `.textream` and the `.html` with
   SendUserFile, list any `[CHECK]` questions, say where to save the files
   (`long.mov`, `short.mov`, or `long.m4a` + `long-cam.mov` for a separate
   mic), give him **the recording setup** (`projects/oktai.md`,
   "Recording"; his first take was echoey and boomy, 2026-11-24): mic
   10-15 cm away (5-10 for a dynamic mic), aimed at the mouth from slightly
   to the side, gain up until the loudest words peak near -10 dBFS,
   something soft behind the mic and on the desk; pickups in the same
   place, distance and gain. Then **stop**. Nothing else is his to record. The next part starts when the
   recordings arrive.

### Part 2 - the recordings arrive

7. **Put them in place** - copy what he sends into `~/Movies/OktAI/<name>/`
   under the names above (`cp -c`, an APFS clone: no second copy on a full
   disk). **One file with both scripts** (read top to bottom off the script
   page) is `recording.*`; find where the Short starts in its transcript and
   set `WINDOW` in both project files (`projects/oktai.md`, "Recording").
   **Check the voice recordings first**:
   `tools/oktai_recording_check.py <file>` (it now also flags low gain and
   the room's echo after words - "room after words", dry under -20 dB). A clipping peak, a noisy room
   or a missing face is cheaper to re-record now than to hide later; say
   exactly what to change.
   **Grade the camera** (2026-11-27, his call: "I just want a good looking
   facecam video, the original is plain"): `tools/oktai_grade.py <name>`
   mirrors the take (he faces the video, not away from it) and applies his
   look (`assets/brand/oktai/facecam-look.cube`, fitted from his Final Cut
   grade) into `long-cam.mp4` / `short-cam.mp4`; the voice still comes from
   the original. If he sends his own graded file, clone it to those two
   names instead, and re-fit the look from the pair (`oktai_grade.fit`).
8. **Build both** - the project files' `main()` call `build_long` /
   `build_short` without `draft`, which finds the recordings, transcribes
   them locally, keeps the last good take of each line, cuts the rest, and
   adds the camera box (`docs/video/projects/oktai.md`). Then **the chapter
   Shorts, after he has approved the long form**: **one Short per two or
   three chapters, the strongest parts only** - not one per chapter (his
   call, 2026-11-27: "instead of making 5-6 Shorts for each step maybe we
   make one Short for 2-3 at once and make less parts showing the most
   important parts"), cut from the long form with `oktai.from_long` -
   nothing new to record (`projects/oktai.md`, "Shorts from the long
   form"). Every Short, the pair's own included, has **one point said
   plainly at its end** - a Short that lists steps and stops "is losing
   me ... no clear point" (2026-11-27). Listen to every
   build by transcription against the script before handing it over; a
   take the matching spliced is pinned (`pins=`), a word to lose is
   dropped (`drops=`). Lines added after a take go in `PICKUPS`: the
   script page lists them first, he reads them into `pickups.mov`, and the
   build joins it onto the take, shaped to the take's tone after the gap
   clean-up (`recorded.match_pickups`). A pickup whose voice still differs
   is cut, not kept; the camera box never comes from a pickup.
   **The review loop is by part** (2026-11-25): a change he wants to judge
   first is rendered alone - `tools/oktai_preview.py <name> --section N
   --from A --to B` writes `~/Desktop/<name>-preview.mp4` at the full
   video's voice speed in a minute - and the full seven are built once he
   says go. A sound question is answered with short A/B samples on his
   Desktop (the same lines through each chain, the same loudness), never
   by guessing.
9. **Read the reports** - `<file>.<hash>.report.txt` next to each
   recording. A line he said differently: if it is as good, **change the
   script to what he said** and rebuild (the captions follow the script);
   if it is wrong, give him the line numbers to re-read - a re-read of
   only those lines, in a new file, is enough to splice in later. Before
   blaming him for a `!` line, check it is not Whisper: cut the take out
   with ffmpeg and transcribe it on its own - out of context Whisper hears
   it right ("a bit feels a lot" was "a beat feels alive", 2026-11-22). A
   take whose span is far longer than its words holds a stumble: look at
   the words in it before building.
10. **Look and listen before handing over**: `tools/hear_check.py` on every
    video (the transcript against its own subtitles; check a flag on the
    line alone and on the raw take before calling it a fault), and
    `tools/frame_sheet.py` at every cut the report flagged, every
    camera-box entry and exit, the first eight seconds, the last line and
    every timestamp he named. A screen take renders once per script: after
    changing how takes are recorded, delete its capture so it is taken
    again.
    Covers per `thumbnails.md`, his face cut out where it helps (never a
    stock face). The description: links from `LINKS` with each program's
    disclosure (plan, section 7); a missing referral URL is a placeholder
    he is told about, never invented.
11. **Hand over, re-cut, then commit and log** - `workflow.md` steps 4-5,
    `tools/video_log.py` on the pair. Publishing is `/publish-video`.
    Then clean up: test renders and previews, Desktop copies of recordings
    already in `~/Movies/OktAI/<name>/`, superseded takes, old report and
    edit sidecars, old screen renders - to the Trash via Finder, keeping
    the take, the pickups and the finished videos until the upload. `<take>+pickups.mov` is
    made by the build and made again when missing, so it goes too. **Once
    everything is uploaded, the finished videos, captions and covers are
    deleted, not archived** (the editor, 2026-11-25: "once its uploaded we
    can just delete it"), with the upload copies (`.upload-tmp/`,
    `upload/tiktok/`) and the cover's working files. **The recordings go
    too** (2026-12-04: "we dont need to save the recordings, delete them
    once the video is uploaded"): the take, the pickups and the `*-cam.mp4`
    files, raw and graded, to the Trash - once every Short planned from
    them is uploaded as well, since `from_long` cuts from the take. What
    stays: `upload/*.txt` and `youtube-ids.json`, his face photos in
    `~/Movies/OktAI/faces/`, and the `memes/` and `sfx/` libraries.

### Part 3 - title, covers, the free prompt, then publishing

The order the first video went in (why-ai-videos-feel-fake, 2026-11-25).

13. **Title.** Three to five options with the reasoning (search words,
    curiosity, the number we own); he picks or rewrites. The title, the
    long cover and the description say three different things, never the
    same words twice (`thumbnails.md`, "The cover adds to the title").
14. **The long cover - his face.** Tell him which emotion the cover needs
    (the first one: cringe at his own slop). Look in `~/Movies/OktAI/faces/`
    (`build.FACES`) first: `<expression>.<ext>` is a photo he sent,
    `<expression>-cutout.png` its cover-ready cut-out (the first:
    `cringe-looking-up`). If none fits, ask for a photo; he sends it with
    its own transparency, and both files go into `faces/` under the
    expression's name for the next video. Build it as a script,
    `projects/oktai-long/<name>-cover.py` - the first one is the pattern:
    `stack_headline` text behind his head for depth, a red (bad) and a green
    (good) card either side, both badges the same size in the same place,
    his photo's own alpha softened (never re-matted - that fringes), stray
    colour at the cut-out's edge repainted, his head centred between the
    cards. Examples on the cards must read without the video (a "THIS WILL
    SHOCK YOU" slop card, a real thumbnail of ours) - not a waveform or a
    robot. Offer him text options for the headline.
15. **A series in parts gets a cover per part** (2026-12-09,
    claude-vs-whales): the same layout on each, a red `PART N` badge on top
    and the part's own two-line headline - part 1 says the rules or the
    idea, the others the part's subject (`claude-vs-whales-cover.py`,
    `PARTS`). **The Short covers - two per Short** (2026-12-03): YouTube's 1080x1920
    and TikTok's own **3:4, 1080x1440**, each laid out for its frame, never
    one cropped to the other (`clean-storage-cover.py`: `youtube_short`,
    `tiktok`). He stands on the bottom edge, the prop beside him on a floor
    with a shadow, his finger touching it; the headline on top, an arrow
    between them. On YouTube's, type stays above y 1593 (the view count).
    TikTok Studio shows the 3:4 frame when the cover is uploaded - check it
    there before posting. A scheduled TikTok post cannot be edited, so a cut
    cover costs a delete and a re-schedule. `tools/short_cover_check.py` is
    for a single cover used on both, and flags YouTube's when there are two.
    **Look at covers at phone size, whole, before he does**: the notes on
    clean-storage's were all layout - a prop too big, a finger that missed
    it, him floating, the laptop in the air.
16. **The free prompt.** When the video ends on a prompt (`CODA`), the
    prompt gets its own page on oktayshakirov.com before the upload: an
    entry in `~/Coding/portfolio/data/prompts.json` and the page text in
    `data/prompt-pages/<id>.html`, then `node scripts/build-prompts.mjs`
    and push (the portfolio README, "Prompts"). The prompt is the video's
    chapters in full, with the video's own numbers, and ends on a fill-in
    form ("MY VIDEO ... [PASTE YOUR SCRIPT HERE]"), never on "My script:".
    The page puts the prompt and its copy button first, then how to use it,
    why I made it, what it checks, what comes back and questions - real
    text for search, from the video. Every description links
    `oktayshakirov.com/prompts/<id>/`. Set `PROMPT_ID` in the project
    file: `tools/script_check.py` flags ("prompt-page") a video that
    promises a prompt (on its `CODA` or in a line) without a page.
    **Helpful but general** (the editor, 2026-11-25: "never give too much of
    our style away. Keep safe or personal informations out of it"): the
    prompt and its page give the principle, not our recipe - no exact
    settings (voice speed, loudness, music recipe, layout numbers), no
    tool, pipeline, file or channel internals, and nothing personal or
    private (accounts, earnings, emails, names of people). A finding the
    video already says out loud may be retold; a setting is not.
17. **Publishing** (`/publish-video`, its OktAI rows): the long form
    first; the Shorts one a day at 17:00 Berlin after it, on YouTube and
    TikTok. YouTube by API (`upload --publish-at`, 1600 quota units each,
    so about six a day) or in YouTube Studio in Chrome when the quota is
    spent; **set each Short's Related video to the long form in Studio** -
    the API upload does not. Custom thumbnails need the channel's phone
    verification. TikTok in TikTok Studio in Chrome until oktai has an API
    token: caption, "Edit cover" -> upload the 3:4 cover, Post or Schedule. He may
    ask for everything at once ("publish all videos now, no need to
    schedule", clean-storage): then the long form, its Short and the TikTok
    go out in one run, the prompt page live before the first upload.

### After every run

18. **Leave the skill better.** Every note becomes a dated rule in the
    narrowest doc (`projects/oktai.md` for this channel), a check in code
    when it can be one, and an edit to this file when the run itself missed
    a step. Tell him what was learned and where it went.
