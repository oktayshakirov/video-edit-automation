"""Cover for ai-audiobooks (2026-11-27): his thoughtful cut-out between a red
"copied" hype card and a green card of his real covers, "NOT COPIED" behind.

Run: `PYTHONPATH=. .venv/bin/python projects/oktai-long/ai-audiobooks-cover.py`
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 720
FACE = Path.home() / "Movies/OktAI/faces/thoughtful-cutout.png"
BOOKS = Path.home() / "Coding/audio-book-automation/projects"
COVERS = [BOOKS / p for p in ("tinnitus/book/cover-3000.png", "crypto/book/cover.png",
                              "ai-content/book/cover-original.webp",
                              "job-search/book/cover-original.png")]
OUT = Path.home() / "Desktop/ai-audiobooks-long-thumb.jpg"
BLACK = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
DIN = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"
RED, GREEN, GOLD = (235, 64, 52), (74, 200, 120), (255, 219, 112)


def card(w, h, colour):
    c = Image.new("RGBA", (w, h), (18, 18, 24, 255))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=22, outline=colour + (255,), width=8)
    return c


def badge(d, cx, cy, ok):
    col = GREEN if ok else RED
    d.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], fill=col)
    if ok:
        d.line([(cx - 20, cy), (cx - 5, cy + 16), (cx + 22, cy - 16)], fill="white", width=10)
    else:
        d.line([(cx - 18, cy - 18), (cx + 18, cy + 18)], fill="white", width=10)
        d.line([(cx + 18, cy - 18), (cx - 18, cy + 18)], fill="white", width=10)


img = Image.new("RGB", (W, H), (8, 8, 11))
glow = Image.new("RGB", (W, H), (0, 0, 0))
ImageDraw.Draw(glow).ellipse([W / 2 - 380, 40, W / 2 + 380, 820], fill=(70, 58, 28))
img = Image.blend(img, glow.filter(ImageFilter.GaussianBlur(120)), 0.9)
d = ImageDraw.Draw(img)

# The word behind his head.
f = ImageFont.truetype(DIN, 230)
text = "NOT COPIED"
tw = d.textlength(text, font=f)
d.text(((W - tw) / 2, 10), text, font=f, fill=GOLD)

# Left: the hype, a copied bestseller, marked wrong.
L = card(330, 400, RED)
ld = ImageDraw.Draw(L)
ld.rectangle([30, 40, 300, 250], fill=(46, 46, 56))
ft = ImageFont.truetype(BLACK, 40)
ld.text((165, 100), "BEST\nSELLER", font=ft, fill=(210, 210, 220), anchor="mm", align="center")
ld.text((165, 205), "COPY  >  AI", font=ImageFont.truetype(DIN, 44), fill=GOLD, anchor="mm")
ld.text((165, 300), "$10,000", font=ImageFont.truetype(BLACK, 52), fill=RED, anchor="mm")
ld.text((165, 352), "PER MONTH?", font=ImageFont.truetype(DIN, 40), fill=(230, 230, 235), anchor="mm")
L = L.rotate(5, expand=True, resample=Image.BICUBIC)
img.paste(L, (40, 250), L)
badge(ImageDraw.Draw(img), 330, 270, False)

# Right: his real books, marked right.
R = card(330, 400, GREEN)
s = 140
for i, p in enumerate(COVERS):
    c = Image.open(p).convert("RGB").resize((s, s), Image.LANCZOS)
    R.paste(c, (20 + (i % 2) * (s + 10), 40 + (i // 2) * (s + 10)))
ImageDraw.Draw(R).text((165, 360), "MY OWN BOOKS", font=ImageFont.truetype(DIN, 42),
                       fill=GREEN, anchor="mm")
R = R.rotate(-5, expand=True, resample=Image.BICUBIC)
img.paste(R, (W - 40 - R.width, 250), R)
badge(ImageDraw.Draw(img), W - 330, 270, True)

# Him, in the middle, standing on the bottom edge.
face = Image.open(FACE).convert("RGBA")
face = face.crop(face.getchannel("A").getbbox())
k = 600 / face.height
face = face.resize((int(face.width * k), 600), Image.LANCZOS)
a = face.getchannel("A").filter(ImageFilter.GaussianBlur(1.2))
face.putalpha(a)
img.paste(face, ((W - face.width) // 2 + 10, H - face.height), face)

img.save(OUT, quality=92)
print(OUT)
