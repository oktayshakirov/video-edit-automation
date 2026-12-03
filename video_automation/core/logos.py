"""Round logo badges for the tools and platforms a video names
(2026-11-21: "when talking about TikTok, Instagram or other software, show
the logos").

    PYTHONPATH=. .venv/bin/python tools/oktai_logos.py      # all of them
    logos.path("claude")                                    # in a script

Writes `assets/brand/logos/<slug>.png`, 512 px, transparent outside the
circle, so a `logos` beat (`Shot(graphic="logos", payload=([LOGO("claude"),
...], "TITLE"))`) can line them up. Three sources, in this order:

* **The portfolio's own badges** (`~/Coding/portfolio/assets/images`):
  Claude, n8n, OpenAI (Whisper), GitHub, Docker, Node, Next.js, Figma.
* **Ionicons** (MIT, vendored in the portfolio): TikTok and Instagram glyphs,
  set on their brand colours here.
* **Drawn here** where no file exists on this machine: YouTube's play
  button, Facebook's "f", and plain name badges for Python, FFmpeg, Pexels,
  Playwright and Kokoro. A name badge is honest - it says the name in the
  brand's colour, it does not imitate a mark. Swap in an official file by
  saving it under the same slug.
"""

from __future__ import annotations

from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "assets/brand/logos"
PORTFOLIO = Path.home() / "Coding/portfolio/assets"
IONICONS = PORTFOLIO / "vendor/ionicons/svg"

COPY = {"claude": "claude", "n8n": "n8n", "openai": "openai", "github": "git",
        "docker": "docker", "node": "node", "nextjs": "next", "figma": "figma"}


def _svg_path(name: str) -> str:
    s = (IONICONS / f"logo-{name}.svg").read_text()
    return s[s.index("<path"):s.rindex("</svg>")]


def _badges() -> dict[str, str]:
    """slug -> HTML of the badge's inner circle (512x512)."""
    tik = _svg_path("tiktok").replace("<path", "<path fill='{c}'")
    ig = _svg_path("instagram")
    return {
        "tiktok": f"""<div class=c style="background:#000">
          <svg viewBox="0 0 512 512" style="position:absolute;width:56%;left:23%;top:22%">
          <g transform="translate(-9,-7)">{tik.format(c='#25F4EE')}</g>
          <g transform="translate(9,7)">{tik.format(c='#FE2C55')}</g>
          {tik.format(c='#fff')}</svg></div>""",
        "instagram": f"""<div class=c style="background:radial-gradient(circle at 30% 107%,
          #fdf497 0%, #fdf497 5%, #fd5949 45%, #d6249f 60%, #285AEB 90%)">
          <svg viewBox="0 0 512 512" style="position:absolute;width:58%;left:21%;top:21%;
          fill:#fff">{ig}</svg></div>""",
        "youtube": """<div class=c style="background:#fff">
          <div style="position:absolute;left:21%;top:31%;width:58%;height:40%;
          background:#FF0000;border-radius:22%"></div>
          <div style="position:absolute;left:44%;top:40%;width:0;height:0;
          border-left:68px solid #fff;border-top:40px solid transparent;
          border-bottom:40px solid transparent"></div></div>""",
        "facebook": """<div class=c style="background:#1877F2">
          <span style="position:absolute;left:0;right:0;bottom:-12%;text-align:center;
          font:800 400px 'Helvetica Neue',Arial;color:#fff">f</span></div>""",
        "python": """<div class=c style="background:#1e1e24">
          <span class=w style="color:#FFD43B">py<b style="color:#4B8BBE">thon</b></span></div>""",
        "ffmpeg": """<div class=c style="background:#0f1a0f">
          <span class=w style="color:#5cb85c">FFmpeg</span></div>""",
        "pexels": """<div class=c style="background:#05A081">
          <span class=w style="color:#fff">Pexels</span></div>""",
        "playwright": """<div class=c style="background:#1e1e24">
          <span class=w style="color:#2EAD33;font-size:86px">Playwright</span></div>""",
        "kokoro": """<div class=c style="background:#14141a;border:10px solid #ffdb70;box-sizing:border-box">
          <span class=w style="color:#ffdb70">Kokoro</span></div>""",
        # The audiobook stores (ai-audiobooks, 2026-11-26): drawn marks, as
        # for the tools above - the brands' own colours, no downloaded art.
        "spotify": """<div class=c style="background:#1DB954">
          <svg viewBox="0 0 512 512" style="position:absolute;width:62%;left:19%;top:21%">
          <g fill="none" stroke="#000" stroke-linecap="round">
          <path d="M96 190 Q256 130 416 205" stroke-width="44"/>
          <path d="M120 285 Q256 235 392 296" stroke-width="36"/>
          <path d="M145 370 Q256 332 366 380" stroke-width="30"/></g></svg></div>""",
        "google-play": f"""<div class=c style="background:#fff">
          <svg viewBox="0 0 512 512" style="position:absolute;width:56%;left:24%;top:22%">
          {_svg_path("google-playstore").replace("<path", "<path fill='#01875f'")}</svg></div>""",
        "authors-republic": """<div class=c style="background:#1b2a4a">
          <span class=w style="color:#fff;font-size:84px;line-height:1.0">Author's<br>
          <b style="color:#f2b84b">Republic</b></span></div>""",
        "macbook": """<div class=c style="background:#f2f2f5">
          <svg viewBox="0 0 512 512" style="position:absolute;width:86%;left:7%;top:7%">
          <rect x="86" y="120" width="340" height="220" rx="18" fill="#2b2b33"
                stroke="#3a3a44" stroke-width="14"/>
          <rect x="112" y="146" width="288" height="168" rx="6" fill="#0d0d12"/>
          <path d="M40 360 H472 L448 392 H64 Z" fill="#8d8d96"/>
          <rect x="224" y="360" width="64" height="10" rx="5" fill="#8d8d96"/>
          <text x="256" y="252" text-anchor="middle" font-family="Helvetica Neue,Arial"
                font-weight="700" font-size="58" fill="#FFD43B">py</text>
          </svg></div>""",
        "chatgpt": """<div class=c style="background:#10a37f">
          <span class=w style="color:#fff;font-size:92px">ChatGPT</span></div>""",
        # The storage video (clean-storage, 2026-12-01): the two systems and
        # the developer tools it names. Ionicons' Apple and Android glyphs;
        # name badges for the rest, as above.
        "apple": f"""<div class=c style="background:#f2f2f5">
          <svg viewBox="0 0 512 512" style="position:absolute;width:54%;left:23%;top:20%;
          fill:#1d1d1f">{_svg_path("apple")}</svg></div>""",
        "android": f"""<div class=c style="background:#1e2a1e">
          <svg viewBox="0 0 512 512" style="position:absolute;width:58%;left:21%;top:21%;
          fill:#3DDC84">{_svg_path("android")}</svg></div>""",
        "windows": """<div class=c style="background:#0f1b2d">
          <div style="position:absolute;left:27%;top:27%;width:22%;height:22%;background:#00a4ef"></div>
          <div style="position:absolute;left:51%;top:27%;width:22%;height:22%;background:#00a4ef"></div>
          <div style="position:absolute;left:27%;top:51%;width:22%;height:22%;background:#00a4ef"></div>
          <div style="position:absolute;left:51%;top:51%;width:22%;height:22%;background:#00a4ef"></div>
          </div>""",
        "xcode": """<div class=c style="background:#0d1b2e">
          <span class=w style="color:#4fb3ff">Xcode</span></div>""",
        "android-studio": """<div class=c style="background:#1e2a1e">
          <span class=w style="color:#3DDC84;font-size:80px;line-height:1.0">Android<br>
          <b style="color:#fff">Studio</b></span></div>""",
    }


PAGE = """<!doctype html><html><head><meta charset=utf-8><style>
html,body{{margin:0;background:transparent}}
.c{{position:relative;width:512px;height:512px;border-radius:50%;overflow:hidden}}
.w{{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;
   font:700 108px 'Helvetica Neue',Arial;letter-spacing:-2px}}
.w b{{font-weight:700}}
</style></head><body>{inner}</body></html>"""


def build() -> list[Path]:
    from PIL import Image
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    made = []
    for slug, src in COPY.items():
        p = PORTFOLIO / "images" / f"{src}.webp"
        if p.exists():
            _crisp(Image.open(p)).save(OUT / f"{slug}.png")
            made.append(OUT / f"{slug}.png")
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        page = b.new_page(viewport={"width": 512, "height": 512})
        for slug, inner in _badges().items():
            page.set_content(PAGE.format(inner=inner))
            out = OUT / f"{slug}.png"
            page.locator(".c").screenshot(path=str(out), omit_background=True)
            made.append(out)
        b.close()
    return made


SIZE = 1024


def _crisp(im):
    """A portfolio badge at `SIZE`, with clean edges.

    **Why (2026-11-23, the editor on the Claude logo full screen: "the
    quality is bad that way"):** the portfolio's files are 200 px; scaled to
    512 and then up again by the beat, the edges went soft and stepped. Each
    colour's outline is re-drawn instead of stretched: the image is scaled
    up, and every channel's alpha is blurred and cut back to a hard edge, so
    a curve comes out a curve at any size.
    """
    from PIL import Image, ImageFilter
    im = im.convert("RGBA")
    k = SIZE / max(im.size)
    big = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))),
                    Image.BICUBIC)
    a = big.getchannel("A").filter(ImageFilter.GaussianBlur(k * 0.6))
    a = a.point(lambda v: 255 if v >= 128 else 0)
    bb = a.getbbox()
    if bb and abs((bb[2] - bb[0]) - (bb[3] - bb[1])) < k * 12:
        # A round badge: a true circle on the shape's bounds, not the
        # source's slightly flattened one.
        from PIL import ImageDraw
        a = Image.new("L", a.size, 0)
        ImageDraw.Draw(a).ellipse(bb, fill=255)
    a = a.filter(ImageFilter.GaussianBlur(1.2))
    # The fill inside: the bicubic colours, with the light marks on a badge
    # (Claude's spark) cut to a hard edge the same way.
    rgb = big.convert("RGB")
    light = rgb.convert("L").filter(ImageFilter.GaussianBlur(k * 0.5))
    hard = light.point(lambda v: 255 if v >= 200 else 0).filter(ImageFilter.GaussianBlur(1.2))
    fill = Image.composite(Image.new("RGB", rgb.size, (255, 250, 245)), rgb, hard)
    out = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    fill.putalpha(a)
    out.paste(fill, ((SIZE - fill.width) // 2, (SIZE - fill.height) // 2), fill)
    return out


def path(slug: str) -> Path:
    """The badge file for a project's `logos` payload."""
    p = OUT / f"{slug}.png"
    if not p.exists():
        build()
    return p

