"""The look for `soft-white-noise-66-breathing` (long + Short), and only that.

`SilverBirch`: a stand of white birches at night with a veil of silver mist
moving through it. Four rows of trunks step back from pale, close, marked
bark at the sides of the frame to thin ghosts in the haze; a hidden moon
lights the mist in the clearing between them, and each near trunk is lit on
the side that faces it. The mist slides between the rows in sheets, and a
few small gold leaves come down slowly. Fully generated: no stock, no
licence, no credit.

It answers the bed and the last looks: the track is *Silver Veil* (white
noise, Colors of Calm), so the picture is white trees in a silver veil. The
last looks were open land or one small subject (`UmberDunes`,
`MoonlitRiver`, `CricketBokeh`), so this one stands inside something: the
first picture on the channel made of upright shapes. `AuroraSnow` already
took snow for white noise.

**The clearing is for the ring.** Near trunks keep to the outer sides in
both orientations, and nothing at all stands behind the count. The look
does not read the breath. Every motion runs a whole number of times per
period on `t % period`.

**Not for reuse.** Each session gets its own look in its own style; this file
exists so this one video can still be re-rendered, not as a library entry.
The reusable part is `core.looks` - start the next look from there.

    from video_automation.tinnitus.session_looks.silver_birch_66 import SilverBirch
"""

from __future__ import annotations

import math

import cv2
import numpy as np

from ...core.looks import TAU, Look, Mist, fbm, vignette

PAD = 40        # px each row is drawn past the frame, so its sway shows no edge


class SilverBirch(Look):
    """White birches at night, silver mist moving between them."""

    ring = (236, 240, 250)
    SKY = np.array([12, 15, 27], np.float32)
    HAZE = np.array([96, 101, 117], np.float32)        # the lit mist
    GROUND = np.array([13, 17, 24], np.float32)
    BARK = np.array([214, 218, 226], np.float32)
    LEAF = np.array([226, 178, 92], np.float32)
    CLEAR = 0.5                                       # where the clearing is, across
    THIRD = [0.035, 0.155, 0.225, 0.290, 0.735, 0.790, 0.880, 0.970]
    NEAR = [(0.088, 0.054), (0.845, 0.047), (0.985, 0.060)]

    def __init__(self, w, h, period, pattern=None):
        super().__init__(w, h, period, pattern)
        self.land = land = w >= h
        u = min(w, h)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

        # The moon is behind the trees: no disc, only the mist it lights.
        gx, gy = self.CLEAR * w, (0.50 if land else 0.48) * h
        g = np.exp(-(((xx - gx) / (0.42 * w if land else 0.75 * w)) ** 2
                     + ((yy - gy) / (0.50 * h if land else 0.34 * h)) ** 2))
        self.base = self.SKY + g[..., None] * self.HAZE * 0.66
        self.base = self.base + (g ** 3)[..., None] * np.array([15, 10, 1], np.float32)   # a warm moon
        low = np.clip((yy / h - 0.80) / 0.20, 0, 1)[..., None]
        self.base = self.base * (1 - 0.8 * low) + self.GROUND * 0.8 * low
        self.glow = (0.30 + 0.70 * g)[..., None]
        self.vig = vignette(w, h, 0.50)

        # Rows from far to near: how pale with mist, how wide, where, sway px.
        rng = np.random.default_rng(6612)
        far = [x for x in self._xs(rng, 24 if land else 13, 0.0, 1.0)
               if abs(x - self.CLEAR) > (0.12 if land else 0.21)]        # nothing behind the count
        mid = [x for x in self._xs(rng, 17 if land else 11, 0.0, 1.0)
               if abs(x - self.CLEAR) > (0.20 if land else 0.30)]
        if land:
            third, near = self.THIRD, self.NEAR
        else:
            third = [0.02, 0.16, 0.86, 0.97]
            near = [(0.055, 0.070), (0.955, 0.078)]
        self.rows = [
            self._row(rng, [(x, rng.uniform(0.009, 0.015)) for x in far], 0.17, 0.83, u),
            self._row(rng, [(x, rng.uniform(0.014, 0.021)) for x in mid], 0.30, 0.86, u),
            self._row(rng, [(x, rng.uniform(0.022, 0.030)) for x in third], 0.60, 0.92, u),
            self._row(rng, near, 0.92, 1.10, u),
        ]
        self.sway = [2.0, 4.0, 8.0, 14.0]
        self.grass = self._undergrowth(rng, u)
        self.mist = [Mist(w, h, 661, lo=0.44, gain=1.9), Mist(w, h, 662, lo=0.46, gain=2.0),
                     Mist(w, h, 663, octaves=3, lo=0.46, gain=1.8)]
        # The veil lies low and in the clearing, and thins out overhead.
        band = np.exp(-((yy / h - 0.80) / 0.24) ** 2)
        self.veil = (0.22 + 0.78 * band)[..., None] * (0.35 + 0.65 * self.glow)

        self.leaves = [dict(
            x=rng.uniform(0.03, 0.97) * w, y=rng.uniform(0, 1), k=int(rng.integers(1, 3)),
            s=rng.uniform(0.0035, 0.0062) * u, sw=rng.uniform(0.02, 0.05) * u,
            sk=int(rng.integers(3, 7)), ph=rng.uniform(0, TAU), rk=int(rng.integers(4, 10)),
            g=rng.uniform(0.45, 0.95)) for _ in range(11 if land else 9)]

    # --- drawing, once ----------------------------------------------------

    @staticmethod
    def _xs(rng, n, a, b):
        """Evenly spread places, each nudged: no clumps, no fence."""
        step = (b - a) / n
        return [a + step * (i + 0.5 + rng.uniform(-0.38, 0.38)) for i in range(n)]

    def _bark(self, rng, th, hw):
        """The trunk's surface unrolled: 256 across (half a turn), `th` tall.

        One texel across is `v` pixels on the trunk, so every mark's height is
        scaled by it - or a thin trunk's scars stretch into arrowheads.
        """
        v = math.pi * hw / 256
        tex = 0.90 + 0.22 * (cv2.resize(fbm(max(16, th // 4), 64, 4, rng), (256, th)) - 0.5)
        dark = np.zeros((th, 256), np.float32)
        for _ in range(int(min(150, 1.5 * th / hw))):      # lenticels: level dashes
            c = (int(rng.uniform(0, 256)), int(rng.uniform(0, th)))
            cv2.ellipse(dark, c, (int(rng.uniform(8, 52)), max(1, int(rng.uniform(2, 6) * v))),
                        rng.uniform(-3, 3), 0, 360, float(rng.uniform(0.25, 0.75)), -1)
        for _ in range(int(min(9, 0.16 * th / hw))):       # old branch scars, an eye
            cx, cy = rng.uniform(40, 216), rng.uniform(0, th)
            s = rng.uniform(16, 30)
            cv2.ellipse(dark, (int(cx), int(cy)), (int(s), max(1, int(s * 0.62 * v))),
                        0, 0, 360, 0.92, -1)
            for d in (-1, 1):                              # the brow over it
                cv2.line(dark, (int(cx), int(cy - s * 0.8 * v)),
                         (int(cx + d * 2.5 * s), int(cy + s * 0.9 * v)), 0.7,
                         max(1, int(5 * v)), cv2.LINE_AA)
        dark = cv2.GaussianBlur(dark, (0, 0), 0.9)
        return np.clip(tex * (1 - 0.84 * dark), 0.05, 1.1).astype(np.float32)

    def _row(self, rng, trunks, light, foot, u):
        """One depth of the wood as a premultiplied colour sheet and its alpha."""
        w, h = self.w + 2 * PAD, self.h
        rgb, a = np.zeros((h, w, 3), np.float32), np.zeros((h, w), np.float32)
        ys = np.arange(h, dtype=np.float32)
        tint = self.BARK * (0.30 + 0.72 * light)
        hazed = self.HAZE * 0.85 * (1 - light) ** 1.5     # distance lifts the dark side too
        for fx, fw in trunks:
            x0, half = fx * self.w + PAD, fw * u / 2 * 1.15
            lean, bow = rng.uniform(-0.018, 0.018) * u * (0.35 + 0.65 * light), rng.uniform(-0.010, 0.010) * u
            cx = x0 + lean * (1 - ys / h) * 2 + bow * np.sin(ys / h * math.pi * 1.3 + fx * 9)
            end = min(1.0, foot + rng.uniform(-0.015, 0.015)) * h
            hw = half * (0.74 + 0.26 * ys / h) * (1 + 0.5 * np.exp(-(end - ys).clip(0) / (0.022 * h)))
            self._twigs(rng, rgb, a, cx, hw, light, u)
            xa, xb = int(max(0, cx.min() - 2 * half - 3)), int(min(w, cx.max() + 2 * half + 3))
            if xb - xa < 2:
                continue
            xs = np.arange(xa, xb, dtype=np.float32)[None]
            off = (xs - cx[:, None]) / hw[:, None]
            m = np.clip((1 - np.abs(off)) * hw[:, None] + 0.5, 0, 1)
            if foot < 1:                                  # sinks into the mist
                m = m * np.clip((end - ys) / (0.07 * h), 0, 1)[:, None]
            uc = np.clip(off, -1, 1)
            tex = cv2.remap(self._bark(rng, h, float(hw.mean())),
                            (128 + np.arcsin(uc) / (math.pi / 2) * 126).astype(np.float32),
                            np.repeat(ys[:, None], xb - xa, 1), cv2.INTER_LINEAR)
            # Round, and lit from the clearing: the side facing it is bright.
            side = 1.0 if x0 - PAD < self.w * self.CLEAR else -1.0
            lit = np.clip(0.50 + 0.50 * uc * side, 0, 1) ** 1.25
            shade = (0.16 + 0.84 * lit) * (1 - 0.35 * np.abs(uc) ** 6)
            fall = (0.72 + 0.28 * np.exp(-((ys / h - 0.5) / 0.38) ** 2))[:, None]
            col = tint * (tex * shade * fall)[..., None] + hazed * (0.4 + 0.6 * fall[..., None])
            k = m[..., None]
            rgb[:, xa:xb] = rgb[:, xa:xb] * (1 - k) + col * k
            a[:, xa:xb] = a[:, xa:xb] * (1 - m) + m
        return rgb, a

    def _twigs(self, rng, rgb, a, cx, hw, light, u):
        """Thin dark branches reaching up and out, forking once or twice."""
        if light < 0.5:
            return
        mask = np.zeros(a.shape, np.uint8)
        spots = []

        def grow(x, y, ang, L, th, depth):
            n = 14
            for j in range(n):
                nx, ny = x + L / n * math.cos(ang), y - L / n * math.sin(ang)
                cv2.line(mask, (int(x * 8), int(y * 8)), (int(nx * 8), int(ny * 8)), 255,
                         max(1, round(th * (1 - 0.7 * j / n))), cv2.LINE_AA, 3)
                x, y = nx, ny
                if depth < 2 and j > 2:
                    spots.append((x, y))
                ang += rng.uniform(-0.09, 0.09)
                if depth and j in (4, 8, 11):
                    grow(x, y, ang + rng.choice([-1, 1]) * rng.uniform(0.35, 0.7),
                         L * rng.uniform(0.35, 0.55), th * 0.55, depth - 1)

        for i in range(5):
            y = rng.uniform(0.0, 0.40) * self.h
            d = 1 if i % 2 else -1
            ang = math.radians(rng.uniform(38, 60))
            grow(float(cx[int(y)]), y, ang if d > 0 else math.pi - ang,
                 rng.uniform(0.10, 0.20) * u, max(2.0, hw.mean() * 0.24), 2)
        m = mask.astype(np.float32) / 255 * (0.35 + 0.6 * light)
        k = m[..., None]
        rgb[:] = rgb * (1 - k) + np.array([38, 36, 40], np.float32) * k
        a[:] = a * (1 - m) + m
        # Gold leaves along the twigs: bare black branches read as a spooky
        # wood, and this has to be somewhere to rest.
        gold = np.zeros((*a.shape, 4), np.uint8)
        for x, y in spots:
            for _ in range(2):
                px, py = x + rng.normal(0, 0.008) * u, y + rng.normal(0.004, 0.008) * u
                r = rng.uniform(0.0026, 0.0054) * u * (0.6 + 0.5 * light)
                c = self.LEAF * rng.uniform(0.34, 0.86) * (0.62 + 0.3 * light)
                cv2.ellipse(gold, (int(px * 8), int(py * 8)), (int(r * 8), int(r * rng.uniform(3, 6))),
                            rng.uniform(20, 160), 0, 360, (*c.tolist(), 255), -1, cv2.LINE_AA, 3)
        gold = cv2.GaussianBlur(gold.astype(np.float32), (0, 0), 0.9)
        k = gold[..., 3:] / 255
        rgb[:] = rgb * (1 - k) + gold[..., :3]
        a[:] = a * (1 - k[..., 0]) + k[..., 0]

    def _undergrowth(self, rng, u):
        """Dark grass along the foot of the frame, in front of everything."""
        w, h = self.w + 2 * PAD, self.h
        mask = np.zeros((h, w), np.uint8)
        for _ in range(int(w / 5)):
            x, L = rng.uniform(0, w), rng.uniform(0.03, 0.115) * u
            lean, th = rng.uniform(-0.5, 0.5), rng.uniform(2, 5)
            p = [(x + lean * L * s ** 2, h + 4 - L * s) for s in np.linspace(0, 1, 9)]
            for j in range(8):
                cv2.line(mask, tuple(int(c * 8) for c in p[j]), tuple(int(c * 8) for c in p[j + 1]),
                         255, max(1, round(th * (1 - j / 8))), cv2.LINE_AA, 3)
        return cv2.GaussianBlur(mask, (0, 0), 0.8).astype(np.float32) / 255

    # --- per frame ----------------------------------------------------------

    def at(self, t):
        t = t % self.period
        P, w, h = self.period, self.w, self.h
        f = self.base.copy()
        for i, (rgb, a) in enumerate(self.rows):
            dx = -PAD + self.sway[i] * math.sin(TAU * t / P + 0.2 * i)
            M = np.float32([[1, 0, dx], [0, 1, 0]])
            k = cv2.warpAffine(a, M, (w, h), flags=cv2.INTER_LINEAR)[..., None]
            f = f * (1 - k) + cv2.warpAffine(rgb, M, (w, h), flags=cv2.INTER_LINEAR)
            if i < 3:
                m = self.mist[i].at(t, P, 1 if i != 1 else -1, 130 + 25 * i, phase=2.1 * i)
                v = m[..., None] * self.veil * (0.62, 0.66, 0.56)[i]
                f = f * (1 - v) + self.HAZE * (1.15 + 0.14 * i) * v

        M = np.float32([[1, 0, -PAD + 18 * math.sin(TAU * t / P + 0.9)], [0, 1, 0]])
        k = cv2.warpAffine(self.grass, M, (w, h), flags=cv2.INTER_LINEAR)[..., None] * 0.94
        f = (f * (1 - k) + self.GROUND * 0.6 * k) * self.vig
        for q in self.leaves:
            y = ((q["y"] + q["k"] * t / P) % 1.0) * (h + 60) - 30
            x = q["x"] + q["sw"] * math.sin(TAU * q["sk"] * t / P + q["ph"])
            turn = TAU * q["rk"] * t / P + q["ph"]
            self._leaf(f, x, y, q["s"], turn, q["g"])
        return np.uint8(np.clip(f, 0, 255))

    def _leaf(self, f, x, y, s, turn, gain):
        """A small leaf tumbling: an ellipse that narrows as it turns edge-on."""
        r = int(3 * s + 4)
        xa, ya = max(0, int(x) - r), max(0, int(y) - r)
        xb, yb = min(self.w, int(x) + r + 1), min(self.h, int(y) + r + 1)
        if xa >= xb or ya >= yb:
            return
        yy, xx = np.mgrid[ya:yb, xa:xb].astype(np.float32)
        ca, sa = math.cos(0.8 * math.sin(turn)), math.sin(0.8 * math.sin(turn))
        p, q = (xx - x) * ca + (yy - y) * sa, -(xx - x) * sa + (yy - y) * ca
        flat = 0.25 + 0.45 * abs(math.cos(turn))
        d = np.sqrt((p / (1.5 * s)) ** 2 + (q / (1.5 * s * flat)) ** 2)
        m = (np.clip((1.15 - d) * s * flat, 0, 1) * gain)[..., None]
        f[ya:yb, xa:xb] = f[ya:yb, xa:xb] * (1 - m) + self.LEAF * (0.55 + 0.45 * abs(math.cos(turn))) * m


class SilverBirchCover(SilverBirch):
    """Both covers' picture. The clearing sits under the "60".

    The session cover puts its ring at 0.73 of the width and a dark scrim
    under the headline, so the video's own frame left only grey at 320px. Here
    the lit trunks stand between the two, and the whole picture is brighter.
    """

    CLEAR = 0.735
    THIRD = [0.02, 0.20, 0.33, 0.425, 0.505, 0.945]
    NEAR = [(0.105, 0.050), (0.465, 0.050), (0.992, 0.060)]

    def __init__(self, w, h, period, pattern=None):
        if h > w:                                     # the Short's ring is centred
            self.CLEAR = 0.5
        super().__init__(w, h, period, pattern)

    def at(self, t):
        f = super().at(t).astype(np.float32)
        grey = f.mean(axis=2, keepdims=True)
        f = grey + (f - grey) * 1.45                  # gold leaves, blue night
        return np.uint8(np.clip(255 * (f.clip(0, 255) / 255) ** 0.86 * 1.22, 0, 255))
