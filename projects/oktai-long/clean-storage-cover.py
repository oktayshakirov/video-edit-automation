"""Covers for clean-storage (2026-12-02): two directions, both new for OktAI.

Our first two long covers were one formula - a white headline on a red
plate, his face thinking, two cards on black ("CREATE. DON'T COPY.", "I MADE
AI SLOP"). His brief: "avoid making all videos have similar thumbnails and
test what works", with five channels as the reference (Nate Herk, Sanji
Nai-Chien, One Person Business, Hasan Aboul Hasan, Danny Why). What they
share: one big face to the side, smiling or gesturing; one to four huge
words; a real UI card with a number and a green arrow as the proof; a clean
light ground or a dark room.

* **proof** - light ground (the first light OktAI cover), a macOS-style
  storage card going 99% -> 80% (the real cleanup, 2026-11-24), the Claude
  mark, SAFE TO [DELETE?] - the video's question; the title already says
  "safely". His face smiling, pointing at the card.
* **alarm** - the road ground, the three macOS alerts from the video's
  opener piling up under a red glow, DISK FULL. [AGAIN.] - his face shocked.

The title is the search phrase ("Mac Storage Full? ..."); the cover adds
the proof or the stake, never the same words.

Run: `PYTHONPATH=. .venv/bin/python projects/oktai-long/clean-storage-cover.py [face.png ...]`
Without a face it draws his "thoughtful" cut-out as a stand-in.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from video_automation.core import logos  # noqa: E402
from video_automation.core.road import get as road  # noqa: E402
from video_automation.longform.thumb import stack_headline  # noqa: E402
from video_automation.oktai.build import FACES, folder  # noqa: E402

W, H = 1280, 720
NAME = "clean-storage"
ALERT = folder(NAME) / "assets/macos-alert.png"
STAND_IN = FACES / "thoughtful-cutout.png"
OUT = folder(NAME) / "covers"
RED, GREEN, GOLD = (235, 64, 52), (52, 199, 89), (255, 219, 112)
SF = "/System/Library/Fonts/SFNS.ttf"


def font(size: int, weight: str = "Bold") -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(SF, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def shadow_paste(base: Image.Image, im: Image.Image, xy: tuple, blur: int = 18,
                 alpha: float = 0.35, dy: int = 10) -> None:
    pad = blur * 3
    sh = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    a = im.getchannel("A").point(lambda v: int(v * alpha))
    sh.paste((0, 0, 0, 255), (pad, pad), a)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(sh, (xy[0] - pad, xy[1] - pad + dy))
    base.alpha_composite(im, xy)


def face_cut(path: Path, height: int) -> Image.Image:
    im = Image.open(path).convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    return im.resize((int(im.width * height / im.height), height), Image.LANCZOS)


def storage_card(w: int, h: int) -> Image.Image:
    """A macOS storage panel, before and after: two bars, the numbers big."""
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(255, 255, 255, 255),
                        outline=(220, 220, 226, 255), width=2)
    claude = Image.open(logos.path("claude")).convert("RGBA").resize((54, 54), Image.LANCZOS)
    c.alpha_composite(claude, (28, 26))
    d.text((96, 30), "Macintosh HD", font=font(34, "Heavy"), fill=(20, 20, 24))
    d.text((96, 70), "cleaned by my AI skill", font=font(22, "Medium"), fill=(120, 120, 130))
    for i, (label, pct, col) in enumerate((("Before", 0.99, RED), ("After", 0.80, GREEN))):
        y = 128 + i * 118
        d.text((28, y), label, font=font(24, "Semibold"), fill=(90, 90, 100))
        num = f"{int(pct * 100)}%"
        d.text((w - 28, y - 14), num, font=font(64, "Heavy"), fill=col, anchor="ra")
        by = y + 52
        d.rounded_rectangle([28, by, w - 28, by + 34], 17, fill=(234, 234, 238))
        d.rounded_rectangle([28, by, 28 + int((w - 56) * pct), by + 34], 17, fill=col)
    return c


def arrow(w: int, h: int, col=(20, 20, 24)) -> Image.Image:
    """A hand-drawn-looking curved arrow, down-left."""
    a = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(a)
    pts = [(w * 0.95, h * 0.05), (w * 0.75, h * 0.25), (w * 0.45, h * 0.55), (w * 0.12, h * 0.8)]
    d.line(pts, fill=col + (255,), width=10, joint="curve")
    tip = pts[-1]
    d.polygon([tip, (tip[0] + 44, tip[1] - 4), (tip[0] + 14, tip[1] - 40)], fill=col + (255,))
    return a


def proof(face: Path, out: Path) -> Path:
    base = Image.new("RGBA", (W, H))
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    g = 247 - 20 * ((x / W - 0.3) ** 2 + (y / H - 0.4) ** 2)
    base.paste(Image.fromarray(np.dstack([g, g, g + 2, np.full_like(g, 255)]).clip(0, 255)
                               .astype(np.uint8), "RGBA"))
    card = storage_card(560, 380)
    shadow_paste(base, card.rotate(-3, resample=Image.BICUBIC, expand=True), (40, 250))
    f = face_cut(face, 700)
    base.alpha_composite(f, (W - f.width + 40, H - f.height + 30))
    # No plate: the red plate is the first two covers' look (his brief).
    d = ImageDraw.Draw(base)
    hf = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Black.ttf", 84)
    d.text((40, 52), "SAFE TO", font=hf, fill=(18, 18, 22))
    d.text((40 + d.textlength("SAFE TO ", font=hf), 52), "DELETE?", font=hf, fill=RED)
    base.alpha_composite(arrow(150, 130), (520, 170))
    out.parent.mkdir(parents=True, exist_ok=True)
    base.convert("RGB").save(out, quality=92)
    return out


def alarm(face: Path, out: Path) -> Path:
    base = Image.fromarray(road("oktai-road").at(6.0, W, H)).convert("RGBA")
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([60, 120, 760, 720], fill=RED + (120,))
    base.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120)))
    al = Image.open(ALERT).convert("RGBA")
    for k, (x, y, r) in enumerate(((70, 230, 6), (210, 270, -4), (350, 300, 3))):
        a = al.resize((380, int(al.height * 380 / al.width)), Image.LANCZOS)
        shadow_paste(base, a.rotate(r, resample=Image.BICUBIC, expand=True), (x, y),
                     alpha=0.6)
    f = face_cut(face, 680)
    base.alpha_composite(f, (W - f.width + 30, H - f.height + 20))
    stack_headline(base, ["DISK FULL. [AGAIN.]"], (36, 36, 820, 160), max_size=120,
                   weight=900, accent="yellow")
    out.parent.mkdir(parents=True, exist_ok=True)
    base.convert("RGB").save(out, quality=92)
    return out


# --- the laptop direction (his pick, 2026-12-03) ------------------------------
#
# "99% -> [80%] with the Claude logo with the safe to delete ... maybe we can
# add also laptop and the percentage are inside", his smiling, pointing photo
# (`faces/smile-pointing-cutout.png`), and three references (One Person
# Business "copy me": a face pointing at a laptop showing a big number).
# After the first light cover (the audiobooks one, 2026-12-02) this one is a
# mix: a dark ground with a soft light behind the laptop.
#
# The laptop is ChatGPT's when he has made it (`LAPTOP`): a brand-free laptop
# with a blank white screen, and the storage panel is drawn here and warped
# onto the screen - an image model misspells numbers and words, this draws
# them. Until then a drawn laptop stands in.

LAPTOP = folder(NAME) / "assets/laptop.png"
POINTING = FACES / "smile-pointing-cutout.png"


def screen_ui(w: int = 1600, h: int = 1000) -> Image.Image:
    """The storage panel, for the laptop's screen: the Claude mark, before
    and after, the numbers as big as the screen allows. "Storage", not
    "Macintosh HD": the title speaks to Windows users too."""
    c = Image.new("RGBA", (w, h), (250, 250, 252, 255))
    d = ImageDraw.Draw(c)
    claude = Image.open(logos.path("claude")).convert("RGBA").resize((150, 150), Image.LANCZOS)
    c.alpha_composite(claude, (70, 60))
    d.text((250, 70), "Storage", font=font(96, "Heavy"), fill=(20, 20, 24))
    d.text((254, 175), "cleaned by my AI skill", font=font(48, "Medium"), fill=(120, 120, 130))
    # 70% after: his call (2026-12-03), as on the video's tiles.
    for i, (label, pct, col) in enumerate((("Before", 0.99, RED), ("After", 0.70, GREEN))):
        y = 330 + i * 330
        d.text((70, y + 20), label, font=font(64, "Semibold"), fill=(90, 90, 100))
        d.text((w - 70, y - 40), f"{int(pct * 100)}%", font=font(230, "Heavy"), fill=col,
               anchor="ra")
        by = y + 200
        d.rounded_rectangle([70, by, w - 70, by + 80], 40, fill=(228, 228, 234))
        d.rounded_rectangle([70, by, 70 + int((w - 140) * pct), by + 80], 40, fill=col)
    return c


def drawn_laptop(width: int) -> tuple[Image.Image, list]:
    """A plain laptop: a black-bezelled screen over a silver base. Returns
    the image and the screen's four corners (tl, tr, br, bl)."""
    sw, sh = width, int(width * 0.64)
    base_h = int(width * 0.06)
    im = Image.new("RGBA", (int(width * 1.16), sh + base_h + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0 = (im.width - sw) // 2
    d.rounded_rectangle([x0, 0, x0 + sw, sh], 28, fill=(18, 18, 22, 255),
                        outline=(70, 70, 78, 255), width=3)
    bz = int(width * 0.025)
    quad = [(x0 + bz, bz), (x0 + sw - bz, bz), (x0 + sw - bz, sh - bz), (x0 + bz, sh - bz)]
    d.rounded_rectangle([0, sh, im.width - 1, sh + base_h], 14, fill=(196, 198, 204, 255))
    d.rectangle([0, sh, im.width - 1, sh + 6], fill=(150, 152, 160, 255))
    d.rounded_rectangle([im.width // 2 - 110, sh + 6, im.width // 2 + 110, sh + 22], 8,
                        fill=(170, 172, 180, 255))
    return im, quad


def white_screen(im: Image.Image) -> list:
    """The four corners of the biggest near-white region of a laptop image -
    its blank screen - for the warp."""
    import cv2
    a = np.asarray(im.convert("RGBA"))
    mask = ((a[..., :3].min(axis=2) > 235) & (a[..., 3] > 200)).astype(np.uint8) * 255
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask)
    k = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    cnt, _ = cv2.findContours((lab == k).astype(np.uint8), cv2.RETR_EXTERNAL,
                              cv2.CHAIN_APPROX_SIMPLE)
    hull = cv2.convexHull(max(cnt, key=cv2.contourArea)).reshape(-1, 2).astype(np.float32)
    s, df = hull.sum(1), np.diff(hull, axis=1).ravel()
    return [tuple(hull[np.argmin(s)]), tuple(hull[np.argmin(df)]),
            tuple(hull[np.argmax(s)]), tuple(hull[np.argmax(df)])]


def on_screen(laptop: Image.Image, quad: list, ui: Image.Image) -> Image.Image:
    import cv2
    src = np.float32([(0, 0), (ui.width, 0), (ui.width, ui.height), (0, ui.height)])
    m = cv2.getPerspectiveTransform(src, np.float32(quad))
    warped = cv2.warpPerspective(np.asarray(ui), m, laptop.size, flags=cv2.INTER_AREA)
    out = laptop.copy()
    out.alpha_composite(Image.fromarray(warped, "RGBA"))
    return out


def laptop_cover(face: Path, out: Path) -> Path:
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    dark = np.array((10, 10, 14), np.float32)
    glow = np.exp(-(((x - 430) / 520) ** 2 + ((y - 430) / 380) ** 2))[..., None]
    # A second, smaller light behind him: a black hoodie on a dark ground
    # vanishes without it.
    back = np.exp(-(((x - 1040) / 330) ** 2 + ((y - 330) / 300) ** 2))[..., None]
    rgb = dark + np.maximum(glow * 0.55, back * 0.42) * (np.array((235, 232, 226), np.float32) - dark)
    base = Image.fromarray(np.dstack([rgb, np.full(rgb.shape[:2] + (1,), 255.0)])
                           .clip(0, 255).astype(np.uint8), "RGBA")
    if LAPTOP.exists():
        lap = Image.open(LAPTOP).convert("RGBA")
        lap = lap.crop(lap.getchannel("A").getbbox())
        lap = lap.resize((760, int(lap.height * 760 / lap.width)), Image.LANCZOS)
        lap = on_screen(lap, white_screen(lap), screen_ui())
    else:
        lap, quad = drawn_laptop(640)
        lap = on_screen(lap, quad, screen_ui())
    shadow_paste(base, lap, (40, 690 - lap.height), blur=24, alpha=0.5)
    f = face_cut(face, 690)
    base.alpha_composite(f, (W - f.width + 40, H - f.height + 10))
    d = ImageDraw.Draw(base)
    hf = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Black.ttf", 92)
    d.text((44, 26), "SAFE TO", font=hf, fill=(255, 255, 255), stroke_width=0)
    d.text((44 + d.textlength("SAFE TO ", font=hf), 26), "DELETE?", font=hf, fill=RED)
    out.parent.mkdir(parents=True, exist_ok=True)
    base.convert("RGB").save(out, quality=92)
    return out


def short_cover(face: Path, out: Path) -> Path:
    """The Short's 1080x1920 cover from the same pieces, everything inside
    the 3:4 band TikTok's grid keeps (y 240-1680, `thumb.SAFE_TOP`)."""
    SW, SH = 1080, 1920
    y, x = np.mgrid[0:SH, 0:SW].astype(np.float32)
    dark = np.array((10, 10, 14), np.float32)
    glow = np.exp(-(((x - 520) / 520) ** 2 + ((y - 900) / 420) ** 2))[..., None]
    back = np.exp(-(((x - 760) / 360) ** 2 + ((y - 1360) / 360) ** 2))[..., None]
    rgb = dark + np.maximum(glow * 0.55, back * 0.42) * (np.array((235, 232, 226), np.float32) - dark)
    base = Image.fromarray(np.dstack([rgb, np.full(rgb.shape[:2] + (1,), 255.0)])
                           .clip(0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(base)
    hf = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Black.ttf", 150)
    for i, (word, col) in enumerate((("SAFE TO", (255, 255, 255)), ("DELETE?", RED))):
        d.text((SW / 2, 330 + i * 165), word, font=hf, fill=col, anchor="ma")
    # The laptop on the left, him below and right of it, his finger level
    # with its corner - his face never over the numbers.
    lap = Image.open(LAPTOP).convert("RGBA")
    lap = lap.crop(lap.getchannel("A").getbbox())
    lap = lap.resize((720, int(lap.height * 720 / lap.width)), Image.LANCZOS)
    lap = on_screen(lap, white_screen(lap), screen_ui())
    shadow_paste(base, lap, (10, 800), blur=24, alpha=0.5)
    f = face_cut(face, 820)
    base.alpha_composite(f, (SW - f.width + 40, 1700 - f.height))
    out.parent.mkdir(parents=True, exist_ok=True)
    base.convert("RGB").save(out, quality=92)
    return out


# --- his second laptop, the panel drawn on it (2026-12-03) ---------------------
#
# "Use the new laptop for the thumbnail, make the bg darker like in the Short.
# For the Short thumbnail improve the layout, I'm floating, my body should be on
# the bottom." ChatGPT drew this one whole, its words right, on a dark ground
# with a red and a green glow - so it is laid on ours by its light (`lighten`),
# its edges feathered, and no cut-out is needed.

PANEL = folder(NAME) / "assets/laptop-panel.webp"
NIGHT = (7, 8, 12)


def night(w: int, h: int, lights: list) -> Image.Image:
    """A near-black ground with a few soft lights: (x, y, radius, rgb)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    rgb = np.zeros((h, w, 3), np.float32) + np.array(NIGHT, np.float32)
    for lx, ly, r, col in lights:
        g = np.exp(-(((x - lx) ** 2 + (y - ly) ** 2) / (r * r)))[..., None]
        rgb += g * np.array(col, np.float32)
    rgb += np.random.default_rng(3).normal(0, 0.8, (h, w, 1))      # no banding
    return Image.fromarray(np.dstack([rgb, np.full((h, w, 1), 255.0)])
                           .clip(0, 255).astype(np.uint8), "RGBA")


# The laptop's outline in `PANEL` (1536x1024).
OUTLINE = [(95, 100), (101, 80), (130, 67), (1150, 96), (1174, 104), (1181, 122), (1223, 748),
           (1452, 888), (1453, 912), (1440, 916), (300, 953), (276, 942), (139, 812), (135, 776),
           (124, 768)]


def lay_laptop(base: Image.Image, width: int, xy: tuple) -> None:
    """The laptop itself solid; its red and green glow added to the ground as
    light. Its own dark backdrop is left out - blended in, it made a faint box."""
    im = Image.open(PANEL).convert("RGB")
    k = width / im.width
    im = im.resize((width, int(im.height * k)), Image.LANCZOS)
    w, h = im.size
    big = Image.new("L", (w * 4, h * 4), 0)
    ImageDraw.Draw(big).polygon([(x * k * 4, y * k * 4) for x, y in OUTLINE], fill=255)
    solid = np.asarray(big.resize((w, h), Image.LANCZOS)).astype(np.float32)[..., None] / 255
    part = np.asarray(im).astype(np.float32)
    # Only the coloured light: what one channel has over the greyest.
    light = np.clip(part - part.min(axis=2, keepdims=True) - 10, 0, 255)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    edge = np.minimum.reduce([xx / (0.06 * w), (w - 1 - xx) / (0.16 * w),
                              yy / (0.06 * h), (h - 1 - yy) / (0.06 * h)]).clip(0, 1)
    light *= (edge * edge * (3 - 2 * edge))[..., None]
    x0, y0 = xy
    bx0, by0 = max(0, x0), max(0, y0)
    bx1, by1 = min(base.width, x0 + w), min(base.height, y0 + h)
    cut = (slice(by0 - y0, by1 - y0), slice(bx0 - x0, bx1 - x0))
    under = np.asarray(base.crop((bx0, by0, bx1, by1)).convert("RGB")).astype(np.float32)
    mix = (under + light[cut]) * (1 - solid[cut]) + part[cut] * solid[cut]
    base.paste(Image.fromarray(mix.clip(0, 255).astype(np.uint8)), (bx0, by0))


def headline(base: Image.Image, rows: list, y: int, size: int, cx: int | None = None) -> None:
    d = ImageDraw.Draw(base)
    hf = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Black.ttf", size)
    for i, row in enumerate(rows):
        wide = sum(d.textlength(t, font=hf) for t, _ in row)
        x = 44 if cx is None else cx - wide / 2
        for t, col in row:
            d.text((x, y + i * size * 1.10), t, font=hf, fill=col)
            x += d.textlength(t, font=hf)


WHITE = (255, 255, 255)


# His fifth and sixth notes (2026-12-03): the laptop smaller; on the tall covers
# it stands at the bottom beside him, not in the air above ("make it make
# sense"), at the height his finger points. In the photo the finger aims up and
# his head leans, so he is turned upright (`TILT`) and sunk past the bottom edge
# to hide the turned cut.
TILT = 9.0


def stand(base: Image.Image, face: Path, height: int, off: int, sink: int) -> None:
    """Him on the bottom edge: `off` px past the right side, `sink` below it."""
    f = face_cut(face, height)
    f = f.rotate(TILT, resample=Image.BICUBIC, expand=True)
    x, y = base.width - f.width + off, base.height - f.height + sink
    base.alpha_composite(f.crop((max(0, -x), max(0, -y), min(f.width, base.width - x),
                                 min(f.height, base.height - y))), (max(0, x), max(0, y)))


def floor(base: Image.Image, width: int, xy: tuple) -> None:
    """A soft contact shadow under the laptop, so it stands instead of floats.
    On the lit floor `tall_night` puts below it."""
    k = width / 1536
    under = [(x * k + xy[0], y * k + xy[1]) for x, y in
             ((110, 800), (290, 975), (1460, 935), (1300, 800))]
    sh = Image.new("L", base.size, 0)
    ImageDraw.Draw(sh).polygon(under, fill=235)
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    base.paste(Image.new("RGBA", base.size, (0, 0, 0, 255)), (0, 14), sh)


def long_night(face: Path, out: Path) -> Path:
    base = night(W, H, [(960, 360, 340, (64, 66, 78))])
    lay_laptop(base, 755, (28, 206))
    stand(base, face, 690, 95, 122)
    headline(base, [[("SAFE TO ", WHITE), ("DELETE?", RED)]], 14, 88)
    base.convert("RGB").save(out, quality=93)
    return out


def swoop(base: Image.Image, pts: list, width: int) -> None:
    """A thick curved arrow through three points (a quadratic curve)."""
    (x0, y0), (x1, y1), (x2, y2) = pts
    q = 4
    lay = Image.new("L", (base.width * q // 2, base.height * q // 2), 0)
    d = ImageDraw.Draw(lay)
    k = q / 2
    cur = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * x1 + t * t * x2,
            (1 - t) ** 2 * y0 + 2 * (1 - t) * t * y1 + t * t * y2)
           for t in np.linspace(0, 1, 80)]
    for x, y in cur:
        r = width / 2
        d.ellipse([(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k], fill=255)
    ang = np.arctan2(y2 - y1, x2 - x1)
    L_ = width * 3.4
    for turn in (2.55, -2.55):
        ex, ey = x2 + L_ * np.cos(ang + turn), y2 + L_ * np.sin(ang + turn)
        for t in np.linspace(0, 1, 40):
            x, y, r = x2 + (ex - x2) * t, y2 + (ey - y2) * t, width / 2
            d.ellipse([(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k], fill=255)
    m = lay.resize(base.size, Image.LANCZOS)
    base.paste(Image.new("RGBA", base.size, WHITE + (255,)), (0, 0), m)


def tall_night(face: Path, out: Path, size: tuple, *, head: tuple, laptop: tuple,
               him: tuple, arrow_: list) -> Path:
    SW, SH = size
    base = night(SW, SH, [(760, SH - him[0] * 0.55, 460, (64, 66, 78)),
                          (330, SH - 20, 420, (44, 46, 56))])      # the floor it stands on
    floor(base, laptop[0], laptop[1:])
    lay_laptop(base, laptop[0], laptop[1:])
    stand(base, face, *him)
    headline(base, [[("SAFE TO", WHITE)], [("DELETE?", RED)]], head[0], head[1], SW // 2)
    if arrow_:
        swoop(base, arrow_, 20)
    base.convert("RGB").save(out, quality=93)
    return out


def youtube_short(face: Path, out: Path) -> Path:
    # The numbers end above y 1593: YouTube prints the views over the rest.
    return tall_night(face, out, (1080, 1920), head=(250, 205), laptop=(790, -44, 1300),
                      him=(985, 330, 152), arrow_=[(330, 786), (140, 960), (262, 1270)])


def tiktok(face: Path, out: Path) -> Path:
    """3:4, 1080x1440 - what TikTok's grid shows - laid out for it, so nothing
    is cut ("we also need a TikTok one which has smaller height and fits all the
    content inside")."""
    return tall_night(face, out, (1080, 1440), head=(40, 205), laptop=(790, -44, 912),
                      him=(880, 262, 138), arrow_=[(330, 566), (160, 680), (258, 884)])


def main() -> None:
    faces = [Path(p) for p in sys.argv[1:]] or [STAND_IN, STAND_IN]
    print(proof(faces[0], OUT / "long-proof.jpg"))
    print(alarm(faces[-1], OUT / "long-alarm.jpg"))
    print(laptop_cover(POINTING, OUT / "long-laptop.jpg"))
    print(short_cover(POINTING, OUT / "short-laptop.jpg"))
    print(long_night(POINTING, OUT / "long-night.jpg"))
    print(youtube_short(POINTING, OUT / "short-youtube.jpg"))
    print(tiktok(POINTING, OUT / "short-tiktok.jpg"))


if __name__ == "__main__":
    main()
