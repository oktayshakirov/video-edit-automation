"""The look for `ocean-waves-box-breathing` (long + Short), and only that.

`MoonTide`: a calm sea at night under a low moon. Long swells come in from
the horizon in perspective, each a pale line of foam that grows as it
nears, breaks on the shore and runs up the wet sand in a thin sheet before
sliding back. The moon lays a path of glints across the water toward the
viewer, and a few stars move in and out. Fully generated: no stock, no
licence, no credit.

It answers the bed and the last looks: the track is *Harmonious Waves*
(Water Sound Therapy, "the ebb and flow of ocean waves on a calm shore"),
so the picture is that shore. The last looks were upright woods
(`SilverBirch`), a small subject (`CricketBokeh`) and a river
(`MoonlitRiver`); this is the first open sea on the channel, wide and flat.

**The waves keep time with the loop, not the breath.** One wave reaches the
shore every `period / round(period / 8)` seconds (8s at a 64s loop), so a
wave lands every two box breaths without the picture claiming to pace them.
The look does not read the pattern.

**The guide's place is left quiet.** The moon sits up and left in
landscape (the clock is right of centre) and high and centred in the Short,
above the dial's rim. Every motion runs a whole number of times per period
on `t % period`.

**Not for reuse.** Each session gets its own look in its own style; this
file exists so this one video can still be re-rendered.

    from video_automation.tinnitus.session_looks.moon_tide_box import MoonTide
"""

from __future__ import annotations

import math

import cv2
import numpy as np

from ...core.looks import TAU, Look, fbm, vignette


class MoonTide(Look):
    """A night sea under a low moon, waves running up a wet shore."""

    ring = (232, 240, 248)
    SKY_TOP = np.array([6, 9, 22], np.float32)
    SKY_LOW = np.array([34, 44, 76], np.float32)
    SEA_FAR = np.array([30, 42, 66], np.float32)
    SEA_NEAR = np.array([7, 16, 28], np.float32)
    SAND = np.array([62, 60, 70], np.float32)
    FOAM = np.array([206, 220, 232], np.float32)
    MOON = np.array([246, 238, 214], np.float32)
    MOON_AT = (0.22, 0.20)            # landscape: up and left of the clock
    MOON_PORT = (0.50, 0.13)          # the Short: centred, above the dial
    WAVE_S = 8.0                      # seconds between waves, rounded to divide the period

    def __init__(self, w, h, period, pattern=None):
        super().__init__(w, h, period, pattern)
        self.land = land = w >= h
        u = min(w, h)
        rng = np.random.default_rng(6464)
        self.n = max(1, round(period / self.WAVE_S))        # waves a period, whole
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

        self.yh = yh = (0.46 if land else 0.40) * h          # horizon
        self.ys = ys = (0.91 if land else 0.92) * h          # where they break: a thin strip of sand (the editor, 2026-12-07)
        mx, my = self.MOON_AT if land else self.MOON_PORT
        mx, my = mx * w, my * h
        self.mr = mr = 0.034 * u

        # --- sky, moon, stars
        s = np.clip(yy / yh, 0, 1)[..., None]
        sky = self.SKY_TOP * (1 - s ** 1.6) + self.SKY_LOW * s ** 1.6
        d = np.sqrt((xx - mx) ** 2 + (yy - my) ** 2)
        halo = (np.exp(-(d / (6 * mr)) ** 2) * 0.55 + np.exp(-(d / (16 * mr)) ** 2) * 0.30)[..., None]
        sky = sky + halo * np.array([70, 74, 82], np.float32)
        disc = np.clip(mr - d + 0.8, 0, 1)
        tex = cv2.resize(fbm(32, 32, 3, rng), (int(4 * mr) | 1, int(4 * mr) | 1))
        moon = np.ones((h, w), np.float32)
        x0, y0 = int(mx - 2 * mr), int(my - 2 * mr)
        th, tw = tex.shape
        ya, yb, xa, xb = max(0, y0), min(h, y0 + th), max(0, x0), min(w, x0 + tw)
        if ya < yb and xa < xb:
            moon[ya:yb, xa:xb] = 0.80 + 0.30 * tex[ya - y0:yb - y0, xa - x0:xb - x0]
        sky = sky * (1 - disc[..., None]) + (self.MOON * moon[..., None]) * disc[..., None]
        self.sky = sky

        self.stars = []
        for _ in range(140 if land else 110):
            x, y = rng.uniform(0, w), rng.uniform(0, yh * 0.92)
            if math.hypot(x - mx, y - my) < 9 * mr:
                continue
            self.stars.append((int(x), int(y), rng.uniform(0.25, 1.0),
                               int(rng.integers(1, 5)), rng.uniform(0, TAU)))

        # --- the sea: depth z 0 at the horizon, 1 at the break
        z = np.clip((yy - yh) / (ys - yh), 0, 1)
        self.z = z
        sea = self.SEA_FAR * (1 - z[..., None] ** 0.7) + self.SEA_NEAR * z[..., None] ** 0.7
        # The moon's steady reflection: a column under it, wider toward us.
        colw = (0.020 + 0.11 * z) * w * (1.0 if land else 1.5)
        col = np.exp(-((xx - mx) / colw) ** 2) * (yy > yh)
        self.col = col.astype(np.float32)
        sea = sea + (col * (0.25 + 0.15 * z))[..., None] * np.array([90, 94, 100], np.float32)
        haze = np.exp(-((yy - yh) / (0.035 * h)) ** 2)[..., None]
        self.sky = self.sky + haze * np.array([18, 22, 34], np.float32) * (yy < yh)[..., None]
        self.sea = sea + haze * np.array([14, 18, 28], np.float32)

        # Wave phase: equal steps in distance, so crests bunch at the horizon.
        wob = (cv2.resize(fbm(24, 48, 3, rng), (w, h)) - 0.5)
        dist = 1.0 / (z + 0.10)                              # 10 at the horizon, ~0.9 at the break
        self.ph = (dist / 1.35 + 0.05 * wob * (0.4 + 0.6 * z)).astype(np.float32)
        self.ph_shore = float(np.median(self.ph[int(ys) - 2]))
        # Foam that travels with the water: rows of the texture follow phase.
        self.foam_tex = np.clip((fbm(256, 512, 4, rng) - 0.38) * 2.4, 0, 1).astype(np.float32)
        self.fx = (xx / w * 511).astype(np.float32)

        # --- the beach below the break
        b = np.clip((yy - ys) / (h - ys), 0, 1)
        grain = cv2.resize(fbm(h // 6, w // 6, 4, rng), (w, h))[..., None]
        sand = self.SAND * (0.85 + 0.25 * grain) * (1.0 - 0.55 * b[..., None] ** 0.8)
        self.beach = sand
        self.bz = b
        self.run = (0.045 if land else 0.04) * h             # how far a wave runs up: about half the strip
        def edge(k):                                         # a smooth, uneven waterline
            e = cv2.resize(fbm(8, 24, 2, rng), (w, 8), interpolation=cv2.INTER_CUBIC)[4]
            e = cv2.GaussianBlur(e[None], (0, 0), sigmaX=0.012 * w)[0]
            return ((e - e.mean()) / (e.std() + 1e-6) * k * self.run).astype(np.float32)
        k = 1.0 if land else 0.55
        self.edge, self.edge2 = edge(0.10 * k), edge(0.08 * k)
        yb = np.broadcast_to(((np.arange(int(ys), h) - int(ys)) * 1.3 % 255)[:, None], (h - int(ys), w))
        self.sandfoam = cv2.remap(self.foam_tex, np.ascontiguousarray(self.fx[int(ys):]),
                                  np.ascontiguousarray(yb, dtype=np.float32), cv2.INTER_LINEAR,
                                  borderMode=cv2.BORDER_WRAP)
        self.sheen_col = np.exp(-((xx - mx) / ((0.18 if land else 0.26) * w)) ** 2).astype(np.float32)

        # --- glints on the moon path: coarse grid, whole cycles a period
        gh, gw = h // 2, w // 5
        self.gph = rng.uniform(0, TAU, (gh, gw)).astype(np.float32)
        self.gk = rng.integers(2, 7, (gh, gw)).astype(np.float32)
        cz = cv2.resize(self.col, (gw, gh))
        keep = rng.random((gh, gw)) < (0.05 + 0.10 * cz)
        self.gmask = (cz * keep).astype(np.float32)
        self.vig = vignette(w, h, 0.45)

    # --- per frame ----------------------------------------------------------

    def at(self, t):
        t = t % self.period
        P, w, h, n = self.period, self.w, self.h, self.n
        f = np.where((np.arange(h) < self.yh)[:, None, None], self.sky, self.sea).astype(np.float32)

        for x, y, g, k, ph in self.stars:
            v = g * (0.55 + 0.45 * math.sin(TAU * k * t / P + ph))
            f[y, x] = np.minimum(255, f[y, x] + 150 * v)

        # Swells: a crest where the travelling phase wraps.
        q = (self.ph + n * t / P) % 1.0
        z = self.z
        wid = 0.03 + 0.05 * z
        crest = np.exp(-(q / wid) ** 2) + np.exp(-((1 - q) / (0.4 * wid)) ** 2)
        body = np.exp(-((q - 0.10) / 0.10) ** 2) * 0.35        # the lit back of the swell
        f = f * (1 - (0.30 * z * np.exp(-((q - 0.72) / 0.16) ** 2))[..., None])   # the trough
        my = ((q + 0.5) % 1.0) * 255                           # texture seam sits in the trough
        foam = cv2.remap(self.foam_tex, self.fx, my.astype(np.float32), cv2.INTER_LINEAR,
                         borderMode=cv2.BORDER_WRAP)
        amt = (crest * (0.35 + 0.65 * foam) * (0.12 + 1.10 * z ** 1.6) + body * z * 0.5)
        amt = amt * (z > 0) * (z < 1)
        f = f + amt[..., None] * (self.FOAM * 0.55 + 40 * self.col[..., None])

        # Glints on the moon path.
        g = np.maximum(0, np.sin(self.gph + TAU * self.gk * t / P)) ** 12 * self.gmask
        g = cv2.resize(g, (w, h), interpolation=cv2.INTER_LINEAR)
        g = cv2.GaussianBlur(g, (0, 0), sigmaX=4.0, sigmaY=0.7) * (z > 0.02) * (z < 1)
        f = f + g[..., None] * np.array([255, 246, 220], np.float32) * 4.0

        # The beach, and the wave running up it.
        ys = int(self.ys)
        beach = self.beach.copy()
        tau = (self.ph_shore + n * t / P) % 1.0            # 0: a crest is at the break
        up = math.sin(math.pi * min(tau / 0.75, 1.0)) ** 0.8 if tau < 0.75 else 0.0
        back = tau / 0.75
        reach = self.run * up + self.edge * (0.4 + 0.6 * up)
        wet = self.run * max(up, 0.85 * math.sin(math.pi * min(back, 1.0)) ** 0.6) + self.edge2
        rows = np.arange(ys, h, dtype=np.float32)[:, None] - ys
        sheet = np.clip((reach[None] - rows) / 6.0, 0, 1)
        lip = np.exp(-((rows - reach[None]) / 5.0) ** 2) * (0.25 + 0.75 * (back < 0.55))
        damp = np.clip((wet[None] - rows) / 14.0, 0, 1) * 0.6
        bz = beach[ys:]
        sh = self.sheen_col[ys:]
        bz = bz * (1 - 0.35 * damp[..., None]) + (damp * sh)[..., None] * np.array([60, 62, 70], np.float32)
        film = self.SEA_NEAR * 1.1 + sh[..., None] * np.array([44, 48, 56], np.float32)
        bz = bz * (1 - 0.7 * sheet[..., None]) + film * 0.7 * sheet[..., None]
        foam = self.sandfoam
        bz = bz + (lip * (0.4 + 0.6 * foam))[..., None] * self.FOAM * 0.85
        # The break itself: a white line along the shore as each wave lands.
        brk = math.exp(-((tau if tau < 0.5 else tau - 1) / 0.05) ** 2)
        line = np.exp(-(rows / 7.0) ** 2) * (0.25 + 0.75 * brk)
        bz = bz + (line * (0.5 + 0.5 * foam))[..., None] * self.FOAM * 0.7
        f[ys:] = bz
        band = f[ys - 14:ys + 14]                          # no step at the waterline
        f[ys - 14:ys + 14] = cv2.GaussianBlur(band, (1, 0), sigmaX=0.1, sigmaY=4.0)

        f = f * self.vig
        return np.uint8(np.clip(f, 0, 255))


class MoonTideCover(MoonTide):
    """Both covers' picture: brighter, the moon above the cover's "60".

    The session cover sets its ring at 0.73 of the width with a dark scrim
    under the headline on the left, so the moon sits in the gap between
    the two and its path runs down between them (on the ring's rim it read
    as a bead). The Short's cover darkens its top under the headline, which
    turned the disc grey, so its moon is just above the frame: only the
    glow and the path on the water show.
    """

    MOON_AT = (0.485, 0.17)
    MOON_PORT = (0.80, -0.06)

    def at(self, t):
        f = super().at(t).astype(np.float32)
        grey = f.mean(axis=2, keepdims=True)
        f = grey + (f - grey) * 1.35
        return np.uint8(np.clip(255 * (f.clip(0, 255) / 255) ** 0.82 * 1.25, 0, 255))
