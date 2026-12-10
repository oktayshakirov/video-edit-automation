# Video ledger: how each video was built, and how it did

One row per video. **A build run appends the row** at its handoff
(`tools/video_log.py <long script> <short script>` - the build tags are read
from the script, never typed). **A review run fills the last three
columns** for every row old enough to read, and then rewrites "What works"
below from the rows. The build skills read "What works" before suggesting a
topic and before scripting.

This is the loop: build, log, measure, write the lesson, read the lessons
before the next build. `experiments.md` holds only the few tests still
running; this file is where a verdict on a *video* lives.

## How to fill a row (review runs)

- **result** - Short: views, seconds per counted view, half-gone second.
  Long form: views at 14 days, average view seconds and %, main traffic
  source. One platform per number, named.
- **verdict** - `worked` (clearly above the channel's median for its
  format), `average`, `did not` (clearly below), or `too early` (a Short
  under 7 days or 60 views; a long form under 14 days).
- **lesson** - one line, only when the row teaches something a script
  could act on: the topic kind, the title promise, the opening, the
  picture. "-" is a fine answer. Never a guess about cause from one video;
  write "one video" when it is one.

## What works, and what does not

Rewritten every review from the rows and the snapshots. Short, dated, and
each line names its evidence. **Read this before step 1 of a build.**

One block per group (`SKILL.md`, "The channels, in three groups"). A
lesson from one group is not a rule for the other until that group's own
numbers agree.

### OktAI - the main channel

*As of 2026-12-07 (`history/oktai/2026-12-07.md`), the second read; still
nothing past its verdict age (slop 14 days on 12-09). Observations only,
no experiments (the editor, 12-02). Read before step 1 of `video-oktai`.*

**Looks promising (early)**

- **A confession with our own number as the title, his reacting face on
  the cover.** Slop: 236 views at 12 days, 2,129 impressions at **2.25%
  CTR** - twice the audiobooks cover's 1.17% on the same impressions
  (book in the centre, face thoughtful). One cover each.
- **A Short that opens on a promise the viewer may believe, then reverses
  it.** The audiobook pair Short ("Everyone online says you can make
  money...", reversed in sentence 3): opens 145%, half gone at 17.5s,
  **50% at the last frame** - the best-held OktAI curve. One video.
- **Long Shorts reach on YouTube.** Six steps (1:34) took 171 views and
  1,801 impressions, half gone at 26s; clean-storage (1:23) 12.4s a view.
  Two videos.
- **People who come to the long forms stay once the stake is said**: slop
  60% at 30s, flat to ~28% after 3:00.

**Looks weak (early)**

- **Opening a long form on what other people do** - both long forms lose
  their steepest share before "I" and our number (slop -10/-12 by 16s;
  audiobooks -17/-14 by 10s, half gone at 24s). Two videos. But the
  audiobook *Short* also opened on others and held best: the line is
  "a believed promise, reversed" against "a description of others",
  not "others" against "I".
- **The shared chapter intro.** The slop chapter Shorts' 8-9s shared
  intro: median 7.2s a view; voice (100 views) is half gone at 8.5s, where
  its own subject starts. The slop pair Short is half gone at 6.8s.
- **TikTok is not carrying him**: the newest five sit at 119-403 plays,
  below the 595-639 the first four took; 7 followers, unchanged; likes
  0.5-2% a play.
- **Subscribers per 1,000 views fell from ~20 to 13** as views spread to
  Shorts; ~5 per 1,000 in the last five days. Comments: 0 everywhere.

**Not known yet**

- Whether memes + a sound on every move (clean-storage) change a curve -
  it had 22 impressions in its first two days and no curve.
- The two chapter intros: the audiobook chapter Shorts (own ~4s intro)
  are still unpublished.
- Whether slop's search tail outlasts its browse push (browse ended ~day 7).

### Drone - quote Shorts and montages

*As of 2026-12-02 (`history/drone/2026-12-02.md`), the baseline after its
return to the review. Read before `video-drone`. Drone videos have no rows
below; per-video numbers are in the snapshot's CSV.*

- **The quote Short is the format.** YouTube #15-#43 (10-24 to 11-30, 29
  Shorts, 7-14 s): median 962 views, 14 at 1,000+, 95% from the Shorts
  feed; every one opens above 100% (median 121%) - they loop.
- **TikTok is hit-driven.** One quote Short took 45.9K (11-12, original
  sound, 9.5% likes, 696 saves); the 17 after it, on trending sounds, took
  233-432. Most uploads land 250-1,000, about one in twenty breaks out.
- **Likes per play run high on TikTok** (7-12% recently) - the audience
  that does see them likes them.
- **Montage long forms are rare and live on search** (85-421), except a
  known city or a news hook pushed by browse (Berlin 1,227, Eurovision
  2027 Burgas 2,102). None since 09-01.
- **Not known yet:** what made the 45.9K one break out; whether loop %
  predicts reach (on YouTube #36 looped most and took 379).

### The article channels - Tinnitus Help and Crypto Wiki

*As of 2026-12-07 (`history/2026-12-07.md`).*

**Works**

- **Tinnitus sound sessions - still the channel**, but past their peak:
  875 views in the 11-16 week, then 747, then ~525 (filling). 13
  subscribers in 13 days. CTR 2.3-12.6%, median ~7%, against 0-0.5% for
  explainers. All on suggested; HF white noise is the first with real
  browse (63).
- **A first-of-its-kind sound, named as people search it.** Green Noise
  20.6 views a day at 12 days, 1,796 impressions at 8.63% (the most on
  the channel); HF White Noise 14.3 a day at 14; Brown 9.7; River (a
  nature sound, 11.1 at 9 days). E25 ended 2 of 4 over its line: the name
  helps, and the whole session line rose with it (Fireplace 5.2, above the
  old themed median 3.3).
- **A session Short people replay.** Green 16.2s a view, opens 158%, 42% at
  the end; Soft white opens 150%; Fan 12.4s. Tinnitus Shorts median
  **10.9s a view over ten** (baseline 9.2, target 12).
- **A Short whose second sentence starts at 4s or later.** Lab, fourth run
  running: 11 of 13 held against 9 of 20.
- **A rumour as the title, checked by mechanism (crypto, once).**
  Stablecoin: 54 views at 14 days (median 26), 78% average viewed, 12% CTR,
  88% from search. The best crypto long form since GTA 6.
- **Crypto topics from the demand map, over coverage picks** (E11 rule).

**Does not work**

- **A second hour of a noise we already have.** Deep brown (after Brown)
  2.38% CTR, Soft white (after two white-noise hours) 2.33%, against 7-12%
  for first-of-a-kind sessions. Two videos, early - but both also sit at
  4-18 on Facebook where sessions take ~215.
- **Tinnitus explainer long forms**, even retitled. The 11-17 retitles
  bought impressions (Jaw 5x a day) and no clicks: none reached 1%. The
  ranking (E26) clicked 2.0% and held 52% of 5:50, but was shown no more.
- **Crypto, on every platform.** 295 YouTube views in 13 days, GTA 6's
  launch traffic gone (424 -> 19 a week), Shorts 21 views a week, Facebook
  1-9 for seven weeks. Ponzi (E24's second) 5 views at 11 days, 0% on 60
  impressions; lost-wallet 11 at 8 days.
- **Crypto scam stories in the how-to-scam pool** (Squid Game 28 at 14
  days, 0.15%; Rug pull, Meme coins before it).
- **Shorts reach, three weeks running**: tinnitus ~200 a week, crypto
  falling to 21 - a new level, not a dip. Crypto Shorts no longer reach the
  ~60 views a curve needs.
- **Themed ambience as a session's lead** - fire's Short 6.8s a view.
- **Instagram** on both accounts, **crypto on Facebook**, and **TikTok**
  past its bucket (476-699 on tinnitus; ~70 uploads, none over 1,000).

**Not known yet**

- Whether sessions recover or keep falling (the 11-30 week is filling).
- Whether a second rumour title holds (E24, ponzi reads 12-10).
- Whether "does tinnitus go away", answered plainly, works for a faceless
  channel (proven on four presenter channels, `demand/tinnitus.md`).

## The rows

| built | channel, format | script | demand evidence | build | result | verdict | lesson |
| --- | --- | --- | --- | --- | --- | --- | --- |
<!-- rows: newest last; tools/video_log.py appends here -->
| 2026-11-12 | crypto long | `hardware-wallet` | Cyber Scrilla 'Do You NEED a Cold Wallet? (Watch This First)' 16.3x (3... | drawn 17/23, stock 1/23; grid, spotlight, callout, airgap, blindsign, steps, compare, bars, breach, stat, diagram, checklist; opener Stamp; cover arrow; voice mia | YT 25 at 14 days (26 now), avg 69s (39%), search; cover swapped 11-21 (74 impr. at 4.05% before, 10 at 0% since 11-24); FB 5 | average | - |
| 2026-11-12 | crypto short | `hardware-wallet` | Cyber Scrilla 'Do You NEED a Cold Wallet? (Watch This First)' 16.3x (3... | drawn 4/6, stock 2/6; grid, blindsign, breach; opener Stamp; cover arrow; voice mia | YT 27, 8.9s a view, half-gone 10.5s, 27% at the last frame (12 days); TikTok 769 | average | sentence 2 at 4.5s and 37s long, still under 11s: the late sentence 2 is necessary, not sufficient (one video) |
| 2026-11-13 | tinnitus long | `what-makes-tinnitus-worse` | Doctor Cliff '5 Things That are Making your Tinnitus LOUDER' 1.5M (138... | drawn 16/24, stock 8/24; grid, steps, diary, diagram, chart, checklist, spotlight, callout, bars; opener Stamp; cover cutout; voice mia | YT 7 lifetime; retitled 11-17 to '8 Things Blamed...': 237 impr. at 0.84% in the 30 days before, 232 at 0.86% in 19 days after - no lift; FB 163 | did not | borrowed Doctor Cliff's subject, not his number ("5 Things..."): the list format was left on the table |
| 2026-11-13 | tinnitus short | `what-makes-tinnitus-worse` | Doctor Cliff '5 Things That are Making your Tinnitus LOUDER' 1.5M (138... | drawn 5/8, stock 3/8; spotlight, diary, checklist, steps; opener Stamp; cover cutout; voice mia | YT 44, 9.5s a view, half-gone 25.0s (11 days); FB 167; TikTok 756 | average | held its curve (25s) and nobody came: retention without reach |
| 2026-11-17 | crypto long | `stablecoin-interest` | Clearly Finance 'Is the US Planning a $37 Trillion Crypto Debt Reset?'... | drawn 15/22, stock 10/22; post, grid, reserve, stat, bars, timeline, checklist; opener Search; cover cutout; voice mia | **YT 54 at 14 days**, avg 139s (**78%**), search 67 of 76 ('stablecoins', 'genius act'); 108 impr. at 12.04% since 11-24 (13.16% at 7 days); 1 like; FB 9 (E24 1 of 3) | worked | a rumour people search, checked by mechanism: 2x the crypto long-form median at 14 days and twice its average %; it lives on search, not on browse (one video) |
| 2026-11-17 | crypto short | `stablecoin-interest` | Clearly Finance 'Is the US Planning a $37 Trillion Crypto Debt Reset?'... | drawn 5/8, stock 3/8; reserve, bars; opener Counter; cover cutout; voice mia | YT 9 at 20 days, no curve; TikTok 712; FB 0 | did not | - |
| 2026-11-17 | tinnitus long | `soft-flames-66-breathing-60min` | E13 session queue row 5 (coherent 6-6 breathing, path guide); E12 hour... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 73 at 14 days (5.2/day), 103 now; CTR 6.26% on 591 since 11-24; the themed control for E25 | average | - |
| 2026-11-17 | tinnitus short | `soft-flames-66-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 71, 6.8s a view, half-gone 11.6s; TikTok 699 | did not | a themed ambience (fire) Short: 6.4s a view against 13.1-13.2 for the white- and fan-noise Shorts (one video) |
| 2026-11-17 | crypto long | `logan-paul` | 'logan paul cryptozoo': Coffeezilla 'Investigating Logan Paul's Bigges... | drawn 7/22, stock 9/22; diagram, pile, checklist, behind, timeline; opener Search; cover arrow; voice mia | YT 10 at 13 days, avg 86s (52%), 276 impr. at 0.36% (11-10 to 11-16); FB 10 | did not | holds the ones who come (52-67%); nobody comes |
| 2026-11-17 | crypto short | `logan-paul` | 'logan paul cryptozoo': Kyle Boland egg-hatching Short 11.2x; George J... | drawn 3/8, stock 2/8; reel, pile, behind; opener Stamp; cover arrow; voice mia | YT 104, 11.1s a view, half-gone 13.4s (13 days); TikTok 744 | worked | first crypto Short past the 9s goal; sentence 2 at 4.5s, held Stamp |
| 2026-11-17 | tinnitus long | `tinnitus-in-one-ear` | 'tinnitus in one ear': Treble 'Should You Ring The Alarm For Tinnitus ... | drawn 8/17, stock 8/17; compare, checklist, dial, steps, audiogram, behind; opener Search; cover text; voice noah | YT 15 at 13 days, avg 54s (31%), 392 impr. at 1.53% (11-10 to 11-16); FB 163 | did not | - |
| 2026-11-17 | tinnitus short | `tinnitus-in-one-ear` | 'tinnitus in one ear': Treble 'Should You Ring The Alarm For Tinnitus ... | drawn 5/10, stock 4/10; grid, audiogram, post, checklist, dial; opener Search; cover text; voice noah | YT 123, 12.7s a view, half-gone 19.4s (13 days); FB 123; TikTok 724 | worked | - |
| 2026-11-17 | tinnitus long | `tranquil-zenith-21-breathing-60min` | E13 session queue row 4 (2:1 breathing, path guide); E12 hour-plus ses... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | **YT 700 lifetime**; weekly 287 -> 150 -> 48 (11-16, 11-23, 11-30 weeks) - the first decay of the channel's best session; CTR 5.01% on 1,775 since 11-24; FB 340 | worked | a named masking noise (white noise) out-draws themed ambiences; 2 of the top 3 sessions are white noise |
| 2026-11-17 | tinnitus short | `tranquil-zenith-21-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 422, 13.2s a view, half-gone 12.9s; TikTok 729; FB 51 | worked | "Play this white noise just below your tinnitus": a masking instruction on a known noise |
| 2026-11-18 | tinnitus long | `brown-noise-478-breathing-60min` | E25 a named masking noise leads the session (white-noise sessions 47 a... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | **YT 136 at 14 days (9.7/day)**, 170 now; CTR 7.86% on 700 since 11-24; suggested; FB 183 (E25) | worked | a named masking noise in the title: 1.9x the themed Fireplace built the day before (one pair) |
| 2026-11-18 | tinnitus short | `brown-noise-478-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 32 at 19 days, 11.2s a view, no curve; TikTok 699 | did not | - |
| 2026-11-19 | crypto long | `squid-game-token` | 'squid game crypto scam': TheClipZone 'Live RUG PULL of $SQUID' Short ... | drawn 32/42, stock 19/42; spotlight, diagram, honeypot, pool, steps, stat, checklist; opener Counter; cover cutout; voice mia | YT 28 at 14 days, avg 54s (18%); 686 impr. at 0.15% since 11-24 (9,241 at 0.01% in week one); search 'how to rug pull', 'exit scam'; FB 3 (E26 1 of 3) | did not | a scam story is shown to how-to-scam searchers and not clicked, as Rug pull and Meme coins were; the cover names neither Squid Game nor the $3.4M |
| 2026-11-19 | crypto short | `squid-game-token` | 'squid game crypto scam': TheClipZone 'Live RUG PULL of $SQUID' Short ... | drawn 6/8, stock 3/8; honeypot, spotlight; opener Stamp; cover cutout; voice mia | YT 33, 9.1s a view, half-gone 27.6s, 8% at the last frame; TikTok 700 | average | - |
| 2026-11-20 | tinnitus long | `tinnitus-treatments-ranked` | HearingTracker 'Four BEST Tinnitus Treatments' 402k (109x); Doctor Cli... | drawn 39/49, stock 12/49; post, tiers, diagram, grid, callout, spotlight, checklist, steps; opener Split; cover tiers; voice mia | YT 23 at 14 days, avg 181s (**52% of 5:50**), 500 impr. at **2.00%** since 11-17 (explainers 0.4-0.9%), search 15 of 24; FB 37 (E26 1 of 3) | average | a ranking held half of a 5:50 video and clicked twice the explainers, but was shown no more than they are: the format earns the click, not the showing (one video) |
| 2026-11-20 | tinnitus short | `tinnitus-treatments-ranked` | HearingTracker 'Four BEST Tinnitus Treatments' 402k (109x); Doctor Cli... | drawn 6/9, stock 3/9; tiers; opener Stamp; cover tiers; voice mia | YT 13 at 17 days, no curve; FB 164; TikTok 671 | did not | - |
| 2026-11-20 | tinnitus long | `fan-noise-444-breathing-60min` | E25 a named noise leads the session (white-noise sessions 47 and 7.6 v... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 68 at 14 days (**4.9/day**, under E25's 6.6 line); CTR 7.53% on 332 since 11-24; FB 215 (E25) | average | a comfort hum, not a masking noise: the slowest of E25's four (one video) |
| 2026-11-20 | tinnitus short | `fan-noise-444-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 58, 12.4s a view, opens 137%, half-gone 9.9s, 37% at the end; FB 194; TikTok 655 | average | - |
| 2026-11-21 | crypto long | `optimizely-hack` | The CryptoDad 'Ledger Website Hacked! Is Your Crypto Safe?' 51k in 2 d... | drawn 20/23, stock 1/23; spotlight, grid, diagram, relay, compare, steps, stat, checklist; opener Search; cover beat; voice mia | YT 19 at 14 days, avg 44s (26%); 66 impr. at 1.52% since 11-24; FB 7 | did not | - |
| 2026-11-21 | crypto short | `optimizely-hack` | The CryptoDad 'Ledger Website Hacked! Is Your Crypto Safe?' 51k in 2 d... | drawn 5/7, stock 2/7; grid, relay; opener Split; cover beat; voice mia | YT 30 at 16 days, 4.0s a view, no curve; TikTok 605; FB 1 | did not | - |
| 2026-11-21 | tinnitus long | `pink-noise-box-breathing-60min` | E25 a named noise leads the session (white-noise sessions 47 and 7.6 v... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 83 at 14 days (**5.9/day**, just under E25's 6.6); **CTR 9.83%** on 641 since 11-24; FB 237 (E25) | average | - |
| 2026-11-21 | tinnitus short | `pink-noise-box-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 33 at 16 days, 7.3s a view, no curve; FB 195; TikTok 695 | did not | - |
| 2026-11-23 | tinnitus long | `white-noise-sigh-breathing-60min` | E25 a named noise leads the session (white-noise sessions 47 and 7.6 v... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | **YT 200 at 14 days (14.3/day)**; CTR 7.56% on 1,071 since 11-24; suggested 90, **browse 63**; FB 217 (E25) | worked | 'High Frequency White Noise' - a white-noise session again among the fastest (third of three white-noise sessions in the top half) |
| 2026-11-23 | tinnitus short | `white-noise-sigh-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 86, 10.6s a view, half-gone 9.9s, 8% at the end; FB 118; TikTok 583 | average | - |
| 2026-11-25 | oktai long | `why-ai-videos-feel-fake` | no evidence | drawn 57/60, stock 3/60; reel, steps, lesson, logos, diagram, wall, voice, phones, bars, chart; opener -; cover -; voice - | YT 236 at 12 days, avg 1:48 (34.5%), 60% at 30s, half gone 60s, 17% at the end; **2,129 impr. at 2.25%** (the better long cover); browse 155 (push over after day 7), search 32 ('ai slop'), suggested 19; 12 likes (5.1 per 100), 0 comments | too early | opens on other people's AI videos; -10 at 6s and -12 at 16s, before "I" (14s) and the number (18s); flat from the counted promise on (one video) |
| 2026-11-25 | oktai short | `why-ai-videos-feel-fake` | no evidence | drawn 8/8, stock 0/8; reel, voice, bars; opener -; cover -; voice - | YT 65 at 5 days, 5.5s a view, opens 119%, **half gone 6.8s**, 25% at the end; 316 impr.; TikTok 403 | too early | - |
| 2026-11-26 | oktai short | `why-ai-videos-feel-fake-chapters` (picture) | cut from the long form | chapter picture alone, cut from the long; the long's opener + "I know, because I made almost ninety" + "Mistake N of five" shared by all five, subject at ~9s; published 11-27 (`hbMAfRkgzxI`) | YT 35, 5.3s a view, no curve; 669 impr. at 0%; TikTok 595 | too early | - |
| 2026-11-26 | oktai short | `why-ai-videos-feel-fake-chapters` (music) | cut from the long form | chapter music alone, cut from the long; the long's opener + "I know, because I made almost ninety" + "Mistake N of five" shared by all five, subject at ~9s; published 11-28 (`9sXI28k6-Xo`) | YT 51, 7.2s a view (minute rounding: 5.1 on 12-02), opens 112%, half gone 16.0s, 12% at the end; 590 impr.; search-fed; TikTok 600 | too early | - |
| 2026-11-26 | oktai short | `why-ai-videos-feel-fake-chapters` (first-seconds) | cut from the long form | chapter first-seconds alone, cut from the long; the long's opener + "I know, because I made almost ninety" + "Mistake N of five" shared by all five, subject at ~9s; published 11-29 (`70MA8pQNaKI`) | YT 13, 9.2s a view, no curve; 17 impr.; TikTok 639 | too early | - |
| 2026-11-26 | oktai short | `why-ai-videos-feel-fake-chapters` (template) | cut from the long form | chapter template alone, cut from the long; the long's opener + "I know, because I made almost ninety" + "Mistake N of five" shared by all five, subject at ~9s; published 11-30 (`KySNqIhZbxo`) | YT 27 (36 on 12-02, recounted), 11.1s a view, no curve; 156 impr.; TikTok 632 | too early | - |
| 2026-11-26 | oktai short | `why-ai-videos-feel-fake-chapters` (voice) | cut from the long form | chapter voice alone, cut from the long; the long's opener + "I know, because I made almost ninety" + "Mistake N of five" shared by all five, subject at ~9s; published 12-01 (`KHkZznWgrho`) | YT 100 at 6 days, 6.9s a view, opens 107%, **half gone 8.5s** (where the shared intro ends), 21% at the end; 762 impr.; **TikTok 211** | too early | the shared 8-9s chapter intro: half the audience gone the moment the chapter's own subject starts (one curve with 100 views) |
| 2026-11-25 | tinnitus long | `green-noise-46-breathing-60min` | a named noise leads (E25: Brown 10.3, Fan 9.5, Pink 6.0, HF white 41 v... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | **YT 247 at 12 days (20.6/day)**, the fastest session since 2:1 white noise; **1,796 impr. at 8.63%**, the most on the channel this window; suggested 170 of 206 | too early | - |
| 2026-11-25 | tinnitus short | `green-noise-46-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 37 at 12 days, **16.2s a view, opens 158%, half-gone 37.8s, 42% at the end** (best-held session Short); 155 impr.; TikTok 476; FB 251 | too early | - |
| 2026-11-26 | crypto long | `bitcoin-ponzi` | Austin Talks Money 'Bitcoin: Scam, Ponzi, or Something Bigger?' 4.0x (... | drawn 20/26, stock 7/26; post, grid, behind, stat, ponzi, peers, checklist; opener Search; cover vector; voice mia | YT 5 at 11 days; **60 impr. at 0%**; FB 2 (E24's second) | too early | - |
| 2026-11-26 | crypto short | `bitcoin-ponzi` | Austin Talks Money 'Bitcoin: Scam, Ponzi, or Something Bigger?' 4.0x (... | drawn 5/7, stock 2/7; ponzi; opener Split; cover vector; voice mia | YT 13 at 11 days, 4.6s a view, no curve; FB 1 | too early | - |
| 2026-11-29 | oktai short | `ai-audiobooks-six-steps` | The approved audiobook long form, condensed in the exact sequence requ... | drawn 22/24, stock 2/24; logos, ask, tiles, lesson, reel, book, steps, spotlight; opener -; cover text; voice - | YT **171 at 4 days** (most of any OktAI Short), 9.0s a view, half gone 26.3s on 1:34, 6% at the end; 1,801 impr.; TikTok 119 | too early | - |
| 2026-11-29 | crypto long | `lost-wallet` | Cyber Scrilla, Do You NEED a Cold Wallet? 327k, 16.3x; related wallet ... | drawn 7/20, stock 3/20; grid; opener Search; cover text; voice mia | YT 11 at 8 days; 299 impr. at 1.00%; search 8 of 10; FB 9 | too early | - |
| 2026-11-29 | crypto short | `lost-wallet` | Cyber Scrilla, Do You NEED a Cold Wallet? 327k, 16.3x; related wallet ... | drawn 4/6, stock 0/6; steps; opener Search; cover text; voice mia | YT 30 at 8 days, 2.4s a view, no curve; 200 impr.; FB 2 | too early | - |
| 2026-12-02 | tinnitus long | `crickets-21-breathing-60min` | 'crickets sounds for tinnitus' 2026-12-02: Treble Health 'Tinnitus Rel... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | YT 48 at 5 days; **254 impr. at 12.60%**; FB 18 | too early | - |
| 2026-12-02 | tinnitus short | `crickets-21-breathing-short` | 'crickets sounds for tinnitus' 2026-12-02: Treble Health 'Tinnitus Rel... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | YT 81 at 5 days, 8.6s a view, half-gone 11.1s, 22% at the end; 553 impr.; TikTok 608; FB 103 | too early | - |
| 2026-11-28 | oktai long | `ai-audiobooks` | no evidence | drawn 67/71, stock 4/71; searchbar, steps, behind, ask, tiles, playtime, shelf, drop, say, lesson, logos, chat, book, distill, checklist, ratio, voice, bars, diff, spotlight, grid; opener -; cover -; voice - | YT 77 at 9 days, avg 1:11 (20.6%), 45% at 30s, half gone 24s; **2,138 impr. at 1.17%** (half slop's CTR on the same impressions); search 32 of 64, browse 16, suggested 12; 6 likes (7.8 per 100) | too early | opens on the method it is against ("Take a popular book, let AI rewrite it"): -22 at 7s, -13 at 10s, before "I" (13s) - the second OktAI long to lose most before the I (two videos) |
| 2026-11-28 | oktai short | `ai-audiobooks` | no evidence | drawn 9/9, stock 0/9; searchbar, steps, behind, shelf, distill, chat, drop, say; opener -; cover -; voice - | YT 119 at 6 days, 7.1s a view, **opens 145%, half gone 17.5s, 50% at the last frame** (best-held OktAI curve); 2,034 impr.; **TikTok 221** (stalled) | too early | opens on a promise the viewer may believe ('Everyone online says you can make money...') and reverses it in sentence 3; held where the slop pair Short, also opening on others, lost half by 6.8s (two videos) |
| 2026-12-03 | oktai long | `clean-storage` | no evidence | drawn 35/38, stock 3/38; scene, steps, ask, tiles, logos, checklist, chat, say, lesson; opens on the viewer's own full disk ("you"), 3:54, memes + a sound on every move; cover his face pointing at a laptop 99% -> 70%, "SAFE TO DELETE?"; voice his; published 12-03 (`hd7833ltgcE`) | YT 20 at 4 days, 5 curve viewers (4:01 avg); **22 impr. at 0%** in its first ~2 days - not shown yet; search 3, browse 2; 2 likes | too early | - |
| 2026-12-03 | oktai short | `clean-storage` | no evidence | drawn 16/16, stock 0/16; scene, steps, ask, tiles, chat, say, lesson; the long's whole opening + one beat per chapter, 1:23; same cover, own 3:4 version for TikTok; voice his; published 12-03 (`pHdrC2dij2Q`) | YT 29 at 4 days, **12.4s a view**, half gone 15.8s on 1:23, 7% at the end; 38 impr.; TikTok 392 | too early | - |
| 2026-12-04 | tinnitus long | `soft-white-noise-66-breathing-60min` | 'soft white noise for tinnitus' 2026-12-04: Let's Find Out '10 Hours o... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | YT 63 at 3 days; 987 impr. at 2.33%; FB 4 | too early | - |
| 2026-12-04 | tinnitus short | `soft-white-noise-66-breathing-short` | 'soft white noise for tinnitus' 2026-12-04: Let's Find Out '10 Hours o... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | YT 113 at 3 days, 10.4s a view, opens 150%; 517 impr.; TikTok 626; FB 168 | too early | - |
| 2026-11-28 | tinnitus long | `river-sounds-55-breathing-60min` | YouTube river sounds for tinnitus, Nov 28: Doctor Cliff 3.9M, Treble H... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | YT 100 at 9 days (11.1/day); 790 impr. at 7.22%; suggested 50 of 60; FB 218 | too early | - |
| 2026-11-28 | tinnitus short | `river-sounds-55-breathing-short` | YouTube river sounds for tinnitus: Treble Health Water In A River 261K. | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | YT 54 at 9 days, 7.8s a view, half-gone 7.8s; 158 impr.; TikTok 649; FB 120 | too early | - |
| 2026-11-30 | tinnitus long | `deep-brown-46-breathing-60min` | YouTube, 2026-11-29, deep brown noise for tinnitus: top three results ... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | YT 33 at 7 days (4.7/day); 713 impr. at **2.38%**; FB 213 | too early | - |
| 2026-11-30 | tinnitus short | `deep-brown-46-breathing-short` | YouTube, 2026-11-29, deep brown noise for tinnitus: Super Deep Smoothe... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | YT 62 at 7 days, 11.4s a view, half-gone 13.6s; 336 impr.; TikTok 570; FB 213 | too early | - |
| 2026-12-07 | tinnitus long | `ocean-waves-box-breathing-60min` | 'ocean waves for tinnitus' 2026-12-07: Relaxing White Noise 'Ocean Wav... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | - | too early | - |
| 2026-12-07 | tinnitus short | `ocean-waves-box-breathing-short` | 'ocean waves for tinnitus' 2026-12-07: Nature SFX 'Ocean Waves ... Tin... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | - | too early | - |
| 2026-12-09 | oktai long | `claude-vs-whales` | no evidence | drawn 49/49, stock 0/49; scene, tiles, logos, steps, bars, race, chart, ratio, lesson, say, checklist, ask; opener scene; cover -; voice - | - | too early | - |
| 2026-12-09 | oktai short | `claude-vs-whales-parts` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | - | too early | - |
| 2026-12-10 | tinnitus long | `grey-noise-478-breathing-60min` | 'grey noise' 2026-12-10: Dalesnale 'Grey Noise Ambient Sound for Ten H... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | - | too early | - |
| 2026-12-10 | tinnitus short | `grey-noise-478-breathing-short` | 'grey noise' 2026-12-10: Dalesnale 'Grey Noise Ambient Sound for Ten H... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | - | too early | - |
