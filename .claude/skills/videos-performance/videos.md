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

*As of 2026-12-02 (`history/oktai/2026-12-02.md`), the first read; nothing
is past its verdict age yet. Read before step 1 of `video-oktai`.*

**Looks promising (early)**

- **A confession with our own number as the title, his face on the
  cover.** "My 89 AI Videos Were Slop": 219 views in 7 days, 72% from
  browse, 35% average viewed over 5:16, 12 likes. One video.
- **People who come stay, once the stake is said.** Slop holds 62-64%
  from 25s to 50s and stays near 28% from 3:00 to the end.
- **The person numbers are high from the start**: ~20 subscribers per
  1,000 YouTube views, 5.5 and 11.5 likes per 100 long-form views. The
  baseline, not yet a result.

**Looks weak (early)**

- **Opening on what other people do.** Both long forms start on the
  internet's AI videos and lose their steepest share in the first 7-11s,
  before "I" and our number (slop -10 at 6s, -12 at 16s; audiobooks -22
  at 7s, -13 at 10s, half gone at 21s). Two videos.
- **Five chapter Shorts on one shared 8-9s intro.** The subject lands at
  ~9s every day for five days; the one curve (music) is half gone at 13s,
  5.1s a counted view. One curve.
- **TikTok has not noticed the face yet**: every OktAI Short sits at
  593-638 plays, the article channels' bucket.

**Not known yet**

- CTR of either cover (reach from ~12-04).
- Whether the audiobook chapter Shorts' own 4s intro holds better than
  the slop chapters' shared one.
- Whether memes (from `clean-storage`) and reading under the notch change
  the curve.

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

*As of 2026-11-24 (`history/2026-11-24.md`).*

**Works**

- **Tinnitus sound sessions - still the only part of either channel that
  grows.** Seven weeks up running (751 YouTube views in the 11-16 week,
  2,586 watch minutes), all on suggested, 3.6-6.5% CTR against 0-1.4% for
  explainers. The channel gained 13 subscribers that week, its best.
- **A named masking noise.** 2:1 + White Noise 41 views a day at 13 days,
  the fastest video on the channel. The first E25 sessions start faster
  than the themed one built beside them (Brown 10.3 a day, Fan 9.5, Pink
  6.0 against Fireplace 5.0) and their Shorts hold twice as long (Fan
  13.1s a view, White noise 13.2, Fire 6.4). Early days; E25 reads them
  at 14.
- **A Short whose second sentence starts at 4 seconds or later.** 12 of
  14 held (lab, 11-24). New-build medians are past the goal on both
  channels: tinnitus 12.7s a view (target 12), crypto 10.7s (target 9).
  Hardware wallet is the miss: necessary, not sufficient.
- **A Short people replay.** Opening 125%+: 11 of 14 held.
- **A rumour as the title, checked by mechanism (crypto, one video).**
  Stablecoin: 45 views in 7 days, 13% CTR, 68% average viewed, from
  search - the best crypto start since GTA 6.
- **A long form titled as a brand-new search term.** GTA 6: 2,160 views,
  1,817 from search. Off-audience. Its launch week halved its CTR (8.6%
  -> 4.6%) as competitors arrived; the build-in-48h window was missed.
- **Crypto topics from the demand map, over coverage picks** (E11 rule).

**Does not work**

- **Tinnitus explainer long forms.** 58 views in the 11-16 week, the
  lowest since September; 0-1.4% CTR. The ranking (E26) took 1.05% and
  37 on Facebook, where explainers used to take 163 - too early, one video.
- **Crypto scam stories in the how-to-scam search pool.** Squid Game was
  shown 9,241 times in five days at 0.01% CTR, on "how to rug pull" and
  "exit scam" - as Rug pull (13,875 at 0.01%) and Meme coins (11,339 at
  0.05%) were. Three videos. Those impressions are not interest.
- **Crypto evergreen explainers.** Logan Paul 10 views and One ear 15 at
  13 days: they hold who comes (52%, 31%), nobody comes.
- **Themed ambience as the session's lead** (jungle, space, cat, fire);
  the Fireplace Short at 6.4s a view.
- **A subject borrowed without its format** (`what-makes-tinnitus-worse`).
- **Shorts reach, this week**: tinnitus 722 -> 233, crypto 148 -> 67
  weekly views, while retention rose. One week.
- **Instagram** on both accounts, **crypto on Facebook** (0-10 on every
  upload, five weeks), and **TikTok** past its batches (60 uploads, none
  over 1,000).

**Not known yet**

- Whether numbered lists, rankings (tinnitus) and heist stories (crypto)
  lift the explainers (E26, 1 of 3 each).
- Whether a rumour title holds over three videos (E24, 1 of 3); whether
  30-40s crypto Shorts hold more (E17, 2 of 5).

## The rows

| built | channel, format | script | demand evidence | build | result | verdict | lesson |
| --- | --- | --- | --- | --- | --- | --- | --- |
<!-- rows: newest last; tools/video_log.py appends here -->
| 2026-11-12 | crypto long | `hardware-wallet` | Cyber Scrilla 'Do You NEED a Cold Wallet? (Watch This First)' 16.3x (3... | drawn 17/23, stock 1/23; grid, spotlight, callout, airgap, blindsign, steps, compare, bars, breach, stat, diagram, checklist; opener Stamp; cover arrow; voice mia | YT 25 at 12 days, avg 57s (32%), search; cover swapped 11-21 (74 impr. at 4.05% before, 20 at 0% after); FB 5 | too early | - |
| 2026-11-12 | crypto short | `hardware-wallet` | Cyber Scrilla 'Do You NEED a Cold Wallet? (Watch This First)' 16.3x (3... | drawn 4/6, stock 2/6; grid, blindsign, breach; opener Stamp; cover arrow; voice mia | YT 27, 8.9s a view, half-gone 10.5s, 27% at the last frame (12 days); TikTok 769 | average | sentence 2 at 4.5s and 37s long, still under 11s: the late sentence 2 is necessary, not sufficient (one video) |
| 2026-11-13 | tinnitus long | `what-makes-tinnitus-worse` | Doctor Cliff '5 Things That are Making your Tinnitus LOUDER' 1.5M (138... | drawn 16/24, stock 8/24; grid, steps, diary, diagram, chart, checklist, spotlight, callout, bars; opener Stamp; cover cutout; voice mia | YT 5 at 11 days; retitled 11-17 (237 impr. at 0.84% before, 146 at 1.37% after); FB 163 | too early | borrowed Doctor Cliff's subject, not his number ("5 Things..."): the list format was left on the table |
| 2026-11-13 | tinnitus short | `what-makes-tinnitus-worse` | Doctor Cliff '5 Things That are Making your Tinnitus LOUDER' 1.5M (138... | drawn 5/8, stock 3/8; spotlight, diary, checklist, steps; opener Stamp; cover cutout; voice mia | YT 44, 9.5s a view, half-gone 25.0s (11 days); FB 167; TikTok 756 | average | held its curve (25s) and nobody came: retention without reach |
| 2026-11-17 | crypto long | `stablecoin-interest` | Clearly Finance 'Is the US Planning a $37 Trillion Crypto Debt Reset?'... | drawn 15/22, stock 10/22; post, grid, reserve, stat, bars, timeline, checklist; opener Search; cover cutout; voice mia | **YT 45 at 7 days**, avg 120s (68%), CTR 13.16% on 114, search 28 of 34; 1 like; FB 3 (E24) | too early | - |
| 2026-11-17 | crypto short | `stablecoin-interest` | Clearly Finance 'Is the US Planning a $37 Trillion Crypto Debt Reset?'... | drawn 5/8, stock 3/8; reserve, bars; opener Counter; cover cutout; voice mia | YT 9 at 7 days, no curve; TikTok 712; FB 0 | too early | - |
| 2026-11-17 | tinnitus long | `soft-flames-66-breathing-60min` | E13 session queue row 5 (coherent 6-6 breathing, path guide); E12 hour... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 35 at 7 days (5.0/day), CTR 6.44% on 295 | too early | - |
| 2026-11-17 | tinnitus short | `soft-flames-66-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 66, 6.4s a view, half-gone 11.6s (7 days); TikTok 699 | did not | a themed ambience (fire) Short: 6.4s a view against 13.1-13.2 for the white- and fan-noise Shorts (one video) |
| 2026-11-17 | crypto long | `logan-paul` | 'logan paul cryptozoo': Coffeezilla 'Investigating Logan Paul's Bigges... | drawn 7/22, stock 9/22; diagram, pile, checklist, behind, timeline; opener Search; cover arrow; voice mia | YT 10 at 13 days, avg 86s (52%), 276 impr. at 0.36% (11-10 to 11-16); FB 10 | did not | holds the ones who come (52-67%); nobody comes |
| 2026-11-17 | crypto short | `logan-paul` | 'logan paul cryptozoo': Kyle Boland egg-hatching Short 11.2x; George J... | drawn 3/8, stock 2/8; reel, pile, behind; opener Stamp; cover arrow; voice mia | YT 104, 11.1s a view, half-gone 13.4s (13 days); TikTok 744 | worked | first crypto Short past the 9s goal; sentence 2 at 4.5s, held Stamp |
| 2026-11-17 | tinnitus long | `tinnitus-in-one-ear` | 'tinnitus in one ear': Treble 'Should You Ring The Alarm For Tinnitus ... | drawn 8/17, stock 8/17; compare, checklist, dial, steps, audiogram, behind; opener Search; cover text; voice noah | YT 15 at 13 days, avg 54s (31%), 392 impr. at 1.53% (11-10 to 11-16); FB 163 | did not | - |
| 2026-11-17 | tinnitus short | `tinnitus-in-one-ear` | 'tinnitus in one ear': Treble 'Should You Ring The Alarm For Tinnitus ... | drawn 5/10, stock 4/10; grid, audiogram, post, checklist, dial; opener Search; cover text; voice noah | YT 123, 12.7s a view, half-gone 19.4s (13 days); FB 123; TikTok 724 | worked | - |
| 2026-11-17 | tinnitus long | `tranquil-zenith-21-breathing-60min` | E13 session queue row 4 (2:1 breathing, path guide); E12 hour-plus ses... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | **YT 536 at 13 days** (41/day, fastest on the channel), CTR 5.72% on 2,010 (11-17 to 11-22), avg 366s, suggested 333 of 463; FB 340 | worked | a named masking noise (white noise) out-draws themed ambiences; 2 of the top 3 sessions are white noise |
| 2026-11-17 | tinnitus short | `tranquil-zenith-21-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 418, 13.2s a view, half-gone 12.9s (13 days); TikTok 729; FB 51 | worked | "Play this white noise just below your tinnitus": a masking instruction on a known noise |
| 2026-11-18 | tinnitus long | `brown-noise-478-breathing-60min` | E25 a named masking noise leads the session (white-noise sessions 47 a... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 62 at 6 days (10.3/day), CTR 5.36% on 560, suggested 28 of 34; FB 183 (E25) | too early | - |
| 2026-11-18 | tinnitus short | `brown-noise-478-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 31, no curve (6 days); TikTok 699 | too early | - |
| 2026-11-19 | crypto long | `squid-game-token` | 'squid game crypto scam': TheClipZone 'Live RUG PULL of $SQUID' Short ... | drawn 32/42, stock 19/42; spotlight, diagram, honeypot, pool, steps, stat, checklist; opener Counter; cover cutout; voice mia | YT 26 at 5 days, avg 39s (13%); **9,241 impressions at 0.01%**, search "how to rug pull", "exit scam"; FB 2 (E26) | too early | a scam story is shown to how-to-scam searchers and not clicked, as Rug pull and Meme coins were; the cover names neither Squid Game nor the $3.4M |
| 2026-11-19 | crypto short | `squid-game-token` | 'squid game crypto scam': TheClipZone 'Live RUG PULL of $SQUID' Short ... | drawn 6/8, stock 3/8; honeypot, spotlight; opener Stamp; cover cutout; voice mia | YT 32, 10.7s a view, half-gone 28.4s, 8% at the last frame (5 days); 4,867 impr. at 0.02%; TikTok 700 | too early | - |
| 2026-11-20 | tinnitus long | `tinnitus-treatments-ranked` | HearingTracker 'Four BEST Tinnitus Treatments' 402k (109x); Doctor Cli... | drawn 39/49, stock 12/49; post, tiers, diagram, grid, callout, spotlight, checklist, steps; opener Split; cover tiers; voice mia | YT 10 at 5 days, avg 103s (30%), 286 impr. at 1.05%, search 6 of 8; **FB 37** (E26) | too early | - |
| 2026-11-20 | tinnitus short | `tinnitus-treatments-ranked` | HearingTracker 'Four BEST Tinnitus Treatments' 402k (109x); Doctor Cli... | drawn 6/9, stock 3/9; tiers; opener Stamp; cover tiers; voice mia | YT 9 at 5 days, no curve; FB 164; TikTok 671 | too early | - |
| 2026-11-20 | tinnitus long | `fan-noise-444-breathing-60min` | E25 a named noise leads the session (white-noise sessions 47 and 7.6 v... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 38 at 4 days (9.5/day), CTR 3.66% on 766, suggested 30 of 31; FB 215 (E25) | too early | - |
| 2026-11-20 | tinnitus short | `fan-noise-444-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 57, 13.1s a view, half-gone 9.9s (4 days); FB 194; TikTok 655 | too early | - |
| 2026-11-21 | crypto long | `optimizely-hack` | The CryptoDad 'Ledger Website Hacked! Is Your Crypto Safe?' 51k in 2 d... | drawn 20/23, stock 1/23; spotlight, grid, diagram, relay, compare, steps, stat, checklist; opener Search; cover beat; voice mia | YT 9 at 3 days, 82 impr. at 2.44%; FB 7 | too early | - |
| 2026-11-21 | crypto short | `optimizely-hack` | The CryptoDad 'Ledger Website Hacked! Is Your Crypto Safe?' 51k in 2 d... | drawn 5/7, stock 2/7; grid, relay; opener Split; cover beat; voice mia | YT 20 at 3 days, no curve; 155 impr. at 0.65%; TikTok 605; FB 1 | too early | - |
| 2026-11-21 | tinnitus long | `pink-noise-box-breathing-60min` | E25 a named noise leads the session (white-noise sessions 47 and 7.6 v... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 18 at 3 days (6.0/day), CTR 3.57% on 112; FB 237 (E25) | too early | - |
| 2026-11-21 | tinnitus short | `pink-noise-box-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 29 at 3 days, no curve; FB 195; TikTok 693 | too early | - |
| 2026-11-23 | tinnitus long | `white-noise-sigh-breathing-60min` | E25 a named noise leads the session (white-noise sessions 47 and 7.6 v... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 41 at 1 day, CTR 5.45% on 312; FB 217 (E25) | too early | - |
| 2026-11-23 | tinnitus short | `white-noise-sigh-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | YT 80 at 1 day; FB 118; TikTok 583 | too early | - |
| 2026-11-25 | oktai long | `why-ai-videos-feel-fake` | no evidence | drawn 57/60, stock 3/60; reel, steps, lesson, logos, diagram, wall, voice, phones, bars, chart; opener -; cover -; voice - | YT 219 at 7 days, avg 1:51 (35.1%), half gone 63s, 18% at the end; **browse 153 of 213**; 12 likes (5.5 per 100); covers his face, "I MADE AI SLOP" | too early | opens on other people's AI videos; -10 at 6s and -12 at 16s, before "I" (14s) and the number (18s); flat from the counted promise on (one video) |
| 2026-11-25 | oktai short | `why-ai-videos-feel-fake` | no evidence | drawn 8/8, stock 0/8; reel, voice, bars; opener -; cover -; voice - | YT 4, TikTok 70 (posted 12-02, last of the six); "I Made Almost 90 AI Videos. This Is How They Sounded." | too early | - |
| 2026-11-26 | oktai short | `why-ai-videos-feel-fake-chapters` (picture) | cut from the long form | chapter picture alone, cut from the long; the long's opener + "I know, because I made almost ninety" + "Mistake N of five" shared by all five, subject at ~9s; published 11-27 (`hbMAfRkgzxI`) | YT 29, 8.6s a view on 21, no curve; search 9 of 21; TikTok 593 | too early | - |
| 2026-11-26 | oktai short | `why-ai-videos-feel-fake-chapters` (music) | cut from the long form | chapter music alone, cut from the long; the long's opener + "I know, because I made almost ninety" + "Mistake N of five" shared by all five, subject at ~9s; published 11-28 (`9sXI28k6-Xo`) | YT 49, **5.1s a view**, half gone 13.1s, opens 115% (replayed), -15 at 5.7s; search 28 of 46 ("ai meme songs"); TikTok 597 | too early | - |
| 2026-11-26 | oktai short | `why-ai-videos-feel-fake-chapters` (first-seconds) | cut from the long form | chapter first-seconds alone, cut from the long; the long's opener + "I know, because I made almost ninety" + "Mistake N of five" shared by all five, subject at ~9s; published 11-29 (`70MA8pQNaKI`) | YT 13, 10.9s a view on 11, no curve; Shorts feed 9 of 11; TikTok 638 | too early | - |
| 2026-11-26 | oktai short | `why-ai-videos-feel-fake-chapters` (template) | cut from the long form | chapter template alone, cut from the long; the long's opener + "I know, because I made almost ninety" + "Mistake N of five" shared by all five, subject at ~9s; published 11-30 (`KySNqIhZbxo`) | YT 36, no data yet; TikTok 630 | too early | - |
| 2026-11-26 | oktai short | `why-ai-videos-feel-fake-chapters` (voice) | cut from the long form | chapter voice alone, cut from the long; the long's opener + "I know, because I made almost ninety" + "Mistake N of five" shared by all five, subject at ~9s; published 12-01 (`KHkZznWgrho`) | YT 49 in 1 day, no data yet; TikTok 209 | too early | - |
| 2026-11-25 | tinnitus long | `green-noise-46-breathing-60min` | a named noise leads (E25: Brown 10.3, Fan 9.5, Pink 6.0, HF white 41 v... | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | - | too early | - |
| 2026-11-25 | tinnitus short | `green-noise-46-breathing-short` | no evidence | drawn 0/1, stock 0/1; -; opener -; cover -; voice - | - | too early | - |
| 2026-11-26 | crypto long | `bitcoin-ponzi` | Austin Talks Money 'Bitcoin: Scam, Ponzi, or Something Bigger?' 4.0x (... | drawn 20/26, stock 7/26; post, grid, behind, stat, ponzi, peers, checklist; opener Search; cover vector; voice mia | - | too early | - |
| 2026-11-26 | crypto short | `bitcoin-ponzi` | Austin Talks Money 'Bitcoin: Scam, Ponzi, or Something Bigger?' 4.0x (... | drawn 5/7, stock 2/7; ponzi; opener Split; cover vector; voice mia | - | too early | - |
| 2026-11-29 | oktai short | `ai-audiobooks-six-steps` | The approved audiobook long form, condensed in the exact sequence requ... | drawn 22/24, stock 2/24; logos, ask, tiles, lesson, reel, book, steps, spotlight; opener -; cover text; voice - | YT private until its scheduled date (`HZKx1jeZhac`, 1:34, uploaded 11-29); not on TikTok | too early | - |
| 2026-11-29 | crypto long | `lost-wallet` | Cyber Scrilla, Do You NEED a Cold Wallet? 327k, 16.3x; related wallet ... | drawn 7/20, stock 3/20; grid; opener Search; cover text; voice mia | YouTube public (EzRXeGDLaJ8); Facebook and Telegram live; site and app synced | too early | - |
| 2026-11-29 | crypto short | `lost-wallet` | Cyber Scrilla, Do You NEED a Cold Wallet? 327k, 16.3x; related wallet ... | drawn 4/6, stock 0/6; steps; opener Search; cover text; voice mia | YouTube public (sTvV-fqaLYg); Instagram and Facebook live; TikTok finished by the editor | too early | - |
| 2026-12-02 | tinnitus long | `crickets-21-breathing-60min` | 'crickets sounds for tinnitus' 2026-12-02: Treble Health 'Tinnitus Rel... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | - | too early | - |
| 2026-12-02 | tinnitus short | `crickets-21-breathing-short` | 'crickets sounds for tinnitus' 2026-12-02: Treble Health 'Tinnitus Rel... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | - | too early | - |
| 2026-11-28 | oktai long | `ai-audiobooks` | no evidence | drawn 67/71, stock 4/71; searchbar, steps, behind, ask, tiles, playtime, shelf, drop, say, lesson, logos, chat, book, distill, checklist, ratio, voice, bars, diff, spotlight, grid; opener -; cover -; voice - | YT 52 at 4 days, avg 1:14 (21.4%), **half gone 20.8s**; search 20 of 45 (3 on "roblox realistic graphics"), suggested 12; 6 likes (11.5 per 100) | too early | opens on the method it is against ("Take a popular book, let AI rewrite it"): -22 at 7s, -13 at 10s, before "I" (13s) - the second OktAI long to lose most before the I (two videos) |
| 2026-11-28 | oktai short | `ai-audiobooks` | no evidence | drawn 9/9, stock 0/9; searchbar, steps, behind, shelf, distill, chat, drop, say; opener -; cover -; voice - | YT 61 in 1 day (fastest OktAI Short), no curve yet; TikTok 217 at 1 day | too early | - |
| 2026-12-03 | oktai long | `clean-storage` | no evidence | drawn 35/38, stock 3/38; scene, steps, ask, tiles, logos, checklist, chat, say, lesson; opens on the viewer's own full disk ("you"), 3:54, memes + a sound on every move; cover his face pointing at a laptop 99% -> 70%, "SAFE TO DELETE?"; voice his; published 12-03 (`hd7833ltgcE`) | - | too early | - |
| 2026-12-03 | oktai short | `clean-storage` | no evidence | drawn 16/16, stock 0/16; scene, steps, ask, tiles, chat, say, lesson; the long's whole opening + one beat per chapter, 1:23; same cover, own 3:4 version for TikTok; voice his; published 12-03 (`pHdrC2dij2Q`) | - | too early | - |
| 2026-12-04 | tinnitus long | `soft-white-noise-66-breathing-60min` | 'soft white noise for tinnitus' 2026-12-04: Let's Find Out '10 Hours o... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | - | too early | - |
| 2026-12-04 | tinnitus short | `soft-white-noise-66-breathing-short` | 'soft white noise for tinnitus' 2026-12-04: Let's Find Out '10 Hours o... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | - | too early | - |
| 2026-12-07 | tinnitus long | `ocean-waves-box-breathing-60min` | 'ocean waves for tinnitus' 2026-12-07: Relaxing White Noise 'Ocean Wav... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | - | too early | - |
| 2026-12-07 | tinnitus short | `ocean-waves-box-breathing-short` | 'ocean waves for tinnitus' 2026-12-07: Nature SFX 'Ocean Waves ... Tin... | drawn 0/1, stock 0/1; -; opener -; cover session; voice - | - | too early | - |
