"""The long cover for claude-vs-whales (2026-12-09).

His brief, with a reference (three white cards, one per AI, each "Invest
$1,000", a candle chart, the profit blurred, a face holding cash): "lets make
this concept, but with our style. 3 cards with each - claude, whale, bitcoin.
Ours can be dark. Inside a chart of trading. Add in each card 1000$ invested
and blur the profit loss. The headlines can stay beat the whales." His photo
holding a fan of dollars (`faces/money-fan.webp`, its own transparency) stands
on the right, on the bottom edge.

The charts are the race's real daily balances (`CLAUDE_USD`, `WHALES_USD`,
`BTC_USD` in the long form's file), one candle a day: open the day before,
close that day; the wicks are drawn a little past the body, for the look. The
blurred figures are the real ones underneath: +$80, -$22, -$317.

The title says "I Gave Claude $1000 to Trade Crypto for 30 Days"; the cover
adds the opponents and the stake (BEAT THE WHALES?), never the same words.

Run: `PYTHONPATH=. .venv/bin/python projects/oktai-long/claude-vs-whales-cover.py`
Writes `covers/long.jpg` in the recording folder and a copy on the Desktop.
"""

from __future__ import annotations

import importlib.util
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from video_automation.oktai.build import FACES, folder  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "claude_vs_whales_long", Path(__file__).resolve().parent / "claude-vs-whales.py")
LONG = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(LONG)

W, H = 1280, 720
NAME = LONG.NAME
FACE = FACES / "money-fan-cutout.png"
SMIRK = FACES / "money-fan-smirk-cutout.png"
OUT = folder(NAME) / "covers"
NIGHT = (8, 9, 13)
UP, DOWN = (38, 201, 116), (238, 66, 66)
YELLOW = (255, 214, 10)
WHITE = (255, 255, 255)
SF = "/System/Library/Fonts/SFNS.ttf"
BLACK_FONT = "/System/Library/Fonts/Supplemental/Arial Black.ttf"


def font(size: int, weight: str = "Bold") -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(SF, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def ground(w: int, h: int) -> Image.Image:
    """Near black, a cool light behind the cards and a warm one behind him."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    rgb = np.zeros((h, w, 3), np.float32) + np.array(NIGHT, np.float32)
    for lx, ly, r, col in ((420, 300, 420, (26, 30, 44)), (1060, 330, 330, (44, 40, 36))):
        g = np.exp(-(((x - lx) ** 2 + (y - ly) ** 2) / (r * r)))[..., None]
        rgb += g * np.array(col, np.float32)
    rgb += np.random.default_rng(3).normal(0, 0.8, (h, w, 1))
    return Image.fromarray(np.dstack([rgb, np.full((h, w, 1), 255.0)])
                           .clip(0, 255).astype(np.uint8), "RGBA")


def candles(series: list, box: tuple, d: ImageDraw.ImageDraw, alpha: int = 255,
            body: float = 0.62) -> None:
    """One candle a day across `box` (x0, y0, x1, y1), scaled to the series."""
    x0, y0, x1, y1 = box
    n = len(series) - 1
    moves = [abs(b - a) for a, b in zip(series, series[1:])]
    pad = max(moves) * 0.35
    lo, hi = min(series) - pad, max(series) + pad
    step = (x1 - x0) / n

    def py(v: float) -> float:
        return y1 - (v - lo) / (hi - lo) * (y1 - y0)

    for i in range(n):
        o, c = series[i], series[i + 1]
        col = (UP if c >= o else DOWN) + (alpha,)
        cx = x0 + step * (i + 0.5)
        wick = abs(c - o) * 0.35 + (hi - lo) * 0.012
        d.line([(cx, py(max(o, c) + wick)), (cx, py(min(o, c) - wick))], fill=col,
               width=max(1, int(step * 0.14)))
        top, bot = py(max(o, c)), py(min(o, c))
        if bot - top < 2:
            top, bot = top - 1, bot + 1
        hw = step * body / 2
        d.rectangle([cx - hw, top, cx + hw, bot], fill=col)


def icon(kind: str, size: int) -> Image.Image:
    """The runner's mark in a disc: Claude's own, the whale on white, the coin."""
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    if kind == "Claude":
        logo = Image.open(LONG.CLAUDE).convert("RGBA")
        return logo.resize((size, size), Image.LANCZOS)
    if kind == "Whales":
        ImageDraw.Draw(im).ellipse([0, 0, size - 1, size - 1], fill=(240, 246, 255, 255))
        art = Image.open(LONG.WHALE_ART).convert("RGBA")
        art = art.crop(art.getchannel("A").getbbox())
        k = size * 0.74 / max(art.size)
        art = art.resize((int(art.width * k), int(art.height * k)), Image.LANCZOS)
        im.alpha_composite(art, ((size - art.width) // 2, (size - art.height) // 2 + 2))
        return im
    # Bitcoin's own flat mark (his note, 2026-12-09: the gold coin "is hard to see"):
    # the orange disc, the white sign tilted 14 degrees. Drawn 4x and scaled down.
    big = size * 4
    mark = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    ImageDraw.Draw(mark).ellipse([0, 0, big - 1, big - 1], fill=(247, 147, 26, 255))
    sign = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    ImageDraw.Draw(sign).text((big / 2, big / 2), "\u20bf", font=font(int(big * 0.66), "Heavy"),
                              fill=WHITE, anchor="mm")
    mark.alpha_composite(sign.rotate(-14, resample=Image.BICUBIC))
    return mark.resize((size, size), Image.LANCZOS)


def card(kind: str, series: list, w: int, h: int, disc: int, k: float = 1.0) -> Image.Image:
    """A dark card: the mark on its top edge, INVESTED $1,000, the candles, and
    the result with its figure blurred. `k` scales the type and spacing (the tall
    covers draw it bigger rather than scaling a small one up)."""
    def s(v: float) -> int:
        return int(round(v * k))

    top = (disc + s(14)) // 2
    c = Image.new("RGBA", (w, h + top), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, top, w - 1, top + h - 1], s(30), fill=(20, 21, 27, 255),
                        outline=(74, 76, 90, 255), width=max(2, s(3)))
    # The mark in a full ring (his note, 2026-12-09: the ring's top was cut off by the
    # canvas edge), drawn 4x for a smooth edge, sitting on the card's top border.
    ring = disc + s(14)
    rb = Image.new("RGBA", (ring * 4, ring * 4), (0, 0, 0, 0))
    ImageDraw.Draw(rb).ellipse([6, 6, ring * 4 - 7, ring * 4 - 7], fill=(20, 21, 27, 255),
                               outline=(74, 76, 90, 255), width=s(12))
    c.alpha_composite(rb.resize((ring, ring), Image.LANCZOS), ((w - ring) // 2, 0))
    c.alpha_composite(icon(kind, disc), ((w - disc) // 2, (ring - disc) // 2))
    # INVESTED $1,000 on a yellow plate.
    f = font(s(23), "Heavy")
    label = "Invested $1,000"
    tw = d.textlength(label, font=f)
    ly = top + disc // 2 + s(26)
    d.rounded_rectangle([(w - tw) / 2 - s(9), ly - s(2), (w + tw) / 2 + s(9), ly + s(36)], s(7),
                        fill=YELLOW + (255,))
    d.text((w / 2, ly + s(17)), label, font=f, fill=(12, 12, 14), anchor="mm")
    # The chart, on a darker screen with a faint grid.
    cx0, cy0, cx1, cy1 = s(18), ly + s(58), w - s(18), top + h - s(92)
    d.rounded_rectangle([cx0, cy0, cx1, cy1], s(14), fill=(9, 10, 14, 255))
    for g in range(1, 4):
        gy = cy0 + (cy1 - cy0) * g / 4
        d.line([(cx0 + s(8), gy), (cx1 - s(8), gy)], fill=(34, 36, 46, 255), width=max(1, s(1)))
    candles(series, (cx0 + s(12), cy0 + s(12), cx1 - s(12), cy1 - s(12)), d)
    # The result: the word clear, the figure blurred (the real one underneath).
    end = series[-1] - series[0]
    word, col = ("Profit", UP) if end >= 0 else ("Loss", DOWN)
    fig = f"{'+' if end >= 0 else '-'}${abs(end):,}"
    rf = font(s(33), "Heavy")
    ww, fw = d.textlength(word + " ", font=rf), d.textlength(fig, font=rf)
    rx, ry = (w - ww - fw) / 2, top + h - s(50)
    d.text((rx, ry), word + " ", font=rf, fill=WHITE, anchor="lm")
    d.text((rx + ww, ry), fig, font=rf, fill=col, anchor="lm")
    bx0, by0, bx1, by1 = int(rx + ww - s(4)), int(ry - s(28)), int(rx + ww + fw + s(6)), int(ry + s(28))
    patch = c.crop((bx0, by0, bx1, by1))
    n = 13 * k
    small = patch.resize((max(1, int(patch.width / n)), max(1, int(patch.height / n))), Image.BILINEAR)
    patch = small.resize(patch.size, Image.NEAREST).filter(ImageFilter.GaussianBlur(5 * k))
    c.paste(patch, (bx0, by0))
    return c


def shadow_paste(base: Image.Image, im: Image.Image, xy: tuple, blur: int = 22,
                 alpha: float = 0.7, dy: int = 14) -> None:
    pad = blur * 3
    sh = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 255), (pad, pad), im.getchannel("A").point(lambda v: int(v * alpha)))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)), (xy[0] - pad, xy[1] - pad + dy))
    base.alpha_composite(im, xy)


def him(height: int, face: Path = FACE) -> Image.Image:
    im = Image.open(face).convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    im = im.resize((int(im.width * height / im.height), height), Image.LANCZOS)
    # His photo's own alpha, softened a touch - never re-matted (that fringes).
    a = im.getchannel("A").filter(ImageFilter.GaussianBlur(0.8))
    im.putalpha(a)
    return im


def headline(base: Image.Image, rows: list, xy: tuple, size: int, centre: bool = False) -> None:
    d = ImageDraw.Draw(base)
    hf = ImageFont.truetype(BLACK_FONT, size)
    x0, y = xy
    if centre:
        x0 = (base.width - sum(d.textlength(t, font=hf) for t, _ in rows)) / 2
    for t, col in rows:
        # A dark outline so the words hold over his shirt and the cards.
        d.text((x0, y), t, font=hf, fill=col, stroke_width=max(7, size // 15),
               stroke_fill=(6, 6, 8))
        x0 += d.textlength(t, font=hf)


def long_cover(face: Path, out: Path) -> Path:
    base = ground(W, H)
    # The cards on the left, him on the right, his money fanned just past the Bitcoin card.
    cw, ch, disc, gap, x0, y0 = 208, 400, 92, 16, 26, 28
    for k, (kind, series, _, _) in enumerate(LONG.RUNNERS):
        im = card(kind, series, cw, ch, disc)
        shadow_paste(base, im, (x0 + k * (cw + gap), y0))
    f = him(712, face)
    fx = W - f.width + 262
    base.alpha_composite(f, (fx, H - f.height + 8))
    # 94, not 104: YouTube's duration badge sits on the bottom right and covered "S?"
    # (2026-12-09). At 94 the line ends at x 1089, a small gap before the badge (~1155).
    headline(base, [("BEAT THE ", WHITE), ("WHALES?", YELLOW)], (30, 570), 94)
    out.parent.mkdir(parents=True, exist_ok=True)
    base.convert("RGB").save(out, quality=93)
    return out


# One cover per part (2026-12-09: "we need 3 for each one. First one should say something
# about the rules or the general idea. The other ... should make clear its part 2,3,4 and the
# main context of this short"): a red PART badge on top, then the part's own two lines.
PARTS = {
    "part1": ("PART 1: THE RULES", "CLAUDE VS", "THE WHALES"),
    "part2": ("PART 2", "CAN CLAUDE", "TRADE?"),
    "part3": ("PART 3", "COPYING", "WHALES"),
    "part4": ("PART 4", "SKILL OR", "LUCK?"),
}
RED = (235, 64, 52)
CONDENSED = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"


def badge(base: Image.Image, text: str, cy: int, size: int) -> None:
    """The end card's "Watch next" stamp: red, white condensed type, tilted a little."""
    f = ImageFont.truetype(CONDENSED, size)
    d0 = ImageDraw.Draw(base)
    tw = d0.textlength(text, font=f)
    px, py = int(size * 0.42), int(size * 0.22)
    im = Image.new("RGBA", (int(tw) + 2 * px, size + 2 * py), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], int(size * 0.18), fill=RED + (255,))
    d.text((im.width / 2, im.height / 2 + size * 0.06), text, font=f, fill=WHITE + (255,),
           anchor="mm")
    im = im.rotate(3, resample=Image.BICUBIC, expand=True)
    shadow_paste(base, im, ((base.width - im.width) // 2, cy - im.height // 2))


def fit(base: Image.Image, rows: list, size: int, room: int) -> int:
    """The largest size, up to `size`, at which every row fits `room` px."""
    d = ImageDraw.Draw(base)
    while size > 40 and max(d.textlength(r, font=ImageFont.truetype(BLACK_FONT, size))
                            for r in rows) > room:
        size -= 4
    return size


def tall(face: Path, out: Path, size: tuple, *, head: tuple, cards: tuple, body: tuple,
         part: str = "part2") -> Path:
    """A Short's cover: the PART badge and headline on top, the three cards across, him on
    the bottom edge holding the money. `head` (badge y, badge size, y, size, gap), `cards`
    (y, w, h, disc, k), `body` (height, x offset)."""
    w, h = size
    base = ground(w, h)
    tag, top, bottom = PARTS[part]
    by, bs, y, hs, gap = head
    hs2 = fit(base, [top, bottom], hs, w - 90)
    y += (hs - hs2) // 2
    headline(base, [(top, WHITE)], (0, y), hs2, centre=True)
    headline(base, [(bottom, YELLOW)], (0, y + gap - (hs - hs2)), hs2, centre=True)
    cy, cw, ch, disc, k = cards
    space = (w - 3 * cw) / 4
    for i, (kind, series, _, _) in enumerate(LONG.RUNNERS):
        shadow_paste(base, card(kind, series, cw, ch, disc, k), (int(space + i * (cw + space)), cy))
    bh, bx = body
    f = him(bh, face)
    base.alpha_composite(f, ((w - f.width) // 2 + bx, h - f.height + 6))
    badge(base, tag, by, bs)
    out.parent.mkdir(parents=True, exist_ok=True)
    base.convert("RGB").save(out, quality=93)
    return out


def main() -> None:
    # Two were made for an A/B test; he picked the smirk as the one cover (2026-12-09: "i
    # actually like the smirk one. Lets keep only this one"). The straight look goes on the
    # Shorts' cover - YouTube's 1080x1920 (type above y 1593, the view count) and TikTok's
    # own 3:4, each laid out for its frame.
    desk = Path.home() / "Desktop"
    out = long_cover(SMIRK, OUT / "long.jpg")
    shutil.copy(out, desk / "claude-vs-whales-cover.jpg")
    # The Shorts (2026-12-09): part 1, the rules, with the straight look; parts 2-4 with
    # the smirk ("use the other portrait for all 3 parts"). One cover per part.
    made = []
    for part in PARTS:
        face = FACE if part == "part1" else SMIRK
        yt = tall(face, OUT / f"short-{part}-youtube.jpg", (1080, 1920),
                  head=(118, 76, 196, 168, 185), cards=(650, 316, 500, 124, 1.42),
                  body=(720, 60), part=part)
        tk = tall(face, OUT / f"short-{part}-tiktok.jpg", (1080, 1440),
                  head=(48, 58, 96, 122, 116), cards=(408, 316, 410, 110, 1.3),
                  body=(600, 70), part=part)
        for f, kind in ((yt, "youtube"), (tk, "tiktok")):
            shutil.copy(f, desk / f"claude-vs-whales-short-cover-{part}-{kind}.jpg")
        made += [yt, tk]
    print("COVERS", out, *made)


if __name__ == "__main__":
    main()
