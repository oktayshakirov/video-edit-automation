"""Story beats: the moments between the facts, drawn so the video does not
look like every other one.

Built 2026-11-27 from the editor's review of the ai-audiobooks cut ("use
more relevant graphics", "we can sometimes create also funny screens ...
jokes and memes", "some youtubers ... text on the screen showing the
captions in a bigger, more cinematic way"). Each is general - a channel
fills it with its own words and pictures - and each lays out in 9:16 too.

* **`ask`** - a question being asked: a big animated emoji (a detective, a
  thinking face) and the question typing itself under a magnifying lens.
* **`playtime`** - how long something plays: one track cut into segments by
  each item's real length, a cover over each, a playhead sweeping it and a
  clock counting up to the total.
* **`shelf`** - things that are each one of a kind: sealed cards first (a
  unique waveform, "1 OF 1"), then each turns over to its cover.
* **`drop`** - where something goes out to: the products on a shelf, the
  platforms' badges dropping onto it with a thud and a bounce.
* **`chat`** - a conversation, messenger style: avatars, bubbles, typing
  dots - for the human moments ("fix it pls").
* **`tiles`** - three or four facts as square tiles: an emoji, a big value,
  a small label.
* **`ratio`** - "half" against "one in ten": rows of ten people, the share
  lit.
* **`say`** - the spoken line as big cinematic type, word by word, one word
  in gold - for the dramatic line with no better picture.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from ...core.draw import ease_out, wrap
from .base import Beat, _display, _font, _smooth
from .book import GLASS, GREEN, INK, MUTED, RED, _glow, _square


def _emoji(char: str, size: int, t: float | None = None) -> Image.Image | None:
    from ...core.vertical import emoji_image
    try:
        return emoji_image(char, size, t)
    except Exception:                       # noqa: BLE001 - a glyph not in the font
        return None


def _back(ease: float) -> float:
    """Ease out with a small overshoot - a pop."""
    p = min(1.0, max(0.0, ease))
    c = 1.70158
    return 1 + (c + 1) * (p - 1) ** 3 + c * (p - 1) ** 2


def _fade(im: Image.Image, a: float) -> Image.Image:
    if a >= 1.0:
        return im
    im = im.copy()
    im.putalpha(im.getchannel("A").point(lambda v: int(v * max(0.0, a))))
    return im


def _circle(path, size: int) -> Image.Image:
    """A picture as a round avatar."""
    im = Image.open(path).convert("RGBA")
    side = min(im.size)
    im = im.crop(((im.width - side) // 2, (im.height - side) // 2,
                  (im.width + side) // 2, (im.height + side) // 2))
    im = im.resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size - 1, size - 1], fill=255)
    a = Image.fromarray(np.minimum(np.asarray(im.getchannel("A")), np.asarray(mask)))
    im.putalpha(a)
    return im


# ---------------------------------------------------------------------------

class Ask(Beat):
    """payload: (emoji, question, note="")."""

    TYPE = 1.3              # s the question takes to type

    def __init__(self, emoji: str, question: str, note: str = "", plain: bool = False,
                 sound: bool = True, **kw):
        # `sound`: read by the build - False drops the pop under the icon (2026-12-09).
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.char, self.question, self.note = emoji, question, note
        # `plain`: a smaller icon and the question typed, no lens over it
        # (2026-12-07, his review: "smaller icon, no magnifier effect, just
        # the sentence reveal").
        self.plain = plain

    def content(self, out: Image.Image, f: float) -> None:
        W, H = self.frame.size
        t = self.at(f)
        # From the shot's own start when it arrives before its line
        # (`Shot.lead_in`) - otherwise the same as the first caption.
        r0 = min((self.reveals or [self.start])[0], self.start + 0.15)
        e = (t - r0) / 0.55
        if e < 0:
            return
        size = int(W * 0.30) if self.portrait else int(H * 0.30)
        cy_emoji = H * (0.32 if self.portrait else 0.33)
        if self.plain:
            size = int(size * 0.6)
            cy_emoji = H * (0.38 if self.portrait else 0.40)
        s = max(0.05, _back(e))
        if str(self.char).lower().endswith((".png", ".jpg")):
            # A logo in the emoji's place, unframed (2026-12-09: "instead of the
            # emoji add claude icon").
            cache = self.__dict__.setdefault("_picc", {})
            if "im" not in cache:
                pic = Image.open(str(self.char)).convert("RGBA")
                pic.thumbnail((size, size), Image.LANCZOS)
                cache["im"] = pic
            pic = cache["im"]
            im = pic if s > 0.999 else pic.resize(
                (max(1, int(pic.width * s)), max(1, int(pic.height * s))), Image.BICUBIC)
        elif str(self.char).lower().endswith((".gif", ".webp")):
            # A GIF in the emoji's place (2026-12-02: "instead of the
            # thinking emoji add the confused thinking gif").
            from .scene import _framed, _gif_frames
            frames, durs = _gif_frames(str(self.char))
            k, acc, el = 0, durs[0], (t - r0) % sum(durs)
            while acc <= el and k < len(durs) - 1:
                k += 1
                acc += durs[k]
            gw = int(W * (0.72 if self.portrait else 0.30))
            key = ("askgif", k, gw)
            cache = self.__dict__.setdefault("_gifc", {})
            if key not in cache:
                fr = frames[k]
                cache[key] = _framed(fr.resize((gw, int(fr.height * gw / fr.width)),
                                               Image.LANCZOS), int(16 * W / 1920), 5)
            g = cache[key]
            if s < 0.999:
                g = g.resize((max(1, int(g.width * s)), max(1, int(g.height * s))), Image.BICUBIC)
            cyg = H * (0.30 if self.portrait else 0.31)
            out.paste(g, (int(W / 2 - g.width / 2), int(cyg - g.height / 2)), g)
            im = None
        else:
            im = _emoji(self.char, max(8, int(size * s)), t - r0)
        if im is not None:
            bob = math.sin((t - r0) * 2.2) * 6
            out.paste(im, (int(W / 2 - im.width / 2),
                           int(cy_emoji - im.height / 2 + bob)), im)

        # The question, typed.
        d = ImageDraw.Draw(out, "RGBA")
        font = _display(66 if self.portrait else 70)
        lines = wrap(d, self.question, font, W * (0.84 if self.portrait else 0.72))
        n_all = sum(len(l) for l in lines)
        shown = int(n_all * min(1.0, max(0.0, (t - r0 - 0.35) / self.TYPE)))
        y = H * (0.56 if self.portrait else 0.60)
        line_h = font.size * 1.22
        boxes = []
        k = 0
        for ln in lines:
            tw = font.getlength(ln)
            x = (W - tw) / 2
            part = ln[:max(0, min(len(ln), shown - k))]
            d.text((x, y), part, font=font, fill=INK + (255,))
            boxes.append((x, y, tw))
            if 0 < shown - k <= len(ln) and shown < n_all and int(t * 2.5) % 2 == 0:
                cx = x + font.getlength(part) + 6
                d.rectangle([cx, y + 8, cx + 5, y + font.size * 1.05],
                            fill=self.brand.primary + (255,))
            k += len(ln)
            y += line_h
        if self.note:
            nf = _font(36 if self.portrait else 32)
            na = min(1.0, max(0.0, (t - r0 - 0.35 - self.TYPE) / 0.4))
            d.text((W / 2, y + 24), self.note, font=nf, anchor="ma",
                   fill=MUTED + (int(255 * na),))

        # The lens glides along the typed words, then rests over the last.
        if not boxes or self.plain:
            return
        p = _smooth(min(1.0, max(0.0, (t - r0 - 0.4) / (self.TYPE + 0.6))))
        x0, y0, w0 = boxes[0]
        xl, yl, wl = boxes[-1]
        lx = x0 + 40 + (xl + wl - 40 - (x0 + 40)) * p
        ly = (y0 + (yl - y0) * p) + font.size * 0.55 + math.sin(t * 3) * 4
        # 1.5x the type, not 0.95x (2026-12-02, his review: "the lens ...
        # should be bigger to fit the letters we zoom in") - a whole letter
        # and its neighbours fit inside, magnified.
        r = int(font.size * 1.5)
        self._lens(out, lx, ly, r, min(1.0, e))

    def _lens(self, out, cx, cy, r, a):
        """A magnifying glass: what is under it, 1.35x, in a gold ring."""
        W, H = out.size
        # Kept inside the frame (with room for the handle) rather than
        # dropped when it would cross an edge.
        cx = min(max(cx, r + 4), W - r * 1.8)
        cy = min(max(cy, r + 4), H - r * 1.8)
        box = [int(cx - r), int(cy - r), int(cx + r), int(cy + r)]
        k = 1.35
        src_r = int(r / k)
        crop = out.crop((int(cx - src_r), int(cy - src_r),
                         int(cx + src_r), int(cy + src_r))).resize((2 * r, 2 * r),
                                                                   Image.LANCZOS)
        mask = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=int(255 * a))
        out.paste(crop, (box[0], box[1]), mask)
        d = ImageDraw.Draw(out, "RGBA")
        col = self.brand.primary + (int(255 * a),)
        d.ellipse(box, outline=col, width=max(6, r // 9))
        hx, hy = cx + r * 0.72, cy + r * 0.72
        d.line([(hx, hy), (hx + r * 0.75, hy + r * 0.75)], fill=col,
               width=max(12, r // 4))


# ---------------------------------------------------------------------------

class Playtime(Beat):
    """payload: (items, title="", total="") - items is [(cover, seconds,
    label)]. One reveal: the track draws, the playhead sweeps it and the
    clock counts to `total` (the sum of the items when not given)."""

    def __init__(self, items, title: str = "", total: str = "", **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.title = title
        self.items = [(Path(c), float(s), lab) for c, s, lab in items]
        self.total_s = sum(s for _, s, _ in self.items)
        self.total = total
        W, H = self.frame.size
        self.thumb = int(W * 0.15) if self.portrait else int(H * 0.17)
        self.faces = [_square(c, self.thumb) for c, _, _ in self.items]

    @staticmethod
    def _clock(s: float) -> str:
        s = int(round(s))
        return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"

    def content(self, out: Image.Image, f: float) -> None:
        W, H = self.frame.size
        t = self.at(f)
        top = self.heading(out, self.title, f)
        r0 = (self.reveals or [self.start])[0]
        if t < r0:
            return
        sweep = max(2.2, min(4.5, self.start + self.hold - r0 - 1.2))
        p = _smooth(min(1.0, (t - r0) / sweep))
        d = ImageDraw.Draw(out, "RGBA")

        # The clock.
        cf = _display(150 if not self.portrait else 120)
        shown = self._clock(self.total_s * p)
        cy = top + (40 if not self.portrait else 120)
        d.text((W / 2, cy), shown, font=cf, anchor="ma",
               fill=(self.brand.primary if p >= 1.0 else INK) + (255,))
        lf = _font(34 if self.portrait else 30)
        d.text((W / 2, cy + cf.size * 1.32), (self.total or "of listening").upper(),
               font=lf, anchor="ma", fill=MUTED + (255,))

        # The track, cut by each item's length.
        x0, x1 = self.margin, W - self.margin
        ty = H * (0.70 if not self.portrait else 0.62)
        gap = 10
        span = x1 - x0 - gap * (len(self.items) - 1)
        e = _smooth(min(1.0, (t - r0) / 0.5))
        x = x0
        head = x0 + (x1 - x0) * p
        for (c, secs, lab), face in zip(self.items, self.faces):
            w = span * secs / self.total_s
            d.rounded_rectangle([x, ty, x + w * e, ty + 22], radius=11,
                                fill=(60, 60, 70, 255))
            lit = min(w, max(0.0, head - x))
            if lit > 0:
                d.rounded_rectangle([x, ty, x + lit, ty + 22], radius=11,
                                    fill=self.brand.primary + (255,))
            # The cover over its segment, lifting as the playhead reaches it.
            on = 1.0 if head >= x else 0.0
            k = min(1.0, max(0.0, (head - x) / 60.0)) if on else 0.0
            size = int(self.thumb * min(1.0, w * 0.92 / self.thumb))
            im = face.resize((size, size), Image.LANCZOS)
            im = Image.blend(Image.new("RGB", im.size, (20, 20, 24)), im, 0.45 + 0.55 * k)
            fx = int(x + w / 2 - size / 2)
            fy = int(ty - size - 26 - 14 * k)
            out.paste(im, (fx, fy))
            d.rectangle([fx, fy, fx + size, fy + size],
                        outline=self.brand.primary + (int(90 + 165 * k),), width=3)
            sf = _font(26 if self.portrait else 26)
            d.text((x + w / 2, ty + 40), lab, font=sf, anchor="ma",
                   fill=(INK if k > 0 else MUTED) + (255,))
            x += w + gap
        # The playhead.
        d.ellipse([head - 17, ty + 11 - 17, head + 17, ty + 11 + 17],
                  fill=(255, 255, 255, 255))


# ---------------------------------------------------------------------------

class Shelf(Beat):
    """payload: (covers, title="") - covers is [(path, label)].

    Two reveals: the sealed cards (each its own waveform, "1 OF 1"), then the
    turn - each card flips to its cover, one after another, across the rest
    of the shot."""

    FLIP = 0.5

    def __init__(self, covers, title: str = "", **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.title = title
        self.covers = [(Path(p), lab) for p, lab in covers]
        n = len(self.covers)
        W, H = self.frame.size
        if self.portrait:
            self.side = int(W * (0.36 if n == 4 else 0.29))
        else:
            self.side = int(min((W - 2 * self.margin - 40 * (n - 1)) / n, H * 0.36))
        self.faces = [_square(p, self.side).convert("RGBA") for p, _ in self.covers]
        self.seals = [self._seal(i) for i in range(n)]

    def _seal(self, i: int) -> Image.Image:
        s = self.side
        im = Image.new("RGBA", (s, s), GLASS + (255,))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, s - 1, s - 1], outline=self.brand.primary + (255,), width=3)
        rng = np.random.default_rng(100 + i)
        bars = 17
        bw = s * 0.62 / bars
        x = s * 0.19
        for k in range(bars):
            h = s * 0.30 * (0.25 + 0.75 * rng.random()) * (0.6 + 0.4 * math.sin(k / bars * math.pi))
            d.rounded_rectangle([x, s * 0.45 - h / 2, x + bw * 0.6, s * 0.45 + h / 2],
                                radius=3, fill=self.brand.primary + (230,))
            x += bw
        f = _font(int(s * 0.10))
        d.text((s / 2, s * 0.78), "1 OF 1", font=f, anchor="ma", fill=INK + (230,))
        d.text((s * 0.08, s * 0.06), f"#{i + 1}", font=_font(int(s * 0.09)),
               fill=MUTED + (255,))
        return im

    def _places(self):
        W, H = self.frame.size
        n, s = len(self.covers), self.side
        if not self.portrait:
            gap = 40
            row = n * s + gap * (n - 1)
            y = (H - s) / 2 - H * 0.02
            return [((W - row) / 2 + i * (s + gap), y) for i in range(n)]
        cols = 2 if n == 4 else 3
        gap = 30
        out = []
        for i in range(n):
            r, c = divmod(i, cols)
            k = min(cols, n - r * cols)
            row = k * s + gap * (k - 1)
            out.append(((W - row) / 2 + c * (s + gap), H * 0.20 + r * (s + gap + 70)))
        return out

    def flip_times(self) -> list[float]:
        rv = list(self.reveals or [])
        r1 = rv[1] if len(rv) > 1 else self.start + self.hold * 0.4
        end = self.start + self.hold - 0.9
        n = len(self.covers)
        step = max(0.25, min(0.55, (end - r1 - self.FLIP) / max(1, n - 1)))
        return [r1 + step * i for i in range(n)]

    def content(self, out: Image.Image, f: float) -> None:
        t = self.at(f)
        self.heading(out, self.title, f)
        r0 = (self.reveals or [self.start])[0]
        d = ImageDraw.Draw(out, "RGBA")
        lf = _font(24 if not self.portrait else 26)
        for i, ((x, y), (path, lab)) in enumerate(zip(self._places(), self.covers)):
            a = min(1.0, max(0.0, (t - r0 - 0.07 * i) / 0.35))
            if a <= 0:
                continue
            q = (t - self.flip_times()[i]) / self.FLIP
            if q <= 0:
                face, sx = self.seals[i], 1.0
            elif q >= 1:
                face, sx = self.faces[i], 1.0
            else:
                face = self.seals[i] if q < 0.5 else self.faces[i]
                sx = abs(math.cos(math.pi * q))
            w = max(2, int(self.side * sx))
            im = _fade(face.resize((w, self.side), Image.LANCZOS), a)
            rise = 20 * (1 - a)
            out.paste(im, (int(x + (self.side - w) / 2), int(y + rise)), im)
            if q >= 1:
                # A glint across the cover just after it turns.
                g = (t - self.flip_times()[i] - self.FLIP) / 0.5
                if 0 <= g <= 1:
                    gx = x + self.side * (g * 1.4 - 0.2)
                    d.polygon([(gx, y), (gx + 40, y), (gx - 30, y + self.side),
                               (gx - 70, y + self.side)], fill=(255, 255, 255, 60))
                la = min(1.0, (t - self.flip_times()[i] - self.FLIP) / 0.3)
                for k, ln in enumerate(wrap(d, lab.upper(), lf, self.side * 0.96)[:2]):
                    d.text((x + self.side / 2, y + self.side + 14 + k * lf.size * 1.2), ln,
                           font=lf, anchor="ma", fill=INK + (int(255 * max(0.0, la)),))


# ---------------------------------------------------------------------------

class Drop(Beat):
    """payload: (covers, badges, title="") - covers are paths, badges
    [(path, label)]. One reveal per badge: it falls onto the shelf, bounces,
    and the covers jolt as it lands."""

    FALL = 0.42
    BOUNCE = 0.45

    def __init__(self, covers, badges, title: str = "", **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.title = title
        W, H = self.frame.size
        n = len(covers)
        # 9:16: the books in rows of three, large (the third cut's Short:
        # "the books are too small").
        self.cs = int(W * 0.27) if self.portrait else int(min(H * 0.20, (W * 0.62) / n))
        self.covers = [_square(c, self.cs).convert("RGBA") for c in covers]
        self.bs = int(W * 0.22) if self.portrait else int(H * 0.19)
        self.badges = [(Image.open(p).convert("RGBA").resize((self.bs, self.bs),
                                                             Image.LANCZOS), lab)
                       for p, lab in badges]

    def land_times(self) -> list[float]:
        rv = list(self.reveals or [])
        return [rv[i] if i < len(rv) else self.start + self.hold * (0.3 + 0.25 * i)
                for i in range(len(self.badges))]

    def content(self, out: Image.Image, f: float) -> None:
        W, H = self.frame.size
        t = self.at(f)
        self.heading(out, self.title, f)
        d = ImageDraw.Draw(out, "RGBA")
        shelf_y = H * (0.80 if not self.portrait else 0.80)
        # The jolt: the shelf dips a few pixels when a badge lands.
        jolt = 0.0
        for tl in self.land_times():
            k = t - (tl + self.FALL)
            if 0 <= k < 0.3:
                jolt += 8 * math.sin(k / 0.3 * math.pi) * (1 - k / 0.3)
        # The shelf.
        a0 = min(1.0, max(0.0, (t - self.start) / 0.4))
        n = len(self.covers)
        gap = 18
        rows = ([list(range(n))] if not self.portrait or n <= 3 else
                [list(range(0, 3)), list(range(3, n))])
        top_shelf = shelf_y - (len(rows) - 1) * (self.cs + 40)
        for r, idx in enumerate(rows):
            sy = top_shelf + r * (self.cs + 40)
            row = len(idx) * self.cs + gap * (len(idx) - 1)
            x = (W - row) / 2
            d.line([(x - 40, sy + jolt), (x + row + 40, sy + jolt)],
                   fill=self.brand.primary + (int(200 * a0),), width=4)
            glow = _glow(out.size, (W / 2, sy), row * 0.55, self.brand.primary, 0.10 * a0)
            out.paste(glow, (0, 0), glow)
            for k, i in enumerate(idx):
                im = _fade(self.covers[i], a0)
                out.paste(im, (int(x + k * (self.cs + gap)),
                               int(sy - self.cs - 6 + jolt)), im)
        # The badges, falling onto the top shelf, above the covers.
        nb = len(self.badges)
        land_y = top_shelf - self.cs - 30 - self.bs
        lf = _font(30 if self.portrait else 28)
        for j, ((im, lab), tl) in enumerate(zip(self.badges, self.land_times())):
            bx = W / 2 + (j - (nb - 1) / 2) * self.bs * 1.6 - self.bs / 2
            q = (t - tl) / self.FALL
            if q <= 0:
                continue
            if q < 1:
                y = -self.bs + (land_y + self.bs) * q * q
            else:
                b = (t - tl - self.FALL) / self.BOUNCE
                y = land_y - (self.bs * 0.18 * abs(math.sin(min(1.0, b) * math.pi))
                              * (1 - min(1.0, b))) if b < 1 else land_y
            out.paste(im, (int(bx), int(y)), im)
            if q >= 1:
                ring = (t - tl - self.FALL) / 0.45
                if ring < 1:
                    rr = self.bs * (0.5 + 0.6 * ring)
                    cx, cy = bx + self.bs / 2, land_y + self.bs
                    d.ellipse([cx - rr, cy - rr * 0.18, cx + rr, cy + rr * 0.18],
                              outline=self.brand.primary + (int(200 * (1 - ring)),),
                              width=4)
                la = min(1.0, (t - tl - self.FALL) / 0.3)
                d.text((bx + self.bs / 2, land_y - 44), lab.upper(), font=lf,
                       anchor="ma", fill=INK + (int(255 * la),))


# ---------------------------------------------------------------------------

class Chat(Beat):
    """payload: (messages, people, title="") - messages [(who, text) or
    (who, text, emoji)], people {who: (avatar, name, side)} with side
    "left" or "right". One reveal per message; typing dots come first."""

    TYPING = 0.5

    @staticmethod
    def times(reveals, start: float, hold: float, n: int) -> list[float]:
        """When each message lands: from the first caption, evenly to 1.2 s
        before the shot ends - a bubble is read, not glanced at, so a chat
        keeps its own pace whatever the captions do."""
        first = (reveals or [start])[0]
        end = start + hold - 1.2
        step = max(0.6, (end - first) / max(1, n))
        return [first + step * i for i in range(n)]

    def __init__(self, messages, people, title: str = "", **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.title = title
        self.messages = [tuple(m) + (None,) * (3 - len(m)) for m in messages]
        self.people = people
        W, H = self.frame.size
        self.av = int(W * 0.14) if self.portrait else int(H * 0.09)
        self.avatars = {k: _circle(v[0], self.av) for k, v in people.items()}
        self.font = _font(54 if self.portrait else 36)
        self.max_w = W * (0.66 if self.portrait else 0.46)

    def _layout(self):
        d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
        out = []
        for who, text, emo in self.messages:
            lines = wrap(d, text, self.font, self.max_w - 56)
            w = max(self.font.getlength(l) for l in lines) + 56
            h = len(lines) * self.font.size * 1.3 + 36
            out.append((who, lines, w, h, emo))
        return out

    def content(self, out: Image.Image, f: float) -> None:
        W, H = self.frame.size
        t = self.at(f)
        top = self.heading(out, self.title, f)
        d = ImageDraw.Draw(out, "RGBA")
        times = self.times(self.reveals, self.start, self.hold, len(self.messages))
        lay = self._layout()
        gap = 34 if self.portrait else 20
        total = sum(max(h, self.av) for _, _, _, h, _ in lay) + gap * (len(lay) - 1)
        # In 16:9 the block keeps above the subtitles (the first cut's sixth
        # bubble sat under them).
        floor = H if self.portrait else H * 0.84
        y = max(top + 10, min((H - total) / 2, floor - total))
        for (who, lines, w, h, emo), tm in zip(lay, times):
            row_h = max(h, self.av)
            side = self.people[who][2]
            mine = side == "right"
            ax = (W - self.margin - self.av) if mine else self.margin
            bx = (ax - 24 - w) if mine else (ax + self.av + 24)
            typing = tm - self.TYPING <= t < tm
            if t < tm - self.TYPING:
                y += row_h + gap
                continue
            av = self.avatars[who]
            out.paste(av, (int(ax), int(y + row_h - self.av)), av)
            if typing:
                tw, th = 130, 64
                tx = (ax - 24 - tw) if mine else bx
                ty = y + row_h - th
                d.rounded_rectangle([tx, ty, tx + tw, ty + th], radius=32,
                                    fill=(self.brand.primary + (255,)) if mine
                                    else (52, 52, 60, 255))
                for k in range(3):
                    ph = (t * 6 + k * 1.3)
                    r = 8 + 3 * max(0.0, math.sin(ph))
                    cx, cy = tx + 35 + k * 30, ty + th / 2
                    d.ellipse([cx - r, cy - r, cx + r, cy + r],
                              fill=(20, 16, 10, 200) if mine else (210, 210, 220, 220))
                y += row_h + gap
                continue
            e = _back(min(1.0, (t - tm) / 0.35))
            k = max(0.2, min(1.05, e))
            bw, bh = w * k, h * k
            bxx = (ax - 24 - bw) if mine else bx
            by = y + row_h - bh
            fill = (self.brand.primary + (255,)) if mine else (52, 52, 60, 255)
            d.rounded_rectangle([bxx, by, bxx + bw, by + bh], radius=min(34, bh / 2),
                                fill=fill)
            if e >= 0.95:
                ink = (20, 16, 10, 255) if mine else INK + (255,)
                ly = by + 18
                for ln in lines:
                    d.text((bxx + 28, ly), ln, font=self.font, fill=ink)
                    ly += self.font.size * 1.3
                if emo:
                    im = _emoji(emo, int(self.font.size * 1.5), t - tm)
                    if im is not None:
                        ex = (bxx - im.width * 0.6) if mine else (bxx + bw - im.width * 0.4)
                        out.paste(im, (int(ex), int(by - im.height * 0.55)), im)
            y += row_h + gap


# ---------------------------------------------------------------------------

class Tiles(Beat):
    """payload: (items, title="") - items [(value, label, emoji[, tone])]. One
    reveal per tile: square tiles, each an emoji, a big value, a label.
    `tone` "loss" / "gain": the value and the rim red or green (2026-12-07,
    his review: "a red price and red borders")."""

    def __init__(self, items, title: str = "", **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.title = title
        self.items = [tuple(i) + ("",) * (4 - len(i)) for i in items]

    def content(self, out: Image.Image, f: float) -> None:
        W, H = self.frame.size
        t = self.at(f)
        top = self.heading(out, self.title, f)
        d = ImageDraw.Draw(out, "RGBA")
        n = len(self.items)
        if self.portrait:
            tw, th = W - 2 * self.margin, int(H * 0.17)
            gap = 36
            y0 = max(top, (H - (n * th + (n - 1) * gap)) / 2)
            places = [(self.margin, y0 + i * (th + gap)) for i in range(n)]
        else:
            gap = 48
            tw = int(min((W - 2 * self.margin - gap * (n - 1)) / n, H * 0.46))
            th = tw
            row = n * tw + gap * (n - 1)
            places = [((W - row) / 2 + i * (tw + gap), (H - th) / 2 + H * 0.04)
                      for i in range(n)]
        vf = _display(int(th * (0.20 if not self.portrait else 0.30)))
        lf = _font(int(th * (0.085 if not self.portrait else 0.17)))
        for i, ((x, y), (value, label, emo, tone)) in enumerate(zip(places, self.items)):
            e = self.due(i, n, f)
            if e < 0:
                continue
            k = _back(min(1.0, e))
            cx, cy = x + tw / 2, y + th / 2
            w2, h2 = tw * k / 2, th * k / 2
            tc = {"loss": (235, 64, 52), "gain": (74, 200, 120)}.get(tone)
            d.rounded_rectangle([cx - w2, cy - h2, cx + w2, cy + h2], radius=28,
                                fill=GLASS + (240,), outline=(tc or self.brand.primary) + (255,),
                                width=6 if tc else 3)
            ink = tc or INK
            if e < 0.9:
                continue
            tt = t - (self.reveals[i] if self.reveals and i < len(self.reveals) else 0)
            if self.portrait:
                im = _emoji(emo, int(th * 0.50), tt) if emo else None
                if im is not None:
                    out.paste(im, (int(x + 40), int(cy - im.height / 2)), im)
                tx = x + (40 + th * 0.62 if emo else 50)
                d.text((tx, cy - vf.size * 0.62), value, font=vf, fill=ink + (255,))
                d.text((tx, cy + vf.size * 0.48), label, font=lf, fill=MUTED + (255,))
            else:
                im = _emoji(emo, int(th * 0.26), tt) if emo else None
                if im is not None:
                    out.paste(im, (int(cx - im.width / 2), int(y + th * 0.12)), im)
                d.text((cx, y + th * 0.47), value, font=vf, anchor="ma",
                       fill=ink + (255,))
                for k2, ln in enumerate(wrap(d, label, lf, tw * 0.86)[:3]):
                    d.text((cx, y + th * 0.74 + k2 * lf.size * 1.25), ln, font=lf,
                           anchor="ma", fill=MUTED + (255,))


# ---------------------------------------------------------------------------

def _person(d, x, y, s, fill, outline=None, width=0):
    """A person icon `s` wide at (x, y): a head over shoulders."""
    r = s * 0.22
    d.ellipse([x + s / 2 - r, y, x + s / 2 + r, y + 2 * r], fill=fill,
              outline=outline, width=width)
    d.rounded_rectangle([x + s * 0.12, y + 2 * r + s * 0.06, x + s * 0.88, y + s * 1.05],
                        radius=int(s * 0.28), fill=fill, outline=outline, width=width)


class Ratio(Beat):
    """payload: (rows, title="", n=10) - rows [(label, lit, note, kind)];
    `lit` a count or a (low, high) range, `kind` "wrong" / "right" / "".
    One reveal per row; its share lights person by person."""

    def __init__(self, rows, title: str = "", n: int = 10, cols: int = 0, **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.title, self.n = title, n
        # `cols`: one row drawn big - its label as a title over the people,
        # who fill the frame in rows of `cols` (2026-12-08, "13 of 29": "the
        # person icons bigger, take more place, the title text above, use the
        # whole space").
        self.cols = cols
        self.rows = [tuple(r) + ("",) * (4 - len(r)) for r in rows]

    def _grid(self, out: Image.Image, f: float) -> None:
        W, H = self.frame.size
        t = self.at(f)
        top = self.heading(out, self.title, f)
        d = ImageDraw.Draw(out, "RGBA")
        label, lit, note, kind = self.rows[0]
        e = self.due(0, 1, f)
        if e < 0:
            return
        a = min(1.0, e)
        col = RED if kind == "wrong" else GREEN if kind == "right" else self.brand.primary
        lo, hi = (lit, lit) if not isinstance(lit, (tuple, list)) else lit
        tf = _display(96 if self.portrait else 84)
        nf = _font(44 if self.portrait else 40)
        y = top + (60 if self.portrait else 10)
        # The title in white: the people carry the colour.
        d.text((W / 2, y), label, font=tf, anchor="ma", fill=INK + (int(255 * a),))
        y += tf.size * 1.15
        if note:
            d.text((W / 2, y), note, font=nf, anchor="ma", fill=MUTED + (int(255 * a),))
            y += nf.size * 1.6
        cols = max(1, min(self.n, self.cols if not self.portrait else (self.cols + 1) // 2))
        nrows = math.ceil(self.n / cols)
        bottom = H * (0.80 if self.portrait else 0.86)
        s = min((W - 2 * self.margin) / (cols * 1.12), (bottom - y - 20) / (nrows * 1.22))
        gx = (W - (cols * 1.12 - 0.12) * s) / 2
        gy = y + 20 + max(0.0, (bottom - y - 20 - nrows * 1.22 * s) / 2)
        tr = self.reveals[0] if self.reveals else self.start
        for k in range(self.n):
            r, c = divmod(k, cols)
            last = min(cols, self.n - r * cols)
            ix = gx + (c + (cols - last) / 2) * s * 1.12
            iy = gy + r * s * 1.22
            on = (t - tr - 0.25) / 0.06 - k
            if k < math.floor(lo) and on > 0:
                _person(d, ix, iy, s, col + (int(255 * a),))
            elif k < math.ceil(hi) and on > 0:
                _person(d, ix, iy, s, col + (int(110 * a),), outline=col + (255,), width=3)
            else:
                _person(d, ix, iy, s, (70, 70, 80, int(255 * a)))

    def content(self, out: Image.Image, f: float) -> None:
        if self.cols and len(self.rows) == 1:
            return self._grid(out, f)
        W, H = self.frame.size
        t = self.at(f)
        top = self.heading(out, self.title, f)
        d = ImageDraw.Draw(out, "RGBA")
        m = len(self.rows)
        lf, nf = _font(44 if self.portrait else 40), _font(30 if self.portrait else 28)
        if self.portrait:
            s = (W - 2 * self.margin) / (self.n * 1.12)
            row_h = s * 1.1 + lf.size * 2.6 + 60
            x0 = self.margin
        else:
            s = min(96, (W * 0.58) / (self.n * 1.12))
            row_h = s * 1.1 + 110
            x0 = W * 0.36
        y = max(top + 20, (H - m * row_h) / 2)
        for i, (label, lit, note, kind) in enumerate(self.rows):
            e = self.due(i, m, f)
            if e < 0:
                y += row_h
                continue
            a = min(1.0, e)
            col = RED if kind == "wrong" else GREEN if kind == "right" else self.brand.primary
            lo, hi = (lit, lit) if not isinstance(lit, (tuple, list)) else lit
            if self.portrait:
                d.text((x0, y), label.upper(), font=lf, fill=col + (int(255 * a),))
                d.text((x0, y + lf.size * 1.2), note, font=nf, fill=MUTED + (int(255 * a),))
                iy = y + lf.size * 2.4 + 10
            else:
                d.text((self.margin, y + s * 0.15), label.upper(), font=lf,
                       fill=col + (int(255 * a),))
                d.text((self.margin, y + s * 0.15 + lf.size * 1.25), note, font=nf,
                       fill=MUTED + (int(255 * a),))
                iy = y
            tr = self.reveals[i] if self.reveals and i < len(self.reveals) else self.start
            for k in range(self.n):
                ix = x0 + k * s * 1.12
                on = (t - tr - 0.25) / 0.09 - k        # people light in turn
                if k < math.floor(lo) and on > 0:
                    _person(d, ix, iy, s, col + (int(255 * a),))
                elif k < math.ceil(hi) and on > 0:
                    _person(d, ix, iy, s, col + (int(110 * a),), outline=col + (255,), width=3)
                else:
                    _person(d, ix, iy, s, (70, 70, 80, int(255 * a)))
            y += row_h


# ---------------------------------------------------------------------------

class Say(Beat):
    """payload: (phrases, gold=()) - the line itself, big, centred, word by
    word: one phrase per caption (one reveal each), its words arriving across
    that caption's time. Words in `gold` are set in the brand colour.

    Pair it with `Shot(subtitle=False)`: the words are the subtitle.

    `spans` (2026-12-07, his review: "one green underline under 'good month'
    with green font, one red under 'good trader' with red font, the error
    sound on the red one"): `[(phrase, first word, last word, colour,
    sound or None)]` - those words in that colour and one underline under
    all of them, drawn once the last has landed, its sound with it."""

    LAND = 0.28         # a word's rise

    def __init__(self, phrases, gold=(), spans=(), **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.phrases = [p.split() for p in phrases]
        self.gold = {g.lower().strip(",.") for g in gold}
        self.spans = [tuple(x) for x in spans]

    @staticmethod
    def _word_at(phrases, reveals, start, hold, pi: int, wi: int) -> float:
        rv = list(reveals or [])
        r = rv[pi] if pi < len(rv) else start + hold * pi / max(1, len(phrases))
        nxt = rv[pi + 1] if pi + 1 < len(rv) else min(r + 1.6, start + hold)
        span = max(0.3, (nxt - r) * 0.8)
        return r + span * wi / max(1, len(phrases[pi]))

    @classmethod
    def cues(cls, payload, reveals, start, hold) -> list:
        phrases = [p.split() for p in payload[0]]
        out = []
        for pi, w0, w1, _col, sound in (payload[2] if len(payload) > 2 else ()):
            if sound:
                out.append((cls._word_at(phrases, reveals, start, hold, pi, w1) + cls.LAND,
                            sound))
        return out

    def _span_of(self, pi: int, wi: int):
        for sp in self.spans:
            if sp[0] == pi and sp[1] <= wi <= sp[2]:
                return sp
        return None

    def content(self, out: Image.Image, f: float) -> None:
        W, H = self.frame.size
        t = self.at(f)
        d = ImageDraw.Draw(out, "RGBA")
        font = _display(88 if not self.portrait else 84)
        space = font.getlength(" ")
        max_w = W * (0.68 if not self.portrait else 0.86)
        # Lay out every word first: (phrase, index, word, x, y).
        words = [(pi, wi, w) for pi, ph in enumerate(self.phrases) for wi, w in enumerate(ph)]
        lines, line, lw = [], [], 0.0
        for item in words:
            ww = font.getlength(item[2])
            if line and lw + ww > max_w:
                lines.append((line, lw - space))
                line, lw = [], 0.0
            line.append((item, lw, ww))
            lw += ww + space
        if line:
            lines.append((line, lw - space))
        lh = font.size * 1.42          # room for the underline under a line
        y = (H - len(lines) * lh) / 2 - (H * 0.06 if not self.portrait else 0)
        rv = list(self.reveals or [])
        for words_in, width in lines:
            x0 = (W - width) / 2
            for (pi, wi, w), dx, ww in words_in:
                tw = self._word_at(self.phrases, rv, self.start, self.hold, pi, wi)
                e = (t - tw) / self.LAND
                if e <= 0:
                    continue
                a = min(1.0, e)
                sp = self._span_of(pi, wi)
                gold = sp is None and w.lower().strip(",.!?") in self.gold
                col = tuple(sp[3]) if sp else self.brand.primary if gold else INK
                rise = 22 * (1 - ease_out(a))
                d.text((x0 + dx, y + rise), w, font=font, fill=col + (int(255 * a),))
                if gold and a >= 1:
                    u = min(1.0, (t - tw - 0.28) / 0.35)
                    uy = y + font.size * 1.30
                    d.line([(x0 + dx, uy), (x0 + dx + ww * max(0.0, u), uy)],
                           fill=self.brand.primary + (255,), width=5)
                if sp:
                    # One line under the whole span: this word's share of it,
                    # the gap to the next word included, once the span's
                    # last word has landed - so it draws left to right.
                    t_last = self._word_at(self.phrases, rv, self.start, self.hold,
                                           pi, sp[2]) + self.LAND
                    n = sp[2] - sp[1] + 1
                    u = (t - t_last) / 0.40 * n - (wi - sp[1])
                    if u > 0:
                        seg = ww + (space if wi < sp[2] else 0)
                        uy = y + font.size * 1.30
                        d.line([(x0 + dx, uy), (x0 + dx + seg * min(1.0, u), uy)],
                               fill=tuple(sp[3]) + (255,), width=7)
            y += lh


# ---------------------------------------------------------------------------

class Searchbar(Beat):
    """payload: (query, clip) - a search bar on top typing the question, and
    the recording of what that search finds under it, smaller, in a bare
    rounded frame with no browser chrome.

    **Why (2026-11-27, his review of the second cut):** "the first screen with
    the search bar is not arranged properly - add the search bar on top and
    make the screen recording window smaller under it, remove the status bar
    with the url and buttons so the search bar looks like part of it." The
    `Search` opener was an overlay set over a full-width browser window; this
    is one picture, and a shot - so the close can ask the question again."""

    TYPE_AT = 0.25

    def __init__(self, query: str, clip, focus=(0.5, 1.0), **kw):
        super().__init__(**kw)
        from ...core import typewriter
        from ..openers import Search
        from .reel import _Media
        # `focus`: (centre x as a fraction, zoom) of the recording - a page
        # whose side menu is hidden leaves an empty gutter to crop away.
        self.focus = focus
        self.query = Search.as_question(query)
        self.times = typewriter.schedule(self.query, self.TYPE_AT)
        self.media = _Media(clip)

    def layout(self):
        W, H = self.frame.size
        if self.portrait:
            bx, bw, bh, by = 60, W - 120, 104, int(H * 0.16)
            vw = W - 120
        else:
            bw, bh, by = int(W * 0.66), 92, int(H * 0.07)
            bx = (W - bw) // 2
            vw = int(W * 0.66)
        # 9:16 shows a taller slice of the page (4:5), not a 16:9 strip
        # with half the phone empty under it (the third cut's Short).
        vh = int(vw * (1.25 if self.portrait else 9 / 16))
        vx, vy = (W - vw) // 2, by + bh + (40 if not self.portrait else 48)
        return (bx, by, bw, bh), (vx, vy, vw, vh)

    def content(self, out: Image.Image, f: float) -> None:
        from ...core import typewriter
        t = self.at(f) - self.start
        (bx, by, bw, bh), (vx, vy, vw, vh) = self.layout()
        e = ease_out(min(1.0, t / 0.35))
        rise = int(24 * (1 - e))
        # The recording, in a bare rounded frame.
        raw = self.media.raw(max(0.0, t))
        if raw is not None:
            from ...core.draw import cover
            fx, z = self.focus
            if self.portrait:
                # The 4:5 slice is the crop, left of centre so a results
                # page keeps its thumbnails whole (the slice cut them).
                h0, w0 = raw.shape[:2]
                cw = min(w0, int(h0 * vw / vh))
                x0 = int(min(max(0, 0.40 * w0 - cw / 2), w0 - cw))
                raw = raw[:, x0:x0 + cw]
                z = 1.0
            if z > 1.0:
                h0, w0 = raw.shape[:2]
                cw, ch = int(w0 / z), int(h0 / z)
                x0 = int(min(max(0, fx * w0 - cw / 2), w0 - cw))
                y0 = 0
                raw = raw[y0:y0 + ch, x0:x0 + cw]
            im = cover(Image.fromarray(raw), vw, vh).convert("RGBA")
            mask = Image.new("L", (vw, vh), 0)
            ImageDraw.Draw(mask).rounded_rectangle([0, 0, vw - 1, vh - 1], radius=22,
                                                   fill=int(255 * e))
            shadow = Image.new("RGBA", out.size, (0, 0, 0, 0))
            ImageDraw.Draw(shadow).rounded_rectangle(
                [vx + 8, vy + 18 + rise, vx + vw + 8, vy + vh + 18 + rise], radius=26,
                fill=(0, 0, 0, int(160 * e)))
            shadow = shadow.filter(ImageFilter.GaussianBlur(22))
            out.paste(shadow, (0, 0), shadow)
            out.paste(im, (vx, vy + rise), mask)
            ImageDraw.Draw(out, "RGBA").rounded_rectangle(
                [vx, vy + rise, vx + vw, vy + vh + rise], radius=22,
                outline=self.brand.primary + (int(110 * e),), width=2)
        # The bar.
        d = ImageDraw.Draw(out, "RGBA")
        d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=bh // 2,
                            fill=(245, 245, 245, int(250 * e)))
        size = 40 if not self.portrait else 38
        font = _font(size)
        while size > 24 and d.textlength(self.query.upper(), font=font) > bw - 170:
            size -= 2
            font = _font(size)
        typed = self.query[:typewriter.shown(self.times, t)].upper()
        tx = bx + 48
        d.text((tx, by + (bh - size) / 2 - 4), typed, font=font, fill=(20, 20, 20, 255))
        if typewriter.caret_on(self.times, t) or t < self.TYPE_AT:
            cw = d.textlength(typed, font=font)
            d.rectangle((tx + 4 + cw, by + 26, tx + 8 + cw, by + bh - 26),
                        fill=(20, 20, 20, 255))
        mx = bx + bw - 76
        d.ellipse((mx, by + bh / 2 - 22, mx + 40, by + bh / 2 + 18),
                  outline=(90, 90, 90, 255), width=7)
        d.line((mx + 34, by + bh / 2 + 12, mx + 52, by + bh / 2 + 30),
               fill=(90, 90, 90, 255), width=7)
