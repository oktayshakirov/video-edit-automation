"""Three beats for things that are made of words: a book, a body of
writing condensing into one, and two versions of a line side by side.

Built 2026-11-26 for OktAI's ai-audiobooks long form, from the editor's
notes on its draft: "the player component doesn't work well for audiobook
covers since they are square and being cropped inside a landscape box. Also
no time and link needed for them. Create a better placeholder for them. Add
some new reusable components and don't make all videos look identical."

* **`book`** - a square cover shown whole, swinging in on a slight 3D turn
  with a spine, a floor reflection and a glow, its title and facts beside it
  (chips, one per reveal). For any square artwork that is a product: an
  audiobook, an album, an app icon. Never cropped, never in a player.
* **`distill`** - many small cards (real article titles) flowing into one
  cover: a body of writing becoming one thing. One or two groups.
* **`diff`** - two versions of a line, word by word, with what only one
  of them has marked: red where it was wrong, green where it was right. A
  subtitle on the cover against the one in the form, a word as the voice
  said it against how it is said, a draft against the source.
"""

from __future__ import annotations

import difflib
import math
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from ...core.draw import ease_out, wrap
from .base import Beat, _display, _font, _smooth

RED = (235, 64, 52)
GREEN = (74, 200, 120)
INK = (236, 234, 240)
MUTED = (150, 148, 160)
GLASS = (22, 21, 28)


def _square(path, side: int) -> Image.Image:
    """A cover as an RGB square, whole: a non-square picture is fitted on
    its own blurred copy rather than cropped."""
    im = Image.open(path).convert("RGB")
    if abs(im.width - im.height) <= 4:
        return im.resize((side, side), Image.LANCZOS)
    back = im.resize((side, side), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
    k = side / max(im.size)
    fit = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))),
                    Image.LANCZOS)
    back.paste(fit, ((side - fit.width) // 2, (side - fit.height) // 2))
    return back


def _turned(face: Image.Image, angle: float, spine: float = 0.05) -> Image.Image:
    """The cover on a slight turn about its left edge, with a spine.

    A plain perspective warp: the right edge recedes (shorter, nearer the
    left) as `angle` grows. The spine is a darker strip on the left, drawn
    before the warp so it turns with the face.
    """
    s = face.width
    sp = max(6, int(s * spine))
    book = Image.new("RGB", (s + sp, s), (0, 0, 0))
    edge = face.crop((0, 0, max(2, sp), s)).resize((sp, s))
    edge = Image.blend(edge, Image.new("RGB", edge.size, (0, 0, 0)), 0.55)
    book.paste(edge, (0, 0))
    book.paste(face, (sp, 0))
    w, h = book.size
    a = math.radians(angle)
    shrink = 0.16 * math.sin(a)
    right = w * math.cos(a)
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    dst = np.float32([[0, 0], [right, h * shrink / 2], [right, h * (1 - shrink / 2)],
                      [0, h]])
    m = cv2.getPerspectiveTransform(src, dst)
    rgba = np.dstack([np.asarray(book), np.full((h, w), 255, np.uint8)])
    out = cv2.warpPerspective(rgba, m, (int(math.ceil(right)) + 1, h),
                              flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    return Image.fromarray(out, "RGBA")


_GLOWS: dict = {}


def _glow(size: tuple[int, int], centre: tuple[float, float], r: float,
          colour: tuple, alpha: float) -> Image.Image:
    """A soft round bloom of `colour`, as an RGBA layer (the falloff cached
    per place and size; only the strength is applied per frame)."""
    w, h = size
    key = (w, h, int(centre[0]) // 4, int(centre[1]) // 4, int(r))
    base = _GLOWS.get(key)
    if base is None:
        if len(_GLOWS) > 24:
            _GLOWS.clear()
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt((xx - centre[0]) ** 2 + (yy - centre[1]) ** 2) / max(r, 1.0)
        _GLOWS[key] = base = (np.clip(1.0 - d, 0, 1) ** 2).astype(np.float32)
    layer = np.zeros((h, w, 4), np.uint8)
    layer[..., :3] = colour
    layer[..., 3] = (base * 255 * min(1.0, max(0.0, alpha))).astype(np.uint8)
    return Image.fromarray(layer, "RGBA")


def _chip(text: str, size: int, colour: tuple, a: float) -> Image.Image:
    """A rounded outline pill with `text`, faded by `a`."""
    f = _font(size)
    tw = f.getlength(text)
    pw, ph = int(tw + size * 1.4), int(size * 1.85)
    im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([1, 1, pw - 2, ph - 2], radius=ph // 2,
                        fill=GLASS + (int(220 * a),),
                        outline=colour + (int(255 * a),), width=3)
    d.text((pw / 2, ph / 2), text, font=f, anchor="mm", fill=INK + (int(255 * a),))
    return im


class Book(Beat):
    """payload: (cover, title, note="", facts=(), kicker="").

    The cover and its words arrive on the first reveal; each fact (a chip:
    "14 chapters", "61:42") on the next ones. Landscape: the cover left, the
    words right. Portrait: the cover above, the words under it.
    """

    SWING = 0.9             # s: the turn from its arrival angle to rest
    FROM, REST = 34.0, 9.0  # degrees

    def __init__(self, cover, title: str, note: str = "", facts=(), kicker: str = "",
                 **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        if not Path(cover).exists():
            raise FileNotFoundError(f"book: no cover at {cover}")
        self.title, self.note, self.facts, self.kicker = title, note, list(facts), kicker
        W, H = self.frame.size
        self.side = int(W * 0.62) if self.portrait else int(H * 0.56)
        self.face = _square(cover, self.side)
        # The turned cover changes only over the swing: cache by tenth of a degree.
        self._turn: dict = {}

    def _book(self, angle: float) -> Image.Image:
        key = round(angle, 1)
        if key not in self._turn:
            if len(self._turn) > 40:
                self._turn.clear()
            self._turn[key] = _turned(self.face, angle)
        return self._turn[key]

    def content(self, out: Image.Image, f: float) -> None:
        W, H = self.frame.size
        t = self.at(f)
        e0 = self.due(0, 1 + len(self.facts), f)
        if e0 < 0:
            return
        r0 = self.reveals[0] if self.reveals else self.start
        swing = _smooth(min(1.0, max(0.0, (t - r0) / self.SWING)))
        angle = self.FROM + (self.REST - self.FROM) * swing
        bob = math.sin((t - r0) * 1.3) * 4.0
        book = self._book(angle)
        a = min(1.0, e0)

        if self.portrait:
            bx = (W - book.width) // 2
            by = int(H * 0.15)
        else:
            bx = int(W * 0.10)
            by = (H - self.side) // 2 - int(H * 0.03)
        by += int(round(bob + 40 * (1 - a)))

        # Glow, shadow, reflection, then the book.
        cx, cy = bx + book.width / 2, by + self.side / 2
        glow = _glow(out.size, (cx, cy - bob), self.side * 0.95, self.brand.primary,
                     0.20 * a)
        out.paste(glow, (0, 0), glow)
        shadow = Image.new("RGBA", out.size, (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rectangle(
            [bx + 26, by + 34, bx + book.width + 18, by + self.side + 30],
            fill=(0, 0, 0, int(150 * a)))
        shadow = shadow.filter(ImageFilter.GaussianBlur(28))
        out.paste(shadow, (0, 0), shadow)
        refl = book.transpose(Image.FLIP_TOP_BOTTOM).crop(
            (0, 0, book.width, int(self.side * 0.32)))
        ramp = np.linspace(0.22 * a, 0, refl.height, dtype=np.float32)[:, None]
        ra = (np.asarray(refl.getchannel("A")).astype(np.float32) * ramp).astype(np.uint8)
        refl.putalpha(Image.fromarray(ra))
        if by + self.side + 8 < H:
            out.paste(refl, (bx, by + self.side + 8), refl)
        if a < 1.0:
            book = book.copy()
            book.putalpha(book.getchannel("A").point(lambda v: int(v * a)))
        out.paste(book, (bx, by), book)

        # The words.
        d = ImageDraw.Draw(out, "RGBA")
        if self.portrait:
            x0, y, width = self.margin, by + self.side + int(H * 0.06), W - 2 * self.margin
            anchor_x = None
        else:
            x0 = bx + book.width + int(W * 0.06)
            width = W - x0 - self.margin
            y = None
            anchor_x = x0
        title_f = _display(int((64 if self.portrait else 58)))
        lines = wrap(d, self.title, title_f, width)
        note_f = _font(40 if self.portrait else 34)
        note_lines = wrap(d, self.note, note_f, width) if self.note else []
        kick_f = _font(30 if self.portrait else 26)
        chip_size = 32 if self.portrait else 28
        block = ((kick_f.size * 2.2 if self.kicker else 0)
                 + len(lines) * title_f.size * 1.18
                 + (len(note_lines) * note_f.size * 1.35 + 16 if note_lines else 0)
                 + (chip_size * 3.2 if self.facts else 0))
        if y is None:
            y = (H - block) / 2 - H * 0.02
        rise = 30 * (1 - a)
        x = anchor_x if anchor_x is not None else x0
        if self.kicker:
            kw = int(kick_f.getlength(self.kicker.upper()) + kick_f.size * 1.4)
            kh = int(kick_f.size * 1.7)
            d.rounded_rectangle([x, y + rise, x + kw, y + rise + kh], radius=kh // 2,
                                fill=self.brand.primary + (int(255 * a),))
            d.text((x + kw / 2, y + rise + kh / 2), self.kicker.upper(), font=kick_f,
                   anchor="mm", fill=(20, 16, 10, int(255 * a)))
            y += kick_f.size * 2.2
        for ln in lines:
            d.text((x, y + rise), ln, font=title_f, fill=INK + (int(255 * a),))
            y += title_f.size * 1.18
        if note_lines:
            y += 16
            for ln in note_lines:
                d.text((x, y + rise), ln, font=note_f, fill=MUTED + (int(255 * a),))
                y += note_f.size * 1.35
        if self.facts:
            y += chip_size * 0.9
            cx0 = x
            row_h = int(chip_size * 2.3)
            for i, fact in enumerate(self.facts):
                e = self.due(1 + i, 1 + len(self.facts), f)
                chip = _chip(fact, chip_size, self.brand.primary, max(0.0, min(1.0, e)))
                if cx0 + chip.width > x + width:
                    cx0, y = x, y + row_h
                if e >= 0:
                    out.paste(chip, (int(cx0), int(y + 18 * (1 - min(1.0, e)))), chip)
                cx0 += chip.width + 16


class Distill(Beat):
    """payload: (groups, title="") - groups is [(titles, cover, before, after)].

    The cards of every group arrive on the first reveal, scattered; on reveal
    `1 + g` group `g`'s cards flow into the middle of its half and its cover
    rises out of them. `before` / `after` are the counts under it ("96
    articles" -> "1 book").
    """

    CARDS = 16              # titles shown per group, at most

    def __init__(self, groups, title: str = "", **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.title = title
        self.groups = []
        rng = np.random.default_rng(7)
        W, H = self.frame.size
        n = len(groups)
        for g, (titles, cover, before, after) in enumerate(groups):
            if self.portrait and n == 4:
                # Four sources as a 2x2 (2026-11-27: "add also the AI slop book
                # ... we need 4 books 2x2 with this animation").
                region = (int(W / 2 * (g % 2)), int(H * (0.10 + 0.41 * (g // 2))),
                          int(W / 2), int(H * 0.33))
            elif self.portrait:
                # Stacked: two or three groups (a Short's drawn beat carries
                # no caption, so the whole height is theirs).
                step = 0.28 if n <= 2 else 0.29
                region = (0, int(H * (0.10 + step * g if n > 1 else 0.20)), W,
                          int(H * (0.22 if n <= 2 else 0.20)))
            else:
                # Clear of the long form's subtitles at the bottom.
                region = (int(W * g / n), int(H * 0.15), int(W / n), int(H * 0.64))
            side = int(min(region[2], region[3]) * (0.50 if self.portrait else 0.52))
            face = _square(cover, side)
            # A phone has a third of the room: nine cards, not sixteen.
            per = self.CARDS if not self.portrait else (6 if n == 4 else 9)
            cards = self._cards(titles[:per], region, rng, cols=2 if (self.portrait and n == 4) else 3)
            self.groups.append((region, face, cards, before, after))

    def _cards(self, titles, region, rng, cols: int = 3):
        """Each title as a small glass card, with its scattered place."""
        rx, ry, rw, rh = region
        size = 22 if self.portrait else 19
        f = _font(size)
        rows = max(1, math.ceil(len(titles) / cols))
        cw, chh = rw / cols, rh / rows
        made = []
        d0 = ImageDraw.Draw(Image.new("RGB", (8, 8)))
        for i, text in enumerate(titles):
            lines = wrap(d0, text, f, cw * 0.80)
            if len(lines) > 2:              # a long title ends on an ellipsis
                lines = lines[:2]
                lines[1] = lines[1].rstrip(" :,") + "..."
            w = int(max(f.getlength(l) for l in lines) + size * 1.4)
            h = int(len(lines) * size * 1.3 + size * 1.0)
            card = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            d = ImageDraw.Draw(card)
            d.rounded_rectangle([0, 0, w - 1, h - 1], radius=10, fill=GLASS + (235,),
                                outline=self.brand.primary + (120,), width=2)
            for k, l in enumerate(lines):
                d.text((size * 0.7, size * 0.5 + k * size * 1.3), l, font=f, fill=INK)
            c, r = i % cols, i // cols
            x = rx + c * cw + (cw - w) / 2 + rng.uniform(-cw * 0.08, cw * 0.08)
            y = ry + r * chh + (chh - h) / 2 + rng.uniform(-chh * 0.12, chh * 0.12)
            made.append((card, x, y, rng.uniform(-5, 5), rng.uniform(0, 0.35)))
        return made

    def _smoke(self, out: Image.Image, cx: float, cy: float, size: int,
               p: float, seed: int) -> None:
        """Soft puffs billowing out from the cover's place and thinning away
        while it forms (`p` 0.35-1.0)."""
        k = (p - 0.35) / 0.65
        if k <= 0 or k >= 1:
            return
        if not hasattr(self, "_puffs"):
            self._puffs = {}
        if seed not in self._puffs:
            rng = np.random.default_rng(31 + seed)
            self._puffs[seed] = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.25, 0.75),
                                  rng.uniform(0.18, 0.32), rng.uniform(0.6, 1.0))
                                 for _ in range(14)]
        W, H = out.size
        layer = Image.new("RGBA", out.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        grow = ease_out(k)
        for ang, dist, rad, bright in self._puffs[seed]:
            r = size * rad * (0.6 + 0.9 * grow)
            px = cx + math.cos(ang) * size * dist * (0.4 + 0.8 * grow)
            py = cy + math.sin(ang) * size * dist * (0.4 + 0.8 * grow) - size * 0.12 * grow
            a = int(110 * bright * math.sin(k * math.pi))
            g = int(170 + 60 * bright)
            d.ellipse([px - r, py - r, px + r, py + r], fill=(g, g, g + 8, a))
        layer = layer.filter(ImageFilter.GaussianBlur(max(6, size * 0.09)))
        out.paste(layer, (0, 0), layer)

    def content(self, out: Image.Image, f: float) -> None:
        W, H = self.frame.size
        self.heading(out, self.title, f)
        n = 1 + len(self.groups)
        e0 = self.due(0, n, f)
        if e0 < 0:
            return
        d = ImageDraw.Draw(out, "RGBA")
        count_f = _display(40 if self.portrait else 36)
        for g, (region, face, cards, before, after) in enumerate(self.groups):
            rx, ry, rw, rh = region
            cx, cy = rx + rw / 2, ry + rh / 2
            p = self.span_p(1 + g, f, lead=0.05, cap=1.6) if (
                self.reveals and len(self.reveals) > 1 + g) else _smooth(
                (self.at(f) - self.start - self.hold * (0.35 + 0.3 * g)) / 1.2)
            for card, x, y, rot, lag in cards:
                q = _smooth(min(1.0, max(0.0, (p - lag * 0.6) / (1 - lag * 0.6))))
                arrive = min(1.0, e0 + lag * 0.0)
                k = 1.0 - 0.85 * q
                if k <= 0.16:
                    continue
                im = card.rotate(rot * (1 - q), resample=Image.BICUBIC, expand=True)
                im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))),
                               Image.LANCZOS)
                alpha = arrive * (1.0 - _smooth(max(0.0, (q - 0.7) / 0.3)))
                if alpha < 1.0:
                    im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
                px = x + (cx - (x + card.width / 2)) * q + card.width * (1 - k) / 2
                py = y + (cy - (y + card.height / 2)) * q + card.height * (1 - k) / 2
                out.paste(im, (int(px), int(py + 20 * (1 - arrive))), im)
            # Smoke where the cards meet (2026-11-27, his review: "slight
            # smoke on the transition for better effect on each cover").
            self._smoke(out, cx, cy, face.width, p, g)
            # The cover rises out of the cards as they arrive.
            c = _smooth(max(0.0, (p - 0.45) / 0.55))
            if c > 0:
                s = int(face.width * (0.55 + 0.45 * ease_out(c)))
                im = face.resize((s, s), Image.LANCZOS).convert("RGBA")
                im.putalpha(int(255 * min(1.0, c * 1.6)))
                glow = _glow(out.size, (cx, cy), face.width * 0.9, self.brand.primary,
                             0.25 * c)
                out.paste(glow, (0, 0), glow)
                out.paste(im, (int(cx - s / 2), int(cy - s / 2)), im)
                d.rectangle([cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2],
                            outline=self.brand.primary + (int(200 * c),), width=3)
            # The count under it: before, then after.
            label = after if p > 0.6 else before
            la = e0 if p <= 0.5 else min(1.0, abs(p - 0.55) / 0.05)
            col = self.brand.primary if p > 0.6 else INK
            d.text((cx, ry + rh + (30 if not self.portrait else 10)), label.upper(),
                   font=count_f, anchor="ma", fill=col + (int(255 * min(1.0, la)),))


class Diff(Beat):
    """payload: (rows, title="", kinds=("wrong", "right")) - rows is
    [(label, text), (label, text)].

    Each row arrives on its own reveal, word by word in grey. Once both are
    up, the words only one row has light up: the first row's in its mark's
    colour (red for "wrong"), the second's in its own (green for "right").
    Words split on spaces and hyphens, so a respelling "TIN-ih-duss" against
    "TIN-ih-tus" marks the one syllable.
    """

    LIGHT = 0.55            # s after the second row before the marks light

    def __init__(self, rows, title: str = "", kinds=("wrong", "right"), **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.title = title
        self.rows = [(lab, self._tokens(text)) for lab, text in rows]
        self.colours = [RED if m == "wrong" else GREEN if m == "right" else
                        self.brand.primary for m in kinds]
        a, b = ([t.lower().strip(",.") for t, _ in r[1]] for r in self.rows[:2])
        sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
        only_a, only_b = set(range(len(a))), set(range(len(b)))
        for blk in sm.get_matching_blocks():
            for k in range(blk.size):
                only_a.discard(blk.a + k)
                only_b.discard(blk.b + k)
        self.only = [only_a, only_b]

    @staticmethod
    def _tokens(text: str) -> list[tuple[str, str]]:
        """Words with the separator that follows each (" " or "-")."""
        out, cur = [], ""
        for ch in text:
            if ch in " -":
                if cur:
                    out.append((cur, ch))
                cur = ""
            else:
                cur += ch
        if cur:
            out.append((cur, ""))
        return out

    def content(self, out: Image.Image, f: float) -> None:
        W, H = self.frame.size
        top = self.heading(out, self.title, f)
        d = ImageDraw.Draw(out, "RGBA")
        size = 50 if self.portrait else 46
        if max(len(r[1]) for r in self.rows) <= 4:
            size = int(size * 1.9)          # a word or two: set them big
        wf = _display(size) if size > 60 else _font(size)
        lab_f = _font(30 if self.portrait else 26)
        x0, width = self.margin, W - 2 * self.margin
        n = len(self.rows)
        t = self.at(f)
        rv = self.reveals or []
        light_at = (rv[min(1, len(rv) - 1)] if rv else self.start + self.hold * 0.4) + self.LIGHT
        if self.marks:
            light_at = self.marks[0]
        lit = _smooth((t - light_at) / 0.45) if t >= light_at else 0.0

        # Lay out every row first, to centre the block.
        laid, total = [], 0
        for lab, toks in self.rows:
            lines, line, lw = [], [], 0.0
            for i, (w, sep) in enumerate(toks):
                ww = wf.getlength(w)
                gap = wf.getlength(" ") if sep == " " else wf.getlength("-")
                if line and lw + ww > width - 60:
                    lines.append(line)
                    line, lw = [], 0.0
                line.append((i, w, sep, lw, ww))
                lw += ww + gap
            if line:
                lines.append(line)
            h = int(lab_f.size * 2.0 + len(lines) * size * 1.42 + 40)
            laid.append((lab, lines, h))
            total += h + 36
        y = max(top, (H - total) / 2)
        for r, (lab, lines, h) in enumerate(laid):
            e = self.due(r, n, f)
            if e < 0:
                y += h + 36
                continue
            a = min(1.0, e)
            rise = 24 * (1 - a)
            colour = self.colours[r] if r < len(self.colours) else self.brand.primary
            d.rounded_rectangle([x0, y + rise, x0 + width, y + h + rise], radius=18,
                                fill=GLASS + (int(225 * a),),
                                outline=(colour if lit > 0 else MUTED) + (int(150 * a),),
                                width=2)
            d.text((x0 + 30, y + 22 + rise), lab.upper(), font=lab_f,
                   fill=(colour if lit > 0 else self.brand.primary) + (int(255 * a),))
            ly = y + 22 + lab_f.size * 1.8 + rise
            # Words arrive left to right across the row's own arrival.
            count = sum(len(l) for l in lines)
            k = 0
            for line in lines:
                for i, w, sep, lx, ww in line:
                    wa = min(1.0, max(0.0, e * 2.2 - k / max(count, 1)))
                    k += 1
                    if wa <= 0:
                        continue
                    x = x0 + 30 + lx
                    diff = i in self.only[r] if r < 2 else False
                    if diff and lit > 0:
                        pad = size * 0.12
                        d.rounded_rectangle([x - pad, ly - pad * 0.4, x + ww + pad,
                                             ly + size * 1.18],
                                            radius=8, fill=colour + (int(70 * lit * wa),))
                        d.line([x, ly + size * 1.12, x + (ww * lit), ly + size * 1.12],
                               fill=colour + (int(255 * wa),), width=4)
                    fill = (tuple(int(INK[c] * (1 - lit) + colour[c] * lit)
                                  for c in range(3)) if diff else
                            tuple(int(INK[c] * (1 - 0.35 * lit) + MUTED[c] * 0.35 * lit)
                                  for c in range(3)))
                    d.text((x, ly), w, font=wf, fill=fill + (int(255 * wa),))
                    if sep == "-":
                        d.text((x + ww, ly), "-", font=wf, fill=MUTED + (int(255 * wa),))
                ly += size * 1.42
            y += h + 36
