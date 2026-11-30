"""Twilight dunes for the Deep Brown session, with a closed camera drift."""
import math

import cv2
import numpy as np

from ...core.looks import Look


class UmberDunes(Look):
    ring = (249, 210, 151)

    def __init__(self, w, h, period, pattern=None):
        super().__init__(w, h, period, pattern)
        pad = 32
        width, height = w + pad, h + pad
        y, x = np.mgrid[0:height, 0:width].astype(np.float32)
        x /= width
        y /= height
        rng = np.random.default_rng(53)
        horizon = 0.47
        glow = np.exp(-((y-horizon)/0.24)**2)
        west = np.exp(-((x-0.80)/0.37)**2)
        rgb = np.array([18, 23, 41]) + glow[..., None] * (65, 44, 40)
        rgb += (glow*west)[..., None] * (49, 25, 9)

        # A sliver of the moon hangs above the distant light.
        dx, dy = (x-0.80)*width/height, y-0.31
        dist = np.hypot(dx, dy)
        edge = np.clip((0.025-dist)*height + 0.5, 0, 1)
        shadow = np.clip((np.hypot(dx+0.009, dy+0.004)-0.025)*height+0.5, 0, 1)
        rgb += (edge*shadow)[..., None] * (123, 107, 85)
        rgb += np.exp(-(dist/0.055)**2)[..., None] * (9, 6, 3)
        for _ in range(74):
            sx, sy = rng.integers(0, width), rng.integers(0, int(height*0.3))
            rgb[sy, sx] += rng.uniform(18, 44)

        # Each dune has a sunlit crest, a shaded slip face and wind ripples.
        strata = [
            (.47,.018,1.6,1.9,(81,62,65),(24,13,7)),
            (.50,.033,1.1,0.4,(74,51,53),(39,22,13)),
            (.57,.058,0.8,2.1,(66,43,45),(65,39,20)),
            (.66,.082,0.9,4.8,(54,35,37),(81,44,24)),
            (.77,.100,0.8,2.6,(43,30,34),(95,53,27)),
            (.91,.100,1.0,4.3,(37,27,30),(77,40,23)),
        ]
        for base, amp, freq, phase, shade, light in strata:
            angle = math.tau*freq*x + phase
            ridge = base + amp*(np.sin(angle)+0.18*np.sin(2*angle+0.7))
            depth = y-ridge
            crest = np.exp(-np.maximum(depth, 0)/(amp*0.5))
            facing = 0.58 + 0.42*np.cos(angle-0.7)
            illumination = crest*(0.38+0.62*facing)
            surface = np.array(shade) + illumination[..., None]*light
            if base > 0.7:
                ripple = np.cos(830*depth+3*np.sin(angle)+6*x)
                surface += (1.8*ripple*crest*facing)[..., None]
            blend = np.clip(depth*height+0.5, 0, 1)[..., None]
            rgb += blend*(surface-rgb)
        self.canvas = np.uint8(np.clip(rgb + rng.normal(0,0.65,(height,width,1)), 0, 255))

    def at(self, t):
        a = math.tau * ((t % self.period) / self.period)
        center = ((self.canvas.shape[1]-1)/2 + 9*math.cos(a),
                  (self.canvas.shape[0]-1)/2 + 4*math.sin(a))
        return cv2.getRectSubPix(self.canvas, (self.w, self.h), center)
