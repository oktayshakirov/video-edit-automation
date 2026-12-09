"""Claude vs crypto whales vs Bitcoin: a 30-day challenge - OktAI's fourth long form.

**The message**: one good month doesn't make a good trader. Said in the
opening, proved by the whales (a great month, then a coin toss), by Claude
(random bots with its up/down bets beat it) and by the one lazy bet.

**Every number, and where it comes from** (read 2026-12-04):

* The race, the five whales, Claude's decisions and their reasons:
  `~/Coding/wallet-scout/RACE-REPORT.md`, section "With $1,000 each"; the daily
  balances drawn here are `race-daily-1k.csv`; the rules, locked before any
  result, `RACE-RULES.md`.
* The 10,000 random bots: `COINFLIP-RULES.md` (written before the run) and
  the report's "Coin-flip check": 605 beat Claude, 8,430 with its long/short
  choices on random coins, 26.7% ended in profit, the best made +27.2%.
* The spike that closed Claude's three shorts: Hyperliquid 15-minute candles,
  2026-11-23 13:45 to 14:15 UTC (ETH, BTC, ZEC past their stops); `BTC_SPIKE`
  is Bitcoin's hourly price, 2026-11-22 to 11-25.
* Algovibes' test, cited as theirs: "I Followed Hyperliquid's Best Whales for
  4 Months" (YouTube): the 100 best wallets of early 2026 then lost $181M.
* Alpha Arena season 1 (Nof1, Oct 18 to Nov 3, 2025): six AI models, $10,000
  each, only Qwen and DeepSeek ended in profit (gncrypto.news, forklog.com,
  read 2026-12-04; they disagree on Claude's exact loss, so none is said).
* BentoBoi, as theirs (YouTube): Polymarket whales, +$3,112 in 7 days; the next
  test, crypto, -$953 before costs (`eKs5x77twE0`).

**[CHECK]** "To get rich, no. But as a test, yes." is his own answer to give.

"I checked 600 accounts" and "I ran 10,000 bots" stay: he is fine with both
(2026-12-04: "We give real numbers and examples. This is the whole point of the
channel").

**How it is told** (his call, 2026-12-04): as a 30-day challenge, day by day, in
the present, $1,000 each. No line says "simulated"; the asterisk and `SMALL` on
the opening and on every race picture say it is a paper account replayed on past
prices, and so does the description. No line may claim a thing that did not
happen (waiting 30 days, daily check-ins, real trades). Claude wrote the code and
made the 10 decisions; the whales' trades are copied from public data.

**The picture**: the new `race` beat (`beats/plot.py`) tells the month in
stretches, each on the real balances. The Hyperliquid page is a scripted take
- look at it first in Part 2 (a terms pop-up may cover it).

**`visual_check` flags, answered**: the worked example of a bet on down (12 s)
and the skill checklist (9 s) are read step by step; one creator's result is a
single number; the thanks card is the channel's end screen.

**Memes**: his reactions first (`REACTIONS`); where he does not record them,
the library (`~/Movies/OktAI/memes/`): the math lady on "Now 84 out of 100",
the fan on "Then prices came down again".

Run: `PYTHONPATH=. .venv/bin/python projects/oktai-long/claude-vs-whales.py`
"""

import sys
from pathlib import Path

from video_automation.core import logos, music
from video_automation.core import screenplay as sp
from video_automation.core.recorded import Patch, Pause
from video_automation.core.stock import CACHE as STOCK
from video_automation.crypto.shots import Shot
from video_automation.longform import Meta, Section
from video_automation.oktai import build_long, folder, screen, still
from video_automation.oktai.build import FACES
from video_automation.oktai.react import Overlay, Reaction

NAME = "claude-vs-whales"
FORMAT = "story"
# His pick of three is asked for in the handover; this is the working title.
TITLE = "I Gave Claude $1000 to Trade Crypto for 30 Days"
# His title, as he wrote it (2026-12-04). Also his: never "simulated" in a line; the asterisk
# carries it. Only on the opening and the end card (2026-12-07: "no disclaimer on these screens,
# only at the start"; "Paper account. Not financial advice." and nothing more).
SMALL = "* Paper account. Not financial advice."

# --- the real data (race-daily-1k.csv: day 0 = 2026-11-04) -------------------------------

CLAUDE_USD = [1000, 960, 980, 975, 968, 990, 982, 1018, 1020, 1033, 1070, 1158, 1117, 1125,
              1113, 1124, 1125, 1151, 1143, 1131, 1106, 1103, 1095, 1110, 1094, 1091, 1094, 1092,
              1095, 1082, 1080]
WHALES_USD = [1000, 1039, 1015, 1030, 1008, 981, 962, 934, 916, 901, 898, 897, 930, 952,
              966, 956, 962, 937, 960, 976, 954, 952, 951, 951, 961, 965, 968, 994,
              986, 985, 978]
BTC_USD = [1000, 1040, 983, 980, 980, 967, 973, 953, 956, 923, 882, 828, 844, 838,
              839, 814, 801, 761, 778, 791, 791, 773, 781, 782, 774, 767, 775, 770,
              771, 761, 683]
BTC_SPIKE = [60284, 60170, 60011, 59283, 59422, 58937, 59060, 59142, 59345, 59685, 61009, 60960,
             61223, 60775, 60712, 60853, 61054, 60748, 60682, 60695, 60677, 60941, 60895, 60964,
             61237, 61063, 60826, 61132, 61361, 61175, 61750, 61521, 61236, 61710, 61370, 61289,
             61322, 61271, 63477, 63037, 62736, 62009, 61570, 61556, 61310, 61364, 61234, 61440,
             61207, 61518, 60965, 59605, 60385, 60551, 60464, 60380, 60221, 59841, 59970, 59632,
             60209, 59915, 60298, 59939, 59512, 59840, 60107, 59931, 59702, 59694, 59925, 60008]
# The 29 wallets that passed the rules (`wallet-scout/data/race/whales.json`), their real
# endings, in that file's order (2026-12-07: "a truncated wallet ending under each whale").
WALLETS = ["de92", "3725", "51ed", "0cc9", "a2d9", "4ce9", "d4ea", "ab6d", "3b38", "a264",
           "0ab1", "d5ff", "c936", "0ab7", "d43b", "11dd", "f02d", "f52d", "6ed0", "382c",
           "3460", "d064", "eb65", "0e49", "6165", "3002", "26de", "af9c", "9352"]

# --- pictures ---------------------------------------------------------------------

CLAUDE = logos.path("claude")
MEMOJI = Path(__file__).resolve().parents[2] / "assets/brand/oktai/oktay-badge.png"
MEMES = folder(NAME).parent / "memes"
# His pictures and Pexels photos, out of the repo (`~/Movies/OktAI/art/README.md`).
ART = folder(NAME).parent / "art"
WHALE_ART = ART / "whale.png"      # its canvas is the body's width: the same `w` as the coin
COIN_ART = ART / "bitcoin-coin.png"
WHALE, COIN = "🐋", "🪙"
GREEN, RED, INK, DARK, MUTED = (74, 200, 120), (235, 64, 52), (255, 255, 255), (12, 12, 16), (170, 170, 182)
# Bitcoin's line orange (2026-12-07); Claude keeps its own colour.
RUNNERS = [("Claude", CLAUDE_USD, str(CLAUDE), (217, 119, 87)),
           ("Whales", WHALES_USD, str(WHALE_ART), (96, 165, 250)),
           ("Bitcoin", BTC_USD, str(COIN_ART), (247, 147, 26))]

V = STOCK / "videos"
WIKI = Path.home() / "Coding/crypto-wiki/public/images/posts"
CANDLES = V / "trading-candlestick-chart-monitor/38471109.mp4"
CRASH = V / "stock-market-crash-screen-red/39558578.mp4"
FLIP = V / "coin-flip-slow-motion/18977071.mp4"
# The title at the bottom, the day on the top right corner (2026-12-07); the last week's card
# is Pexels' bronze "THE END", "Continue?" the smiling boy (the thoughtful cut-out had a fringe).
# His whale in the coins for the whales (2026-12-08), the market screen for "Continue?".
CHAPTERS = [(CANDLES, "The rules"), (ART / "whale-coins.jpg", "The whales"),
            (WIKI / "man-trading-chart.jpg", "Week 1"), (CANDLES, "Week 2"),
            (WIKI / "bitcoin-neon.jpg", "Week 3"), (ART / "the-end-bronze.jpg", "Week 4"),
            (FLIP, "Skill or luck?"), (ART / "crypto-market-screen.jpg", "Continue?")]
DAYS = ["Day 0", "Day 0", "Day 1", "Day 8", "Day 15", "Day 30", None, None]

STONKS = MEMES / "stonks.gif"                  # his, 2026-12-07
ROBOTS = MEMES / "robots-isometric.gif"
HOMER = MEMES / "homer-hiding-bush.gif"
PENGUIN = MEMES / "dumping-stock-penguin.gif"
NOT_STONKS = MEMES / "not-stonks.gif"
DOG = MEMES / "dog-smile.gif"
GIRL = MEMES / "confused-little-girl.gif"
RAIN = MEMES / "make-it-rain.gif"              # his, 2026-12-08, 5.67 s
RAIN_DUR = 5.67
# Shown a second shorter than the file (2026-12-09), the song from "Right?" on.
RAIN_SHOW = RAIN_DUR - 1.5   # 1.5 s shorter than the GIF (2026-12-09: half a second off again)
RAIN_LEAD = 1.3        # s of money_2 before the GIF: it starts just after "Right?"
# Into a chapter that turns: the riser the crypto and tinnitus chapters play (2026-12-09: "the
# dramatic violin is not the correct sfx, my mistake. I meant the one we usually use for
# transition before new section in tinnitus and crypto"). Its anchor is its hard stop, on
# the cut.
RISER = "chapter_riser"


def chapter_window(i: int, sfx=()) -> Shot:
    return Shot(graphic="reel", payload=(CHAPTERS, "", True, False, [i],
                                         {"open": 0.78, "days": DAYS, "card": 0.54, "dive": 0.6}),
                sfx=sfx)


def head(text, note=None, **kw):
    return Shot(graphic="chapter", payload=(text, None, "headline", None, note), **kw)


def scene(layers, captions, title="", **kw):
    return Shot(graphic="scene", payload=(layers, title, captions), **kw)


def race(*stops, since=0, lead="", title="30-DAY CHALLENGE", points=(), **kw):
    """`points`: [(caption, secs, runner)] - the finger on whoever is named (2026-12-09)."""
    return Shot(graphic="race", payload=(RUNNERS, list(stops), title, since, lead, "",
                                         list(points)), **kw)


def learned(text, note="", label="WHAT I LEARNED", emblem="chart"):
    return Shot(graphic="lesson", payload=("learned", text, note, None, None, label),
                emblem=emblem)


def cards(rows, captions, title="", w=.22, h=.60, y=.55, extra=()):
    """A row of cards: (number, icon, title, sub, at, lit-at or None[, more keys]); `extra`
    layers drawn first."""
    n = len(rows)
    out = list(extra)
    for k, (num, icon, name, sub, at, lit, *more) in enumerate(rows):
        x = .5 + (k - (n - 1) / 2) * (w + .03)
        out.append({"kind": "card", "number": num, "icon": icon, "title": name, "sub": sub,
                    "x": x, "y": y, "w": w, "h": h, "at": at, "sound": "pop_oktai",
                    # A Short: a column under the title (2026-12-09, part 1 had the first
                    # card over "$3,000 IN TOTAL").
                    "v": {"x": .5, "y": .31 + k * .215, "w": .62, "h": .20, "num_size": 86},
                    **({"highlight": lit} if lit else {}), **(more[0] if more else {})})
    return scene(out, captions, title)


def money(x, y, at, v, sound="money", until=None):
    """A green $1,000 counting up under its account, the money sound with it; `until`: the
    count ends on that word."""
    return {"kind": "text", "text": "$1,000", "count": (0, 1000, 0.55, "${:,.0f}"),
            "color": GREEN, "size": 96, "x": x, "y": y, "at": at, "enter": "rise",
            **({"count_until": until} if until else {}),
            **({"sound": sound} if sound else {}), "v": v}


# "I gave Claude 1,000 dollars, and let it trade crypto for 30 days": each on its word
# (2026-12-07) - Claude, the $1,000 with the Apple Pay sound, stonks, then the days. The
# days badge between the price and the GIF, counting 1 to 30 under the clock, and the
# screen held 1.5 s longer to see it all (2026-12-08). The small print smaller and dim.
OPENER = scene([
    {"kind": "sound", "sound": "intro", "at": 0.0},
    {"kind": "image", "src": CLAUDE, "w": .12, "x": .28, "y": .27, "radius": 0,
     "at": ("e", 0, -0.30), "bob": 6, "sound": "pop_oktai", "v": {"x": .5, "w": .26, "y": .13}},
    {"kind": "text", "text": "$1,000*", "size": 180, "x": .28, "y": .53, "at": ("r", 1),
     "sound": "apple_pay", "v": {"x": .5, "size": 150, "y": .245}},
    {"kind": "text", "text": SMALL, "size": 24, "font": "heavy", "color": (185, 185, 195),
     "alpha": .6, "x": .28, "y": .68, "at": ("r", 1, .3), "enter": "fade", "shadow": False,
     "v": {"x": .5, "y": .305, "size": 26, "max_w": .92}},
    {"kind": "gif", "src": STONKS, "w": .34, "x": .68, "y": .40, "border": 5,
     "at": ("r", 2, .15), "sound": "pop_oktai", "v": {"x": .5, "w": .62, "y": .555}},
    # Half a second shorter, with the ticking (2026-12-09).
    {"kind": "pill", "text": "30 days 📅", "count": (1, 30, 1.4, "{} day{s} 📅"), "size": 58,
     "x": .5, "y": .775, "rot": -3, "at": ("e", 3, -0.55), "sound": "clock_long",
     "sound_until": ("end", 0.0), "v": {"x": .5, "y": .37, "size": 52}},
], 4)

# The three accounts, each on its word; a green $1,000 under each with the money sound
# (2026-12-07). The whale and the coin are his vectors, the whale's body the coin's size.
# The icon and its money land together on the name, the money sound with them (2026-12-08).
# Now on "Another 1,000" / "And the last 1,000": the icon, its line and the money sound, the
# count running until "crypto whales" / "and does nothing" (2026-12-09).
THE_THREE = scene([
    {"kind": "image", "src": CLAUDE, "w": .13, "x": .20, "y": .36, "radius": 0, "at": 0.0,
     "enter": "none", "bob": 5, "v": {"x": .27, "y": .20, "w": .24}},
    money(.20, .62, 0.0, {"x": .68, "y": .19, "size": 84}, sound=None),
    {"kind": "text", "text": "Claude trades", "size": 40, "font": "heavy", "color": MUTED,
     "x": .20, "y": .73, "at": 0.0, "enter": "none", "shadow": False,
     "v": {"x": .68, "y": .245, "size": 38}},
    money(.50, .62, ("r", 0, .1), {"x": .68, "y": .41, "size": 84}, until=("e", 1)),
    {"kind": "image", "src": WHALE_ART, "w": .15, "x": .50, "y": .34, "radius": 0,
     "at": ("r", 0, .1), "enter": "drop", "bob": 5, "shadow": True,
     "v": {"x": .27, "y": .41, "w": .27}},
    {"kind": "text", "text": "5 whales, copied", "size": 40, "font": "heavy", "color": MUTED,
     "x": .50, "y": .73, "at": ("r", 0, .25), "enter": "fade", "shadow": False,
     "v": {"x": .68, "y": .465, "size": 38}},
    money(.80, .62, ("r", 2, .1), {"x": .68, "y": .63, "size": 84}, until=("e", 4)),
    {"kind": "image", "src": COIN_ART, "w": .15, "x": .80, "y": .36, "radius": 0,
     "at": ("r", 2, .1), "enter": "drop", "bob": 5,
     "v": {"x": .27, "y": .63, "w": .27}},
    {"kind": "text", "text": "Bitcoin, untouched", "size": 40, "font": "heavy", "color": MUTED,
     "x": .80, "y": .73, "at": ("r", 2, .25), "enter": "fade", "shadow": False,
     "v": {"x": .68, "y": .685, "size": 38}},
], 5)

# What Claude saw: the name, the date and the price struck out; Homer hides under them
# until "Coin A" (2026-12-07).
HIDDEN = scene([
    {"kind": "gif", "src": HOMER, "w": .26, "x": .5, "y": .64, "border": 5, "at": ("r", 0, .2),
     "until": ("r", 2, -0.05), "exit": "fade", "sound": "pop_oktai",
     "v": {"w": .62, "y": .56}},
    {"kind": "pill", "text": "Ethereum", "size": 60, "x": .22, "y": .30, "rot": -5,
     "at": ("r", 0), "strike": ("r", 1), "sound": "pop_oktai", "v": {"x": .34, "y": .18}},
    {"kind": "pill", "text": "November 10", "size": 60, "x": .50, "y": .24, "rot": 3,
     "at": ("r", 0, .25), "strike": ("r", 1, .35), "sound": "pop_oktai",
     "v": {"x": .64, "y": .27}},
    {"kind": "pill", "text": "Real price", "size": 60, "x": .78, "y": .31, "rot": -3,
     "at": ("r", 0, .5), "strike": ("r", 1, .7), "sound": "pop_oktai", "v": {"x": .36, "y": .36}},
    {"kind": "text", "text": "Coin A", "size": 130, "y": .60, "at": ("r", 2), "enter": "rise",
     "v": {"size": 120, "y": .52}},
    # "Last week: up?" in green, then "down?" in red (2026-12-08).
    {"kind": "pill", "text": "Last week: up? 📈", "size": 46, "x": .5, "y": .76, "rot": -2,
     "bg": GREEN, "fg": DARK, "at": ("r", 3), "until": ("r", 3, .9), "exit": "cut",
     "sound": "pop", "v": {"y": .62}},
    {"kind": "pill", "text": "Last week: down? 📉", "size": 46, "x": .5, "y": .76, "rot": 2,
     "bg": RED, "fg": INK, "at": ("r", 3, .9), "enter": "stamp", "sound": "pop",
     "v": {"y": .62}},
], 4)

UP_DOWN = scene([
    # The clock again, under "every three days" (2026-12-07).
    {"kind": "sound", "sound": "clock_long", "at": ("r", 0, .1), "sound_until": ("r", 1, -.1)},
    {"kind": "pill", "text": "A new decision every 3 days 📅", "size": 54, "x": .5, "y": .22,
     "at": ("r", 0), "sound": "pop", "v": {"size": 44}},
    {"kind": "emoji", "char": "📈", "size": 260, "x": .33, "y": .52, "at": ("r", 1),
     "sound": "pop_oktai", "v": {"x": .28, "y": .42}},
    {"kind": "emoji", "char": "📉", "size": 260, "x": .67, "y": .52, "at": ("r", 2),
     "sound": "pop_oktai", "v": {"x": .72, "y": .42}},
    {"kind": "pill", "text": "Bet on up", "size": 50, "x": .33, "y": .74, "rot": -3,
     "at": ("r", 1, .3), "v": {"x": .28, "y": .56}},
    {"kind": "pill", "text": "Bet on down", "size": 50, "x": .67, "y": .74, "rot": 3,
     "at": ("r", 2, .3), "v": {"x": .72, "y": .56}},
], 3)

# Hyperliquid's "Announcements" panel hidden before filming (2026-12-09: "replace the screenshot of
# the website without the announcments pop up"): its class names are generated, so it is found by
# its heading - the fixed box round it - and kept hidden if the page draws it again.
HIDE_ANNOUNCEMENTS = """(() => {
  const sweep = () => {
    for (const el of document.querySelectorAll('div')) {
      if (el.childElementCount || el.textContent.trim() !== 'Announcements') continue;
      let box = el;
      while (box && getComputedStyle(box).position !== 'fixed') box = box.parentElement;
      if (box) box.style.setProperty('display', 'none', 'important');
    }
  };
  sweep();
  new MutationObserver(sweep).observe(document.body, {childList: true, subtree: true});
})()"""
LEADERS = sp.Browser("https://app.hyperliquid.xyz/leaderboard", [sp.glide(500, 5.0)], tail=6.0,
                     before=[sp.wait(2.5), sp.js(HIDE_ANNOUNCEMENTS)])

# The five whales' month before the race (RACE-REPORT.md): profits, so green, a whale before
# each (2026-12-07).
BEFORE = Shot(graphic="bars", payload=([("Whale 1", 1.0, "+100%"), ("Whale 2", .51, "+51%"),
                                        ("Whale 3", .51, "+51%"), ("Whale 4", .44, "+44%"),
                                        ("Whale 5", .40, "+40%")], "THE MONTH BEFORE",
                                       {"color": GREEN, "icon": WHALE,
                                        # On "between 40 and 100": a finger beside the +40%
                                        # climbs to the +100%, clear of the bars and digits
                                        # (2026-12-08).
                                        "pointer": {"from": 4, "to": 0, "at": (1, 0.72),
                                                    "wait": 0.12, "dur": 0.55}}))
BEFORE.together = True

PICKED = scene([
    *[L for k in range(29) for L in (
        {"kind": "emoji", "char": WHALE, "size": 84, "animate": False,
         "x": .10 + .089 * (k % 10), "y": .30 + .17 * (k // 10), "at": ("r", 0, k * .03),
         "v": {"x": .10 + .089 * (k % 10), "y": .22 + .075 * (k // 10), "size": 72}},
        {"kind": "text", "text": f"0x…{WALLETS[k]}", "size": 24, "font": "heavy",
         "color": MUTED, "shadow": False, "enter": "fade",
         "x": .10 + .089 * (k % 10), "y": .368 + .17 * (k // 10), "at": ("r", 0, .15 + k * .03),
         "v": {"x": .10 + .089 * (k % 10), "y": .255 + .075 * (k // 10), "size": 17}})],
    # Smaller and higher, clear of the captions and the whales (2026-12-08).
    {"kind": "badge", "text": "29 of 600", "size": 58, "x": .5, "y": .795, "rot": -3,
     "enter": "stamp", "at": ("r", 1), "sound": "pop_oktai", "v": {"y": .52}},
], 2, "PASSED THE RULES")

# The idea, as three big cards and the catch stamped on the last (2026-12-07: "a better screen
# with bigger cards, be creative"). In a Short the cards sit lower, clear of the title (2026-12-09).
COPY = scene([
    {"kind": "card", "number": "1", "icon": "🏆", "title": "Find the best", "sub": "the top whales",
     "x": .19, "y": .56, "w": .27, "h": .64, "at": ("r", 1), "sound": "pop_oktai",
     "title_size": 54, "sub_size": 34, "v": {"x": .5, "y": .30, "w": .80, "h": .19, "num_size": 80, "title_size": 50, "sub_size": 32}},
    {"kind": "card", "number": "2", "icon": "📋", "title": "Copy every trade",
     "sub": "the same coins, the same bets", "x": .50, "y": .56, "w": .27, "h": .64,
     "at": ("r", 2), "sound": "pop_oktai", "title_size": 54, "sub_size": 34,
     "v": {"x": .5, "y": .53, "w": .80, "h": .19, "num_size": 80, "title_size": 50, "sub_size": 32}},
    {"kind": "card", "number": "3", "icon": "🤑", "title": "Same money", "sub": "in theory",
     "x": .81, "y": .56, "w": .27, "h": .64, "at": ("r", 3), "sound": "pop_oktai",
     "highlight": ("r", 3, .3), "title_size": 54, "sub_size": 34,
     "v": {"x": .5, "y": .76, "w": .80, "h": .19, "num_size": 80, "title_size": 50, "sub_size": 32}},
    # The arrows after the cards, so a card never covers one; in 9:16 more room between the
    # cards (2026-12-09, part 3: "the arrows stay under the new card and are partly hidden").
    {"kind": "arrow", "size": 70, "rot": 90, "x": .345, "y": .56, "at": ("r", 2, -.1),
     "v": {"rot": 0, "x": .5, "y": .415}},
    {"kind": "arrow", "size": 70, "rot": 90, "x": .655, "y": .56, "at": ("r", 3, -.1),
     "v": {"rot": 0, "x": .5, "y": .645}},
    {"kind": "badge", "text": "Right?", "size": 60, "x": .90, "y": .26, "rot": 8,
     "enter": "stamp", "at": ("e", 3, .05), "sound": "pop_oktai", "wobble": 3,
     "v": {"x": .78, "y": .685}},
], 4, "THE IDEA")


def says(text, captions, at=("r", 0), extra=(), gif=None):
    """Claude's own log, in a bubble - its words, cut, never rewritten. `gif`: a meme beside
    it, Claude and its bubble moved left to make room (2026-12-07: the penguin)."""
    cx = .17 if gif else .30
    return scene([
        {"kind": "image", "src": CLAUDE, "w": .12, "x": cx, "y": .72, "radius": 0,
         "at": 0.0, "bob": 6, "shadow": True, "sound": "pop_oktai",
         "v": {"x": .28, "w": .24, "y": .64}},
        # In 9:16 the tail lands above the icon, not on it (2026-12-07, the Short: "the Claude
        # icon and the speech bubble overlap").
        {"kind": "bubble", "type": True, "bg": (255, 219, 112), "tip": (cx + .03, .58),
         "max_w": .46 if gif else .52, "size": 50, "text": text, "at": at,
         "sound": "message_sent", "v": {"tip": (.30, .53), "max_w": .68, "size": 46}},
        *([{"kind": "gif", "src": gif[0], "w": .24, "x": .82, "y": .46, "border": 5,
            "at": gif[1], "sound": "pop_oktai", "v": {"x": .74, "y": .70, "w": .40}}]
          if gif else []),
        *extra,
    ], captions, "FROM CLAUDE'S LOG")


# "Claude sees that almost everything is falling" - the penguin dumping its stock.
FALLING = says("Everything is falling together now ... so I drop the long and go fully short.", 2,
               at=("r", 0, .3), gif=(PENGUIN, ("r", 0)))
PANIC = says("That looked like a panic low ... I take most of the profit.", 3, at=("r", 1), extra=[
    # The money sound on "profit" (2026-12-07), and the profit with it right of Claude
    # (2026-12-09): the account stood at $1,117 that day (race-daily-1k.csv, day 12).
    {"kind": "sound", "sound": "money", "at": ("e", 0, -0.35)},
    {"kind": "text", "text": "+$117", "size": 120, "color": GREEN, "x": .52, "y": .70,
     "at": ("e", 0, -0.35), "enter": "stamp", "sub": "profit", "sub_size": 40,
     "v": {"x": .66, "y": .63, "size": 100}},
    {"kind": "badge", "text": "Wrong", "size": 64, "x": .76, "y": .74, "rot": -6,
     "enter": "stamp", "at": ("r", 2), "sound": "windows_error", "v": {"x": .70, "y": .80}}])
# The days under it, and the half hour in red with the finger on it (2026-12-09: "on the bottom of
# the chart add time stamps maybe and mark the half hour time bracket we are talking about in
# red"). BTC_SPIKE[i] is the close of the 15-minute candle that opens at hour i of 2026-11-22
# (`c_BTC_15m_*.json`), so 13:45 to 14:15 on 11-23 is i = 37.5 to 38.0; 11-22 is day 18 of the
# race. The marker's note now lands on "and all three bets are closed".
SPIKE = Shot(graphic="chart", payload=(BTC_SPIKE, "BITCOIN, 3 DAYS", 38, "All 3 bets closed",
                                       {"ticks": [(0, "Day 18"), (23.75, "Day 19"),
                                                  (47.75, "Day 20"), (71, "Day 21")],
                                        "band": (37.5, 38.0, "13:45-14:15", 1),
                                        "marker_at": 2}))

# Its worst half hour: the loss in red, Claude beside it, not stonks (2026-12-07).
WORST = scene([
    {"kind": "image", "src": CLAUDE, "w": .12, "x": .20, "y": .46, "radius": 0, "at": 0.0,
     "bob": 5, "sound": "pop_oktai", "v": {"x": .5, "y": .18, "w": .26}},
    {"kind": "gif", "src": NOT_STONKS, "w": .24, "x": .80, "y": .46, "border": 5,
     "at": ("r", 0, .4), "sound": "pop_oktai", "v": {"x": .5, "y": .66, "w": .62}},
    {"kind": "text", "text": "-$38", "size": 230, "color": RED, "x": .50, "y": .44,
     "at": ("e", 1, -0.75), "enter": "stamp", "sound": "windows_error",
     "sub": "in half an hour, day 12", "sub_size": 44, "v": {"y": .38, "size": 190}},
], 2)

# "So Claude won": the winner on its podium - confetti, Claude, its name, the +8% in green
# (2026-12-07: "confetti on the reveal; the Claude icon and name on top; winner").
WINNER = scene([
    {"kind": "confetti", "at": ("r", 0), "n": 170, "life": 3.4},
    {"kind": "image", "src": CLAUDE, "w": .13, "x": .5, "y": .25, "radius": 0, "at": ("r", 0),
     "bob": 5, "sound": "success", "v": {"w": .30, "y": .22}},
    {"kind": "text", "text": "Claude", "size": 96, "y": .44, "at": ("r", 0, .1), "enter": "rise",
     "v": {"y": .35, "size": 100}},
    {"kind": "badge", "text": "Winner 🏆", "size": 84, "x": .5, "y": .60, "rot": -4,
     "enter": "stamp", "at": ("r", 0, .35), "bg": (255, 196, 0), "fg": DARK,
     "sound": "pop_oktai", "v": {"y": .46}},
    {"kind": "pill", "text": "+8% in 30 days", "size": 60, "x": .5, "y": .77, "rot": 3,
     "bg": GREEN, "fg": DARK, "at": ("r", 1), "sound": "money", "v": {"y": .57}},
], 3)

# The five whales, copied: each floats at what it made (RACE-REPORT.md); gains green, losses
# red, nothing white (2026-12-07).
def _after_v(pct):
    # A Short's own scale: the +42% whale clear of the title, the -39% above the platform's
    # caption area (2026-12-09, the whales Short had the top whale on "THE SAME 5 WHALES").
    return .50 - pct * .0055


AFTER = scene([
    *[L for k, (pct, before) in enumerate(((42, 100), (0, 51), (-30, 51), (16, 44), (-39, 40)))
      for x, y, yv in [(.14 + .18 * k, .47 - pct * .0062, _after_v(pct))] for L in (
          {"kind": "image", "src": WHALE_ART, "w": .085, "x": x, "y": y, "radius": 0,
           "enter": "drop", "at": ("r", 0, .15 * k), "sound": "pop_oktai",
           "v": {"x": .12 + .19 * k, "w": .15, "y": yv}},
          {"kind": "pill", "text": f"{pct:+d}%" if pct else "0%", "size": 46, "x": x,
           "y": y + .11, "at": ("r", {0: 1, 4: 2}.get(k, 0), .2), "sound": "pop",
           "bg": GREEN if pct > 0 else RED if pct < 0 else INK,
           "fg": INK if pct < 0 else DARK,
           "v": {"x": .12 + .19 * k, "size": 34, "y": yv + .06}})],
    # The finger on the +42% whale, then the -39% (2026-12-09).
    {"kind": "pointer", "targets": [(("r", 1, .35), .197, .58 - 42 * .0062),
                                    (("r", 2, .35), .917, .58 + 39 * .0062)],
     # A Short: 👆 under each pill - the -39% sits at the frame's right edge.
     "v": {"char": "👆", "size": 58,
           "targets": [(("r", 1, .35), .12, _after_v(42) + .085),
                       (("r", 2, .35), .88, _after_v(-39) + .085)]}},
], 3, "THE SAME 5 WHALES, 30 DAYS LATER", sfx=((0.0, RISER),))
# The people big over the whole frame, the title above them (2026-12-08).
OF_29 = Shot(graphic="ratio", payload=([("Only 13 of 29 made money", 13,
                                         "every whale on my list, copied for 30 days", "right")],
                                       "EVERY WHALE ON MY LIST", 29, 10))
LUCKY_DIP = Shot(graphic="tiles", payload=([("5", "random whales", "🎲"),
                                            ("-27%", "a bad pick", "😬", "loss"),
                                            ("+23%", "a lucky pick", "😎", "gain")], "SAME LIST"))
# Their channel, then the loss (2026-12-07: "a screenshot of the channel instead of the icon").
# He asked for the 181 million in green; it is a loss, so it is red, like every other loss -
# asked in the handover.
# Centred first, lifted as the loss lands (2026-12-08: "its too high, when the price comes
# lift it with animation up").
ALGO = scene([
    {"kind": "image", "src": ART / "algovibes-channel-header.png", "w": .64, "x": .5, "y": .52,
     "border": 5, "radius": 14, "at": ("r", 0, .2), "sound": "pop_oktai",
     "move": (("r", 2, .8), 0.45), "to": {"y": .37},
     "v": {"w": .92, "y": .45, "to": {"y": .30}}},
    {"kind": "text", "text": "-$181M", "size": 150, "color": RED, "y": .73,
     "at": ("r", 2, .95), "enter": "stamp", "sound": "windows_error",
     "sub": "lost by the 100 best wallets", "sub_size": 42, "v": {"y": .55, "size": 140}},
], 3, "A TEST BY ALGOVIBES, ON YOUTUBE")

# The pills off the captions (2026-12-07: "move 'which coin' so it doesn't overlap").
GUESSERS = scene([
    *[{"kind": "emoji", "char": "🤖", "size": 110, "animate": False,
       "x": .14 + .12 * (k % 7), "y": .24 + .17 * (k // 7), "enter": "drop",
       "at": ("r", 0, .2 + k * .06), "v": {"x": .17 + .165 * (k % 5), "y": .18 + .10 * (k // 5)}}
      for k in range(14)],
    {"kind": "badge", "text": "10,000 random bots", "size": 64, "x": .5, "y": .58, "rot": -3,
     "enter": "stamp", "at": ("r", 1), "sound": "pop_oktai", "v": {"y": .52}},
    {"kind": "pill", "text": "Which coin? 🎲", "size": 48, "x": .32, "y": .74, "rot": 3,
     "at": ("r", 2), "sound": "pop", "v": {"x": .5, "y": .60}},
    {"kind": "pill", "text": "Up or down? 🎲", "size": 48, "x": .68, "y": .74, "rot": -3,
     "at": ("r", 3), "sound": "pop", "v": {"x": .5, "y": .66}},
], 4)


def bots(lit: int, at, number: str, color, sub="beat Claude", pills=(), seed=7) -> list:
    """100 robots, the `lit` that beat Claude lighting up one by one from `at`, then the
    count (2026-12-08: "the current progress bar is too small and boring" - a new screen,
    used for every robot count after it)."""
    import random
    order = list(range(100))
    random.Random(seed).shuffle(order)
    on = set(order[:lit])
    step = min(0.08, 1.1 / max(1, lit))
    out = []
    for k in range(100):
        c, r = k % 20, k // 20
        x, y = .075 + .0447 * c, .25 + .085 * r
        vx, vy = .095 + .09 * (k % 10), .25 + .043 * (k // 10)
        out.append({"kind": "emoji", "char": "🤖", "size": 64, "animate": False, "alpha": .28,
                    "x": x, "y": y, "at": 0.0, "enter": "fade",
                    "v": {"x": vx, "y": vy, "size": 62}})
    for n, k in enumerate(sorted(on, key=order.index)):
        c, r = k % 20, k // 20
        x, y = .075 + .0447 * c, .25 + .085 * r
        vx, vy = .095 + .09 * (k % 10), .25 + .043 * (k // 10)
        t = (at[0], at[1], at[2] + n * step) if isinstance(at, tuple) else at + n * step
        out.append({"kind": "emoji", "char": "🤖", "size": 72, "animate": False,
                    "x": x, "y": y, "at": t, "enter": "pop",
                    **({"sound": "pop_oktai"} if lit <= 12 else
                       {"sound": "pop_oktai"} if n % 12 == 0 else {}),
                    "v": {"x": vx, "y": vy, "size": 70}})
    last = (at[0], at[1], at[2] + lit * step + .15) if isinstance(at, tuple) else at + lit * step + .15
    out.append({"kind": "text", "text": number, "size": 150, "color": color, "y": .70,
                "at": last, "enter": "stamp", "sound": "money" if color == GREEN else "windows_error",
                "sub": sub, "sub_size": 44, "v": {"y": .73, "size": 140}})
    return out + list(pills)


# "Only 6 out of 100 beat Claude": six bots light up, the count green - Claude looks good.
BEAT_1 = scene(bots(6, ("r", 0, .2), "6 of 100", GREEN), 1, "10,000 RANDOM BOTS")
# The new bots bet like Claude, on random coins; then 84 of 100 light up, the count red.
BEAT_2 = scene(bots(84, ("r", 2, 0.0), "84 of 100", RED, seed=11, pills=[
    {"kind": "pill", "text": "Up or down, like Claude 📉", "size": 46, "x": .30, "y": .12,
     "rot": -2, "at": ("r", 0, .3), "sound": "pop", "v": {"x": .5, "y": .145}},
    {"kind": "pill", "text": "Random coins 🎲", "size": 46, "x": .70, "y": .12, "rot": 2,
     "at": ("r", 1), "sound": "pop", "v": {"x": .5, "y": .195}}]), 3, "")
# "More than one in four made money": the same 100 bots, 27 lit, the count green.
KNEW_NOTHING = scene(bots(27, ("r", 1, .1), "27 of 100", GREEN, sub="made money", seed=5), 3,
                     "10,000 RANDOM BOTS")
VERDICT = Shot(graphic="checklist", payload=([("Picking coins", False),
                                              ("Betting that prices fall", True)],
                                             "WHAT CLAUDE DID WELL", True, False))
LAZY = cards([("+8.0%", "🤖", "10 decisions", "Claude", ("r", 0, -.2), None,
               {"num_color": GREEN}),
              ("+8.1%", "🛋️", "1 lazy bet", "prices fall, never changed", ("r", 0, .5), ("r", 1),
               {"num_color": GREEN})],
             2, w=.30)
DICE = Shot(graphic="ask", payload=("🎲", "Skill or luck?"))


# Alpha Arena season 1, real money: Qwen and DeepSeek up, the other four down. $10,000 under
# each; a loser's goes red as its name is struck, the two winners' green (2026-12-07).
def _arena() -> Shot:
    # Its own page while it is named, before the six land (2026-12-09: "in the empty screen gap
    # add screenshot to the mentioned alpha arena"): alphaarena.ai, 2026-12-09.
    out = [{"kind": "image", "src": ART / "alpha-arena.png", "w": .64, "x": .5, "y": .53,
            "border": 5, "radius": 14, "at": ("r", 0, .2), "until": ("r", 1, -0.05),
            "exit": "fade", "sound": "pop_oktai", "v": {"w": .92, "y": .42}}]
    for k, (n, x, y) in enumerate((("Qwen", .22, .34), ("DeepSeek", .50, .34),
                                   ("ChatGPT", .78, .34), ("Gemini", .22, .58),
                                   ("Grok", .50, .58), ("Claude", .78, .58))):
        at = ("r", 1, k * .12)
        hit = (("r", 2, .1) if k < 2 else ("r", 3, .2) if k == 5 else ("r", 2, (k - 2) * .15))
        vx, vy = (.30, .70)[k % 2], .24 + .12 * (k // 2)
        out.append({"kind": "pill", "text": n, "size": 54, "x": x, "y": y, "at": at,
                    "sound": "pop_oktai", "v": {"x": vx, "y": vy, "size": 46},
                    **({} if k < 2 else {"strike": hit})})
        for col, a, u in ((INK, at, hit), (GREEN if k < 2 else RED, hit, None)):
            out.append({"kind": "text", "text": "$10,000", "size": 44, "font": "heavy",
                        "color": col, "x": x, "y": y + .085, "shadow": False,
                        "at": a if col == INK else hit, "enter": "fade" if col == INK else "none",
                        **({"until": u, "exit": "cut"} if u else {}),
                        "v": {"x": vx, "y": vy + .045, "size": 32}})
    return scene(out, 4, "ALPHA ARENA, 2025")


ARENA = _arena()


def question(lit: int, captions: int, fresh: bool = True) -> Shot:
    """The three questions, number `lit` lit. Not `fresh`: the cards are already up from the
    question before, and only the light moves on (2026-12-07: "don't redo the screen")."""
    rows = []
    for k, (n, icon, name) in enumerate(((1, "👥", "Others too?"), (2, "⚖️", "Compared to what?"),
                                         (3, "📅", "Only one good run?"))):
        more = {} if fresh else {"enter": "none", "sound": None}
        if not fresh and k == lit - 1:
            more |= {"highlight": 0.0, "unlit": ("r", 0, .25)}
        rows.append((n, icon, name, "", ("r", 0, k * .12) if fresh else 0.0,
                     ("r", 0, .5) if (k == lit and fresh) else ("r", 0, .25) if k == lit else None,
                     more))
    return cards(rows, captions, "THREE QUESTIONS")


# Any guessing bot could post its month: the robot and its bubble on the left, Dafoe on the
# right, no overlay; "...of a trader myself" just after the GIF is up (2026-12-08). It holds
# through "So is it worth doing?" with the camera over it.
WINNERS = scene([
    # Further left, clear of the GIF (2026-12-09).
    {"kind": "emoji", "char": "🤖", "size": 300, "x": .16, "y": .66, "at": 0.0,
     "animate": False, "v": {"x": .5, "y": .76, "size": 250}},
    {"kind": "bubble", "tip": (.13, .44), "max_w": .32, "size": 48, "type": True,
     "text": "How I made 27% in 30 days", "at": ("r", 0, .3), "sound": "message_sent",
     "v": {"tip": (.42, .63), "max_w": .70, "size": 46}},
    {"kind": "gif", "src": MEMES / "scientist-myself-dafoe.gif", "w": .40, "x": .68, "y": .42,
     "border": 6, "at": ("r", 0, 1.1), "sound": "pop_oktai",
     "v": {"x": .5, "y": .22, "w": .88}},
    {"kind": "pill", "text": "...of a trader myself 📈", "size": 52, "x": .66, "y": .74,
     "rot": -3, "at": ("r", 0, 1.5), "sound": "pop", "v": {"x": .5, "y": .40}},
], 2)

# --- the memes (2026-12-06, re-cut 2026-12-07) --------------------------------------------
# His reaction take (`REACTIONS`; seconds in recording.mp4, found on frame sheets): the
# facepalm, now in a window over the blurred screen and a few frames shorter.
# Half a second shorter (2026-12-09).
FACEPALM = Reaction("And then prices come down again.", 994.0, 2.0, "", "fail_reaction",
                    punch=1.0, centre=(0.47, 0.43), window=.46)
# From Giphy and from him; kept in the meme library, out of the repo.
WORKING = MEMES / "its-working-anakin.gif"     # giphy.com/gifs/CuMiNoTRz2bYc, 3.14 s
FINE = MEMES / "this-is-fine-dog.gif"          # giphy.com/gifs/NTur7XlVDUdqM, 2.97 s
DAFOE = MEMES / "scientist-myself-dafoe.gif"   # giphy.com/gifs/Zy7s96dP38MlQe3OjG, 2.0 s
WORKING_DUR, FINE_DUR, DAFOE_DUR, DOG_DUR, GIRL_DUR = 3.1, 3.0, 2.4, 2.4, 2.2
# His GIFs instead of the reaction takes (2026-12-07): the smiling dog after "it could look
# great" with the first "wait a minute", the confused girl on "84 out of 100" with a thud.
NOD = Overlay("and it could look great.", [
    {"kind": "gif", "src": DOG, "w": .26, "x": .5, "y": .47, "border": 6, "at": 0.0,
     "loop": False, "sound": "wait_a_minute@1.2", "v": {"w": .70, "y": .42}}],
    dur=DOG_DUR, full=False, blur=14)
EYEBROW = Overlay("Now 84 out of 100 beat Claude.", [
    {"kind": "gif", "src": GIRL, "w": .24, "x": .5, "y": .47, "border": 6, "at": 0.0,
     "sound": "thud_hit", "v": {"w": .66, "y": .42}}],
    dur=GIRL_DUR, full=False, blur=14)

# The Short's ending, said once in the take: no longer in the long form (2026-12-07: "remove the
# notes screen completely and move to the next one"), still the Short's last line.
WON = ("Claude won the challenge.", "But one good month", "doesn't make a good trader.")
WON_SHOT = Shot(graphic="lesson", payload=("learned", "One good month doesn't make a good trader.",
                                           "", None, None, "THE POINT"), emblem="bulb")

# Question two, then three on the same cards: no transition between them (2026-12-07).
QUESTION_2 = question(1, 2)
QUESTION_2.xfade = 0.0

# "Claude wrote the code. The rules were locked before the first trade, and every trade pays a
# fee." - pseudo code anyone can read, typed with the lines (2026-12-09: "the terminal with the
# code is boring and not easy to understand ... write pseudo code ... make it funny").
_K, _V, _C, _G, _R, _O = ("\x1b[38;2;255;214;10m", "\x1b[0m", "\x1b[2m", "\x1b[38;2;74;200;120m",
                          "\x1b[38;2;235;64;52m", sp.CLAUDE)
RULES = sp.Terminal([
    sp.cmd("claude write rules", prompt="~/challenge $ ", cps=32),
    sp.out(f"{_K}start_money{_V}  = {_G}$1,000{_V} each\n"
           f"{_K}winner{_V}       = most money on day 30", secs=0.3),
    sp.out(f"{_K}lock{_V}(rules)  🔒 {_C}# before the first trade{_V}", secs=0.05),
    sp.out(f"{_K}if{_V} {_O}claude{_V}.changes(rules):\n"
           f"    say({_R}\"Nice try.\"{_V}) ❌", secs=0.4),
    sp.wait(0.45),
    sp.out(f"{_K}for every{_V} trade:\n"
           f"    pay(fee) 💸  {_C}# the exchange always wins{_V}", secs=0.3)],
    viewport=(960, 540), font=26, lead=0.2, tail=10.0)

# The last day: the finger on each as it is named (2026-12-09).
D30_POINTS = [(0, .05, "Bitcoin"), (2, .05, "Whales"), (3, .15, "Claude")]

# Gaps (2026-12-07, his review: "reduce the gaps between sentences ... don't lose time waiting for
# new screens"): 0.2 between lines, 1.0 after a chapter's lead; the written pauses where a meme
# plays stay.
G = 0.2
LEAD_GAP = 1.0

SECTIONS = [
    Section(
        title="The 30-day challenge",
        card=False,
        sentences=[
            # Cut where each thing lands on its word (2026-12-07).
            ("I gave Claude", "1,000 dollars,", "and let it trade", "crypto for 30 days."),
            ("Another 1,000", "copies five crypto whales.",
             "And the last 1,000", "buys Bitcoin,", "and does nothing."),
            ("One of the three lost almost a third.", "Only one made money."),
            # The 10,000 bots cut from the opening ("confusing and random in the script"), and
            # "one good month doesn't make a good trader" moved to the conclusion (2026-12-08).
            ("I'll show you Claude's best days,", "its worst half hour,",
             "and if this challenge is worth continuing."),
        ],
        # 0: the first screen held 1.5 s longer, the days counting under the clock (2026-12-08).
        gaps=[Pause(1.3), G, G, Pause(0.4)],
        shots=[
            OPENER,
            THE_THREE,
            Shot(graphic="tiles", payload=([("-31.7%", "the loser", "📉", "loss"),
                                            ("?", "the winner", "🏆")], "AFTER 30 DAYS")),
            # His Pexels picks (2026-12-08): the pinned calendar, the white clock, the market.
            Shot(graphic="logos", payload=([(str(ART / "calendar-red-pins.jpg"), "Best days"),
                                            (str(ART / "white-clock.jpg"), "Worst half hour"),
                                            (str(ART / "crypto-market-screen.jpg"), "Continue?")],
                                           "IN THIS VIDEO", None, True), subtitle=False),
        ],
    ),

    Section(
        title="Day 0: The rules",
        lead=("Day zero.", "Here are the rules."),
        # The cinematic hit on "Day zero", a little louder (2026-12-08).
        lead_shot=chapter_window(0, sfx=((0.0, "cinematic_impact"),)),
        lead_gap=LEAD_GAP,
        sentences=[
            # "That's 3,000 dollars in total" was read twice; the second, kept, has no "dollars".
            ("There are three accounts, with 1,000 dollars in each.",
             "That's 3,000 in total.", "The account with the most money on day 30 wins."),
            ("Claude wrote the code.", "The rules were locked before the first trade,",
             "and every trade pays a fee."),
            ("Claude also doesn't know what it is trading.",
             "The names and the real prices are hidden.",
             "So it can't see the news.", "It only sees how each coin moved."),
            ("Every three days, it makes a new decision.", "It can be a bet that price goes up,",
             "or that it goes down."),
            ("Say it bets 100 dollars on a fall,", "and the price drops 10 percent.",
             "Then it makes about 10 dollars.", "If the price goes up, it loses."),
        ],
        gaps=[G, G, G, G, Pause(0.5)],
        shots=[
            # A glint across each $1K on "1,000 dollars in each", left to right (2026-12-09).
            cards([("$1K", str(CLAUDE), "Claude", "trades", ("r", 0, 0), None,
                    {"shine": ("e", 0, -1.05)}),
                   ("$1K", str(WHALE_ART), "Whales", "copied", ("r", 0, .3), None,
                    {"shine": ("e", 0, -0.88)}),
                   ("$1K", str(COIN_ART), "Bitcoin", "untouched", ("r", 0, .6), None,
                    {"shine": ("e", 0, -0.71)})],
                  3, "$3,000 IN TOTAL"),
            screen(NAME, "rules", RULES, zoom=1.0, idle=1.0),
            HIDDEN,
            UP_DOWN,
            Shot(graphic="steps", ground="grid", payload=(
                [("Bet $100 on a fall", "📉"), ("Price drops 10%", "🪙"), ("About +$10", "💵"),
                 ("Price rises? It loses", "💸")], "A BET ON DOWN", None, True)),
        ],
    ),

    Section(
        title="Day 0: The whales",
        lead=("Now, the whales.",),
        lead_shot=chapter_window(1),
        lead_gap=LEAD_GAP,
        sentences=[
            # "Hyperliquid," its own caption: its cover comes in on the word (`OVERLAYS`).
            ("Whales are traders with a lot of money.",
             "And on the exchange", "Hyperliquid,", "every trade is public,",
             "so you can watch them."),
            ("I checked 600 accounts that had made big profits.",
             "Only 29 of them passed my rules."),
            ("I took the five with the best last month.",
             "They had made between 40 and 100 percent."),
            ("So the idea is simple.", "Find the best traders,", "copy them,",
             "and make the same money."),
        ],
        # 3: "Right?" read for 1.5 s, then make it rain plays alone (`OVERLAYS`).
        gaps=[G, G, G, Pause(1.5 + RAIN_SHOW)],
        shots=[
            screen(NAME, "leaderboard", LEADERS, zoom=1.0, idle=1.0),
            PICKED,
            BEFORE,
            COPY,
        ],
    ),

    Section(
        title="Week 1",
        lead=("Day one.", "The challenge starts."),
        lead_shot=chapter_window(2),
        lead_gap=LEAD_GAP,
        sentences=[
            ("After the first day, Bitcoin is first.", "Claude is last.",
             "It has already lost 40 dollars."),
            ("It mostly bet on falling prices.", "And prices went up."),
            ("Day three.", "The whales take the lead."),
            ("Day five.", "Claude passes them.", "But all three have lost money."),
            ("Day seven.", "Claude sees that almost everything is falling.",
             "So it bets on more falling."),
        ],
        # 4: straight into "Week two" and its riser (2026-12-09, 1:42).
        gaps=[G, G, G, G, G],
        shots=[
            # The dramatic sound's hit on the race's first frame, its echo over it (2026-12-07).
            # The finger on Bitcoin, then on Claude (2026-12-09).
            race(1, 1, 1, 1, 1, sfx=((0.0, "dramatic_reveal"),),
                 points=[(0, .8, "Bitcoin"), (1, .05, "Claude")]),
            None,
            race(3, 3, 5, 5, 5, since=1, points=[(1, .15, "Whales"), (3, .05, "Claude")]),
            None,
            FALLING,
        ],
    ),

    Section(
        title="Week 2",
        lead=("Week two.", "And it works."),
        # The riser into "Week two" and its card (2026-12-09; the violin before).
        lead_shot=chapter_window(3, sfx=((0.0, RISER),)),
        # "It's working!" plays in it (`OVERLAYS`).
        lead_gap=Pause(WORKING_DUR + 0.4),
        sentences=[
            ("After day 11, Claude has 1,158 dollars.",
             "The whales have less than 900,", "and Bitcoin is at 828."),
            ("Then comes Claude's worst half hour.", "Prices jump, and it loses 38 dollars."),
            ("The next day, Claude takes most of the profit.",
             "It thinks prices are done falling.", "But Bitcoin falls almost 10 percent more."),
        ],
        # 1: "This is fine" over the blurred -$38 (`OVERLAYS`).
        gaps=[G, Pause(FINE_DUR + 0.3), Pause(0.5)],
        shots=[
            race(11, 11, 11, since=6, points=[(0, .55, "Claude"), (1, .05, "Whales"),
                                             (2, .1, "Bitcoin")]),
            WORST,
            PANIC,
        ],
    ),

    Section(
        title="Week 3",
        lead=("Week three.", "Claude tries it again."),
        lead_shot=chapter_window(4),
        lead_gap=LEAD_GAP,
        sentences=[
            ("It bets on falling prices.",
             "Then, in half an hour, prices jump,", "and all three bets are closed."),
            ("And then prices come down again.",),
            ("In three days, Claude loses 40 dollars.",),
            ("Week four.", "The whales are coming back.",
             "On day 27, they are only 6 dollars below their start."),
            ("And Claude loses a little money", "with each new decision."),
        ],
        # 1: his facepalm (`OVERLAYS`).
        gaps=[G, Pause(FACEPALM.dur + 0.3), G, G, Pause(0.5)],
        shots=[
            SPIKE,
            None,
            race(21, since=18, lead="Claude", points=[(0, .45, "Claude")]),
            race(21, 25, 27, 28, 29, since=21, points=[(1, .1, "Whales"), (3, .15, "Claude")]),
            None,
        ],
    ),

    Section(
        title="Day 30",
        lead=("Day 30.", "The last day."),
        lead_shot=chapter_window(5, sfx=((0.0, RISER),)),
        lead_gap=LEAD_GAP,
        sentences=[
            ("Bitcoin falls 10 percent in one day.",
             "It ends with 683 dollars.", "The whales end with 978.",
             "And Claude ends with 1,080."),
            ("The three accounts started with 3,000 dollars.", "Now there are 2,741 left."),
            ("And the funny part?", "Claude's last decision was a bet on rising prices.",
             "But its bets were small,", "so it only lost 2 dollars that day."),
            ("So Claude won.", "I could end the video here,", "and it could look great."),
        ],
        # 3: the smiling dog (`OVERLAYS`).
        gaps=[Pause(0.8), G, G, Pause(DOG_DUR + 0.3)],
        shots=[
            race(30, 30, 30, 30, since=29, points=D30_POINTS),
            Shot(graphic="tiles", payload=([("$3,000", "day 0", "💵"),
                                            ("$2,741", "day 30", "📉", "loss")],
                                           "ALL THREE TOGETHER")),
            says("B, C and G lead the recovery, so I hold those three ...", 4, at=("r", 1)),
            WINNER,
        ],
    ),

    Section(
        title="Skill or luck?",
        lead=("But was it skill,", "or was it luck?"),
        # The dramatic boom as the screen starts, the riser into the whales (`AFTER`)
        # (2026-12-08, 3:00 and 3:03).
        lead_shot=chapter_window(6, sfx=((0.0, "dramatic_boomer"),)),
        lead_gap=LEAD_GAP,
        sentences=[
            ("Let's check the whales first.", "One of my five made 42 percent.",
             "Another one lost 39 percent."),
            ("So I tested every whale on my list.", "Only 13 of 29 made money."),
            ("With five random whales from that list,", "you could lose 27 percent,",
             "or make 23."),
            ("Another YouTube channel, Algovibes,", "followed the 100 best wallets for months.",
             "Together, they lost 181 million dollars."),
            ("So a great month", "told me almost nothing about the next one."),
            # From the opening, as the conclusion (2026-12-08).
            ("Because one good month", "doesn't make a good trader."),
            ("Now Claude.", "I ran the same 30 days with 10,000 bots.",
             "They picked random coins,", "and guessed up or down."),
            ("Only 6 out of 100 beat Claude.",),
            ("That looks like skill.", "But then I changed one thing."),
            ("The new bots bet up or down, like Claude did.", "But still on random coins.",),
            ("Now 84 out of 100 beat Claude.",),
            ("So Claude was bad at picking coins.",
             "But it bet on falling prices,", "in a month when almost everything fell."),
            ("I also tried one simple bet on falling prices,", "and never changed it.",),
            # "Claude made 8.0" came out "one point oh" (Whisper on the take alone,
            # twice): cut, the cards say +8.0% and +8.1% (2026-12-06).
            ("It made 8.1 percent.",),
            # "One month can't tell you." cut, and the camera with it (2026-12-07).
            ("Maybe Claude was smart.", "Maybe it was lucky."),
            ("And if prices had gone up that month,", "the same bets would probably have lost money."),
        ],
        # 4: straight into the conclusion; 5: held 1.5 s for its underline; 9: into "Now 84"
        # (2026-12-08); 10: the confused girl (`OVERLAYS`).
        gaps=[G, G, G, G, 0.05, Pause(1.7), G, G, G, 0.05, Pause(GIRL_DUR + 0.3), G,
              G, G, G, Pause(0.5)],
        shots=[
            AFTER,
            OF_29,
            LUCKY_DIP,
            ALGO,
            learned("A great month says little about the next one."),
            # "Good month" green, "good trader" red with the error sound (2026-12-07).
            Shot(graphic="say", payload=(["One good month", "doesn't make a good trader."], [],
                                         [(0, 1, 2, GREEN, None),
                                          (1, 3, 4, RED, None)]), subtitle=False),
            GUESSERS,
            BEAT_1,
            None,
            BEAT_2,
            None,
            VERDICT,
            LAZY,
            None,
            DICE,
            None,
        ],
    ),

    Section(
        title="Should we continue?",
        lead=("So is this challenge worth continuing?", "Let's ask three questions."),
        lead_shot=chapter_window(7),
        lead_gap=LEAD_GAP,
        sentences=[
            ("Question one: did it work for others?",),
            ("In a contest called Alpha Arena,", "six AIs got 10,000 dollars each.",
             "Only two made money,", "and Claude was not one of them."),
            ("Question two: what would a simple bet have made?", "In my test, it made the same."),
            ("Question three: is it only one good run?",),
            ("Another creator, BentoBoi, followed whales on Polymarket,",
             "and made 3,112 dollars in seven days."),
            ("The next test was crypto.", "It lost 953 dollars."),
            ("And remember my 10,000 guessing bots.",
             "More than one in four made money,", "and they knew nothing."),
            ("Any of them could make a video about it.",),
            ("So is it worth doing?", "To get rich, no.", "But as a test, yes."),
            ("Shall we give Claude another 30 days?", "Tell me in the comments."),
            ("And if you want to run your own challenge,", "I made a free skill for it.",
             "The link is in the description."),
            ("If this helped,", "please subscribe for more ways to build with AI.",
             "See you in the next one."),
        ],
        # 7: a second more on the robot and Dafoe (2026-12-08); 9: straight on (5:26).
        gaps=[G, G, G, G, G, G, G, Pause(1.2), G, 0.1, G, G],
        shots=[
            question(0, 1),
            ARENA,
            QUESTION_2,
            question(2, 1, fresh=False),
            # BentoBoi's two tests, the second on "the next test" (2026-12-07).
            cards([("+$3,112", "🤑", "One week", "Polymarket whales", ("r", 1), None,
                    {"tone": "gain", "num_size": 96}),
                   ("-$953", "📉", "The next test", "crypto", ("r", 2), None,
                    {"tone": "loss", "num_size": 96})],
                  4, "TESTS BY BENTOBOI, YOUTUBE", w=.30, extra=[
                      # His channel while he is named, before the cards (2026-12-09).
                      {"kind": "image", "src": ART / "bentoboi-channel-header.png", "w": .62,
                       "x": .5, "y": .52, "border": 5, "radius": 14, "at": ("r", 0, .2),
                       "until": ("r", 1, -0.05), "exit": "fade", "sound": "pop_oktai",
                       "v": {"w": .92, "y": .42}}]),
            None,
            KNEW_NOTHING,
            WINNERS,
            # On "To get rich": the robot and Dafoe hold under the camera.
            # Only the X on "To get rich", and the money face after it (2026-12-09).
            Shot(graphic="checklist", payload=([("To get rich 🤑", False), ("As a test", True)],
                                               "WORTH DOING?", True, False), cue=1),
            # Claude's icon instead of 🔁, no pop (2026-12-09).
            Shot(graphic="ask", payload=(str(CLAUDE), "Another 30 days?", "", True, False)),
            scene([{"kind": "pill", "text": "Your own challenge 🏁", "size": 60, "x": .5, "y": .28,
                    "rot": -3, "at": ("r", 0), "sound": "pop", "v": {"y": .24}},
                   {"kind": "text", "text": "/trading-challenge", "type": True, "size": 110,
                    "y": .52, "at": ("r", 1), "v": {"size": 84, "y": .40}}], 3),
            # "Free, link below" gone (2026-12-09).
            head("Thanks for watching", "Not financial advice."),
        ],
    ),
]

# The camera, round and small, on the lines that are his (hook and goodbye
# are automatic); never where a number is read.
CAM = {"round_": 260, "sound": True}
FACE = [("Because one good month", 4.0),
        ("Day one. The challenge starts", 3.0),
        ("So Claude won. I could end", 4.5),
        ("But was it skill", 3.0),
        # Only this line keeps it: gone by "as a test" (2026-12-07).
        ("So is it worth doing", 1.6),
        ("Shall we give Claude another", 4.0)]

# Acted on camera after the read (`tools/oktai_script.py`, the last page).
REACTIONS = [("And then prices come down again.",
              "Look into the camera, no emotion, for three seconds."),
             ("Now 84 out of 100 beat Claude.",
              "Look at the screen, then slowly at the camera, one eyebrow up."),
             ("So Claude won. I could end the video here",
              "Nod proudly, then stop nodding.")]

META = Meta(
    title=TITLE,
    hook="I gave Claude $1,000* to trade crypto for 30 days, against five copied whales and "
         "Bitcoin. Claude won. Then 10,000 random bots showed how little one good month proves.\n\n"
         "Free skill: run your own trading challenge on a paper account. Copy the prompt and "
         "paste it into Claude Code:\n"
         "https://oktayshakirov.com/prompts/trading-challenge-skill/",
    url="https://oktayshakirov.com",
    summary="* Paper account: 30 days of real crypto prices (November 4 to December 4, 2026), "
            "replayed with fees. No real trades. Claude +8.0%, five copied Hyperliquid whales "
            "-2.2%, Bitcoin -31.7%. Then the luck test. One falling month. Not financial advice.",
    tags=["claude trading", "ai trading", "ai crypto trading", "claude ai", "crypto whales",
          "copy trading crypto", "hyperliquid", "ai trading bot", "bitcoin", "oktai"],
    cta="More of what I build: https://oktayshakirov.com",
)

OVERLAYS = [
    FACEPALM,
    EYEBROW,
    NOD,
    # The chapter card, then Anakin: "It's working!" (the GIF's own words), a crowd cheering.
    # Fireworks behind it (2026-12-09).
    Overlay("And it works.", [
        {"kind": "fireworks", "at": 0.05, "n": 8, "spread": 2.2, "life": 1.4},
        {"kind": "gif", "src": WORKING, "w": .46, "x": .5, "y": .48, "border": 6, "at": 0.0,
         "loop": False, "sound": "pop_oktai", "sounds": [(0.15, "crowd_cheer")],
         "v": {"w": .90, "y": .40}}], dur=WORKING_DUR),
    # The -$38 stays behind it, blurred.
    Overlay("Prices jump, and it loses 38 dollars.", [
        {"kind": "gif", "src": FINE, "w": .40, "x": .5, "y": .47, "border": 6, "at": 0.0,
         "loop": False, "sound": "pop_oktai", "v": {"w": .88, "y": .40}}], dur=FINE_DUR,
        full=False, blur=18),
    # Hyperliquid's own cover, small, bottom left, on its name (2026-12-07).
    Overlay("Hyperliquid", [
        {"kind": "image", "src": ART / "hyperliquid-cover.png", "w": .22, "x": .14, "y": .80,
         "border": 4, "radius": 12, "at": 0.0, "sound": "pop_oktai",
         "v": {"w": .50, "x": .28, "y": .30}}], anchor="start", full=False,
        until="I checked 600 accounts"),
    # After "Right?", make it rain alone in a small window over the blurred cards, the money
    # run as loud as his voice (2026-12-08). The song from just after "Right?", the GIF a second
    # shorter, the song fading smoothly to nothing as "Day one" is said (2026-12-09).
    Overlay("and make the same money.", [
        {"kind": "sound", "at": -RAIN_LEAD,
         "sound": f"money_2@{RAIN_LEAD + RAIN_SHOW:.2f}~2.2"},
        {"kind": "gif", "src": RAIN, "w": .36, "x": .5, "y": .47, "border": 6, "at": 0.0,
         "loop": False, "v": {"w": .80, "y": .42}}],
        dur=RAIN_SHOW, full=False, blur=14),
]

LINKS: dict = {}
WINDOW = None
# His take (recording.mp4, 2026-12-05), lines the matching got wrong: each
# pinned to its whole read, the false starts inside cut by `DROPS`.
PINS = {
    "It bets on falling prices. Then, in half an hour, prices jump, and all three bets "
    "are closed.": (490.25, 503.85),
    "Week four. The whales are coming back. On day 27, they are only 6 dollars below "
    "their start.": (516.45, 537.95),
    # From 647.95: the false start "Let's check..." at 646.20 is out (2026-12-07, 3:25).
    "Let's check the whales first. One of my five made 42 percent. Another one lost 39 percent.":
        (647.95, 661.54),
    # "1,080" runs to 567.25 in the take; the matched span stopped at 566.76 and
    # the render said "ends with 1,000" (hear_check, 2026-12-06).
    "Bitcoin falls 10 percent in one day. It ends with 683 dollars. The whales end with "
    "978. And Claude ends with 1,080.": (552.50, 567.35),
    # "dollars" was cut off the end (2026-12-07, 2:14); his voice ends at 466.85.
    "Then comes Claude's worst half hour. Prices jump, and it loses 38 dollars.": (461.23, 467.0),
    # The automatic cut took both "But Bitcoin" reads (with the drop at 476.20); pinned, only the
    # drop cuts: the second read from 479.10 stays (2026-12-07).
    "The next day, Claude takes most of the profit. It thinks prices are done falling. But "
    "Bitcoin falls almost 10 percent more.": (468.84, 481.39),
    # After the false start "Now 8-" at 732.45 (2026-12-07, 4:07).
    "Now 84 out of 100 beat Claude.": (733.75, 736.30),
    # Read in the opening, now the conclusion (2026-12-08): out of the take's order, so pinned.
    "Because one good month doesn't make a good trader.": (160.04, 162.80),
}
DROPS: list = [
    (202.30, 204.15),     # "That's 3,000 dollars in total", the first of two reads (0:36)
    (132.68, 134.20),     # the pause in "lost almost a third. | Only one", one breath (0:11)
    # "they had made between", said twice, then the clicks before the second "They" (1:16).
    (319.10, 321.98),
    (356.80, 357.28),     # mouth clicks before "Claude is last" (1:28)
    (369.60, 369.82),     # mouth clicks before "Day three" (1:34)
    # The pause in "everything is falling. | So it bets" (2026-12-09, 1:42).
    (388.64, 388.75),
    (393.40, 393.55),
    (450.60, 454.25),     # "The whales have less than 900", the first of two (2:05)
    (457.58, 457.82),     # the pause in "Bitcoin is | at 828" (2:08)
    # The pause after "done falling" and "But Bitcoin falls", the first try (2:08, 2:23).
    (474.16, 479.06),
    (492.05, 499.98),     # "It bets on following prices. Then in half an hour prices jump."
    (520.06, 534.22),     # "And then... On day 27 they are only 6 $. On day 27 ... below their"
    (561.13, 561.23),     # the breaths before "683" and "978" (2:57)
    (581.24, 582.44),     # the pause before "But its bets were small" (2:51)
    (566.16, 566.24),
    (649.24, 656.22),     # "One of my five mids... One of my five made 42%,"
    (711.90, 712.44),     # the pause before "But then I changed one thing" (3:35)
    (727.62, 727.75),     # the pause in "like Claude did. | But still" (3:39)
    (728.80, 729.28),
    (762.30, 765.20),     # "Claude made 1.0 with 10 decisions." - misread, cut
]
# Words laid over the take (`recorded.Patch`), from the take itself (2026-12-09).
REC = folder(NAME) / "recording.mp4"
PATCHES = [
    # "1,000 dollar" -> "dollars": the word from his read of the same line at 93.7 s, whose
    # "s" is there (a 4-10 kHz trace: 94.60-94.68), over the kept read's "dollar".
    Patch(at=108.26, file=REC, start=94.28, end=94.685, until=108.68),
    # "loses 38 dollars": Whisper ends the word at 466.48, so the gap clean-up took the "s"
    # (466.82-466.92) for a breath; the take's own sound put back (2:00).
    Patch(at=466.50, file=REC, start=466.50, end=466.97),
]
CODA = ("Free skill: run your own challenge", "in the description")
PROMPT_ID = "trading-challenge-skill"


def main() -> None:
    made = build_long(SECTIONS, NAME, face=FACE, hook=4.5, meta=META, emblem="chart",
                      window=WINDOW, pins=PINS, drops=DROPS, patches=PATCHES, last=None,
                      coda=CODA, cam=CAM,
                      push_sound=True, music=str(music.track("oktai-bed-pads")),
                      draft="--draft" in sys.argv)
    if made.get("report"):
        from video_automation.oktai import react
        from video_automation.oktai.build import _find
        react.apply(Path(made["video"]), _find(NAME, "recording"), OVERLAYS)
    for k, v in made.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
