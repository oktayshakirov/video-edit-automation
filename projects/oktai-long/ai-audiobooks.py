"""How I make audiobooks with AI - OktAI's second long form (the plan's B4).

**The message, in the first 30 seconds and proved by every chapter** (his
brief, 2026-11-26): you can make money with AI audiobooks, but not by
copying someone else's book. The honest way is to turn what you already
know into something helpful - and AI does the heavy lifting while you
choose, check and judge. Six steps, counted out loud, each with what it
taught me and one rule ("If you make an audiobook, ..."). No earnings shown.

**Every claim is mine, and where it comes from** (read 2026-11-26):

* Five audiobooks, `~/Coding/audio-book-automation/projects/*/book/`:
  *Shut Up, Tinnitus*, *Stop Losing Money in Crypto*, *Stop Making AI Slop*,
  *Job Hunting in the Age of AI*, *The Art of Not Caring What They Think*.
  "Under two months": the repo's first commit 2026-10-02 (the tinnitus
  book's pipeline), the fifth rendered 2026-11-22/23. "Almost five hours":
  57:34 + 63:44 + 62:49 + 61:42 + 50:21 = 4:56:10 (the books' PLAN.md and
  memory notes). The tinnitus runtime is the crypto PLAN's "57:34 measured".
* Live on Spotify and Google Play: tinnitus (show 1qdS3WtgeMVxABswacmtC7,
  Play AQAAAEBGqBToQM) and crypto (5L3CgtyFC83zbayVI9LSKU, AQAAAEBGeRs5TM),
  linked from both sites; the other three are live too (his answer,
  2026-11-26). Diogenes stays in, as worded (his answer).
* Google Play Books is uploaded to directly, not through Author's Republic,
  for a bigger share of the royalties (his answer, 2026-11-26).
* The AI slop book came from the video lessons (`docs/video/*.md`, 12,101
  lines on 2026-11-26, `wc -l`); its PLAN's own register is "an operator who
  builds and runs AI-made channels". The job search: 587 postings, four
  worth an application - the book's own opening, from `/job-search`.
* Blogs: tinnitushelp.me first commit 2023-07-06, 96 posts; thecrypto.wiki
  first commit 2024-08-27, 77 posts (`ls content/posts | wc -l`). The two
  books cite the sites' own articles (`SOURCES.md`).
* The format model: *Regulate Your F*cking Nervous System*, 68 min, 13
  tracks, $3.99 on Spotify (`projects/tinnitus/book/PLAN.md`). Not named on
  screen - the shape, not the book.
* Batches of three or four chapters, the title from options, the register
  caught early: the audio-book skill's order of work and every PLAN.
* "Seven of thirteen claims wrong or overstated" on the first book, all
  toward drama: `docs/sourcing.md`. 342 sourced claims: rows of the five
  `SOURCES.md` files (46 + 82 + 67 + 87 + 60), the command on screen.
* The voice: `atlas`, Kokoro (Apache 2.0), am_puck 60 + am_onyx 40, on the
  laptop (`audiobook_automation/core/voices.py`). The two clips are its own
  render of the job search book's first lines at speed 0.67 and the
  approved 0.88 (made 2026-11-26, `examples/book-*.mp3`). Slower read as
  robotic: `docs/voice.md`. A reviewer flagged "tinnitus" in a title
  (espeak flapped the t): `docs/distribution.md`. ~45 minutes a full
  render: the audio-book skill. "Kokoro (AI Voice)" in the narrator field:
  the APA guideline, every recipe's `NARRATOR`.
* Covers: ChatGPT from Claude's prompt, the series layout, text checked
  letter for letter, flattened to RGB JPEG (`docs/distribution.md`, the AI
  slop PLAN's cover prompt). The rejection: Author's Republic, the tinnitus
  subtitle shorter on the cover than in the form (tinnitus PLAN).
* Stores: Author's Republic accepts third-party AI narration with
  disclosure; Spotify's own path takes AI voices from its partners only;
  start-of-track silence, two samples, credit tracks, Google Play's
  supplemental PDF and price parity (`docs/distribution.md`).

**Affiliate links** (plan, section 7): no public referral program was found
for Author's Republic, Spotify or Google Play Books (web search 2026-11-26);
`LINKS` carries a placeholder he is told about. Nothing is pitched aloud.

Run: `PYTHONPATH=. .venv/bin/python projects/oktai-long/ai-audiobooks.py [--draft]`
"""

import sys
from pathlib import Path

from video_automation.core import logos, samples
from video_automation.core import screenplay as sp
from video_automation.core.stock import CACHE as STOCK
from video_automation.core.recorded import Pause
from video_automation.crypto.shots import Shot
from video_automation.longform import Meta, Section
from video_automation.longform.openers import Search
from video_automation.oktai import build_long, folder, screen, still
from video_automation.oktai.build import FACES

NAME = "ai-audiobooks"
FORMAT = "list"     # six counted steps: an E26 list, 5-8 minutes
TITLE = "How to Make an Audiobook With AI (Without Copying)"   # his pick, 2026-11-27

# --- the books ---------------------------------------------------------------------

BOOKS = Path.home() / "Coding/audio-book-automation/projects"
COVER = {
    "tinnitus": BOOKS / "tinnitus/book/cover-3000.png",
    "crypto": BOOKS / "crypto/book/cover.png",
    "slop": BOOKS / "ai-content/book/cover-original.webp",
    "jobs": BOOKS / "job-search/book/cover-original.png",
    "diogenes": BOOKS / "diogenes/book/cover-original.png",
}
SHELF = ([(str(COVER[k]), t) for k, t in [
    ("tinnitus", "Shut Up, Tinnitus"), ("crypto", "Stop Losing Money"),
    ("slop", "Stop Making AI Slop"), ("jobs", "Job Hunting"),
    ("diogenes", "Not Caring")]], "MY FIVE AUDIOBOOKS")


# Each book as the `book` beat shows it (2026-11-26, the editor on the
# draft: a square cover in a landscape player was cropped, and "no time and
# link needed for them"): the cover whole, its title, where it came from and
# two facts - tracks and runtime, the books' PLAN.md and render logs.
BOOK = {
    "tinnitus": ("Shut Up, Tinnitus", "from years of tinnitushelp.me articles",
                 ["13 tracks", "57:34"], "Book one"),
    "crypto": ("Stop Losing Money in Crypto", "from years of thecrypto.wiki articles",
               ["14 tracks", "63:44"], "Book two"),
    "slop": ("Stop Making AI Slop", "from my own mistakes making AI videos",
             ["14 tracks", "62:49"], "Book three"),
    "jobs": ("Job Hunting in the Age of AI", "from my own job search",
             ["14 tracks", "61:42"], "Book four"),
    "diogenes": ("The Art of Not Caring What They Think",
                 "Diogenes, the Cynics and the freedom of needing nothing",
                 ["13 tracks", "50:21"], "Book five"),
}


def book(key: str, **kw) -> Shot:
    """A book, shown whole on the `book` beat."""
    title, note, facts, kicker = BOOK[key]
    return Shot(graphic="book", payload=(str(COVER[key]), title, note, facts, kicker), **kw)


# The shelf with a tick on every book, for "none of them is a copy".
SHELF_OK = ([(p, t, True) for p, t in SHELF[0]], "MY FIVE AUDIOBOOKS")


def _titles(folder: Path, every: int) -> list[str]:
    """Real article titles from a blog's posts (their front matter)."""
    import re
    out = []
    for f in sorted(folder.glob("*.md*")):
        m = re.search(r'^title:\s*["\']?(.+?)["\']?\s*$', f.read_text(), re.M)
        if m and m.group(1).upper() != m.group(1):
            out.append(m.group(1))
    return out[::every]


# The two blogs condensing into their books (`distill`): every sixth
# tinnitushelp.me title and every fifth thecrypto.wiki one, as they are on
# the sites (`content/posts`, 96 and 77 posts on 2026-11-26).
ARTICLES = ([(_titles(Path.home() / "Coding/tinnitus-blog/content/posts", 6),
              str(COVER["tinnitus"]), "96 articles", "1 book"),
             (_titles(Path.home() / "Coding/crypto-wiki/content/posts", 5),
              str(COVER["crypto"]), "77 articles", "1 book")],
            "YEARS OF ARTICLES, TWO BOOKS")

# One cover's anatomy, walked (`spotlight`): the job search book, the
# series layout at its plainest. Regions are fractions of the 1254 px square.
LAYOUT = (str(COVER["jobs"]), [(None, ""),
                               ((0.0, 0.62, 0.30, 0.86), "Black"),
                               ((0.04, 0.15, 0.96, 0.79), "A huge white title"),
                               ((0.40, 0.0, 1.0, 0.52), "One picture behind it")],
          "THE SERIES LAYOUT", False)
LETTERS = (str(COVER["jobs"]), [((0.04, 0.15, 0.96, 0.79), "The title, checked"),
                                ((0.06, 0.84, 0.94, 0.97), "The subtitle, checked")],
           "EVERY LETTER", False)

# The rejection, as the two subtitles stood (tinnitus PLAN.md): the cover's
# short one against the form's, which still began "The No-Nonsense Guide to".
SUBTITLES = ([("On the cover", "Why Your Ears Ring, Why It Gets Louder, and How to Make "
                               "It Disappear Into the Background"),
              ("In the form", "The No-Nonsense Guide to Why Your Ears Ring, Why It Gets "
                              "Louder, and How to Make It Disappear Into the Background")],
             "ONE SUBTITLE, TWO VERSIONS", ("same", "wrong"))

# How the voice said the title word (`docs/distribution.md`: espeak's
# American voice flaps the t; `pronounce.LEAVE_ALONE`).
TINNITUS = ([("The voice said", "TIN-ih-duss"), ("The title says", "TIN-ih-tus")],
            "ONE WORD A REVIEWER FLAGGED")


# --- sounds: the book voice, rendered from the book pipeline -----------------------

EX = folder(NAME) / "examples"
SLOW = samples.register(EX / "book-slow.mp3", "oktai-book-slow")
APPROVED = samples.register(EX / "book-approved.mp3", "oktai-book-approved")


def _after(clip: str) -> float:
    """The gap after a line that a clip plays behind."""
    return round(samples.DUR[clip] + samples.LEAD + 0.6, 2)


VOICES = [("First try", "the default speed: too slow", SLOW),
          ("In the books", "the speed I kept", APPROVED)]


def L(slug: str, label: str) -> tuple:
    return (str(logos.path(slug)), label)


# --- real pictures --------------------------------------------------------------------

V = STOCK / "videos"
LENS = V / "magnifying-glass-document-dark/6929599.mp4"
MIC = V / "microphone-studio-dark-low-key/4962188.mp4"
COMMUTE = V / "man-commuting-train-headphones-night/7251021.mp4"
# His picks (2026-11-27): the checklist being ticked off, for "every time a
# video went wrong, I wrote it down" (pexels.com/video/35546039), and a
# typing clip whose laptop screen is not a white blank, everywhere the old
# one was (pexels.com/video/7055400). Fetched with `core.stock.video`.
NOTES = V / "checklist-task-completion/35546039.mp4"
TYPING = V / "woman-typing-on-laptop/7055400.mp4"

# My face, cut out (`build.FACES`): the cringe at a copied book.
CRINGE = FACES / "cringe-looking-up-cutout.png"
# My avatar (the cartoon he sent) and Claude's badge, for the chat screens.
ME = Path(__file__).resolve().parents[2] / "assets/brand/oktai/oktay-badge.png"
PEOPLE = {"me": (str(ME), "Me", "right"), "ai": (str(logos.path("claude")), "Claude", "left")}

# --- screens: scripted takes, output pasted from the real commands --------------------

# What the viewer has seen: the search, as YouTube shows it signed out, dark.
# From the second result (2026-11-27: "start from the second video on
# YouTube, the first I don't like") - the first is removed before filming -
# and the window shows a plain address, not the long query URL.
SEARCH_CHROME = ["#masthead-container", "#guide", "ytd-mini-guide-renderer",
                 "tp-yt-app-drawer", "#chips-wrapper", "ytd-search-sub-menu-renderer",
                 "ytd-reel-shelf-renderer", "grid-shelf-view-model",
                 "ytd-horizontal-card-list-renderer"]
# The one he does not want ("ChatGPT Cash Machine") is removed by its title,
# whatever place the day's results give it; the first result goes too.
DROP_FIRST = {"do": "js", "code": """(() => {
  const all = [...document.querySelectorAll('ytd-video-renderer')];
  if (all[0]) all[0].remove();
  for (const v of all) {
    const t = (v.querySelector('#video-title') || {}).textContent || '';
    if (/cash machine/i.test(t)) v.remove();
  }
})()"""}
YT_SEARCH = sp.Browser(
    "https://www.youtube.com/results?search_query=how+to+make+money+with+ai+audiobooks", [
        sp.wait(0.4), sp.glide(700, 4.0),
    ], dark=True, tail=8.0, lead=0.05, cookies=sp.YOUTUBE_DARK, hide=SEARCH_CHROME,
    before=[sp.wait(1.0), DROP_FIRST, sp.wait(0.5)])
YT_WINDOW = ("browser", "youtube.com")
# The bar on top, the recording under it, no chrome (2026-11-27, his review:
# "add the search bar on top and make the screen recording window smaller
# under it, remove the status bar with the url and buttons"). The take's own
# cut plays inside the `searchbar` beat; the close asks the question again.
_YT = screen(NAME, "yt-search", YT_SEARCH, zoom=1.0, window=YT_WINDOW)
# Zoomed onto the results: the hidden side menu leaves a gutter on the left.
SEARCHBAR = ("how to earn money with audiobooks", str(_YT.clip), (0.60, 1.22))

# Claude Code at work (the opener's "Claude did most of the writing").
# Reconstructed: the prompt is what I asked, the files real, with their sizes.
CLAUDE_BOOK = sp.Terminal(sp.claude_chat(
    "turn every lesson in docs/video into a short audiobook for people making AI videos",
    "I'll plan it like the tinnitus book: fourteen tracks, a word budget for each, "
    "and a sources file before any drafting.",
    [("Write(projects/ai-content/book/PLAN.md)", "Wrote 244 lines"),
     ("Write(projects/ai-content/book/SOURCES.md)", "Wrote 159 lines")],
    done="Pick one of the three titles, and I'll draft the first chapters.",
    cwd="~/Coding/audio-book-automation"),
    viewport=(960, 540), lead=0.2, tail=10.0)

# The notes, as a chat (2026-11-27: "maybe add my profile photo with the
# cartoon and Claude and a speech bubble of me asking to fix it pls, we can
# sometimes add jokes"). The creepy music was a real fix (the opener's
# chapter two); 12,101 lines is `wc -l docs/video/*.md` on 2026-11-26.
# Bubbles and avatars only (2026-11-27: "remove the emojis from this screen").
NOTES_CHAT = ([("me", "the music sounds creepy again. fix it pls"),
               ("ai", "Fixed. And I wrote it down in the notes."),
               ("me", "how long are the notes now?"),
               ("ai", "12,101 lines."),
               ("me", "ok... turn them into an audiobook?"),
               ("ai", "On it. Fourteen chapters, sources first.")],
              PEOPLE, "")

# The blogs themselves, sorted by their own "Most popular" (2026-11-27: "show
# screen recordings of the tinnitus and crypto blog but sort them by popular,
# also remove ad blocks" - ad slots collapse on every take, `screenplay.ADS`).
# The sites' own app and audiobook cards are hidden: a promo, not the blog.
BLOG_TINNITUS = sp.Browser("https://tinnitushelp.me/blog/popular", [
    sp.wait(0.6), sp.glide(900, 4.0),
], dark=True, tail=8.0, hide=["div.isApp"])
BLOG_CRYPTO = sp.Browser("https://thecrypto.wiki/posts/popular", [
    sp.wait(0.6), sp.glide(900, 4.0),
], dark=True, tail=8.0, hide=["div.web-only:has(> .promo-card)", ".promo-card"])

# The crypto wiki on its own words - the line's second caption (`cue`).
CRYPTO_BLOG = screen(NAME, "blog-crypto", BLOG_CRYPTO, zoom=1.0,
                     window=("browser", "thecrypto.wiki"))
CRYPTO_BLOG.cue = 1

# The AI slop book's plan: every track with its word budget (PLAN.md).
TRACKS = sp.Terminal([
    sp.cmd("grep '^| [0-9]' PLAN.md | cut -d'|' -f4,5",
           prompt="~/Coding/audio-book-automation/projects/ai-content/book $ ", cps=40),
    sp.out("""AI Can Make Anything. It Cannot Make Anyone Watch. | 650
Chapter One. The Billion Dollar Content Farm. | 1000
Chapter Two. Everyone Has the Same Machine Now. | 950
Chapter Three. You Have Seven Seconds, and Sentence Two Spends Them. | 950
Chapter Four. The Algorithm Is Not Counting Your Uploads. | 1000
Chapter Five. The Rules Changed While You Were Uploading. | 950
Chapter Six. You Picked a Topic Nobody Is Looking For. | 600
Chapter Seven. Your Voice Sounds Robotic Because You Slowed It Down. | 600
Chapter Eight. The Picture Is Saying Something Else. | 600
Chapter Nine. Your Template Is the Tell. | 600
Chapter Ten. You Are Not a Factory. You Are the Editor. | 550
Chapter Eleven. Build a Pipeline That Does Not Make Slop. | 1500
Chapter Twelve. The Thirty Day Channel Reset. | 1050
Make the Video You Would Actually Watch. | 550""", secs=1.6),
], viewport=(1500, 844), lead=0.3, tail=10.0)   # wide: its lines ran off at 1100

# The real render log of the job search book (render-2026-11-11.log).
RENDER = sp.Terminal([
    sp.cmd("cat job-search/book/render-2026-11-11.log",
           prompt="~/Coding/audio-book-automation/projects $ ", cps=40),
    sp.out("""01-intro.mp3  4:00  203 wpm  4.41 syl/sec
02-ch01.mp3  5:11  199 wpm  4.29 syl/sec
03-ch02.mp3  5:07  196 wpm  4.32 syl/sec
04-ch03.mp3  5:26  194 wpm  4.30 syl/sec
05-ch04.mp3  4:48  196 wpm  4.28 syl/sec
06-ch05.mp3  4:36  198 wpm  4.31 syl/sec
07-ch06.mp3  3:06  205 wpm  4.37 syl/sec
08-ch07.mp3  3:09  205 wpm  4.28 syl/sec
09-ch08.mp3  3:26  203 wpm  4.26 syl/sec
10-ch09.mp3  3:38  199 wpm  4.37 syl/sec
11-ch10.mp3  3:08  196 wpm  4.24 syl/sec
12-ch11.mp3  7:48  205 wpm  4.29 syl/sec
13-ch12.mp3  5:13  207 wpm  4.27 syl/sec
14-outro.mp3  2:58  204 wpm  4.35 syl/sec""", secs=2.0),
], viewport=(960, 540), lead=0.3, tail=10.0)

# The pronunciation check, as it really prints (run 2026-11-26 on the
# tinnitus book's introduction; the first lines of its list).
PRONOUNCE = sp.Terminal([
    sp.cmd("python -m audiobook_automation pronounce check tinnitus/book/manuscript/01-intro.md",
           prompt="~/Coding/audio-book-automation/projects $ ", cps=40),
    sp.out("""
01-intro.md
    ? Amplified            ˈæmplᵻfˌaɪd
    ? Monitored            mˈɑːnɪɾɚd
    ? Somebody             sˈʌmbɑːdi
    ? Threats              θɹˈɛts
    ? measurements         mˈɛʒɚmənts
    ? occasionally         əkˈeɪʒənəli

'?' means nobody has checked it. Listen, or run espeak-ng yourself,
then add it to LEXICON or LEAVE_ALONE.""", secs=1.2),
], viewport=(1100, 619), lead=0.3, tail=10.0)

# The cover prompt, as Claude wrote it for the AI slop book (its PLAN.md).
CLAUDE_COVER = sp.Terminal(sp.claude_chat(
    "write the cover prompt for Stop Making AI Slop, same layout as the crypto book",
    "Square 3000 x 3000 audiobook cover. Pure black background. The title STOP MAKING "
    "AI SLOP in huge white bold condensed capitals, stacked over three lines. Behind "
    "it, one image lit by a single warm light: a phone whose screen of identical video "
    "tiles is melting off the bottom edge. No other text, no logos.",
    done="Paste it into ChatGPT, then send me the image and I'll check every letter.",
    cwd="~/Coding/audio-book-automation"),
    viewport=(960, 540), lead=0.2, tail=10.0)

AR = sp.Browser("https://www.authorsrepublic.com/", [
    sp.wait(0.8), sp.glide(500, 3.0),
], dark=False, tail=8.0,
    # Its cookie banner (Osano) is hidden by the shared consent list; the
    # accessibility launcher and the fixed menu bar go too.
    hide=["#ae_launcher", "nav.fixed-top"])
# Google's own rules for audiobooks, for "every store has its own rules".
PLAY_RULES = sp.Browser("https://support.google.com/books/partner/answer/7626222?hl=en", [
    sp.wait(0.8), sp.glide(700, 4.0),
], dark=False, tail=8.0)


# --- the six windows: the roadmap, and every chapter's way in ---------------------------

CHAPTERS = [(NOTES, "1 · The topic"), (TYPING, "2 · The book"), (LENS, "3 · The facts"),
            (MIC, "4 · The voice"), (COVER["slop"], "5 · The cover"),
            (COMMUTE, "6 · The stores")]
ROADMAP = Shot(graphic="logos", payload=(
    [(str(still(NAME, m, 2.0)) if Path(m).suffix == ".mp4" else str(m), name)
     for (m, _), name in zip(CHAPTERS, ["The topic", "The book", "The facts",
                                         "The voice", "The cover", "The stores"])],
    "SIX STEPS, EVERY BOOK", None, True),
    # The steps are read on screen; no subtitles under them (2026-11-27).
    subtitle=False)


def chapter_window(i: int) -> Shot:
    """A chapter's way in: its own window, the ones before it beside it."""
    return Shot(graphic="reel", payload=(CHAPTERS, "", True, False, [i], {"open": 0.78}))


# The shortcut everyone sells, in four numbered steps - then marked.
SHORTCUT = ([("Take a popular book", "📕"), ("Let AI rewrite it", "🤖"),
             ("Add an AI voice", "🎙️"), ("Upload it", "⬆️")],
            "THE SHORTCUT EVERYONE SELLS", None, True)

STORES = ([L("authors-republic", "Author's Republic"), L("spotify", "Spotify"),
           L("google-play", "Google Play Books")], "WHERE MY BOOKS GO")

FILES = ([("Chapter files", "one per chapter", "🎧"),
          ("Two samples", "a short one and a long one", "⏱️"),
          ("Credits", "an opening and a closing track", "🎬"),
          ("The cover", "3000 pixels, letters checked", "🖼️"),
          ("A PDF", "for Google Play", "📄")], "WHAT THE STORES ASK FOR")
# The same cards, the PDF ticked off as done (2026-11-27).
FILES_DONE = (FILES[0], FILES[1], [4])

# Almost five hours (`playtime`): each book's real runtime, in seconds.
PLAYTIME = ([(str(COVER["tinnitus"]), 57 * 60 + 34, "57:34"),
             (str(COVER["crypto"]), 63 * 60 + 44, "63:44"),
             (str(COVER["slop"]), 62 * 60 + 49, "62:49"),
             (str(COVER["jobs"]), 61 * 60 + 42, "61:42"),
             (str(COVER["diogenes"]), 50 * 60 + 21, "50:21")],
            "ALL FIVE BOOKS, BACK TO BACK", "of listening")

SEALED = ([(str(COVER[k]), t) for k, t in [
    ("tinnitus", "Shut Up, Tinnitus"), ("crypto", "Stop Losing Money"),
    ("slop", "Stop Making AI Slop"), ("jobs", "Job Hunting"),
    ("diogenes", "Not Caring")]], "ONE OF A KIND")

# Where they are (`drop`): the books on a shelf, the two stores dropping on.
ON_SALE = ([str(COVER[k]) for k in ("tinnitus", "crypto", "slop", "jobs", "diogenes")],
           [L("spotify", "Spotify"), L("google-play", "Google Play")], "")

# What I keep (his note, 2026-11-27: "add visually the percent of share we
# keep directly with Google Books and a disclaimer that with Author's
# Republic it is smaller and what percentage"). Google's published split is
# 70% of the list price (support.google.com/books/partner/answer/9331459,
# read 2026-11-27 - it names ebooks; [CHECK] his audiobook rate in the
# Partner Center sales report, "Publisher Revenue %"). Author's Republic:
# "You'll receive 80% of earned royalties" (authorsrepublic.com/learn/faqs,
# read 2026-11-27) - it keeps 20% of what the stores pay it.
SHARE = ([("70%", "of the price, direct on Google Play", "\U0001F4B0"),
          ("20%", "Author's Republic's cut of what stores pay", "✂️")],
         "WHAT I KEEP")


SECTIONS = [
    # --- the opener: the search, the shortcut, then the honest way ---------------------
    Section(
        title="AI audiobooks",
        card=False,
        sentences=[
            ("You've probably seen the videos:", "how to make money with AI audiobooks."),
            ("Take a popular book,", "let AI rewrite it,", "add an AI voice,",
             "and upload it."),
            ("That isn't your book.", "It's a copy of someone else's work."),
            ("I wanted to find out if there's an honest way to do it.",),
            ("So I made five audiobooks with AI,", "in less than two months."),
            ("That's almost five hours of listening.",),
            ("None of them is a copy.",),
            # As he read it (2026-11-26), and pinned to that read (`PINS`).
            ("Each one is something I already knew,",
             "or something me and my AI agent made together."),
            ("Claude did most of the writing,", "and a free voice on my laptop reads it."),
            ("And they're on Spotify and Google Play.",),
            ("I won't show you any earnings here.", "This video is about how it's made."),
            ("Here are the six steps I follow for every book,",
             "and what each one taught me."),
            ("The topic,", "the book,", "the facts,", "the voice,", "the cover,",
             "and the stores."),
        ],
        gaps=[0.5, 0.6, 0.5, 0.5, 0.45, 0.6, 0.45, 0.6, 0.45, 0.8, 0.5, 0.4, 0.8],
        shots=[
            Shot(graphic="searchbar", payload=SEARCHBAR),
            # Numbered, a pop on each (2026-11-27).
            Shot(graphic="steps", ground="grid", payload=SHORTCUT),
            # The warning: red word, red room, his error sound (2026-11-27).
            Shot(graphic="behind", payload=(str(CRINGE), "COPIED", "", "fly", None, True,
                                            "warning")),
            # "I wanted to find out ..." - the detective (2026-11-27).
            Shot(graphic="ask", payload=("\U0001F575️", "Is there an honest way?")),
            Shot(graphic="tiles", payload=([("5", "audiobooks", "\U0001F3A7"),
                                            ("< 2", "months", "\U0001F4C5")], "")),
            # Five hours as playtime (2026-11-27: "add something that
            # visualises 5h of playtime").
            Shot(graphic="playtime", payload=PLAYTIME),
            # Sealed on "None of them is a copy", turning over across the
            # next line (2026-11-27). No camera box on that line.
            Shot(graphic="shelf", payload=SEALED),
            None,
            screen(NAME, "claude-book", CLAUDE_BOOK, zoom=1.0, idle=1.0, at=4.0),
            # The stores drop onto the books (2026-11-27: "instead of showing
            # the real books which looks like promo").
            Shot(graphic="drop", payload=ON_SALE),
            Shot(graphic="say", payload=(["I won't show you any earnings here.",
                                          "This video is about how it's made."],
                                         ["earnings", "how"]), subtitle=False),
            Shot(graphic="lesson", payload=("count", "steps", "for every book", "6", True),
                 emblem="microphone"),
            ROADMAP,
        ],
    ),

    # --- 1. the topic -------------------------------------------------------------------
    Section(
        title="The topic",
        lead=("Let's start with the first step,", "the topic."),
        lead_shot=chapter_window(0),
        lead_gap=2.2,
        sentences=[
            ("Most of my books started as problems", "I was solving with Claude Code."),
            ("Here's the first example.",),
            ("For months, I've been making YouTube videos with AI.",),
            ("Every time a video went wrong,", "I wrote down what happened,",
             "and how I fixed it."),
            ("Those notes are more than twelve thousand lines long now.",),
            ("So I asked Claude to turn them into a book.",),
            ("That became Stop Making AI Slop.",),
            ("The second one came from my job search.",),
            ("I built a search that went through", "five hundred and eighty seven job postings",
             "in one week."),
            ("Only four were worth applying to.",),
            ("That became Job Hunting in the Age of AI.",),
            ("The other two are even older.",),
            ("I've been writing a tinnitus blog since 2023,", "and a crypto blog since 2024."),
            ("That's more than a hundred and seventy articles.",),
            ("Claude summed them up in two books:", "Shut Up, Tinnitus,",
             "and Stop Losing Money in Crypto."),
            # As he read it (2026-11-26): "Diogenes" left out, the cover names him.
            ("And the fifth is about a Greek philosopher", "I love reading about."),
            ("None of this is a copy of another book.", "It's what I learned, put in order."),
            ("If you want to make an audiobook,", "pick something you care about,",
             "and something you already know."),
            ("Not the bestseller everyone copies,", "and not a topic nobody would listen to."),
        ],
        shots=[
            screen(NAME, "claude-book", CLAUDE_BOOK, zoom=1.0, idle=1.0),
            None,
            Shot(graphic="logos", payload=([L("claude", "Claude Code"), L("youtube", "YouTube")],
                                           "MY AI VIDEOS")),
            Shot(clip=NOTES),
            # The notes as a chat with Claude, over both lines (2026-11-27).
            Shot(graphic="chat", payload=NOTES_CHAT),
            None,
            book("slop"),
            Shot(graphic="lesson", payload=("count", "job postings", "in one week",
                                            "587", None), emblem="chart"),
            None,
            Shot(graphic="lesson", payload=("count", "worth applying to", "out of 587",
                                            "4", "✅"), emblem="chart"),
            book("jobs"),
            # The blogs, by their own "Most popular" (2026-11-27); the crypto
            # wiki comes in on its own words, "and a crypto blog since 2024"
            # (his review: "it's delayed and very little of it is shown").
            screen(NAME, "blog-tinnitus", BLOG_TINNITUS, zoom=1.0,
                   window=("browser", "tinnitushelp.me")),
            CRYPTO_BLOG,
            None,
            Shot(graphic="distill", payload=ARTICLES),
            book("diogenes"),
            Shot(graphic="logos", payload=SHELF, verdict=("right", "All mine"),
                 verdict_at=0.6),
            Shot(graphic="lesson", payload=("learned", "Pick a topic you know and care about.",
                                            "", None, None, "IF YOU MAKE AN AUDIOBOOK"),
                 emblem="clapper"),
            Shot(graphic="checklist", payload=([("The bestseller everyone copies", False),
                                                ("A topic nobody looks for", False),
                                                ("What you already know", True)],
                                               "WHAT TO WRITE ABOUT", False)),
        ],
    ),

    # --- 2. the book ----------------------------------------------------------------------
    Section(
        title="The book",
        lead=("The second step", "is the book itself."),
        lead_shot=chapter_window(1),
        lead_gap=2.2,
        sentences=[
            ("I don't copy other books,", "but I do copy their shape."),
            # "about", "each", "and": said, quietly - the finished cut's own
            # transcript has them (2026-11-26), the raw file's missed them.
            ("My model was a short audiobook on Spotify:", "about an hour,",
             "thirteen chapters,", "and a few dollars."),
            ("So Claude plans every book the same way:", "thirteen or fourteen chapters,",
             "each with its own word count."),
            ("Then it writes three or four chapters at a time,",
             "and I read them before it goes on."),
            ("A wrong tone in chapter three is a quick fix.",
             "In chapter thirteen, it's a rewrite."),
            ("And I pick the title myself,", "from a few options."),
            ("If you make an audiobook,", "copy the format of what sells,",
             "never the content."),
        ],
        # 1.3 after the titles: the struck options are read whole first, then
        # each line is drawn over them with its sound (2026-11-27).
        gaps=[0.4, 0.4, 0.4, 0.4, 0.4, 1.3, 0.6],
        shots=[
            # No place-sound under it (2026-11-27: "bg sound effect that
            # doesn't fit well").
            Shot(clip=TYPING, ambience=""),
            # Square tiles, arriving on "about an hour" (2026-11-27: "this long
            # horizontal cards shape doesn't work that well"). $2.99: his books' price (his note, 2026-11-27); the model book was $3.99 -
            # model book's price (tinnitus PLAN.md).
            Shot(graphic="tiles", payload=([("~1 h", "about an hour", "⏱️"),
                                            ("13", "chapters", "\U0001F4DA"),
                                            ("$2.99", "a few dollars", "\U0001F4B5")],
                                           "THE SHAPE I COPIED"), cue=1),
            screen(NAME, "tracks", TRACKS),
            Shot(graphic="steps", ground="grid", payload=(
                [("Plan", "🗺️"), ("Three chapters", "✍️"), ("I read them", "👀"),
                 ("Next three", "✍️")], "HOW A BOOK GETS WRITTEN", None, True)),
            Shot(graphic="lesson", payload=("fix", "Read the first chapters early.",
                                            "a wrong tone is cheap at chapter three"),
                 emblem="clapper"),
            # The AI slop book's three title options, as its PLAN.md lists them:
            # read whole first, then marked (2026-11-27: "show the text without
            # the line first and add sfx for drawing the line over it").
            Shot(graphic="checklist", payload=([("Shut Up and Let the Machine Talk", False),
                                                ("Nobody Wants Your AI Content", False),
                                                ("Stop Making AI Slop", True)],
                                               "TITLE OPTIONS, BOOK THREE", False)),
            Shot(graphic="lesson", payload=("learned", "Copy the format, never the content.",
                                            "", None, None, "IF YOU MAKE AN AUDIOBOOK"),
                 emblem="clapper"),
        ],
    ),

    # --- 3. the facts ---------------------------------------------------------------------
    Section(
        title="The facts",
        lead=("The third step", "is checking the facts."),
        lead_shot=chapter_window(2),
        lead_gap=2.2,
        sentences=[
            ("This one surprised me the most.",),
            ("On my first book,", "I checked thirteen claims after Claude wrote them."),
            # Split so "or bigger than the truth" comes after a half-second
            # pause (2026-11-27: "the gap is too small, add about half a second").
            ("Seven were wrong,",),
            ("or bigger than the truth.",),
            ("Here's one of them.",),
            ("The draft said roughly half.",),
            ("The real studies said one in ten,", "to one in five."),
            ("And every mistake went the same way:", "more dramatic than the real story."),
            ("So now every fact goes into a sources file,", "with where it comes from,",
             "before the voice reads a word."),
            ("Across five books,", "that's three hundred and forty two checked claims."),
            ("If you make an audiobook,", "check every number before it's read out loud."),
        ],
        # 1.0 after the verdict line, so "7 of 13 overstated" is read (2026-11-27).
        # Pause(0.5): a written half second after "wrong" - he read "wrong or"
        # in one breath, so a plain 0.5 fell back to his natural (no) pause.
        gaps=[0.4, 0.4, Pause(0.5), 1.0, 0.4, 0.4, 0.8, 0.5, 0.4, 0.8, 0.6],
        shots=[
            Shot(clip=LENS),
            None,
            book("tinnitus", verdict=("wrong", "7 of 13 overstated"), verdict_at=0.45),
            None,
            None,
            # People, not bars (2026-11-27: "the screen with the progress bars
            # is not good"): `docs/sourcing.md` - "roughly half" became one in
            # ten to one in five.
            Shot(graphic="ratio", payload=([("The draft", 5, "roughly half", "wrong"),
                                            ("The studies", (1, 2),
                                             "one in ten to one in five", "right")],
                                           "ONE CLAIM, CHECKED")),
            None,
            Shot(clip=LENS, verdict=("wrong", "Too dramatic"), verdict_at=0.5),
            Shot(graphic="steps", ground="grid", payload=(
                [("A claim", "📝"), ("Its source", "🔎"), ("Checked", "✅"),
                 ("Then the voice", "🎙️")], "BEFORE ANY RECORDING", None, True)),
            # The line itself, big (2026-11-27: "sometimes we can simply add
            # text on the screen showing the captions in a bigger, more
            # cinematic way").
            Shot(graphic="say", payload=(["Across five books,",
                                          "that's 342 checked claims."], ["342"]),
                 subtitle=False),
            Shot(graphic="lesson", payload=("learned", "Check every number before it's read.",
                                            "", None, None, "IF YOU MAKE AN AUDIOBOOK"),
                 emblem="chart"),
        ],
    ),

    # --- 4. the voice: played, the bed paused under it ------------------------------------
    Section(
        title="The voice",
        lead=("The fourth step", "is the voice."),
        lead_shot=chapter_window(3),
        lead_gap=2.2,
        sentences=[
            ("All five books are read by Kokoro,",
             "a free voice model that runs on my laptop."),
            ("It's a mix of two of its male voices.",),
            ("Here is my first try.",),
            ("And here is the one in the books.",),
            ("The first one is slower,", "and slower made it sound like a robot."),
            ("Then there is pronunciation.",),
            ("A store reviewer flagged the word tinnitus,", "because the voice said it wrong."),
            ("So now Claude checks how the voice says every word",
             "before a book is made."),
            ("Then the whole book renders in about forty five minutes.",),
            ("And every store gets told it's an AI voice.",),
            ("If you use an AI voice,", "say so,", "and don't slow it down."),
        ],
        gaps=[0.45, 0.45, _after(SLOW), _after(APPROVED), 0.45, 0.4, 0.45, 0.45, 0.6,
              0.45, 0.6],
        shots=[
            # A MacBook, not the Python mark (2026-11-27).
            Shot(graphic="logos", payload=([L("kokoro", "Kokoro"), L("macbook", "On my MacBook")],
                                           "THE VOICE: FREE, LOCAL")),
            None,
            Shot(graphic="voice", ground="grid", payload=(VOICES[:1],), samples=(SLOW,)),
            Shot(graphic="voice", ground="grid", payload=(VOICES,), samples=(None, APPROVED)),
            # `docs/voice.md`: the same passage, measured - 151 robotic, 192 approved.
            Shot(graphic="bars", payload=([("Slower", 151 / 192, "151 a minute: robotic"),
                                           ("Faster", 1.0, "192 a minute: natural")],
                                          "WORDS PER MINUTE")),
            # Its own card, so the camera box has the top right free (the bars
            # ran under it, third cut 3:53).
            Shot(graphic="chapter", payload=("Pronunciation.", None, "headline", None, None)),
            Shot(graphic="diff", payload=TINNITUS),
            screen(NAME, "pronounce", PRONOUNCE),
            screen(NAME, "render", RENDER, at=3.0),
            # No engine named here (2026-11-27: "just say narrated by AI voice").
            # With the why (2026-11-27: "add a small disclaimer that it is
            # necessary to not get your audiobook removed"; the stores ask for
            # it - `docs/distribution.md`, "Disclosure is required").
            Shot(graphic="chapter", payload=("Narrated by: AI voice", None, "headline", None,
                                             "The stores require it. Skip it, and your "
                                             "audiobook can be rejected or removed.")),
            Shot(graphic="lesson", payload=("learned", "Say it's AI, and don't slow it down.",
                                            "", None, None, "IF YOU USE AN AI VOICE"),
                 emblem="microphone"),
        ],
    ),

    # --- 5. the cover ------------------------------------------------------------------------
    Section(
        title="The cover",
        lead=("The fifth step", "is the cover."),
        lead_shot=chapter_window(4),
        lead_gap=2.2,
        sentences=[
            ("Claude writes a prompt,", "and ChatGPT draws the picture."),
            # One read, split at its quiet points, so each part of the layout
            # is held 1-2 s before the next (2026-11-27: "after highlighting
            # black leave a short 1-2 sec break and then move to the next").
            ("Every cover follows the same layout:",),
            ("black,",),
            ("a huge white title,",),
            ("and one picture behind it.",),
            ("That way,", "the books look like a series."),
            ("But image models misspell words,", "so I check every letter on the cover."),
            ("And it's not just for looks.",),
            ("My first book was rejected,", "because the subtitle on the cover",
             "was shorter than the one in the form."),
            ("If you make a cover with AI,", "check the text letter by letter."),
        ],
        gaps=[0.5, 0.85, 0.85, 0.85, 0.85, 0.5, 0.8, 0.4, 1.2, 0.6],
        shots=[
            screen(NAME, "claude-cover", CLAUDE_COVER, zoom=1.0, idle=1.0, at=2.5),
            # No subtitles under the highlights: too much on screen (2026-11-27).
            Shot(graphic="spotlight", payload=LAYOUT, subtitle=False),
            None,
            None,
            None,
            Shot(graphic="logos", payload=([(str(COVER[k]), t) for k, t in [
                ("tinnitus", "Shut Up, Tinnitus"), ("crypto", "Stop Losing Money"),
                ("slop", "Stop Making AI Slop"), ("jobs", "Job Hunting")]],
                "ONE LAYOUT, ONE SERIES")),
            Shot(graphic="spotlight", payload=LETTERS, subtitle=False),
            None,
            Shot(graphic="diff", payload=SUBTITLES, verdict=("wrong", "Rejected"),
                 verdict_at=0.85),
            Shot(graphic="lesson", payload=("learned", "Check the text letter by letter.",
                                            "", None, None, "IF YOU MAKE A COVER WITH AI"),
                 emblem="clapper"),
        ],
    ),

    # --- 6. the stores --------------------------------------------------------------------
    Section(
        title="The stores",
        lead=("And the last step", "is getting into the stores."),
        lead_shot=chapter_window(5),
        lead_gap=2.2,
        sentences=[
            ("I use three:", "Author's Republic,", "Spotify,", "and Google Play Books."),
            ("Author's Republic sends your book to other stores,",
             "and it accepts AI voices if you say so."),
            # "The link is in the description." is out (2026-11-27).
            ("But Google Play Books I upload to myself,",
             "because that way I keep a bigger share."),
            ("Every store has its own rules for AI voices,",
             "so check them before you make anything."),
            ("And each store asks for different files.",),
            ("A track with no silence at the start", "gets rejected."),
            ("Google Play asks for a PDF to go with the book.",),
            ("So now Claude makes every file a store could ask for,",
             "before I upload anything."),
            ("If you publish an audiobook,", "read each store's rules before you start."),
        ],
        gaps=[0.4, 0.5, 1.0, 0.5, 0.4, 0.4, 0.4, 0.6, 0.6],
        shots=[
            # From "Author's Republic" on, one tile per name (2026-11-27: "sync
            # showing the icon to the one we mention").
            Shot(graphic="logos", payload=STORES, cue=1),
            screen(NAME, "authors-republic", AR, window=("browser", "authorsrepublic.com")),
            # The share, as numbers (2026-11-27).
            Shot(graphic="tiles", payload=SHARE),
            screen(NAME, "play-rules", PLAY_RULES, window=("browser", "support.google.com")),
            # Cut, not pushed, into the same cards (2026-11-27: "weird jumps
            # twice ... it should stay static").
            Shot(graphic="grid", payload=FILES, xfade=0.0),
            None,
            # The same cards, the PDF ticked off (2026-11-27: "keep this
            # screen and just mark the PDF card in green as task done").
            Shot(graphic="grid", payload=FILES_DONE, together=True, xfade=0.0),
            # All on screen at once this time (2026-11-27: "show all cards
            # already on the screen").
            Shot(graphic="grid", payload=FILES_DONE, together=True,
                 verdict=("right", "Ready first"), verdict_at=0.5),
            Shot(graphic="lesson", payload=("learned", "Read the store's rules first.",
                                            "", None, None, "IF YOU PUBLISH AN AUDIOBOOK"),
                 emblem="clapper"),
        ],
    ),

    # --- the close -----------------------------------------------------------------------
    Section(
        title="Not by copying",
        card=False,
        sentences=[
            ("So,", "can you make money with AI audiobooks?"),
            ("Maybe.", "But not by copying someone else's book."),
            ("The AI wrote the drafts,", "read them out loud,", "and made every file."),
            ("But the topic,", "the checking,", "the judging were mine."),
            ("That's what makes a book worth listening to.",),
            ("So pick something you already know,", "and make it actually helpful."),
            # "for more" cut at his word (2026-11-27), the pin ends on "subscribe".
            ("Thank you for watching,", "and if you enjoyed,", "please subscribe."),
        ],
        # No pause before "But the topic" (2026-11-27).
        gaps=[0.5, 0.5, Pause(0.05), 0.5, 0.5, 0.6, 0.6],
        shots=[
            Shot(graphic="searchbar", payload=SEARCHBAR),
            # The opener's shortcut again, now marked (not the cut-out twice).
            # Recalled, so all on screen at once, then marked.
            Shot(graphic="steps", ground="grid", payload=SHORTCUT, together=True,
                 verdict=("wrong", "Not the way"), verdict_at=0.45),
            # The opener's numbered steps (2026-11-27: "use the new screen
            # created for the opener at 0:05").
            Shot(graphic="steps", ground="grid", payload=(
                [("Wrote the drafts", "\u270D\uFE0F"), ("Read them out loud", "\U0001F399\uFE0F"),
                 ("Made every file", "\U0001F4C1")], "WHAT THE AI DID", None, True)),
            Shot(graphic="logos", payload=SHELF),
            Shot(graphic="lesson", payload=("learned", "AI does the work. You do the judging.",
                                            "what makes a book worth listening to"),
                 emblem="clapper"),
            None,
            Shot(graphic="chapter", payload=("Thanks for watching", None, "headline",
                                             None, None)),
        ],
    ),
]

# Lines added after a take (none yet: nothing is recorded).
PICKUPS: list[str] = []

# The camera box: a test with many more lines (his call, 2026-11-26: "mark
# more of them, I want to test that; if it doesn't look good we use only the
# voice later"). Personal asides and turns, none over a screen to be read.
# Each leaves with its own sentence. Trim this list after the first render.
FACE_HOOK = False
# 2026-11-27: top right where the picture leaves it free ("tr"); none on
# "I won't show you any earnings" or "The other two are even older" (a page
# fills the frame there), or "can you make money" (the search screen).
FACE = [("I wanted to find out if there's an honest way", 4.5, "tr"),
        ("Here's the first example", 2.5),
        ("The second one came from my job search", 3.5),
        ("I don't copy other books", 4.0),
        ("This one surprised me", 3.0),
        ("Then there is pronunciation", 2.5, "tr"),
        ("And it's not just for looks", 2.5),
        ("Maybe", 4.0, "tr"),
        ("So pick something you already know", 4.5)]

META = Meta(
    title=TITLE,
    hook="You can make money with AI audiobooks, but not by copying someone else's "
         "book. I made five with AI in under two months, from things I already knew. "
         "These are the six steps, and what each one taught me.",
    url="https://oktayshakirov.com",
    summary="Five audiobooks, almost five hours, made with Claude Code and a free local "
            "voice - from my own blogs, my job search and my mistakes with AI videos. "
            "The topic, the book, the facts, the voice, the cover and the stores: Author's "
            "Republic, Spotify and Google Play Books. No earnings, just how it's made.",
    tags=["ai audiobooks", "make money with audiobooks", "ai audiobook", "authors republic",
          "spotify audiobooks", "google play books", "claude code", "kokoro tts", "oktai"],
    cta="My audiobooks and more of what I build: https://oktayshakirov.com",
)

# Tools named on screen, for the description (plan, section 7). No public
# referral program found for any of them (2026-11-26) - placeholders he is
# told about, never invented.
LINKS = {
    "Author's Republic": "https://www.authorsrepublic.com/",
    "Spotify (Shut Up, Tinnitus)": "https://open.spotify.com/show/1qdS3WtgeMVxABswacmtC7",
    "Spotify (Stop Losing Money in Crypto)": "https://open.spotify.com/show/5L3CgtyFC83zbayVI9LSKU",
    "Google Play (Shut Up, Tinnitus)": "https://play.google.com/store/audiobooks/details?id=AQAAAEBGqBToQM",
    "Google Play (Stop Losing Money in Crypto)": "https://play.google.com/store/audiobooks/details?id=AQAAAEBGeRs5TM",
    "Kokoro": "https://huggingface.co/hexgrad/Kokoro-82M",
}

# Each script is its own recording (`long.mov`, `short.mov`); a shared
# `recording.mov` needs `(start, end)` seconds here (`oktai.recording`).
# Both scripts in one take (`recording.mov`, 2026-11-26): the long form to
# "subscribe for more." at 16:33 and three "thank you"s, the Short from
# "Everyone online" at 16:53.
WINDOW = (0.0, 1010.0)
# Line 8's clean read: the matching took a 10 s span with two broken starts
# in it (the report's "71% matched", 123.9-133.8 s); his last read, 2:29.
PINS: dict = {
    # His last read; the end at 155.15, after "together" (154.9 cut its "-ther",
    # his review 2026-11-27: "the audio gets cut at 'together'").
    "Each one is something I already knew, or something me and my AI agent "
    "made together.": (149.40, 155.15),     # from 2:29.4: a mouth sound before "Each"
    # From 7:51.70: a lip click at 7:51.32 played as a pop at 1:47.
    "If you want to make an audiobook, pick something you care about, and "
    "something you already know.": (471.70, 476.80),
    # From 9:57.70: a false start's tail ("s") at 9:57.15 (2:45).
    "The real studies said one in ten, to one in five.": (597.70, 601.15),
    # From 10:50.20: a blip at 10:49.96 (3:12).
    "It's a mix of two of its male voices.": (650.20, 652.60),
    # The second "If you make a cover..." (12:38.15): the first, at 12:36.2,
    # broke off after "make" (4:22, "we repeat 'if you make' twice").
    "If you make a cover with AI, check the text letter by letter.": (758.15, 761.80),
    # From 5:21.05: breath and mouth noise before "I built" (1:18).
    "I built a search that went through five hundred and eighty seven job postings "
    "in one week.": (321.05, 326.80),
    # From 8:24.62: a stray "my" at 8:23.2 played as a letter (2:10).
    "My model was a short audiobook on Spotify: about an hour, thirteen chapters, "
    "and a few dollars.": (504.62, 511.25),
    # To the end of "subscribe" (16:28.80); "for more" cut (his note).
    "Thank you for watching, and if you enjoyed, please subscribe.": (986.38, 988.80),
}
# The 0.2 s break between "a store" and "could ask for" (4:59).
DROPS = [(848.96, 849.16),
         # 0:26 - "my [0.18 s] AI agent [0.47 s] made together" (2026-11-27).
         (152.87, 153.03), (153.93, 154.27),
         # 0:39 - "is about [0.38 s] how it's made".
         (205.74, 206.05),
         # 0:28 - the pause after "or", before "something me and my AI agent".
         (151.34, 151.63),
         # 2:52 - the pause after "or", before "bigger than the truth".
         (587.33, 587.56),
         # 4:58 - the pause after "stores" with a mouth sound in it (Whisper
         # stretched "and" over it, so the gap clean-up never saw it).
         (783.45, 783.90)]

# After "Thanks for watching" and the TV-off: the free prompt (Part 3 builds
# its page on oktayshakirov.com/prompts before the upload).
CODA = ("Free prompt for all 6 steps", "in the description")
PROMPT_ID = "ai-audiobook-planner"


def main() -> None:
    made = build_long(SECTIONS, NAME, face=FACE, hook=3.0 if FACE_HOOK else None,
                      meta=META, emblem="microphone", window=WINDOW, pins=PINS,
                      drops=DROPS, last=None, coda=CODA,
                      # The search bar is the first shot now (`searchbar`).
                      draft="--draft" in sys.argv)
    for k, v in made.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
