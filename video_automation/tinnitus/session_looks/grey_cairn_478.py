"""The look for `grey-noise-478-breathing` (long + Short), and only that.

`GreyCairn`: a still lake at first light in fog. Grey hills stand in
layers behind the water, each paler than the one in front; the water
holds the sky, with slow ripples drifting across it; mist moves over all
of it; and on a flat shore rock in front a small cairn of balanced stones
stands. Fully generated: no stock, no licence, no credit.

It answers the bed and the last looks: the track is *Grey Balance*
(Colors of Calm), so the picture is grey and the subject is balance - a
stack of stones. The last looks were a night sea (`MoonTide`), white
birches (`SilverBirch`) and a cricket (`CricketBokeh`), all at night; this
is the first daylight-grey session on the channel.

**The guide's place is left quiet.** The path guide is a band across the
middle of the frame, so the cairn stands low and to the right in landscape
and low and centred in the Short, below the line's lowest point. Every
motion runs a whole number of times per period on `t % period`.

**Not for reuse.** Each session gets its own look in its own style; this
file exists so this one video can still be re-rendered.

    from video_automation.tinnitus.session_looks.grey_cairn_478 import GreyCairn
"""

from __future__ import annotations

import math

import cv2
import numpy as np

from ...core.looks import TAU, Look, Mist, fbm, vignette


class GreyCairn(Look):
    """A foggy lake at first light, grey hills, a cairn on a shore rock."""

    ring = (238, 238, 232)
    SKY_TOP = np.array([112, 116, 124], np.float32)
    SKY_LOW = np.array([184, 184, 182], np.float32)
    HILLS = [np.array(c, np.float32) for c in ((150, 152, 156), (118, 121, 127), (88, 92, 99))]
    WATER_FAR = np.array([168, 170, 172], np.float32)
    WATER_NEAR = np.array([70, 76, 84], np.float32)
    ROCK = np.array([44, 46, 50], np.float32)
    STONE = np.array([150, 146, 138], np.float32)
    SUN_AT = (0.30, 0.20)             # landscape: up and left, a soft glow only
    SUN_PORT = (0.70, 0.14)
    CAIRN_AT = (0.80, 0.975)          # landscape: x, base y - below the path's line
    CAIRN_PORT = (0.50, 0.965)
    CAIRN_H = (0.19, 0.15)            # height as a share of h, landscape / portrait

    def __init__(self, w, h, period, pattern=None):
        super().__init__(w, h, period, pattern)
        self.land = land = w >= h
        u = min(w, h)
        rng = np.random.default_rng(4780)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

        self.yh = yh = (0.60 if land else 0.56) * h            # the far shore
        sx, sy = self.SUN_AT if land else self.SUN_PORT
        sx, sy = sx * w, sy * h

        # --- sky with a sun lost in the fog
        s = np.clip(yy / yh, 0, 1)[..., None]
        sky = self.SKY_TOP * (1 - s ** 1.3) + self.SKY_LOW * s ** 1.3
        d = np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2)
        glow = (np.exp(-(d / (0.07 * u)) ** 2) * 0.55 + np.exp(-(d / (0.30 * u)) ** 2) * 0.35)
        sky = sky + glow[..., None] * np.array([64, 60, 50], np.float32)

        # --- hill layers, far to near, each a ridge line sitting on the shore
        scene = sky.copy()
        for i, (base, amp, col) in enumerate(((0.07, 0.07, self.HILLS[0]),
                                              (0.035, 0.06, self.HILLS[1]),
                                              (0.012, 0.04, self.HILLS[2]))):
            r = cv2.resize(fbm(4, 10 + 6 * i, 3, rng), (w, 4), interpolation=cv2.INTER_CUBIC)[2]
            r = cv2.GaussianBlur(r[None], (0, 0), sigmaX=0.02 * w)[0]
            r = (r - r.min()) / (r.max() - r.min() + 1e-6)
            ridge = yh - (base + amp * r) * h
            m = np.clip((yy - ridge[None]) / 1.5, 0, 1) * (yy < yh + 2)
            fog = np.clip((yy - ridge[None]) / (0.10 * h), 0, 1)       # paler at the foot
            c = col[None, None] * (1 - 0.25 * fog[..., None]) + self.SKY_LOW * 0.25 * fog[..., None]
            scene = scene * (1 - m[..., None]) + c * m[..., None]
        self.top = scene

        # --- the water: the sky turned over, darker toward us
        z = np.clip((yy - yh) / (h - yh), 0, 1)
        self.z = z
        mir = np.clip(2 * yh - yy, 0, h - 1).astype(np.int32)
        refl = scene[mir, xx.astype(np.int32)]
        refl = cv2.GaussianBlur(refl, (0, 0), sigmaX=3, sigmaY=9)
        tone = self.WATER_FAR * (1 - z[..., None] ** 0.8) + self.WATER_NEAR * z[..., None] ** 0.8
        self.water = refl * (0.55 - 0.25 * z[..., None]) + tone * (0.45 + 0.25 * z[..., None])
        self.below = (yy >= yh)[..., None]
        # Ripple phase: wider apart toward us.
        wob = cv2.resize(fbm(16, 40, 3, rng), (w, h)) - 0.5
        self.rph = ((1.0 / (z + 0.08)) * 3.2 + 0.25 * wob).astype(np.float32)
        self.rph_gain = (0.10 + 0.6 * z) * np.clip(z / 0.02, 0, 1)
        # a soft line of light on the water under the sun
        self.lane = np.exp(-((xx - sx) / ((0.05 + 0.20 * z) * w)) ** 2) * (yy > yh)

        # --- the shore rock and the cairn
        cx, by = self.CAIRN_AT if land else self.CAIRN_PORT
        cx, by = cx * w, by * h
        ch = (self.CAIRN_H[0] if land else self.CAIRN_H[1]) * h
        rw, rh = (0.13 if land else 0.26) * w, 0.030 * h
        # A boulder's back breaking the water: an ellipse whose centre sits
        # below the frame, its edge roughened.
        ecx, ecy = cx, by + 2.6 * rh
        rough = cv2.resize(fbm(h // 16, w // 16, 3, rng), (w, h)) - 0.5
        er = ((xx - ecx) / rw) ** 2 + ((yy - ecy) / (3.6 * rh)) ** 2 + 0.10 * rough
        rock = np.clip((1.0 - er) * 18, 0, 1).astype(np.float32)
        self.rock_lit = np.clip(1.15 - 0.9 * np.sqrt(np.clip(er, 0, 1)) ** 0.5
                                + 0.35 * ((sx - xx) / w), 0.5, 1.3)[..., None]
        grain = cv2.resize(fbm(h // 8, w // 8, 4, rng), (w, h))[..., None]
        self.rock_col = self.ROCK * (0.8 + 0.4 * grain) * self.rock_lit
        self.rock = rock

        stones = np.zeros((h, w), np.float32)
        shade = np.zeros((h, w), np.float32)
        sizes = [1.00, 0.80, 0.64, 0.50, 0.38, 0.27]
        tot = sum(s * 0.62 for s in sizes)
        y = by - rh * 0.75
        lx, ly = (sx - cx), (sy - by)
        ln = math.hypot(lx, ly)
        lx, ly = lx / ln, ly / ln
        for i, s in enumerate(sizes):
            sh = ch * s * 0.62 / tot                         # this stone's height
            sw = sh * rng.uniform(1.55, 1.95)                # flat, river stones
            ox = cx + rng.uniform(-0.12, 0.12) * sw * (i > 0)
            yc = y - sh / 2
            nx = (xx - ox) / (sw / 2)
            ny = (yy - yc) / (sh / 2)
            rr = nx ** 2 + ny ** 2
            m = np.clip((1 - rr) * sh * 0.25, 0, 1)
            lit = np.clip(0.60 + 0.55 * (nx * lx + ny * ly) - 0.25 * rr, 0.15, 1.3)
            lit = lit * np.clip(0.55 + 0.45 * np.clip(-ny + 0.85, 0, 1) ** 0.4, 0, 1)   # dark where it sits
            lit = lit * rng.uniform(0.88, 1.08)
            shade = shade * (1 - m) + lit * m
            stones = np.maximum(stones, m)
            y -= sh * 0.88
        tex = cv2.resize(fbm(h // 4, w // 4, 4, rng), (w, h))
        tint = rng.uniform(0.9, 1.05)
        self.stone_col = (self.STONE * tint * (0.82 + 0.3 * tex[..., None])) * shade[..., None]
        self.stones = stones

        self.m1 = Mist(w, h, 47, octaves=4, lo=0.44, gain=1.8, pad=(500, 300))
        self.m2 = Mist(w, h, 48, octaves=3, lo=0.42, gain=1.5, pad=(500, 300))
        self.band = np.exp(-((yy - yh) / (0.10 * h)) ** 2)[..., None]   # mist thickest at the far shore
        self.vig = vignette(w, h, 0.38)

    # --- per frame ----------------------------------------------------------

    def at(self, t):
        t = t % self.period
        P = self.period
        f = np.where(self.below, self.water, self.top).astype(np.float32)

        # Ripples: slow lines on the water, two sets crossing, whole cycles a period.
        a = TAU * (self.rph + 3 * t / P)
        b = TAU * (self.rph * 1.7 - 2 * t / P)
        rip = (np.sin(a) ** 8 * 0.65 + np.sin(b) ** 12 * 0.35)
        rip = cv2.GaussianBlur(rip.astype(np.float32), (0, 0), 1.2) * self.rph_gain
        f = f + (rip * (18 + 40 * self.lane))[..., None]
        lane = self.lane * (0.85 + 0.15 * math.sin(TAU * 2 * t / P))
        f = f + (lane * 26)[..., None]

        # The rock and the cairn.
        r = self.rock[..., None]
        f = f * (1 - r) + self.rock_col * r
        s = self.stones[..., None]
        f = f * (1 - s) + self.stone_col * s

        # Mist: a thick bank at the far shore, a thin veil over everything.
        m = (0.42 * self.m1.at(t, P, 1, 170) + 0.22 * self.m2.at(t, P, 2, 130, 1.3))[..., None]
        f = f + (200 - f) * np.clip(m * (0.25 + 0.75 * self.band) + 0.30 * self.band, 0, 1)

        f = f * self.vig
        return np.uint8(np.clip(f, 0, 255))


class GreyCairnCover(GreyCairn):
    """Both covers' picture: a little more contrast, the cairn in the gap.

    The session cover sets its circle at 0.73 of the width with a scrim
    under the headline on the left, so the cairn stands between the two.
    The Short's cover keeps the cairn low and centred, under its circle.
    """

    CAIRN_AT = (0.47, 0.975)
    CAIRN_H = (0.30, 0.17)

    def at(self, t):
        f = super().at(t).astype(np.float32)
        return np.uint8(np.clip(128 + (f - 128) * 1.18, 0, 255))
