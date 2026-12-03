"""The OktAI ground since 2026-12-02: an endless 3D grid road that bends.

**Why (2026-12-02, his review of clean-storage):** he sent a frame from an
AI channel he likes ("the background which looks like ours but is like 3d
endless road with curves, lets recreate it"). Ours was a flat ruled sheet
drifting diagonally (`beats.base.grid_ground`). This is the same graph
paper laid on the floor and seen in perspective: the floor runs to a
horizon a little above the middle, its long lines bend left and right as
the road winds, and the camera travels forward, so the cross lines keep
coming towards the viewer.

Drawn, not a loop: every frame is a function of timeline seconds, so the
motion never jumps at a cut and never repeats in a way the eye catches.
Low contrast on purpose - in the reference the lines are a dim grey on
black and the cards float over them; the ground is a place, not a picture.

Same interface as `backdrop.Backdrop` (`at(t, w, h)`): `backdrop.get` returns
one for any name in `ROADS`.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import cv2
import numpy as np


@dataclass
class RoadSpec:
    base: tuple = (4, 4, 6)          # the black above and around it
    line: tuple = (205, 205, 215)    # the grid's colour, before its fade
    peak: float = 0.38               # the nearest lines' opacity
    horizon: float = 0.40            # of the frame's height
    cam_h: float = 1.6               # camera height over the floor, in cells
    lanes: int = 24                  # long lines either side of the middle
    rows: int = 24                   # cross lines to the horizon
    # The square, in units of the camera's height scale: 1.0 until
    # 2026-12-02 ("you can make the square slightly bigger too").
    cell: float = 1.35
    speed: float = 1.1               # cells a second, forward
    bend: float = 1.7                # how far the road swings, in cells
    bend_len: float = 44.0           # cells between one bend and the next
    # No haze at the horizon since 2026-12-02 ("there is glow on the horizon,
    # remove it, it should be black space and just the path"). The haze
    # lives on as the plain ground (`glow_ground`) behind the chapter reel.
    glow: tuple = (0, 0, 0)
    vignette: float = 0.45


SUB = 4                               # cv2 sub-pixel shift: 1/16 px


@dataclass
class Road:
    name: str
    spec: RoadSpec
    _still: dict = field(default_factory=dict)

    def _ground(self, w: int, h: int):
        key = (w, h)
        if key not in self._still:
            s = self.spec
            y, x = np.mgrid[0:h, 0:w].astype(np.float32)
            out = np.zeros((h, w, 3), np.float32)
            out[:] = s.base
            hy = s.horizon * h
            haze = np.exp(-((y - hy) / (0.10 * h)) ** 2) * np.exp(-((x - w / 2) / (0.45 * w)) ** 2)
            out += haze[..., None] * np.array(s.glow, np.float32)
            r2 = (x / w - 0.5) ** 2 + (y / h - 0.5) ** 2
            vig = (1.0 - s.vignette * np.clip(r2 * 1.8, 0, 1))[..., None]
            self._still[key] = (out, vig)
        return self._still[key]

    def _path(self, u):
        s = self.spec
        k = 2 * math.pi / s.bend_len
        return s.bend * (np.sin(u * k) + 0.45 * np.sin(u * k * 0.53 + 1.3))

    def _slope(self, u: float) -> float:
        s = self.spec
        k = 2 * math.pi / s.bend_len
        return s.bend * k * (math.cos(u * k) + 0.45 * 0.53 * math.cos(u * k * 0.53 + 1.3))

    def _curve(self, z: np.ndarray, t: float) -> np.ndarray:
        """Where the road's middle is, sideways, `z` ahead, as the camera
        sees it.

        **The camera drives the road** (2026-12-02, his note: "currently it
        moves sideways, it should look as it's following the path"): it
        sits on the path and turns with it - the path's own sideways offset
        and its heading at the camera are taken off - so straight ahead is
        always along the road, and only the bends still to come curve away
        and come closer. Until then the far road swung left and right
        around a camera that never turned."""
        d = self.spec.speed * t
        return self._path(z + d) - self._path(d) - z * self._slope(d)

    def at(self, t: float, w: int, h: int) -> np.ndarray:
        s = self.spec
        ground, vig = self._ground(w, h)
        lines = np.zeros((h, w), np.float32)
        hy = s.horizon * h
        f = 0.62 * max(w, h * 1.2)            # focal length in px
        z_near, z_far = 0.9, float(s.rows)

        cell = s.cell

        def project(X, Z):
            Z = np.maximum(Z, 1e-3)
            sx = w / 2 + f * (X - self._curve(Z, t)) / Z
            sy = hy + f * s.cam_h / Z
            return sx, sy

        def fade(Z):
            # Bright near, gone at the horizon.
            return s.peak * np.clip(1.0 - (Z - z_near) / (z_far - z_near), 0, 1) ** 1.6

        # The long lines: constant X, sampled along Z, drawn in short
        # segments so each carries its own fade.
        zs = np.geomspace(z_near, z_far, 90)
        for i in range(-s.lanes, s.lanes + 1):
            X = float(i) * cell
            sx, sy = project(X, zs)
            a = fade(zs)
            pts = np.stack([sx, sy], 1)
            for j in range(len(zs) - 1):
                if a[j] < 0.01:
                    break
                p0, p1 = pts[j], pts[j + 1]
                if max(p0[0], p1[0]) < -50 or min(p0[0], p1[0]) > w + 50:
                    continue
                cv2.line(lines, tuple(int(v * (1 << SUB)) for v in p0),
                         tuple(int(v * (1 << SUB)) for v in p1), float(a[j]),
                         1, cv2.LINE_AA, SUB)

        # The cross lines: constant Z, moving towards the camera.
        off = (t * s.speed) % cell
        xs = np.linspace(-s.lanes * cell, s.lanes * cell, 120)
        for r in range(0, int(z_far / cell) + 2):
            Z = (r + 1) * cell - off
            if Z < z_near:
                continue
            a = float(fade(np.array([Z]))[0])
            if a < 0.01:
                continue
            sx, sy = project(xs, np.full_like(xs, Z))
            pts = np.stack([sx, sy], 1)
            pts = (pts * (1 << SUB)).astype(np.int32)
            cv2.polylines(lines, [pts], False, a, 1, cv2.LINE_AA, SUB)

        # A hair of blur so a one-pixel line does not shimmer as it moves.
        lines = cv2.GaussianBlur(lines, (0, 0), 0.55) * 1.25
        out = ground + lines[..., None] * (np.array(s.line, np.float32) - ground)
        out = out * vig
        return np.clip(out + 0.5, 0, 255).astype(np.uint8)


OKTAI_ROAD = RoadSpec()

# The road's old horizon haze on its own: black and a faint navy glow, no
# lines (2026-12-02: "when using the bg with the dots ... don't add the path
# bg behind it, just leave black empty space. Maybe leave the glow only").
# The chapter reel's dotted card table sits on this.
_GLOW: dict = {}


def glow_ground(w: int, h: int) -> np.ndarray:
    key = (w, h)
    if key not in _GLOW:
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        out = np.zeros((h, w, 3), np.float32)
        out[:] = (4, 4, 6)
        haze = np.exp(-((y - 0.45 * h) / (0.16 * h)) ** 2) * np.exp(-((x - w / 2) / (0.45 * w)) ** 2)
        out += haze[..., None] * np.array((24, 26, 38), np.float32)
        _GLOW[key] = np.clip(out + 0.5, 0, 255).astype(np.uint8)
    return _GLOW[key]
ROADS = {"oktai-road": OKTAI_ROAD}


_CACHE: dict = {}


def get(name: str) -> Road | None:
    if name not in ROADS:
        return None
    if name not in _CACHE:
        _CACHE[name] = Road(name, ROADS[name])
    return _CACHE[name]
