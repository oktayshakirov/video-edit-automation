"""Palette and watermark, per site.

`crypto/shots.py` has thecrypto.wiki's gold and its logo path as module
constants, which was right while it was the crypto format's own file. The
long-form engine is shared between two sites, so the things that differ between
them have to become a value the caller passes — the same move `Frame` makes for
geometry.

The two marks are genuinely different objects, not one object with two files.
thecrypto.wiki's logo already contains the domain, so it is used as-is.
tinnitushelp.me's is a lockup built at render time: the app's mascot with the
domain set underneath it, because the face alone carries no call to action and
the site prompts for the app install on arrival. `mark()` hides that difference
behind one call.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from .vertical import FONT_CAPTION, FONT_CAPTION_INDEX

RGB = tuple[int, int, int]


@dataclass(frozen=True)
class Brand:
    """One site's look, and the watermark that says whose it is."""

    name: str
    site: str                     # the domain, as it should be read aloud
    primary: RGB                  # headings, rules, ticks — the site's own accent
    ink: RGB                      # body type
    bg: RGB                       # flat background, when there is no photograph
    panel: RGB
    negative: RGB                 # crosses and struck items
    # The line drawn *through* a struck item, a shade up from `negative` so the
    # strike stays visible where it crosses the cross's own colour. It is a
    # field rather than `negative` lightened by a factor because the two sites'
    # pairs do not share one: crypto's (196,84,84)→(230,96,96) is 1.17x on red
    # and 1.14x on green, and tinnitus' red has to survive being on purple.
    strike: RGB
    grid: RGB                     # legacy: the drifting grid, no longer drawn
    # The one colour that is not the site's. A quiz card marked correct has to
    # read as *correct* before it reads as on-brand: green is the convention the
    # viewer already has, and neither `primary` — gold on one site, peach on the
    # other — carries it. Both of those also sit next to `negative` red on the
    # same screen, where the pair has to be unambiguous at a glance and at
    # phone size. Defaulted, so no existing Brand changes and no shipped video
    # moves; only the quiz format reads it. Overridable per site if one ever
    # wants a green of its own.
    positive: RGB = (76, 175, 80)
    # The band-style chapter card's fill and its type (2026-10-20). None
    # takes `primary`. A field rather than `primary` because tinnitushelp.me's
    # accent is peach and its band is the app's purple, and because gold needs
    # dark type on it where purple needs white.
    band: RGB | None = None
    band_ink: RGB = (255, 255, 255)
    # The looping background behind a drawn beat, by name in
    # `assets/brand/backgrounds/`. None falls back to a flat `bg` panel. This
    # replaced a ruled grid that was identical on both channels and stepped a
    # whole pixel at a time — see `core.backdrop`.
    backdrop: str | None = None
    # The ruled ground's lines and bloom (`beats.base.grid_ground`): None takes
    # `primary`. OKTAI's is grey - gold lines on near-black read brown (his
    # review, 2026-11-27: "make it black grey gradient").
    ground_tint: RGB | None = None
    logo: Path | None = None      # a mark that already carries the domain
    mascot: Path | None = None    # a face that does not, and needs the wordmark
    mascot_crop: float = 1.0      # fraction of the asset's height to keep
    wordmark: str | None = None
    # False: no watermark at all. The marks exist to promote a site's domain;
    # OktAI is a person's channel with nothing to send viewers to, so its
    # videos carry none (the editor's call, 2026-11-21).
    watermark: bool = True
    mark_scale: float = 1.0       # against the frame's `logo_w`. A tall
                                  # mascot-over-domain lockup needs to be
                                  # narrower than a wide wordmark to take
                                  # up the same amount of frame.

    def mark(self, width: int) -> Image.Image | None:
        """The watermark, at `width` px, or None if its asset is missing.

        Full opacity in both cases. A watermark nobody can read is not a
        watermark, and the point of carrying the domain is that it is
        actionable — settled while building the tinnitus shorts.

        None, too, for a brand with `watermark=False`; the renderers check
        `watermark` before falling back to thecrypto.wiki's logo.
        """
        if not self.watermark:
            return None
        if self.logo is not None and self.logo.exists():
            im = Image.open(self.logo).convert("RGBA")
            im = im.crop(im.getbbox())
            return im.resize((width, max(1, int(im.height * width / im.width))),
                             Image.LANCZOS)

        if self.mascot is None or not self.mascot.exists() or not self.wordmark:
            return None

        # The splash asset carries a faint wordmark under the face and the alpha
        # bounding box includes it, so the crop comes off the top of the asset
        # rather than straight from `getbbox`.
        im = Image.open(self.mascot).convert("RGBA")
        im = im.crop((0, 0, im.width, int(im.height * self.mascot_crop)))
        face = im.crop(im.getbbox())

        word_size = max(12, int(width * 0.135))
        font = ImageFont.truetype(FONT_CAPTION, word_size,
                                  index=FONT_CAPTION_INDEX)
        probe = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        tw = int(probe.textlength(self.wordmark, font=font))

        fh = max(1, int(face.height * width / face.width))
        face = face.resize((width, fh), Image.LANCZOS)
        gap = max(6, width // 20)

        w = max(width, tw) + 8
        out = Image.new("RGBA", (w, fh + gap + int(word_size * 1.3) + 2),
                        (0, 0, 0, 0))
        out.alpha_composite(face, ((w - width) // 2, 0))
        d = ImageDraw.Draw(out)
        y = fh + gap
        # A one-pixel dark offset rather than a stroke: at this size a stroke
        # closes up the counters.
        d.text(((w - tw) // 2 + 1, y + 1), self.wordmark, font=font,
               fill=(0, 0, 0, 140))
        d.text(((w - tw) // 2, y), self.wordmark, font=font,
               fill=(255, 255, 255, 255))
        return out


CRYPTO = Brand(
    name="crypto",
    site="thecrypto.wiki",
    primary=(229, 194, 0),        # #e5c200, from the site's config/theme.json
    ink=(255, 255, 255),
    bg=(23, 23, 23),              # #171717
    panel=(47, 47, 47),           # #2f2f2f
    negative=(196, 84, 84),
    strike=(230, 96, 96),
    grid=(40, 38, 26),
    # **Black water, not the gold grid.** The editor's call, and it is the better
    # ground: gold type on a near-black surface with slow specular movement
    # reads as depth, where ruled lines read as a template. Ping-ponged from
    # the calm-water stock so the loop has no seam.
    backdrop="crypto-blackwater",
    band_ink=(16, 16, 16),
    logo=Path.home() / "Coding/crypto-wiki/public/images/logo.png",
)

TINNITUS = Brand(
    name="tinnitus",
    site="tinnitushelp.me",
    primary=(255, 218, 185),      # #ffdab9, the app highlight
    ink=(255, 255, 255),
    bg=(18, 10, 26),              # the void behind the nebula
    panel=(91, 57, 100),          # #5B3964, the app background
    negative=(232, 120, 120),     # a red that survives being on purple
    strike=(246, 140, 140),
    grid=(48, 34, 56),
    # A generated purple mesh gradient, out of the app's own palette. Ours on
    # every platform, seamless by construction, and regenerable at any size.
    backdrop="tinnitus-plum",
    # The app's #5B3964 lifted: at its own value it sinks into the plum
    # backdrop it sits on.
    band=(132, 78, 150),
    mascot=Path.home() / "Coding/tinnitus-app/assets/images/splash-icon.png",
    mascot_crop=0.82,
    wordmark="TinnitusHelp.me",
    # **0.62 was still too big, and the cost was not the mark — it was the
    # picture.** A photograph that fits the frame has to clear the lockup's
    # whole height, so a 159px mark pushed the top hairline to y=272 in a 1080
    # frame: a quarter of the video was empty, the photo was scaled down to fit
    # what was left, and the editor's note on the shipped gaming cut was exactly
    # that. At 0.42 the lockup is 113x110 and the same shot starts at y=220 and
    # renders larger, because the band it is scaled into is bigger.
    #
    # This is the price of a square mark next to thecrypto.wiki's 250x33
    # wordmark, and scale is the only lever that does not redraw the lockup. If
    # it ever needs to come down again, set the mascot beside the domain rather
    # than above it — a wide mark costs the picture nothing.
    mark_scale=0.42,
)

LOVESWIPE = Brand(
    name="loveswipe",
    site="Love Swipe",            # an app, not a site: the store name is the CTA
    # The icon's neon pink. The TRUTH/DARE pair are the icon's cyan and pink
    # and live with the beat that draws them (`quiz.truthdare`), since only
    # that beat has two cards to tell apart.
    primary=(255, 110, 199),
    ink=(255, 255, 255),
    bg=(12, 6, 20),
    panel=(30, 16, 40),           # the app's #1a0a0f card, lifted off the glow
    negative=(255, 107, 107),     # #FF6B6B, the app's own red
    strike=(255, 140, 140),
    grid=(40, 22, 52),
    band=(170, 50, 150),
    backdrop="loveswipe-neon",
    # The app's transparent heart with the name set under it — the same
    # mascot-over-wordmark lockup tinnitushelp.me uses, at the same scale.
    mascot=Path.home() / "Coding/couples-card-game/assets/images/icon-simple.png",
    wordmark="Love Swipe",
    mark_scale=0.42,
)

OKTAI = Brand(
    name="oktai",
    # The channel is a person, not a site; the portfolio is where the links
    # live (the "What I use" page), so it is the domain read aloud.
    site="oktayshakirov.com",
    # The portfolio's gold, hsl(45, 100%, 72%). Crypto Wiki is gold too, but
    # a deeper #e5c200 on black water in Futura; this is the paler gold on a
    # night sky, which is the portfolio's look.
    primary=(255, 219, 112),
    ink=(255, 255, 255),
    bg=(6, 6, 9),                 # the portfolio's #050507-#0a0a0f sky
    panel=(30, 30, 33),           # its tinted glass panel, hsl(240 2% 12%)
    negative=(222, 98, 98),
    strike=(246, 124, 124),
    grid=(28, 28, 34),
    # Gold needs dark type on it, as on crypto.
    band_ink=(10, 10, 14),
    # Generated by `tools/oktai_brand.py`: the portfolio's sky turned down
    # to a few dim stars, because a full starfield behind type was rejected
    # on tinnitus (`tinnitus-galaxy`).
    # The night sky (`oktai-night`) until 2026-12-02, then the road his
    # reference had: an endless grid floor that bends (`core/road.py`).
    backdrop="oktai-road",
    ground_tint=(150, 150, 158),
    # No watermark on the videos: it promotes a domain, and this channel is
    # the person. The wordmark stays for thumbnails and cards.
    watermark=False,
    # "okt" white, "AI" gold, Poppins - also from `tools/oktai_brand.py`,
    # until the logo from ChatGPT replaces the PNG.
    logo=Path(__file__).resolve().parents[2] / "assets/brand/oktai/wordmark.png",
)

BRANDS = {b.name: b for b in (CRYPTO, TINNITUS, LOVESWIPE, OKTAI)}
