"""A second cover for ai-audiobooks (2026-12-02), to replace "CREATE. DON'T COPY."

His note: "it's generally good but maybe we just change the text create
don't copy which looks the same as the first video. I want to avoid making
all videos have similar thumbnails and test what works." The first two
OktAI covers share one formula (white headline on a red plate, his face
thinking, cards on black); this one is the opposite on every axis:

* a warm light ground, not black;
* the proof, not the argument: all five real audiobook covers fanned like a
  hand of cards over a player bar with their real total (57:34 + 63:44 +
  62:49 + 61:42 + 50:21 = 4 h 56 min);
* I MADE [5] AUDIOBOOKS - a claim with a number; the title ("How to Make an
  Audiobook With AI (Without Copying)") is the search phrase and the method;
* his face happy, headphones on (asked for 2026-12-02) - until then his
  "thoughtful" cut-out stands in.

The video is 44% search traffic (`videos-performance` 2026-12-02); swap
the cover in Studio's Test & Compare against the current one, not blind.

Run: `PYTHONPATH=. .venv/bin/python projects/oktai-long/ai-audiobooks-cover-v2.py [face.png]`
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from video_automation.oktai.build import FACES, folder  # noqa: E402

W, H = 1280, 720
BOOKS = Path.home() / "Coding/audio-book-automation/projects"
COVERS = [BOOKS / p for p in ("tinnitus/book/cover-3000.png", "crypto/book/cover.png",
                              "ai-content/book/cover-original.webp",
                              "job-search/book/cover-original.png",
                              "diogenes/book/cover-original.png")]
STAND_IN = FACES / "thoughtful-cutout.png"
OUT = folder("ai-audiobooks") / "covers/long-v2.jpg"
BLACK = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
SF = "/System/Library/Fonts/SFNS.ttf"
ORANGE = (255, 120, 40)


def sf(size, weight="Bold"):
    f = ImageFont.truetype(SF, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def shadowed(base, im, xy, blur=16, alpha=0.4, dy=12):
    pad = blur * 3
    sh = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh.paste((40, 25, 10, 255), (pad, pad), im.getchannel("A").point(lambda v: int(v * alpha)))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)), (xy[0] - pad, xy[1] - pad + dy))
    base.alpha_composite(im, xy)


def book(path: Path, s: int) -> Image.Image:
    c = Image.open(path).convert("RGB").resize((s, s), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", (s, s), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, s - 1, s - 1], 14, fill=255)
    c.putalpha(m)
    return c


def player(w: int) -> Image.Image:
    h = 92
    p = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 46, fill=(255, 255, 255, 255))
    d.ellipse([16, 14, 80, 78], fill=ORANGE + (255,))
    d.polygon([(40, 30), (40, 62), (66, 46)], fill=(255, 255, 255))
    d.text((100, 22), "5 books  ·  4 h 56 min", font=sf(32, "Heavy"), fill=(25, 22, 20))
    d.rounded_rectangle([100, 62, w - 30, 70], 4, fill=(236, 230, 222))
    d.rounded_rectangle([100, 62, 100 + int((w - 130) * 0.62), 70], 4, fill=ORANGE + (255,))
    return p


def build(face: Path, out: Path) -> Path:
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r2 = (x / W - 0.35) ** 2 + (y / H - 0.55) ** 2
    bg = np.dstack([252 - 30 * r2, 244 - 36 * r2, 230 - 44 * r2, np.full_like(r2, 255)])
    base = Image.fromarray(bg.clip(0, 255).astype(np.uint8), "RGBA")

    # The five covers, fanned from a point under them.
    s = 270
    cx, cy = 440, 1180
    for i, p in enumerate(COVERS):
        ang = (i - 2) * 13
        im = book(p, s).rotate(-ang, resample=Image.BICUBIC, expand=True)
        import math
        rad = math.radians(ang)
        px = cx + 800 * math.sin(rad) - im.width / 2
        py = cy - 800 * math.cos(rad) - im.height / 2
        shadowed(base, im, (int(px), int(py)))
    shadowed(base, player(520), (110, 600), alpha=0.25)

    f = Image.open(face).convert("RGBA")
    f = f.crop(f.getchannel("A").getbbox())
    f = f.resize((int(f.width * 690 / f.height), 690), Image.LANCZOS)
    base.alpha_composite(f, (W - f.width + 60, H - f.height + 20))

    d = ImageDraw.Draw(base)
    hf = ImageFont.truetype(BLACK, 84)
    d.text((44, 26), "I MADE", font=hf, fill=(25, 22, 20))
    d.text((44 + d.textlength("I MADE ", font=hf), 26), "5", font=hf, fill=ORANGE)
    d.text((44, 120), "AUDIOBOOKS", font=hf, fill=(25, 22, 20))
    out.parent.mkdir(parents=True, exist_ok=True)
    base.convert("RGB").save(out, quality=92)
    return out


if __name__ == "__main__":
    print(build(Path(sys.argv[1]) if len(sys.argv) > 1 else STAND_IN, OUT))
