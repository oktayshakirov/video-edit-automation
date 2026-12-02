---
name: videos-performance
description: The recurring performance review and planning of all four channels, run 2-3 times a month, in three groups - OktAI, Oktay's own channel and the main one (his voice and face; YouTube and TikTok); the AI-built article channels Tinnitus Help and Crypto Wiki (YouTube with retention curves, TikTok, Instagram Reels, Facebook); and the drone channel (quote Shorts and montages; YouTube and TikTok). Reviews all four, or the one the user names first. Pulls the numbers, compares them against the last snapshot, judges the running experiments, turns findings into changes to the video build rules, tools and skills, reviews those changes with the user before applying them, and sets what the next run checks. Use when the user runs /videos-performance, asks how OktAI is doing, asks to "run the audit" or "a new audit", asks what is working and what is not, asks how the channels are doing overall, wants the regular review, or wants to plan the next round of video improvements. For one video, one platform, or a metadata change use video-audit; for building videos use video-tinnitus / video-crypto / video-drone.
---

# Video performance review

The loop that keeps the video pipeline learning, and plans what each
channel builds next.

## Starting a run (the editor, 2026-12-02)

**When the user names a channel** ("review drone first", "OktAI"), start
with that one, finish its whole loop - pull, snapshot, judge, plan - and
then ask whether to go on to the others. **When no channel is named,
review all four** in this order: OktAI, Tinnitus Help, Crypto Wiki,
drone. Every channel in a run gets **both halves**: the performance audit
(the numbers against its last snapshot) and **the planning** (what it
builds next, step 7). The newest snapshot of each, and when it was taken:

| channel | snapshots | baseline |
| --- | --- | --- |
| OktAI | `history/oktai/` | 2026-12-02, its first review |
| Tinnitus Help, Crypto Wiki | `history/` | 2026-11-24 (last full run) |
| Drone | `history/drone/` (with per-video CSV and TikTok list) | 2026-12-02, back in the review |
 The user runs it **2-3 times a
month**, and its value comes from two things: **comparison over time** (every
run reads the last snapshot first and writes a new one), and **findings that
reach the build** (a finding that stays in a report changes nothing; the next
video is built from `docs/video/`, so that is where it has to land).

## The goal every run is judged by (the editor, 2026-11-10)

**Videos people watch to the end.** Reach matters, but the main goal is
engagement: viewers staying, on Shorts and long forms alike. Every proposed
change answers "does this keep people longer?" first. The numbers that
judge it, per channel, each against that channel's own history:

| format | the number | why |
| --- | --- | --- |
| Short | **seconds per counted view** (`retention` prints it) | the curve covers only the viewers past the swipe, ~38% of views |
| Short | half-gone second and last-frame % | where inside the video they leave |
| Long form | average view duration in seconds, and average % | AVD and AVP, the two the market optimises |
| Both | Facebook and TikTok buckets | reach on the platforms that carry each format |

The targets and their dates are in `experiments.md`, "The Shorts goal".

## The channels, in three groups (the editor, 2026-12-02)

| group | channels | platforms | in a run |
| --- | --- | --- | --- |
| **OktAI - the main channel** | OktAI: YouTube `--channel oktai` (@okt-ai), TikTok `@oktai.shakirov` | YouTube, TikTok | **always, read first** |
| **The article channels** (AI-built) | Tinnitus Help, Crypto Wiki | YouTube, TikTok, Instagram, Facebook | always |
| **Drone** | YouTube `--channel drone` (@oktay.shakirov, "Oktay Shakirov \| Drones"), TikTok `@oktay.shakirov` | YouTube, TikTok | always, read last |

A run may cover any of them; the snapshot says which. Numbers, verdicts
and lessons are never mixed across groups.

### OktAI is different, and it is the main channel

The article channels are built entirely by the pipeline: a Kokoro voice
reads a script written from a site's article, and their goal is traffic to
the site. **OktAI is a person**: Oktay reads every script himself and is on
camera, and the goal is to **build the channel around him** - trust in
him, and through it the books, the apps, the portfolio and work offers
(`docs/oktai-channel-plan.md`). So in every run:

- **It goes first and gets the most attention.** When time is short, the
  article channels get the lighter read, not OktAI.
- **Its own numbers.** The watch numbers above (seconds per counted view,
  AVD and AVP), plus **the person numbers**: subscribers per 1,000 YouTube
  views, likes and comments per 100 views, followers on TikTok, and
  returning viewers once Studio's figure is available. A video that keeps
  people but wins nobody over is not the goal here.
- **Judged only against its own history** - the baseline is
  `history/oktai/2026-12-02.md`. An article-channel number is context,
  never a target.
- **Rules do not cross groups by themselves.** The article channels' rules
  were measured on a synthetic voice reading an article; on OktAI they are
  a hypothesis until OktAI's own curves agree, and an OktAI finding is a
  hypothesis on the article channels. Say which group a rule was measured
  on when it is written down.
- **Its own tags** (step 3): how the video opens and the second "I" and our
  own number land (the *Proof of Work* beat), the face-box moments, the
  meme moments (from 2026-11-30), the Short's kind (the pair's own Short,
  or cut from the long form - one chapter, or two or three) and the second
  its own subject lands, and the cover (his face, which emotion).
- **Its lessons land in its own files**: `docs/video/projects/oktai.md`
  and the `video-oktai` skill, its demand map
  `docs/video/demand/oktai.md` (once it exists), and its block in
  `videos.md` "What works".
- **What is never done:** no change pushes toward a stranger's face, a
  synthetic voice or claims we cannot prove - those are the channel
  (plan, "The rules").
- **No OktAI experiments yet** (the editor, 2026-12-02: "keep the
  experiments for next round when the channel established itself a
  little bit and we have more data"). Runs read, record and keep the
  baseline growing; findings stay observations and Open checks. When the
  editor opens OktAI testing, start from these candidates, written at the
  first review (`history/oktai/2026-12-02.md`):
  - **Open on "I" and our number** in the first two sentences - both long
    forms lost the most before "I" (14-16s) and the number (16-18s).
    Judged by % still watching at 30s (baseline 62% slop, ~39%
    audiobooks); fail line: the next two both under 60%.
  - **Test places of its own** - at most three, beside the article
    channels' five, so OktAI never waits for a crypto or tinnitus slot.
  - **A demand map**, `docs/video/demand/oktai.md`, seeded from the
    plan's topic slate, so step 4 can extend it one branch a run.

### Drone - back in the review (the editor, 2026-12-02)

Out from 2026-11-10 to 2026-12-02; back as its own group. Baseline:
`history/drone/2026-12-02.md`.

**What it is now:** on YouTube and TikTok **every Short is a quote on
screen** over drone footage (`video-drone`, the quote short) - 7-14 s, on
**trending music**, built so the viewer **watches it again**. YouTube
Shorts are "Quote of the Day #N"; long forms are montages and rare (the
last on 09-01). It is a different product from both other groups: no voice
to keep people, a picture and a line, judged on the loop.

**Its numbers:**

| platform | the number | baseline (12-02) |
| --- | --- | --- |
| TikTok | plays per Short against its buckets, and breakouts | most 233-432 since 11-13; one hit at **45.9K** (11-12) |
| TikTok | likes, saves and shares per play | 7-12% likes on recent uploads |
| YouTube Shorts | views against the ~1,000 bucket | median 962, 14 of 29 quote Shorts at 1,000+ |
| YouTube Shorts | **the loop** - the curve's opening % and last frame | opening median 121% |
| YouTube Shorts | seconds and % per counted view | median 3.7 s, 38% |
| YouTube long | views, AVD / AVP, source | 85-2,102; browse made the two hits |
| both | subscribers / followers | 221 / 621 |

**Its tags** (step 3): the quote (whose line, its theme, its length in
words), the place and shot, the sound (trending, original), the length,
quote vs POV, and the post time. A breakout on TikTok is read video by
video (`video-audit`, TikTok): what it did that the next ten did not.
Its lessons go to `docs/video/projects/drone-short.md` and
`drone-long.md`, never to the article docs. **TikTok outweighs YouTube
here** (`drone-short.md`, "TikTok and YouTube are not one audience"); do
not judge a drone Short on its YouTube number alone.

## Files

| file | holds |
| --- | --- |
| `history/YYYY-MM-DD.md` | the article channels: one snapshot per run - the numbers per platform and per video, the cohorts, what the run found and changed |
| `history/oktai/YYYY-MM-DD.md` | OktAI: one snapshot per run, the same shape plus the person numbers |
| `experiments.md` | the **live tests** (five at most), **Open checks** (what the next run must read), each test's start, change, judging number and fail line |
| `videos.md` | **one row per video** (all channels; the channel column tells them apart): how it was built (logged by the build run), its result, a verdict and a one-line lesson (filled here); and **"What works, and what does not"**, one block per group, rewritten every run - the build skills read it before picking a topic |
| `changes.md` | dated build-rule changes, newest first. Read before tagging: videos on either side of an entry are different cohorts |
| `history/retired-experiments.md` | tests retired on 2026-11-12, kept for reference only |

This folder lives in `~/Coding/video-edit-automation` (under
`.claude/skills/`, symlinked from `~/.claude/skills`). `SKILL.md`,
`videos.md` and `changes.md` are committed; `experiments.md` and
`history/` are local working notes, git-ignored since 2026-11-19.

## Where a finding goes

The build skills (`video-oktai`, `video-tinnitus`, `video-crypto`,
`video-quiz`, `video-drone`) point at `docs/video/` and deliberately do not restate it. **A
rule change goes into the doc, not into the skill.** Change a build skill only
when the run itself changes order or gains a step.

| the finding is about | change |
| --- | --- |
| script structure - sentence 2, endings, what a line may say | `docs/video/narration.md` |
| the Short - 9:16, openers, the hook, captions | `docs/video/shorts.md` |
| the long form | `docs/video/longform.md` |
| one channel - topics that work or flop, medical and claim limits | `docs/video/projects/tinnitus.md`, `crypto.md` |
| OktAI - its openings, his reading, the face box, memes, chapter Shorts, covers with his face | `docs/video/projects/oktai.md`; the `video-oktai` skill only when the run's order changes |
| the order of a build run, or a new check in it | `docs/video/workflow.md` |
| a rule that can be checked from the script file | a tool in `tools/` plus a gate line in `workflow.md` (`tools/opening_check.py` is the pattern) |
| titles, descriptions, tags, publishing metadata | `video-audit` "settled" sections, and `longform/meta.py` if the generator is wrong |
| how to pull a number, or a platform's limits | `video-audit` |
| a subject or title format that does or does not draw viewers, ours or a competitor's | `docs/video/demand/<channel>.md` |

## The run

1. **Load the past.** Read the newest snapshot of each channel in the run
   (`history/oktai/`, `history/`, `history/drone/`), `changes.md`
   (what the builds changed since the last run), `videos.md`, and all of
   `experiments.md`, **Open checks** first. Note today's date, days since the
   last run, and how long each experiment has run.
2. **Pull every platform** with `video-audit`'s procedures: **OktAI on
   YouTube and TikTok first** (it posts nowhere else), then both article
   channels on all four platforms, then **drone on YouTube and TikTok**
   (every 2026 upload; `retention` for each Short since the last run). Do not skip a dull platform; Instagram went to zero without anyone
   noticing. **Impressions and CTR come from `youtube-audit reach`**
   (every channel in the run, `--start` the last run's date; added
   2026-11-17; OktAI's job since 2026-12-02). It
   reads YouTube's daily reach reports, so no Studio export is needed.
   Ask the user for Studio's CSV (Analytics, Advanced mode, Content,
   Impressions and CTR per video) only if `reach` has no data for the
   window - and then say every thumbnail verdict without it is a guess.
   Pull `traffic <id>` for every long-form that moved, so a
   view is never credited to search or a thumbnail without knowing where it
   came from.
3. **Tag every video published since the last run from its build script**,
   because a video cannot be compared without knowing what it tried:
   - opener (redacted hook, Counter, Stamp, Split, Search, Flash, none) and
     the word it lands on;
   - sentence 2 **as the whole `SENTENCES` entry**. On 10-11, reading only the
     first clause misfiled Whale and put a wrong rule into a commit.
     `tools/opening_check.py <script>` prints both for a Short;
   - the last line (cold close or question), and the title shape (yes/no, how
     or why, named person);
   - **the build tags**, from the video's row in `videos.md` (drawn share,
     stock share, beats, opener, cover style, voice) - do not re-derive
     them by eye;
   - **the demand evidence**, from the script's `DEMAND` line (a standout and
     its ratio, one of ours, a new term, or `None`), and the title format it
     borrowed, for E11, and whether a teardown in `docs/video/demand/teardowns/`
     shaped it. A script built before 10-25 has no line: tag it "no
     evidence (pre-E11)";
   - **the thumbnail**, for every long-form and session. Download it and look
     at it at 320px (`sips -Z 320`), the size people see. Record the lead word
     and whether it is a term people already know ("4-7-8 BREATHING", "RAIN
     SOUNDS") or a name we invented ("NEBULA PULSE"), roughly how many words
     it has, the layout, and anything that is unreadable at 320px. Put its
     impressions and CTR next to it when the CSV is in.
     **Tag its cover style** from the script's `COVER_STYLE` (`text`,
     `arrow`, `beat`; by eye before 2026-11-08), and in the snapshot put
     the per-style table from `video-audit`, "Comparing cover
     styles";
   **Then run the lab.** Save `retention <id> --json` for every article
   Short with a curve into one folder and run
   `PYTHONPATH=. .venv/bin/python tools/retention_check.py --lab <folder>`
   from video-edit-automation. It joins each curve to its script and
   re-splits half-gone and seconds per view by sentence-2 start, bare
   stretch, length, replay and stock share. Put the splits in the snapshot,
   and retire a `retention_check` flag whose split has stopped predicting.
4. **Write the snapshot** to `history/oktai/<today>.md` for OktAI,
   `history/drone/<today>.md` (plus the per-video CSV and TikTok list) for
   drone, and `history/<today>.md` for the article channels, each in the shape of its
   last one: totals table, per-platform rows, the retention cohort with
   tags, and for OktAI the person numbers.
   **Then extend each channel's demand map by one branch** - the next
   unticked seed term in `docs/video/demand/<channel>.md`, searched and
   followed per `demand/README.md`, plus the channel medians for any
   standout still marked `?`. One branch per channel per run keeps the map
   growing without a session of its own. Add any of our videos that stood
   out to "Our own standouts" with its traffic source. Map rows are
   bookkeeping and are written without asking.
5. **Fill `videos.md`, then judge.** For every row old enough to read,
   write its result, a verdict (`worked` / `average` / `did not` / `too
   early`) and, when it teaches something a script could act on, a
   one-line lesson. A video with no row (built before 2026-11-12, or
   never logged) gets one with `tools/video_log.py`. **Then rewrite "What
   works, and what does not"** from the rows: short, dated, each line
   naming its videos. This is the part of the run the next build reads, so
   it is never skipped - and it is bookkeeping, written without asking.
   Each experiment against its own fail line: *holding*,
   *failed*, *too early*, with the numbers. Each Open check: answered or
   still waiting. **Check compliance before blaming a rule.** If the videos did
   not follow it, the rule was not tested.
6. **Classify every finding on the ladder** below, then draft the changes.
7. **Review with the user.** This is the checkpoint. Present:
   - the numbers against the last run, per platform, never mixed;
   - each experiment's verdict;
   - a **proposed changes** table: finding | evidence (which videos, how
     many) | rung | file | the change - per channel, in the run's order;
   - **the plan, per channel**: what it builds next and why, from its
     "What works" block, its demand map and its Open checks - the next
     topics (OktAI, article channels) or the next quotes, places and
     sounds (drone), and whether a long form is due. The user picks; the
     build skill (`video-oktai`, `video-tinnitus`, `video-crypto`,
     `video-drone`) starts from that pick.

   Snapshot, ledger statuses and Open checks are bookkeeping and are written
   without asking. **Rule, gate, tool and skill changes wait for the user's
   yes**, and the user may take some and not others.
8. **Apply, then commit.** Only files this run touched; the repo often has
   unrelated work in progress, so stage by path. Two commits: build docs,
   tools and skills first, then `videos.md` and `changes.md` (the
   snapshot and `experiments.md` are not tracked). Follow the commit
   style already in `git log`.
9. **Set the next run.** Keep the live tests at five or fewer: a test that
   reached its verdict becomes a rule or goes to
   `history/retired-experiments.md`, and a new one only takes a freed
   place (`experiments.md`, top). Rewrite **Open checks** in `experiments.md`: what to
   read next time and from what date its data will exist (a curve needs ~60
   views; a Studio test needs its end date). Tell the user the earliest date a
   new run would learn something.

## The ladder - how far a finding may go

| rung | when | where it lands |
| --- | --- | --- |
| **Observation** | 1-2 videos, no curve, or a cause not yet visible | the snapshot; an Open check if it needs a second look |
| **Experiment** | a plausible cause that a build change can test | a ledger entry, with the fail line written *before* the data |
| **Rule** | 3+ videos with curves agreeing and nothing contradicting, or an experiment that held its line | the build doc, with the evidence and the count written next to it |
| **Gate** | a rule that videos built *after* it still broke, and that can be read from the script | a check in `tools/` and a gate in `workflow.md`, with its output shown in the build handover |
| **Retire** | the data broke a rule | rewrite or remove it, saying why. Do not stack a new rule on a wrong one |

The gate rung exists because of 2026-10-11: the sentence-2 rule sat in
`narration.md` for ten days and four Shorts still broke it. They broke it
because the check was done from memory, not because it was ignored. A rule
that keeps being broken needs a check that runs against the file.

## What to look at

**Reach per platform, per format.** Which platform carries which format has
surprised this review more than once: Facebook carries long-form, TikTok
carries Shorts, Instagram carries nothing. Keep checking rather than assuming.

**Pass-or-fail distribution.** TikTok lands at ~250 or ~770 and Facebook at
~150-360 or ~7-70, rarely in between. Read a video against its own
platform's two buckets, not against an average. A pipeline TikTok over
~1,000 is the first real signal there.

**The opening on YouTube curves.** The drop from 4s to 7s and the second
when half the opening audience is gone. Since 10-11 the main thing
splitting Shorts is sentence 2, not the opener: compare openers only within
the group where sentence 2 keeps the answer back.

**The loop signal.** A curve opening well above 100% is being replayed;
around 100% means no loop.

**Reach and retention separately.** The highest-reach Shorts on 10-11 were
all the worst-retaining ones. The title earns the click and sentence 2
keeps it, so a finding about one says nothing about the other.

**Thumbnails, by CTR, within one format.** A thumbnail earns impressions
into clicks, so CTR from the Studio CSV is the number that judges it, and
only against thumbnails of the same format (sessions against sessions,
explainers against explainers). Views alone mislead. On 10-24 the 4-7-8 hit
(388) and its near-twin (28) carried almost the same thumbnail. Their
difference was suggested traffic, not the image. Read a thumbnail claim
together with `traffic`: a video fed by suggested or browse lives on its
thumbnail, while one fed by search lives on its title. A Studio Test &
Compare (E6, E10) is the only clean thumbnail comparison. While one runs on
a video, never write that video's title or thumbnail through the API.

**Why a hit worked, before more of it.** For any video of ours that stood
out, name the reason - subject, title format, thumbnail, execution or
traffic source - with `traffic` read first. The finding is the reason, and
the proposed change is a new subject or angle that keeps it, never a
sequel of the same video (`demand/README.md`, "Doubling down").

**Whether a hit was on-audience.** A hit whose viewers ignore every upload
after it is worth less than its views say. Check subscribers around its
publish date and whether the following uploads took suggested traffic from
it. An off-topic hit is reported as one and is not a direction to follow.

**The funnel to the sites is parked (the editor, 2026-10-27).** Do not ask
for Google Analytics numbers; reach and retention are the focus for now.
If the user brings it back, the reading is: too few views, views that do
not click through, or clicks that leave.

## Evidence standards

- **Curves over averages.** An average says a video lost people; the curve
  says at which sentence.
- **Read the whole script entry.** A clause is not a sentence (10-11).
- **No rule from fewer than three videos**, and write the count into the doc.
- **A tool's flag is a prompt, not a verdict.** `opening_check.py` flags
  Whale and Jaw, and both held.
- **Correct earlier runs in place, with a dated note.** Never correct them
  silently: the 10-01 "same hook" claim and the 10-11 Whale reading both
  have their corrections next to them.
- **Mark external research as external.** It is a hypothesis until this
  channel's numbers agree.
- **Look for the failures too.** A format or subject judged only on the
  videos where it worked proves any bad idea. Before a rule says "do more
  of X", list the videos that did X and did not stand out, ours or the
  map's, and say why they differ.
- **One change per experiment where possible**, and say so when a batch
  changed several things at once.
- **Tinnitus is health content.** No change may push toward promising a cure,
  a fix or relief, however much it would help retention.
