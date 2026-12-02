"""The look for `crickets-21-breathing` (long + Short), and only that.

`CricketBokeh`: a macro shot at night. A field cricket sits on a bent
grass stem, side on, a dark silhouette with a thin cool rim of moonlight
along its back, legs and long antennae. Behind it the meadow is far out of
focus: a deep blue-green ground and soft discs of bokeh - moonlight caught
on dew - that drift on closed orbits and swell and fade. The stem sways a
little, the antennae a little more, and two dew drops on the stem catch
the light. Fully generated: no stock, no licence, no credit.

It answers the bed and the last looks: the track is *Crickets* (Earth's
Lullaby), so the picture is the animal the sound is named after (the
picture says the noun); `WindMeadow` (`green-noise-46`) was a whole field
from down in the grass and `UmberDunes` (`deep-brown-46`) a far landscape,
so this is the channel's first macro: one small subject, close, with the
world gone soft behind it.

The cricket sits low and to the side (lower left in landscape, lower
middle in portrait) so the clock guide in the centre never covers it.
The look does not read the breath: the clock draws every phase, and a look
that ignores `pattern` builds for the thumbnail without one. Every motion
runs a whole number of times per period on `t % period`.

**Not for reuse.** Each session gets its own look in its own style; this file
exists so this one video can still be re-rendered, not as a library entry.
The reusable part is `core.looks` - start the next look from there.

    from video_automation.tinnitus.session_looks.cricket_bokeh_21 import CricketBokeh
"""

from __future__ import annotations

import math

import cv2
import numpy as np

from ...core.looks import TAU, Look, fbm, vignette

SS = 3      # supersampling for the drawn silhouette


class CricketBokeh(Look):
    """A cricket on a grass stem at night, moonlit bokeh behind it."""

    ring = (214, 238, 255)
    TOP = np.array([8, 14, 30], np.float32)           # night blue
    MID = np.array([14, 38, 52], np.float32)          # blue-green meadow, out of focus
    LOW = np.array([22, 46, 40], np.float32)          # grass far below the stem
    BOKEH = [np.array(c, np.float32) for c in
             ((150, 196, 236), (120, 214, 206), (226, 222, 176), (176, 166, 232))]
    BODY = np.array([5, 8, 10], np.float32)
    RIM = np.array([170, 210, 250], np.float32)
    STEM = np.array([10, 22, 16], np.float32)

    def __init__(self, w, h, period, pattern=None):
        super().__init__(w, h, period, pattern)
        self.land = land = w >= h
        rng = np.random.default_rng(2112)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

        # The ground: night blue at the top to a blue-green meadow lower
        # down, with a soft unfocused light where the moon is (upper right).
        v = (yy / h)[..., None]
        base = np.where(v < 0.55, self.TOP + (self.MID - self.TOP) * (v / 0.55) ** 1.2,
                        self.MID + (self.LOW - self.MID) * ((v - 0.55) / 0.45))
        mx, my = (0.80 if land else 0.78) * w, (0.16 if land else 0.12) * h
        glow = np.exp(-(((xx - mx) / (0.45 * w)) ** 2 + ((yy - my) / (0.40 * h)) ** 2))
        base = base + glow[..., None] * np.array([26, 38, 52], np.float32)
        blot = fbm(h // 8, w // 8, 4, np.random.default_rng(2113))
        blot = cv2.GaussianBlur(cv2.resize(blot, (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), 30)
        base = base * (0.82 + 0.36 * blot[..., None])
        self.base = base * vignette(w, h, 0.55)

        # Bokeh: soft discs with a slightly brighter rim, as an out-of-focus
        # highlight has; each on a closed orbit, each pulsing k times a loop.
        self.discs = []
        n = 34 if land else 30
        for _ in range(n):
            r = int(rng.uniform(0.018, 0.075) * min(w, h) * (1.0 if land else 1.1))
            col = self.BOKEH[int(rng.integers(0, len(self.BOKEH)))]
            # most of them up and to the right, towards the moonlight
            x = rng.uniform(0.05, 1.0) ** 0.7 * w
            y = rng.uniform(0.0, 0.85) ** 1.2 * h
            self.discs.append(dict(
                spr=self._disc(r, col), x=x, y=y,
                ax=rng.uniform(8, 30), ay=rng.uniform(6, 22),
                k=int(rng.integers(1, 3)), ph=rng.uniform(0, TAU),
                pk=int(rng.integers(1, 4)), pph=rng.uniform(0, TAU),
                g=rng.uniform(0.25, 0.75)))

        # The stem and the cricket, drawn once at 3x into a mask, then
        # rotated a fraction of a degree about the stem's foot each frame.
        self.pivot = ((0.10 if land else 0.06) * w, 1.02 * h)
        self.stem, self.body, self.rim, self.centre = self._silhouette()
        self.dew = self._dew()

        # A soft, out-of-focus light behind the cricket, so the dark shape
        # reads against it - the way a macro is lit from behind.
        bx, by = self.centre
        back = np.exp(-(((xx - bx) / (0.55 * self.S)) ** 2 + ((yy - by) / (0.42 * self.S)) ** 2))
        self.base = self.base + back[..., None] * np.array([30, 52, 66], np.float32)

    # --- drawing, once ----------------------------------------------------

    @staticmethod
    def _disc(r, col):
        s = 2 * r + 9
        c = s // 2
        yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
        d = np.sqrt((xx - c) ** 2 + (yy - c) ** 2)
        a = np.clip(r - d + 1.0, 0, 1)
        a = a * (0.70 + 0.30 * np.clip((d / r) ** 4, 0, 1))
        a = cv2.GaussianBlur(a, (0, 0), 2.6)
        return a[..., None] * col[None, None]

    def _pts(self, pts):
        return np.int32(np.round(np.array(pts) * SS))

    def _silhouette(self):
        w, h, land = self.w, self.h, self.land
        W, H = w * SS, h * SS
        stem = np.zeros((H, W), np.uint8)
        body = np.zeros((H, W), np.uint8)
        leg = np.zeros((H, W), np.uint8)      # the jumping leg, rimmed on its own

        # The stem: a quadratic curve from the foot, bending to the right,
        # thick as a macro lens sees a grass stalk. Landscape keeps it left
        # of the clock (radius 370 at the centre); portrait runs it under
        # the clock (radius 430).
        px, py = self.pivot
        if land:
            ctrl, tip = (0.14 * w, 0.80 * h), (0.40 * w, 0.78 * h)
        else:
            # under the clock: its rim comes down to ~0.80 h in the Short
            ctrl, tip = (0.26 * w, 0.92 * h), (1.02 * w, 0.89 * h)
        ts = np.linspace(0, 1, 160)
        cx = (1 - ts) ** 2 * px + 2 * (1 - ts) * ts * ctrl[0] + ts ** 2 * tip[0]
        cy = (1 - ts) ** 2 * py + 2 * (1 - ts) * ts * ctrl[1] + ts ** 2 * tip[1]
        width = (0.020 * min(w, h)) * (1 - 0.55 * ts) + 2.0
        for i in range(len(ts) - 1):
            cv2.line(stem, tuple(self._pts((cx[i], cy[i]))), tuple(self._pts((cx[i + 1], cy[i + 1]))),
                     255, max(1, int(width[i] * SS)), cv2.LINE_AA)
        self.curve = (cx, cy)

        # A grass blade leaving the stem low down, arcing up and over.
        i0 = 10
        bx, by = cx[i0], cy[i0]
        blade = [(bx, by)]
        L = (0.46 if land else 0.26) * h
        for j in range(1, 48):
            s = j / 47
            ang = math.radians(-84 - 58 * s ** 1.5)      # up, then over to the left
            blade.append((blade[-1][0] + L / 47 * math.cos(ang), blade[-1][1] + L / 47 * math.sin(ang)))
        bw = 0.016 * min(w, h)
        left = [(x - bw * (1 - j / 47) ** 0.7, y) for j, (x, y) in enumerate(blade)]
        right = [(x + bw * (1 - j / 47) ** 0.7, y) for j, (x, y) in enumerate(blade)]
        cv2.fillPoly(stem, [self._pts(left + right[::-1])], 255, cv2.LINE_AA)

        # The cricket, side on, facing right, feet on the stem. Body
        # coordinates: u along the body (head at +0.55), v up from the feet.
        k = int(len(ts) * (0.62 if land else 0.50))
        ax_, ay_ = cx[k], cy[k] - width[k] * 0.45
        tang = 0.55 * math.atan2(cy[k + 2] - cy[k - 2], cx[k + 2] - cx[k - 2])
        S = (0.36 if land else 0.36) * min(w, h)       # body length
        ca, sa = math.cos(tang), math.sin(tang)

        def P(u, v):
            return (ax_ + u * S * ca + v * S * sa, ay_ + u * S * sa - v * S * ca)

        def poly(pts, into=body):
            cv2.fillPoly(into, [self._pts([P(u, v) for u, v in pts])], 255, cv2.LINE_AA)

        def oval(cu, cv, lu, lv, n=40, rot=0.0):
            r = math.radians(rot)
            return [(cu + lu * math.cos(a) * math.cos(r) - lv * math.sin(a) * math.sin(r),
                     cv + lu * math.cos(a) * math.sin(r) + lv * math.sin(a) * math.cos(r))
                    for a in np.linspace(0, TAU, n, endpoint=False)]

        def limb(points, th0, th1=None):
            th1 = th0 if th1 is None else th1
            pts = [P(u, v) for u, v in points]
            for i, (a, b) in enumerate(zip(pts, pts[1:])):
                th = th0 + (th1 - th0) * i / max(1, len(pts) - 2)
                cv2.line(body, tuple(self._pts(a)), tuple(self._pts(b)), 255,
                         max(1, int(th * S * SS)), cv2.LINE_AA)

        poly(oval(-0.10, 0.19, 0.40, 0.085))                 # abdomen
        poly([(-0.54, 0.25), (-0.42, 0.315), (0.08, 0.325),  # folded wings,
              (0.20, 0.30), (0.18, 0.22), (-0.48, 0.19)])     # flat on the back
        poly([(0.14, 0.13), (0.15, 0.31), (0.28, 0.34),      # pronotum, a saddle
              (0.40, 0.33), (0.42, 0.14), (0.28, 0.10)])
        poly(oval(0.47, 0.20, 0.105, 0.115))                 # head, round
        limb([(0.53, 0.12), (0.56, 0.04), (0.60, 0.02)], 0.010)  # palps
        limb([(0.50, 0.11), (0.52, 0.05)], 0.009)
        limb([(-0.52, 0.24), (-0.80, 0.31)], 0.012, 0.004)   # cerci
        limb([(-0.51, 0.22), (-0.82, 0.21)], 0.012, 0.004)
        # The jumping leg: a drumstick femur rising well above the back to
        # the knee, the tibia folded down under it to the stem, spined.
        poly(oval(-0.25, 0.34, 0.30, 0.072, rot=-32), into=leg)
        poly(oval(-0.49, 0.50, 0.045, 0.035), into=leg)      # the knee
        limb([(-0.51, 0.50), (-0.37, 0.25), (-0.22, 0.0)], 0.020, 0.013)
        limb([(-0.22, 0.0), (-0.10, 0.0)], 0.010)
        for su, sv in ((-0.46, 0.41), (-0.41, 0.33), (-0.35, 0.22), (-0.29, 0.12)):
            limb([(su, sv), (su - 0.04, sv - 0.01)], 0.007)   # tibia spines
        limb([(0.10, 0.13), (0.02, 0.06), (-0.02, 0.0), (-0.06, 0.0)], 0.017, 0.010)  # middle leg
        limb([(0.32, 0.12), (0.38, 0.05), (0.42, 0.0), (0.48, 0.0)], 0.017, 0.010)    # front leg
        self.antenna_root = P(0.53, 0.27)
        self.tang, self.S, self.P = tang, S, P

        def down(m):
            return cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255

        stem_m, body_m, leg_m = down(stem), down(body), down(leg)
        both = np.maximum(np.maximum(stem_m, body_m), leg_m)
        # Rim light from the upper right: where the mask ends towards the moon.
        shift = np.float32([[1, 0, -2.5], [0, 1, 2.5]])
        inner = cv2.warpAffine(both, shift, (w, h))
        rim = np.clip(both - inner, 0, 1)
        # The leg's own edge, over the body, so the femur reads as a leg
        # and not as a thicker back.
        edge = np.clip(leg_m - cv2.warpAffine(leg_m, np.float32([[1, 0, -1.8], [0, 1, 2.2]]), (w, h)), 0, 1)
        rim = np.maximum(rim, 0.75 * edge)
        rim = cv2.GaussianBlur(rim, (0, 0), 0.8) * 1.3
        body_m = np.maximum(body_m, leg_m)
        return stem_m, body_m, np.clip(rim, 0, 1), P(0.0, 0.22)

    def _dew(self):
        cx, cy = self.curve
        out = []
        for f in ((0.80, 0.90) if self.land else (0.70, 0.84)):
            i = int(len(cx) * f)
            out.append((cx[i], cy[i] + 0.006 * min(self.w, self.h)))
        return out

    # --- per frame ----------------------------------------------------------

    def at(self, t):
        t = t % self.period
        P = self.period
        w, h = self.w, self.h
        f = self.base.copy()

        for d in self.discs:
            a = TAU * d["k"] * t / P + d["ph"]
            x = d["x"] + d["ax"] * math.cos(a)
            y = d["y"] + d["ay"] * math.sin(a)
            lum = 0.55 + 0.45 * math.sin(TAU * d["pk"] * t / P + d["pph"])
            spr = d["spr"]
            s = spr.shape[0]
            x0, y0 = int(x) - s // 2, int(y) - s // 2
            xa, ya, xb, yb = max(0, x0), max(0, y0), min(w, x0 + s), min(h, y0 + s)
            if xa < xb and ya < yb:
                f[ya:yb, xa:xb] += spr[ya - y0:yb - y0, xa - x0:xb - x0] * (d["g"] * lum * 0.36)

        # The stem sways about its foot, once a loop with a slower second
        # beat; everything drawn on it rides the same rotation.
        ang = 0.55 * math.sin(TAU * t / P) + 0.25 * math.sin(TAU * 3 * t / P + 1.1)
        M = cv2.getRotationMatrix2D(self.pivot, ang, 1.0)
        layers = np.dstack([self.stem, self.body, self.rim])
        layers = cv2.warpAffine(layers, M, (w, h), flags=cv2.INTER_LINEAR)
        stem, body, rim = layers[..., 0], layers[..., 1], layers[..., 2]

        # Antennae, longer than the body, rising from the head and arcing
        # back over it; each tip drifts a little on its own beat.
        ant = np.zeros((h * 2, w * 2), np.uint8)
        rx, ry = self.antenna_root
        for side, ph in ((0, 0.0), (1, 2.0)):
            pts, x, y = [], rx, ry
            n = 40
            for j in range(n + 1):
                s = j / n
                wob = (0.05 + 0.03 * side) * s ** 2 * math.sin(TAU * 2 * t / P + ph + 2.5 * s)
                # starts forward and up, bends back over the body
                th = math.radians(62 + 8 * side) + (1.75 + 0.30 * side) * s ** 1.15 + wob - self.tang
                if j:
                    x += 1.55 * self.S / n * math.cos(th)
                    y -= 1.55 * self.S / n * math.sin(th)
                pts.append((x, y))
            q = np.int32(np.round(cv2.transform(np.float32([pts]), M)[0] * 2))
            cv2.polylines(ant, [q], False, 255, 4 if self.land else 5, cv2.LINE_AA)
        ant = cv2.resize(ant, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255

        sil = np.clip(np.maximum(np.maximum(stem, body), ant), 0, 1)[..., None]
        colour = np.where(body[..., None] > stem[..., None], self.BODY, self.STEM)
        f = f * (1 - sil) + colour * sil
        f += (np.clip(rim + 0.7 * ant, 0, 1))[..., None] * self.RIM * 0.55

        # Two dew drops on the stem catch the moon, twinkling slowly.
        for i, (dx, dy) in enumerate(self.dew):
            x, y = cv2.transform(np.float32([[[dx, dy]]]), M)[0, 0]
            r = 0.0055 * min(w, h)
            lum = 0.7 + 0.3 * math.sin(TAU * (2 + i) * t / P + i)
            x0, y0 = int(x - 10 * r), int(y - 10 * r)
            x1, y1 = int(x + 10 * r) + 1, int(y + 10 * r) + 1
            yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
            g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * (r * 0.9) ** 2))
            g += 0.25 * np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * (r * 2.6) ** 2))
            xa, ya, xb, yb = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
            f[ya:yb, xa:xb] += (g[ya - y0:yb - y0, xa - x0:xb - x0, None]
                                * np.array([220, 236, 255], np.float32) * lum)

        return np.uint8(np.clip(f, 0, 255))
