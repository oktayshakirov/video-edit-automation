"""A free composition: pictures, GIFs, words and stickers placed by hand.

**Why (2026-12-02, his review of clean-storage).** Most of his notes asked
for a screen the beat library could not draw: macOS alerts stacking over a
typed line, a meme GIF with the questions scattered round it and tilted, his
memoji asking the question in a speech bubble, files flying across a GIF,
three tall numbered cards. Each is a few things placed and timed, so this is
one beat that places and times things, instead of a beat per screen. The
reference he sent (an AI channel's edit) works the same way: a dark ground,
and cards, pills and characters floating over it.

    Shot(graphic="scene", payload=([
        {"kind": "gif", "src": QUESTIONS, "x": .5, "y": .5, "w": .34, "at": ("r", 0)},
        {"kind": "pill", "text": "What is big? 😏", "x": .2, "y": .3, "rot": -6,
         "at": ("r", 0, .2), "strike": ("r", 1), "sound": "pop"},
    ], "", 4))

**Time** - `at` / `until` / `strike` are seconds after the shot starts, or
`("r", k, off)`: `off` seconds after the shot's k-th caption starts (the
payload's third element says how many captions it reads, so `reveals` holds
exactly those), `("e", k, off)`: after the k-th caption's voice ends - its
last word (2026-12-07), or `("end", off)`: before the shot's end - the
written pause after a line, where a meme plays.

**Place** - `x`, `y` are the layer's centre as fractions of the frame, `w`
its width as a fraction of the frame's width; a Short overrides any of them
in `v` (`{"v": {"x": .5, "y": .3, "w": .8}}`). Sizes in px (`size`) are at a
1080 px short side and scale with the frame.

**Move** - `enter` ("pop", "drop", "fade", "rise", "none"), `exit` the same
way out at `until`, `rot` degrees, `grow` (scale from, to) over the layer's
life, `shake` (px from, to) - an earthquake that builds, `bob` px.

**Count, shine, point** - a text's `count` = (from, to, secs, fmt) counts
up as it lands, `count_until` (a time) stretches it to end on a word; a
card's `shine` (a time) sweeps a glint across its number and twinkles a
sparkle; a `pointer` layer's 👈 lands on each of its `targets` [(time, x, y)]
in turn and glides between them (2026-12-09).

**Sound** - `sound` is an `sfx` cue on the layer's first frame, `sounds` more
`(time, cue)` pairs; a typed text (`type`) clicks per key like every card.

`render_clip` draws a scene on its own as a clip - opaque on the ground, or
transparent - for `oktai.react` to lay over a finished video.
"""

from __future__ import annotations

import math
import random
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from ...core import typewriter
from ...core.draw import ease_out
from .base import Beat, _display, _font

INK = (255, 255, 255)
DARK = (12, 12, 16)
MUTED = (170, 170, 182)
RED = (235, 64, 52)
GREEN = (74, 200, 120)
PANEL = (24, 24, 30)
HEAVY = "/System/Library/Fonts/SFNS.ttf"
DIN = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"


def _heavy(size: int) -> ImageFont.FreeTypeFont:
    try:
        f = ImageFont.truetype(HEAVY, size)
        f.set_variation_by_name("Heavy")
        return f
    except Exception:
        return _display(size)


def _back(p: float) -> float:
    """Ease out with a small overshoot - a pop."""
    p = min(1.0, max(0.0, p))
    c = 1.70158
    return 1 + (c + 1) * (p - 1) ** 3 + c * (p - 1) ** 2


def _smooth(p: float) -> float:
    p = min(1.0, max(0.0, p))
    return p * p * (3 - 2 * p)


@lru_cache(maxsize=16)
def _gif_frames(path: str) -> tuple:
    """Every frame of a GIF (or one of a still), RGBA, and the seconds each
    is shown."""
    im = Image.open(path)
    frames, durs = [], []
    n = getattr(im, "n_frames", 1)
    for i in range(n):
        im.seek(i)
        frames.append(im.convert("RGBA"))
        durs.append(max(0.02, (im.info.get("duration") or 70) / 1000))
    return tuple(frames), tuple(durs)


@lru_cache(maxsize=4)
def _video_frames(path: str, key: bool, max_w: int = 0, skip: float = 0.0,
                  dur: float = 0.0) -> tuple:
    """Every frame of a short clip as RGBA, and its fps. `key`: a green
    screen made transparent, its green spill taken off the edges."""
    import cv2
    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    out = []
    keycol = None
    if skip:
        cap.set(cv2.CAP_PROP_POS_MSEC, skip * 1000)
    while True:
        ok, fr = cap.read()
        if not ok or (dur and len(out) >= dur * fps):
            break
        if max_w and fr.shape[1] > max_w:
            # A stock clip in a window: decoded small, or a 13 s 1080p clip
            # is gigabytes as RGBA frames.
            fr = cv2.resize(fr, (max_w, int(fr.shape[0] * max_w / fr.shape[1])),
                            interpolation=cv2.INTER_AREA)
        rgb = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB).astype(np.float32)
        a = np.full(rgb.shape[:2], 255.0, np.float32)
        if key:
            if keycol is None:
                # The screen's own green, from the first frame's corners.
                c = np.concatenate([rgb[:8, :8].reshape(-1, 3), rgb[:8, -8:].reshape(-1, 3)])
                keycol = np.median(c, axis=0)
            r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
            # Green over the mean of red and blue: it mixes linearly, so a
            # half-transparent orange flame reads as half - `g - max(r, b)`
            # read it as mostly solid and left the green in it.
            green = g - (r + b) / 2
            kg = keycol[1] - (keycol[0] + keycol[2]) / 2
            al = np.clip(1 - (green - 0.04 * kg) / (0.92 * kg), 0, 1)
            # **Unmixed, not clamped**: a see-through edge is the flame mixed
            # with the green, so the green is taken back out by how much of
            # it is there - clamping the green channel left an olive smoke.
            fg = (rgb - (1 - al[..., None]) * keycol) / np.maximum(al[..., None], 0.05)
            fg[..., 1] = np.minimum(fg[..., 1], np.maximum(fg[..., 0], fg[..., 2]))
            rgb = np.clip(fg, 0, 255)
            a = cv2.GaussianBlur(al * 255, (0, 0), 0.7)
        rgba = np.dstack([rgb, a]).astype(np.uint8)
        out.append(Image.fromarray(rgba, "RGBA"))
    cap.release()
    return tuple(out), float(fps)


def gif_length(path) -> float:
    return float(sum(_gif_frames(str(path))[1]))


def gif_time(path, frame: int) -> float:
    """Seconds into a GIF where frame `frame` starts - to put a sound on it."""
    return float(sum(_gif_frames(str(path))[1][:frame]))


def _rounded(im: Image.Image, r: int) -> Image.Image:
    if r <= 0:
        return im
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=255)
    out = im.copy()
    a = np.minimum(np.asarray(out.getchannel("A")), np.asarray(mask))
    out.putalpha(Image.fromarray(a))
    return out


def _framed(im: Image.Image, r: int, border: int, colour=(255, 255, 255)) -> Image.Image:
    """A picture with rounded corners inside a thin border - the cards in
    his reference sit in a white line."""
    if border <= 0:
        return _rounded(im, r)
    W, H = im.width + 2 * border, im.height + 2 * border
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(out).rounded_rectangle([0, 0, W - 1, H - 1], r + border,
                                          fill=colour + (255,))
    out.alpha_composite(_rounded(im, r), (border, border))
    return out


def _shadowed(im: Image.Image, blur: int, alpha: float = 0.55) -> tuple[Image.Image, int]:
    """`im` over its own soft shadow, and how far the canvas grew each side."""
    pad = blur * 3
    out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    a = im.getchannel("A").point(lambda v: int(v * alpha))
    sh.paste((0, 0, 0, 255), (pad, pad + blur // 2), a)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(sh)
    out.alpha_composite(im, (pad, pad))
    return out, pad


def _wrap(text: str, font, width: float) -> list[str]:
    words, lines, line = text.split(), [], ""
    for w in words:
        test = (line + " " + w).strip()
        if line and font.getlength(test) > width:
            lines.append(line)
            line = w
        else:
            line = test
    if line:
        lines.append(line)
    return lines


def _emoji_split(text: str) -> tuple[str, str]:
    """A trailing emoji off a line of text: ("What is big?", "😏")."""
    parts = text.rsplit(" ", 1)
    if len(parts) == 2 and parts[1] and ord(parts[1][0]) > 0x2000:
        return parts[0], parts[1]
    return text, ""


class Scene(Beat):
    """payload: (layers, title="", captions=0) - see the module."""

    def __init__(self, layers, title: str = "", captions: int = 0, **kw):
        kw.setdefault("ground", "grid")
        super().__init__(**kw)
        self.layers = [dict(l) for l in layers]
        self.title = title
        W, H = self.frame.size
        self.u = min(W, H) / 1080
        self._cache: dict = {}
        self._tips: dict = {}

    @classmethod
    def clock(cls, payload, reveals, start: float, hold: float, marks=None) -> "Scene":
        """A scene with only its timing - enough for `cues()`, no drawing."""
        sc = cls.__new__(cls)
        sc.layers = [dict(l) for l in payload[0]]
        sc.reveals, sc.start, sc.hold = reveals, start, hold
        sc.marks = marks
        sc.portrait = False
        sc._tips = {}
        return sc

    # --- time -------------------------------------------------------------

    def when(self, spec) -> float | None:
        if spec is None:
            return None
        if isinstance(spec, (int, float)):
            return self.start + float(spec)
        kind = spec[0]
        if kind == "r":
            rv = self.reveals or []
            k = int(spec[1])
            base = rv[k] if k < len(rv) else self.start + self.hold * 0.5
            return base + (float(spec[2]) if len(spec) > 2 else 0.0)
        if kind == "e":
            # The k-th caption's last word: its voice ends here (`marks`,
            # set by the build). Without them, just before the next caption.
            k = int(spec[1])
            ends = getattr(self, "marks", None) or []
            if k < len(ends):
                base = ends[k]
            else:
                rv = self.reveals or []
                base = rv[k + 1] - 0.15 if k + 1 < len(rv) else self.start + self.hold - 0.3
            return base + (float(spec[2]) if len(spec) > 2 else 0.0)
        if kind == "end":
            return self.start + self.hold + float(spec[1])
        raise ValueError(f"scene: bad time {spec!r}")

    def _get(self, layer: dict, key: str, default=None):
        if self.portrait and key in (layer.get("v") or {}):
            return layer["v"][key]
        return layer.get(key, default)

    # --- sound ------------------------------------------------------------

    def cues(self) -> list[tuple[float, str]]:
        out = []
        for L in self.layers:
            t0 = self.when(L.get("at", 0.0))
            if L.get("sound"):
                cue = L["sound"]
                if L.get("sound_until") is not None:
                    # Cut to end on a time: the clock ticks from "30 days"
                    # to the screen's end (2026-12-07).
                    cue = f"{cue.split('@')[0]}@{max(0.2, self.when(L['sound_until']) - t0):.2f}"
                out.append((t0, cue))
            if L.get("kind") == "text" and L.get("type"):
                out += typewriter.cues(L["text"], self._type_times(L, t0))
            if L.get("strike") is not None and L.get("strike_sound", "cross"):
                out.append((self.when(L["strike"]), L.get("strike_sound", "cross")))
            for spec, cue in L.get("sounds", ()):
                out.append((self.when(spec) if not isinstance(spec, (int, float))
                            else t0 + float(spec), cue))
            if L.get("kind") == "flyers" and L.get("whoosh", True):
                for i, (ts, _) in enumerate(self._flights(L)):
                    if i % 4 == 0:
                        out.append((ts + 0.2, "swish_soft"))
        return out

    # --- drawing ----------------------------------------------------------

    def content(self, out: Image.Image, f: float) -> None:
        t = self.at(f)
        if self.title:
            self.heading(out, self.title, f)
        for L in self.layers:
            t0 = self.when(L.get("at", 0.0))
            t1 = self.when(L.get("until"))
            if t < t0 or (t1 is not None and t > t1 + L.get("exit_dur", 0.25)):
                continue
            kind = L.get("kind", "image")
            if kind == "sound":           # a cue and nothing to see
                continue
            if kind == "flyers":
                self._draw_flyers(out, L, t)
                continue
            if kind == "confetti":
                self._draw_confetti(out, L, t, t0)
                continue
            if kind == "fireworks":
                self._draw_fireworks(out, L, t, t0)
                continue
            if kind == "pointer":
                self._draw_pointer(out, L, t)
                continue
            sprite = self._sprite(L, t, t0)
            if sprite is None:
                continue
            red = L.get("redden")
            if red:
                # Turns red as it fills (2026-12-02: the laptop "increasingly
                # go to red overlay" as the files land on it).
                a, b = self.when(red[0]), self.when(red[1])
                k = red[2] * _smooth((t - a) / max(0.1, b - a)) if t > a else 0.0
                if k > 0.01:
                    arr = np.asarray(sprite).astype(np.float32)
                    arr[..., :3] = arr[..., :3] * (1 - k) + np.array(RED, np.float32) * k
                    sprite = Image.fromarray(arr.astype(np.uint8), "RGBA")
            self._place(out, L, sprite, t, t0, t1)

    def _place(self, out, L, sprite: Image.Image, t: float, t0: float, t1) -> None:
        W, H = out.size
        life = t - t0
        enter = L.get("enter", "pop")
        s, a, dy = 1.0, 1.0, 0.0
        dx_in = 0.0
        if enter == "pop":
            s = 0.45 + 0.55 * _back(life / 0.30)
            a = min(1.0, life / 0.10)
        elif enter == "fade":
            a = _smooth(life / 0.30)
        elif enter == "rise":
            p = ease_out(min(1.0, life / 0.35))
            dy, a = (1 - p) * 40 * self.u, min(1.0, life / 0.2)
        elif enter == "drop":
            p = min(1.0, life / 0.42)
            # Falls in, lands with one small bounce.
            fall = 1 - p * p if p < 0.75 else (0.0 if p >= 1 else 0.06 * math.sin((p - 0.75) / 0.25 * math.pi))
            dy, a = -fall * H * 0.6, 1.0
        elif enter == "stamp":
            s = 1.0 + 0.35 * (1 - ease_out(min(1.0, life / 0.22)))
            a = min(1.0, life / 0.08)
        elif enter in ("from_top", "from_left"):
            # Slides in from off the frame and settles (2026-12-03: "slides
            # in from top or left smoothly").
            p = _smooth(life / L.get("enter_dur", 0.55))
            if enter == "from_top":
                dy = -(1 - p) * H * 0.75
            else:
                dx_in = -(1 - p) * W * 0.75
        if t1 is not None and t > t1:
            # "cut": gone on the frame (2026-12-02: the typed line stayed
            # behind the first alert while it faded).
            if L.get("exit", "fade") == "cut":
                return
            if L.get("exit") == "down":
                # Leaves with the screen under a "drop" transition: down by
                # the frame's height, on the transition's own easing.
                dy += _smooth((t - t1) / L.get("exit_dur", 0.4)) * H
            elif L.get("exit") == "left":
                # Out with the clip under it, on the push's own travel: the
                # settings window stood still while its clip slid away, and
                # hung over the next screen (2026-12-03).
                dx_in -= _smooth((t - t1) / L.get("exit_dur", 0.34)) * W
            else:
                q = min(1.0, (t - t1) / 0.22)
                a *= 1 - q
                if L.get("exit", "fade") == "pop":
                    s *= 1 - 0.4 * q
        grow = L.get("grow")
        if grow:
            end = t1 if t1 is not None else self.start + self.hold
            p = _smooth((t - t0) / max(0.2, end - t0))
            s *= grow[0] + (grow[1] - grow[0]) * p
        rot = float(self._get(L, "rot", 0.0) or 0.0)
        wob = L.get("wobble")
        if wob:
            rot += wob * math.sin(life * 2.4 + hash(L.get("text", "")) % 7)
        a *= float(L.get("alpha", 1.0))
        if a <= 0.01 or s <= 0.01:
            return
        im = sprite
        if abs(s - 1.0) > 0.002:
            im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))),
                           Image.BICUBIC)
        if abs(rot) > 0.05:
            im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
        if a < 0.999:
            im = im.copy()
            im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        cx = self._get(L, "x", 0.5) * W + dx_in
        cy = self._get(L, "y", 0.5) * H + dy
        mv = L.get("move")
        if mv:
            # Glides to `to` ({"x", "y"}, a Short's in `v`) from `move` =
            # (time, secs) (2026-12-08: "bring the screenshot to the centre,
            # when the price comes lift it with animation up").
            tm = self.when(mv[0])
            if t > tm:
                p = _smooth((t - tm) / max(0.05, mv[1]))
                to = self._get(L, "to") or {}
                if "x" in to:
                    cx += (to["x"] - self._get(L, "x", 0.5)) * W * p
                if "y" in to:
                    cy += (to["y"] - self._get(L, "y", 0.5)) * H * p
        tip = self._tips.get(id(L)) if L.get("kind") == "bubble" else None
        if tip is not None and L.get("tip"):
            # Placed by the tip of its tail, so the tail always lands on the
            # speaker however long the line is (2026-12-03: "depending on
            # how long the message is it's moving and points in the space").
            tx, ty = self._get(L, "tip")
            cx = tx * W - tip[0] * s + dx_in
            cy = ty * H - tip[1] * s + dy
        bob = L.get("bob")
        if bob:
            cy += math.sin(life * 3.0) * bob * self.u
        shake = L.get("shake")
        if shake:
            end = t1 if t1 is not None else self.start + self.hold
            p = min(1.0, max(0.0, (t - t0) / max(0.2, end - t0)))
            amp = (shake[0] + (shake[1] - shake[0]) * p ** 1.4) * self.u
            rng = random.Random(int(t * 60))
            cx += rng.uniform(-amp, amp)
            cy += rng.uniform(-amp, amp)
        for spec in L.get("jolts", ()):
            # A knock: something landed on it - down and back in 0.25 s.
            tj = self.when(spec) if not isinstance(spec, (int, float)) else t0 + spec
            e = t - tj
            if 0 <= e < 0.25:
                cy += math.sin(e / 0.25 * math.pi) * 9 * self.u * (1 - e / 0.25)
                cx += math.sin(e / 0.25 * math.pi * 3) * 4 * self.u
        x, y = int(round(cx - im.width / 2)), int(round(cy - im.height / 2))
        _paste_clip(out, im, x, y)

    def _sprite(self, L: dict, t: float, t0: float) -> Image.Image | None:
        kind = L.get("kind", "image")
        u = self.u
        W, H = self.frame.size
        if kind in ("image", "gif"):
            w = int(self._get(L, "w", 0.4) * W)
            key = ("img", L["src"], w)
            frames, durs = _gif_frames(str(L["src"]))
            if len(frames) > 1:
                total = sum(durs)
                e = (t - t0) * L.get("speed", 1.0)
                if not L.get("loop", True):
                    e = min(e, total - 1e-3)
                e %= total
                i, acc = 0, durs[0]
                while acc <= e and i < len(durs) - 1:
                    i += 1
                    acc += durs[i]
            else:
                i = 0
            ck = key + (i,)
            if ck not in self._cache:
                src = frames[i]
                h = int(src.height * w / src.width)
                im = src.resize((w, h), Image.LANCZOS)
                im = _framed(im, int(L.get("radius", 18) * u), int(L.get("border", 0) * u))
                if L.get("shadow", True):
                    im, _ = _shadowed(im, int(16 * u))
                self._cache[ck] = im
            return self._cache[ck]
        if kind == "video":
            return self._video(L, t, t0)
        if kind == "face":
            d = int(self._get(L, "d", 0.3) * min(W, H))
            ck = ("face", L["src"], d)
            if ck not in self._cache:
                src = Image.open(L["src"]).convert("RGB")
                fx, fy = L.get("focus", (0.5, 0.4))
                side = int(min(src.width, src.height) * L.get("zoom", 0.75))
                cx, cy = fx * src.width, fy * src.height
                x0 = int(max(0, min(src.width - side, cx - side / 2)))
                y0 = int(max(0, min(src.height - side, cy - side / 2)))
                sq = src.crop((x0, y0, x0 + side, y0 + side)).resize((d, d), Image.LANCZOS)
                ring = max(4, int(d * 0.035))
                out = Image.new("RGBA", (d + 2 * ring, d + 2 * ring), (0, 0, 0, 0))
                ImageDraw.Draw(out).ellipse([0, 0, out.width - 1, out.height - 1], fill=INK + (255,))
                m = Image.new("L", (d, d), 0)
                ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255)
                out.paste(sq, (ring, ring), m)
                self._cache[ck], _ = _shadowed(out, int(18 * u))
            return self._cache[ck]
        if kind == "emoji":
            from ...core.vertical import emoji_image
            size = int(L.get("size", 160) * u)
            return emoji_image(L["char"], size, t - t0 if L.get("animate", True) else None)
        if kind == "text":
            return self._text(L, t, t0)
        if kind in ("pill", "badge"):
            return self._pill(L, t)
        if kind == "bubble":
            return self._bubble(L, t, t0)
        if kind == "card":
            return self._card(L, t)
        if kind == "arrow":
            return self._arrow(L)
        raise ValueError(f"scene: unknown layer kind {kind!r}")

    # --- the drawn layers ---------------------------------------------------

    def _type_times(self, L: dict, t0: float) -> list[float]:
        return typewriter.schedule(L["text"], t0 + L.get("type_lead", 0.1))

    def _text(self, L: dict, t: float, t0: float) -> Image.Image | None:
        u = self.u
        W, H = self.frame.size
        size = int(self._get(L, "size", 96) * u)
        font = _display(size) if L.get("font", "display") == "display" else _heavy(size)
        text = L["text"]
        cnt = L.get("count")
        if cnt:
            # Counts up to its value as it lands (2026-12-07: "a green,
            # animated $1000"): `(from, to, seconds, "${:,.0f}")`.
            a, b, secs, fmt = cnt
            if L.get("count_until") is not None:
                # Ends on a word, however long the line takes (2026-12-09:
                # "go from 0 to 1000$ ... and end when we say crypto whales").
                secs = self.when(L["count_until"]) - t0
            p = ease_out(min(1.0, max(0.0, (t - t0) / max(0.05, secs))))
            text = fmt.format(a + (b - a) * p)
        n = len(text)
        if L.get("type"):
            n = typewriter.shown(self._type_times(L, t0), t)
            if n <= 0:
                return None
        max_w = self._get(L, "max_w", 0.86) * W
        lines = _wrap(text, font, max_w)
        sub = L.get("sub")
        subf = _font(int(L.get("sub_size", 40) * u)) if sub else None
        lh = size * 1.18
        tw = max(font.getlength(l) for l in lines)
        sub_h = int(subf.size * 1.8) if sub else 0
        pad = int(size * 0.3)
        im = Image.new("RGBA", (int(tw + 2 * pad), int(lh * len(lines) + sub_h + 2 * pad)),
                       (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        gold = {g.lower() for g in L.get("gold", ())}
        k = 0
        col = tuple(L.get("color", INK))
        y = pad
        for ln in lines:
            x = pad + (tw - font.getlength(ln)) / 2
            for wi, word in enumerate(ln.split(" ")):
                part = word[:max(0, n - k)]
                k += len(word) + 1
                c = self.brand.primary if word.lower().strip(",.!?") in gold else col
                if part:
                    d.text((x, y), part, font=font, fill=c + (255,))
                x += font.getlength(word + " ")
            y += lh
        if sub and n >= len(text):
            sa = min(1.0, max(0.0, (t - self._type_times(L, t0)[-1] - 0.15) / 0.3)) \
                if L.get("type") else 1.0
            d.text((im.width / 2, y + subf.size * 0.4), sub, font=subf, anchor="ma",
                   fill=MUTED + (int(255 * sa),))
        st = self.when(L.get("strike"))
        if st is not None and t >= st:
            p = ease_out(min(1.0, (t - st) / 0.25))
            yy = pad + lh * 0.55
            d.line([(pad - 8 * u, yy), (pad - 8 * u + (tw + 16 * u) * p, yy)],
                   fill=RED + (255,), width=max(6, int(size * 0.09)))
        if L.get("shadow", True):
            im, _ = _shadowed(im, int(10 * u), 0.8)
        return im

    def _pill_text(self, L: dict, t: float) -> str:
        """The pill's words - counting through `count` = (from, to, secs, fmt)
        from its first frame (2026-12-08: "make animation of 1 to 30 days while
        the ticking sfx plays")."""
        text = self._get(L, "text")
        cnt = L.get("count")
        if cnt:
            a, b, secs, fmt = cnt
            t0 = self.when(L.get("at", 0.0))
            p = min(1.0, max(0.0, (t - t0) / max(0.05, secs)))
            n = int(round(a + (b - a) * p))
            # "{} day{s}": "1 day", "2 days" - no "1 days" on the first frame.
            text = fmt.format(n, s="" if n == 1 else "s")
        return text

    def _pill(self, L: dict, t: float) -> Image.Image:
        u = self.u
        st = self.when(L.get("strike"))
        struck = st is not None and t >= st
        words = self._pill_text(L, t)
        key = ("pill", words, L.get("size"), self.portrait,
               min(1.0, (t - st) / 0.25) if struck else -1, tuple(L.get("bg", ())))
        if key in self._cache:
            return self._cache[key]
        size = int(self._get(L, "size", 52) * u)
        badge = L.get("kind") == "badge"
        font = ImageFont.truetype(DIN, int(size * 1.15)) if badge else _heavy(size)
        text, emo = _emoji_split(words)
        if badge:
            text = text.upper()
        bg = tuple(L.get("bg", RED if badge else self.brand.primary))
        fg = tuple(L.get("fg", INK if badge else DARK))
        probe = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        bb = probe.textbbox((0, 0), text, font=font)
        th = bb[3] - bb[1]
        tw = bb[2] - bb[0]
        ew = 0
        eim = None
        if emo:
            from ...core.vertical import emoji_image
            eim = emoji_image(emo, int(size * 1.15))
            ew = eim.width + int(size * 0.3)
        px, py = int(size * 0.55), int(size * 0.38)
        w, h = tw + ew + 2 * px, th + 2 * py
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, w - 1, h - 1], int(h * (0.22 if badge else 0.32)),
                            fill=bg + (255,))
        d.text((px - bb[0], py - bb[1]), text, font=font, fill=fg + (255,))
        if eim is not None:
            im.alpha_composite(eim, (px + tw + int(size * 0.3), (h - eim.height) // 2))
        if struck:
            p = ease_out(min(1.0, (t - st) / 0.25))
            yy = h / 2
            d.line([(px * 0.5, yy), (px * 0.5 + (w - px) * p, yy)], fill=RED + (255,),
                   width=max(6, int(size * 0.12)))
            im.putalpha(im.getchannel("A").point(lambda v: int(v * (1 - 0.3 * p))))
        im, _ = _shadowed(im, int(12 * u), 0.6)
        self._cache[key] = im
        return im

    def _bubble(self, L: dict, t: float, t0: float) -> Image.Image | None:
        u = self.u
        W, H = self.frame.size
        size = int(self._get(L, "size", 44) * u)
        font = _heavy(size)
        text = L["text"]
        n = len(text)
        if L.get("type"):
            n = typewriter.shown(self._type_times(L, t0), t)
        max_w = self._get(L, "max_w", 0.40) * W
        lines = _wrap(text, font, max_w)
        lh = size * 1.25
        tw = max(font.getlength(l) for l in lines)
        px, py = int(size * 0.7), int(size * 0.55)
        tail = int(size * 1.1)
        w, h = int(tw + 2 * px), int(lh * len(lines) + 2 * py)
        im = Image.new("RGBA", (w, h + tail), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        fill = tuple(L.get("bg", INK)) + (255,)
        ink = tuple(L.get("fg", DARK)) + (255,)
        d.rounded_rectangle([0, 0, w - 1, h - 1], int(size * 0.8), fill=fill)
        side = L.get("tail", "left")
        bx = int(w * (0.18 if side == "left" else 0.82))
        # On the straight part of the edge: on a short word ("bruh", "help")
        # 18% of the width is inside the rounded corner, and the tail hung
        # off it, broken (2026-12-03).
        clear = int(size * 0.8 + tail * 0.45)
        bx = min(max(bx, clear), w - clear) if w > 2 * clear else w // 2
        tip = (bx - int(tail * 0.7), h + tail - 2) if side == "left" else (bx + int(tail * 0.7), h + tail - 2)
        d.polygon([(bx - tail * 0.45, h - 4), (bx + tail * 0.45, h - 4), tip], fill=fill)
        k = 0
        y = py
        for ln in lines:
            part = ln[:max(0, n - k)]
            k += len(ln) + 1
            d.text((px, y), part, font=font, fill=ink)
            y += lh
        im, pad = _shadowed(im, int(14 * u), 0.6)
        # The tail's tip, from the sprite's centre (for `tip` placement).
        self._tips[id(L)] = (tip[0] + pad - im.width / 2, tip[1] + pad - im.height / 2)
        return im

    def _card(self, L: dict, t: float) -> Image.Image:
        u = self.u
        W, H = self.frame.size
        hl = self.when(L.get("highlight"))
        dim = self.when(L.get("dim"))
        off = self.when(L.get("unlit"))
        # `unlit`: the highlight moves on to the next card (2026-12-07: "just
        # change the selected card", not a new screen).
        lit = hl is not None and t >= hl and (off is None or t < off)
        dimmed = dim is not None and t >= dim
        key = ("card", L.get("number"), L.get("title"), lit, dimmed, self.portrait,
               int(t * 8) if L.get("animate_icon") else 0)
        sh = self.when(L.get("shine"))
        if sh is not None and sh <= t < sh + self.SHINE + self.SPARK:
            return self._shine(L, key, t, t - sh)
        if key in self._cache:
            return self._cache[key]
        cw = int(self._get(L, "w", 0.22) * W)
        ch = int(self._get(L, "h", 0.56) * H)
        im = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        # A card can carry its verdict: `tone` "loss" / "gain" colours its
        # number and its rim (2026-12-07: "the bad pick card red, the next
        # one green"); `num_color` / `line` set either by hand.
        tone = {"loss": RED, "gain": GREEN}.get(L.get("tone"))
        line = tuple(L.get("line") or (tone if tone else
                                       self.brand.primary if lit else (70, 70, 80)))
        d.rounded_rectangle([0, 0, cw - 1, ch - 1], int(28 * u),
                            fill=PANEL + (238,), outline=line + (255,),
                            width=max(3, int((6 if lit or tone else 3) * u)))
        num = str(L.get("number", ""))
        nf = _display(int(self._get(L, "num_size", 110) * u))
        d.text((cw / 2, ch * 0.06), num, font=nf, anchor="ma",
               fill=tuple(L.get("num_color") or tone or self.brand.primary) + (255,))
        if L.get("icon"):
            from ...core.vertical import emoji_image
            side = int(min(cw * 0.42, ch * 0.22))
            if str(L["icon"]).startswith("/"):
                e = Image.open(L["icon"]).convert("RGBA")
                e.thumbnail((side, side), Image.LANCZOS)
            else:
                e = emoji_image(L["icon"], side)
            im.alpha_composite(e, (int((cw - e.width) / 2), int(ch * 0.36 + (side - e.height) / 2)))
        tf = _heavy(int(self._get(L, "title_size", 46) * u))
        y = ch * 0.66
        for ln in _wrap(L.get("title", ""), tf, cw * 0.86):
            d.text((cw / 2, y), ln, font=tf, anchor="ma", fill=INK + (255,))
            y += tf.size * 1.15
        sf = _font(int(self._get(L, "sub_size", 30) * u))
        y += sf.size * 0.4
        for ln in _wrap(L.get("sub", ""), sf, cw * 0.84):
            d.text((cw / 2, y), ln, font=sf, anchor="ma", fill=MUTED + (255,))
            y += sf.size * 1.25
        if dimmed and not lit:
            im.putalpha(im.getchannel("A").point(lambda v: int(v * 0.45)))
        self._cache[("flat",) + key] = (im, (cw / 2, ch * 0.06), nf, num)
        im, _ = _shadowed(im, int(18 * u), 0.6)
        self._cache[key] = im
        return im

    SHINE = 0.42    # s the glint takes across the number
    SPARK = 0.30    # s the sparkle twinkles after it

    def _shine(self, L: dict, key: tuple, t: float, e: float) -> Image.Image:
        """The card with a glint sweeping across its number, then a sparkle
        at its top right - the reveal shine (2026-12-09: "one short shining
        effect in each 1K$ title for part of the second ... Like glazing
        reflection going through it"). Two slanted bands of light, a wide
        one and a thin one behind it, only on the glyphs; the number warms a
        little as the light passes."""
        if ("flat",) + key not in self._cache:
            self._card({**L, "shine": None}, t)
        flat, (nx, ny), nf, num = self._cache[("flat",) + key]
        u = self.u
        cw, ch = flat.size
        mask = Image.new("L", (cw, ch), 0)
        md = ImageDraw.Draw(mask)
        md.text((nx, ny), num, font=nf, anchor="ma", fill=255)
        l, tp, r, b = md.textbbox((nx, ny), num, font=nf, anchor="ma")
        arr = np.asarray(flat).astype(np.float32)
        m = np.asarray(mask).astype(np.float32) / 255.0
        p = _smooth(min(1.0, e / self.SHINE))
        if e < self.SHINE:
            slant = 0.5
            xs = np.arange(cw, dtype=np.float32)[None, :]
            ys = np.arange(ch, dtype=np.float32)[:, None]
            proj = xs + (ys - tp) * slant
            bw = max(6.0, (r - l) * 0.16)
            span = (r - l) + (b - tp) * slant
            c = l - 2.5 * bw + (span + 5 * bw) * p
            band = (np.exp(-((proj - c) / bw) ** 2)
                    + 0.75 * np.exp(-((proj - (c - 2.4 * bw)) / (bw * 0.32)) ** 2))
            k = np.clip(band, 0, 1) * m * 0.95
            warm = 0.18 * math.sin(math.pi * p) * m
            arr[..., :3] = arr[..., :3] * (1 - k[..., None]) + 255.0 * k[..., None]
            arr[..., :3] = arr[..., :3] * (1 - warm[..., None]) + 255.0 * warm[..., None]
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
        im, pad = _shadowed(im, int(18 * u), 0.6)
        q = (e - self.SHINE * 0.7) / (self.SPARK + self.SHINE * 0.3)
        if 0 < q < 1:
            # The sparkle: a four-point star at the number's top right,
            # growing and shrinking once as it turns, with a soft glow.
            s = (b - tp) * 0.42 * math.sin(math.pi * q)
            if s > 1:
                cx, cy = pad + r - (r - l) * 0.04, pad + tp + (b - tp) * 0.08
                lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ld = ImageDraw.Draw(lay)
                rot = q * math.pi / 2
                pts = []
                for i in range(8):
                    a = rot + i * math.pi / 4
                    rr = s if i % 2 == 0 else s * 0.22
                    pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
                ld.ellipse([cx - s * 0.45, cy - s * 0.45, cx + s * 0.45, cy + s * 0.45],
                           fill=(255, 240, 200, 110))
                lay = lay.filter(ImageFilter.GaussianBlur(max(2, s * 0.25)))
                ImageDraw.Draw(lay).polygon(pts, fill=(255, 255, 255, 255))
                im = im.copy()
                im.alpha_composite(lay)
        return im

    def _draw_pointer(self, out: Image.Image, L: dict, t: float) -> None:
        """A finger that lands on each target in turn and glides between
        them: `targets` = [(time, x, y)], the fingertip at (x, y) - 👈 points
        left, so it sits right of what it shows (2026-12-09: "point with the
        finger pointer to the 42% whale and the -39% as we mention them")."""
        from ...core.vertical import emoji_image
        W, H = out.size
        due = [(self.when(a), x, y) for a, x, y in self._get(L, "targets")]
        due = sorted(d for d in due if t >= d[0])
        if not due:
            return
        t0, x, y = due[-1]
        if len(due) > 1:
            p = _smooth((t - t0) / L.get("glide", 0.35))
            px, py = due[-2][1:]
            x, y = px + (x - px) * p, py + (y - py) * p
        pop = min(1.0, (t - due[0][0]) / 0.18)
        size = int(self._get(L, "size", 66) * self.u * (0.5 + 0.5 * pop))
        char = self._get(L, "char", "👈")
        im = emoji_image(char, max(8, size))
        # The fingertip on the target: 👈's is its left edge, 👆's its top.
        ax = 0 if char == "👈" else im.width / 2
        ay = 0 if char == "👆" else im.height / 2
        _paste_clip(out, im, int(x * W - ax), int(y * H - ay))

    def _arrow(self, L: dict) -> Image.Image:
        u = self.u
        key = ("arrow", L.get("size"))
        if key not in self._cache:
            s = int(L.get("size", 120) * u)
            im = Image.new("RGBA", (s, int(s * 1.3)), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            col = tuple(L.get("color", self.brand.primary)) + (255,)
            sw = max(8, s // 6)
            d.line([(s / 2, 0), (s / 2, s * 1.1)], fill=col, width=sw)
            d.line([(s * 0.12, s * 0.66), (s / 2, s * 1.18), (s * 0.88, s * 0.66)],
                   fill=col, width=sw, joint="curve")
            self._cache[key], _ = _shadowed(im, int(10 * u))
        return self._cache[key]

    # --- a clip, keyed --------------------------------------------------------

    def _video(self, L: dict, t: float, t0: float) -> Image.Image | None:
        """A video's frame at `t` - with `key`, its green screen keyed out
        (2026-12-02: the explosion he sent, to hide the meme's bubbles and
        cover the cut out of it)."""
        W, H = self.frame.size
        w = int(self._get(L, "w", 1.0) * W)
        if L.get("window"):
            frames, fps = _video_frames(str(L["src"]), False, w, L.get("skip", 0.0),
                                        L.get("dur", 0.0))
            i = int((t - t0) * fps)
        else:
            frames, fps = _video_frames(str(L["src"]), L.get("key", False))
            i = int((t - t0) * fps) + int(L.get("skip", 0) * fps)
        if i >= len(frames):
            i = len(frames) - 1 if L.get("window") else None
            if i is None:
                return None
        ck = ("vid", L["src"], w, i)
        if ck not in self._cache:
            src = frames[i]
            im = src.resize((w, int(src.height * w / src.width)), Image.BICUBIC)
            if L.get("window"):
                # A clip in a rounded window with a white rim, not the whole
                # frame (2026-12-03, the Short: "cropped too much ... show it
                # in smaller window").
                im = _framed(im, int(22 * self.u), int(L.get("border", 5) * self.u))
                im, _ = _shadowed(im, int(16 * self.u))
            self._cache[ck] = im
            # Only the frames still to come are worth keeping.
            for old in [k for k in self._cache if k[:3] == ck[:3] and k[3] < i - 1]:
                del self._cache[old]
        return self._cache[ck]

    # --- flying files ---------------------------------------------------------

    def _flights(self, L: dict) -> list[tuple[float, int]]:
        t0 = self.when(L.get("at", 0.0))
        t1 = self.when(L.get("until")) or (self.start + self.hold)
        every = L.get("every", 0.28)
        return [(t0 + i * every, i) for i in range(int(max(0.0, t1 - t0) / every))]

    def _draw_flyers(self, out: Image.Image, L: dict, t: float) -> None:
        from ...core.vertical import emoji_image
        W, H = out.size
        chars = L.get("chars", ("📁", "📄", "🗂️"))
        life = L.get("life", 1.7)
        for ts, i in self._flights(L):
            e = (t - ts) / life
            if not 0 <= e <= 1:
                continue
            rng = random.Random(i * 7919 + 13)
            side = rng.choice(("l", "r", "b"))
            if side == "l":
                p0 = (-0.08 * W, rng.uniform(0.2, 0.9) * H)
                p1 = (1.08 * W, rng.uniform(0.05, 0.8) * H)
            elif side == "r":
                p0 = (1.08 * W, rng.uniform(0.2, 0.9) * H)
                p1 = (-0.08 * W, rng.uniform(0.05, 0.8) * H)
            else:
                p0 = (rng.uniform(0.1, 0.9) * W, 1.1 * H)
                p1 = (rng.uniform(0.0, 1.0) * W, -0.1 * H)
            arc = rng.uniform(-0.18, 0.18) * H
            x = p0[0] + (p1[0] - p0[0]) * e
            y = p0[1] + (p1[1] - p0[1]) * e + arc * math.sin(math.pi * e)
            size = int(rng.uniform(70, 130) * self.u)
            im = emoji_image(chars[i % len(chars)], size)
            rot = rng.uniform(-40, 40) + rng.choice((-1, 1)) * 260 * e
            im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
            a = min(1.0, e / 0.08, (1 - e) / 0.08) * L.get("alpha", 0.95)
            if a < 0.999:
                im = im.copy()
                im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
            _paste_clip(out, im, int(x - im.width / 2), int(y - im.height / 2))


    # --- confetti ------------------------------------------------------------

    def _draw_confetti(self, out: Image.Image, L: dict, t: float, t0: float) -> None:
        """A burst from the frame's top, falling and turning (2026-12-07: the
        winner reveal). `n` pieces, `life` seconds each, in the brand's
        colours and the profit green."""
        W, H = out.size
        e = t - t0
        if e < 0:
            return
        cols = L.get("colors") or [self.brand.primary, GREEN, (96, 165, 250), INK,
                                   (255, 214, 10), (235, 64, 52)]
        d = ImageDraw.Draw(out, "RGBA")
        life = L.get("life", 3.2)
        for i in range(int(L.get("n", 140))):
            rng = random.Random(i * 6151 + 7)
            delay = rng.uniform(0.0, L.get("spread", 0.6))
            k = e - delay
            if k < 0 or k > life:
                continue
            x0 = rng.uniform(-0.05, 1.05) * W
            vx = rng.uniform(-0.12, 0.12) * W
            vy = rng.uniform(0.18, 0.42) * H
            # Thrown up a little, then falling with drag, swaying.
            x = x0 + vx * k + math.sin(k * rng.uniform(2, 5) + i) * 18 * self.u
            y = -0.06 * H - 0.22 * H * math.exp(-k * 3) + vy * k + 0.12 * H * k * k * 0.5 + 0.22 * H
            y -= 0.22 * H
            a = min(1.0, (life - k) / 0.5) * L.get("alpha", 1.0)
            if a <= 0.02 or y > H + 20:
                continue
            w = rng.uniform(10, 18) * self.u
            h = w * rng.uniform(0.35, 0.6) * abs(math.cos(k * rng.uniform(4, 9) + i))
            ang = k * rng.uniform(-6, 6) + i
            c, sn = math.cos(ang), math.sin(ang)
            pts = [(x + dx * c - dy * sn, y + dx * sn + dy * c)
                   for dx, dy in ((-w / 2, -h / 2 - 1), (w / 2, -h / 2 - 1),
                                  (w / 2, h / 2 + 1), (-w / 2, h / 2 + 1))]
            d.polygon(pts, fill=tuple(cols[i % len(cols)]) + (int(255 * a),))

    # --- fireworks -----------------------------------------------------------

    def _draw_fireworks(self, out: Image.Image, L: dict, t: float, t0: float) -> None:
        """Rockets climb and burst into sparks that fall and fade, either side of
        the middle (2026-12-09, his review: "add fireworks animation behind the
        gif" - "It's working!"). Put it before the GIF in the layers so the GIF
        covers its middle. `n` bursts over `spread` s, each spark `life` s."""
        W, H = out.size
        e = t - t0
        if e < 0:
            return
        cols = [tuple(c) for c in (L.get("colors") or
                                   [(255, 214, 10), GREEN, (96, 165, 250), (235, 64, 52),
                                    (255, 140, 200), (255, 255, 255)])]
        d = ImageDraw.Draw(out, "RGBA")
        u = self.u
        n, spread, life = int(L.get("n", 8)), L.get("spread", 2.4), L.get("life", 1.5)
        rise = 0.32
        for b in range(n):
            rng = random.Random(b * 7919 + 13)
            start = b * spread / max(1, n - 1) + rng.uniform(-0.08, 0.08)
            k = e - start
            if k < 0:
                continue
            side = -1 if b % 2 == 0 else 1
            bx = W * (0.5 + side * rng.uniform(0.27, 0.43))
            by = H * rng.uniform(0.16, 0.52)
            if k < rise:                          # the rocket and its trail
                p = 1 - (1 - k / rise) ** 2
                y = H * 1.02 + (by - H * 1.02) * p
                for j in range(6):
                    r = (4.5 if j == 0 else 2.6) * u
                    ty = y + j * 16 * u
                    d.ellipse([bx - r, ty - r, bx + r, ty + r],
                              fill=(255, 236, 190, max(0, 235 - 38 * j)))
                continue
            k -= rise
            if k > life:
                continue
            fade = max(0.0, 1 - k / life) ** 1.3
            reach = H * rng.uniform(0.21, 0.28) * L.get("size", 1.0)
            m = int(L.get("sparks", 60))

            def where(kk, ang, sp):
                r = reach * sp * (1 - math.exp(-kk * 3.4))
                return bx + math.cos(ang) * r, by + math.sin(ang) * r + 0.09 * H * kk * kk

            for j in range(m):
                ang = 2 * math.pi * j / m + rng.uniform(-0.06, 0.06)
                sp = rng.uniform(0.7, 1.0)
                c = cols[(b + (j % 4 == 0)) % len(cols)]
                a = int(255 * fade)
                # A streak from where the spark was a moment ago, a bright head on it.
                x, y = where(k, ang, sp)
                px, py = where(max(0.0, k - 0.09), ang, sp)
                d.line([(px, py), (x, y)], fill=c + (int(a * 0.55),), width=max(2, int(3.4 * u)))
                rad = (4.2 if k < 0.2 else 3.2) * u
                d.ellipse([x - rad * 2.6, y - rad * 2.6, x + rad * 2.6, y + rad * 2.6],
                          fill=c + (a // 4,))
                d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=c + (a,))
            if k < 0.14:                          # the flash at the burst
                fr = H * 0.05 * (1 - k / 0.14)
                d.ellipse([bx - fr, by - fr, bx + fr, by + fr],
                          fill=(255, 255, 230, int(150 * (1 - k / 0.14))))


def _paste_clip(out: Image.Image, im: Image.Image, x: int, y: int) -> None:
    """Paste `im` at (x, y), cropping whatever falls off the frame."""
    W, H = out.size
    l, tp = max(0, -x), max(0, -y)
    r, b = min(im.width, W - x), min(im.height, H - y)
    if r <= l or b <= tp:
        return
    part = im.crop((l, tp, r, b))
    if out.mode == "RGBA":
        out.alpha_composite(part, (x + l, y + tp))
    else:
        out.paste(part, (x + l, y + tp), part)


def count(payload) -> int:
    return int(payload[2]) if len(payload) > 2 and payload[2] else 0


def render_clip(layers: list, dur: float, out: Path, brand, frame, *,
                t0: float = 0.0, transparent: bool = False, fps: int = 30) -> list:
    """Draw a scene on its own, `dur` seconds, to `out` - an MP4 on the
    brand's ground, or with `transparent` a MOV with alpha to lay over a
    finished video. Times in `layers` are seconds into the clip; `t0` is
    the timeline second it lands on, so the ground keeps moving through it.
    Returns the scene's sound cues, in seconds into the clip."""
    import subprocess
    sc = Scene(layers, brand=brand, frame=frame, start=t0, hold=dur)
    W, H = frame.size
    n = int(round(dur * fps))
    args = (["-c:v", "png", "-pix_fmt", "rgba"] if transparent else
            ["-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p"])
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo",
                          "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(fps),
                          "-i", "-", *args, str(out)], stdin=subprocess.PIPE)
    for i in range(n):
        f = i / max(1, n - 1)
        if transparent:
            sc.t_now = sc.at(f)
            im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            sc.content(im, f)
        else:
            im = sc.draw(f).convert("RGBA")
        p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()
    return [(t - t0, k) for t, k in sc.cues()]
