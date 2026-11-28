"""A moonlit river for the River Sounds and 5-5 Breathing session."""

import math

import cv2
import numpy as np
from PIL import Image, ImageDraw

from ...core.looks import Look


class MoonlitRiver(Look):
    """Draw a moonlit valley with a closed, gently flowing water surface."""

    ring = (210, 239, 246)

    def __init__(self, w, h, period, pattern=None):
        super().__init__(w, h, period, pattern)
        rng = np.random.default_rng(521)
        width, height = round(w * 720 / max(w, h)), round(h * 720 / max(w, h))
        y, x = np.meshgrid(
            np.linspace(0, 1, height, dtype=np.float32),
            np.linspace(0, 1, width, dtype=np.float32), indexing="ij",
        )
        portrait = h > w
        horizon = 0.40 if portrait else 0.43
        moon_x = 0.76 if portrait else 0.65
        moon_y = 0.22 if portrait else 0.21
        aspect = width / height
        moon_dist = np.hypot((x - moon_x) * aspect, y - moon_y)
        sky_glow = np.exp(-((y - horizon) / 0.23) ** 2)
        halo = np.exp(-(moon_dist / 0.083) ** 2)
        sky = (np.array([8, 15, 29]) + sky_glow[..., None] * (28, 38, 56)
               + halo[..., None] * (56, 43, 33))
        disk = np.clip((0.028 - moon_dist) * height + 0.5, 0, 1)
        sky = sky * (1 - disk[..., None]) + disk[..., None] * (249, 227, 199)
        canvas = Image.fromarray(sky.astype(np.uint8))
        draw = ImageDraw.Draw(canvas)

        for _ in range(95):
            sx, sy = rng.uniform(0, width), rng.uniform(0, horizon * height)
            if math.hypot((sx / width - moon_x) * aspect, sy / height - moon_y) < 0.045:
                continue
            light = int(rng.integers(44, 120))
            draw.point((sx, sy), fill=(light, light + 8, light + 19))

        # Jagged ridges run into the valley on both sides of the moon.
        ridge_x = np.linspace(0, 1, 151)
        for index, (offset, peak, color) in enumerate([
            (0.006, 0.095, (38, 50, 69)),
            (0.025, 0.115, (30, 43, 59)),
            (0.041, 0.118, (23, 35, 49)),
        ]):
            distance = np.abs(ridge_x - moon_x)
            profile = np.clip(distance * 3.3, 0, 1) ** 0.75
            undulation = (0.55 + 0.18 * np.sin(ridge_x * (22 + 3 * index) + index)
                          + 0.16 * np.sin(ridge_x * 49 + index * 3)
                          + 0.08 * np.sin(ridge_x * 106))
            ridge = horizon + offset - peak * profile * undulation
            points = list(zip(ridge_x * width, ridge * height))
            draw.polygon(points + [(width, height), (0, height)], fill=color)

        depth = np.clip((y - horizon) / (1 - horizon), 0, 1)
        bend = moon_x + (0.48 - moon_x) * depth + 0.057 * np.sin(depth * math.tau)
        spread = 0.020 + (0.69 if portrait else 0.58) * depth ** 1.30
        roughness = 0.010 * depth * (np.sin(81 * y) + 0.45 * np.sin(193 * y))
        margin = spread + roughness - np.abs(x - bend)
        river = (y >= horizon) & (margin >= 0)
        bank = (y >= horizon) & ~river
        rock_light = (0.32 + 0.18 * np.sin(150 * x + 45 * y)
                      + 0.15 * np.sin(49 * x - 101 * y))
        reflection = np.exp(-((x - moon_x) / (0.031 + 0.16 * depth)) ** 2)
        image = np.asarray(canvas).copy()
        image[bank] = (np.array([8, 15, 23])
                       + rock_light[bank, None] * (16, 23, 29)).astype(np.uint8)
        water = (np.array([12, 28, 45]) + (1 - depth[..., None]) * (9, 12, 16)
                 + reflection[..., None] * (49, 42, 30))
        image[river] = water[river].astype(np.uint8)
        canvas = Image.fromarray(image)
        draw = ImageDraw.Draw(canvas)

        for _ in range(154):
            ty = float(rng.uniform(horizon + 0.004, 0.93))
            row = min(height - 1, int(ty * height))
            left_bank = rng.integers(2) == 0
            columns = np.flatnonzero(bank[row] & ((x[row] < bend[row]) == left_bank))
            if not len(columns):
                continue
            tx = int(rng.choice(columns))
            base_y = row + rng.uniform(-1, 1)
            size = (6 + 66 * ((ty - horizon) / (1 - horizon)) ** 1.15) * rng.uniform(0.65, 1.25)
            if tx > width * 0.28 and tx < width * 0.76:
                size *= 0.72
            shade = int(rng.integers(0, 10))
            color = (11 + shade, 19 + shade, 27 + shade)
            draw.line([(tx, base_y - size), (tx, base_y + size * 0.06)], fill=color)
            for level in (0, 1, 2, 3):
                tip = base_y - size * (1 - level * 0.16)
                bottom = tip + size * 0.47
                half = size * (0.092 + level * 0.023)
                draw.polygon([(tx, tip), (tx - half, bottom), (tx - half / 3, bottom - size * 0.04),
                              (tx + half, bottom + size * 0.025)], fill=color)

        image = np.asarray(canvas).astype(np.float32)
        texture = rng.normal(0, 0.9, x.shape).astype(np.float32)
        image += texture[..., None]
        self.static = np.clip(image, 0, 255).astype(np.uint8)

        # Spatial phase widens into the foreground. Integer temporal cycles
        # keep the currents, including the moon reflection, seamless.
        along = np.log1p(15 * depth) / math.log(16)
        ripple = (2.5 + 10 * reflection) * river
        self.river_rows, self.river_cols = np.nonzero(river)
        coords = (self.river_rows, self.river_cols)
        self.water = self.static[coords].astype(np.float32)
        self.waves = []
        for cycles, phase, gain in [
            (6, 135 * along + 2.0 * np.sin(21 * x + 25 * y), 0.6),
            (9, 273 * along + 2.5 * np.sin(43 * x - 12 * y), 0.28),
            (15, 515 * along + 87 * x + 0.9 * np.sin(38 * x), 0.12),
        ]:
            weight = gain * ripple[coords]
            self.waves.append((cycles, weight * np.sin(phase[coords]), weight * np.cos(phase[coords])))

    def at(self, t):
        time_phase = math.tau * (t % self.period) / self.period
        displacement = np.zeros(len(self.river_rows), dtype=np.float32)
        for cycles, sine, cosine in self.waves:
            phase = cycles * time_phase
            displacement += sine * math.cos(phase) - cosine * math.sin(phase)
        frame = self.static.copy()
        frame[self.river_rows, self.river_cols] = np.clip(
            self.water + displacement[:, None] * (1.13, 1.06, 0.93), 0, 255,
        ).astype(np.uint8)
        return cv2.resize(frame, (self.w, self.h), interpolation=cv2.INTER_LINEAR)
